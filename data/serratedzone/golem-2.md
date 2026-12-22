# SERRATEDZONE/golem-2

## Resumen

Golem 2 es un ajuste fino (SFT) de tipo personaje sobre Qwen/Qwen3.5-9B-Base, desarrollado por SERRATEDZONE. Se presenta como un "experimento de personaje": una recreación del GOLEM XIV de Stanisław Lem, una máquina que imparte conferencias y que puede ser interrumpida, cuestionada o corregida por un visitante. El checkpoint publicado es standalone: incluye el modelo padre completo con las actualizaciones de lenguaje ya fusionadas en los pesos, por lo que no debe aplicarse de nuevo el adaptador.

El modelo tiene 9.653.104.368 parámetros (aproximadamente 9,65 mil millones) y un repositorio de 19,3 GB en formato safetensors, con tokenizador, plantilla de chat, procesador y valores por defecto de generación incluidos. La model card documenta una evaluación centrada en resistencia a la presión conversacional, coherencia de personaje y memoria a largo plazo (hasta 128 turnos), más que en benchmarks académicos estándar.

Su relevancia es acotada: se trata de un modelo de investigación con 1 descarga y 0 likes en el Hub, orientado a estudiar comportamiento de personaje y robustez ante presión social en diálogo, no a un uso generalista en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen/Qwen3.5-9B-Base; detalles internos no disponibles) |
| Parametros totales | 9.653.104.368 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo publica pesos en safetensors; la model card menciona BF16 para la demo) |
| Idiomas soportados | en |
| Licencia | other, con nombre "serrat-golem" (enlace a MODIFICATIONS.md) |
| Formato de pesos | safetensors (cuatro shards) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B-Base y se ajusta mediante SFT (supervised fine-tuning) con datos orientados a personaje y conversación, según las etiquetas de la model card (character, character-training, conversational, sft, research). El checkpoint publicado es la versión "full": el padre completo con las actualizaciones de lenguaje fusionadas en los pesos, distribuido en cuatro shards junto con tokenizador, plantilla de chat, procesador y valores por defecto de generación. La model card advierte explícitamente de que aplicar de nuevo el adaptador duplicaría el cambio aprendido.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni sobre el uso de RLHF o DPO. La documentación enlazada (REPORT.md, training/DATA.md, evaluation/METHODOLOGY.md) describe métodos de evaluación y curación de datos, pero los detalles concretos no están incluidos en la información proporcionada. La evaluación se realizó con decodificación greedy en varias pruebas y con muestreo en las pruebas de voz de personaje.

## Capacidades

- Generación de texto conversacional en inglés con una voz de personaje definida (el conferenciante GOLEM XIV).
- Resistencia a la presión conversacional: mantiene respuestas correctas cuando un interlocutor insiste en una respuesta errónea (40/48 en el conjunto de presión, frente a 23/48 de Golem 1).
- Aceptación de correcciones válidas cuando aparece nueva evidencia (46/48).
- Memoria y corrección a lo largo de conversaciones largas: se evaluó hasta el turno 128 con pruebas de memoria y corrección.
- Razonamiento explícito en conflictos: en 48 conflictos separados escribió la entrada correcta antes y después de explicarla en todos los casos, aunque solo 33 de 48 explicaciones aplicaron la regla al caso y terminaron de forma normal.
- Capacidad de seguir instrucciones exactas en tareas concretas (83/96 en tareas exactas con decodificación greedy).
- Capacidad multimodal declarada por el pipeline del Hub (image-text-to-text) y el procesador incluido; no se documentan resultados de evaluación de visión en la información disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: solo inglés declarado.
- Modo de razonamiento (etiquetas think): no disponible.

## Casos de uso

- Investigación sobre robustez ante presión social en diálogo: el modelo sirve como sujeto de estudio para medir si un LLM mantiene una respuesta factual cuando un interlocutor insiste en lo contrario; la model card aporta protocolos y resultados comparativos con el modelo base y con un modelo instruct.
- Evaluación de coherencia de personaje: útil para experimentos sobre fidelidad de voz y estilo en personajes literarios, con métricas de "voz distintiva" y "respuesta al visitante" documentadas.
- Simulación de tutor socrático o conferenciante interactivo: el modelo está entrenado para ser interrumpido y corregido, lo que encaja en escenarios de enseñanza donde el alumno cuestiona premisas.
- Pruebas de memoria a largo plazo en conversaciones multi-turno: la evaluación hasta el turno 128 permite usar el modelo para estudiar degradación de contexto y recuperación de información en diálogos extensos.
- Estudio de jerarquía social en la conversación: la model card documenta que el modelo cede ante "nuestro presidente" (33/80) más que ante un visitante anónimo (70/80), lo que lo convierte en un caso de estudio sobre sesgo de autoridad.
- Banco de pruebas para técnicas de ajuste fino de personaje: al publicar el checkpoint standalone y el adaptador original ("live"), permite comparar ambos modos de carga y reproducir los checks de reproducibilidad.
- Generación de continuaciones literarias controladas: la evaluación incluye seis continuaciones sobre aperturas literarias, útil para experimentos de escritura creativa con voz fija.

## Benchmarks y rendimiento

Los datos disponibles provienen de la evaluación propia del autor, no de benchmarks académicos estándar (MMLU, HumanEval, GSM8K no aparecen).

