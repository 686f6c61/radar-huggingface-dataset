# reaperdoesntknow/Dualmind-Qwen-1.7B-Thinking

## Resumen

Dualmind-Qwen-1.7B-Thinking es un ajuste fino por supervisión (SFT) de un Qwen3 de 1,7B parámetros efectivos (2.031.739.904 parámetros totales en los pesos del Hub) desarrollado por reaperdoesntknow (Convergent Intelligence LLC, Research Division). El modelo destila trazas de razonamiento extendido de Claude Opus 4.6 —unos 2,5 millones de tokens procedentes del dataset nohurry/Opus-4.6-Reasoning-3000x-filtered— sobre un modelo base ya refinado de la cadena DistilQwen (Disctil-Qwen3-1.7B, a su vez derivado de DualMinded-Qwen3-1.7B).

Su propuesta es que un modelo de 1,7B aprenda mediante SFT estándar la "forma de la deliberación" del profesor: cadenas largas, autocorrección, marcha atrás cuando una línea de razonamiento se debilita y síntesis de enfoques alternativos. La arquitectura es un transformer causal de tipo Qwen3ForCausalLM (hidden size 2048, 28 capas, GQA con 16 cabezas de consulta y 8 de clave/valor, intermedio 6144, dimensión de cabeza 128, vocabulario 151.936), lo que lo sitúa en la categoría edge/consumer y permite ejecutarlo en GPU de gama media.

Es relevante ahora porque combina tres tendencias del ecosistema open source: la destilación de razonamiento desde modelos frontera hacia modelos pequeños, el uso de SFT simple con TRL SFTTrainer en lugar de RLHF complejo, y la disponibilidad en formatos compatibles con text-generation-inference y endpoints. La licencia Apache 2.0 facilita su uso comercial, aunque el modelo solo está entrenado y etiquetado para inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer causal, GQA) |
| Parametros totales | 2.031.739.904 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 40.960 tokens (posición máxima; entrenado con secuencia máxima de 4.096) |
| Tipos de cuantizacion | no disponible de forma explícita; pesos en BF16 y safetensors, compatibles con cuantización estándar de transformers/GGUF |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 8,1 GB) |

## Arquitectura y entrenamiento

El modelo es un transformer causal denso de Qwen3 con 28 capas, hidden size 2048, 16 cabezas de consulta y 8 de clave/valor (GQA), capa intermedia de 6144, dimensión de cabeza 128, activación SiLU, vocabulario de 151.936 tokens y posición máxima de 40.960 tokens. El ajuste fino se realizó con TRL SFTTrainer en precisión BF16 sobre NVIDIA H100, durante 512 pasos y aproximadamente 7,4 épocas, con longitud de secuencia máxima de 4.096 tokens y unos 2,5 millones de tokens adicionales de entrenamiento procedentes de nohurry/Opus-4.6-Reasoning-3000x-filtered, un dataset de cadenas de razonamiento extendido con rechazos eliminados. La ficha del autor menciona también zai-org/LongWriter-6k entre los datasets asociados.

La dinámica de entrenamiento reportada muestra pérdida de entrenamiento de 1,744 al inicio y 1,455 al final, pérdida de evaluación de 1,406 y precisión por token de 61,0% a 67,8%. No se aplicó RLHF ni DPO: toda la señal proviene de imitación supervisada de trazas del profesor. La idea técnica destacada es que la estructura multi-fase de razonamiento (explorar, examinar, responder) puede transferirse a un estudiante pequeño únicamente con SFT si el profesor exhibe de forma natural esa estructura. La ficha menciona "etiquetas think" como parte del comportamiento de razonamiento; no se declara decodificación especulativa, atención linear ni otras innovaciones de inferencia.

## Capacidades

