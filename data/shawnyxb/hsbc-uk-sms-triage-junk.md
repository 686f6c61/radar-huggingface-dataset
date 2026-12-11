# Shawnyxb/hsbc-uk-sms-triage-junk

## Resumen

El modelo `Shawnyxb/hsbc-uk-sms-triage-junk` es un checkpoint de clasificación de texto afinado a partir de `MoritzLaurer/xtremedistil-l6-h256-mnli-fever-anli-ling-binary`, un encoder BERT destilado de tipo XtremeDistil. Lo publica el usuario Shawnyxb como parte de un trabajo académico (coursework) orientado a un caso de estudio de HSBC UK sobre triaje de mensajes SMS. Su función concreta es puntuar mensajes no solicitados como "junk" (basura) por debajo del umbral de phishing, de modo que un analista humano pueda revisarlos.

El modelo no pretende ser un clasificador autónomo: la model card indica explícitamente que forma parte de una cascada de varias etapas y que, evaluado de forma aislada sobre 788 mensajes no phishing, detecta 59 de los 65 mensajes junk. En la cascada completa solo 9 de esos 65 llegan a la cola de junk, porque 50 se derivan antes a la cola de prioridad. Con 12,75 millones de parámetros y un repositorio de 0,1 GB, es un modelo muy ligero pensado para ordenar colas de revisión con supervisión humana, no para producción bancaria sin validación.

Es relevante ahora como ejemplo de aplicación de zero-shot classification con NLI a un dominio muy concreto (SMS bancarios en inglés) y de cómo se documentan las limitaciones de un checkpoint académico: datos públicos de investigación, sin validación por parte del banco ni de clientes, y con instrucciones claras de uso restringido a ordenación de colas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT (XtremeDistil, destilado de 6 capas y 256 de dimensión oculta) |
| Parámetros totales | 12.750.594 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | Inglés (en) |
| Licencia | No disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo base es un encoder BERT pequeño obtenido por destilación (XtremeDistil-l6-h256), entrenado originalmente para inferencia de lenguaje natural (NLI) sobre MNLI, FEVER, ANLI y LingNLI en modo binario. Sobre esa base, el autor afirma haber entrenado el último bloque del encoder y la cabeza NLI con pares de SMS en inglés y hipótesis de etiqueta, siguiendo el esquema de zero-shot classification: cada etiqueta se formula como una hipótesis textual y el modelo puntúa la implicación.

Los datos de entrenamiento provienen del dataset público de SMS de Mishra y Soni (2022), DOI 10.17632/f45bkkt8pr.1, que usa tres etiquetas de origen. La model card indica que se debe respetar el orden de etiquetas y la plantilla definidos en `triage.py`, así como el umbral de decisión guardado. No se especifican el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo RLHF o DPO; al tratarse de un encoder de clasificación, esos mecanismos no aplican de forma habitual.

## Capacidades

- Clasificación de texto en inglés mediante zero-shot classification con hipótesis de etiqueta.
- Puntuación de mensajes SMS no solicitados como "junk" por debajo de un umbral de phishing.
- Ordenación de colas de revisión humana según la puntuación del modelo.
- Integración en una cascada de triaje de varias etapas (el propio autor indica que se requiere la otra etapa de la aplicación).
- No soporta tool calling ni function calling.
- No está diseñado para razonamiento multi-paso ni para uso como agente.
- Capacidad multilingüe limitada al inglés.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Triaje de SMS no solicitados en un flujo de revisión: el modelo puntúa mensajes por debajo del umbral de phishing y permite ordenar la cola de junk para que un analista revise primero los casos de mayor puntuación.
- Segunda etapa de una cascada de clasificación: se usa junto con la etapa de prioridad descrita por el autor, de modo que solo los mensajes que no llegan a prioridad pasan a esta cola de junk.
- Estudio académico de clasificación zero-shot en dominio bancario: sirve como referencia reproducible para comparar plantillas de hipótesis y umbrales de decisión sobre el dataset de Mishra y Soni.
- Prototipado de filtros de spam en inglés: con 12,75 M de parámetros y 0,1 GB, se puede desplegar en entornos con recursos muy limitados para experimentar con umbrales antes de escalar a un modelo mayor.
- Ordenación de colas en herramientas internas de analistas: la salida del modelo se usa como señal de priorización, nunca como decisión automática, tal como recomienda la model card.
- Evaluación de la calibración de un encoder destilado en NLI aplicado a SMS: permite medir la caída de rendimiento al pasar de un dominio NLI general a mensajes cortos e informales.

## Benchmarks y rendimiento

La model card proporciona un único dato de evaluación, no comparable con benchmarks estándar como MMLU o HumanEval:

| Evaluación | Condición | Resultado |
|---|---|---|
| Detección de junk en aislado | 788 mensajes no phishing | 59 de 65 mensajes junk detectados |
| Asignación a cola de junk en cascada completa | 65 mensajes junk | 9 de 65 (50 llegan antes a prioridad) |

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en fp32 (12,75 M de parámetros); en la práctica cabe en CPU.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; no se requiere A100 ni H100.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 1-2 GB de memoria, e incluso en CPU para lotes pequeños.
- Opciones de despliegue: transformers con pipeline de zero-shot-classification, endpoints compatibles (tag `endpoints_compatible`); no hay pesos GGUF publicados para llama.cpp u Ollama, y TGI o vLLM no aportan ventaja para este tamaño.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Shawnyxb/hsbc-uk-sms-triage-junk | 12,75 M | No disponible | Clasificación zero-shot de SMS junk | No disponible | Hugging Face |
| MoritzLaurer/xtremedistil-l6-h256-mnli-fever-anli-ling-binary | ~12,7 M (modelo base) | No disponible | NLI binario zero-shot genérico | No disponible en la información | Hugging Face |
| Encoders BERT base tipo bert-base-uncased | ~110 M | 512 tokens | Clasificación y NLU general | Apache 2.0 (habitual) | Hugging Face |

La comparativa se limita al modelo base y a encoders BERT de propósito general; no se dispone de datos de rendimiento comparables entre ellos en la información proporcionada.

## Limitaciones y advertencias

- Los datos son ejemplos de investigación públicos; ni el banco ni los clientes han validado las salidas del modelo.
- El modelo está pensado solo para ordenar colas con supervisión de analistas, no para decidir de forma automática.
- Evaluado en aislado detecta 59 de 65 mensajes junk; en la cascada completa solo 9 de 65 llegan a la cola de junk, por lo que su utilidad depende de la otra etapa.
- Solo soporta inglés; no hay evidencia de rendimiento en otros idiomas.
- No se especifica la licencia, lo que impide confirmar si el uso comercial está permitido.
- Riesgo de alucinación y sesgos: no documentados en la model card; al ser un clasificador, el riesgo se traduce en falsos positivos y falsos negativos en la cola de revisión.
- Es un checkpoint académico con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción.
- Se debe respetar el orden de etiquetas, la plantilla de `triage.py` y el umbral de decisión guardado; usarlo de otra forma invalida la evaluación reportada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Shawnyxb/hsbc-uk-sms-triage-junk
- Modelo base: https://huggingface.co/MoritzLaurer/xtremedistil-l6-h256-mnli-fever-anli-ling-binary
- Dataset de SMS de Mishra y Soni (2022): https://data.mendeley.com/datasets/f45bkkt8pr/1
- DOI del dataset: 10.17632/f45bkkt8pr.1
