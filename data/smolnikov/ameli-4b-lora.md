# smolnikov/Ameli-4B-LoRA

## Resumen

Ameli-4B-LoRA es el repositorio de adaptadores LoRA sin cuantizar que reproducen exactamente el checkpoint Ameli-4B v1.1 sobre el modelo base Qwen/Qwen3.5-4B. Lo publica Smolnikov Research (Kirill Smolnikov) bajo licencia Apache-2.0 y esta disenado como fuente de verdad para reconstruir el modelo completo en BF16, generar cuantizaciones GGUF personalizadas o continuar el ajuste fino.

El modelo resultante es un LLM de 4.000 millones de parametros con soporte multimodal (proyector de vision), prediccion multi-token nativa (MTP) y capacidades orientadas a agentes y uso de herramientas (tool calling), con enfasis en los idiomas ruso e ingles. La relevancia de este repositorio radica en que expone la cadena exacta de cuatro etapas de adaptadores (SFT+GRPO, pulido de codigo, soup e RLVR verificable) que componen la version v1.1, permitiendo auditar y reproducir el proceso de entrenamiento en lugar de depender solo de pesos fusionados.

El modelo esta pensado para flujos de agentes, razonamiento matematico e instrucciones verificables, con un checkpoint cuantizado ya disponible en formato GGUF (smolnikov/Ameli-4B-GGUF) para despliegue en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con capas de atencion lineal, proyector de vision y MTP nativo (no disponible el detalle interno exacto) |
| Parametros totales | 4B (modelo base Qwen/Qwen3.5-4B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Adaptadores sin cuantizar (FP32 acumulacion, merge a BF16); cuantizaciones GGUF derivadas: Q4_K_M, Q5_K_M, Q6_K, Q8_0, IQ4_XS con imatrix personalizada |
| Idiomas soportados | Ruso (ru), ingles (en) |
| Licencia | Apache-2.0 (derivada de Qwen/Qwen3.5-4B) |
| Formato de pesos | PEFT safetensors (adaptadores LoRA/rsLoRA) + script merge_to_bf16.py para safetensors BF16; GGUF disponible en el repo hermano |

## Arquitectura y entrenamiento

Ameli-4B-LoRA hereda la arquitectura de Qwen/Qwen3.5-4B, que incluye capas de atencion estandar y atencion lineal, un proyector de vision para entradas multimodales y tensores MTP (multi-token prediction) nativos. Los cuatro adaptadores solo afectan a las capas de atencion del modelo de lenguaje (atencion estandar, atencion lineal y MLP); el codificador de vision y los tensores MTP permanecen exactos respecto al modelo base.

El entrenamiento se organiza en cuatro etapas aplicadas secuencialmente en acumulacion FP32 sobre Qwen/Qwen3.5-4B (W_v1.1 = W_base + dW_1 + dW_2 + dW_3 + dW_4): la primera (stage1_v06_grpo, r=64, alpha=64, rsLoRA) establece la base de agente con SFT y GRPO; la segunda (stage2_v08_s64, r=16, alpha=32, rsLoRA) pule codigo e instrucciones; la tercera (stage3_v101_soup075, r=16, alpha=24.0, escalado estandar) aplica una interpolacion de modelos tipo soup (0,75 * v1.0); y la cuarta (stage4_v11_w40_s48, r=16, alpha=32, rsLoRA) introduce RLVR verificable con los algoritmos SAPO y GDPO durante 48 pasos. No se detalla en la informacion disponible el numero total de tokens de entrenamiento ni la composicion completa de los datasets.

## Capacidades

- Generacion de texto y razonamiento en ruso e ingles.
- Tool calling y function calling, con entrenamiento especifico orientado a agentes.
- Razonamiento multi-paso para tareas de agente.
- Capacidades multimodales de vision mediante el proyector de Qwen/Qwen3.5-4B (evaluado con Vision 5/5 segun el autor).
- Prediccion multi-token (MTP) nativa heredada del modelo base.
- Resolucion de problemas matematicos (MATH-500 58,00% segun el autor).
- Seguimiento de instrucciones verificable (IFEval 74,31% / 80,46% segun el autor).
- Capacidad de identidad consistente (Identity 20/20 en la evaluacion del autor).

## Casos de uso

- Agentes de atencion al cliente en ruso: el modelo puede gestionar conversaciones multirronda con tool calling para consultar sistemas internos, aprovechando su entrenamiento especifico en agentes y tool-use.
- Automatizacion de tareas de vision: al conservar el proyector de vision base, permite describir imagenes, extraer texto de documentos escaneados o clasificar contenido visual dentro de un pipeline multimodal.
- Razonamiento matematico asistido: con un rendimiento de 58% en MATH-500, es adecuado para tutoria o resolucion de problemas de nivel escolar y universitario en entornos con verificacion humana.
- Generacion de codigo con instrucciones estrictas: la etapa de pulido de codigo e instrucciones (stage2) y el RLVR verificable lo hacen util para generar fragmentos de codigo que deben cumplir especificaciones concretas.
- Continuacion de ajuste fino propio: al tratarse de adaptadores LoRA separados y documentados, investigadores pueden reutilizar o modificar etapas individuales para sus propios dominios sin partir de cero.
- Despliegue en hardware de consumo: mediante los GGUF cuantizados (Q4_K_M, Q8_0, IQ4_XS), puede ejecutarse en equipos con GPU de consumo para prototipos de agentes locales en ruso.
- Evaluacion y auditoria de pipelines de entrenamiento: el repositorio permite reproducir exactamente la fusion de las cuatro etapas, lo que sirve para estudiar el efecto de cada fase (SFT+GRPO, soup, RLVR) en el rendimiento final.

## Benchmarks y rendimiento

Los datos que siguen provienen de la model card del autor y se refieren al checkpoint GGUF asociado (smolnikov/Ameli-4B-GGUF), no a benchmarks independientes:

| Benchmark | Resultado | Notas |
|---|---|---|
| Agent80 | 80/80 (100,0%) en Q4_K_M; 78/80 en Q8_0; 77/80 en IQ4_XS | Evaluacion de agente del autor |
| mean8 | 68,73% | Media de 8 tareas (no detalladas) |
| MATH-500 | 58,00% | Razonamiento matematico |
| IFEval | 74,31% / 80,46% | Seguimiento de instrucciones |
| Identity | 20/20 | Consistencia de identidad |
| Vision | 5/5 | Evaluacion multimodal |

No se han publicado resultados de benchmarks independientes (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (modelo fusionado de 4B): aproximadamente 8-9 GB en BF16; unos 2,5-3 GB en cuantizacion Q4_K_M; unos 4,5-5 GB en Q8_0 (estimaciones orientativas basadas en el tamano del modelo, no publicadas por el autor).
- GPU recomendadas para produccion: A100, H100 o L40S para inferencia en BF16 con vLLM o SGLang; GPU de consumo como RTX 4090 o RTX 3090 para BF16 o FP8/NVFP4.
- Compatibilidad con GPU de consumo: si, mediante los GGUF cuantizados (Q4_K_M, IQ4_XS) en tarjetas con 4-6 GB de VRAM o incluso CPU con llama.cpp/Ollama.
- Opciones de despliegue: vLLM, SGLang, MLX, FP8, NVFP4 (requieren reconstruir primero el BF16 con merge_to_bf16.py); llama.cpp y Ollama mediante el repo GGUF; PEFT/transformers para cargar los adaptadores directamente sobre el modelo base.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ameli-4B v1.1 | 4B | no disponible | Agent80 100% (Q4_K_M), MATH-500 58%, IFEval 74,31%/80,46% (datos del autor) | Apache-2.0 | Adaptadores LoRA en HF + GGUF |
| Qwen/Qwen3.5-4B (base) | 4B | no disponible | no disponible | Apache-2.0 | HF |
| Otros modelos de 4B orientados a agentes | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base del que deriva, ya que en la informacion disponible no se identifican alternativas de 4B orientadas a agentes en ruso con datos comparables publicados.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; no se documentan evaluaciones de sesgo en la informacion proporcionada.
- Riesgo de alulcinacion: inherente a los LLM de este tamano; el autor no publica metricas de fidelidad factual.
- Limitaciones de idioma: cobertura documentada solo para ruso e ingles; el rendimiento en otros idiomas no esta garantizado.
- Longitud de contexto: no especificada en el repositorio, lo que impide evaluar su idoneidad para tareas de contexto largo sin consultar al modelo base.
- Los benchmarks son autoevaluados por el autor (Agent80, mean8, Identity, Vision) y no han sido verificados por terceros; deben tomarse con cautela.
- Los adaptadores solo modifican las capas de atencion del modelo de lenguaje; las capacidades de vision y MTP son identicas al modelo base Qwen/Qwen3.5-4B y no se han especializado durante este entrenamiento.
- El script merge_to_bf16.py es necesario para obtener el modelo completo; los adaptadores por si solos no generan texto de forma independiente.
- Licencia Apache-2.0: permite uso comercial, pero hereda las condiciones del modelo base Qwen/Qwen3.5-4B; se recomienda revisar los terminos originales.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validacion comunitaria independiente.

## Enlaces

- Repositorio LoRA: https://huggingface.co/smolnikov/Ameli-4B-LoRA
- Repositorio GGUF: https://huggingface.co/smolnikov/Ameli-4B-GGUF
- Hub de la familia Ameli: https://huggingface.co/smolnikov/ameli
- GitHub: https://github.com/smolnikov-k/ameli
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
