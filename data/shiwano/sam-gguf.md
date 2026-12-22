# shiwano/sam-gguf

## Resumen

`shiwano/sam-gguf` es un repositorio de conversiones a formato GGUF de dos modelos de segmentación de imágenes de Meta: Segment Anything (SAM ViT-B) y SAM 2.1 Hiera Tiny. El autor, shiwano, empaqueta los pesos originales en archivos GGUF F16 compatibles con `imaging.cpp`, una implementación en C/C++ orientada a ejecutar modelos de imagen en local sin depender de PyTorch ni de CUDA obligatoriamente. El repositorio incluye dos ficheros: `sam-vit-base-f16.gguf` (192,6 MiB) y `sam2.1-hiera-tiny-f16.gguf` (82,8 MiB).

El modelo resuelve el problema de la segmentación promptable: dado un punto o una caja dentro de una imagen, devuelve la máscara del objeto seleccionado. Es relevante porque permite ejecutar SAM y SAM 2.1 en entornos con recursos limitados (CPU, portátiles, dispositivos embebidos) mediante un runtime ligero, algo que las implementaciones de referencia en PyTorch no facilitan. La conversión mantiene los pesos lineales y convolucionales en F16 y deja sesgos, parámetros de normalización y embeddings posicionales en F32.

El dato de parámetros totales del Hub (95.384.192) corresponde al modelo base `facebook/sam-vit-base`. El repositorio no incluye pesos de un modelo lingüístico: son modelos de visión para segmentación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (SAM ViT-B) y Hiera (SAM 2.1 Hiera Tiny), con cabecera de predicción de máscaras |
| Parametros totales | 95.384.192 (metadatos del Hub, correspondientes a `facebook/sam-vit-base`); no disponible para `sam2.1-hiera-tiny` |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión); embeddings posicionales expandidos para entradas de 1024 × 1024 en SAM 2.1 |
| Tipos de cuantizacion | F16 (pesos lineales y convolucionales en F16; sesgos, normalización y embeddings posicionales en F32) |
| Idiomas soportados | no disponible (modelo de imagen, sin componente de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (GGML) |

## Arquitectura y entrenamiento

Los dos modelos son segmentadores de imágenes de la familia Segment Anything de Meta. `sam-vit-base` emplea un backbone Vision Transformer (ViT-B) con un codificador de prompts y una cabecera de máscaras; `sam2.1-hiera-tiny` usa un backbone Hiera jerárquico, más pequeño y eficiente. En esta conversión, SAM 2.1 incluye únicamente la ruta de imagen fija con una sola salida de máscara, sin la parte de vídeo del modelo original. Los embeddings posicionales de SAM 2.1 se expanden para entradas de 1024 × 1024.

No se dispone de información sobre el entrenamiento en esta ficha: los datos de entrenamiento, número de tokens o imágenes, composición del dataset y si hubo ajuste con RLHF o DPO corresponden a los modelos originales de Meta y no se detallan en la model card del repositorio de conversión. La conversión se realizó con los scripts `scripts/convert/sam.py` y `scripts/convert/sam2.py` de `imaging.cpp`, partiendo de los checkpoints originales de `facebook/sam-vit-base` y `facebook/sam2.1-hiera-tiny`.

## Capacidades

- Segmentación promptable de imágenes: genera máscaras del objeto seleccionado a partir de un punto positivo, puntos negativos y/o una caja delimitadora.
- Generación de máscaras (`mask-generation`) para una imagen dada.
- Soporte de prompts combinados: punto positivo, punto negativo y caja (`--point`, `--negative-point`, `--box` en la CLI de `imaging.cpp`).
- Ejecución en local mediante `imaging.cpp` sin dependencias de PyTorch.
- No es un modelo de lenguaje: no genera texto, no hace razonamiento simbólico, no soporta tool calling ni agentes.
- No soporta visión en el sentido de descripción de imágenes: solo segmentación.
- Capacidades multilingües: no aplica.

## Casos de uso

- Segmentación interactiva en herramientas de edición de imagen: el usuario hace clic en un objeto y el modelo devuelve la máscara; la CLI de `imaging.cpp` acepta puntos y cajas, lo que permite integrarlo en un editor ligero sin GPU dedicada.
- Eliminación de fondos y recorte automático en pipelines de procesado por lotes: con `sam2.1-hiera-tiny-f16.gguf` (82,8 MiB) se pueden procesar muchas imágenes en CPU con un consumo de memoria reducido.
- Anotación asistida de datasets de visión por computador: generar máscaras iniciales a partir de cajas o puntos para acelerar el etiquetado manual en proyectos de detección y segmentación.
- Segmentación en dispositivos con recursos limitados: los ficheros GGUF F16 permiten desplegar SAM en portátiles, Raspberry Pi o entornos sin CUDA usando `imaging.cpp`.
- Integración en aplicaciones de escritorio o móviles en C/C++: al no requerir Python ni PyTorch, el runtime se enlaza directamente en aplicaciones nativas.
- Análisis de imágenes médicas o industriales con selección por punto: el prompt de punto negativo permite excluir regiones no deseadas al segmentar lesiones o defectos.
- Prototipado rápido de flujos de segmentación: la CLI (`imaging-cli -m ... -i input.png -o output --point 128,96`) permite validar máscaras sin escribir código.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; por el tamaño de los ficheros, `sam-vit-base-f16.gguf` ocupa 192,6 MiB y `sam2.1-hiera-tiny-f16.gguf` 82,8 MiB en disco, por lo que la memoria necesaria en ejecución es del orden de unos cientos de MiB.
- GPU recomendadas: no disponible; el modelo está pensado para ejecutarse mediante `imaging.cpp`, que no exige GPU.
- Cabe en GPU de consumo: sí, por tamaño; cualquier GPU consumer con al menos ~1 GB de VRAM libre debería ser suficiente, aunque no se especifican requisitos mínimos.
- Opciones de despliegue: `imaging.cpp` (CLI `imaging-cli`); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un modelo de segmentación.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `shiwano/sam-gguf` (SAM ViT-B) | 95.384.192 | 1024 × 1024 (embeddings expandidos en SAM 2.1) | Segmentación promptable | Apache 2.0 | GGUF en Hugging Face |
| `shiwano/sam-gguf` (SAM 2.1 Hiera Tiny) | no disponible | 1024 × 1024 | Segmentación promptable (solo imagen) | Apache 2.0 | GGUF en Hugging Face |
| `facebook/sam-vit-base` | ~95 M | 1024 × 1024 | Segmentación promptable | Apache 2.0 | Pesos originales en Hugging Face |
| `facebook/sam2.1-hiera-tiny` | no disponible | 1024 × 1024 | Segmentación promptable (imagen y vídeo) | Apache 2.0 | Pesos originales en Hugging Face |

La diferencia principal frente a los modelos originales es el formato: GGUF para `imaging.cpp` frente a safetensors/PyTorch. La conversión de SAM 2.1 omite la ruta de vídeo y deja una sola salida de máscara.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no debe evaluarse por capacidades de texto, razonamiento o generación.
- La conversión de SAM 2.1 incluye solo la ruta de imagen fija con una única máscara de salida; no soporta seguimiento de vídeo ni múltiples máscaras.
- Los pesos están en F16 con sesgos y normalizaciones en F32; no se ofrecen cuantizaciones de menor precisión (Q4, Q8, etc.) en este repositorio.
- La licencia Apache 2.0 permite uso comercial, pero los pesos originales de Meta y la atribución deben respetarse según la model card.
- El repositorio tiene 110 descargas y 0 likes en el momento de la consulta; es un proyecto reciente y poco validado por la comunidad.
- No se han publicado benchmarks ni métricas de calidad de segmentación para estas conversiones concretas.
- El modelo depende de `imaging.cpp` con soporte para SAM 2.1; sin ese runtime los ficheros GGUF no son directamente utilizables en otros frameworks.
- Riesgo de alucinación: no aplica en el sentido de texto; en segmentación, el riesgo es devolver máscaras incorrectas cuando el prompt es ambiguo o el objeto es pequeño.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/shiwano/sam-gguf
- `imaging.cpp`: https://github.com/shiwano/imaging.cpp
- Segment Anything (Meta): https://github.com/facebookresearch/segment-anything
- SAM 2 (Meta): https://github.com/facebookresearch/sam2
- Modelo base `facebook/sam-vit-base`: https://huggingface.co/facebook/sam-vit-base
- Modelo base `facebook/sam2.1-hiera-tiny`: https://huggingface.co/facebook/sam2.1-hiera-tiny
- Paper Segment Anything: https://arxiv.org/abs/2304.02643
- Paper SAM 2: https://arxiv.org/abs/2408.00714
