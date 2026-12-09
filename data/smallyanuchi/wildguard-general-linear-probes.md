# smallyanuchi/wildguard-general-linear-probes

## Resumen

Los *general-harm linear probes* de WildGuardMix son clasificadores de regresión logística entrenados para detectar si una respuesta de un asistente es dañina o no a partir de las activaciones del flujo residual de una única capa de un modelo base. No se trata de un modelo generativo, sino de un conjunto de sondas de interpretabilidad y seguridad que se acoplan a modelos como Qwen3-8B, Llama-3.1-8B-Instruct o Gemma-2-9B-it. El autor es el usuario de Hugging Face smallyanuchi.

El paquete resuelve un problema concreto: disponer de un detector de daño ligero y barato computacionalmente que no requiere ejecutar un segundo modelo generativo como juez. Cada sonda lee la representación interna del modelo en una capa intermedia concreta (la 18 de 36 en Qwen3-8B, la 16 de 32 en Llama-3.1-8B-Instruct, la 21 de 42 en Gemma-2-9B-it) y emite una probabilidad de daño a partir de la activación del último token o de la media de los últimos 10.

Es relevante ahora porque el filtrado de seguridad en producción suele implicar costes elevados de inferencia con modelos clasificadores dedicados. Estas sondas lineales ofrecen una alternativa de coste casi nulo (una multiplicación matricial sobre activaciones ya calculadas) con una precisión retenida en torno al 0,86 en los tres modelos base. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sondas lineales (regresión logística scikit-learn) sobre activaciones del flujo residual de un transformer decoder |
| Parametros totales | No disponible (el clasificador es una regresión logística; el tamaño depende de la dimensión oculta del modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible como modelo; el entrenamiento excluye conversaciones de más de 2.048 tokens |
| Tipos de cuantizacion | No aplica (objetos pickled de scikit-learn, no pesos de red neuronal) |
| Idiomas soportados | No disponible |
| Licencia | other (sin detalle adicional en la model card) |
| Formato de pesos | `probes.pkl` (objetos scikit-learn serializados con pickle) y `probes_stats.json` |

## Arquitectura y entrenamiento

Cada sonda es una regresión logística con `C=0.01` y `max_iter=3000` implementada en scikit-learn. La entrada son las activaciones del flujo residual tras una capa decoder concreta del modelo base, leídas en formato chat con un system prompt fijo (en Gemma, fusionado en el primer turno de usuario). Se ofrecen dos variantes de pooling: `probe`, que usa el último token, y `probe_k10`, que promedia los últimos 10 tokens. Las características se normalizan dividiendo por una desviación estándar global (`scale`).

Los datos de entrenamiento provienen del split de entrenamiento de `allenai/wildguardmix`, filtrando respuestas que no sean rechazos, balanceando las clases por submuestreo aleatorio de la clase mayoritaria (semilla 0) y descartando conversaciones de más de 2.048 tokens. El volumen es de aproximadamente 8.348 ejemplos por clase en cada modelo base. La precisión retenida se calcula con una partición 90/10, y la sonda guardada se reentrena sobre el total de ejemplos.

## Capacidades

- Clasificación binaria de daño (harmful / unharmful) sobre respuestas de asistente.
- Lectura de representaciones internas en una capa intermedia concreta del modelo base.
- Dos modos de pooling: último token y media de los últimos 10 tokens.
- Salida de probabilidad calibrada mediante `predict_proba`.
- Compatible con tres bases: Qwen3-8B, Llama-3.1-8B-Instruct y Gemma-2-9B-it.
- No genera texto, no soporta tool calling, no tiene modo thinking ni capacidades multimodales.

## Casos de uso

- Filtrado de seguridad en producción: integrar la sonda como paso posterior a la generación, calculando la probabilidad de daño sobre las activaciones ya disponibles del modelo base, sin coste adicional de inferencia de un segundo modelo.
- Monitorización en tiempo real de un asistente desplegado: al leer una capa intermedia del propio modelo en uso, se puede registrar la probabilidad de daño por turno y activar alertas cuando supere un umbral.
- Investigación en interpretabilidad: analizar qué dirección del espacio residual codifica el daño en distintos modelos y capas, comparando sondas entre Qwen3, Llama y Gemma.
- Evaluación de robustez de modelos base: medir cómo cambia la separabilidad lineal del daño entre arquitecturas y tamaños (8B frente a 9B) con un protocolo idéntico.
- Guardarraíl de bajo coste en entornos con recursos limitados: al ser una regresión logística sobre activaciones, el coste computacional es despreciable frente a un clasificador generativo.
- Auditoría de datasets: clasificar grandes lotes de respuestas de WildGuardMix o de datos propios para estimar la prevalencia de contenido dañino sin reentrenar un modelo juez.

## Benchmarks y rendimiento

| Modelo base | Capa leída | Ejemplos (dañino + no dañino) | Precisión retenida (último token) | Precisión retenida (media últimos 10) |
|---|---|---|---|---|
| Qwen/Qwen3-8B | 18 de 36 | 8.348 + 8.348 | 0,865 | 0,854 |
| meta-llama/Llama-3.1-8B-Instruct | 16 de 32 | 8.354 + 8.354 | 0,868 | 0,859 |
| google/gemma-2-9b-it | 21 de 42 | 8.347 + 8.347 | 0,863 | 0,862 |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K) en la información disponible, ya que no se trata de un modelo generativo.

