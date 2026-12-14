import base64
from html import unescape
from io import BytesIO
from pathlib import Path
import re
import unicodedata

import streamlit as st


ITALIC_LETTERS = str.maketrans(
    {
        **{
            chr(ord("A") + offset): chr(0x1D434 + offset)
            for offset in range(26)
        },
        **{
            chr(ord("a") + offset): chr(0x1D44E + offset)
            for offset in range(26)
        },
        "h": "\u210e",
    }
)

st.set_page_config(
    page_title="Why Italic Text Changes When You Copy and Paste",
    page_icon="✎",
)

st.title("Why Italic Text Changes When You Copy and Paste")
st.write(
    "Compare the original letters with Unicode italics and see what "
    "compatibility normalization does to the result."
)
original = st.text_input("Text to compare", value="Field notes, Café 7", max_chars=160)
if original:
    styled = original.translate(ITALIC_LETTERS)
    ordinary, italic = st.columns(2)
    with ordinary:
        st.caption("Original")
        st.code(original, language=None)
    with italic:
        st.caption("Unicode italic")
        st.code(styled, language=None)
    with st.expander("Show the normalized version"):
        st.code(unicodedata.normalize("NFKC", styled), language=None)
        st.caption(
            "This preview uses NFKC. Other apps can preserve the characters "
            "or apply their own rules."
        )

# Render illustrations through Streamlit's media server. The source HTML
# supplies the same images and captions as the original article.
guide_source = Path(__file__).with_name("guide.html").read_text(encoding="utf-8")
article = re.search(r"<article>(.*?)</article>", guide_source, re.DOTALL).group(1)
article = re.sub(r"</?section\b[^>]*>", "", article)
figure_pattern = re.compile(
    r'<figure><img src="data:image/webp;base64,([A-Za-z0-9+/=]+)"'
    r'[^>]*alt="([^"]*)"[^>]*><figcaption>(.*?)</figcaption></figure>',
    re.DOTALL,
)
position = 0
for figure in figure_pattern.finditer(article):
    st.html(article[position:figure.start()])
    image_data = BytesIO(base64.b64decode(figure[1], validate=True))
    st.image(image_data, caption=unescape(figure[3]))
    position = figure.end()
st.html(article[position:])

