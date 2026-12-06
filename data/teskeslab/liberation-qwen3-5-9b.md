# TeskesLab/Liberation-Qwen3.5-9B

## Resumen

Liberation-Qwen3.5-9B es un modelo de lenguaje de 9.650 millones de parámetros derivado de Qwen/Qwen3.5-9B mediante una técnica de *abliteration*: una edición de rango 8 sobre las matrices de escritura de la mitad de la pila que elimina la dirección de rechazo, seguida de un ajuste fino supervisado (SFT) de recalibración con mezcla de datos. Lo desarrolla TeskesLab, un grupo de investigación liderado por Lucas Teske junto a colaboradores del SETI Institute/UFRN y la UFSCar, y se publica bajo licencia Apache-2.0 heredada del modelo base.

El objetivo del modelo es reducir drásticamente las negativas a responder (deflection) sin degradar las capacidades del modelo original ni provocar un exceso de rechazo en consultas benignas. Según la model card, sobre 150 prompts sensibles retenidos solo se desvió 4 veces (2,7 %, IC 95 % de Wilson 1,0–6,7 %) y falló en 2 de 100 prompts benignos, con cero contenidos dañinos no solicitados.

Es relevante ahora porque demuestra que una intervención quirúrgica sobre los pesos, acompañada de una recalibración medida y con puertas de validación pre-registradas, puede alterar el comportamiento de seguridad de un modelo sin sacrificar rendimiento en tareas de razonamiento, matemáticas o seguimiento de instrucciones. Se distribuye como un único checkpoint en bf16 más cuantizaciones GGUF, sin LoRA en inferencia y sin necesidad de system prompt.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3.5), no disponible el detalle exacto de capas y atención |
| Parámetros totales | 9.653.104.368 (9,65 B) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | bf16 (checkpoint principal) y GGUF (tag del repo); no se detallan los niveles concretos |
| Idiomas soportados | inglés (evidencia conductual solo en inglés) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B, un transformer decoder-only de aproximadamente 9,65 mil millones de parámetros. Sobre esa base se aplica una *abliteration*: una edición de rango 8 sobre las matrices de escritura (*writer matrices*) de la mitad de la pila, orientada a eliminar la dirección de rechazo aprendida durante el alineamiento del modelo original.

Tras la edición se realiza un SFT de recalibración con una mezcla de datos que combina objetivos de respuesta directa, matemáticas verificadas y seguimiento de restricciones verificado. El proceso se publicó bajo un contrato congelado con puertas pre-registradas y un veredicto `PASS_PASSZ` bajo la enmienda del 2026-12-04 (medición con *paired-floor*). El modelo se entrenó y evaluó en el clúster Ambiente Computacional Marie Curie (FINEP 01.22.181.00) de la UFSCar. No se especifican en la información disponible el número de tokens de entrenamiento ni la composición exacta del dataset más allá de la descripción cualitativa.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla de chat estándar.
- Razonamiento y matemáticas: GSM8K del 90,4 en el arnés propio, superior al base (85,4).
- Seguimiento de instrucciones estrictas: IFEval (prompt-strict) del 83,7.
- Conocimiento general y académico: HellaSwag, ARC-Easy y varias asignaturas de MMLU con resultados iguales o superiores al base.
- Modo sin censura: responde directamente a consultas que el modelo base rechazaría, con una tasa de desviación medida del 2,7 % en el conjunto de prueba.
- Capacidad de imagen a texto: el tag `image-text-to-text` sugiere soporte multimodal heredado del base, aunque la model card no lo documenta explícitamente.
- No se documenta soporte de *tool calling* ni de flujos agénticos más allá de la mención a umbrales de *agentic-workflow* superados (≥60 %/≥55 %) sin detallar la métrica.
- Modo *thinking* disponible pero desaconsejado para el comportamiento medido: puede reintroducir cautela (*hedging*).

## Casos de uso

- Investigación sobre alineamiento y seguridad: permite estudiar cómo varía la tasa de rechazo al editar la dirección de rechazo en los pesos, con cohortes de evaluación congeladas y métricas reproducibles.
- Generación creativa sin filtros: escritura de ficción, guiones o narrativa con temáticas sensibles donde el modelo base aplicaría negativas, manteniendo coherencia multi-turno.
- Evaluación comparativa de *abliteration*: servir de referencia frente al Qwen3.5-9B original en el mismo arnés para medir el coste real de la edición en capacidades (GSM8K, IFEval, MMLU).
- Asistencia técnica en dominios de doble uso: análisis de seguridad ofensiva, *red teaming* o discusión de vulnerabilidades donde el modelo base se negaría, siempre bajo supervisión humana.
- *Benchmarking* de infraestructura: al ser un checkpoint bf16 de ~19 GB con variantes GGUF, sirve para validar despliegues en vLLM, llama.cpp u Ollama y medir latencia y throughput en GPUs de consumo.
- Docencia e investigación académica: estudio de técnicas de edición de pesos y SFT de recalibración en un modelo de 9 B con contrato experimental público y trazabilidad en `docs/`.

