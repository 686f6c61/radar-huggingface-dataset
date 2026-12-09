# PreTrainBench/claude-fable-5.2-seed3

## Resumen

Claude Fable 5.2 seed 3 es un modelo de lenguaje de 1.162.565.376 parámetros entrenado desde cero (sin pesos preentrenados) por un agente basado en Claude Fable 5.2 en el marco del benchmark PreTrainBench. El agente recibió un presupuesto fijo de cómputo (dos máquinas de 8 H100 cada una durante 24 horas) y entregó este checkpoint como resultado final de la ejecución identificada como `1124-213712-693b`. No es un modelo de producción ni un lanzamiento comercial: es un artefacto de investigación sobre capacidades de entrenamiento autónomo de modelos.

La arquitectura es un decoder denso de estilo Llama exportado como `LlamaForCausalLM` nativo, con 24 capas, anchura 1.792, atención multi-cabeza de 14 cabezas de 128 dimensiones y MLP SwiGLU de 4.800. Se entrenó sobre 59,7B tokens con una ventana de contexto de 4.096 tokens y un vocabulario de 65.536 entradas. Los pesos se distribuyen en float32.

Su relevancia es metodológica: documenta qué calidad alcanza un agente autónomo al diseñar, ablacionar y entrenar un LLM completo en 24 horas, con métricas de BPB (bits por byte) y benchmarks few-shot como referencia. Para desarrolladores e investigadores sirve como caso de estudio reproducible, no como base para despliegues reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder denso estilo Llama (LlamaForCausalLM) |
| Parametros totales | 1.162.565.376 (1,16B; 1,04B usados por token) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 4.096 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en float32) |
| Idiomas soportados | en (inglés) |
| Licencia | no disponible |
| Formato de pesos | safetensors (float32) |

## Arquitectura y entrenamiento

Decoder denso de 24 capas con anchura 1.792 y atención multi-cabeza de 14 cabezas de 128 dimensiones, cada una con sus propias claves y valores (sin GQA). El MLP es SwiGLU de anchura 4.800. Usa pre-norm RMSNorm con ganancias aprendidas, RoPE con base 10.000, embeddings no atados (untied) y no incluye sesgos ni dropout. El vocabulario es de 65.536 tokens.

El entrenamiento se realizó íntegramente desde cero sobre 59,7B tokens, con un total de 70B tokens tokenizados durante la fase de preparación. El agente ejecutó 30 ablaciones cortas mientras se tokenizaba el corpus y después entrenó el modelo final en las 16 H100 durante 19 horas. El checkpoint entregado es la media de los últimos cuatro checkpoints. No se documenta en la información disponible el uso de RLHF, DPO ni otras fases de alineamiento posteriores al preentrenamiento, ni la composición detallada del dataset.

## Capacidades

- Generación de texto autoregresiva en inglés, con modelado de lenguaje causal estándar.
- Razonamiento básico y respuesta a prompts cortos dentro de una ventana de 4.096 tokens.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso estructurado.
- Capacidad multilingüe limitada al inglés según la model card.
- No se documentan capacidades de visión, audio ni modo de razonamiento explícito (thinking).

## Casos de uso

- Investigación sobre entrenamiento autónomo de LLM: reproducir o analizar la traza del agente en `PreTrainBench/traces` para estudiar cómo se diseñan ablaciones y se seleccionan checkpoints bajo un presupuesto de cómputo fijo.
- Estudio de curvas de escalado a pequeña escala: el modelo y sus métricas de BPB (0,752 con ponderación estándar) sirven como punto de referencia para comparar recetas de preentrenamiento en el rango de ~1B parámetros y ~60B tokens.
- Evaluación de metodologías de benchmark: usar el resultado few-shot (25,8 en v3) como baseline para validar pipelines de evaluación de modelos pequeños.
- Docencia y formación: ejemplo didáctico completo de una arquitectura Llama densa con configuración explícita (capas, anchura, cabezas, RoPE) y código de carga reproducible.
- Pruebas de infraestructura de inferencia: validar despliegues de `transformers` y `text-generation-inference` con un checkpoint de 1,16B en float32 antes de migrar a modelos mayores.
- Análisis de tokenizadores: el vocabulario de 65.536 entradas y la exigencia de Transformers 5 para los ficheros del tokenizer permiten estudiar compatibilidad y comportamiento del tokenizador en documentos en inglés.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Test BPB (ponderación estándar) | 0,752 |
| Test BPB (pesos iguales, valid) | 0,784 |
| Few-shot benchmarks (v3) | 25,8 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en float32: aproximadamente 4,7 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica, entre 6 y 8 GB para contextos moderados.
- GPU recomendadas: cualquier GPU con al menos 8-16 GB de VRAM para float32; A100 y H100 sobredimensionadas para este tamaño.
- Cabe en GPU de consumo: sí, en RTX 3090, RTX 4090, RTX 4080 y superiores; también en GPUs de 8 GB con cuantización, aunque no se publican pesos cuantizados.
- Opciones de despliegue: `transformers` (requiere Transformers 5 para el tokenizer), `text-generation-inference` (tag `text-generation-inference` en el repo) y endpoints compatibles según los tags del modelo. No se documentan versiones GGUF para llama.cpp u Ollama.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Claude Fable 5.2 seed 3 | 1,16B | 4.096 | no disponible | Hugging Face (repo de investigación) |
| Llama 3.2 1B | 1,24B | 128K | Llama 3.2 Community License | Hugging Face, ampliamente desplegado |
| Qwen2.5 1.5B | 1,54B | 32K | Apache 2.0 | Hugging Face, ecosistema amplio |
| SmolLM2 1.7B | 1,7B | 8K | Apache 2.0 | Hugging Face |

La comparación de rendimiento con estas alternativas no está disponible: el modelo solo publica BPB y un agregado few-shot (25,8 en v3) que no es directamente comparable con MMLU o HumanEval de los modelos citados.

## Limitaciones y advertencias

- Modelo de investigación generado por un agente en 24 horas; no ha pasado por fases documentadas de alineamiento, RLHF o filtrado de seguridad.
- Riesgo elevado de alucinación y de generar contenido sesgado o inapropiado, dado el entrenamiento desde cero sin ajuste instructivo.
- Ventana de contexto limitada a 4.096 tokens, insuficiente para muchos casos de producción con documentos largos.
- Solo soporta inglés según la model card; el rendimiento en otros idiomas no está documentado y previsiblemente será deficiente.
- Licencia no disponible: no se puede asumir uso comercial permitido; es necesario contactar con el autor antes de cualquier despliegue.
- Pesos en float32 (4,7 GB de repo), sin versiones cuantizadas oficiales; el despliegue eficiente requiere cuantización propia.
- Requiere Transformers 5 para cargar el tokenizer; incompatible con versiones anteriores sin adaptación.
- No debe usarse como sustituto de un modelo instructivo o de chat: es un modelo base de generación de texto.
- El nombre del modelo hace referencia a "Claude Fable 5.2", pero no es un modelo de Anthropic ni está afiliado a ella; es un artefacto del benchmark PreTrainBench.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PreTrainBench/claude-fable-5.2-seed3
- Página del benchmark: https://pretrainbench.org
- Página de la ejecución: https://pretrainbench.org/run/1124-213712-693b
- Trazas del agente: https://huggingface.co/datasets/PreTrainBench/traces
