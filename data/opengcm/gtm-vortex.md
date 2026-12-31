# OPENGCM/GTM-Vortex

## Resumen

GTM-Vortex es un modelo de lenguaje de tipo base (no ajustado para instrucciones) desarrollado por OPENGCM, con 202,5 millones de parametros y arquitectura Llama (`LlamaForCausalLM`). Funciona como continuador de texto: dado un prefijo, predice la continuacion mas probable, sin seguir ordenes ni mantener un rol de asistente. Su relevancia radica en ser un SLM (small language model) de investigacion, deliberadamente pequeno, entrenado con 80.000 millones de tokens del dataset NVIDIA ClimbMix y publicado bajo licencia Apache 2.0.

El modelo emplea una arquitectura transformer decoder-only de 12 capas, con embeddings de entrada y salida atados (tied), atencion con query grouping (GQA), RoPE y RMSNorm. Su ventana de contexto es de solo 1024 tokens, una restriccion severa que limita su uso a tareas de continuacion corta. El autor ha anunciado que le seguira GTM-Bismuth, un ajuste conversacional.

Por su tamano (aproximadamente 1 GB en bf16), puede ejecutarse en CPU y en GPU de consumo, lo que lo hace adecuado para experimentacion educativa, pruebas de infraestructura de inferencia y estudios sobre escalado y sobreajuste en modelos pequenos. En el momento de la ficha no dispone de resultados de evaluacion publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only, tipo Llama (`LlamaForCausalLM`) |
| Parametros totales | 202.483.712 (202,5 M; embeddings de entrada y salida atados) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Capas | 12 |
| Tamano oculto | 1024 |
| Tamano del MLP | 3072 (SwiGLU) |
| Cabezas de atencion | 16 query, 8 key-value (grouped-query attention), head size 64 |
| Codificacion posicional | RoPE (theta 10.000) |
| Normalizacion | RMSNorm (eps 1e-5) |
| Tokenizer | GPT-2 BPE, vocabulario de 50.257 |
| Sesgos | Ninguno |
| Datos de entrenamiento | NVIDIA ClimbMix (`nvidia/Nemotron-ClimbMix`), pre-tokenizado con GPT-2 |
| Tokens de entrenamiento | 80.000 millones |

## Arquitectura y entrenamiento

GTM-Vortex es un transformer decoder-only de tipo Llama con 12 capas, dimension oculta de 1024, MLP SwiGLU de 3072 y atencion grouped-query (16 cabezas de query y 8 de key-value, con head size de 64). Emplea RoPE con theta 10.000, RMSNorm con epsilon 1e-5 y ata los embeddings de entrada y salida, lo que reduce el numero de parametros dedicados a la tabla de vocabulario (50.257 entradas con tokenizer GPT-2 BPE). No tiene bias en las proyecciones lineales.

El entrenamiento se realizo sobre 80.000 millones de tokens de NVIDIA ClimbMix (`nvidia/Nemotron-ClimbMix`), pre-tokenizados con el tokenizer GPT-2. La model card no indica si hubo fases de pretraining adicionales, ajuste por instrucciones, RLHF o DPO; de hecho, califica explicitamente el modelo como base. Tampoco se documentan tasas de aprendizaje, numero de pasos ni composicion detallada del dataset mas alla de la fuente. No se describen innovaciones tecnicas especificas (decodificacion especulativa, atencion lineal, MoE u otras).

## Capacidades

- Generacion de texto por continuacion (autocompletado de prefijos), no ejecucion de instrucciones.
- Capacidades de razonamiento, resolucion de problemas y codigo derivadas del entrenamiento base: no se documentan fine-tunings especificos.
- Idiomas: unicamente ingles (`en`).
- Ventana de contexto de 1024 tokens, compartida entre prompt y tokens generados.
- Sin soporte documentado de tool calling, function calling, agentes o razonamiento multi-paso.
- Sin capacidades de vision, audio ni modo de "thinking".
- Modelo pequeno apto para ejecucion en CPU y en GPU de consumo.

## Casos de uso

