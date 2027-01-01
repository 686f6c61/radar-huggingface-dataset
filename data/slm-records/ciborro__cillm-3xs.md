# SLM-Records/ciborro__CILLM-3XS

## Resumen

CILLM-3XS es un modelo de lenguaje base en ingles entrenado desde cero por Przemyslaw Ciborowski (ciborro) en una unica RTX 4090. Se publica bajo el identificador `SLM-Records/ciborro__CILLM-3XS` en Hugging Face y corresponde a la ejecucion v2 con tokenizador BPE de 16K, en el paso 407.619. No es un merge ni un fine-tune de otro modelo: utiliza la arquitectura Llama de Transformers por compatibilidad, pero sin pesos de Meta.

Con 29.784.192 parametros, 13 capas de decodificador y una ventana de contexto de 1.024 tokens, el modelo se posiciona como un SLM (small language model) de investigacion orientado a completado de texto, no a conversacion. Su relevancia radica en que documenta un entrenamiento completo desde cero en hardware de consumo, con ~6,68B de posiciones de tokens procesadas en unas ocho horas de entrenamiento activo, y en que publica resultados de evaluacion reproducibles con el LM Evaluation Harness.

El modelo esta pensado para experimentacion academica y para estudiar el comportamiento de modelos pequenos entrenados con datos filtrados de calidad (FineWeb-Edu, DCLM, Cosmopedia, FineMath 4+, Wikipedia y Project Gutenberg), no como asistente listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama de Transformers), RoPE, RMSNorm, SwiGLU |
| Parametros totales | 29.784.192 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; cuantizaciones GGUF no publicadas) |
| Idiomas soportados | Ingles (en) |
| Licencia | no disponible |
| Formato de pesos | safetensors (Transformers) |
| Capas | 13 |
| Dimension del modelo | 384 |
| Cabezas de atencion | 6 |
| Dimensión SwiGLU | 1.056 |
| Embeddings de entrada/salida | Compartidos (tied) |
| Tokenizador | Byte-level BPE con digitos individuales, 16.384 entradas (4 tokens especiales) |
| Tamano del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

CILLM-3XS es un transformer causal decoder-only de 13 capas, anchura 384, 6 cabezas de atencion, SwiGLU de anchura 1.056, RMSNorm y RoPE, con embeddings de entrada y salida compartidos. Usa la implementacion Llama de Transformers por compatibilidad, sin pesos de Meta. El tokenizador es un byte-level BPE de 16.384 entradas con digitos individuales, que antepone BOS y no anade EOS por defecto.

El entrenamiento se realizo con datos en ingles filtrados de FineWeb-Edu, DCLM, Cosmopedia, FineMath 4+, Wikipedia en ingles y Project Gutenberg, cubriendo aproximadamente 6,68B de posiciones de tokens (28,27 GB de texto) con un tamano de batch de 16.384 tokens. Se empleo precision mixta y los optimizadores Muon y AdamW durante cinco horas de entrenamiento activo, seguidas de tres horas con una tasa de aprendizaje menor manteniendo el estado del optimizador. El checkpoint final obtuvo la menor perdida de desarrollo retenida (1,01179 bits por byte). No se reporta RLHF, DPO ni otra fase de alineamiento.

## Capacidades

- Generacion de texto y completado de texto en ingles.
- Modelo base pretrained: no dispone de plantilla de chat ni de alineamiento conversacional.
- Capacidad limitada de razonamiento y respuesta a preguntas de opcion multiple, con resultados bajos en benchmarks (ver seccion de benchmarks).
- No se reporta soporte de tool calling ni function calling.
- No se reporta soporte de agentes ni de razonamiento multi-paso.
- Capacidades multilingues: solo ingles.
- Sin capacidad de vision ni audio.
- Sin modo de razonamiento explicito (no hay etiquetas think ni thinking mode).

## Casos de uso

- Investigacion sobre SLMs entrenados desde cero: reproduccion y analisis de runs de entrenamiento en hardware de consumo (RTX 4090) para estudiar curves de perdida y eleccion de checkpoints.
- Estudio del impacto del tokenizador: comparacion de un BPE de 16K con digitos individuales frente a otros tokenizadores en tareas numericas y de completado.
- Benchmarking de infraestructura de evaluacion: validacion del pipeline de LM Evaluation Harness con un modelo pequeno y reproducible, util para probar configuraciones de `acc_norm` y encodings.
- Generacion de texto experimental en entornos de bajo consumo: completados cortos utilitarios en entornos donde solo se dispone de CPU o de una GPU de gama media con poca VRAM.
- Docencia: ejemplo didactico de arquitectura Llama, RoPE, RMSNorm y SwiGLU con un modelo de ~30M de parametros que cabe en memoria y se inspecciona con facilidad.
- Ablaciones de entrenamiento: punto de partida controlado para experimentos de fine-tuning, curriculum de datos o tecnicas de regularizacion sobre un modelo base pequeno y sin contaminacion de pesos externos.
- Estudio de sesgos y memorizacion: analisis de que sesgos y material inseguro aparecen en un modelo base entrenado con datos filtrados pero sin alineamiento posterior.

