# SLM-Records/veyra-ai__Veyra2-Apricot-50M-Base

## Resumen
Veyra2-Apricot-50M-Base es un modelo de lenguaje causal de 49,3 millones de parámetros desarrollado por SLM-Records dentro de la familia Veyra. Se trata de un modelo base (no ajustado por instrucciones) con arquitectura tipo Llama, entrenado desde cero sobre aproximadamente 20.000 millones de tokens con precisión bfloat16 y optimizador Muon. Su vocabulario reducido de 8.192 tokens, 16 capas y dimensión oculta de 512 lo sitúan en la categoría de small language model orientado a investigación y experimentación.

El modelo resuelve el problema de disponer de un punto de partida ligero y reproducible para estudiar entrenamiento desde cero, ajuste fino posterior y evaluación comparativa en la categoría sub-100M. Su relevancia actual radica en que permite ejecutar experimentos de preentrenamiento continuado y de benchmarking en hardware muy modesto, con una ventana de contexto de 1.024 tokens y un repositorio de apenas 0,2 GB.

La licencia Apache 2.0 y el formato safetensors con código personalizado (`custom_code`) facilitan su integración en pipelines de Transformers, aunque su condición de modelo base implica que no incorpora alineación conversacional ni capacidades de agente listas para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal tipo Llama (16 capas, hidden size 512, GQA, RoPE, RMSNorm, SwiGLU) |
| Parametros totales | 49.303.040 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1.024 tokens (usada en entrenamiento) |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors en bfloat16/float; no se declaran formatos GGUF ni cuantizaciones oficiales) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 0,2 GB) |

Detalles adicionales de arquitectura declarados por el autor: 8 cabezas de atencion, 2 KV heads, head dim 64, intermediate size 1408, vocabulario de 8192 tokens, activacion SiLU/SwiGLU, atencion con QKV-Norm y peso compartido entre embeddings de entrada y LM head.

## Arquitectura y entrenamiento
Se trata de un transformer causal tipo Llama entrenado desde cero, no derivado de un modelo preexistente. La pila consta de 16 capas con dimensión oculta 512, atención por grupos de consultas (GQA) con 8 cabezas de consulta y 2 KV heads, head dim de 64, normalización RMSNorm, activación SwiGLU/SiLU, codificación posicional RoPE y QKV-Norm en la atención. El tamaño intermedio es 1408 y el vocabulario de 8.192 tokens, con embeddings de entrada y LM head ligados. Los tokens especiales definidos son `<|bos|>`, `<|eos|>`, `<|pad|>`, `<|unk|>`, `<|im_start|>` e `<|im_end|>`.

El preentrenamiento se realizó en bfloat16 con optimizador Muon sobre aproximadamente 19.990.052.864 tokens, con 9.532 pasos, 2.097.152 tokens por paso, batch global de 2048 y secuencia de 1024. La mezcla de datos fue: FineWeb-Edu sample-10BT (45 %), Cosmopedia-v2 (30 %), DCLM-Edu (15 %) y FineMath finemath-3plus (10 %). La pérdida final de entrenamiento fue 2,5062, la pérdida de evaluación final 2,4978 y la perplejidad final 12,16. No se indica uso de RLHF ni DPO; el modelo se presenta como base sin ajuste por instrucciones.

## Capacidades
- Generación de texto causal y completión de secuencias, propio de un modelo base.
- Resolución de tareas de opción múltiple y evaluación de conocimiento científico (SciQ, ARC, SciCloze, OpenBookQA).
- Razonamiento básico de sentido común y física cotidiana (PIQA, HellaSwag, Winogrande).
- Respuestas de tipo sí/no sobre comprensión lectora (BoolQ).
- Aritmética elemental en el rango evaluado por ArithMark-2.0 y ArithMark-3.0.
- Punto de partida para ajuste fino por instrucciones, preentrenamiento continuado y experimentación en modelos pequeños.
- No dispone de tool calling ni function calling nativos declarados.
- No dispone de capacidades de agente, razonamiento multi-paso ni modo think.
- Solo soporta inglés.

