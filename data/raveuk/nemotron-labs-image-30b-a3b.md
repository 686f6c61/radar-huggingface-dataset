# rAVEUK/Nemotron-Labs-Image-30B-A3B

## Resumen

Nemotron-Labs-Image-30B-A3B es el componente de generación de imágenes raster del framework Nemotron-Labs-VisualCreation, desarrollado por NVIDIA Labs. Se trata de un modelo autorregresivo de generación de imágenes que opera sobre tokens visuales discretos, integrado en un sistema agéntico más amplio denominado "Pixel as Code" que unifica la representación de apariencia (tokens visuales aprendidos) con la de estructura (programas explícitos como SVG, HTML/CSS o código de plotting).

El problema que aborda es la creación de artefactos visuales expresivos y editables: imágenes raster, páginas web, presentaciones, documentos, gráficos y figuras científicas. El modelo publicado aquí cubre específicamente el generador de imágenes raster y su tokenizador visual empaquetado, mientras que el resto del harness (enrutado, auditoría visual, reparación dirigida) forma parte del framework completo.

Con 32.634.904.896 parámetros totales según los pesos en safetensors y una arquitectura de tipo `nemotron_h` con atención híbrida (MoE, dado el sufijo A3B que indica aproximadamente 3 mil millones de parámetros activos), el modelo se distribuye bajo licencia NVIDIA no comercial. Su relevancia radica en el enfoque de generación visual agéntica con verificación mediante renderizado, una alternativa a los modelos de difusión puros para tareas donde la fidelidad del texto y la estructura son críticas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Nemotron híbrida (`nemotron_h`), autorregresiva sobre tokens visuales discretos; MoE según el sufijo A3B |
| Parámetros totales | 32.634.904.896 |
| Parámetros activos | aproximadamente 3B (inferido del sufijo A3B; no confirmado en la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | NVIDIA OneWay Noncommercial License (nvidia-license) |
| Formato de pesos | safetensors |
| Pipeline | text-to-image |
| Librería | transformers |
| Tamaño del repositorio | 133,2 GB |
| Descargas | 43 |
| Fecha de creación | 2026-11-30 |

## Arquitectura y entrenamiento

El modelo se apoya en la arquitectura `nemotron_h`, una familia híbrida de NVIDIA que combina capas de atención con mecanismos de estado recurrente o atención lineal, y emplea un diseño de mezcla de expertos (MoE) con aproximadamente 3 mil millones de parámetros activos sobre un total de 32,6 mil millones. La generación de imágenes se realiza de forma autorregresiva sobre tokens visuales discretos producidos por un tokenizador visual empaquetado con el modelo, en lugar de emplear un proceso de difusión. Esta elección permite integrar la generación de imágenes dentro de un mismo bucle autorregresivo que el resto del harness utiliza para producir código estructurado.

El framework completo, descrito en el paper asociado, articula tres fases: planificación del entregable (selección de familia de artefacto, representación y backend de renderizado), generación (tokens visuales para raster, programas explícitos para estructura) e inspección visual (selección entre candidatos raster, comprobaciones del renderizador y auditorías visuales que asignan reparaciones dirigidas). No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Generación de imágenes raster autorregresiva a partir de prompts de texto, incluyendo infografías ilustradas, composiciones ricas en texto, retratos, tipografía estilizada e imágenes de producto.
- Generación de texto integrado en la imagen con fidelidad tipográfica, uno de los puntos fuertes que el framework destaca en su showcase.
- Soporte de resolución variable mediante conjuntos de resoluciones, según la galería de ejemplos.
- Integración en un framework agéntico con enrutado de peticiones, contrato de layout para artefactos estructurados e híbridos, y auditoría visual basada en renderizado.
- Capacidad de producir artefactos híbridos que combinan imágenes generadas con estructura explícita (SVG, HTML/CSS, código de plotting, marcado de documentos).
- Selección visual entre candidatos raster mediante inspección de la evidencia renderizada.
- No se dispone de información sobre soporte de tool calling, capacidades multilingües, modo de razonamiento extendido ni entrada multimodal (visión o audio) en la información proporcionada.

## Casos de uso

- Generación de infografías para marketing: el modelo produce composiciones raster con texto legible integrado, adecuadas para materiales promocionales donde la tipografía correcta es crítica y los modelos de difusión convencionales suelen fallar.
- Creación de imágenes de producto para comercio electrónico: la generación autorregresiva sobre tokens visuales permite controlar la composición y el texto de etiquetas, integrándose en pipelines de catálogo que requieren coherencia entre imagen y copy.
- Prototipado de páginas web y presentaciones: dentro del framework VisualCreation, el modelo aporta la capa raster de artefactos híbridos, mientras el harness genera el HTML/CSS o el marcado de la presentación y verifica el resultado mediante renderizado en navegador.
- Figuras científicas y gráficos: el sistema puede combinar plotting programático con elementos raster generados, y la auditoría visual del harness detecta desalineaciones o texto ilegible antes de entregar el artefacto.
- Generación de tipografía estilizada y cartelería: útil para diseño gráfico asistido donde se requiere texto renderizado con estilos concretos y el modelo puede iterar sobre candidatos seleccionados visualmente.
- Retratos e ilustración editorial: generación de imágenes de personas y escenas para publicaciones, con la posibilidad de seleccionar entre múltiples candidatos raster mediante la inspección visual del harness.
- Documentos con contenido visual: creación de informes y documentos donde el modelo aporta las figuras raster mientras el harness estructura el marcado y valida el layout renderizado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 32,6 mil millones de parámetros totales y pesos en safetensors (probablemente bf16), se requieren del orden de 65 GB solo para los pesos, más overhead de activaciones y KV cache; el repositorio completo ocupa 133,2 GB, lo que sugiere pesos en precisión de 32 bits o múltiples formatos.
- GPU recomendadas: para inferencia en precisión completa o bf16 se necesita al menos una A100 80GB o H100 80GB; un despliegue multi-GPU con tensor parallelism también es viable.
- En GPU de consumo: no cabe en tarjetas de 24 GB (RTX 4090) sin cuantización agresiva; con cuantización a 4 bits podría aproximarse a los 20-25 GB, aunque no se dispone de información confirmada sobre formatos GGUF o cuantizaciones oficiales.
- Opciones de despliegue: al usar la librería transformers con código personalizado (`custom_code`), el despliegue requiere `trust_remote_code=True`; no se dispone de confirmación de soporte en vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles. La generación autorregresiva de tokens visuales suele ser más lenta por imagen que la difusión de pocos pasos, pero no hay cifras publicadas en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nemotron-Labs-Image-30B-A3B | 32,6B totales, ~3B activos | no disponible | Autorregresivo sobre tokens visuales, framework agéntico | NVIDIA no comercial | Hugging Face |
| Modelos de difusión texto-a-imagen de gran escala (p. ej. FLUX, SD3) | variable (típicamente 8-12B) | N/A (difusión) | Difusión latente | variable (a menudo permisiva) | Hugging Face, APIs |
| Modelos autorregresivos de imagen tipo Chameleon o Emu | 7-34B | variable | Tokens visuales discretos | variable | Hugging Face |

No se dispone de datos de benchmarks que permitan una comparación cuantitativa con alternativas. La comparativa se limita a características estructurales.

## Limitaciones y advertencias

- Licencia NVIDIA OneWay Noncommercial: restringe el uso comercial; cualquier despliegue en producción con fines lucrativos requiere licencia adicional de NVIDIA.
- El modelo es solo el componente de generación raster del framework VisualCreation; las capacidades agénticas completas (enrutado, auditoría, reparación) dependen del harness, que puede no estar incluido en este repositorio.
- Riesgo de alucinación visual: como modelo autorregresivo, puede generar texto ilegible o incoherente en composiciones complejas, especialmente con prompts largos o densos en texto.
- Sesgos conocidos: no documentados en la información proporcionada; cabe esperar los sesgos típicos de los datasets de imágenes web a gran escala.
- Idiomas soportados: no disponibles; el rendimiento en prompts en castellano no está verificado.
- Requiere `trust_remote_code=True` por el código personalizado, lo que implica ejecutar código del autor del modelo.
- El repositorio tiene 43 descargas y 0 likes, lo que sugiere validación comunitaria muy limitada; no hay evidencia independiente de robustez en producción.
- Longitud de contexto no disponible, lo que impide evaluar su idoneidad para prompts muy detallados o conversaciones multi-turno.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rAVEUK/Nemotron-Labs-Image-30B-A3B
- Repositorio original de NVIDIA: https://huggingface.co/nvidia/Nemotron-Labs-Image-30B-A3B
- Paper (PDF): https://huggingface.co/nvidia/Nemotron-Labs-Image-30B-A3B/resolve/main/paper.pdf
- Galería VisualCreation: https://fuxiaoliu-nemotron-labs-visualcreation-gallery.static.hf.space/index.html
- Galería de generación de imágenes: https://fuxiaoliu-nemotron-labs-visualcreation-gallery.static.hf.space/image-generation/index.html
- Licencia NVIDIA OneWay Noncommercial: https://developer.download.nvidia.com/licenses/NVIDIA-OneWay-Noncommercial-License-22Mar2022.pdf
- arXiv 2610.38095: https://arxiv.org/abs/2610.38095
- arXiv 2606.15007: https://arxiv.org/abs/2606.15007
- arXiv 2606.02800: https://arxiv.org/abs/2606.02800
- arXiv 2503.15558: https://arxiv.org/abs/2503.15558
- arXiv 2611.31358: https://arxiv.org/abs/2611.31358
