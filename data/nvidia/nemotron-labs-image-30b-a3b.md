# nvidia/Nemotron-Labs-Image-30B-A3B

## Resumen

Nemotron-Labs-Image-30B-A3B es el componente de generación de imágenes raster del framework Nemotron-Labs-VisualCreation, desarrollado por NVIDIA Labs. El framework completo se presenta como un sistema agéntico para crear imágenes raster expresivas y artefactos visuales editables (páginas web, presentaciones, documentos, gráficos y figuras científicas) bajo una interfaz denominada "Pixel as Code", que unifica tokens visuales aprendidos con programas explícitos mediante generación, renderizado e inspección visual.

El modelo aquí publicado es específicamente el generador de imágenes autorregresivo, acompañado de su tokenizador visual empaquetado. Con 32.634.904.896 parámetros totales (arquitectura MoE con aproximadamente 3B activos, según el sufijo A3B del identificador) y pesos en safetensors, se distribuye bajo licencia NVIDIA propietaria y se integra en la librería transformers mediante código personalizado (arquitectura `nemotron_h`).

Su relevancia radica en el enfoque: en lugar de un difusor puro, emplea generación autorregresiva sobre tokens visuales discretos, lo que permite razonamiento visual, selección entre candidatos raster y auditorías de renderizado dentro de un pipeline agéntico más amplio. La release inicial cubre únicamente el generador de imágenes y su tokenizador; el resto de componentes del harness se anuncian en un plan de publicación por fases.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer autorregresivo sobre tokens visuales discretos (tag `nemotron_h`, MoE) |
| Parámetros totales | 32.634.904.896 (dato real de safetensors) |
| Parámetros activos | aproximadamente 3B (inferido del sufijo A3B del identificador; no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | NVIDIA License (OneWay Noncommercial, según enlace de la model card) |
| Formato de pesos | safetensors |
| Pipeline | text-to-image |
| Tamaño del repositorio | 133,2 GB |
| Librería | transformers (custom_code) |

## Arquitectura y entrenamiento

El modelo es un generador autorregresivo que opera sobre un vocabulario de tokens visuales discretos producidos por un tokenizador visual empaquetado en la misma release. Esta representación "Pixel as Code" permite que la apariencia raster se codifique como secuencia de tokens, de forma análoga a la generación de texto, y que el mismo sustrato pueda combinarse con estructuras explícitas (SVG, HTML/CSS, programas de plotting o marcado de documentos) en artefactos híbridos.

El identificador `nemotron_h` y el sufijo A3B sugieren una arquitectura de mezcla de expertos con aproximadamente 3B parámetros activos sobre 32,6B totales, aunque la model card no detalla la configuración de expertos, el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron etapas de RLHF o DPO. El framework global incorpora mecanismos de planificación (routing de familia de artefacto, representación y backend de renderizado), selección visual entre candidatos raster y auditorías de renderizado basadas en navegador con reparaciones dirigidas y checkpoints de artefacto. No se dispone de información sobre innovaciones de decodificación especulativa, atención lineal u otras optimizaciones de inferencia.

## Capacidades

- Generación de imágenes raster a partir de prompts de texto, incluyendo infografías ilustradas, composiciones con texto, retratos, tipografía estilizada e imágenes de producto.
- Codificación y decodificación mediante tokenizador visual discreto empaquetado con el modelo.
- Integración en un framework agéntico de creación visual con planificación de entregables y routing entre familias de artefactos.
- Selección visual entre múltiples candidatos raster generados.
- Soporte para artefactos híbridos que combinan imagen generada con estructura explícita (SVG, HTML/CSS, documentos).
- Auditoría de renderizado y reparación dirigida en flujos de creación basados en navegador (a nivel de framework).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.
- Modo thinking, visión de entrada o audio: no disponible.

## Casos de uso

- Generación de infografías para marketing: el modelo produce composiciones raster con texto integrado, adecuadas para piezas divulgativas donde se requiere control tipográfico y jerarquía visual dentro de una sola imagen.
- Creación de imágenes de producto para catálogos de comercio electrónico: a partir de descripciones textuales se generan renders estilizados que pueden seleccionarse entre varios candidatos mediante el mecanismo de selección visual del framework.
- Ilustración de artículos y blogs técnicos: el generador cubre paisajes, arquitectura, fauna y retratos, lo que permite producir cabeceras y figuras de acompañamiento sin salir del pipeline de publicación.
- Prototipado de material gráfico con texto: tipografía estilizada y carteles promocionales generados de forma autorregresiva, con la ventaja de que el framework puede auditar el resultado renderizado y solicitar reparaciones.
- Generación de figuras científicas y gráficos: dentro del framework VisualCreation, el modelo aporta la capa raster mientras los programas de plotting y el marcado estructurado aportan la parte editable, lo que resulta útil para publicaciones y presentaciones técnicas.
- Composición de artefactos híbridos para presentaciones: combinación de imágenes generadas con estructura HTML/CSS o SVG para producir diapositivas donde el contenido visual y el layout editable conviven en un mismo entregable.
- Exploración creativa por lotes: la galería pública del proyecto muestra conjuntos de imágenes con sus prompts y resoluciones originales, lo que facilita evaluar el estilo antes de integrarlo en un flujo de producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card referencia una sección de resultados y un PDF del paper, pero los valores numéricos no se incluyen en el material proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Con 32,6B parámetros totales y pesos en safetensors (repo de 133,2 GB, coherente con precisión de 16 bits o similar), la inferencia en precisión nativa requiere del orden de 65 GB o más de memoria, sin contar caché de tokens visuales ni overhead del runtime.
- GPU recomendadas: no especificadas por el autor. Por volumen de parámetros, el despliegue en precisión nativa encaja en A100 80 GB, H100 80 GB o configuraciones multi-GPU.
- GPU de consumo: no cabe en GPUs de consumo de 24 GB en precisión nativa; requeriría cuantización, y no se documentan formatos GGUF ni cuantizaciones oficiales.
- Opciones de despliegue: transformers con `trust_remote_code=True` (el modelo usa `custom_code` y arquitectura `nemotron_h`). Soporte en vLLM, llama.cpp, Ollama o TGI: no disponible en la información proporcionada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento ni especificaciones de modelos comparables de la misma categoría (generación de imágenes autorregresiva sobre tokens visuales discretos a escala de 30B).

## Limitaciones y advertencias

- Licencia NVIDIA propietaria: el enlace de licencia de la model card apunta a la NVIDIA OneWay Noncommercial License, lo que en principio restringe el uso comercial. Es imprescindible revisar el fichero LICENSE del repositorio antes de cualquier despliegue en producción.
- La release inicial cubre solo el generador de imágenes y el tokenizador visual; el resto del framework VisualCreation (harness, routing, auditoría de renderizado) se publica por fases, por lo que las capacidades agénticas descritas no están necesariamente disponibles en este repositorio.
- Riesgo de alucinación visual: como generador autorregresivo, puede producir texto ilegible o incoherente dentro de las imágenes, anatomías incorrectas y errores de composición, especialmente en escenas con muchos elementos.
- Sesgos: no se documentan en la información disponible; cabe esperar los sesgos propios de los datasets de imágenes a gran escala, sin que el autor detalle mitigaciones.
- Idiomas soportados: no disponibles, lo que impide garantizar calidad en texto renderizado dentro de imágenes para castellano u otras lenguas.
- Longitud de contexto y límites de resolución: no disponibles; condicionan el tamaño máximo de imagen y la complejidad de los prompts.
- Ausencia de cuantizaciones oficiales publicadas: dificulta el despliegue en hardware limitado y obliga a evaluar conversiones propias con el consiguiente riesgo de degradación.
- Requiere `trust_remote_code=True` en transformers, lo que implica ejecutar código del repositorio; conviene auditar la implementación antes de usarla en entornos sensibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nvidia/Nemotron-Labs-Image-30B-A3B
- Paper (PDF en el repositorio): https://huggingface.co/nvidia/Nemotron-Labs-Image-30B-A3B/resolve/main/paper.pdf
- Demo interactiva: https://bb7265b5a51ffd063d.gradio.live
- Galería del proyecto: https://fuxiaoliu-nemotron-labs-visualcreation-gallery.static.hf.space/index.html
- Galería de generación de imágenes: https://fuxiaoliu-nemotron-labs-visualcreation-gallery.static.hf.space/image-generation/index.html
- Licencia NVIDIA OneWay Noncommercial: https://developer.download.nvidia.com/licenses/NVIDIA-OneWay-Noncommercial-License-22Mar2022.pdf
- Referencias arXiv citadas en los tags: arXiv:2610.38095, arXiv:2606.15007, arXiv:2606.02800, arXiv:2503.15558, arXiv:2611.31358
