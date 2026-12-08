# richardyoung/Mistral-Small-Instruct-2409-SOM-heretic-GGUF

## Resumen

Mistral-Small-Instruct-2409-SOM-heretic-GGUF es una cuantizacion en formato GGUF de un derivado del modelo Mistral-Small-Instruct-2409 (22B parametros) al que se le han aplicado tecnicas de "abliteracion" o "heretizacion" para eliminar los mecanismos de rechazo y censura del modelo original. El autor de la publicacion es richardyoung, que parte de su propio modelo intermedio Mistral-Small-Instruct-2409-SOM-heretic, a su vez derivado del Mistral Small Instruct 2409 de Mistral AI.

El modelo conserva la arquitectura transformer densa y el contexto de 32K tokens del Mistral Small original, pero presenta pesos modificados para reducir las negativas a responder ante ciertas categorias de prompts. La version publicada en este repositorio esta pensada para ejecucion local mediante llama.cpp y Ollama, con cuantizaciones generadas a partir de una matriz de importancia (imatrix).

Es relevante para investigadores interesados en estudiar el comportamiento de modelos "uncensored" y en analizar el efecto de las tecnicas de abliteracion sobre las capacidades del modelo base. El acceso esta restringido (gated) y requiere aceptar condiciones en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Mistral Small Instruct 2409) |
| Parametros totales | 22.247.282.688 (22,2B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Mistral Small 2409 soporta 32K tokens) |
| Tipos de cuantizacion | GGUF con cuantizaciones generadas mediante imatrix (variantes concretas no detalladas en la informacion) |
| Idiomas soportados | Ingles (segun la model card); el modelo base es multilingue |
| Licencia | mrl (Mistral Research License), etiquetada como "other" |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer densa de Mistral Small Instruct 2409, con 22,2 mil millones de parametros. Sobre esa base, el autor aplico un proceso de "hereticacion" (abliteracion) que modifica selectivamente las direcciones de activacion asociadas a los comportamientos de rechazo, eliminando o atenuando la tendencia del modelo a declinar peticiones. El modelo intermedio se denomina Mistral-Small-Instruct-2409-SOM-heretic.

La publicacion GGUF se genero con llama.cpp empleando una matriz de importancia (imatrix) para mejorar la calidad de las cuantizaciones de baja precision. No se dispone de informacion detallada sobre el numero de tokens de entrenamiento adicional, la composicion del dataset de abliteracion ni si se aplicaron fases de RLHF o DPO posteriores a la modificacion.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles.
- Razonamiento general y respuesta a instrucciones heredadas del Mistral Small Instruct 2409.
- Generacion de codigo y matematicas (capacidades del modelo base, no verificadas tras la abliteracion).
- Comportamiento "uncensored": menor tasa de rechazos ante prompts que el modelo original declinaria.
- Ejecucion local mediante llama.cpp y Ollama gracias al formato GGUF.
- Compatibilidad con endpoints (tag endpoints_compatible).
- Capacidades multilingues del modelo base potencialmente degradadas; la model card solo declara ingles.
- No se documenta soporte explicito de tool calling, agentes o vision en la informacion disponible.

## Casos de uso

- Investigacion sobre abliteracion: analizar como la modificacion de direcciones de activacion afecta a la tasa de rechazos y a la calidad general del modelo, comparando con el Mistral Small original.
- Evaluacion de seguridad de modelos: estudiar el comportamiento de variantes "uncensored" en entornos controlados de red teaming y auditoria de alineamiento.
- Despliegue local en estaciones de trabajo: las cuantizaciones GGUF permiten ejecutar un modelo de 22B en hardware de consumo con suficiente VRAM o RAM, usando llama.cpp u Ollama.
- Generacion de texto creativo sin restricciones: escritura de ficcion, guiones o contenido narrativo donde el modelo original podria declinar ciertos temas.
- Experimentacion con cuantizaciones imatrix: comparar la calidad de distintas cuantizaciones GGUF generadas con matriz de importancia frente a cuantizaciones estandar.
- Prototipado de pipelines de inferencia local: integrar el modelo en flujos de trabajo que requieren un LLM de ~22B ejecutado en infraestructura propia sin dependencia de APIs externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; para un modelo de 22,2B en GGUF, las cuantizaciones de 4 bits requieren del orden de 13-14 GB, las de 5 bits unos 16 GB y las de 8 bits en torno a 24 GB (estimaciones orientativas, no confirmadas en la informacion).
- GPU recomendadas: no especificadas en la model card; por tamano, una RTX 3090 o RTX 4090 (24 GB) puede alojar cuantizaciones de 4-5 bits; A100 o H100 para precisiones mayores.
- Cabe en GPU de consumo: previsiblemente si, en cuantizaciones de 4-5 bits con GPUs de 24 GB; en GPUs de 12-16 GB requeriria offloading parcial a CPU.
- Opciones de despliegue: llama.cpp, Ollama (etiquetados en el repositorio); vLLM y TGI no se mencionan para este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Mistral-Small-Instruct-2409-SOM-heretic-GGUF | 22,2B | No disponible (base 32K) | mrl | GGUF | Variante abliterada, acceso restringido |
| Mistral-Small-Instruct-2409 (original) | 22,2B | 32K | MRL | safetensors, GGUF | Modelo oficial con alineamiento completo |
| Mistral-Small-Instruct-2409-SOM-heretic | 22,2B | No disponible | mrl | safetensors | Modelo intermedio del mismo autor, sin cuantizar |

## Limitaciones y advertencias

- La abliteracion puede degradar capacidades del modelo base (razonamiento, codigo, multilingue) y aumentar la tasa de respuestas incorrectas o incoherentes.
- Riesgo elevado de generar contenido danino, ofensivo o inexacto al haberse reducido los mecanismos de rechazo.
- Mayor riesgo de alucinacion no cuantificado tras la modificacion de pesos.
- La model card solo declara soporte de ingles; el rendimiento multilingue no esta verificado.
- Licencia MRL (Mistral Research License): restricciones para uso comercial; revisar los terminos antes de cualquier despliegue en produccion.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face.
- No apta para produccion sin evaluacion de seguridad previa; uso recomendado en investigacion controlada.
- No se documentan garantias de calidad de las cuantizaciones ni resultados de evaluacion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/richardyoung/Mistral-Small-Instruct-2409-SOM-heretic-GGUF
- Modelo base intermedio: https://huggingface.co/richardyoung/Mistral-Small-Instruct-2409-SOM-heretic
- Modelo original de Mistral AI: https://huggingface.co/mistralai/Mistral-Small-Instruct-2409
