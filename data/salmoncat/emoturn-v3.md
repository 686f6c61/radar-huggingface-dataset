# Salmoncat/emoturn-v3

## Resumen

Emoturn V3 es una cabeza de regresión ligera sobre un codificador XLM-R congelado que estima ocho objetivos de estilo de respuesta (calidez, empatía, curiosidad, creatividad, rigor, franqueza, asertividad y cautela) para el siguiente turno de un asistente, a partir de una conversación multirrorno en chino o inglés. No es un generador de texto: su salida son ocho valores independientes en el rango [0,1] más una señal experimental de cambio de estrategia conversacional. Lo desarrolla Salmoncat y se publica como un checkpoint de 373.265 parámetros entrenables (más un prior de ocho valores) que acompaña a la aplicación web Emoturn.

El problema que aborda es el enrutamiento de estilo en sistemas de diálogo: decidir si el asistente debe escuchar, clarificar, aconsejar o entregar directamente una respuesta, en función de cómo evoluciona la conversación. Frente a un clasificador de intención estático, el modelo usa la secuencia de turnos del usuario para actualizar sus objetivos a medida que el diálogo avanza, lo que permite capturar cambios de registro (por ejemplo, pasar de "solo escúchame" a "dame una recomendación concreta").

Es relevante ahora porque propone una separación limpia entre predicción de estilo y generación de texto, con métricas de error publicadas por dimensión y un análisis honesto de su propio compromiso entre precisión de estado y detección de cambios. El tamaño es mínimo (el repo ocupa 0,0 GB y el encoder se descarga aparte), lo que lo hace desplegable en CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabeza de regresión personalizada sobre encoder XLM-R congelado (transformer) |
| Parametros totales | 373.265 parámetros entrenables (cabeza) más prior de 8 valores; el encoder XLM-R base se descarga por separado |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del encoder XLM-R base, no especificada en la model card) |
| Tipos de cuantizacion | No disponible (pesos safetensors de precisión estándar; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | Chino (zh) e inglés (en) |
| Licencia | No disponible |
| Formato de pesos | Safetensors (PyTorch) |

## Arquitectura y entrenamiento

El modelo es una cabeza de regresión sobre `FacebookAI/xlm-roberta-base` con el encoder congelado. La cabeza produce ocho salidas independientes (no suman uno) que representan objetivos de estilo para la respuesta del asistente, más una señal escalar de transición con umbral de validación fijado en 0,72. La variante publicada es la "calibrada", seleccionada por menor MAE de validación, e incorpora un prior de ocho valores. El repositorio incluye un script de referencia (`emoturn_v3.py`) porque la cabeza es personalizada y no se carga con `AutoModel` estándar; la ejecución de referencia usa PyTorch 2.15.0 y Transformers 5.25.1.

El corpus de entrenamiento contiene 19.216 turnos con etiquetado débil procedentes de 9.520 conversaciones. Se construyó extendiendo el corpus original de Emoturn V1 con material de WildChat-1M, OpenAssistant (oasst1), ShareGPT-Chinese-English-90k, ShareGPT GPT-4 y UltraChat-200k. La confianza de las etiquetas se usa para ponderar la supervisión. Se entrenó una variante con pérdida sobre deltas (cambios con signo entre turnos adyacentes) y otra calibrada; la publicada prioriza el error de estado frente a la detección de cambios. No se documenta RLHF ni DPO.

## Capacidades

- Predicción de ocho objetivos de estilo de respuesta del asistente: `warmth`, `empathy`, `curiosity`, `creativity`, `rigor`, `directness`, `assertiveness` y `caution`.
- Modelado multirrorno: la predicción se actualiza según la secuencia de turnos del usuario.
- Señal experimental de transición de estrategia (`experimental_transition`) con puntuación y umbral de 0,72; es `None` en el primer turno del usuario.
- Soporte bilingüe chino-inglés.
- Inferencia en CPU por defecto en el script de referencia.
- No genera texto: la respuesta la produce un modelo generativo aguas abajo.
- No soporta tool calling, function calling, agentes ni visión.

## Casos de uso

- Enrutamiento de estilo en asistentes conversacionales: el modelo predice si el siguiente turno debe ser más cálido, más directo o más riguroso, y un orquestador selecciona la plantilla o el prompt del generador en consecuencia. Es adecuado por su latencia baja y su tamaño mínimo.
- Aplicación Emoturn: es la cabeza calibrada que usa la web app del autor para elegir entre escuchar, clarificar, aconsejar o entregar directamente, combinada con reglas de diálogo separadas.
- Ajuste dinámico de prompts en pipelines RAG: los ocho valores pueden mapearse a instrucciones de sistema (por ejemplo, subir `rigor` cuando el usuario pide justificación) antes de llamar al LLM generador.
- Investigación sobre estilo conversacional: permite estudiar cómo evolucionan los objetivos de estilo a lo largo de un diálogo con una métrica de error por dimensión publicada.
- Moderación de tono en atención al cliente: detectar cuándo el usuario pide ser escuchado antes que recibir una solución y ajustar la política de respuesta.
- Evaluación de sistemas de diálogo: usar la MAE por dimensión como señal auxiliar para comparar variantes de prompt o de generador.
- Filtrado previo en entornos con recursos limitados: al correr en CPU y con 373.265 parámetros entrenables, puede desplegarse junto al generador sin GPU adicional.

## Benchmarks y rendimiento

Métricas publicadas en la model card sobre el mismo split agrupado. MAE más bajo es mejor.

| Método | Validation MAE ↓ | Test MAE ↓ | Delta MAE ↓ | Switch macro-F1 ↑ |
|---|---:|---:|---:|---:|
| Mediana de entrenamiento por idioma | — | 0,12187 | — | — |
| Control recurrente V2 | 0,09822 | 0,09949 | 0,11484 | 0,5880 |
| V3 con pérdida de delta | 0,09836 | 0,09974 | 0,11200 | 0,5914 |
| V3 calibrado (publicado) | 0,09636 | 0,09771 | 0,11274 | 0,5356 |

Desglose del checkpoint publicado: MAE de 0,09256 en inglés y 0,10511 en chino sobre 3.840 turnos de test; 0,09872 en primer turno y 0,09673 en turnos posteriores. La diferencia de MAE de test frente al control V2 es de −0,00178, con intervalo del 95 % de [−0,00236, −0,00115] sobre 1.000 muestras bootstrap de grupos de conversación.

MAE de test por dimensión: `warmth` 0,0762, `empathy` 0,0751, `curiosity` 0,1140, `creativity` 0,1292, `rigor` 0,0982, `directness` 0,0637, `assertiveness` 0,0753, `caution` 0,1500.

## Requisitos de hardware

- VRAM: no requiere GPU; el script de referencia corre en CPU por defecto. El encoder XLM-R base se descarga aparte y es el componente dominante en memoria.
- GPU recomendadas: no se especifican; cualquier GPU consumer sirve para acelerar el encoder.
- Cabe en GPU consumer: sí, con amplio margen, dado el tamaño del repositorio (0,0 GB) y los 373.265 parámetros de la cabeza.
- Opciones de despliegue: script propio `emoturn_v3.py` con PyTorch y Transformers; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no es un modelo generativo).
- Latencia y throughput: no disponibles; la model card solo indica que la inferencia de referencia se ejecutó en CPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Emoturn V3 (este) | 373.265 entrenables + encoder XLM-R base | No disponible | Regresión de estilo multirrorno (zh/en) | No disponible | Hugging Face |
| Emoturn V2 (control recurrente) | No disponible | No disponible | Regresión de estilo multirrorno | No disponible | Hugging Face (referenciado en la model card) |
| Emoturn V1 | No disponible | No disponible | Corpus y modelo base del proyecto | No disponible | Hugging Face |
| XLM-R base | No disponible en la información proporcionada | No disponible | Encoder multilingüe de propósito general | No disponible | Hugging Face |