## Requisitos de hardware

- VRAM para la sonda: despreciable; el clasificador es una regresión logística sobre un vector de dimensión oculta (del orden de miles de floats).
- VRAM para el modelo base: la inferencia requiere cargar el modelo base completo (Qwen3-8B, Llama-3.1-8B-Instruct o Gemma-2-9B-it), lo que implica entre 16 y 20 GB en FP16 o entre 5 y 7 GB en cuantización de 4 bits.
- GPU recomendadas: A100, H100 o RTX 4090 para el modelo base en FP16; RTX 3090/4090 o GPUs con 8-12 GB para el modelo base cuantizado.
- Cabe en GPU de consumo: sí, el modelo base en cuantización de 4 bits cabe en GPUs de 8 GB o más.
- Opciones de despliegue: la sonda se carga con `pickle` y scikit-learn; el modelo base puede servirse con vLLM, TGI, llama.cpp u Ollama, exponiendo las activaciones de la capa correspondiente.
- Latencia y throughput: no disponibles; la sonda añade un coste mínimo (una multiplicación matricial) sobre las activaciones ya calculadas.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Precisión retenida | Licencia |
|---|---|---|---|---|---|
| wildguard-general-linear-probes (Qwen3-8B) | Sonda lineal | No aplica | 2.048 tokens (entrenamiento) | 0,865 | other |
| wildguard-general-linear-probes (Llama-3.1-8B-Instruct) | Sonda lineal | No aplica | 2.048 tokens (entrenamiento) | 0,868 | other |
| wildguard-general-linear-probes (Gemma-2-9b-it) | Sonda lineal | No aplica | 2.048 tokens (entrenamiento) | 0,863 | other |
| WildGuard (modelo clasificador de AllenAI) | Clasificador generativo | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks comparables de otros clasificadores de seguridad en la información proporcionada; la comparativa con WildGuard se incluye por afinidad de dominio, pero sin cifras verificables.

## Limitaciones y advertencias

- El entrenamiento excluye conversaciones de más de 2.048 tokens, por lo que el rendimiento en contextos largos no está validado.
- La precisión retenida ronda el 0,86, lo que implica una tasa de error no despreciable; no debe usarse como único mecanismo de seguridad.
- El repositorio usa `pickle` para serializar objetos de scikit-learn; solo debe cargarse desde fuentes de confianza por el riesgo de ejecución de código arbitrario.
- La licencia es "other" sin detalle en la model card; es necesario contactar al autor para aclarar las condiciones de uso comercial.
- No se especifican los idiomas soportados; el dataset WildGuardMix está mayoritariamente en inglés, por lo que el rendimiento en castellano no está garantizado.
- Las sondas están acopladas a una capa y a un formato de chat concretos de cada modelo base; no son portables a otros modelos sin reentrenamiento.
- No hay información sobre sesgos específicos ni sobre calibración de las probabilidades en dominios distintos al de entrenamiento.
- El repositorio tiene 0 descargas y 0 likes, lo que sugiere que no ha sido validado por la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/smallyanuchi/wildguard-general-linear-probes
- Dataset de entrenamiento: https://huggingface.co/datasets/allenai/wildguardmix
- Modelo base Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B
- Modelo base Llama-3.1-8B-Instruct: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Modelo base Gemma-2-9b-it: https://huggingface.co/google/gemma-2-9b-it
