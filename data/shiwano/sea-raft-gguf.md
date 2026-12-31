# shiwano/sea-raft-gguf

## Resumen

`shiwano/sea-raft-gguf` es una recopilación de pesos cuantizados en formato GGUF del modelo SEA-RAFT (Spring) para estimación de flujo óptico, publicada por el usuario shiwano en Hugging Face. No se trata de un modelo de lenguaje, sino de una red neuronal convolucional especializada en calcular el campo de movimiento denso entre dos imágenes RGB del mismo tamano, devolviendo desplazamientos en píxeles (`flow_x.npy` y `flow_y.npy`) a la resolución de entrada.

El repositorio deriva de dos checkpoints de la familia Tartan-C-T-TSKH-spring540x960 (variantes S y M, publicadas por `MemorySlices`) y está pensado para ejecutarse con `imaging.cpp`, un runtime escrito en C++ que consume GGUF/GGML. La conversión pliega las capas BatchNorm en los pesos y sesgos de convolución. El modelo M, que es el que aparece como base principal en los metadatos del Hub, tiene 19.644.164 parámetros y ocupa 74,9 MiB en F32 y 37,5 MiB en F16; la variante S ocupa 33,9 MiB en F32 y 17,0 MiB en F16.

Es relevante ahora por su carácter práctico: permite ejecutar un estimador de flujo óptico del estado del arte (SEA-RAFT, arXiv:2405.14793) en entornos sin PyTorch, con un único binario y pesos de decenas de megabytes, lo que facilita su integración en pipelines de vídeo, herramientas de postproducción o sistemas embebidos. El repositorio fue creado el 31 de diciembre de 2026 y no registra descargas ni likes en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red convolucional para estimación de flujo óptico (SEA-RAFT, familia RAFT); no es un transformer ni un MoE |
| Parametros totales | 19.644.164 (metadatos del Hub, correspondientes al checkpoint base M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión, no de texto) |
| Tipos de cuantizacion | F32 y F16 (no se publican variantes Q4/Q8 ni otras cuantizaciones de enteros) |
| Idiomas soportados | No disponible (modelo de visión, sin procesamiento de lenguaje) |
| Licencia | BSD 3-Clause |
| Formato de pesos | GGUF / GGML (compatible con imaging.cpp) |

## Arquitectura y entrenamiento

El modelo subyacente es SEA-RAFT (Simple, Efficient, Accurate RAFT), una arquitectura de estimación de flujo óptico presentada en el artículo arXiv:2405.14793 y desarrollada por el Princeton Vision & Learning Lab. El esquema es el de una red piramidal con extracción de características convolucionales, un módulo de correlación y un refinamiento iterativo del campo de flujo; la variante "Spring" corresponde a los checkpoints Tartan-C-T-TSKH-spring540x960 en resoluciones de entrenamiento de 540×960. Los pesos aquí publicados son conversiones de los checkpoints originales de `MemorySlices`, no un entrenamiento nuevo de shiwano.

No se dispone de detalles sobre el número de tokens o pares de imágenes usados en el entrenamiento, la composición del dataset (presumiblemente TartanAir y datasets sintéticos estándar de flujo óptico, aunque no consta en la información), ni sobre técnicas de ajuste como RLHF o DPO, que no aplican a este tipo de modelo. La conversión a GGUF pliega BatchNorm en convoluciones, una optimización estándar de inferencia que reduce operaciones en tiempo de ejecución. El número de iteraciones de refinamiento es configurable: S y M usan cuatro por defecto y la variante L reutiliza los pesos de M con doce iteraciones.

## Capacidades

- Estimación de flujo óptico denso entre dos imágenes RGB del mismo tamano.
- Salida en forma de dos arrays NumPy (`flow_x.npy`, `flow_y.npy`) con desplazamientos float32 en píxeles, positivos hacia la derecha y hacia abajo.
- Resolución de salida igual a la resolución de entrada (sin reescalado interno forzado).
- Dos variantes de precisión por checkpoint: F32 (recomendada por el autor) y F16.
- Dos escalas de modelo: S (33,9 MiB en F32) y M (74,9 MiB en F32).
- Número de iteraciones de refinamiento ajustable por línea de comandos (`--iterations`), con doce iteraciones para emular el comportamiento de la variante L.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente visual.

## Casos de uso

