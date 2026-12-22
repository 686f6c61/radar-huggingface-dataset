# wallawalla47/Qwen3.8-Flash-Next-NVIDIA-NVFP4-QAD-Infernix

## Resumen

Qwen3.8-Flash-Next-NVIDIA-NVFP4-QAD-Infernix es un checkpoint cuantizado del modelo multimodal Qwen3.8-Flash-Next, derivado del artefacto NVFP4-QAD publicado por NVIDIA, empaquetado por el usuario wallawalla47 para su ejecución en Infernix, un motor de inferencia en C++/CUDA. El modelo base es una destilación con reconocimiento de cuantización (QAD) de Qwen3.8-Flash-Next, con una receta más agresiva que la versión NVFP4 estándar de NVIDIA, que cuantiza también los expertos compartidos y algunas proyecciones adicionales.

Se trata de un modelo de arquitectura Mixture-of-Experts (MoE) con 48 capas, 512 expertos enrutados por capa con top-10 activos, un experto compartido NVFP4 por capa, un drafter MTP (multi-token prediction) y capacidades de visión. El objetivo del empaquetado es ejecutar el modelo completo en una única GPU RTX 5090 de 32 GB, repartiendo los 24.576 expertos enrutados (63,3 GiB) entre una caché en VRAM y RAM del host fijada, con una tabla n-gram PLE de 52 GB leída desde un disco NVMe.

Es relevante porque demuestra una ruta práctica para servir modelos MoE multimodales de gran tamaño en hardware de consumo, combinando cuantización NVFP4/MXFP8, decodificación especulativa con MTP y una arquitectura de memoria jerárquica. El proyecto es trabajo de aficionado, generado en gran parte con asistencia de IA, y el autor advierte explícitamente de que puede estar incompleto.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE con MTP drafter y visión |
| Parámetros totales | no disponible (24.576 expertos enrutados, 63,3 GiB) |
| Parámetros activos | no disponible (top-10 de 512 expertos por capa) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | NVFP4 (expertos enrutados y compartidos), MXFP8 (proyecciones GDN, atención e indexer), BF16 (mixers, proyecciones PLE, mixer final, lm_head), FP8 (tabla n-gram PLE) |
| Idiomas soportados | no disponible |
| Licencia | nvidia-open-model-license (con Qwen Community License 1.0 incluida) |
| Formato de pesos | `.infernix` (3 partes, propietario de Infernix) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura MoE de 48 capas con 512 expertos enrutados por capa y top-10 activos, complementada con un experto compartido en NVFP4 por capa, un drafter MTP para decodificación especulativa y un codificador de visión. Según la model card, el checkpoint procede de 100 pasos de optimización de destilación con reconocimiento de cuantización (QAD) a partir de un profesor BF16 congelado. Respecto a la versión NVFP4 estándar de NVIDIA, la receta QAD cuantiza además los expertos compartidos a NVFP4 y las proyecciones GDN, de atención e indexer a MXFP8 (el indexer permanece congelado). La tabla n-gram PLE, el drafter MTP, la visión, los routers y el `lm_head` se mantienen congelados desde la versión NVFP4.

La conversión realizada por wallawalla47 es bit-exacta: los expertos NVFP4, las proyecciones MXFP8, los pesos BF16 y la tabla n-gram FP8 se conservan tal como los almacena el checkpoint original. En Infernix, el experto compartido NVFP4 se ejecuta como un registro de experto adicional por capa, residente en VRAM, utilizando la aritmética de 4 bits de los expertos enrutados. El motor reparte los expertos enrutados entre una caché en VRAM (expertos calientes) y RAM del host fijada (el resto), con parte del cálculo de los fallos de caché ejecutándose en CPU. El drafter MTP solo afecta a la velocidad: el modelo completo verifica cada borrador.

## Capacidades

- Generación de texto conversacional multi-turno.
- Procesamiento de imagen y texto (pipeline `image-text-to-text`).
- Razonamiento y matemáticas (capacidades esperables de la familia Qwen3.8, no detalladas en la información disponible).
- Generación de código (no detallado en la información disponible).
- Decodificación especulativa mediante drafter MTP integrado.
- Soporte de tool calling y agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles.
- Modo de razonamiento (etiquetas think): no disponible en la información proporcionada.

## Casos de uso

- Análisis de documentos con imágenes en local: el modelo acepta entradas de imagen y texto, por lo que puede extraer información de capturas, diagramas o documentos escaneados en un flujo conversacional, ejecutándose íntegramente en una RTX 5090.
- Asistente conversacional privado: al ejecutarse en hardware local sin dependencia de la nube, es adecuado para entornos donde los datos no pueden salir de la máquina, con conversaciones multi-turno gestionadas por el pipeline `image-text-to-text`.
- Experimentación con cuantización NVFP4 y QAD: el checkpoint permite evaluar en hardware Blackwell el efecto de la receta QAD de NVIDIA frente a la versión NVFP4 estándar, con conversión bit-exacta verificable mediante el informe `conversion.json`.
- Desarrollo de motores de inferencia: sirve como banco de pruebas para técnicas de memoria jerárquica (caché VRAM + RAM fijada + tabla n-gram en NVMe) y para validar decodificación especulativa con MTP en modelos MoE grandes.
- Evaluación comparativa de variantes cuantizadas: el autor publica una alternativa Dense8 con perplexidad 3,4385 frente a 3,4422 de este artefacto y velocidades de 254,0 y 269,4 tok/s frente a 249,4 y 250,8 tok/s, lo que permite comparar fidelidad y rendimiento entre recetas.
- Investigación sobre modelos multimodales MoE: útil para estudiar el comportamiento de expertos compartidos cuantizados a 4 bits y proyecciones MXFP8 en tareas de visión-lenguaje, siempre que se disponga de la tabla n-gram PLE y del motor Infernix actualizado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica que NVIDIA validó el checkpoint en GB300 con vLLM (MTP desactivado) y que no reporta una ganancia estadísticamente establecida de precisión sobre la misma receta sin QAD. Los únicos datos numéricos disponibles son de rendimiento del motor Infernix en una RTX 5090:

| Métrica | Este artefacto | Alternativa Dense8 |
|---|---|---|
| Perplexidad | 3,4422 | 3,4385 |
| Velocidad (tok/s, ejecución 1) | 249,4 | 254,0 |
| Velocidad (tok/s, ejecución 2) | 250,8 | 269,4 |

## Requisitos de hardware

- VRAM: 32 GB (RTX 5090) para la caché de expertos calientes, el experto compartido por capa y el resto de componentes residentes; los 24.576 expertos enrutados (63,3 GiB) se reparten entre VRAM y RAM del host fijada.
- RAM del host: no disponible la cifra exacta, pero debe alojar la porción de expertos que no cabe en VRAM (del orden de decenas de GiB).
- Almacenamiento: disco NVMe para la tabla n-gram PLE de 52 GB (volumen FP8 externo, no incluido en el repositorio).
- GPU recomendadas: RTX 5090 (32 GB, arquitectura Blackwell) es el objetivo declarado; no se mencionan otras GPU compatibles.
- Cabe en GPU de consumo: sí, en RTX 5090, con el esquema de memoria jerárquica descrito.
- Opciones de despliegue: exclusivamente Infernix (motor C++/CUDA del mismo autor), compilado desde GitHub `main` en el commit `eac2b3d8` o posterior, o una release de Windows posterior a `windows-2026.11.07`. Las builds anteriores fallan al cargar por la falta del parámetro `text/layers/0/moe/shared/gate`. No hay soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: aproximadamente 249-251 tok/s en RTX 5090 según las dos ejecuciones reportadas por el autor.

## Comparativa con modelos similares

| Modelo | Cuantización | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|
| Este artefacto (NVFP4-QAD-Infernix) | NVFP4 + MXFP8 + BF16 | NVIDIA Open Model License | Hugging Face, solo Infernix | Conversión bit-exacta, requiere volumen n-gram externo |
| Qwen3.8-Flash-Next-NVFP4-QAD (NVIDIA) | NVFP4 + BF16 | NVIDIA Open Model License | Hugging Face, validado en vLLM/GB300 | Checkpoint original; expertos compartidos en BF16 |
| Qwen3.8-Flash-Next-NVFP4 (NVIDIA) | NVFP4 + BF16 | NVIDIA Open Model License | Hugging Face | Receta menos agresiva, sin QAD en expertos compartidos |
| Qwen3.8-Flash-Next-NVFP4-QAD-Dense8-Infernix | NVFP4 + 8 bits en clases BF16 | NVIDIA Open Model License | Hugging Face, solo Infernix | Perplexidad 3,4385; 1,8 % y 7,4 % más rápido en dos ejecuciones |

No se dispone de datos de parámetros totales ni de contexto para establecer una comparación cuantitativa completa con alternativas de otros fabricantes.

## Limitaciones y advertencias

- El autor declara que el artefacto, la receta de conversión, el motor y la mayor parte de la model card se hicieron con IA (principalmente Claude Opus 5.5) y que es trabajo de aficionado, probablemente incompleto o no del todo preciso.
- Requiere un volumen n-gram PLE de 52 GB que no está en el repositorio; sin él el modelo no funciona correctamente.
- Dependencia estricta de una versión concreta de Infernix (commit `eac2b3d8` o posterior); builds antiguas se niegan a cargar el modelo.
- Solo funciona en el motor Infernix y en GPU Blackwell (RTX 5090); no es portable a vLLM, llama.cpp u otros runtimes.
- La licencia NVIDIA Open Model License impone restricciones de uso comercial que deben revisarse; se incluye además la Qwen Community License 1.0.
- NVIDIA no reporta ganancias de precisión estadísticamente significativas del QAD frente a la receta sin QAD, y no evaluó MTP sobre estos pesos.
- Idiomas soportados y longitud de contexto no están documentados en la información disponible.
- Riesgo de alucinación y sesgos: no hay evaluación publicada en la información proporcionada.
- El rendimiento depende críticamente del almacenamiento NVMe y de la RAM del host; el throughput de 249-251 tok/s corresponde a una configuración concreta y puede degradarse con cachés frías.

## Enlaces

- Hugging Face: https://huggingface.co/wallawalla47/Qwen3.8-Flash-Next-NVIDIA-NVFP4-QAD-Infernix
- Modelo base: https://huggingface.co/nvidia/Qwen3.8-Flash-Next-NVFP4-QAD
- Versión NVFP4 de NVIDIA: https://huggingface.co/nvidia/Qwen3.8-Flash-Next-NVFP4
- Volumen n-gram PLE: https://huggingface.co/Wallawalla47/Qwen3.8-Flash-Next-NVIDIA-NVFP4-Infernix/blob/main/Qwen3.8-Flash-Next-NVIDIA-NVFP4-Infernix.ngram
- Repositorio del volumen n-gram: https://huggingface.co/Wallawalla47/Qwen3.8-Flash-Next-NVIDIA-NVFP4-Infernix
- Alternativa Dense8: https://huggingface.co/Wallawalla47/Qwen3.8-Flash-Next-NVIDIA-NVFP4-QAD-Dense8-Infernix
- Motor Infernix: https://github.com/Wallawalla47/Infernix
- Licencia NVIDIA Open Model: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
