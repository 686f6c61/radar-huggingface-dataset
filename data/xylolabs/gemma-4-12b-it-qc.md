# Xylolabs/gemma-4-12B-it-QC

## Resumen

`gemma-4-12B-it-QC` es una compilacion comunitaria de binarios de contexto QNN para NPU Qualcomm Hexagon, derivada de `google/gemma-4-12B-it`. La publica el usuario Xylolabs con licencia Apache 2.0 y fecha de creacion el 20 de diciembre de 2026. No es un modelo nuevo ni un entrenamiento adicional: es una cuantizacion y particionado del modelo base para ejecutarlo sobre aceleradores Hexagon mediante el backend QNN de ONNX Runtime.

El modelo base Gemma 4 12B pertenece a la familia Gemma 4 de Google DeepMind, presentada como una familia multimodal con ventana de contexto de hasta 256K tokens en los modelos medianos, soporte de mas de 140 idiomas y arquitecturas densas y Mixture-of-Experts (MoE). La version 12B se anuncia como un modelo "unified" sin encoder separado, con comprension nativa de texto, imagen y audio.

El interes practico de esta ficha radica en que permite ejecutar un decoder de 48 capas y 12B de parametros en hardware Snapdragon/QCS6490 con memoria reducida, a cambio de una ventana de contexto efectiva de 1024 tokens y un throughput de decodificacion muy bajo (1,16 tok/s medidos). El repositorio ocupa 9,0 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder denso de 48 capas (Gemma 4 12B); empaquetado como 16 binarios de contexto con pesos compartidos `AR=64`/`AR=1` y LM head de 3 partes |
| Parametros totales | 12B (modelo base) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1024 tokens en los binarios QNN (`ctx_len=1024`); el modelo base anuncia hasta 256K |
| Tipos de cuantizacion | `W4A16` en el decoder, `W8A16` en el LM head, KV cache `UINT8` |
| Idiomas soportados | en, ko, multilingual (mas de 140 idiomas en el modelo base) |
| Licencia | apache-2.0 |
| Formato de pesos | Binarios de contexto QNN para ONNX Runtime (`onnxruntime-qnn`); 6.899,2 MB para AR1+head |

## Arquitectura y entrenamiento

El artefacto consiste en binarios de contexto QNN (QNN context binaries) generados para la NPU Qualcomm Hexagon. El decoder de 48 capas del modelo base se particiona en 16 binarios con pesos compartidos, alternando `AR=64` y `AR=1`, distribuidos en cinco dominios de proteccion FastRPC. El LM head se divide en tres partes con cuantizacion `W8A16`, mientras que el decoder usa `W4A16` y la cache KV se almacena en `UINT8`. El contexto configurado es de 1024 tokens.

No se proporciona informacion sobre el entrenamiento del modelo base en esta ficha: no hay datos de numero de tokens, composicion del dataset, uso de RLHF/DPO ni de tecnicas de decodificacion especulativa o atencion lineal. La model card del modelo base menciona razonamiento con modos "thinking" configurables, soporte nativo del rol `system` y capacidades mejoradas de codigo y agentes, pero estos datos corresponden al modelo original y no a un reentrenamiento de la version QNN.

## Capacidades

- Generacion de texto autoregresiva en el backend ONNX Runtime QNN.
- Razonamiento con modos "thinking" configurables segun la documentacion del modelo base (etiquetas think).
- Generacion de codigo y matematicas heredada del modelo base Gemma 4 12B.
- Capacidades agenticas y de function calling nativas en el modelo base.
- Soporte nativo del rol `system` para conversaciones estructuradas.
- Capacidades multilingues de mas de 140 idiomas en el modelo base; los tags del repositorio indican en, ko y multilingual.
- Entrada multimodal en el modelo base (texto, imagen, audio y video, con audio nativo en 12B); no se documenta si los binarios QNN de este repositorio exponen dichas entradas.
- Verificacion de inferencia mediante `verify_prompts.json` y el script `run_gemma4_qcs6490.py`.

## Casos de uso

- Inferencia local en dispositivos Qualcomm QCS6490: ejecutar Gemma 4 12B sin placa grafica, usando la NPU Hexagon y aproximadamente 627 MB de RSS, para asistentes embebidos en hardware DragonWing.
- Prototipado en el borde (edge) con ONNX Runtime QNN: validar prompts cortos (hasta 1024 tokens) en un SoC con presupuesto termico limitado (49,6 grados Celsius medidos) antes de portar a un dispositivo final.
- Evaluacion de tecnicas de cuantizacion W4A16 y KV cache UINT8: servir como referencia reproducible para medir el impacto de la cuantizacion sobre la calidad del modelo base.
- Asistentes de dominio corto en coreano e ingles: respuestas a preguntas y generacion de texto breve con prompts de hasta 1024 tokens, donde el contexto extenso no es critico.
- Integracion en pipelines de automatizacion embebida: generar resumenes, extraer campos o clasificar texto dentro de un flujo con latencia aceptable por tarea, aceptando un throughput de aproximadamente 1,16 tok/s en decodificacion.
- Banco de pruebas de NPU comparativas: emplear el repositorio junto con `XylolabsInc/npu-benchmarks` para medir prefill y decode en distintos chips Hexagon (HTP v68 y similares).
- Demostraciones de IA en dispositivo con privacidad local: ejecutar el modelo completamente en el SoC sin enviar datos a la nube, cumpliendo restricciones de confidencialidad en entornos industriales.

