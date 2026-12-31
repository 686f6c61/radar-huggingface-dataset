# Xylolabs/GLM-5.4-Basalt

## Resumen

GLM-5.4-Basalt es un empaquetado cuantizado del modelo de texto GLM-5.4 de Z.AI, publicado por Xylolabs, disenado para ejecutarse en un unico NVIDIA DGX Spark con 128 GB de memoria. El modelo base es un transformer de tipo MoE (mixture of experts) del que se derivan pesos cuantizados en formatos IQ1_M e IQ2_XXS, con un tamano de repositorio de 183.8 GB.

La innovacion principal de Basalt no es el modelo en si, sino el runtime: mantiene el tronco (trunk) y los expertos mas usados en memoria compartida y transmite los fallos de cache de expertos desde NVMe. Esto permite servir un modelo MoE de gran tamano en hardware con memoria limitada, sacrificando velocidad de generacion a cambio de viabilidad en un solo nodo.

Es relevante porque demuestra una via practica para ejecutar modelos MoE de escala frontier en hardware de escritorio o de borde con almacenamiento NVMe rapido, aunque el rendimiento medido es bajo (2.47 tok/s en generacion) y la precision se degrada notablemente respecto a las cuantizaciones mayores del mismo modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 32,768 por defecto (configurable, p. ej. 65,536) |
| Tipos de cuantizacion | IQ1_M (matrices de expertos enrutados), IQ2_XXS |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | GLM-5.4 License (pesos); runtime Basalt bajo MIT |
| Formato de pesos | GGUF (pack Basalt propietario sobre pesos GGUF) |

## Arquitectura y entrenamiento

El modelo base es GLM-5.4 de Z.AI, un transformer con arquitectura MoE. Los pesos originales en BF16 se cuantizaron a GGUF en varios niveles (Q4_K_M, IQ3_S, IQ2_M, IQ2_S, IQ1_M). Basalt utiliza los mismos pesos que el GGUF IQ1_M de 183.8 GB, con las matrices de expertos enrutados en IQ1_M e IQ2_XXS.

El runtime Basalt, desarrollado por Jesus Gulfo bajo licencia MIT, implementa un esquema de cache de expertos: el tronco y los expertos frecuentemente usados residen en memoria compartida, mientras que los fallos de cache se transmiten desde NVMe. El lanzador (`serve.sh`) verifica el parche y el pack, compila un checkout fijado de Basalt y sirve en `127.0.0.1:8080` con contexto de 32,768 y 17 GiB de memoria libre reservada. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto en ingles y chino.
- Razonamiento y generacion de codigo (capacidades heredadas del modelo base GLM-5.4, sin detalle especifico en la model card).
- Soporte de agentes: la model card incluye instrucciones de "Quickstart with agents" para ejecutar el pack mediante un agente.
- Servicio local via HTTP en `127.0.0.1:8080` con contexto configurable.
- No se documentan capacidades de vision, audio, tool calling ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Inferencia local en un unico DGX Spark: el pack permite ejecutar GLM-5.4 en un nodo de 128 GB sin necesidad de un cluster multi-GPU, gracias al streaming de expertos desde NVMe.
- Prototipado y evaluacion de modelos MoE de gran escala en hardware de borde: util para investigadores que quieren probar el comportamiento de GLM-5.4 antes de desplegarlo en infraestructura mayor.
- Generacion de texto en ingles y chino en entornos con requisitos de soberania de datos: el servicio local en `127.0.0.1:8080` evita enviar prompts a APIs externas.
- Experimentacion con tecnicas de cuantizacion extrema (IQ1_M, IQ2_XXS): el pack sirve como referencia reproducible para medir el impacto de la cuantizacion en la calidad (KL respecto a BF16).
- Integracion en pipelines de agentes: la model card proporciona un flujo de arranque pensado para que un agente descargue, compile y sirva el modelo automaticamente.
- Benchmarking de runtimes de inferencia: permite comparar Basalt frente a llama.cpp con RPC sobre dos DGX Spark en terminos de throughput y latencia.

## Benchmarks y rendimiento

Rendimiento medido en prosa en ingles con prompts de 512 tokens (pp512) y respuestas de 128 tokens (tg128):

| Motor | Hardware | pp512 (tok/s) | tg128 (tok/s) |
|---|---|---:|---:|
| Basalt `d24e770cda` + patch | Un DGX Spark | 10.17 | 2.47 |
| llama.cpp `67ce250`, GGUF IQ1_M via RPC | Dos DGX Spark | 55.32 | 6.16 |

Precision de cuantizaciones GGUF medidas en llama.cpp frente a los pesos BF16 de Z.AI (KL menor es mejor; top-1 es la coincidencia de siguiente token en respuestas A):

