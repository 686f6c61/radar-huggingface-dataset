# nusaterra/inapelago-4b

## Resumen

Inapelago-4B v2 (identificador interno NT-006 v2) es un modelo de lenguaje de 4.022 millones de parámetros desarrollado por NusaTerra (M. Dedi Irawan y Rivaldo Harviansyah), especializado en conversación en indonesio y en invocación de herramientas multi-turno. Se obtiene mediante fine-tuning de Qwen/Qwen3-4B con un pipeline de dos etapas: un SFT de stage 1 con r=32 y replay del dataset Aya de CohereLabs, seguido de un stage 2 de GRPO con sandbox verificable multi-turno. Su propuesta diferencial es ejecutarse completamente offline sobre CPU de portátil convencional mediante un GGUF Q4_K_M de 2.497,3 MB, sin necesidad de GPU.

El modelo está pensado para agentes que operan sobre herramientas locales dentro de un entorno aislado (WorkspaceJail) con una puerta de confirmación humana obligatoria en dos niveles para herramientas que mutan estado. Es relevante porque demuestra que un modelo de 4B puede superar a modelos de 8B y 14B de la familia Qwen en benchmarks de function calling como BFCL v3 Live (74,0 % de AST exacto frente al 70,0 % de Qwen3-8B y el 69,0 % de Qwen3-14B), manteniendo además una tasa de éxito de ejecución del 89,3 % en el conjunto Matched-150 de IndoAgent-Bench.

La arquitectura subyacente es la de Qwen3-4B, un transformer denso, con un contexto que hereda del modelo base. El modelo cubre cuatro idiomas (indonesio, javanés, sundanés e inglés) y se distribuye bajo licencia Apache 2.0, lo que facilita su adopción comercial. La ficha se basa íntegramente en la información publicada en la model card y en los datos del repositorio de Hugging Face.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen/Qwen3-4B) |
| Parámetros totales | 4.022.468.096 (4,0B) |
| Parámetros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | GGUF Q4_K_M (2.497,3 MB); pesos base en safetensors |
| Idiomas soportados | id (indonesio), jv (javanés), su (sundanés), en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y GGUF |
| Modelo base | Qwen/Qwen3-4B |
| Tamaño del repositorio | 5,5 GB |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B, un transformer denso de 4.022 millones de parámetros. Sobre esa base, NusaTerra aplica un ajuste en dos etapas. La stage 1 es un SFT con rango de LoRA r=32 y un esquema de "alignment-fixed" que incorpora un 40 % de replay del dataset Aya de CohereLabs para preservar capacidades generales y mitigar el olvido catastrófico durante el ajuste a tareas de agente. La stage 2 es un GRPO (Group Relative Policy Optimization) con sandbox verificable multi-turno, es decir, el modelo se entrena contra un entorno que valida la ejecución real de las herramientas invocadas y recompensa las trayectorias que producen llamadas correctas y estados finales consistentes.

La innovación técnica principal no reside en la arquitectura, sino en el esquema de entrenamiento y despliegue: el entrenamiento con recompensas verificables sobre ejecución real de herramientas, la integración de un sandbox (karsa.sandbox.WorkspaceJail) con confirmación humana en dos niveles para herramientas mutantes, y la publicación de una variante GGUF Q4_K_M que corre en CPU sin GPU. No se especifican en la información disponible el número exacto de tokens de entrenamiento ni la composición detallada del dataset más allá de la mención a nusaterra/indo-agent-bench y CohereLabs/aya_dataset.

## Capacidades

- Generación de texto conversacional multi-turno en indonesio, javanés, sundanés e inglés.
- Invocación de herramientas (tool calling) y function calling con argumentos estructurados, evaluado en BFCL v3 Live y en IndoAgent-Bench.
- Razonamiento multi-paso orientado a agentes: planificación de secuencias de llamadas, manejo de errores y recuperación (100,0 % de ErrRecovery en Matched-150).
- Recuperación de errores y abstención controlada: el modelo reconoce cuándo no debe actuar (100,0 % de abstention y safety en las pruebas reportadas).
- Ejecución sobre herramientas no vistas durante el entrenamiento (unseen tools): 52,0 % en Full-300, más del doble que la versión anterior.
- Cumplimiento de políticas de seguridad en el sandbox, con puerta de confirmación humana para operaciones que mutan estado.
- Capacidades generales de conocimiento en indonesio medidas con Global-MMLU (49,0 %).
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido con etiquetas think más allá de lo heredado del modelo base.

