# Privoid-ai/Privoid-Router-34M

## Resumen

Privoid-Router-34M es un modelo de clasificación de texto de 34,3 millones de parámetros desarrollado por Privoid-ai, diseñado específicamente como enrutador (router) para decidir si una consulta debe resolverse con un modelo pequeño local o delegarse a una API de modelo frontera (por ejemplo, GPT-4). No es un modelo generativo: es un clasificador binario que devuelve una probabilidad de que el prompt requiera razonamiento fuerte. Su valor reside en reducir costes operativos manteniendo la calidad, y en que puede ejecutarse en CPU de consumo o dispositivos edge.

El modelo se ha entrenado desde cero, con tokenizador BPE propio de 16k de vocabulario y una arquitectura transformer con RoPE, RMSNorm y SwiGLU. Con 34M de parámetros, el autor lo posiciona como una alternativa más ligera que los routers basados en BERT (~110M) y que RouteLLM con factorización matricial (~50M), con un AUC de 0,754 en su conjunto de test retenido (n=5000).

Es relevante ahora porque el enrutamiento inteligente entre modelos locales y APIs es una palanca directa de reducción de costes en pipelines de agentes y asistentes. El autor reporta una reducción del 49,6% en coste modelado de API recuperando el 80,7% de la brecha de calidad óptima, con una licencia Apache 2.0 que permite uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder/encoder desde cero con RoPE, RMSNorm y SwiGLU; cabeza de clasificación binaria |
| Parametros totales | 34.350.593 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (campo `max_len` en config; valor concreto no publicado) |
| Tipos de cuantizacion | GGUF (asset `model.gguf`); cuantizaciones especificas no disponibles |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

El modelo es un transformer propio entrenado desde cero, no un fine-tuning de un modelo existente. Incorpora RoPE para codificación posicional, RMSNorm para normalización y SwiGLU como activación en las capas feed-forward. El tokenizador es un BPE propio con vocabulario de 16k, entrenado junto con el modelo. La salida es una probabilidad sigmoide que se compara contra un umbral configurable (`threshold` en `config.json`) para decidir entre `frontier` y `local`.

El entrenamiento tiene dos fases. La primera es preentrenamiento con Masked Language Modeling sobre 300 millones de tokens de FineWeb-Edu combinados con prompts de usuario de enrutamiento. La segunda es un fine-tuning supervisado de la cabeza clasificadora usando puntuaciones de calidad derivadas de `routellm/gpt4_dataset`, donde una puntuación inferior a 4 indica que se requiere delegación a un modelo frontera. Se usa AdamW con decaimiento coseno del learning rate y parada temprana sobre validación. No se menciona RLHF ni DPO, lo cual es coherente con que sea un clasificador y no un generador.

## Capacidades

- Clasificación binaria de prompts: predice si una consulta requiere razonamiento fuerte (frontera) o puede resolverse localmente.
- Salida de probabilidad calibrable: devuelve un score sigmoide que permite ajustar el umbral según el coste y la calidad objetivo.
- Ejecución en CPU y dispositivos edge: 34M de parámetros y formato GGUF para llama.cpp.
- Integración en Python con safetensors, tokenizers y torch mediante `privoid_model.py`.
- Enrutamiento de bajo coste en pipelines de agentes y asistentes.
- Capacidad multilingüe limitada al inglés.
- No soporta generación de texto, tool calling, visión ni audio: es exclusivamente un clasificador.

## Casos de uso

- Enrutamiento coste-calidad en asistentes: cada prompt entrante se clasifica; si el score supera el umbral, se envía a una API frontera, y si no, se resuelve con un SLM local. El autor reporta un 47,3% de tráfico a frontera con el umbral CPT@80%.
- Reducción de costes en producción: al desviar consultas simples al modelo local, se modela un ahorro del 49,6% en coste de API manteniendo el 80,7% de la calidad óptima.
- Gatekeeper en dispositivos edge: al ejecutarse en CPU de consumo vía GGUF, puede actuar como primera capa de decisión en portátiles, móviles o entornos sin GPU.
- Enrutamiento en pipelines de agentes multi-paso: cada subtarea o turno puede clasificarse antes de decidir qué modelo la ejecuta, evitando llamadas caras innecesarias.
- Control de privacidad: los prompts que no requieren razonamiento fuerte permanecen en local, reduciendo la exposición de datos a APIs externas.
- Ajuste de SLA y presupuesto: el umbral configurable permite fijar la proporción de tráfico a frontera según el presupuesto disponible, sin reentrenar el modelo.
- Evaluación comparativa de routers: sirve como baseline ligero en experimentos de enrutamiento frente a TF-IDF o RouteLLM.

