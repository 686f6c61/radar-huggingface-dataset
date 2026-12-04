# zunhai/QuantStream3D-STream3R

## Resumen

QuantStream3D-STream3R es un checkpoint del modelo STream3R adaptado mediante la tecnica QuantStream3D, presentada en el articulo "QuantStream3D: Geometry-Aligned Low-Bit KV Cache Quantization for Streaming Visual Geometry Transformers" (arXiv:2611.27901). Lo desarrolla Zunhai Su y colaboradores, y su objetivo es permitir percepcion 3D en streaming (profundidad, pose de camara y reconstruccion 3D) manteniendo la memoria KV del transformer en precision predominantemente de 2 bits sin degradar la calidad geometrica.

El modelo parte del backbone STream3R de yslan y aplica una politica mixta de cuantizacion KV de 2 y 4 bits guiada por geometria, combinada con destilacion consciente de cuantizacion alineada con la geometria. Esto resuelve el problema de que la cuantizacion KV de bajo bit destruye la evidencia entre vistas necesaria para tareas de geometria visual, algo que tecnicas genericas como KIVI o QuaRot no logran preservar.

Con aproximadamente 1.190 millones de parametros y un repositorio de 4,8 GB en cinco shards safetensors, el checkpoint es relevante para quienes necesitan procesar secuencias de imagenes RGB en streaming con memoria reducida en GPUs NVIDIA, aunque su licencia S-Lab 1.0 restringe el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de geometria visual en streaming (backbone STream3R) con cuantizacion KV mixta 2/4 bits |
| Parametros totales | 1.190.596.120 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | KV cache en 2 bits (estados historicos de atencion global) y 4 bits (primer frame o atencion global en capa 14); pesos en precision nativa |
| Idiomas soportados | en (ingles; el modelo procesa imagenes, no texto) |
| Licencia | S-Lab License 1.0 (solo uso no comercial) |
| Formato de pesos | safetensors (cinco shards, ~4,76 GB) |

## Arquitectura y entrenamiento

El modelo se basa en STream3R, un transformer de geometria visual disenado para percepcion 3D en streaming sobre secuencias de imagenes RGB. QuantStream3D introduce dos componentes principales. El primero es una cuantizacion KV de precision mixta guiada por geometria: combina cuantizacion por canal de K/V con una rotacion de Hadamard emparejada Q/K; los estados historicos de atencion global ordinarios se almacenan en 2 bits, mientras que las escrituras del primer frame o de la atencion global en la capa 14 se conservan en 4 bits para preservar evidencia entre vistas sensible.

El segundo componente es una destilacion consciente de cuantizacion alineada con la geometria: los bloques transformer y las cabezas de geometria se adaptan conjuntamente sobre historial cuantizado generado por el propio estudiante. El checkpoint se entreno con 2.000 actualizaciones usando clips cronologicos de diez vistas de los datasets MVS-Synth y PointOdyssey-TRAIN. La configuracion de 2/4 bits describe unicamente la KV cache en tiempo de ejecucion; los pesos del modelo mantienen su precision nativa.

## Capacidades

- Estimacion de profundidad en streaming a partir de secuencias de imagenes RGB.
- Estimacion de pose de camara por frame.
- Reconstruccion 3D y generacion de nubes de puntos (exportacion a PLY).
- Prediccion de mapas de confianza junto con profundidad y pose.
- Procesamiento de secuencias de multiples vistas con memoria KV comprimida a 2/4 bits.
- Inferencia con backend Triton (GPU NVIDIA, Linux) o backend torch de referencia.
- No soporta generacion de texto, tool calling, agentes ni capacidades multilingues de lenguaje natural; es un modelo puramente de vision y geometria.

## Casos de uso

- Reconstruccion 3D en streaming desde video: procesar directorios de imagenes RGB ordenadas cronologicamente para obtener nubes de puntos y trayectorias de camara, aprovechando la KV cache de bajo bit para secuencias largas con memoria limitada.
- Robotica movil y navegacion: estimar profundidad y pose de camara en tiempo real desde una camara monocular, con memoria reducida que permite ejecutar en GPUs de gama media.
- Digitalizacion de escenas: generar reconstrucciones 3D densas de entornos capturados con video, exportando mallas o nubes de puntos para modelado posterior.
- Realidad aumentada y virtual: estimar geometria de la escena por frame para anclar objetos virtuales con pose de camara consistente.
- Analisis de video en dispositivos con VRAM limitada: la cuantizacion KV de 2/4 bits reduce el coste de memoria frente al modelo original, permitiendo secuencias mas largas en el mismo hardware.
- Investigacion en cuantizacion de modelos de vision: servir como referencia reproducible para comparar tecnicas de cuantizacion KV en transformers de geometria visual.