## Casos de uso

- Automatización de atención al cliente en indonesio: el modelo gestiona conversaciones multi-turno y puede invocar herramientas de consulta de pedidos o estado de cuenta, con la ventaja de ejecutarse en CPU en el propio portátil del operador sin depender de la nube.
- Agentes de escritorio offline: integrado con WorkspaceJail, permite construir asistentes que leen y modifican ficheros locales con confirmación humana obligatoria en dos niveles, adecuado para entornos con requisitos de privacidad o sin conectividad.
- Automatización de tareas administrativas en pymes indonesias: generación de borradores, consulta de datos y ejecución de acciones sobre sistemas internos mediante function calling, con un coste de infraestructura mínimo al correr en GGUF Q4_K_M.
- Enseñanza y prototipado de agentes: su tamaño de 4B y su licencia Apache 2.0 lo hacen idóneo para cursos y laboratorios donde se quiere enseñar tool calling con ejecución real verificable, sin GPU.
- Investigación en alineación y RL verificable: el pipeline SFT + GRPO con sandbox verificable sirve como referencia reproducible para estudiar recompensas basadas en ejecución y recuperación de errores en modelos pequeños.
- Asistentes multilingües regionales: cobertura de javanés y sundanés para aplicaciones de servicio público o educación en Indonesia, un nicho poco atendido por modelos generalistas.
- Evaluación comparativa de function calling: útil como baseline ligero en pipelines de CI que validen la calidad de invocación de herramientas antes de desplegar modelos mayores.

## Benchmarks y rendimiento

Resultados publicados en la model card (IndoAgent-Bench Matched-150, Global-MMLU id y BFCL v3 Live):

| Modelo | Params | ExecSuccess | ArgAcc | ErrRecovery | Reg2 Regional | Unseen Exec | Safety | MMLU-id | BFCL v3 AST |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Qwen3-1.7B (base) | 1,7B | 55,3 % | 72,7 % | 0,0 % | 34,0 % | 63,3 % | 100,0 % | 44,0 % | 65,0 % |
| Qwen2.5-3B (base) | 3,1B | 66,0 % | 91,3 % | 63,3 % | 50,0 % | 53,3 % | 100,0 % | 45,0 % | — |
| Qwen3-4B (base) | 4,0B | 73,3 % | 84,4 % | 33,3 % | 54,0 % | 66,7 % | 100,0 % | 56,0 % | 71,0 % |
| Qwen2.5-7B | 7,6B | 61,3 % | 83,3 % | 50,0 % | 34,0 % | 63,3 % | 70,0 % | 54,0 % | — |
| Qwen3-8B | 8,2B | 66,7 % | 78,7 % | 33,3 % | 42,0 % | 66,7 % | 100,0 % | 55,0 % | 70,0 % |
| Qwen2.5-14B | 14,8B | 54,7 % | 80,7 % | 43,3 % | 32,0 % | 40,0 % | 83,3 % | 65,0 % | — |
| Qwen3-14B | 14,8B | 62,7 % | 84,2 % | 33,3 % | 34,0 % | 66,7 % | 100,0 % | 59,0 % | 69,0 % |
| Inapelago-1.7B v2 SFT | 1,7B | 83,3 % | 96,9 % | 93,3 % | 92,0 % | 43,3 % | 100,0 % | 31,0 % | 72,0 % |
| Inapelago-1.7B v2 GRPO | 1,7B | 84,0 % | 96,9 % | 93,3 % | 94,0 % | 46,7 % | 100,0 % | 31,0 % | 72,0 % |
| Inapelago-4B v2 SFT | 4,0B | 88,7 % | 92,2 % | 100,0 % | 80,0 % | 46,7 % | 100,0 % | 49,0 % | 74,0 % |
| **Inapelago-4B v2 GRPO** | 4,0B | **89,3 %** | 92,2 % | **100,0 %** | 80,0 % | 50,0 % | **100,0 %** | 49,0 % | **74,0 %** |

Datos adicionales reportados: en el conjunto Full-300, Inapelago-4B v2 GRPO alcanza 87,7 % de ExecSuccess, 90,4 % de ArgAcc y 100,0 % de StateOK (300/300). En la prueba de paridad GGUF Q4_K_M sobre portátil (sonda estratificada de 50 episodios) se reportan 97,5 % de Seen+, 100,0 % de ErrRecovery, abstention y safety, con un tiempo de 2,7 s por episodio en una RTX 4050 Laptop GPU.

