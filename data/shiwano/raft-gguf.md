# shiwano/raft-gguf

## Resumen

`shiwano/raft-gguf` es un repositorio de pesos cuantizados en formato GGUF del modelo RAFT Small (C_T_V2) de estimación de flujo óptico, originalmente implementado en Torchvision y entrenado sobre FlyingChairs y FlyingThings3D. Lo publica el usuario shiwano como adaptación para `imaging.cpp`, una implementación en C++ de modelos de visión que permite ejecutar el modelo fuera del ecosistema PyTorch.

El modelo resuelve el problema de estimación de flujo óptico denso entre dos imágenes de iguales dimensiones: calcula el desplazamiento por píxel de la primera imagen a la segunda, devolviendo dos arrays float32 (`flow_x.npy` y `flow_y.npy`) de forma (alto, ancho, 1) en píxeles. Es relevante porque permite desplegar RAFT en entornos ligeros (C++ sin dependencias de PyTorch) mediante el formato GGUF, aunque el repositorio no tiene descargas ni likes y su tamaño es de 0.0 GB.

El modelo base es `hr16/RAFT-v2`, derivado del checkpoint oficial `raft_small_C_T_V2-01064c6d.pth` de Torchvision. Los metadatos del Hub indican 990.162 parámetros de pesos completos. No es un modelo de lenguaje: no tiene pipeline de texto, ni idiomas, ni ventana de contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RAFT Small (C_T_V2), red convolucional recurrente con pirámide de correlación (optical flow) |
| Parametros totales | 990.162 (según metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; entrada de dos imágenes) |
| Tipos de cuantizacion | F16 (pesos de convolución redondeados a F16; sesgos en F32) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | BSD 3-Clause |
| Formato de pesos | GGUF (arquitectura `raft-small`) |

## Arquitectura y entrenamiento

RAFT (Recurrent All-Pairs Field Transforms) es una arquitectura de estimación de flujo óptico que combina un extractor de características convolucional, una pirámide de correlación de todos los pares y un módulo de actualización recurrente que refina iterativamente el campo de flujo. La variante Small (C_T_V2) es la versión reducida del modelo original de Teed y Deng (arXiv:2003.12039), implementada en Torchvision.

Según la model card, el modelo fue entrenado sobre FlyingChairs y FlyingThings3D. La conversión a GGUF se realiza con el script `scripts/convert/raft.py` del repositorio `imaging.cpp`, redondeando los pesos de convolución a F16 y manteniendo los sesgos en F32. El checkpoint original `raft_small_C_T_V2-01064c6d.pth` tiene SHA-256 `01064c6dba73b0fc9fc8edf772248560a00a3acfd62ac6677e9eeebad9680e27`, y el GGUF resultante `raft-small-f16.gguf` tiene SHA-256 `0546ee997f8e44c5da4c538a5cf17edc73a6f9e0c14a5187cae1decbd99b0904`.

## Capacidades

- Estimación de flujo óptico denso entre dos imágenes de iguales dimensiones (desplazamiento directo de la primera a la segunda).
- Salida en dos arrays float32 (`flow_x.npy`, `flow_y.npy`) de forma (alto, ancho, 1) en píxeles; valores positivos apuntan a la derecha y hacia abajo respectivamente.
- Ejecución mediante `imaging.cpp` con el binario `imaging-cli`, sin dependencias de PyTorch en inferencia.
- No soporta generación de texto, razonamiento, código, matemáticas, visión general, tool calling, agentes ni capacidades multilingües.
- No dispone de modo thinking ni de otras capacidades especiales más allá del flujo óptico.

## Casos de uso

- Estimación de movimiento en vídeo: dado un par de fotogramas consecutivos, el modelo devuelve el campo de flujo por píxel, útil para análisis de movimiento, seguimiento de objetos y estabilización.
- Interpolación de fotogramas: el flujo forward entre dos imágenes permite sintetizar fotogramas intermedios en pipelines de vídeo.
- Odometría visual y robótica: el flujo denso entre imágenes consecutivas sirve como entrada para estimar movimiento de cámara o de robots en entornos con recursos limitados.
- Procesamiento en C++ embebido: al estar en GGUF y ejecutarse con `imaging.cpp`, se puede integrar en aplicaciones nativas sin arrastrar PyTorch ni CUDA, por ejemplo en sistemas de visión industrial.
- Análisis de deformación en imágenes médicas o industriales: el campo de desplazamiento por píxel permite medir deformaciones entre dos capturas de la misma escena.
- Prototipado de pipelines de visión: el comando `imaging-cli -m raft-small-f16.gguf -i first.png --next second.png -o output` permite obtener flujos en un paso para validar algoritmos antes de portarlos a producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el modelo tiene 990.162 parámetros, por lo que el peso en F16 es de aproximadamente 2 MB, pero la memoria de trabajo la domina la pirámide de correlación, que según la model card crece de forma cuadrática con el número de píxeles.
- GPU recomendadas: no disponible; el modelo es lo suficientemente pequeño para ejecutarse en CPU, pero no se especifican GPU concretas (A100, H100, RTX 4090, etc.).
- Cabe en GPU consumer: previsiblemente sí por tamaño de pesos, aunque no se confirma en la información disponible.
- Opciones de despliegue: `imaging.cpp` mediante el binario `imaging-cli`; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| shiwano/raft-gguf (RAFT Small C_T_V2) | 990.162 | no aplica | Flujo óptico | BSD 3-Clause | GGUF para imaging.cpp |
| hr16/RAFT-v2 (modelo base) | no disponible | no aplica | Flujo óptico | BSD 3-Clause | Checkpoint PyTorch (.pth) |
| Torchvision RAFT Small C_T_V2 | no disponible | no aplica | Flujo óptico | BSD 3-Clause | PyTorch/Torchvision |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona y no soporta tool calling ni agentes.
- El consumo de memoria de la pirámide de correlación crece de forma cuadrática con el número de píxeles, lo que limita la resolución práctica de las imágenes de entrada.
- Requiere que las dos imágenes tengan exactamente las mismas dimensiones.
- Los pesos de convolución se redondean a F16 durante la conversión, lo que puede introducir una pérdida de precisión frente al checkpoint original en F32.
- La licencia BSD 3-Clause permite uso comercial, pero exige conservar el aviso de copyright y la cláusula de no endorsamiento.
- El repositorio no tiene descargas ni likes y su tamaño es de 0.0 GB, por lo que la disponibilidad y el mantenimiento no están contrastados.
- No se especifican sesgos conocidos, riesgos de alucinación ni limitaciones de idioma porque no aplican a un modelo de flujo óptico.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/shiwano/raft-gguf
- Modelo base: https://huggingface.co/hr16/RAFT-v2
- Checkpoint original: https://huggingface.co/hr16/RAFT-v2/blob/eaa9b8025e8af899e64b1c72f38bc3c74e54b711/raft_small_C_T_V2-01064c6d.pth
- Checkpoint Torchvision: https://download.pytorch.org/models/raft_small_C_T_V2-01064c6d.pth
- Repositorio imaging.cpp: https://github.com/shiwano/imaging.cpp
- Implementación Torchvision de RAFT: https://github.com/pytorch/vision/blob/78839c2b06c83c6cfb5c4da692ffb331bbd4c4cc/torchvision/models/optical_flow/raft.py
- Paper RAFT: https://arxiv.org/abs/2003.12039
