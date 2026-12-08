# octolix/Qwen3.8-Flash-Next-Octojet-NVFP4

## Resumen

Qwen3.8-Flash-Next-Octojet-NVFP4 es una cuantizacion de 4 bits del modelo Qwen3.8-Flash-Next de Alibaba Qwen, empaquetada por el usuario octolix para su motor de inferencia Octojet. El checkpoint combina expertos enrutados en FP4 nativo (NVFP4), que los tensor cores de la GPU GB10 de NVIDIA computan directamente, con el resto de pesos en 4 bits afines. El objetivo es servir el modelo en un unico equipo NVIDIA DGX Spark (GB10) manteniendo tres conversaciones simultaneas de hasta 262.144 tokens cada una, con entrada de imagen.

El modelo base es un Mixture of Experts (MoE) multimodal de tipo image-text-to-text con 58.968.096.659 parametros totales, segun los datos de safetensors del repositorio. La cuantizacion reduce el peso del repositorio a 106,4 GB. La propuesta de valor es el rendimiento en cargas de trabajo de tipo agente: prompts largos, turnos de seguimiento y decodificacion especulativa, con un enfoque en la reutilizacion de prefijos compartidos.

Este checkpoint solo funciona con el motor Octojet, ya que combina dos formatos de cuantizacion que vLLM, SGLang y Transformers no cargan conjuntamente. Para otros motores, el autor remite a los checkpoints alternativos listados en las referencias. La licencia es la Qwen Community License 1.0, lo que impone condiciones especificas para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) multimodal image-text-to-text; expertos enrutados en NVFP4 nativo y resto en 4 bits afines |
| Parametros totales | 58.968.096.659 |
| Parametros activos | no disponible |
| Longitud de contexto | Hasta 262.144 tokens por secuencia; reserva de 3 x 243.197 tokens en plan de memoria de Octojet |
| Tipos de cuantizacion | NVFP4 (expertos enrutados) + 4 bits afines (resto); KV cache en int8 |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-license-1.0 (etiquetada como "other") |
| Formato de pesos | safetensors (formato propietario de Octojet, no compatible con vLLM/SGLang/Transformers) |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-Flash-Next es un transformer de tipo Mixture of Experts con capacidad multimodal de entrada de imagen y texto. La cuantizacion de octolix separa los expertos enrutados, que se almacenan en NVFP4 nativo para aprovechar los tensor cores de la GB10, del resto de pesos, que se cuantizan a 4 bits afines. El checkpoint incorpora decodificacion especulativa mediante tablas de n-gramas mapeadas en memoria (0,1 GiB reservados junto a ellas) y un plan de memoria que reserva ventanas de contexto para tres flujos de texto.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en la informacion proporcionada. La model card se centra en el empaquetado y el rendimiento de inferencia, no en el proceso de entrenamiento del modelo base.

## Capacidades

- Generacion de texto y conversacion multi-turno con contexto muy largo (hasta 262.144 tokens por secuencia).
- Entrada de imagen (pipeline image-text-to-text), con soporte de vision activado mediante el flag `--vision`.
- Razonamiento de tipo agente: turnos de seguimiento, prompts largos y pasos multi-step.
- Decodificacion especulativa mediante tablas de n-gramas para acelerar la generacion.
- Servicio compatible con la API de OpenAI en `/v1`.
- Soporte de multiples flujos concurrentes (hasta 3 en produccion, hasta 8 en configuracion de benchmark).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling / function calling: no disponible en la informacion proporcionada.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 262.144 tokens, lo que permite mantener historiales largos y documentos de referencia en la misma ventana sin truncar.
- Agentes autonomos de codigo: la decodificacion especulativa y el rendimiento medido en pasos de agente (4,18 s para el primer token de un seguimiento de 5k tokens) lo hacen adecuado para pipelines de agentes que encadenan turnos sobre un mismo repositorio.
- Analisis de documentos largos con imagen: al aceptar entrada de imagen y texto, puede procesar informes, capturas o diagramas junto a texto extenso en una sola ventana.
- Asistente de investigacion sobre corpus extensos: la reutilizacion de prefijos compartidos (3,1 s frente a 29,2 s del competidor al compartir 69k de 71k tokens) reduce la latencia en consultas repetidas sobre el mismo material.
- Despliegue en un unico DGX Spark: permite servir tres conversaciones concurrentes en hardware de una sola GPU GB10, sin necesidad de un cluster.
- Generacion de codigo en produccion: con 64,1 tok/s en decodificacion de codigo con temperatura 1, es viable para completado y generacion asistida en entornos de desarrollo.
- Prototipado de asistentes multimodales: la API compatible con OpenAI facilita la integracion en aplicaciones existentes sin reescribir el cliente.

## Benchmarks y rendimiento

Los datos disponibles son mediciones de inferencia (no de calidad del modelo) comparando Octojet con TensorFold v0.6.5 sobre un DGX Spark, con KV cache int8, tres flujos y solo texto.

