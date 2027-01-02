# verycoololiver/Nemotron-Labs-Cascade-3-30B-A3B-REAP-24B-GGUF

## Resumen

Nemotron-Labs-Cascade-3-30B-A3B-REAP-24B-GGUF es una version cuantizada y podada del modelo NVIDIA Nemotron-Labs-Cascade-3-30B-A3B, publicada por el usuario verycoololiver. Se trata de un modelo de lenguaje de arquitectura hibrida Mamba-2 con capas de atencion GQA y modulos MoE (mixture-of-experts) con activacion Squared-ReLU, disenado para generacion de texto, razonamiento, codigo y uso de herramientas.

El aporte principal de esta variante es la aplicacion de REAP (Router-weighted Expert Activation Pruning) para reducir los expertos enrutados de 128 a 96, lo que baja los parametros totales de 31,58 mil millones a 24,23 mil millones y permite empaquetar el modelo en 12,89 GiB con cuantizacion IQ4_NL calibrada con imatrix, sin fallbacks a K-quants. El resultado es un modelo que cabe integramente en una GPU de 16 GB con contexto de hasta 128K tokens.

Es relevante para desarrolladores que quieren ejecutar un modelo de calidad tipo 30B-A3B en hardware de consumo o semi-profesional (RTX 4090, 4080, Mac de 24 GB) mediante llama.cpp, LM Studio u Ollama, con capacidades de codigo agentico, razonamiento y tool use.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida Mamba-2 SSM + atencion GQA + MoE (Squared-ReLU) |
| Parametros totales | 24.232.259.168 (24,23B tras poda; 31,58B originales) |
| Parametros activos | 3,6B por token (top_k = 6) |
| Longitud de contexto | Hasta 1M tokens en el modelo base; 128K con KV f16 y 256K con KV q8_0 en esta cuantizacion segun el autor |
| Tipos de cuantizacion | IQ4_NL (block-32, imatrix), Q8_0 en output.weight, F32 en normas, gates y parametros SSM |
| Idiomas soportados | Ingles (en) |
| Licencia | OpenMDW-1.1 |
| Formato de pesos | GGUF (compatible con llama.cpp, Ollama, LM Studio) |

## Arquitectura y entrenamiento

El modelo base es un transformer hibrido con 23 capas Mamba-2 SSM, 6 capas de atencion GQA (num_key_value_heads = 2, head_dim = 128) y 23 capas MoE con expertos compartidos y expertos enrutados Squared-ReLU. La dimension oculta es hidden_size = 2688 y moe_intermediate_size = 1856. Esta variante aplica REAP para eliminar el 25% de expertos enrutados menos salientes (128 a 96), lo que conserva el 97,25% de la masa de activacion enrutada. Las capas Mamba-2, las 6 capas de atencion GQA, los 23 expertos compartidos y los 3,6B parametros activos por token se mantienen intactos.

La cuantizacion usa IQ4_NL con bloques de 32 calibrada con un imatrix propio (80 MiB), con 163 de 163 tensores cuantizados sin fallbacks. El autor indica que esto es necesario porque las dimensiones 2688 y 1856 no son multiplos de QK_K = 256, lo que obliga a llama.cpp a usar fallbacks Q5_0/Q8_0 en K-quants y hace inviable el modelo sin podar en 16 GB. No se dispone de informacion sobre el entrenamiento original (tokens, composicion del dataset, RLHF/DPO) en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento y resolucion de problemas, con modo pensamiento (etiquetas think) desactivable.
- Generacion de codigo, orientada a coding agentico.
- Soporte de tool calling y function calling.
- Uso en agentes multi-paso.
- Capacidades de razonamiento matematico (evaluado en GSM8K por el autor).
- Contexto largo aprovechando la arquitectura hibrida Mamba-2 con cache KV reducida.
- Monolingue en ingles segun la model card.

## Casos de uso

- Asistencia de programacion en local: el modelo soporta generacion de codigo y tool calling, por lo que puede integrarse en editores o IDE con plugins de llama.cpp y funcionar en una RTX 4090 o Mac de 24 GB sin depender de la nube.
- Agentes de codigo en pipelines de CI/CD: con contexto de 64K a 128K tokens y bajo consumo de KV, se puede usar para revisar diffs, generar tests o aplicar parches multi-archivo en tareas multi-paso.
- Atencion al cliente o chat multi-turno local: 128K de contexto permiten mantener conversaciones extensas con historial largo, aunque el idioma es solo ingles.
- Analisis de documentos extensos: el contexto de hasta 256K con KV en q8_0 permite resumir o extraer informacion de documentos largos en ingles dentro de 16 GB de VRAM.
- Razonamiento y resolucion de tareas matematicas o logicas: util en entornos educativos o de investigacion que requieran un modelo desplegable en hardware propio con modo pensamiento.
- Experimentacion en investigacion sobre pruning y cuantizacion: la publicacion incluye imatrix y JSON de evaluacion, lo que facilita reproducir y comparar variantes de poda (por ejemplo, el 72E descartado por el autor).
- Despliegue embebido en estaciones de trabajo sin GPU de datacenter: al caber en 16 GB y correr en CPU a unos 6,8 tok/s (dato del autor en su hardware), es viable en entornos con restricciones de infraestructura.

