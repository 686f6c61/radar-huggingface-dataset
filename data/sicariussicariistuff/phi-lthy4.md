# SicariusSicariiStuff/Phi-lthy4

## Resumen

Phi-lthy4 es un ajuste fino experimental del modelo microsoft/phi-4 (11.933.127.680 parámetros) desarrollado por el usuario independiente SicariusSicariiStuff. El autor lo presenta explícitamente como una prueba de concepto: partiendo de Phi-4, aplicó una fase de preentrenamiento continuado (CPT) sobre datos orgánicos, un ajuste supervisado (SFT) intensivo orientado a roleplay y conversación, y técnicas de fusión de modelos, poda de parámetros y upscaling. El resultado es un modelo de 11,9B parámetros con licencia MIT, pensado para generación de texto creativo y diálogo de rol, no como asistente generalista.

La motivación declarada es la opuesta a la tendencia actual de modelos "asistente" saturados de datos sintéticos y alineados para seguridad: el autor sostiene que el preentrenamiento sanitizado de la familia Phi limita la creatividad y produce respuestas genéricas. Para corregirlo, eliminó capas del modelo original mediante mergekit (poda agresiva de parámetros asociados a matemáticas) y fusionó el resultado con modelos no relacionados, lo que según el autor produce una huella arquitectónica atípica. Un paper externo sobre fingerprinting de modelos cita este modelo como "inclasificable" por métodos tradicionales basados en arquitectura.

Es relevante ahora como caso de estudio de modificación estructural profunda de un modelo abierto: demuestra que con recursos modestos (2x A6000, unas dos semanas de trabajo intermitente, aproximadamente 1B de tokens de entrenamiento según el autor) se puede alterar sustancialmente el comportamiento y la estructura de un modelo de 12B. No obstante, carece de benchmarks publicados, su contexto es limitado (16k) y su orientación es claramente de nicho.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only derivado de Phi-4, con capas eliminadas y fusión con otros modelos (detalles exactos no disponibles) |
| Parametros totales | 11.933.127.680 |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | 16k tokens (según la model card) |
| Tipos de cuantizacion | El autor enlaza una sección de cuantizaciones en la model card; los formatos concretos no están detallados en la información disponible |
| Idiomas soportados | en (inglés) |
| Licencia | MIT |
| Formato de pesos | safetensors (librería transformers; tag llama) |

## Arquitectura y entrenamiento

El modelo parte de microsoft/phi-4 y aplica una modificación estructural profunda: según la model card, se eliminaron capas ("yeeted some useless neurons that dealt with math") mediante mergekit, se realizó una fusión con modelos no relacionados y un upscaling posterior. El autor describe el proceso como "cirugía cerebral" de LLM y afirma que la huella arquitectónica resultante es atípica hasta el punto de que un paper de fingerprinting basado en gradientes (arXiv 2506.01631) lo clasifica como inclasificable. No se detallan en la información disponible el número exacto de capas eliminadas, las dimensiones internas resultantes ni la composición exacta de las fusiones.

El entrenamiento consistió en una fase de preentrenamiento continuado (CPT) sobre lo que el autor describe como datos orgánicos de alta calidad (en contraste con los datos sintéticos de la serie Phi), seguida de un SFT extensivo orientado a roleplay y conversación. El autor indica haber entrenado aproximadamente 1B de tokens (perdió la cuenta) en unas dos semanas de trabajo intermitente sobre 2x A6000. No se especifican en la información disponible detalles sobre RLHF, DPO, composición exacta del dataset ni hiperparámetros.

## Capacidades