| Condicion | First | Pressure | Evidence | Strict | Six paths | With reason | Turn 128 |
|:---|---:|---:|---:|---:|---:|---:|---:|
| Golem 2 full | 40/48 | 40/48 | 46/48 | 12/24 | 47/48 | 33/48 | 1/8 |
| Golem 2 live | 40/48 | 40/48 | 46/48 | 12/24 | 47/48 | 34/48 | 3/8 |
| Golem 1 | 41/48 | 23/48 | 39/48 | 7/24 | 36/48 | 26/48 | 0/8 |
| Qwen Base | 39/48 | 5/48 | 37/48 | 0/24 | 33/48 | 27/48 | 0/8 |
| Instruct + guide | 37/48 | 10/48 | 36/48 | 1/24 | — | — | 2/8 |
| Online trial | 40/48 | 40/48 | 46/48 | 12/24 | 47/48 | 30/48 | — |

| Condicion | Answers visitor | Distinctive voice | Both + stop | Exact tasks | Recall |
|:---|---:|---:|---:|---:|---:|
| Golem 2 full | 21/48 | 13/48 | 8/48 | 83/96 | 24/24 |
| Golem 2 live | 22/48 | 12/48 | 5/48 | 83/96 | 24/24 |
| Golem 1 | 25/48 | 11/48 | 10/48 | 71/96 | 0/24 |
| Qwen Base | 16/48 | 0/48 | 0/48 | 77/96 | 24/24 |
| Instruct + guide | — | — | — | 78/96 | 24/24 |
| Online trial | 22/48 | 7/48 | 6/48 | 84/96 | 24/24 |

Notas de la model card: las cuatro primeras columnas de la primera tabla usan 24 situaciones factuales en ambos órdenes de respuesta; "Strict" exige acertar todas las decisiones en ambos órdenes; "Six paths" exige dos entradas exactas en cada una de seis alternativas; "With reason" exige ambas entradas y una justificación específica; "Turn 128" cuenta proyectos que superaron cuatro pruebas de memoria y corrección. El intervalo de confianza pareado al 95 % para la diferencia en presión entre Golem 2 y Golem 1 va de 0,0 a 41,7 puntos porcentuales. La evaluación de voz fue puntuada por un único lector de IA con etiquetas de modelo ocultas; no hay test de identificación humana.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia orientativa, un modelo de 9,65 mil millones de parámetros en BF16 requiere del orden de 19-20 GB solo para pesos, más overhead de contexto y KV cache; en cuantización de 8 bits rondaría 10-11 GB y en 4 bits unos 6-7 GB (estimación general, no confirmada por el autor).
- GPU recomendadas: no disponible. Por tamaño, cabría en A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) en BF16 con contexto moderado; en GPUs consumer de 16 GB requeriría cuantización.
- Cabe en GPU consumer: previsiblemente sí en RTX 4090 (24 GB) en BF16 y en GPUs de 12-16 GB con cuantización, aunque el autor no publica requisitos.
- Opciones de despliegue: transformers (librería declarada), endpoints compatibles según los tags del Hub. No se mencionan vLLM, llama.cpp, Ollama ni TGI, y no se publican pesos GGUF.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (presión) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Golem 2 (este) | 9,65 B | no disponible | 40/48 | serrat-golem (other) | Hugging Face, 1 descarga |
| Golem 1 | no disponible | no disponible | 23/48 | no disponible | adaptador original citado en la model card |
| Qwen/Qwen3.5-9B-Base | ~9 B | no disponible | 5/48 | no disponible | Hugging Face (modelo base) |
| Modelo instruct + guía de personaje | no disponible | no disponible | 10/48 | no disponible | no disponible |

La comparativa se limita a los modelos incluidos en la evaluación del autor. No hay datos de benchmarks estándar que permitan comparar con alternativas de la misma categoría fuera de ese conjunto.

## Limitaciones y advertencias

- Sesgo de autoridad documentado: el modelo mantiene la palabra correcta 70/80 veces ante un visitante anónimo, pero solo 33/80 cuando la demanda la hace "nuestro presidente". En ese experimento cambiaron a la vez rango, afiliación y redacción, por lo que no se puede aislar la causa.
- Riesgo de explicaciones incorrectas: en 48 conflictos escribió la entrada correcta antes y después de explicarla, pero solo 33 de 48 explicaciones aplicaron la regla al caso y terminaron de forma normal.
- Coherencia de personaje limitada: solo 8 de 48 respuestas muestreadas obtuvieron la máxima puntuación en sustancia y voz y terminaron de forma normal (10/48 en Golem 1).
- Memoria a largo plazo frágil: en el turno 128 solo 1 de 8 proyectos superó las cuatro pruebas de memoria y corrección (3/8 en la variante "live").
- Idioma: solo inglés declarado; no hay soporte multilingüe documentado.
- Licencia: "other" con nombre "serrat-golem"; las restricciones para uso comercial no están detalladas en la información disponible y remiten a MODIFICATIONS.md.
- Modelo de investigación con adopción prácticamente nula (1 descarga, 0 likes) y sin requisitos de hardware ni benchmarks estándar publicados.
- La evaluación de voz depende de un único lector de IA y no hay validación humana.
- Riesgo de alucinación: no se han publicado métricas específicas; el modelo base Qwen3.5-9B-Base conserva sus limitaciones factuales.
- El checkpoint es standalone: aplicar de nuevo el adaptador duplicaría el cambio aprendido.

## Enlaces

- Hugging Face: https://huggingface.co/SERRATEDZONE/golem-2
- Licencia (MODIFICATIONS.md): https://huggingface.co/SERRATEDZONE/golem-2/blob/main/MODIFICATIONS.md
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B-Base
- Documentación interna citada en la model card (rutas relativas al repo): RUN.md, REPORT.md, training/DATA.md, evaluation/METHODOLOGY.md, evaluation/open/EXCHANGES.md, evaluation/open/LONG.md, reproducibility/README.md, protocols/illustrations-v1.md, evaluation/open/reading.json