## Benchmarks y rendimiento

Evaluacion zero-shot del autor, sin plantilla de chat, FP32, BOS activado, usando LM Evaluation Harness 0.4.12 con backend HFLM (Transformers 4.57.6) y agregacion local de log-likelihood normalizada por longitud (`acc_norm`). Sin preguntas omitidas (58.032 elecciones totales).

| Tarea | Split | Correctas | acc_norm |
|---|---|---|---|
| HellaSwag | validation | 2951/10042 | 29,39% |
| PIQA | validation | 1088/1838 | 59,19% |
| ARC-Easy | test | 911/2376 | 38,34% |
| ARC-Challenge | test | 283/1172 | 24,15% |

No se evaluo ArithMark-4. Los resultados son mediciones del autor, no verificadas por un leaderboard independiente. Durante el entrenamiento se monitorizaron puntuaciones de benchmarks publicos para decidir cual de tres runs completos se liberaba, pero no se usaron como objetivo de gradiente ni para seleccionar checkpoint dentro del run; por tanto, la evaluacion publica no es ciega. El filtrado de datos se reviso contra solapamiento con benchmarks, aunque no garantiza contaminacion cero ni la exclusion de parafrasis.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 (29,78M de parametros de ~119 MB de pesos), con el pico adicional de activaciones y KV cache de 1.024 tokens muy reducido; en FP16/bf16 ocupa aproximadamente la mitad.
- GPU recomendadas: cualquier GPU con soporte de PyTorch; tambien funciona en CPU. Una RTX 4090 es gran exceso para inferencia y solo es necesaria para reproducir el entrenamiento completo.
- Cabe en cualquier GPU de consumo actual y en GPUs integradas o incluso en CPU; tambien en Apple Silicon.
- Opciones de despliegue: Transformers (driver principal), text-generation-inference (el repo lleva tag `text-generation-inference` y `endpoints_compatible`), servidores compatibles con la API de OpenAI a traves de endpoints. No hay pesos GGUF publicados para llama.cpp u Ollama.
- Latencia y throughput estimados: no disponibles. El entrenamiento completo activo fue de cinco horas mas tres horas de ajuste sobre una RTX 4090 con batch de 16.384 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| CILLM-3XS | 29,8M | 1.024 | no disponible | Base en ingles, entrenado desde cero en RTX 4090; HellaSwag 29,39%, PIQA 59,19% |
| Llama-3.2-1B | 1.240M | 131.072 | Llama 3.2 Community License | Base y instruct, multilingue, alineado |
| Qwen2.5-0.5B | 494M | 32.768 | Apache 2.0 | Base e instruct, multilingue, con RLHF en variantes instruct |
| SmolLM2-135M | 135M | 8.192 | Apache 2.0 | Base e instruct, entrenado con datos de alta calidad |

La comparativa con modelos de la misma categoria (~30M de parametros) no esta disponible porque los metadatos y la model card no citan modelos analogos de referencia.

## Limitaciones y advertencias

- Es un modelo de investigacion para completado de texto, no un asistente de chat: no existe plantilla de chat ni alineamiento.
- Puede repetir texto, fabricar hechos y reproducir sesgos o material inseguro. El autor advierte explicitamente de no basar decisiones en su salida.
- Contexto muy limitado: 1.024 tokens, insuficiente para documentos largos o conversaciones extensas.
- Solo entrenado en ingles; el rendimiento en otros idiomas no esta garantizado ni documentado.
- La licencia no esta disponible: no puede asumirse uso comercial sin consultar al autor.
- Los resultados de benchmarks son mediciones propias, no verificadas de forma independiente, y la evaluacion no es ciega respecto al desarrollo (se monitorizaron benchmarks publicos durante el entrenamiento).
- El filtrado de datos contra solapamiento con benchmarks no garantiza ausencia total de contaminacion ni de parafrasis.
- No hay cuantizaciones publicadas ni adaptadores de instruccion; cualquier uso en produccion requeriria fine-tuning propio y una revision legal de la licencia.
- El identificador del repo en el Hub (`SLM-Records/ciborro__CILLM-3XS`) difiere del `repo` mostrado en el ejemplo de la model card (`ciborro/CILLM-3XS`), lo que puede afectar a la carga directa con `from_pretrained`.

## Enlaces

- Hugging Face: https://huggingface.co/SLM-Records/ciborro__CILLM-3XS
- Model card de referencia (repo citado en el ejemplo): https://huggingface.co/ciborro/CILLM-3XS
- LM Evaluation Harness: https://github.com/EleutherAI/lm-evaluation-harness
- Tareas referenciadas en el entrenamiento: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu y https://huggingface.co/datasets/mlfoundations/dclm
- Metodologia de evaluacion: https://github.com/EleutherAI/lm-evaluation-harness (version 0.4.12 citada en la model card)