No se dispone de comparación con clasificadores de estilo o intención de terceros en la información proporcionada.

## Limitaciones y advertencias

- Las etiquetas de entrenamiento son débiles y ponderadas por confianza; las métricas reflejan el ajuste a esas etiquetas, no la calidad de la respuesta generada ni la preferencia del usuario.
- El checkpoint calibrado tiene peor detección de cambios que la variante con pérdida de delta: sobre 1.924 pares de test elegibles, falló 621 de 1.271 cambios etiquetados y señaló 257 cambios en 653 pares negativos. No debe usarse para enrutamiento sin evaluación independiente.
- La señal `experimental_transition` no tiene calibración probabilística; es solo un indicador.
- El modelo calibrado se añadió tras inspeccionar la comparación inicial y reutilizó el mismo split; la comparación debe tratarse como exploratoria y el intervalo bootstrap no captura la incertidumbre de selección de modelo.
- Solo cubre chino e inglés.
- No genera texto; requiere un modelo generativo aguas abajo y reglas de diálogo adicionales.
- La licencia no está disponible, por lo que el uso comercial no puede confirmarse.
- Los objetivos inferidos nunca deben prevalecer sobre las preferencias explícitas del usuario.
- La salida no debe interpretarse como juicio sobre el estado emocional, la personalidad o la salud mental del usuario.
- No hay datos publicados sobre sesgos demográficos ni sobre robustez ante entradas adversarias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Salmoncat/emoturn-v3
- Encoder base (commit fijado): https://huggingface.co/FacebookAI/xlm-roberta-base/tree/e73636d4f797dec63c3081bb6ed5c7b0bb3f2089
- Emoturn V1: https://huggingface.co/Salmoncat/emoturn-v1
- Dataset WildChat-1M: https://huggingface.co/datasets/allenai/WildChat-1M
- Dataset OpenAssistant oasst1: https://huggingface.co/datasets/OpenAssistant/oasst1
- Dataset ShareGPT-Chinese-English-90k: https://huggingface.co/datasets/shareAI/ShareGPT-Chinese-English-90k
- Dataset ShareGPT GPT-4: https://huggingface.co/datasets/shibing624/sharegpt_gpt4
- Dataset UltraChat-200k: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