| Medida | Octojet | TF + MLX 4-bit | TF + lil | TF + RadixArk |
|---|---:|---:|---:|---:|
| Prompt frio de 32k, primer token (s) | 15,8 | 12,8 | 19,1 | 21,4 |
| Prompt frio de 128k, primer token (s) | 58,6 | 57,3 | 83,4 | 92,8 |
| Prompt frio de 210k, primer token (s) | 107,2 | 104,2 | 143,7 | 162,1 |
| Compartir 69k de 71k tokens (s) | 3,1 | 29,2 | 44,1 | 49,6 |
| Reenvio del prompt de 71k (s) | 0,13 | 0,17 | 0,20 | 0,19 |
| Decodificacion codigo, temp. 1 (tok/s) | 64,1 | 68,3 | 52,2 | 41,4 |
| Decodificacion chat, temp. 1 (tok/s) | 62,1 | 56,4 | 44,2 | 32,5 |
| Decodificacion codigo, greedy (tok/s) | 61,5 | 66,9 | 55,5 | 46,2 |
| Decodificacion chat, greedy (tok/s) | 86,0 | 63,2 | 43,2 | 37,4 |
| Agente: primer turno de 80k, primer token (s) | 49,6 | 46,6 | 66,4 | 74,1 |
| Agente: seguimiento de +5k, primer token (s) | 4,18 | 5,49 | 5,26 | 6,58 |
| Agente: seguimiento de +5k, paso completo (s) | 11,5 | 13,8 | 15,7 | 21,8 |
| Memoria de arranque estimada (GiB) | 86,2 | 84,3 | 81,5 | 97,4 |

En decodificacion multi-stream (run 6, `--parallel 8`, 256 tokens por peticion, mediana de 3), Octojet alcanza 68,9 tok/s en codigo muestreado con 1 peticion y 117,5 tok/s con 3 peticiones; TensorFold + MLX obtiene 92,0 y 128,8 tok/s respectivamente. En chat greedy, Octojet lidera con 1 a 4 peticiones. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 86,2 GiB de memoria de arranque en el plan de Octojet para tres flujos de texto.
- GPU recomendada: una NVIDIA DGX Spark (GB10), unico hardware validado en la model card.
- No cabe en GPU de consumo convencionales (RTX 4090, 24 GB) ni en configuraciones de menos de 80 GB de memoria.
- Opciones de despliegue: exclusivamente el motor Octojet 0.1.0 o superior, instalado via `pip install "git+https://github.com/octolixai/octojet.git#subdirectory=engine"` dentro del contenedor `nvcr.io/nvidia/pytorch:26.07-py3`.
- No compatible con vLLM, SGLang ni Transformers.
- Latencia: primer token de 15,8 s en prompt frio de 32k, 58,6 s en 128k y 107,2 s en 210k; 0,13 s en reenvio de prompt de 71k.
- Throughput: 64,1 tok/s en decodificacion de codigo y 86,0 tok/s en chat greedy con un solo flujo; hasta 175,9 tok/s agregados con 3 peticiones en codigo greedy.
- Arranque: la primera ejecucion empaqueta las tablas de expertos (varios minutos) y las cachea; arranques posteriores tardan unos 150 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Motor | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Octojet NVFP4 (este) | 58,97B | 3 x 243.197 reservados | Octojet | qwen-community-license-1.0 | Hugging Face |
| Vontra/Qwen3.8-Flash-Next-MLX-4bit-MTP | no disponible | hasta 3 x 262.144 | TensorFold | no disponible | Hugging Face |
| local-inference-lab/Qwen3.8-Flash-Next-NVFP4 | no disponible | hasta 3 x 262.144 | TensorFold (`--precision full`) | no disponible | Hugging Face |
| RadixArk/Qwen3.8-Flash-Next-NVFP4 | no disponible | hasta 3 x 262.144 | TensorFold | no disponible | Hugging Face |

Los tres checkpoints alternativos son cuantizaciones del mismo modelo base Qwen3.8-Flash-Next y se sirven con TensorFold v0.6.5. Octojet es mas rapido en reutilizacion de prefijos y en pasos de agente, mientras que TensorFold + MLX lee prompts frios antes, decodifica codigo un 7-9% mas rapido y usa unos 2 GiB menos de memoria.

## Limitaciones y advertencias

- Dependencia total del motor Octojet: no se puede cargar en vLLM, SGLang ni Transformers, lo que limita la portabilidad y el ecosistema de herramientas.
- Hardware unico validado: solo se ha probado en una NVIDIA DGX Spark (GB10); no hay datos de rendimiento en otras GPU.
- Licencia Qwen Community License 1.0: impone condiciones especificas para uso comercial que deben revisarse antes de desplegar en produccion.
- Ventana de contexto reducida en Octojet: 3 x 243.197 tokens reservados frente a los 262.144 de TensorFold, por el plan de memoria que reserva 2 GiB para las tablas de n-gramas.
- Memoria de arranque elevada (86,2 GiB), superior a la de TensorFold + MLX (84,3 GiB) y +lil (81,5 GiB).
- Idiomas soportados no documentados.
- Riesgo de alucinacion y sesgos: no documentados en la informacion proporcionada; aplican los del modelo base.
- Primer arranque lento por el empaquetado de tablas de expertos.
- Repositorio con solo 42 descargas y 0 likes: ecosistema de validacion muy limitado.

## Enlaces

- Hugging Face: https://huggingface.co/octolix/Qwen3.8-Flash-Next-Octojet-NVFP4
- Repositorio del motor Octojet: https://github.com/octolixai/octojet
- Benchmarks de Octojet: https://github.com/octolixai/octojet/blob/main/docs/benchmarks.md
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Checkpoint alternativo Vontra MLX 4-bit MTP: https://huggingface.co/Vontra/Qwen3.8-Flash-Next-MLX-4bit-MTP
- Checkpoint alternativo local-inference-lab NVFP4: https://huggingface.co/local-inference-lab/Qwen3.8-Flash-Next-NVFP4
- Checkpoint alternativo RadixArk NVFP4: https://huggingface.co/RadixArk/Qwen3.8-Flash-Next-NVFP4