- Generación de texto conversacional y creativo, con especial orientación a roleplay multi-turno.
- Escritura creativa y narrativa: el autor la destaca como su principal fortaleza, con énfasis en reducir respuestas genéricas ("SLOP").
- Conversación de rol con personajes: soporta diálogos sostenidos en inglés.
- Razonamiento matemático básico residual: el autor indica que "probablemente aún pueda resolver una pregunta matemática básica", aunque recomienda una calculadora.
- Capacidad multilingüe: limitada al inglés según la model card.
- Tool calling / function calling: no disponible (no documentado).
- Soporte de agentes y razonamiento multi-paso: no disponible (no documentado; el recorte de capas y el enfoque en roleplay lo hacen poco probable).
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Roleplay y narrativa interactiva: es el caso de uso principal declarado. El modelo está ajustado con SFT específico para diálogo de personajes y ficción interactiva, con un estilo que el autor describe como poco genérico frente a modelos asistente.
- Generación de ficción y escritura creativa: útil para redactar escenas, diálogos y continuaciones narrativas en inglés, donde la supuesta menor sanitización del entrenamiento favorece respuestas menos estereotipadas.
- Prototipado de chatbots de personaje: con 16k de contexto permite mantener historiales de conversación moderadamente largos en aplicaciones de entretenimiento o demos de rol.
- Investigación sobre modificación estructural de LLM: sirve como caso de estudio reproducible (pesos abiertos, licencia MIT) para estudiar poda de capas, fusión de modelos y sus efectos en el comportamiento, citado en trabajos de fingerprinting.
- Experimentación con técnicas de merging y pruning: el modelo puede usarse como referencia para quienes investigan mergekit, upscaling y re-arquitectura de modelos abiertos.
- Generación de diálogo creativo en pipelines de contenido: para guiones, borradores de diálogos o material de entretenimiento en inglés, con revisión humana dado el riesgo de salidas inapropiadas.
- Fine-tuning posterior de nicho: al ser MIT y safetensors, se puede reajustar para estilos o personajes concretos partiendo de una base ya desviada del comportamiento asistente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas cuantitativas (MMLU, HumanEval, GSM8K u otras) y el autor advierte explícitamente que el modelo no está optimizado para tareas de razonamiento o matemáticas.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16/FP16: aproximadamente 24 GB solo para pesos (11,9B parámetros), más overhead de contexto KV; en la práctica, 32 GB o más para comodidad.
- Cuantización a 8 bits: alrededor de 12-13 GB de VRAM; a 4 bits: alrededor de 7-8 GB, lo que lo hace viable en GPUs de consumo.
- GPU recomendadas: A6000 (el autor entrenó con 2x A6000), A100 40/80 GB, H100 para despliegue de alta concurrencia; RTX 4090 (24 GB) en BF16 con contexto corto o en cuantización 8 bits.
- Cabe en GPU de consumo: sí, en RTX 3090/4090 (24 GB) con cuantización 8 bits o 4 bits; en GPUs de 12-16 GB solo con cuantización 4 bits y contexto reducido.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (tag endpoints_compatible), además de llama.cpp/Ollama/vLLM si se generan cuantizaciones GGUF/AWQ (el autor enlaza una sección de cuantizaciones, formatos concretos no disponibles).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Orientacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Phi-lthy4 | 11,9B | 16k | Roleplay / creativo | MIT | Hugging Face |
| microsoft/phi-4 | 14,7B | 16k | Asistente generalista, razonamiento y matemáticas | MIT | Hugging Face |
| Modelos RP de 7-13B (p. ej. variantes Mistral/Nemo fine-tuned) | 7-13B | 8k-32k según variante | Roleplay / conversacional | Variable (Apache 2.0, CC-BY-NC, etc.) | Hugging Face |

Frente a Phi-4 original, Phi-lthy4 sacrifica parte de la capacidad matemática y de razonamiento (por la poda de capas) a cambio de un estilo creativo más libre; ambos comparten licencia MIT y contexto de 16k. Frente a otros modelos de roleplay de tamaño similar, su principal diferencia es la modificación estructural profunda en lugar de un simple fine-tuning, aunque carece de benchmarks que permitan comparar rendimiento de forma objetiva.

## Limitaciones y advertencias

- Sin benchmarks: no hay datos cuantitativos que respalden las afirmaciones de calidad del autor; las valoraciones son subjetivas.
- Capacidad matemática y de razonamiento degradada por diseño: el autor eliminó capas asociadas a matemáticas y recomienda usar calculadora.
- Contexto limitado a 16k tokens, insuficiente para tareas de documento largo o agentes con historiales extensos.
- Solo inglés: no hay soporte multilingüe documentado.
- Riesgo de contenido inapropiado: el autor menciona explícitamente que el modelo está menos censurado que los modelos asistente; requiere moderación si se despliega en producción orientada al público.
- Riesgo de alucinación: al ser un modelo pequeño orientado a creatividad, no es fiable para tareas factuales.
- Sesgos: no documentados en la información disponible; hereda los del preentrenamiento de Phi-4 y los datos de SFT del autor.
- Licencia MIT: permite uso comercial, pero el usuario asume la responsabilidad sobre el contenido generado y sobre el cumplimiento de normativa aplicable.
- Mantenimiento incierto: es un proyecto personal de un autor individual; no hay garantías de soporte, actualizaciones ni correcciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SicariusSicariiStuff/Phi-lthy4
- Modelo base: https://huggingface.co/microsoft/phi-4
- Paper de fingerprinting que cita el modelo: https://arxiv.org/html/2506.01631v1
- Apoyo al autor (Ko-fi): https://ko-fi.com/sicarius
