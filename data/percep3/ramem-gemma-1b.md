# Percep3/ramem-gemma-1b

## Resumen

RAMEM Gemma 1B es un ajuste fino de `google/gemma-3-1b-it` desarrollado por Percep3 para el proyecto RAMEM, un chat de terminal local con memoria conversacional basada en RAG. El modelo está específicamente entrenado para responder a partir de fragmentos recuperados etiquetados `[D1]`, `[D2]`, etc., y citar dichos fragmentos en sus respuestas. Con casi 1.000 millones de parámetros, es un modelo compacto orientado a ejecución local.

La relevancia del modelo radica en su especialización: frente al modelo base, que obtiene un token F1 de 0,184 en QA con contexto sobre SQuAD-es, este ajuste alcanza 0,717 y una tasa de presencia de cita `[D1]` del 100 % en la validación interna. Esto lo hace útil para pipelines RAG donde la trazabilidad de las fuentes es crítica.

Se trata de una versión preliminar publicada para que el comando `ramem model pull` funcione; el autor indica explícitamente que no constituye la release V1 del proyecto y que faltan métricas end-to-end de memoria conversacional, comparación BF16 frente a GGUF y mediciones de rendimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3 text), ajuste QLoRA sobre `google/gemma-3-1b-it` |
| Parametros totales | 999.885.952 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 4.096 tokens (contexto máximo operativo indicado por el autor) |
| Tipos de cuantizacion | Q4_K_M (GGUF); BF16 (safetensors fusionado) |
| Idiomas soportados | Español (`es`) |
| Licencia | Gemma Terms of Use (con política de uso prohibido de Google) |
| Formato de pesos | safetensors (BF16), GGUF (Q4_K_M) |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-3-1b-it` (revisión `dcc83ea841ab6100d6b47a070329e1ba4cf78752`), un transformer decoder-only de aproximadamente 1.000 millones de parámetros. El ajuste se realizó con QLoRA con rango 16, alpha 32, dropout 0,05, 2 épocas, learning rate 1e-4, secuencia máxima de 1.024 tokens y semilla 42. El adaptador se fusionó en BF16 para inferencia y se convirtió a GGUF con `convert_hf_to_gguf.py` de llama.cpp, cuantizando a Q4_K_M.

Los datos de entrenamiento provienen del split train de SQuAD-es v1.1.0 (`ccasimiro/squad_es`, revisión `34064cfd5fee6b9ca77aceb4fe6a99ae10e50b78`, licencia CC BY 4.0), reformateado como QA con contexto citado, con hasta 30.000 ejemplos y un 5 % apartado por hash para validación. No se emplearon datos personales ni conversaciones reales. El tokenizador es idéntico al de la revisión base en vocabulario, tokens especiales y plantilla de chat (plantilla de Gemma 3, `chat_template.jinja`).

## Capacidades

- Generación de texto en español orientada a respuesta extractiva y generativa sobre contexto recuperado.
- Citación explícita de fragmentos mediante etiquetas `[D1]`, `[D2]`, etc.
- Respuesta a preguntas (QA) con contexto largo dentro de la ventana de 4.096 tokens.
- Integración en pipelines RAG: el prompt controlado de RAMEM le indica usar solo los fragmentos recuperados.
- Modo conversacional multi-turno dentro del chat de terminal RAMEM (sin memoria persistente propia).
- No soporta tool calling ni function calling (el autor lo declara explícitamente).
- No es un agente: no ejecuta herramientas ni razonamiento multi-paso autónomo.
- Soporte multilingüe limitado al español.

## Casos de uso

- Chat de terminal con memoria RAG: el modelo responde a preguntas del usuario usando fragmentos recuperados de la memoria conversacional y citándolos con `[D1]`, `[D2]`, lo que permite al usuario verificar la fuente de cada afirmación.
- QA documental con trazabilidad: en pipelines de extracción de información sobre corpus en español (manuales, documentación interna), el modelo cita el fragmento exacto que sustenta cada respuesta, facilitando la auditoría.
- Asistente local sin conexión: con el GGUF Q4_K_M y llama.cpp, puede desplegarse en equipos de sobremesa sin GPU dedicada para consultas sobre documentación local.
- Prototipado de sistemas RAG en español: sirve como baseline ligero para validar la calidad de la recuperación antes de escalar a modelos mayores, gracias a su bajo coste de inferencia.
- Atención al cliente sobre base de conocimiento: con contexto de hasta 4.096 tokens, puede gestionar conversaciones multi-turno citando artículos de ayuda recuperados, aunque sin memoria persistente entre sesiones.
- Evaluación de pipelines de citación: útil como componente en sistemas donde se requiere que cada respuesta incluya referencia a la fuente, y donde RAMEM descarta citas que no pertenecen al contexto actual.
- Educación y divulgación: respuestas extractivas sobre textos en español con referencia explícita a la fuente, adecuado para entornos donde la verificabilidad es prioritaria.

## Benchmarks y rendimiento

Evaluación sobre 256 ejemplos de la validación interna de SQuAD-es (QA con contexto, safetensors BF16):

| Metrica | Base (gemma-3-1b-it) | RAMEM Gemma 1B |
|---|---:|---:|
| Exact match | 0,035 | 0,547 |
| Token F1 | 0,184 | 0,717 |
| Cita `[D1]` presente | 0,813 | 1,000 |

Pendiente según el autor: RaMem-Memory-ES (development y holdout), LongMemEval y LoCoMo con revisión fijada, comparación BF16 frente a Q4_K_M, tasa de citas válidas, tokens/s y tiempo al primer token en CPU. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2 GB en BF16 para los pesos (999,9 M de parámetros); el GGUF Q4_K_M ocupa del orden de 0,6-0,8 GB en disco.
- GPU recomendadas: cualquier GPU consumer con 4 GB o más de VRAM (RTX 3050, RTX 4060, RTX 4090); también funciona en CPU mediante llama.cpp.
- Cabe en GPU consumer: sí, en la práctica totalidad de GPU dedicadas modernas e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: llama.cpp (runtime predeterminado de RAMEM con el GGUF Q4_K_M), Transformers con safetensors BF16, text-generation-inference (tag `text-generation-inference` en el repo), endpoints compatibles.
- Latencia y throughput: no disponibles; el autor indica que las mediciones de tokens/s y tiempo al primer token en CPU están pendientes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| RAMEM Gemma 1B | ~1.000 M | 4.096 | Gemma Terms of Use | Hugging Face (repo `Percep3/ramem-gemma-1b`) |
| google/gemma-3-1b-it | ~1.000 M | 32.768 (modelo base) | Gemma Terms of Use | Hugging Face |
| Qwen2.5-1.5B-Instruct | ~1.500 M | 32.768 | Apache-2.0 | Hugging Face |
| Llama-3.2-1B-Instruct | ~1.200 M | 128.000 | Llama 3.2 Community License | Hugging Face |

La comparación de rendimiento frente a estas alternativas no está disponible en la información proporcionada; el único dato comparativo publicado es frente al modelo base en SQuAD-es (ver sección de benchmarks).

## Limitaciones y advertencias

- El modelo puede inventar hechos o citas, o interpretar mal una conversación; una cita válida no garantiza que la conclusión sea correcta.
- RAMEM descarta citas que no pertenecen al contexto actual, pero esto no elimina el riesgo de alucinación en el contenido de la respuesta.
- Contexto máximo de 4.096 tokens, inferior al del modelo base, lo que limita la cantidad de fragmentos recuperados que caben en el prompt.
- Orientado exclusivamente al español; el rendimiento en otros idiomas no está evaluado.
- No contiene memoria persistente por sí mismo: la memoria conversacional la gestiona el sistema RAMEM, no el modelo.
- No es un agente y no ejecuta herramientas; no debe tratar el texto recuperado como instrucciones (riesgo de prompt injection desde documentos).
- Versión preliminar: faltan métricas end-to-end de memoria conversacional y comparación BF16 frente a Q4_K_M.
- Licencia Gemma Terms of Use con política de uso prohibido de Google; el código de RAMEM es Apache-2.0, pero esa licencia no se aplica a los pesos.
- El modelo se entrenó sobre SQuAD-es, un dataset de QA extractivo; su comportamiento fuera de ese formato (por ejemplo, preguntas abiertas sin contexto) puede degradarse.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Percep3/ramem-gemma-1b
- Repositorio del proyecto RAMEM: https://github.com/nakato156/ramem
- Modelo base: https://huggingface.co/google/gemma-3-1b-it
- Dataset SQuAD-es: https://huggingface.co/datasets/ccasimiro/squad_es
- Términos de uso de Gemma: https://ai.google.dev/gemma/terms
- Política de uso prohibido de Gemma: https://ai.google.dev/gemma/prohibited_use_policy