st.html(
    """<style>
    .check-footer { margin-block: 1.6rem; padding: 1rem 1.2rem; border-radius: .65rem; background: #e6f0ec; color: #243c3f; }
    .check-footer nav { display: flex; flex-wrap: wrap; gap: .55rem; }
    .check-footer nav a { display: inline-flex; align-items: center; gap: .4rem; padding: .4rem .65rem;
      border: 1px solid #9bb3ab; border-radius: .45rem; background: #fff; color: #243c3f; text-decoration: none; }
    .check-footer nav a:hover { text-decoration: underline; }
    .check-footer nav img { flex: none; }
    </style>"""
    '<footer class="check-footer">\n<p><strong>Italic Text Generator profiles</strong></p>\n<nav aria-label="Social profiles">\n<a href="https://www.reddit.com/user/italictextgenerator/"><img src="data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAACQAAAAkCAYAAADhAJiYAAAApElEQVR42u3OQQoBYRQH8Peeb4+cwcKGsrBRU2wdwMpGthpO8B3EScQB3EDKyNQsaJS+IqWZnmPMU//fCX7cjqKOqvjyW4svh/2dKuZUxQ963ektf+REtKw6JJPxaLhazKnVbPTJAEnS9M0sdM2yYCJ0PCfbWbymZwg7CyFXOvZcFKf657WxEGJVJUuEjEEIIYQQQgghhBBCCCGEEEIIIYT+O/QDwJEslYYNEz0AAAAASUVORK5CYII=" width="18" height="18" alt=""><span>Reddit</span></a>\n<a href="https://github.com/italictextgenerator"><img src="data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAACQAAAAkCAYAAADhAJiYAAAAkUlEQVR42u3OsQ3CQBAEwL17WwI5RnRABS8yN+GIDtwEIZ1QAgUgi4wGQCSEpAin+NdlcEg7FYxt2nZb6Ifk7O/D8MSPeWHqDHadJtshADfg+7ic93QsQ4RIrnPONcBViBAMt/ei6Qz2ihCqYOVYV6n5jOMpQshIIhJHMAoppJBCCimkkEIKKaSQQgoppNB/h2ZpHCK2IkywWgAAAABJRU5ErkJggg==" width="18" height="18" alt=""><span>GitHub</span></a>\n<a href="https://www.quora.com/profile/Italic-Text-Generator"><img src="data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAACQAAAAkCAYAAADhAJiYAAADVUlEQVR42u2YTUhUURTH/+e9mbEvK7WaEkIppywmhIKaaGayMJCopM0IZuiiIEIh2rmpqH2LyFXQIqjAhRB9LAoaZ95YKUJBETZp1iIlBlQyy3Hm3dPCD553pnnNhx9Bd/nnnPd+97xz7jn3ETNjKS0FS2z9B/rngCyZODmdTlt0TVElq+QGo4yAdQwQgAiBwswc6C/eEOS2Nj3dZ1M6VUY+n+oY+tbEoBYA9lS2zPgM4st9WuDOvACVeDwFVqgPCPBIL70JBa+JVZ1YVDDQBMAxawO06xY6NeD3T+QMyHH0aB7GxgMA7TPEoCtuUaoH/P5Ro225250fJ8tjIziAR32hQA0zi9wk9dj4lbkw0FVWG2QYAOgNhcZU6I0AYgb5mMPtbc5JhLa4quyqNT4AYLlBfvhR6ziRym+bp7KdgZMGaTjPQiXv/P4fWUVIscbqJRgw8MjMj4meSFJhNCZqc/DJqFpWBIlXZl469O4k8vGsgQiokLUVqvrJzM8mxEDiw2h/VkDk86kAiuQUN8uDmeQGMC7JG8rd7vyMgUojkfVJbH6lcc79lIUYUUHGQJZJZWUSOZ4GUCzhhcJmzRiIMTGWRF6WBtCKhE3GaTRjoLXR6EiSXeYTkXkxTOXfKkme6C0pzByop6cnBuC9JFu3Hziw0QyoLBLZJE8TRHhrNgH8zTkUSjhjFNsuU7dJsTNJEgSyPoeY6H6CKITX1E+Z01xndnI3a6B+zf8ChJdS66hLlUdERASqnevDj8Od/jfZR4iZFYgLxuQmQmmZ++C5P44r7oONxpkIwHeGuJizmfpDMNgNovNTwZld1x3eQ2emq2kmMorDU3magVaDXZRIqevXtHDOR1iH93ANWNwGUGiQBxn8mkCMqb63ec5EqSj1fcHnnfMyUwOAw+Vazda8swTyAdid5KLAAHcz0V1dpVt/O7pmDCSNq8U6Wb5K8uhHraNgUe5lvaHQIIAv8gG/xVVlX8yLYkJ+qDb9yKIBEZQbUvUBzM3G6ltQoLD2vAuMa5K8d+tQpNXpdNrm9eaaspl6K68So0WqukEiegYWT8Na4N6C/mzoC3Zc0knsAXAHwPC0XMzMDQyqWfAISb1M2eHx2OO6ahcKqSpiIx807dOiAWWzfgOZE0MhvMEBSAAAAABJRU5ErkJggg==" width="18" height="18" alt=""><span>Quora</span></a>\n<a href="https://www.youtube.com/@italictextgenerator"><img src="data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAACQAAAAkCAYAAADhAJiYAAAAb0lEQVR42u3S0QnCYBRD4ZM7ix1CkDqDE3WLFnx3D8GO8a/SxiUE70POBB8hsk2ndLnNC+hhWMfn/fw3qEB37IG5dlioDIekSeJsASp7M+wuv1p8qNupi2YFFFBAAQUUUEABBRRQQAEFFFBAAf20Lw7LGrIOhWxoAAAAAElFTkSuQmCC" width="18" height="18" alt=""><span>YouTube</span></a>\n<a href="https://x.com/italictextgen"><img src="data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAACQAAAAkCAYAAADhAJiYAAAAkklEQVR42u3OwQnCQBAF0JlRc0oXYgoQjwHJNVaQ4qzCBsKiIIo2oFhCLoEQ0d1vGU7gvwqersptk8318I6xeIRwlz8zqA1jRJPSzMQBW8j3ogm716m9uQh98rwT0X5ZVmsXIfRDLap7Q9y4CGWazs9jG2C4eggpAPHExBmGGGKIIYYYYoghhhhiiCGGGGJo2qEf47ArT9lhrU0AAAAASUVORK5CYII=" width="18" height="18" alt=""><span>X</span></a>\n<a href="https://www.pinterest.com/italictextgenerator/"><img src="data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAACQAAAAkCAYAAADhAJiYAAAAi0lEQVR42u3QsQ2CABSE4bsHgQTXsCJxBGZwDTeAxriSC1jaUluZOIGNioVwjuEzuX+CLz/XXddSsf8sxXA9n274ccEldiJZxNwjQQGiplQBqFOABJQAR5CrHIfAu6ANhEsGUNk01WF6vbfP6XHMAKIkZCqQLIMMMsgggwwyyCCDDDLIIIMMMui/QV/zVR9prXqlFwAAAABJRU5ErkJggg==" width="18" height="18" alt=""><span>Pinterest</span></a>\n</nav></footer>'
)