## Benchmarks y rendimiento

Conjunto de test retenido, n=5000 (datos del autor):

| Estrategia de enrutamiento | AUC | APGR (acuerdo con oráculo) | CPT@80% (trafico a frontera) |
|---|---|---|---|
| Random routing | 0,500 | 0,500 | 80,0% |
| Privoid-Router-34M | 0,754 | 0,720 | 47,3% |
| Oracle (perfecto) | 1,000 | 1,000 | ~20,0% |

Comparativa con routers de la literatura (datos del autor):

| Modelo / metodo | Parametros | AUC | APGR | CPT@80% |
|---|---|---|---|---|
| TF-IDF + regresion logistica | <1M | 0,670 | 0,620 | 61,0% |
| RouteLLM (factorizacion matricial) | ~50M | 0,740 | 0,700 | 49,0% |
| Privoid-Router-34M | 34M | 0,754 | 0,720 | 47,3% |
| RouteLLM (basado en BERT) | ~110M | 0,780 | 0,760 | 43,0% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) porque el modelo no es generativo.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en fp32 (34M × 4 bytes ≈ 137 MB de pesos); en GGUF cuantizado, decenas de MB.
- GPU recomendadas: no requiere GPU; funciona en CPU. Cualquier GPU consumer (RTX 3060 o superior) lo ejecuta con latencia despreciable.
- Cabe en cualquier GPU consumer y en CPU de consumo; el autor lo describe como apto para edge.
- Despliegue: llama.cpp con `model.gguf`, y Python con safetensors + tokenizers + torch.
- Latencia y throughput: no disponibles de forma numérica; por tamaño, la inferencia es de milisegundos en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | AUC | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Privoid-Router-34M | 34M | no disponible | 0,754 | Apache 2.0 | Hugging Face (safetensors, GGUF) |
| RouteLLM (matrix factorization) | ~50M | no disponible | 0,740 | no disponible | repositorio RouteLLM |
| RouteLLM (BERT-based) | ~110M | no disponible | 0,780 | no disponible | repositorio RouteLLM |
| TF-IDF + logistic regression | <1M | no aplica | 0,670 | no aplica | implementacion propia |

El modelo ofrece un AUC intermedio entre la factorización matricial y el router BERT, con menos parámetros que ambos y licencia Apache 2.0 explicita.

## Limitaciones y advertencias

- Solo ingles: no se ha entrenado ni evaluado en castellano ni en otros idiomas.
- Es un clasificador, no un generador: no produce respuestas, solo una decisión de enrutamiento.
- Riesgo de falsos negativos: un prompt complejo clasificado como local puede degradar la calidad de la respuesta final.
- Dependencia del umbral: el rendimiento práctico depende de calibrar `threshold` según el coste y la calidad objetivo; no se publica el valor por defecto.
- Datos de evaluación del autor: los benchmarks provienen del propio autor y de un conjunto retenido de 5000 ejemplos; no hay validación independiente.
- Sesgos heredados de FineWeb-Edu y de los prompts de entrenamiento; no se documentan análisis de sesgo.
- El pipeline de uso en Python requiere `privoid_model.py`, que debe obtenerse del repositorio; no es un `AutoModel` estándar de Transformers.
- Uso comercial permitido por Apache 2.0, pero sin garantías del autor.

## Enlaces

- Hugging Face: https://huggingface.co/Privoid-ai/Privoid-Router-34M
- Sitio del autor: https://privoid.ai
- Dataset de referencia citado: `routellm/gpt4_dataset` (Hugging Face)
- Proyecto RouteLLM (comparativa): repositorio RouteLLM