## Benchmarks y rendimiento

Datos medidos en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, `pp128`/`tg32`, `ctx_len=1024`, 5-PD con pesos compartidos `AR=64`/`AR=1`):

| Hardware | Precision | Binarios (AR1+head) | Prefill (`pp128`) | Decode (`tg32`) | RSS / Temp |
|---|---|---:|---:|---:|---|
| QCS6490 DragonWing | W4A16 + W8 head | 6.899,2 MB | 31,06 tok/s | 1,16 tok/s | 627 MB / 49,6 °C |

No se han publicado en la informacion disponible resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K y similares) para esta version cuantizada.

## Requisitos de hardware

- VRAM/RAM aproximada: el paquete AR1 + LM head ocupa 6.899,2 MB; el repositorio completo pesa 9,0 GB. RSS medido en ejecucion: 627 MB.
- GPU recomendadas: no aplica; el artefacto esta orientado a la NPU Qualcomm Hexagon, con los binarios ejecutandose via `onnxruntime-qnn`.
- No cabe en GPU de consumo como RTX 4090 en formato QNN; para inferencia en GPU habria que acudir a otros formatos del modelo base (safetensors, GGUF), no disponibles en este repositorio.
- Hardware objetivo: QCS6490 DragonWing con Hexagon HTP v68 en modo `burst`; la model card referencia cinco dominios de proteccion FastRPC.
- Opciones de despliegue: ONNX Runtime con backend QNN (`pip install onnxruntime onnxruntime-qnn numpy "tokenizers<1" huggingface-hub`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Throughput y latencia estimados: prefill de 31,06 tok/s y decode de 1,16 tok/s en QCS6490 con `pp128`/`tg32`; temperatura de 49,6 grados Celsius y RSS de 627 MB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-12B-it-QC | 12B (base) | 1024 en QNN (base: hasta 256K) | Prefill 31,06 tok/s, decode 1,16 tok/s en QCS6490 | apache-2.0 | Hugging Face, repo de 9,0 GB |
| google/gemma-4-12B-it | 12B | Hasta 256K (modelos medianos) | No disponible en esta informacion | Apache 2.0 | Hugging Face (modelo base) |
| Gemma 4 E2B | No disponible | 128K (modelos pequenos) | No disponible en esta informacion | Apache 2.0 | Familia Gemma 4 |
| Gemma 4 E4B | No disponible | 128K (modelos pequenos) | No disponible en esta informacion | Apache 2.0 | Familia Gemma 4 |

## Limitaciones y advertencias

- El contexto efectivo en los binarios QNN es de 1024 tokens, muy por debajo de los 256K del modelo base; el contexto largo requerira otra distribucion.
- La decodificacion a 1,16 tok/s limita el uso a tareas cortas o asincronas; no es apta para chat interactivo fluido.
- La cuantizacion W4A16 y el KV cache UINT8 pueden degradar la calidad frente al modelo base en tareas de razonamiento y codigo; no hay benchmarks publicados que cuantifiquen dicha degradacion.
- Solo se documenta ejecucion en QCS6490 DragonWing; el rendimiento en otros chipset Hexagon puede variar.
- No se especifica si las capacidades multimodales del modelo base (imagen, audio, video) estan disponibles en los binarios QNN del repositorio.
- El modelo base y la ficha citan mas de 140 idiomas, pero los tags del repositorio limitan la cobertura documentada a en, ko y multilingual.
- La licencia Apache 2.0 proviene del modelo base; conviene revisar `LICENSE` y `NOTICE` del repositorio y la licencia de Gemma 4 antes de un uso comercial.
- Proyecto comunitario independiente; no esta afiliado, respaldado ni patrocinado por Qualcomm Incorporated. Qualcomm, Dragonwing y Hexagon son marcas de Qualcomm Incorporated.
- No se aportan datos de sesgos del modelo base ni de alucinacion en esta informacion; se recomienda evaluacion propia sobre el dominio de uso.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/gemma-4-12B-it-QC
- Modelo base: https://huggingface.co/google/gemma-4-12B-it/tree/43c9d014b231
- Guia de ejecucion Model Zoo: https://modelzoo.xylolabs.com/m/gemma-4-12b-it-qc/
- Benchmarks NPU: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio de referencia tensix-bfp-gptq: https://raw.githubusercontent.com/XylolabsInc/tensix-bfp-gptq/main/assets/xylolabs-lockup.svg
- Informe tecnico: https://arxiv.org/abs/2607.02770
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/introducing-gemma-4-12B/
- Documentacion de Gemma: https://ai.google.dev/gemma/docs/core
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Coleccion Gemma 4 en Hugging Face: https://huggingface.co/collections/google/gemma-4
- Repositorio Google Gemma: https://github.com/google-gemma