## Benchmarks y rendimiento

Datos publicados por el autor de la cuantizacion (llama.cpp, enable_thinking=False, WikiText-2 10x512, 12 tareas GSM8K y 12 HumanEval):

| Modelo | Expertos | Tamano en disco | Cabe en 16 GB | WikiText-2 PPL (menor mejor) | GSM8K (12) | HumanEval (12) | Paradas limpias | Velocidad CPU |
|---|---:|---:|:---:|---:|---:|---:|---:|---:|
| REAP-24B (96E) IQ4_NL (esta variante) | 96/128 | 12,89 GiB | Si (hasta 128K f16) | 14,26 +/- 0,82 | 9/12 (75,0%) | 10/12 (83,3%) | 24/24 | 6,8 tok/s |
| Base sin podar Q4_0 (bartowski) | 128/128 | 17,02 GiB | No | 12,64 +/- 0,72 | 7/12 (58,3%) | 7/12 (58,3%) | 24/24 | 6,0 tok/s |
| Base sin podar IQ4_NL (FiskQ) | 128/128 | 17,25 GiB | No | no disponible | no disponible | no disponible | no disponible | no disponible |
| Base sin podar IQ2_XXS (bartowski) | 128/128 | 16,84 GiB | No | no disponible | no disponible | no disponible | no disponible | no disponible |

Estos resultados son mediciones del autor de la cuantizacion, no del modelo oficial de NVIDIA.

## Requisitos de hardware

- VRAM de inferencia: unos 13,8 GiB en total para 64K de contexto con KV f16 (12,89 GiB de pesos + 0,38 GiB de KV + 0,05 GiB de estado Mamba-2); unos 14,3 GiB para 128K; hasta 256K con KV q8_0 sigue dentro de 16 GB segun el autor.
- GPU recomendadas: RTX 4090, RTX 4080, RTX 4070 Ti Super y similares con 16 GB o mas para carga completa. En GPUs de 12 GB se puede ejecutar dejando unos 5 tensores MoE en CPU.
- Equipos Apple Silicon: viable en Mac de 24 GB.
- Despliegue: llama.cpp, LM Studio, Ollama. Compatible con endpoints (tag endpoints_compatible).
- Velocidad estimada: 6,8 tok/s en CPU segun el autor; no se publican cifras de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (datos del autor) | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| Esta variante REAP-24B IQ4_NL | 24,23B (3,6B activos) | 1M nominales; 128K con KV f16 en 16 GB | WikiText-2 PPL 14,26; GSM8K 9/12; HumanEval 10/12 | OpenMDW-1.1 | GGUF en Hugging Face (verycoololiver) |
| Nemotron-Labs-Cascade-3-30B-A3B (original) | 31,58B | 1M | no disponible en la informacion dada | OpenMDW-1.1 | Pesos oficiales de NVIDIA en Hugging Face |
| Qwen4-35B-A3B-REAP-20B-12GB-GGUF (mismo autor) | ~20B | no disponible | no disponible | no disponible | GGUF en Hugging Face (verycoololiver) |
| Agent-Venus-35BA3B-REAP-27B-16GB-GGUF (mismo autor) | ~27B | no disponible | no disponible | no disponible | GGUF en Hugging Face (verycoololiver) |

No se dispone de benchmarks comparativos con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La poda viable a 96 expertos introduce una perdida medible de calidad: la perplejidad en WikiText-2 sube de 12,64 (sin podar Q4_0) a 14,26, aunque el autor reporta mejores resultados en GSM8K y HumanEval en su evaluacion.
- Una poda mas agresiva (72E) degrada severamente el modelo (PPL 18,27, GSM8K 3/12), por lo que no se debe asumir que se pueda reducir mas sin perder calidad.
- Los benchmarks son mediciones del autor de la cuantizacion con muestras pequenas (12 tareas); no sustituyen evaluaciones de referencia.
- El modelo solo soporta ingles segun la model card.
- Licencia OpenMDW-1.1: el autor la etiqueta como "other"; revisar los terminos antes de uso comercial.
- Riesgo de alucinacion inherente a modelos de lenguaje; no se han publicado tasas concretas.
- El contexto maximo real depende de la configuracion de KV y de la VRAM disponible; 1M tokens es el limite nominal del modelo base, no una capacidad practica en 16 GB.
- La receta de muestreo recomendada por NVIDIA incluye temperature = 1.0 y top_p (valor truncado en la informacion disponible).

## Enlaces

- Hugging Face: https://huggingface.co/verycoololiver/Nemotron-Labs-Cascade-3-30B-A3B-REAP-24B-GGUF
- Modelo base: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
- Modelo hermano (mismo autor): https://huggingface.co/verycoololiver/Agent-Venus-35BA3B-REAP-27B-16GB-GGUF
- Modelo hermano (mismo autor): https://huggingface.co/verycoololiver/Qwen4-35B-A3B-REAP-20B-12GB-GGUF
- Modelo hermano (mismo autor): https://huggingface.co/verycoololiver/Muse-Glimmer-1.5-30B-Fable-5.1-Coder-Distill-GGUF
- Modelo hermano (mismo autor): https://huggingface.co/verycoololiver/Muse-Glimmer-1.5-30B-8GB-GGUF
