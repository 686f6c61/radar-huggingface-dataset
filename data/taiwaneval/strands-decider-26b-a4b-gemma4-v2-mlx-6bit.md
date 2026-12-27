# taiwaneval/strands-decider-26B-A4B-gemma4-v2-mlx-6bit

## Resumen

Strands Decider v2 26B-A4B es un modelo de clasificacion de texto (decision) derivado de Google Gemma 4, ajustado por StrandsAgents y convertido a MLX en cuantizacion de 6 bits por el usuario taiwaneval. Su proposito no es generar texto conversacional, sino devolver probabilidades sobre un conjunto de opciones suministradas para responder preguntas de tipo eleccion, si/no ("noul") y puntuacion ("score"). La arquitectura es un transformer de mezcla de expertos (MoE) con 26.000 millones de parametros totales y aproximadamente 4.000 millones activos por token, heredada del backbone Gemma 4 26B-A4B.

La relevancia de esta ficha radica en que documenta una conversion comunitaria para ejecucion offline en Apple Silicon mediante MLX, con un runtime especifico (`gemma4_decision_mlx`) que implementa un protocolo de decision propio. El modelo elimina por completo las capacidades de vision y audio del original, y no admite generacion de chat. Su utilidad se limita a pipelines de evaluacion o enrutamiento donde se necesite obtener una distribucion de probabilidad calibrada sobre opciones predefinidas, con control de privacidad al ejecutarse localmente.

El repositorio ocupa 21,4 GB y se distribuye bajo licencia Apache 2.0, con pesos en safetensors empaquetados en cinco shards MLX. La fidelidad frente a la referencia BF16 se documenta en un 98,53 % de coincidencia en la opcion top-1 sobre 1.227 preguntas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE), derivada de Gemma 4 26B-A4B |
| Parametros totales | 26B (aproximado, segun nomenclatura del modelo base) |
| Parametros activos | 4B (aproximado, segun nomenclatura "A4B") |
| Longitud de contexto | Hasta 32.768 tokens combinados en pruebas; rendimiento degradado por encima de 16.384 tokens |
| Tipos de cuantizacion | MLX affine 6-bit (grupos de 64) en 295 modulos; 8-bit (grupos de 64) en 30 proyecciones de router; BF16 en embeddings, normas, router, layer scale y readout 255 x 2816 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors empaquetados en 5 shards MLX; tamano de descarga ~21,43 GB (6,779 bpw del backbone) |

## Arquitectura y entrenamiento

El modelo parte del backbone de texto de Google Gemma 4 26B-A4B, un transformer de mezcla de expertos con proyecciones de expertos fusionadas que la conversion ha separado en la version MLX. Sobre ese backbone, StrandsAgents anadio un cabezal de decision ("readout") de dimension 255 x 2816 que produce probabilidades sobre las opciones suministradas. La conversion a MLX ha eliminado los tensores y la configuracion de vision, reescrito la configuracion y el indice de shards, y repackado el backbone de texto en cinco shards. No se realizo entrenamiento adicional: la cuantizacion es puramente post-entrenamiento.

El runtime de referencia (`strands-labs/strands-decider`) define el protocolo de decision, que requiere atencion bidireccional de prefijo, pooling del ultimo token y un readout calibrado. Los tokenizadores, la configuracion de decision, el readout y los vectores golden se mantienen sin cambios respecto al BF16 original. Los cargadores genericos de generacion MLX no aplican ese prefijo ni el readout, por lo que no son validos para este modelo.

## Capacidades

- Clasificacion de texto con devolucion de probabilidades sobre opciones suministradas.
- Preguntas de eleccion (choice), si/no ("noul") y puntuacion ("score").
- Ejecucion offline en Apple Silicon mediante MLX.
- No genera respuestas de chat.
- No procesa imagenes ni audio (capacidades eliminadas en la conversion).
- Soporte multilingue: no disponible.
- Tool calling, agentes y razonamiento multi-paso: no disponibles.

## Casos de uso

- Enrutamiento de solicitudes en pipelines de evaluacion: el modelo devuelve probabilidades sobre opciones predefinidas, lo que permite seleccionar la rama de procesamiento con umbral de confianza.
- Moderacion de contenido con etiquetas fijas: para cada texto se obtiene la distribucion sobre categorias (por ejemplo, apto/no apto) y se aplican reglas de rechazo.
- Anotacion automatica de datasets de evaluacion: sobre lotes de solicitudes en formato JSONL, el runtime produce `results.jsonl` con codigos ordenados y probabilidades.
- Puntuacion de calidad en revisiones editoriales: preguntas de tipo "score" permiten asignar una puntuacion calibrada a cada documento sin requerir generacion de texto.
- Decisiones binarias de conformidad en entornos privados: al ejecutarse localmente en Apple Silicon, los datos no salen del equipo, lo que encaja con casos sensibles.
- Validacion de sistemas de decision en investigacion: la distribucion de probabilidad permite analizar incertidumbre y comparar contra referencias BF16 con los vectores golden incluidos.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Coincidencia top-1 frente a referencia BF16 (430 solicitudes oficiales, 1.227 preguntas) | 98,53 % (1.209 de 1.227) |
| Mean total variation | 0,01390 (intervalo bootstrap 95 %: 0,01267-0,01517) |
| Diferencia absoluta maxima de probabilidad | 0,15880 |
| Replay en crudo | 0 flips, 0 drift |
| Solicitudes de imagen | 60 excluidas y rechazadas |
| Entradas largas (>16.384 tokens) | Mean TV de 0,03592 |
| Diagnostico de 35 preguntas (evaluacion individual vs estado compartido) | 1 respuesta invertida (diferencia de probabilidad 0,122) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La comparativa anterior mide fidelidad frente al BF16 de referencia, no precision de tarea.

