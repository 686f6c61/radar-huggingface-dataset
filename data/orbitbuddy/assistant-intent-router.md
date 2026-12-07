# orbitbuddy/assistant-intent-router

## Resumen

OrbitBuddy assistant-intent-router es un clasificador de texto de dominio muy restringido publicado por el usuario orbitbuddy en Hugging Face. Su funcion es asignar peticiones de usuario a intenciones de asistente que no ejecutan acciones (por ejemplo, "reminder"), como paso previo de enrutado en un asistente personal. No es un modelo neuronal ni un Transformer: se trata de un clasificador Naive Bayes multinomial sobre n-gramas de caracteres (2 a 4) entrenado con scikit-learn y serializado como JSON portable.

El modelo es extremadamente ligero: la inferencia requiere unicamente Python 3, sin red ni dependencias de terceros, y no es compatible con los pipelines automaticos de Transformers. Se distribuye con licencia Apache-2.0 y esta etiquetado para ingles. Su relevancia practica es limitada: la propia model card lo describe como un prototipo pequeno cuyas metricas no constituyen evidencia de generalizacion en el mundo real.

La evaluacion publicada reporta accuracy de 1.0 sobre 8 ejemplos de test retenidos del mismo dominio ilustrativo, dos por clase. Este dato debe interpretarse con cautela por el tamano minimo del conjunto de evaluacion y su origen sintetico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Naive Bayes multinomial sobre n-gramas de caracteres (2 a 4), entrenado con scikit-learn (alpha=0.5) |
| Parametros totales | no disponible (parametros serializados como JSON portable, no como checkpoint de red neuronal) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no aplica (no hay pesos en coma flotante de red neuronal) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | JSON portable (no safetensors, no GGUF) |

## Arquitectura y entrenamiento

La arquitectura es un clasificador Naive Bayes multinomial sobre n-gramas de caracteres de longitud 2 a 4, entrenado con scikit-learn y suavizado de Laplace con alpha=0.5. Los parametros ajustados se serializan como JSON portable en lugar de un checkpoint de Transformer, lo que permite ejecutar la inferencia con Python 3 estandar, sin red y sin dependencias de terceros. No es compatible con los pipelines automaticos de Transformers.

Los datos de entrenamiento provienen del dataset `orbitbuddy/assistant-intent-router-data`, compuesto por ejemplos de texto ilustrativos redactados por el autor (datos sinteticos, segun las etiquetas del repositorio). La model card no especifica el numero de tokens, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO; en un clasificador de este tipo esas tecnicas no resultan de aplicacion. No se documentan innovaciones tecnicas como decodificacion especulativa o atencion lineal.

## Capacidades

- Clasificacion de texto en intenciones de asistente no ejecutantes (por ejemplo, la etiqueta "reminder").
- Enrutado previo de peticiones en ingles dentro del dominio ilustrativo documentado.
- Inferencia en Python 3 puro, sin red ni dependencias de terceros.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No dispone de capacidades multilingues: solo ingles.
- No dispone de modo thinking, vision ni audio.
- No es compatible con pipelines automaticos de Transformers.

## Casos de uso

- Enrutado de intenciones en un prototipo de asistente personal: el clasificador asigna una peticion en ingles a una etiqueta como "reminder" antes de derivarla al manejador correspondiente; adecuado por su simplicidad y su ejecucion sin dependencias.
- Prueba de concepto de pipeline de clasificacion: sirve para validar el flujo de datos entre la captura de texto y el despacho de intenciones en un entorno de desarrollo.
- Entorno con restricciones de red y dependencias: al requerir solo Python 3 y no necesitar acceso a red, puede desplegarse en sistemas aislados para experimentos controlados.
- Docencia y ejemplos de clasificacion de texto: util como ejemplo minimo de Naive Bayes sobre n-gramas de caracteres con serializacion JSON.
- Comparacion de lineas base: puede actuar como referencia trivial frente a clasificadores neuronales en tareas de enrutado de intenciones del mismo dominio.
- Validacion de esquemas de etiquetado: permite comprobar rapidamente si un conjunto de intenciones propuesto es separable con un modelo simple antes de invertir en entrenamiento neuronal.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Accuracy (test retenido) | 1.0 |
| Ejemplos de test | 8 |
| Ejemplo de prediccion | reminder |

Los resultados proceden de ejemplos de test retenidos del mismo dominio ilustrativo, excluidos del entrenamiento, con dos ejemplos por clase. La model card advierte explicitamente que estas metricas no son evidencia de generalizacion en el mundo real. No se han publicado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo no usa GPU ni pesos en coma flotante de red neuronal.
- GPU recomendadas: no aplica; la inferencia se ejecuta en CPU con Python 3 estandar.
- Cabe en cualquier equipo con Python 3 instalado, incluidos equipos de consumo y sistemas embebidos.
- Opciones de despliegue: ejecucion directa con el modulo `inference` incluido en el repositorio; no es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles; al tratarse de un clasificador de n-gramas, la latencia esperada es muy baja, pero no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| orbitbuddy/assistant-intent-router | no disponible (JSON) | no disponible | Naive Bayes sobre n-gramas de caracteres | Apache-2.0 | Hugging Face |
| Clasificadores de intenciones basados en Transformers (p. ej. destilados de BERT) | millones de parametros | cientos de tokens | Transformer encoder | variable | Hugging Face |
| Clasificadores clasicos de texto (TF-IDF + regresion logistica) | no disponible | no disponible | Bolsa de palabras / n-gramas | variable | scikit-learn |

No se dispone de datos de rendimiento comparables en la informacion proporcionada para establecer una comparacion cuantitativa con alternativas.

## Limitaciones y advertencias

- Prototipo pequeno: la propia model card indica que las metricas no son evidencia de generalizacion en el mundo real.
- Evaluacion sobre solo 8 ejemplos de test, dos por clase, procedentes del mismo dominio ilustrativo.
- Entrenado con datos sinteticos redactados por el autor; puede no reflejar la distribucion de peticiones reales.
- Solo admite ingles; entradas fuera de los rangos y tematicas documentados pueden producir predicciones poco fiables.
- No debe usarse para decisiones consecuentes sin validacion independiente.
- No es compatible con pipelines automaticos de Transformers, lo que limita su integracion en stacks estandar.
- Riesgo de alucinacion no aplica en sentido generativo, pero si existe riesgo de clasificacion erronea fuera del dominio.
- Licencia Apache-2.0: permite uso comercial, pero sin garantias por parte del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/orbitbuddy/assistant-intent-router
- Dataset de entrenamiento: https://huggingface.co/datasets/orbitbuddy/assistant-intent-router-data