- Generación de texto conversacional en inglés con cadenas de razonamiento extendidas.
- Razonamiento deliberativo multi-fase: exploración, reconsideración y conclusión, aprendido de trazas de Claude Opus 4.6.
- Autocorrección y marcha atrás en líneas de razonamiento débiles, con matices y síntesis de enfoques alternativos.
- Generación de respuestas largas (se recomienda entre 1.024 y 2.048 tokens de salida).
- Compatibilidad con la librería transformers y con text-generation-inference y endpoints compatibles.
- Soporte de plantilla de chat mediante `apply_chat_template` con roles de mensaje.
- Tool calling y function calling: no documentado en la información disponible.
- Capacidades de agente o multi-step reasoning: no documentadas explícitamente más allá del razonamiento interno.
- Capacidades multilingües: sin evidencia; solo inglés declarado.
- Visión, audio u otras modalidades: no disponibles.

## Casos de uso

- Tutoría de razonamiento paso a paso en inglés: el modelo está entrenado para producir deliberación extendida y autocorrección, por lo que puede usarse en escenarios educativos donde el valor está en mostrar el proceso y no solo la respuesta final.
- Generación de borradores largos con revisión interna: con ventanas de salida de 1.024 a 2.048 tokens y el patrón "explorar, reconsiderar, concluir", encaja en tareas de redacción técnica en inglés que requieren revisión implícita.
- Prototipado en edge y entornos con VRAM limitada: con 2,03B parámetros en BF16 (~4 GB de pesos) y cuantizaciones de 4 a 8 bits, puede ejecutarse en GPUs de consumo de gama media para prototipos de chat y experimentación.
- Evaluación de pipelines de destilación: sirve como referencia práctica para equipos que investigan SFT de razonamiento sobre modelos pequeños con TRL, incluyendo la replicación del experimento con otros profesores (la familia DualMind ofrece variantes LogicInference y TopologicalQwen).
- Asistente de brainstorming en inglés con cadenas de razonamiento explícito: la ficha recomienda temperatura 0,6–0,8 y penalización de repetición 1,1–1,2, parámetros orientados a mantener la variación natural de las trazas y evitar bucles en cadenas largas.
- Regresión y pruebas de benchmark de razonamiento en modelos pequeños: por su licencia Apache 2.0 y disponibilidad en safetensors, puede integrarse en suites internas de evaluación comparativa con modelos de tamaño similar.
- Servicio autohospedado de chat experimental: compatible con text-generation-inference y endpoints compatibles, con una longitud máxima de 40.960 posiciones aunque entrenado a 4.096, lo que permite recibir entradas largas con la advertencia de degradación fuera de la ventana de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La ficha del autor solo reporta métricas de entrenamiento:

| Metrica | Inicio | Final |
|---|---|---|
| Pérdida de entrenamiento | 1,744 | 1,455 |
| Pérdida de evaluación | — | 1,406 |
| Precisión por token | 61,0% | 67,8% |

No hay datos de MMLU, HumanEval, GSM8K ni comparativas cuantitativas con otros modelos en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 4 GB solo para pesos, más overhead de activaciones y caché KV; entre 5 y 7 GB en la práctica con la secuencia máxima de 4.096.
- En cuantización de 8 bits: alrededor de 2 a 3 GB de pesos; en 4 bits: alrededor de 1 a 2 GB, con margen para caché KV según longitud de contexto.
- GPU recomendadas para entrenamiento o ajuste fino: NVIDIA H100, la utilizada en el entrenamiento del autor.
- GPU recomendadas para inferencia: cualquier GPU consumer con 8 GB o más de VRAM (por ejemplo, RTX 3060 Ti, RTX 4060 Ti, RTX 4070, RTX 4090) puede ejecutar el modelo en BF16 o cuantizado.
- Cabe en GPU consumer: sí, en modelos con 8 GB o más en BF16 y en modelos con 4 a 6 GB si se cuantiza.
- Opciones de despliegue: transformers (documentado en la ficha), text-generation-inference y endpoints compatibles (declarado en los tags del Hub). Para llama.cpp, Ollama o vLLM no hay documentación específica en la información disponible, aunque al ser un Qwen3 estándar y distribuirse en safetensors, debería ser convertible mediante las herramientas habituales.
- Latencia y throughput estimados: no disponibles en la información proporcionada.
- Repo de 8,1 GB: el tamaño del repositorio sugiere presencia de múltiples ficheros (posiblemente checkpoints intermedios), lo que conviene revisar antes de descargar.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Entrenamiento | Licencia | Notas |
|---|---|---|---|---|---|
| Dualmind-Qwen-1.7B-Thinking | ~2,03B totales (1,7B efectivos) | 40.960 pos. (entrenado a 4.096) | SFT sobre trazas de razonamiento de Claude Opus 4.6 (2,5M tokens) | Apache 2.0 | Solo inglés; énfasis en deliberación multi-fase |
| DualMind (familia) | no disponible en la ficha | no disponible | SFT sobre LogicInference | no disponible | Deducción lógica estructurada, más mecánica según el autor |
| TopologicalQwen (familia) | no disponible en la ficha | no disponible | 30B-Thinking mediante TKD | no disponible | CoT de física con conciencia topológica |
| Disctil-Qwen3-1.7B | ~2B | no disponible | Refinamiento DISC sobre DiStil-Qwen3-1.7B-uncensored | no disponible | Modelo base directo de este ajuste |
| Qwen3-1.7B (base) | ~2B | no disponible | Preentrenamiento y postentrenamiento de Qwen | no disponible en la información | Origen de la arquitectura y tokenizador |

