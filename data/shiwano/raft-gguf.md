# shiwano/raft-gguf

## Resumen

`shiwano/raft-gguf` es una cuantización en formato GGUF del modelo RAFT Small (C_T_V2), una red de estimación de flujo óptico (*optical flow*) para pares de imágenes, originalmente disponible en Torchvision. El modelo original fue desarrollado por Zachary Teed y Jia Deng (paper arXiv:2003.12039) y esta conversión la publica el usuario `shiwano` como parte del ecosistema de inferencia `imaging.cpp`.

La relevancia de esta ficha es acotada pero específica: no se trata de un modelo de lenguaje, sino de un modelo de visión clásico (estimación de desplazamiento denso píxel a píxel) empaquetado en GGUF para ejecutarse sin dependencias de PyTorch. Esto permite integrar flujo óptico en herramientas ligeras basadas en `imaging.cpp` con dos ficheros concretos: `raft-small-f32.gguf` (recomendado) y `raft-small-f16.gguf`.

El tamaño es pequeño (990.162 parámetros según los metadatos del Hub) y su licencia es BSD-3-Clause, lo que facilita su uso comercial. No dispone de pipeline declarado, no tiene idiomas soportados (no aplica o no disponible) y cuenta con 160 descargas en el momento de la consulta (creado el 23 de diciembre de 2026).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RAFT Small (C_T_V2), red convolucional recurrente con pirámide de correlación (arquitectura GGUF `raft-small`) |
| Parametros totales | 990.162 (según metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica: modelo de visión) |
| Tipos de cuantizacion | F32 (todos los pesos en F32); F16 (pesos de convolución redondeados a F16, sesgos en F32) |
| Idiomas soportados | no disponible (modelo de visión, no lingüístico) |
| Licencia | BSD 3-Clause |
| Formato de pesos | GGUF |
| Modelo base | hr16/RAFT-v2 (checkpoint `raft_small_C_T_V2-01064c6d.pth`, equivalente al de Torchvision) |
| Ficheros | `raft-small-f32.gguf`, `raft-small-f16.gguf` |
| Herramienta de inferencia | `imaging.cpp` (CLI: `imaging-cli`) |
| Entrada / salida | Dos imágenes de iguales dimensiones; salida `flow_x.npy` y `flow_y.npy` (float32, forma `(height, width, 1)` en píxeles; positivo a derecha y abajo) |
| Tamaño del repo | 0.0 GB (según metadatos del Hub) |

## Arquitectura y entrenamiento

RAFT (Recurrent All-Pairs Field Transforms) estima el flujo óptico denso entre dos imágenes mediante dos componentes: (1) un extractor de características convolucional que construye un mapa por píxel, del que se deriva un volumen de correlación *all-pairs* sobre el que se calcula una pirámide de correlación multiescala, y (2) un módulo iterativo recurrente (unidad de actualización tipo GRU) que refina de forma sucesiva el campo de flujo consultando la pirámide. La variante Small (`raft_small_C_T_V2`) mantiene este esquema con un backbone de menor capacidad que la versión grande.

Según la model card, los pesos derivan del modelo Torchvision RAFT Small C_T_V2 entrenado sobre FlyingChairs y FlyingThings3D. No se detalla en la información disponible el número exacto de iteraciones, tokens, esquema de supervisión adicional ni si hubo etapas de fine-tuning posteriores. La conversión a GGUF se realizó con el script `scripts/convert/raft.py` del repositorio `imaging.cpp`, partiendo del checkpoint `raft_small_C_T_V2-01064c6d.pth` con SHA-256 `01064c6dba73b0fc9fc8edf772248560a00a3acfd62ac6677e9eeebad9680e27`.

## Capacidades

- Estimación de flujo óptico forward denso de la primera imagen a la segunda.
- Salida en píxeles como dos canales float32 (`flow_x`, `flow_y`) de forma `(height, width, 1)`, con signo para dirección derecha/abajo.
- Procesamiento de pares de imágenes de idénticas dimensiones.
- Ejecución mediante `imaging.cpp` sin necesidad de PyTorch en el momento de inferencia.
- No dispone de generación de texto, tool calling, agentes, capacidades multilingües ni modos de razonamiento (es un modelo de visión).
- No se documentan capacidades de visión adicionales (detección, segmentación, etc.) más allá del flujo óptico.

## Casos de uso

