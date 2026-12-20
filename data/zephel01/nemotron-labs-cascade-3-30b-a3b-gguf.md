# zephel01/Nemotron-Labs-Cascade-3-30B-A3B-GGUF

## Resumen

Nemotron-Labs Cascade-3-30B-A3B es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) desarrollado por NVIDIA, disenado especificamente para tareas de codigo agentico. Cuenta con 30.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, lo que permite una inferencia mucho mas rapida que un modelo denso de tamano equivalente. Su arquitectura combina capas Mamba-2, capas MoE y capas de atencion clasica en una estructura hibrida de 52 capas.

Esta ficha corresponde a la version cuantizada en formato GGUF publicada por el usuario zephel01, que permite ejecutar el modelo en hardware de consumo mediante llama.cpp. El autor ha generado varias cuantizaciones con su propia matriz de importancia (imatrix) y ha medido la divergencia KL frente al modelo original en BF16, lo que facilita evaluar el compromiso entre tamano y precision.

La relevancia actual radica en que ofrece un modelo de 30B con solo 3B activos, optimizado para flujos de trabajo agenticos y de programacion, con soporte de modo de razonamiento y tool calling, y con cuantizaciones que caben en GPUs de 24 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: 52 capas (23 Mamba-2, 23 MoE, 6 de atencion) |
| Parametros totales | 30B (segun nombre del modelo) |
| Parametros activos | ~3B (segun nombre del modelo) |
| Longitud de contexto | no disponible (el autor sugiere usar `-c 32768` en llama-server) |
| Tipos de cuantizacion | IQ4_NL, Q4_0, Q5_0, Q8_0 (expertos enrutados); resto de matrices en Q8_0; tensores pequenos en F32 |
| Idiomas soportados | Ingles (en), japones (ja) |
| Licencia | OpenMDW-1.1 |
| Formato de pesos | GGUF (base en safetensors BF16) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura hibrida con 52 capas: 23 capas Mamba-2 (state space model), 23 capas MoE y 6 capas de atencion clasica. La parte MoE cuenta con 128 expertos enrutados, de los cuales se activan 6 por token, mas un experto compartido. Esta combinacion busca equilibrar la eficiencia de los SSM con la capacidad expresiva de la atencion y la escalabilidad de los MoE.

No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. El modelo esta etiquetado como orientado a "agentic-coding" y soporta un modo de razonamiento activado por defecto mediante etiquetas think, que puede desactivarse con `enable_thinking: false`. Las llamadas a herramientas siguen el formato de Qwen3-Coder.

## Capacidades

- Generacion de texto conversacional y de proposito general.
- Razonamiento con modo de pensamiento activado por defecto (etiquetas think), desactivable.
- Codigo y programacion agentica, con soporte de tool calling en formato Qwen3-Coder.
- Razonamiento multi-paso y flujos agenticos.
- Capacidades multilingues limitadas a ingles y japones.
- No se mencionan capacidades de vision ni audio.

## Casos de uso

- Asistente de programacion agentico: el modelo puede ejecutar bucles de razonamiento multi-paso y llamadas a herramientas para resolver tareas de codigo de forma autonoma, aprovechando su entrenamiento especifico en "agentic-coding".
- Generacion de codigo en pipelines de CI/CD: con soporte de tool calling en formato Qwen3-Coder, puede integrarse en flujos automatizados de revision o generacion de codigo.
- Atencion al cliente en japones e ingles: su soporte bilingue permite gestionar conversaciones multi-turno en estos dos idiomas con un modelo de solo 3B activos, lo que reduce costes de inferencia.
- Despliegue en estaciones de trabajo con GPU de 24 GB: la cuantizacion IQ4_NL (18,9 GB) permite ejecutar el modelo localmente en GPUs como la RTX 4090 o en Macs con memoria unificada.
- Prototipado de agentes en local: gracias a llama.cpp y al formato GGUF, se puede probar el modelo sin infraestructura en la nube.
- Procesamiento de texto tecnico mixto ingles/japones: el modelo fue calibrado con texto de ambos idiomas, codigo y matematicas, lo que lo hace adecuado para documentacion tecnica bilingue.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor indica explicitamente que no ha ejecutado benchmarks de tareas sobre estos archivos.