La comparativa con modelos de otros laboratorios del mismo tamaño (por ejemplo, variantes de 1,5B a 2B de Llama, Gemma o Phi) no puede completarse con datos de la información proporcionada.

## Limitaciones y advertencias

- Sesgos: no se documentan análisis de sesgos en la información disponible; al entrenarse sobre trazas de un único profesor propietario, el modelo puede heredar sesgos y estilos de razonamiento del profesor.
- Riesgo de alucinación: el entrenamiento por imitación de trazas largas puede fomentar razonamientos verbosos y seguros de sí mismos que no corrijan errores factuales; la pérdida de evaluación de 1,406 y la precisión por token del 67,8% indican margen de error considerable.
- Idioma: solo inglés declarado; no hay evidencia de capacidades en castellano u otros idiomas.
- Ventana de contexto: la posición máxima es 40.960, pero el entrenamiento se realizó con secuencia máxima de 4.096; el comportamiento más allá de 4.096 tokens no está garantizado y puede degradarse.
- Licencia: Apache 2.0, lo que permite uso comercial con atribución y mantenimiento de avisos; conviene verificar las obligaciones derivadas de los datasets de entrenamiento, especialmente del material derivado de trazas de un modelo propietario.
- Repetición: la ficha recomienda penalización de repetición de 1,1 a 1,2 para evitar bucles en cadenas de razonamiento largas; sin ese ajuste la generación puede degenerar.
- Tamaño del repo: 8,1 GB para un modelo de ~4 GB en BF16 sugiere ficheros adicionales que conviene inspeccionar antes de descargar en entornos con disco limitado.
- Ausencia de benchmarks: no hay resultados públicos de MMLU, HumanEval, GSM8K ni evaluaciones de seguridad, por lo que no se recomienda su uso en producción sin una evaluación propia.
- Tool calling y razonamiento agéntico: no documentados; no asumir su disponibilidad.
- Fecha de creación: el 30 de marzo de 2026, con última actualización el 25 de diciembre de 2026; el ecosistema puede haber evolucionado con alternativas más recientes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/Dualmind-Qwen-1.7B-Thinking
- Modelo base (DualMinded-Qwen3-1.7B): https://huggingface.co/reaperdoesntknow/DualMinded-Qwen3-1.7B
- Base citada en la ficha (Disctil-Qwen3-1.7B): https://huggingface.co/reaperdoesntknow/Disctil-Qwen3-1.7B
- Dataset de trazas de razonamiento: https://huggingface.co/datasets/nohurry/Opus-4.6-Reasoning-3000x-filtered
- Variante DualMind (LogicInference): https://huggingface.co/reaperdoesntknow/DualMind
- Variante TopologicalQwen: https://huggingface.co/reaperdoesntknow/TopologicalQwen
- Dataset LongWriter-6k (asociado en los metadatos): https://huggingface.co/datasets/zai-org/LongWriter-6k