- Medición de movimiento entre fotogramas consecutivos en vídeo: alimentar pares de frames a `imaging-cli` para obtener campos de flujo útiles en tareas de seguimiento y análisis de movimiento.
- Estabilización de vídeo: usar `flow_x.npy`/`flow_y.npy` para estimar desplazamientos globales y compensar jitter entre fotogramas.
- Interpolación de fotogramas: emplear el flujo como base para generar frames intermedios entre dos imágenes dadas.
- Registro de imágenes médicas o satelitales: alinear pares de imágenes de iguales dimensiones y obtener un mapa de deformación por píxel.
- Análisis de movimiento en vigilancia o vídeo aéreo: cuantificar desplazamientos de objetos entre capturas sucesivas.
- Pipelines de visión en C++ sin dependencias de PyTorch: integrar el modelo con `imaging.cpp` en herramientas ligeras y de bajo consumo (F16 reduce el tamaño de los pesos convolucionales).
- Prototipado de flujo óptico en entornos con recursión limitada de memoria: usar el modelo con imágenes de resolución moderada, ya que la pirámide de correlación crece de forma cuadrática con el número de píxeles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada. El modelo tiene 990.162 parámetros y el repo se reporta como 0.0 GB; el consumo dominante será la memoria de la pirámide de correlación, que crece de forma cuadrática con el número de píxeles.
- GPU recomendadas: no disponible. Por tamaño de pesos, debería poder ejecutarse en GPUs consumer (p. ej. RTX 3060, RTX 4090) o incluso en CPU, aunque la información disponible no lo confirma.
- Cabe en GPU consumer: no confirmado explícitamente; la limitación real será la resolución de imagen y la memoria de la pirámide de correlación.
- Opciones de despliegue: `imaging.cpp` (CLI `imaging-cli -m <fichero.gguf> -i first.png --next second.png -o output`). No se documenta soporte en vLLM, llama.cpp, Ollama o TGI (son modelos orientados a lenguaje y no aplican).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Tipo | Formato | Licencia | Estado en esta ficha |
|---|---|---|---|---|---|
| RAFT Small (shiwano/raft-gguf) | 990.162 | Flujo óptico | GGUF | BSD 3-Clause | Ficha actual |
| RAFT-v2 (hr16/RAFT-v2) | no disponible | Flujo óptico | PyTorch `.pth` | BSD 3-Clause (según repo base) | Modelo base |
| RAFT Small en Torchvision | no disponible | Flujo óptico | PyTorch | BSD 3-Clause | Implementación y pesos originales |

No hay más alternativas comparables en la información proporcionada.

## Limitaciones y advertencias

- Es un modelo de visión, no de lenguaje: no aplican benchmarks de texto/razonamiento y no implementa las capacidades habituales de LLMs.
- El modelo estima flujo forward de la primera a la segunda imagen; no proporciona flujo backward salvo que se ejecute en el orden inverso.
- La pirámide de correlación consume memoria de forma cuadrática con el número de píxeles, por lo que imágenes grandes pueden agotar memoria.
- Las salidas son arrays `.npy` float32; su manejo requiere lectura con NumPy u homólogo, no es texto.
- La versión F16 redondea los pesos de convolución a F16 manteniendo sesgos en F32; la model card recomienda F32 como opción principal.
- La licencia BSD 3-Clause permite uso comercial con atribución y sin usar el nombre de los autores para promoción; revisar los términos exactos del fichero `LICENSE` del repositorio base.
- No se proporcionan idiomas soportados ni pipeline en el Hub, por lo que no hay garantías documentadas sobre escenarios distintos al flujo óptico.
- Riesgo de sesgos y alucinaciones: no disponible en la información proporcionada; el modelo puede degradarse en dominios alejados de FlyingChairs/FlyingThings3D.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/shiwano/raft-gguf
- Modelo base: https://huggingface.co/hr16/RAFT-v2
- Checkpoint base documentado: https://huggingface.co/hr16/RAFT-v2/blob/eaa9b8025e8af899e64b1c72f38bc3c74e54b711/raft_small_C_T_V2-01064c6d.pth
- Herramienta `imaging.cpp`: https://github.com/shiwano/imaging.cpp
- Paper RAFT: https://arxiv.org/abs/2003.12039
- Implementación en Torchvision: https://github.com/pytorch/vision/blob/78839c2b06c83c6cfb5c4da692ffb331bbd4c4cc/torchvision/models/optical_flow/raft.py
- Checkpoint de Torchvision: https://download.pytorch.org/models/raft_small_C_T_V2-01064c6d.pth