## Benchmarks y rendimiento

Resultados representativos del articulo para el backbone STream3R (menor es mejor; distancias en metros):

| Metodo | TUM ATE ↓ | NeuralRGBD accuracy ↓ | NeuralRGBD completeness ↓ |
|---|---:|---:|---:|
| Original | 0,0258 | 0,065 | 0,034 |
| KIVI (2 bits) | 0,0608 | 0,133 | 0,152 |
| QuaRot (2 bits) | 0,0509 | 0,139 | 0,126 |
| QuantStream3D (2/4 bits) | 0,0259 | 0,065 | 0,046 |

QuantStream3D mantiene practicamente el rendimiento del modelo original en TUM ATE y NeuralRGBD accuracy, con una ligera perdida en completeness (0,046 frente a 0,034), superando claramente a KIVI y QuaRot en cuantizacion de 2 bits. El articulo evalua dos backbones en cinco benchmarks; consultese el paper para resultados completos y ajustes de las lineas base.

## Requisitos de hardware

- VRAM estimada: los pesos ocupan unos 4,76 GB en precision nativa; la KV cache cuantizada a 2/4 bits reduce el consumo adicional, aunque la cifra exacta depende de la longitud de la secuencia y no esta disponible.
- GPU recomendadas: NVIDIA con soporte CUDA; el backend Triton requiere Linux y GPU NVIDIA. No se especifican modelos concretos en la informacion disponible.
- GPU de consumo: con ~4,76 GB de pesos, es plausible en GPUs consumer con 8 GB o mas, aunque no se confirma oficialmente.
- Opciones de despliegue: scripts oficiales del repositorio GitHub (examples/infer_stream3r.py) con backend Triton o torch; no se menciona soporte de vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | TUM ATE ↓ | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| QuantStream3D-STream3R | ~1,19 B | no disponible | 0,0259 | S-Lab 1.0 (no comercial) | Hugging Face |
| STream3R (original) | no disponible | no disponible | 0,0258 | S-Lab 1.0 (no comercial) | Hugging Face (yslan/STream3R) |
| QuantStream3D-StreamVGGT | no disponible | no disponible | no disponible | no disponible | Hugging Face (zunhai/QuantStream3D-StreamVGGT) |

La comparativa directa con KIVI y QuaRot se recoge en la tabla de benchmarks; ambos son metodos de cuantizacion KV de 2 bits aplicados sobre el mismo backbone, no modelos independientes.

## Limitaciones y advertencias

- Licencia S-Lab 1.0: uso exclusivamente no comercial; cualquier despliegue comercial requiere autorizacion adicional.
- El modelo es de vision y geometria; no genera texto ni soporta tool calling, agentes o conversacion.
- Solo idioma ingles declarado; no aplica procesamiento de lenguaje natural multilingue.
- La cuantizacion KV de 2 bits puede degradar la precision geometrica en escenas con oclusiones o movimientos rapidos; el articulo reporta una perdida en completeness de NeuralRGBD (0,046 frente a 0,034 del original).
- Requiere Linux y GPU NVIDIA CUDA para el backend Triton; el backend torch es mas lento y solo de referencia.
- Riesgo de alucinacion geometrica en regiones sin textura o con poca evidencia entre vistas.
- El checkpoint se entreno con solo 2.000 actualizaciones sobre MVS-Synth y PointOdyssey-TRAIN; puede generalizar peor a dominios muy distintos.
- No se publican datos de sesgos, latencia ni requisitos exactos de VRAM.

## Enlaces

- Hugging Face: https://huggingface.co/zunhai/QuantStream3D-STream3R
- Modelo base STream3R: https://huggingface.co/yslan/STream3R
- Checkpoint StreamVGGT: https://huggingface.co/zunhai/QuantStream3D-StreamVGGT
- Paper: https://arxiv.org/abs/2611.27901
- GitHub: https://github.com/ZunhaiSu/QuantStream3D
- Repositorio upstream STream3R: https://github.com/NIRVANALAN/STream3R
- Licencia: https://huggingface.co/zunhai/QuantStream3D-STream3R/blob/main/LICENSE.txt
- Guia de checkpoints: https://github.com/ZunhaiSu/QuantStream3D/blob/main/docs/CHECKPOINTS.md
- Compatibilidad: https://github.com/ZunhaiSu/QuantStream3D/blob/main/docs/COMPATIBILITY.md
- Evaluacion: https://github.com/ZunhaiSu/QuantStream3D/blob/main/docs/EVALUATION.md
- Avisos de terceros: https://github.com/ZunhaiSu/QuantStream3D/blob/main/THIRD_PARTY_NOTICES.md