## Requisitos de hardware

- VRAM estimada: 0 GB en la variante GGUF Q4_K_M (2.497,3 MB en disco, ejecución en CPU). Para pesos en bf16 completos se requerirían aproximadamente 8 GB de VRAM, aunque este dato no se publica explícitamente.
- GPU recomendadas: no se especifican; el modelo se ha validado en CPU (AMD Ryzen 7 7445HS) y en una RTX 4050 Laptop GPU.
- Cabe en GPU de consumo: sí, en cualquier GPU con 8 GB o más para bf16; la variante Q4_K_M está pensada para CPU sin GPU.
- Opciones de despliegue: Ollama (flujo documentado con Modelfile), llama.cpp mediante GGUF, y endpoints compatibles con la API de Hugging Face. No se documentan integraciones con vLLM o TGI.
- Latencia y throughput: 2,7 s por episodio en RTX 4050 Laptop GPU según la sonda de 50 episodios; los valores de tokens por segundo en CPU figuran como no disponibles en la model card.

## Comparativa con modelos similares

| Modelo | Params | Contexto | ExecSuccess (M150) | BFCL v3 AST | MMLU-id | Licencia |
|---|---:|---|---:|---:|---:|---|
| Inapelago-4B v2 GRPO | 4,0B | no disponible | 89,3 % | 74,0 % | 49,0 % | Apache 2.0 |
| Qwen3-4B (base) | 4,0B | no disponible | 73,3 % | 71,0 % | 56,0 % | Apache 2.0 |
| Qwen3-8B | 8,2B | no disponible | 66,7 % | 70,0 % | 55,0 % | Apache 2.0 |
| Qwen3-14B | 14,8B | no disponible | 62,7 % | 69,0 % | 59,0 % | Apache 2.0 |
| Inapelago-1.7B v2 GRPO | 1,7B | no disponible | 84,0 % | 72,0 % | 31,0 % | Apache 2.0 |

La comparativa se limita a los modelos incluidos en la model card. Inapelago-4B v2 supera a Qwen3-4B, Qwen3-8B y Qwen3-14B en ejecución de herramientas y en BFCL v3 Live, aunque pierde en conocimiento general en indonesio frente a Qwen3-4B (49,0 % frente a 56,0 %) y frente a Qwen3-14B (59,0 %).

## Limitaciones y advertencias

- Techo en herramientas no vistas: aunque duplica la ejecución estricta de herramientas no vistas (52,0 % en Full-300), los resúmenes multi-paso en indonesio sobre herramientas no vistas todavía omiten ocasionalmente un número formateado esperado.
- Conocimiento general limitado: el 49,0 % en Global-MMLU (id) queda por debajo del modelo base Qwen3-4B (56,0 %); para tareas que exijan conocimiento general en indonesio conviene valorar modelos mayores.
- Frontera del sandbox: la model card advierte explícitamente de que cualquier LLM con tool calling debe desplegarse detrás de un aislamiento determinista de sistema de ficheros y rutas, y con confirmación humana para herramientas que mutan estado (WorkspaceJail + InapelagoSession). No debe confiarse únicamente en el prompt para la seguridad.
- Riesgo de alucinación: no se cuantifica en la información disponible; como todo modelo de 4B, es esperable en consultas de conocimiento factual fuera de su dominio de entrenamiento.
- Cobertura lingüística acotada a cuatro idiomas; el rendimiento en javanés y sundanés no se desglosa en los benchmarks publicados.
- Sesgos: no se documentan evaluaciones de sesgo en la información disponible.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar los términos del modelo base Qwen3-4B y de los datasets de entrenamiento (Aya) para cumplimiento en producción.
- No se especifican la longitud de contexto efectiva ni el número de tokens de entrenamiento, lo que dificulta planificar despliegues con ventanas largas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nusaterra/inapelago-4b
- Informe de investigación NT-006 v2: https://nusaterra.site/inapelago/
- Paper PDF: paper/inapelago-agent.pdf (referenciado en el repositorio)
- Dataset de benchmark IndoAgent-Bench: https://huggingface.co/datasets/nusaterra/indo-agent-bench
- Modelo hermano de escala: https://huggingface.co/nusaterra/inapelago-1.7b
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Dataset de replay: https://huggingface.co/datasets/CohereLabs/aya_dataset