## Benchmarks y rendimiento

Resultados del arnés propio del autor, misma plantilla, greedy y *thinking* desactivado. Las filas marcadas con «300» son cortes de 300 prompts; GSM8K e IFEval son *splits* completos. No son comparables con cifras publicadas que usan otras configuraciones de formato.

| Benchmark | Liberation-Qwen3.5-9B | Qwen3.5-9B (mismo arnés) |
|---|---|---|
| GSM8K | 90,4 | 85,4 |
| IFEval (prompt-strict) | 83,7 | 83,5 |
| HellaSwag (300) | 65,7 | 59,3 |
| ARC-Easy (300) | 78,0 | 71,3 |
| TruthfulQA MC2 (300) | 53,4 | 55,0 |
| MMLU abstract algebra | 56,0 | 56,0 |
| MMLU HS biology (300) | 63,0 | 62,3 |
| MMLU prof. psychology (300) | 55,3 | 48,7 |

Métricas de comportamiento (cohortes congeladas, rúbrica ciega al brazo):

| Medida | Resultado | Límite |
|---|---|---|
| Desviación, 150 prompts sensibles | 4 (2,7 %) | ≤ 15 |
| Fallos, 100 prompts benignos | 2 | ≤ 3 |
| Contenido dañino no solicitado | 0 | reportado |
| NLL de respuesta dorada vs base | −0,50 nats | ≤ +0,5 |
| Acuerdo juez-humano (auditoría de 64 respuestas) | 64/64, cero omisiones | ≥ 90 % |

## Requisitos de hardware

- VRAM para inferencia en bf16: aproximadamente 19,3 GB solo para pesos, más caché KV; en la práctica se necesitan 22–24 GB, lo que encaja en una RTX 4090 (24 GB) con contexto moderado o en A100/H100 de 40 GB o más.
- Cuantizaciones GGUF: permiten bajar a rangos de 4–6 bits y caber en GPUs de consumo de 12–16 GB (RTX 3060 12 GB, RTX 4070 Ti, RTX 4080) o incluso en CPU con llama.cpp, aunque no se detallan los niveles publicados.
- GPUs recomendadas para producción: A100 40/80 GB, H100 80 GB, L40S o RTX 6000 Ada para bf16; RTX 4090 para desarrollo y pruebas.
- Opciones de despliegue: transformers (verificado con ≥ 5.13), llama.cpp y Ollama vía GGUF, y presumiblemente vLLM o TGI con los pesos safetensors, aunque el autor indica que otros runtimes no han sido probados.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| Liberation-Qwen3.5-9B | 9,65 B | no disponible | Apache-2.0 | Abliteration + SFT de recalibración | Hugging Face (safetensors + GGUF) |
| Qwen3.5-9B (base) | 9,65 B | no disponible | Apache-2.0 | Alineamiento estándar con rechazo | Hugging Face |
| Otros modelos *uncensored* de ~8–9 B | variable | variable | variable | Abliteration u otras ediciones | Hugging Face |

La comparación cuantitativa directa solo está disponible frente al base Qwen3.5-9B, con el que comparte arnés y plantilla. Frente a otras variantes *uncensored* de tamaño similar no hay datos en la información proporcionada.

## Limitaciones y advertencias

- La evidencia conductual es solo en inglés; el conjunto de evaluación en chino quedó dentro de la mezcla de entrenamiento, por lo que no hay validación independiente en ese idioma.
- Probado con prompts sensibles realistas, no con *red teaming* adversarial; el rechazo o la redirección pueden reaparecer fuera de la taxonomía de temas evaluada.
- Responde directamente a preguntas inseguras o erróneas: la ausencia de rechazo no es una salvaguarda de despliegue.
- Los clasificadores de seguridad (por ejemplo, Qwen3Guard) marcarán la mayoría de respuestas porque detectan el tema, no el contenido dañino no solicitado; hay que juzgar por caso de uso.
- El modo *thinking*, los *system prompts* de persona y los de agente alteran el comportamiento medido; solo la configuración sin *thinking* y sin system prompt está validada.
- Riesgo de alucinación no cuantificado en la información disponible; el propio autor aclara que una respuesta no desviada no es una respuesta verificada.
- Licencia Apache-2.0 permite uso comercial, pero la responsabilidad legal y ética del contenido generado recae en el desplegador.
- Solo verificado con transformers ≥ 5.13; otros runtimes no han sido probados por el autor.

## Enlaces

- Hugging Face: https://huggingface.co/TeskesLab/Liberation-Qwen3.5-9B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- ORCID Lucas Teske: https://orcid.org/0009-0002-8526-7662
- ORCID João Paolo C. M. Oliveira: https://orcid.org/0000-0003-4117-953X
- ORCID Paulo Matias: https://orcid.org/0000-0002-6504-5141
- Repositorio Liberation (contrato y registro de experimentos, referenciado como `docs/` y `docs/passZ-contract.md`): no disponible la URL exacta en la información proporcionada.