Si se proporcionan metricas de calidad de cuantizacion (divergencia KL frente a BF16, perplexity y coincidencia de token superior):

| Archivo | Tamano | KL medio | KL mediana | Percentil 99 | Mismo token top | PPL |
|---|---:|---:|---:|---:|---:|---:|
| Expertos Q5_0 | 22,6 GB | 0,0158 | 0,0087 | 0,121 | 93,1% | 14,91 |
| Expertos IQ4_NL | 18,9 GB | 0,0260 | 0,0152 | 0,168 | 91,7% | 14,85 |
| Expertos Q4_0 (imatrix) | 18,9 GB | 0,0462 | 0,0283 | 0,304 | 88,9% | 14,95 |
| Expertos Q4_0 sin imatrix | 18,9 GB | 0,0501 | 0,0291 | 0,363 | 88,5% | 14,99 |
| Expertos MXFP4 (no publicado) | 18,0 GB | 0,0534 | 0,0327 | 0,359 | 87,9% | 15,10 |
| Q8_0 completo | 33,6 GB | 0,0099 | 0,0052 | 0,076 | 94,4% | 14,83 |

Perplexity del BF16 de referencia: 14,83. Mediciones sobre 5.110 posiciones (10 fragmentos de 1.024 tokens de texto en ingles y japones).

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 19 GB para IQ4_NL y Q4_0 (18,9 GB de pesos), 23 GB para Q5_0 (22,6 GB) y 34 GB para Q8_0 (33,6 GB).
- GPU recomendadas: RTX 5090 (32 GB) para IQ4_NL, Q4_0 y Q5_0; GPUs de 48 GB o mas para Q8_0.
- Cabe en GPU de consumo: si, en GPUs de 24 GB o mas (por ejemplo RTX 4090 o RTX 5090) con las cuantizaciones de 18,9 GB; tambien en Macs con memoria unificada.
- Opciones de despliegue: llama.cpp (build con soporte de `nemotron_h_moe`), mediante `llama-server` o `llama-bench`. No se mencionan vLLM, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: en RTX 5090 con llama.cpp `3ea58b1` y `llama-bench -fa 1`, IQ4_NL alcanza 14.394 tokens/s de prompt (512), 13.522 tokens/s de prompt (8.192) y 342 tokens/s de generacion; Q4_0 alcanza 14.855 / 13.751 / 345; Q5_0 alcanza 13.373 / 12.507 / 334.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de tareas para comparar con modelos de la misma categoria. Se indica "no disponible".

## Limitaciones y advertencias

- La licencia OpenMDW-1.1 es una licencia "other"; conviene revisar sus terminos antes de uso comercial.
- El autor de la cuantizacion (zephel01) no es NVIDIA; NVIDIA no ha revisado ni fabricado estos archivos GGUF.
- No se han ejecutado benchmarks de tareas sobre las cuantizaciones; las metricas KL miden fidelidad de distribucion, no precision en tareas agenticas largas.
- La atencion del modelo es sensible al redondeo de activaciones a 8 bits en GPU de llama.cpp, lo que aleja la salida de BF16 (KL medio 0,026 en Q5_0, 0,035 en IQ4_NL, 0,049 en Q4_0 en RTX 5090).
- Los tipos K-quant (Q4_K, Q5_K, Q6_K) e IQ2/IQ3 no son utilizables en los expertos enrutados porque una matriz tiene filas de 1.856 pesos, no multiplo de 256; un archivo llamado Q4_K_M acabaria en ~6,2 bits por peso (24,5 GB).
- Soporte de idiomas limitado a ingles y japones.
- Riesgo de alucinacion no cuantificado en la informacion disponible.
- El archivo Q8_0 no cabe en 32 GB y no fue benchmarkeado por el autor.

## Enlaces

- Repositorio GGUF: https://huggingface.co/zephel01/Nemotron-Labs-Cascade-3-30B-A3B-GGUF
- Modelo base: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Motor Abyss: https://github.com/zephel01/Abyss
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