- Continuacion de texto para experimentos academicos: el modelo puede recibir un prefijo y devolver completaciones probabilisticas, lo que lo hace util para estudiar sesgos, distribucion de tokens y efectos de la temperatura en un SLM.
- Prototipado de pipelines de inferencia: con solo 1 GB en bf16, sirve para validar despliegues de vLLM, llama.cpp o transformers antes de pasar a modelos mayores.
- Pruebas de cuantizacion: su tamano reduce los tiempos de conversion y permite comparar cuantizaciones (GGUF, bfloat16, float16) en entornos de investigacion.
- Clasificacion por continuacion: mediante plantillas de prompt se puede usar el logit de los tokens candidatos para tareas simples de etiquetado; su contexto de 1024 tokens limita los ejemplos a textos cortos.
- Educacion y divulgacion tecnica: exhibir en el aula o en talleres la estructura de un transformer Llama, el efecto del tokenizer GPT-2 y la diferencia entre un modelo base y uno ajustado por instrucciones.
- Experimentos de ajuste fino de bajo coste: el modelo cabeza (cabezas de entrenamiento) puede fine-tunearse rapidamente en una sola GPU de consumo para tareas concretas dentro del dominio ingles.
- Generacion de datos sinteticos de baja escala: util para producir muestras de texto en ingles que sirvan de semilla en estudios sobre calidad de datasets.

## Benchmarks y rendimiento

La model card incluye los siguientes benchmarks, todos con valor "TBD", por lo que no hay resultados publicados:

| Benchmark | Resultado |
|---|---|
| HellaSwag | TBD |
| ARC-Easy | TBD |
| ARC-Challenge | TBD |
| PIQA | TBD |
| ArithMark-4 | TBD |

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM aproximada: en bf16, alrededor de 1 GB, segun indica la propia model card. En fp16 seria similar; en cuantizaciones de 8 bits o 4 bits, inferior a 1 GB.
- Ejecucion en CPU: viable, dado el tamano y la declaracion explicita del autor de que corre en CPU.
- GPU recommendadas: no se especifican; por tamano, cabe en cualquier GPU de consumo actual (RTX 3060, RTX 4090, etc.) y sobradamente en A100, H100 o L4. No se aportan numeros de latencia ni throughput.
- Opciones de despliegue: transformers (`AutoModelForCausalLM`), compatible con text-generation-inference segun los tags del Hub; llama.cpp u ollama no estan confirmados en la informacion disponible.
- El contexto de 1024 tokens limita el uso en memoria KV-cache a un consumo muy bajo, por lo que no habra cuello de botella por esa via.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idioma | Licencia | Resultados publicados |
|---|---|---|---|---|---|
| OPENGCM/GTM-Vortex | 202,5 M | 1024 | Ingles | Apache 2.0 | TBD |
| GPT-2 (OpenAI) | 124 M / 355 M | 1024 | Ingles | MIT | Si |
| Llama 3.2 1B | 1.200 M | 8.192 | Multilingue | Llama 3.2 | Si |
| SmolLM2-135M | 135 M | 8.192 | Ingles/multilingue | Apache 2.0 | Si |

Comparado con GPT-2, Vortex duplica aproximadamente los parametros del 124M y emplea GQA y RoPE propios de disenos mas modernos, pero mantiene el mismo contexto de 1024 tokens y no tiene evaluaciones publicadas. Frente a SmolLM2-135M, Vortex tiene mas parametros pero un contexto ocho veces menor y una unica lengua. Frente a Llama 3.2 1B, Vortex es cinco veces menor, con contexto y multilingualidad claramente inferiores; su propuesta es esencialmente de investigacion. Las metricas de estos modelos comparables no se detallan en la informacion disponible, por lo que la comparacion de calidad no puede cuantificarse.

## Limitaciones y advertencias

- Modelo base: no sigue instrucciones; no debe usarse directamente como asistente conversacional.
- Contexto muy restringido (1024 tokens compartidos entre prompt y salida); cualquier plantilla larga producira truncamiento.
- Solo ingles: el rendimiento en otros idiomas, incluido castellano, no esta documentado y previsiblemente sera deficiente.
- Riesgo de alucinacion propio de un SLM de 200 M entrenado sin RLHF; la probabilidad de continuaciones plausibles pero falsas es alta.
- Sin benchmarks publicados: la calidad real frente a modelos equivalentes no puede verificarse todavia.
- Licencia Apache 2.0 permite uso comercial, pero no incluye garantias; conviene revisar las restricciones del dataset NVIDIA ClimbMix para cualquier derivado.
- Repositorio recien publicado (0 descargas, 1 like): no existe una comunidad que haya validado el modelo ni ejemplos en produccion.
- Sesgos y toxicidad no evaluados: no se ofrecen datos de sesgo ni de filtros de contenido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OPENGCM/GTM-Vortex
- Dataset de entrenamiento: https://huggingface.co/datasets/nvidia/Nemotron-ClimbMix
- Modelo anunciado como continuacion (GTM-Bismuth): no disponible en la informacion proporcionada
