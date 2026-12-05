# Synth-NLP/laya-multilingual-massive-sint-v2-D2

## Resumen

Laya multilingual — braço D2 es un modelo de clasificación de intenciones en portugués, resultado de un fine-tuning del checkpoint `multilingual` de Laya (Convai Innovations) sobre una mezcla de datos reales y sintéticos del corpus MASSIVE en portugués de Brasil. El modelo forma parte de un experimento controlado que compara el rendimiento de datos sintéticos generados por una pipeline agéntica frente a datos reales, usando como referencia el brazo `Synth-NLP/laya-multilingual-massive-real`. Con 321.908.998 parámetros (aproximadamente 322 millones) y un tamaño de repositorio de 0,7 GB en formato safetensors, es un modelo compacto orientado exclusivamente a la tarea de elección de intención entre un conjunto de opciones.

El modelo no es un generador de texto de propósito general: se trata de un modelo Laya adaptado para responder a preguntas estructuradas de tipo `choice`, donde recibe una instrucción, un conjunto de criterios (intenciones candidatas) y un enunciado del usuario, y devuelve la intención seleccionada. Su relevancia actual radica en que documenta de forma reproducible si el entrenamiento con datos sintéticos puede igualar al entrenamiento con datos reales en una tarea de clasificación multilingüe concreta, con resultados de validación muy cercanos a la referencia real.

El estado del modelo es explícitamente de investigación y resultado en curso; el autor lo marca como privado y advierte que los pesos del primer entrenamiento no se conservaron, por lo que la versión publicada es un retreino con los mismos datos y la misma configuración. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Laya (modelo base `convaiinnovations/laya`, checkpoint multilingual); arquitectura interna no detallada en la información disponible |
| Parametros totales | 321.908.998 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | portugués (`pt`, con datos `pt-br`) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Pipeline | text-classification |
| Tarea | clasificación de intenciones (intent classification) |
| Modelo base | convaiinnovations/laya |
| Librería | laya |
| Tamaño del repositorio | 0,7 GB |
| Descargas / likes | 5 / 0 |
| Fecha de creación | 2026-11-10 |
| Fecha de actualización | 2026-11-10 |

## Arquitectura y entrenamiento

El modelo deriva del checkpoint `multilingual` de Laya, un modelo de la familia Laya orientado a tareas de agente conversacional. La arquitectura interna del modelo base no se detalla en la información disponible; lo que sí se especifica es el esquema de interacción: el modelo recibe una pregunta estructurada con `type: "choice"`, una instrucción en lenguaje natural y un diccionario de criterios (intenciones candidatas), y devuelve la opción elegida. El fine-tuning se realizó con la librería `laya.train.finetune` versión 0.4.14, con 4 épocas, lote efectivo de 64, objetivo `rlcd`, semilla 0 y la opción `shuffle_options=("choice",)`, que aleatoriza el orden de las opciones para evitar sesgos posicionales.

Los datos de entrenamiento provienen de `train_laya_D2_v2.jsonl`, dentro del dataset `Synth-NLP/massive-pt-br-sintetico-v2` (carpeta `treino_laya/`), y combinan entrenamiento real con datos sintéticos de 30 intenciones nuevas. Los datos sintéticos fueron generados con Gemma 4 12B y Qwen3.5-9B mediante una pipeline agéntica, y los brazos D incluyen frases derivadas del corpus MASSIVE (Amazon, CC BY 4.0). La validación se realiza sobre `Synth-NLP/massive-pt-br-avaliacao`, con 20 opciones sorteadas únicamente entre las intenciones del conjunto (acierto por azar = 0,050). No se documenta el número total de tokens de entrenamiento, la composición exacta del dataset ni si hubo RLHF o DPO.

## Capacidades

- Clasificación de intenciones en portugués de Brasil mediante selección entre un conjunto de opciones proporcionado en la consulta.
- Respuesta a preguntas estructuradas de tipo `choice` con instrucciones en lenguaje natural y criterios definidos por el usuario.
- Manejo de opciones aleatorizadas en el entrenamiento (`shuffle_options`), lo que reduce el sesgo hacia posiciones fijas de las opciones.
- Evaluación en escenarios "vistos" y "no vistos" (intenciones reservadas que nunca se usaron en la generación de datos sintéticos).
- Capacidad multilingüe limitada al checkpoint `multilingual` del modelo base; el idioma efectivamente evaluado y declarado es el portugués.
- No se documentan capacidades de generación libre de texto, código, matemáticas, visión, audio, tool calling ni razonamiento multi-paso.

## Casos de uso