- Análisis de movimiento en vídeo: estimar el campo de flujo entre fotogramas consecutivos para tareas de seguimiento, estabilización o segmentación por movimiento, aprovechando la salida a resolución completa.
- Estabilización de vídeo y postproducción: usar `flow_x.npy` y `flow_y.npy` como entrada a un warping temporal para corregir vibraciones de cámara en material grabado a mano.
- Interpolación de fotogramas: a partir del flujo entre dos fotogramas adyacentes se pueden sintetizar fotogramas intermedios en pipelines de aumento de tasa de refresco.
- Sistemas de navegación y robótica ligera: estimación de egomovimiento en plataformas con recursos limitados, ejecutando un binario C++ sin dependencias de PyTorch.
- Extracción de características para visión por computador: el flujo óptico sirve de entrada a clasificadores de acciones, detección de anomalías o reconocimiento de gestos.
- Herramientas de escritorio o integración en el navegador vía WASM: al ser un GGUF de decenas de megabytes y con runtime en C++, cabe en aplicaciones cliente sin servidor GPU.
- Procesamiento por lotes de imágenes satelitales o de dron: cálculo de desplazamientos entre pares de imágenes de terreno en pipelines offline.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio no incluye cifras de métricas estándar de flujo óptico (EPE, Fl-all en KITTI o Sintel) ni comparaciones con otros métodos.

## Requisitos de hardware

- VRAM estimada: muy baja. El checkpoint M en F32 ocupa 74,9 MiB de pesos y el S 33,9 MiB; sumando activaciones y búferes de correlación para resoluciones de 540×960 o superiores, el consumo cabe holgadamente en menos de 1 GB de memoria.
- GPU recomendadas: no requiere GPU dedicada. Cualquier GPU con soporte CUDA o Vulkan (RTX 3060 en adelante, A100, H100) acelera la inferencia, pero el modelo es lo bastante pequeño para ejecutarse en CPU.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo moderna e incluso en iGPU; también en CPU.
- Opciones de despliegue: `imaging.cpp` (runtime oficial del repositorio, con `imaging-cli`), que soporta los tipos `sea-raft-s` y `sea-raft-m`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que están orientados a modelos de lenguaje.
- Latencia y throughput: no disponibles en la información proporcionada. El autor recomienda F32 sobre F16 para ambos checkpoints, lo que sugiere que la precisión reducida puede afectar a la calidad del flujo.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `shiwano/sea-raft-gguf` (este) | Flujo óptico (SEA-RAFT Spring) | 19,6 M (variante M) | No aplica | BSD 3-Clause | GGUF en HF, runtime imaging.cpp |
| `MemorySlices/Tartan-C-T-TSKH-spring540x960-M` | Flujo óptico (SEA-RAFT Spring) | ~19,6 M | No aplica | BSD 3-Clause | Safetensors en HF, requiere PyTorch |
| `MemorySlices/Tartan-C-T-TSKH-spring540x960-S` | Flujo óptico (SEA-RAFT Spring) | No disponible | No aplica | BSD 3-Clause | Safetensors en HF, requiere PyTorch |
| SEA-RAFT original (princeton-vl) | Flujo óptico | No disponible | No aplica | BSD 3-Clause | Código y pesos en GitHub, PyTorch |

La diferencia principal frente a los checkpoints originales es el formato y el runtime: este repositorio ofrece GGUF para `imaging.cpp`, mientras que los originales requieren PyTorch y safetensors. No se dispone de comparación de rendimiento numérico entre variantes.

## Limitaciones y advertencias

- Modelo de visión: no procesa texto, no tiene ventana de contexto lingüístico ni soporte multilingüe; cualquier uso como "LLM" sería un error de categoría.
- Requiere dos imágenes RGB del mismo tamano; no se documenta manejo de entradas de dimensiones distintas ni de imágenes en escala de grises.
- El autor recomienda F32 sobre F16 para ambos checkpoints, lo que indica que la variante F16 puede degradar la precisión del flujo en algunos casos.
- El repositorio no registra descargas ni likes y fue creado el mismo día de su actualización: es un artefacto reciente y poco validado por la comunidad.
- La licencia BSD 3-Clause permite uso comercial con atribución, pero obliga a conservar el aviso de copyright de Princeton Vision & Learning Lab (2024) y prohíbe usar el nombre de los titulares para promocionar productos derivados sin permiso.
- No se publican benchmarks ni métricas de precisión en la model card; no hay garantía documentada de calidad frente a los checkpoints originales.
- Depende de `imaging.cpp`, un proyecto del mismo autor; la compatibilidad futura con versiones del runtime no está garantizada.
- Riesgo de alucinación no aplica en el sentido habitual, pero sí existe riesgo de flujo erróneo en regiones ocluidas, texturas repetitivas o movimientos grandes, como en cualquier estimador de flujo óptico.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/shiwano/sea-raft-gguf
- Runtime imaging.cpp: https://github.com/shiwano/imaging.cpp
- Script de conversión: https://github.com/shiwano/imaging.cpp/blob/main/scripts/convert/sea_raft.py
- Checkpoint base S: https://huggingface.co/MemorySlices/Tartan-C-T-TSKH-spring540x960-S
- Checkpoint base M: https://huggingface.co/MemorySlices/Tartan-C-T-TSKH-spring540x960-M
- Artículo SEA-RAFT: https://arxiv.org/abs/2405.14793
- Código de referencia SEA-RAFT: https://github.com/princeton-vl/SEA-RAFT