## Requisitos de hardware

- VRAM/pico de memoria: ~35,65 GiB en MLX con 32.768 tokens combinados (medido en M1 Ultra 64 GiB); se recomienda margen adicional de memoria del sistema.
- GPU recomendadas: Apple Silicon (probado en M1 Ultra 64 GiB con MLX 0.33.0 y mlx-lm 0.32.2). No hay datos para GPU NVIDIA.
- GPU de consumo: no cabe en GPUs de consumo convencionales (RTX 4090 de 24 GB) segun el pico de memoria documentado.
- Despliegue: requiere el backend `gemma4_decision_mlx` del repositorio TaiwanEval Runtime con Python 3.12.11 fijado; no son validos los cargadores genericos de MLX, vLLM, llama.cpp ni Ollama.
- Latencia y throughput: no disponibles.
- Verificacion de integridad: usar unicamente `weights/weights_manifest.json` con SHA-256 `e56153a5d7cb8659e01899189975821d5a1fab2948b4b5763391378a21d70bf6`; el verificador rechaza los symlinks de la cache de Hugging Face, por lo que se debe descargar con `hf download --local-dir`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| taiwaneval/strands-decider-26B-A4B-gemma4-v2-mlx-6bit | 26B totales / 4B activos | hasta 32.768 tokens combinados | Apache 2.0 | Hugging Face, MLX | Conversion 6-bit para Apple Silicon, solo decision |
| StrandsAgents/strands-decider-26B-A4B-gemma4-v2-2611 | 26B totales / 4B activos | no disponible | Apache 2.0 | Hugging Face, BF16 | Referencia sin cuantizar |
| google/gemma-4-26B-A4B-it | 26B totales / 4B activos | no disponible | no disponible | Hugging Face | Modelo base multimodal (texto, vision, audio) |

No se dispone de datos suficientes en la informacion proporcionada para comparar rendimiento entre estos modelos.

## Limitaciones y advertencias

- No genera texto conversacional ni procesa imagenes o audio; las solicitudes de imagen se rechazan explicitamente.
- Los cargadores genericos de MLX omiten la atencion bidireccional de prefijo, el pooling de ultimo token y el readout calibrado; nunca habilitar codigo remoto.
- La metrica de fidelidad compara el runtime completo frente a probabilidades de referencia, no aislа el error de cuantizacion ni establece precision de tarea, calidad de OCR o calibracion.
- El 18 flips de top-1 ocurrieron todos con probabilidad maxima de referencia inferior a 0,6; conviene retener incertidumbre y revisar decisiones consecuentes.
- Las entradas largas por encima de 16.384 tokens degradan la fidelidad (mean TV 0,03592).
- La forma del lote y el dispositivo pueden afectar las decisiones; evaluar preguntas por separado frente a estado compartido cambio una respuesta en un diagnostico de 35 preguntas.
- Se exige descargar con `hf download --local-dir` (sin symlinks) y verificar el SHA-256 del manifiesto.
- Mantener privados inputs, identificadores y salidas; el modelo carece de datos sobre idiomas soportados en esta ficha.
- Licencia Apache 2.0 con aviso de que Gemma es marca de Google LLC y la conversion es independiente de Google y Strands.

## Enlaces

- Hugging Face: https://huggingface.co/taiwaneval/strands-decider-26B-A4B-gemma4-v2-mlx-6bit
- Modelo base StrandsAgents BF16: https://huggingface.co/StrandsAgents/strands-decider-26B-A4B-gemma4-v2-2611/tree/099eb33e6c4ac0dafc967f73c0042a0cf3e78758
- Modelo original Google Gemma 4: https://huggingface.co/google/gemma-4-26B-A4B-it/tree/4d7ae4984b7db7de8f8457170b3f1a419ee76d52
- Runtime de referencia Strands Decider: https://github.com/strands-labs/strands-decider/tree/27a3ddabc496440ed8677b3253e0b5a598d4e640
- TaiwanEval Runtime: https://github.com/taiwaneval/taiwaneval-runtime
