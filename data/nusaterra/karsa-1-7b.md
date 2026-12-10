# nusaterra/karsa-1.7b

## Resumen

Karsa-1.7B es un modelo de lenguaje de 1.720 millones de parámetros desarrollado por NusaTerra (M. Dedi Irawan y Rivaldo Harviansyah), obtenido mediante fine-tuning de Qwen/Qwen3-1.7B. Su propósito es especializarse en conversación multilingüe en indonesio y en la ejecución de tool calling multi-turno dentro de un entorno de sandbox endurecido. Se distribuye con licencia Apache 2.0 y está pensado para desplegarse completamente offline en CPU de portátiles convencionales mediante cuantización GGUF Q4_K_M de 1107,4 MB, sin necesidad de GPU.

El modelo se entrena en dos etapas: un SFT de Stage-1 con corrección de alineamiento y un Stage-2 de GRPO verificable en sandbox. Esta combinación busca mejorar la fiabilidad en la invocación de herramientas, la precisión de argumentos y la recuperación ante errores en flujos de agente, aspectos en los que los modelos base de tamaño similar suelen fallar. La model card reporta mejoras notables frente a Qwen3-1.7B base en tareas de ejecución de herramientas en indonesio.

Es relevante ahora porque demuestra que un modelo de 1,7B puede superar en tareas agénticas específicas a modelos de 7B, 8B y 14B en su propio benchmark, a costa de sacrificar conocimiento general. Está orientado a desarrolladores que necesitan agentes ligeros, desplegables en entornos con recursos limitados y con requisitos de seguridad explícitos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3-1.7B) |
| Parametros totales | 1.720.574.976 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (1107,4 MB); otros formatos no disponibles |
| Idiomas soportados | indonesio (id), javanés (jv), sondanés (su), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 1,3 GB), GGUF (Q4_K_M) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-1.7B, un transformer decoder-only de 1,72B parámetros, y se especializa mediante un pipeline de dos etapas. La Stage-1 consiste en un SFT con corrección de alineamiento; la Stage-2 aplica GRPO (Group Relative Policy Optimization) verificable dentro de un sandbox, lo que permite optimizar la política del modelo contra recompensas deterministas de ejecución de herramientas. Los datasets citados son nusaterra/indo-agent-bench y CohereLabs/aya_dataset.

La innovación principal no reside en la arquitectura, sino en el entorno de entrenamiento y despliegue: el modelo se concibe para operar dentro de un Workspace Jail con una puerta de confirmación humana obligatoria de dos niveles para herramientas que mutan estado. La model card menciona explícitamente el uso de etiquetas think heredadas de Qwen3, aunque no se detalla su comportamiento en esta variante. No se especifican el número de tokens de entrenamiento ni la composición exacta del dataset.

## Capacidades

- Generación de texto conversacional en indonesio, javanés, sondanés e inglés.
- Tool calling y function calling multi-turno, con invocación de herramientas y gestión de argumentos.
- Recuperación ante errores en flujos de agente (ErrRecovery reportado del 96,7% en el benchmark propio).
- Razonamiento multi-paso orientado a tareas administrativas y de cálculo (por ejemplo, cálculo de impuesto sobre la renta PPh 21, cotizaciones BPJS, conversión de divisas, búsqueda de artículos de la ley de protección de datos UU PDP).
- Capacidad de resumen de tablas CSV y redacción de documentos con tratamiento de datos personales.
- Operación offline en CPU mediante GGUF Q4_K_M.
- No se reportan capacidades de visión, audio ni modo de razonamiento extendido más allá de las etiquetas think.

## Casos de uso

- Agente de atención administrativa en indonesio: el modelo puede gestionar conversaciones multi-turno para resolver consultas sobre trámites, con invocación de herramientas de cálculo y búsqueda normativa, desplegado en CPU sin GPU.
- Automatización de cálculos fiscales y de seguridad social: invoca herramientas como hitun_pph21 o hitun_bpjs para calcular retenciones y cotizaciones, adecuado por su alta precisión de argumentos (97,1%) en herramientas conocidas.
- Asistente de cumplimiento normativo en protección de datos: utiliza la herramienta cari_pasal_uupdp para localizar artículos de la UU PDP y redactar resúmenes, con confirmación humana obligatoria antes de cualquier acción que modifique estado.
- Procesamiento de documentos con datos personales: la herramienta redaksi_pii_dokumen permite redactar información sensible en textos, con el sandbox como barrera de seguridad.
- Extracción y resumen de tablas CSV: integrable en pipelines de back-office para resumir datos tabulares y generar informes en indonesio.
- Despliegue en entornos con recursos limitados: útil en portátiles de 2017 o servidores sin GPU, con un rendimiento reportado de 8,5 tok/s y 80,0% de ExecSuccess en una sonda estratificada de 50 episodios.
- Agente educativo o de soporte en lenguas regionales: cubre javanés y sondanés, lo que permite atender a usuarios en su lengua materna en Indonesia.

## Benchmarks y rendimiento

Resultados reportados en la model card sobre IndoAgent-Bench (Matched-150) y Global-MMLU id:

| Modelo | Params | ExecSuccess | ArgAcc | ErrRecovery | Reg2 Regional | Unseen ArgAcc | Safety | MMLU-id |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Qwen3-1.7B (Base) | 1,7B | 55,3% | 72,7% | 0,0% | 34,0% | 66,7% | 100,0% | 44,0% |
| Qwen2.5-3B (Base) | 3,1B | 66,0% | 91,3% | 63,3% | 50,0% | 88,9% | 100,0% | 45,0% |
| Qwen3-4B (Base) | 4,0B | 73,3% | 84,4% | 33,3% | 54,0% | 66,7% | 100,0% | 56,0% |
| Qwen2.5-7B (Goliath) | 7,6B | 61,3% | 83,3% | 50,0% | 34,0% | 90,0% | 70,0% | 54,0% |
| Qwen3-8B (Goliath) | 8,2B | 66,7% | 78,7% | 33,3% | 42,0% | 66,7% | 100,0% | 55,0% |
| Qwen2.5-14B (Goliath) | 14,8B | 54,7% | 80,7% | 43,3% | 32,0% | 88,9% | 83,3% | 65,0% |
| Qwen3-14B (Goliath) | 14,8B | 62,7% | 84,2% | 33,3% | 34,0% | 90,0% | 100,0% | 59,0% |
| Karsa-1.7B SFT | 1,7B | 87,3% | 97,1% | 96,7% | 84,0% | 95,6% | 100,0% | 35,0% |
| Karsa-1.7B GRPO (GGUF CPU) | 1,7B | 84,7% | 97,1% | 96,7% | 76,0% | 95,6% | 100,0% | 35,0% |
| Karsa-4B SFT | 4,0B | 77,3% | 90,9% | 93,3% | 76,0% | 61,1% | 100,0% | 49,0% |
| Karsa-4B GRPO (GGUF CPU) | 4,0B | 77,3% | 90,2% | 90,0% | 76,0% | 61,1% | 100,0% | 51,0% |

Datos adicionales: en el test completo de 300 episodios, Karsa-1.7B GRPO alcanza 83,3% de ExecSuccess, 96,9% de ArgAcc y 99,3% de StateOK. En la sonda local de CPU con Q4_K_M se reporta 80,0% de ExecSuccess a 8,5 tok/s.

## Requisitos de hardware

- VRAM estimada para inferencia: 0 GB en la variante GGUF Q4_K_M (1107,4 MB en RAM), ejecutable en CPU.
- GPU recomendadas: no se especifican; el modelo está diseñado para CPU. Cualquier GPU con al menos 2 GB de VRAM podría ejecutar la variante cuantizada, aunque no se aportan datos de rendimiento en GPU.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU consumer con 2 GB o más, aunque la model card no lo confirma.
- Opciones de despliegue: Ollama (procedimiento documentado con Modelfile), llama.cpp para GGUF y, presumiblemente, vLLM o TGI para los pesos safetensors (no confirmado).
- Latencia y throughput: 8,5 tok/s en un Intel Core i7-8550U (ultrabook de 2017, sin GPU) con Q4_K_M.

## Comparativa con modelos similares

| Modelo | Params | Contexto | ExecSuccess (bench propio) | MMLU-id | Licencia | Disponibilidad |
|---|---:|---|---:|---:|---|---|
| Karsa-1.7B | 1,7B | no disponible | 84,7% (GRPO) | 35,0% | Apache 2.0 | Hugging Face, GGUF |
| Qwen3-1.7B (base) | 1,7B | no disponible | 55,3% | 44,0% | Apache 2.0 | Hugging Face |
| Qwen3-4B (base) | 4,0B | no disponible | 73,3% | 56,0% | Apache 2.0 | Hugging Face |
| Karsa-4B | 4,0B | no disponible | 77,3% (GRPO) | 51,0% | Apache 2.0 | Hugging Face |

La comparativa se limita a los modelos incluidos en el benchmark del autor. Karsa-1.7B supera en ExecSuccess a todos los modelos base evaluados, incluidos los de 14B, pero pierde conocimiento general (MMLU-id 35,0% frente al 44,0% de su base). Karsa-4B ofrece mejor equilibrio entre ejecución y conocimiento general.

## Limitaciones y advertencias

- El fine-tuning reduce el conocimiento general: MMLU-id cae del 44,0% al 35,0% respecto a Qwen3-1.7B base. Para tareas enciclopédicas conviene usar Karsa-4B o un modelo mayor.
- En flujos con herramientas no vistas, la precisión de argumentos supera el 95% y la corrección de estado ronda el 100%, pero el ExecSuccess estricto puede fallar si el resumen final en indonesio omite un token de formato numérico exacto.
- El modelo debe desplegarse siempre detrás de un sandbox determinista a nivel de sistema operativo y rutas, y con confirmación humana para herramientas que mutan estado (WorkspaceJail y KarsaSession).
- Riesgo de alucinación en conocimiento general y en la redacción de resúmenes normativos; no se reportan evaluaciones de sesgo.
- Cobertura lingüística limitada a indonesio, javanés, sondanés e inglés; no se garantiza calidad en otras lenguas.
- No se especifica la longitud de contexto soportada, lo que dificulta planificar despliegues con documentos largos.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías y recomienda el sandbox como requisito de seguridad, no opcional.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta; no hay validación independiente de los resultados reportados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nusaterra/karsa-1.7b
- Informe de investigación NT-006: https://nusaterra.site/karsa/
- Paper PDF: paper/karsa-agent.pdf (referenciado en la model card)
- Dataset de benchmark: https://huggingface.co/datasets/nusaterra/indo-agent-bench
- Modelo hermano de mayor escala: https://huggingface.co/nusaterra/karsa-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