| GGUF | Tamano | Replies A KL | Replies B KL | WikiText-2 KL | Held-out KL | Replies A top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Q4_K_M | 427.6 GB | 0.0203 | 0.0191 | 0.0386 | 0.0354 | 96.3% |
| IQ3_S | 331.1 GB | 0.0298 | 0.0274 | 0.0575 | 0.0508 | 95.4% |
| IQ2_M | 268.5 GB | 0.0620 | 0.0545 | 0.1244 | 0.0944 | 93.7% |
| IQ2_S | 232.9 GB | 0.1124 | 0.0910 | 0.2378 | 0.1535 | 91.4% |
| IQ1_M | 183.8 GB | 0.2360 | 0.1989 | 0.5270 | 0.2854 | 87.1% |

La fila IQ1_M corresponde a los mismos pesos que usa este pack. El KL propio de Basalt no fue medido. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria: un NVIDIA DGX Spark con 128 GB de memoria; el lanzador reserva 17 GiB libres.
- Almacenamiento: al menos 193 GB libres en SSD local para el pack y la compilacion.
- GPU recomendadas: NVIDIA DGX Spark (unico hardware soportado segun la model card). No se documenta soporte en A100, H100 ni RTX 4090.
- Consumer GPU: no disponible; el pack esta disenado especificamente para DGX Spark con CUDA 13 en `/usr/local/cuda` y Linux Arm64.
- Despliegue: runtime Basalt (checkout fijado compilado con CMake y Ninja) mediante `serve.sh`; alternativa documentada con llama.cpp `67ce250` sobre RPC en dos DGX Spark.
- Latencia y throughput: 10.17 tok/s de prefill y 2.47 tok/s de generacion en un DGX Spark con Basalt; 55.32 tok/s de prefill y 6.16 tok/s de generacion con llama.cpp RPC en dos DGX Spark.
- Requisitos de software: Git, curl, CMake, Ninja y Python 3.12 a 3.14.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLM-5.4-Basalt (IQ1_M, 183.8 GB) | no disponible (MoE) | 32,768 (configurable) | 2.47 tok/s tg128 en 1 DGX Spark | GLM-5.4 (pesos), MIT (runtime) | Hugging Face |
| GLM-5.4-GGUF IQ1_M (llama.cpp RPC, 2 DGX Spark) | no disponible (MoE) | no disponible | 6.16 tok/s tg128 | GLM-5.4 | Hugging Face |
| GLM-5.4-GGUF Q4_K_M (427.6 GB) | no disponible (MoE) | no disponible | no disponible | GLM-5.4 | Hugging Face |
| GLM-5.4-BF16 (modelo base) | no disponible (MoE) | no disponible | no disponible | GLM-5.4 | Hugging Face (zai-org) |

No se dispone de datos de modelos comparables de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Precision degradada: la cuantizacion IQ1_M presenta un KL de 0.2360 en respuestas A y 0.5270 en WikiText-2 frente a BF16, con un top-1 del 87.1%. Es la cuantizacion menos precisa de la tabla publicada.
- Rendimiento bajo: 2.47 tok/s de generacion en un DGX Spark es insuficiente para aplicaciones interactivas en tiempo real.
- El KL propio de Basalt no fue medido; la precision real del pack con el streaming de expertos desde NVMe no esta verificada.
- Hardware muy restringido: solo se documenta soporte en DGX Spark (Linux Arm64, CUDA 13). No hay soporte documentado para GPUs x86 convencionales.
- Idiomas limitados a ingles y chino; no se documenta soporte multilingue adicional.
- Licencia de pesos "other" (GLM-5.4 License): es necesario revisar los terminos antes de uso comercial. El runtime Basalt es MIT, pero los pesos mantienen su licencia original.
- Riesgo de alucinacion: no se documenta evaluacion especifica de alucinacion; la cuantizacion extrema incrementa el riesgo de degradacion en tareas de razonamiento.
- El modelo base es GLM-5.4; las limitaciones de sesgo y alucinacion del modelo original aplican igualmente a este pack.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en produccion ni validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/GLM-5.4-Basalt
- GGUF fuente: https://huggingface.co/Xylolabs/GLM-5.4-GGUF/tree/aeb8e8a235b69339fb6ec9fbc97537c5191e3f5a
- Benchmarks del GGUF: https://huggingface.co/Xylolabs/GLM-5.4-GGUF/blob/aeb8e8a235b69339fb6ec9fbc97537c5191e3f5a/BENCHMARKS.md
- Modelo base: https://huggingface.co/zai-org/GLM-5.4-BF16