## Casos de uso
- Investigación en preentrenamiento desde cero: usar el modelo como referencia reproducible (pesos abiertos, mezcla de datos explícita y métricas de pérdida documentadas) para comparar recetas de datos y optimizadores como Muon frente a AdamW en la escala de 50M.
- Experimentos de ajuste fino por instrucciones: al ser un modelo base con tokens `<|im_start|>` y `<|im_end|>` ya definidos en el tokenizador, es un candidato directo para SFT ligero con LoRA/QLoRA en una única GPU.
- Benchmarking de modelos pequeños: integrarlo en evaluaciones tipo lm-evaluation-harness y en el Open SLM Leaderboard para medir el efecto de cambios arquitectónicos en tareas de opción múltiple.
- Docencia y formación técnica: explicar de forma práctica el funcionamiento de GQA, RMSNorm, RoPE, weight tying y descomposición de mezclas de datos en un modelo de tamaño manejable.
- Prototipado de pipelines de generación en entornos de bajos recursos: inferencia local en CPU o GPU integradas para validar tokenizadores, plantillas y flujos de despliegue antes de escalar a modelos mayores.
- Generación de candidatos en tareas de opción múltiple: enmarcar preguntas científicas o de sentido común como selección entre alternativas, donde el modelo puntúa opciones mediante log-probabilidad (uso coherente con sus resultados en SciQ, PIQA y ARC).
- Evaluación comparativa de cuantizaciones: al ser tan pequeño, resulta idóneo para estudiar el impacto de la cuantización en perplejidad y precisión en tareas de opción múltiple antes de aplicar esos esquemas a modelos mayores.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (valores no verificados):

| Tarea | Dataset | Metrica | Valor | Fuente |
|---|---|---|---|---|
| Text generation | SciCloze-900 | Accuracy | 47,56 | Evaluación local |
| Multiple choice | SciQ | Accuracy | 72,70 | lm-evaluation-harness local |
| Multiple choice | SciQ | Normalized accuracy | 64,20 | lm-evaluation-harness local |
| Multiple choice | PIQA | Normalized accuracy | 62,13 | AxiomicLabs/Open_SLM_Leaderboard |
| Multiple choice | ARC-Easy | Normalized accuracy | 42,47 | AxiomicLabs/Open_SLM_Leaderboard |
| Multiple choice | ARC-Challenge | Normalized accuracy | 23,29 | AxiomicLabs/Open_SLM_Leaderboard |
| Multiple choice | HellaSwag | Normalized accuracy | 31,28 | AxiomicLabs/Open_SLM_Leaderboard |
| Multiple choice | Winogrande | Accuracy | 50,12 | lm-evaluation-harness local |
| Multiple choice | OpenBookQA | Accuracy | 17,60 | lm-evaluation-harness local |
| Multiple choice | OpenBookQA | Normalized accuracy | 28,80 | lm-evaluation-harness local |
| Question answering | BoolQ | Accuracy | 60,67 | lm-evaluation-harness local |
| Multiple choice | ArithMark-2.0 | Accuracy | 28,96 | AxiomicLabs/Open_SLM_Leaderboard |
| Multiple choice | ArithMark-3.0 | Accuracy | 31,60 | AxiomicLabs/Open_SLM_Leaderboard |

Desglose parcial de SciCloze-900 declarado en la model card: Biología 53,67 %; el resto del desglose por asignatura no está disponible en la información proporcionada. Métricas de entrenamiento: pérdida final de train 2,5062, pérdida de eval 2,4978 y perplejidad de eval 12,16.

