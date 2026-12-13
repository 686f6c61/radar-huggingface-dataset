# will-taggart/TURTLE

## Resumen

TURTLE no es un modelo de inteligencia artificial en el sentido convencional, sino un repositorio de documentación alojado en Hugging Face por William Taggart, del departamento de Lenguas y Literaturas Modernas y Clásicas de Virginia Tech. El repositorio actúa como espejo del informe técnico del proyecto TURTLE y no contiene pesos, checkpoints ni artefactos de inferencia. La model card es explícita al respecto: "This repository hosts documentation; it is not a new application build or model checkpoint".

El material principal es un artículo técnico disponible en PDF, LaTeX y Markdown, junto con las figuras y el código fuente del documento. Además, se incluye un archivo HTML (`turtle.html`) que puede abrirse directamente en el navegador, lo que sugiere que TURTLE es una aplicación o herramienta web más que un modelo neuronal. La distribución del software se remite a un repositorio externo en GitHub.

Dado que no existe información sobre arquitectura, parámetros, contexto ni datos de entrenamiento, esta ficha documenta lo que el repositorio contiene realmente y marca como "no disponible" cualquier especificación propia de un modelo de lenguaje. Es relevante para quienes sigan el proyecto TURTLE desde el ámbito de las humanidades digitales o la lingüística computacional, pero no constituye un modelo evaluable para tareas de generación, razonamiento o código.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (el repositorio no contiene un modelo) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible (solo documentación: PDF, LaTeX, Markdown, HTML) |

## Arquitectura y entrenamiento

No se ha publicado información sobre arquitectura, datos de entrenamiento, número de tokens, composición del dataset ni procesos de alineación (RLHF, DPO) en la información disponible. El repositorio se describe a sí mismo como un espejo de informe técnico ("technical-report mirror") y no como un checkpoint. Cualquier detalle sobre el diseño interno de TURTLE, si existe, estaría en el PDF del artículo técnico enlazado, no en la model card.

La única innovación documental destacable es la estructura del repositorio: separa el artículo en formatos PDF, LaTeX y Markdown, incluye figuras y código fuente, y ofrece una versión HTML ejecutable en el navegador. Esto facilita la revisión reproducible del informe, pero no implica capacidades de modelo.

## Capacidades

- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas ni visión.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documentan capacidades multilingües.
- La única capacidad verificable es la de servir documentación técnica en múltiples formatos (PDF, LaTeX, Markdown, HTML) y enlazar a una distribución externa de software en GitHub.

## Casos de uso

- Revisión del informe técnico: un investigador puede descargar el PDF o el Markdown para evaluar el planteamiento del proyecto TURTLE sin depender de la interfaz web.
- Reproducción del documento: el código LaTeX y las figuras permiten recompilar el artículo y verificar su contenido de forma independiente.
- Consulta rápida en navegador: el archivo `turtle.html` permite abrir la herramienta en local sin instalar dependencias, útil para demos o revisiones exploratorias.
- Cita académica: el repositorio proporciona una referencia estable (ID de Hugging Face y autoría institucional) para citar el trabajo en publicaciones.
- Integración en flujos de humanidades digitales: el enlace al repositorio de GitHub (`FL2744/TURTLE`) sirve como punto de partida para obtener el software y los materiales relacionados.
- Docencia: el material en Markdown y HTML puede usarse como ejemplo de documentación técnica reproducible en cursos de lingüística o humanidades digitales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el repositorio no contiene pesos ni modelo ejecutable.
- GPU recomendadas: no aplica.
- Compatibilidad con GPU de consumo: no aplica.
- Opciones de despliegue: no aplica (vLLM, llama.cpp, Ollama o TGI no son relevantes aquí). El único artefacto ejecutable es `turtle.html`, que se abre en un navegador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. TURTLE no es un modelo de lenguaje, por lo que no existe una categoría de modelos comparables en términos de parámetros, contexto o rendimiento. Podría compararse con otros repositorios de informes técnicos en Hugging Face, pero la información proporcionada no incluye alternativas concretas.

## Limitaciones y advertencias

- El repositorio no contiene un modelo entrenado: no puede usarse para inferencia, generación ni evaluación de tareas de IA.
- La licencia no está especificada, lo que impide determinar las condiciones de uso comercial o de redistribución.
- No se declaran idiomas soportados; la documentación está en inglés.
- El tamaño del repositorio es de 0.0 GB según los metadatos, coherente con un contenido exclusivamente documental.
- Cualquier afirmación sobre capacidades del software TURTLE debe verificarse en el repositorio de GitHub o en el PDF, no en esta model card.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica una adopción muy limitada y ausencia de validación por parte de la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/will-taggart/TURTLE
- Artículo técnico (PDF): https://huggingface.co/will-taggart/TURTLE/resolve/main/paper/TURTLE.pdf?download=true
- Artículo técnico (LaTeX): https://huggingface.co/will-taggart/TURTLE/blob/main/paper/main.tex
- Artículo técnico (Markdown): https://huggingface.co/will-taggart/TURTLE/blob/main/paper/TECHNICAL_PAPER.md
- Figuras y código fuente: https://huggingface.co/will-taggart/TURTLE/tree/main/paper/
- Versión HTML de TURTLE: https://huggingface.co/will-taggart/TURTLE/blob/main/turtle.html
- Distribución del proyecto en GitHub: https://github.com/FL2744/TURTLE