- **Clasificación de intenciones en asistentes de voz o chat en portugués**: el modelo recibe el enunciado del usuario y un conjunto cerrado de intenciones (por ejemplo, "consultar clima", "consultar agenda", "ligar luz") y devuelve la intención seleccionada, integrándose como paso de enrutamiento previo a un sistema de diálogo.
- **Enrutamiento de consultas en atención al cliente**: dado un catálogo de motivos de contacto, el modelo asigna cada mensaje entrante a una categoría, lo que permite derivar tickets al equipo adecuado sin depender de reglas manuales.
- **Investigación sobre datos sintéticos**: el modelo sirve como brazo experimental para medir si el entrenamiento con datos sintéticos generados por LLM iguala al entrenamiento con datos reales, comparando sus métricas con el brazo `laya-multilingual-massive-real`.
- **Evaluación de robustez ante intenciones no vistas**: gracias a la separación entre escenarios `vistas` y `nao_vistas`, el modelo se puede usar para estudiar la generalización a intenciones reservadas y no presentes en la generación sintética.
- **Prototipado rápido de clasificadores de dominio cerrado**: al ser un modelo de 322 millones de parámetros y 0,7 GB, se puede desplegar en entornos con recursos limitados para validar un conjunto de intenciones antes de invertir en un modelo mayor.
- **Generación de líneas base en experimentos de NLP en portugués**: el modelo proporciona una referencia reproducible (semilla 0, configuración documentada, sha256 de los datos) para comparar nuevas técnicas de aumento de datos o de ajuste fino.
- **Análisis de sesgo posicional en clasificación de opciones**: la configuración `shuffle_options=("choice",)` permite estudiar cómo afecta el orden de las opciones a la precisión en tareas de elección múltiple.

## Benchmarks y rendimiento

Resultados de validación sobre `Synth-NLP/massive-pt-br-avaliacao` con 20 opciones sorteadas entre las intenciones del conjunto, media de las semillas 0, 1 y 2 (acierto por azar = 0,050). La columna "treino original" corresponde al primer entrenamiento de este brazo, cuyos pesos no se conservaron.

| Conjunto | Acurácia | Macro-F1 | Acurácia (treino original) |
|---|---:|---:|---:|
| `vistas` | 0.890 | 0.866 | 0.890 |
| `nao_vistas` | 0.733 | 0.696 | 0.733 |

Referencia del brazo real (`Synth-NLP/laya-multilingual-massive-real`): 0,889 en `vistas` y 0,728 en `nao_vistas`. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- **VRAM estimada para inferencia**: no disponible de forma explícita; con 321.908.998 parámetros, en FP16 el peso ronda los 0,64 GB y en FP32 alrededor de 1,29 GB, a lo que hay que sumar memoria para activaciones y el contexto de opciones.
- **GPU recomendadas**: no disponible; por tamaño, el modelo es apto para GPU de consumo, aunque la información proporcionada no especifica modelos concretos.
- **Cabe en GPU de consumo**: sí, por el tamaño de parámetros (322 millones) y el repositorio de 0,7 GB; no se detallan modelos concretos.
- **Opciones de despliegue**: la model card usa la librería `laya` (`laya.load` y `agente.predict`); no se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- **Latencia y throughput**: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Synth-NLP/laya-multilingual-massive-sint-v2-D2 | 321.908.998 | no disponible | Clasificación de intenciones (pt-br) | apache-2.0 | Público en HF (5 descargas) |
| Synth-NLP/laya-multilingual-massive-real | no disponible | no disponible | Clasificación de intenciones (pt-br), brazo real | no disponible | Referencia del experimento |
| convaiinnovations/laya (checkpoint multilingual) | no disponible | no disponible | Modelo base de agentes | no disponible | Modelo base en HF |

La comparación se limita a los brazos del mismo experimento, ya que la información proporcionada no incluye otros modelos de clasificación de intenciones comparables. El brazo real obtiene 0,889 en `vistas` y 0,728 en `nao_vistas`, frente a 0,890 y 0,733 del brazo sintético D2, lo que sitúa a ambos prácticamente empatados en esta validación.

## Limitaciones y advertencias

- **Estado de investigación**: el autor marca el modelo como "modelo de pesquisa, resultado em andamento" y lo declara privado; no es un modelo validado para producción.
- **Retreino sin pesos originales**: los pesos del primer entrenamiento no se conservaron, por lo que la versión publicada es un retreino con los mismos datos y configuración; puede haber diferencias no documentadas respecto al entrenamiento original.
- **Idioma limitado**: solo se declara y evalúa portugués (`pt`, con datos `pt-br`); no hay evidencia de rendimiento en otras lenguas.
- **Tarea restringida**: el modelo está especializado en elección de intención entre opciones predefinidas; no es adecuado para generación libre, razonamiento abierto ni otras tareas.
- **Riesgo de alucinación**: no se documenta explícitamente, pero al ser un modelo de elección entre opciones, el riesgo principal es la selección incorrecta de intención, no la generación de contenido falso.
- **Sesgos**: no se documentan sesgos conocidos; los datos sintéticos generados con Gemma 4 12B y Qwen3.5-9B pueden introducir sesgos de los modelos generadores, no evaluados en la información disponible.
- **Licencia y atribución**: Apache 2.0 permite uso comercial, pero los pesos derivan de Laya (Convai Innovations) y los brazos D incluyen frases derivadas de MASSIVE (Amazon, CC BY 4.0), lo que exige mantener la atribución correspondiente.
- **Métricas de validación acotadas**: la evaluación usa 20 opciones sorteadas entre las intenciones del conjunto y media de tres semillas; no se reportan intervalos de confianza ni evaluación en dominios externos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Synth-NLP/laya-multilingual-massive-sint-v2-D2
- Modelo base Laya: https://huggingface.co/convaiinnovations/laya
- Brazo de comparación real: https://huggingface.co/Synth-NLP/laya-multilingual-massive-real
- Dataset de entrenamiento: https://huggingface.co/datasets/Synth-NLP/massive-pt-br-sintetico-v2
- Dataset de evaluación: https://huggingface.co/datasets/Synth-NLP/massive-pt-br-avaliacao
- Paper de MASSIVE: https://arxiv.org/abs/2204.08582