## Requisitos de hardware
- VRAM para inferencia: en bfloat16/float16, los 49,3M de parámetros ocupan aproximadamente 0,1–0,2 GB de pesos; en contextos de 1.024 tokens el consumo total con caché KV y overhead de runtime se mantiene por debajo de 1 GB en la mayoría de configuraciones.
- GPU recomendadas: cualquier GPU moderna es sobredimensionada para este modelo. Funciona en RTX 3090/4090, A100, H100, así como en GPUs de gama de entrada y en CPU.
- Cabe holgadamente en GPU de consumo: sí, en cualquier GPU consumer reciente e incluso en hardware integrado.
- Opciones de despliegue: Transformers (librería declarada) con `trust_remote_code` por el código personalizado; el resto de runtimes (vLLM, llama.cpp, Ollama, TGI) no están confirmados oficialmente, aunque la arquitectura tipo Llama con RoPE y GQA es compatible con conversiones a GGUF si se dispone del código de referencia.
- Latencia y throughput: no disponibles en la información proporcionada. Con 49,3M de parámetros y 1.024 tokens de contexto, se espera una latencia por token muy baja tanto en CPU como en GPU, aunque no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| Veyra2-Apricot-50M-Base | 49,3M | 1.024 | Apache 2.0 | Base causal, inglés, tokens de chat definidos | Hugging Face, safetensors |
| SmolLM2-135M | 135M (aprox.) | No disponible en esta ficha | Apache 2.0 | Familia pequeña generalista | Hugging Face |
| Qwen2.5-0.5B | 0,5B (aprox.) | No disponible en esta ficha | Apache 2.0 | Multilingüe generalista | Hugging Face |

Los modelos comparables pertenecen al tramo de small language models sub-1B. La comparación de rendimiento directa no está disponible en la información proporcionada: el autor solo publica sus propias métricas en el model-index y no hay resultados de los competidores en este material. Las cifras de parámetros de los modelos alternativos corresponden a valores de referencia del sector y pueden variar según la versión consultada; recomiendo verificar sus model cards para contexto, licencias exactas y benchmarks.

## Limitaciones y advertencias
- Es un modelo base: no está ajustado por instrucciones ni alineado; no cabe esperar respuestas conversacionales coherentes sin fine-tuning o prompting estructurado.
- Sesgos conocidos: no disponibles de forma explícita en la documentación; al entrenarse sobre FineWeb-Edu, Cosmopedia-v2, DCLM-Edu y FineMath, heredará los sesgos y sesgos de dominio de esos corpora educativos.
- Riesgo de alucinación: alto en generación libre, propio de un modelo de 49M con ventana de 1.024 tokens y sin mecanismos de verificación.
- Limitación de idioma: entrenado y etiquetado solo para inglés; el rendimiento en español no está evaluado y previsiblemente será pobre.
- Limitación de contexto: 1.024 tokens en entrenamiento, insuficiente para documentos largos o conversaciones multi-turno extensas.
- Restricciones de licencia: Apache 2.0 permite uso comercial y modificaciones, pero exige conservar avisos de licencia y copyright; al ser un modelo base, la responsabilidad de alineación y seguridad recae en quien lo despliegue.
- Advertencia técnica: la librería require `trust_remote_code=True` para cargar el modelo, lo que implica ejecutar código del autor; auditar antes de usar en producción.
- Los benchmarks declarados están marcados como no verificados (`verified: false`) y en su mayoría provienen de evaluaciones locales del autor; tomar los números con cautela y reproducirlos antes de comparar.
- El modelo se publicó sin descargas ni likes en el momento de la consulta, sin historial de mantenimiento; puede considerarse de disponibilidad y soporte limitados.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/SLM-Records/veyra-ai__Veyra2-Apricot-50M-Base
- Repositorio referenciado por el autor: https://huggingface.co/veyra-ai/Veyra2-Apricot-50M-Base
- Leaderboard Open SLM: https://huggingface.co/spaces/AxiomicLabs/Open_SLM_Leaderboard
- SciCloze-900: veyra-ai/SciCloze-900 (referido en la model card; sin URL explícita disponible)
