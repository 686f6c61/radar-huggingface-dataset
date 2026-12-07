# stacklift/worker-capacity-screen

## Resumen

Stacklift worker-capacity-screen es un clasificador tabular ligero publicado por el usuario stacklift en Hugging Face. A pesar de su identificador y de aparecer catalogado con la etiqueta `tabular-classification`, no es un modelo de lenguaje ni un transformer: se trata de un arbol de decision supervisado ajustado sobre 640 ejemplos sinteticos generados con semilla fija 1729. Su funcion es clasificar cargas simuladas de un servicio de inferencia (tasa de llegada de peticiones, numero de workers, throughput por worker y uso de memoria) en una etiqueta de capacidad, como `scale_or_review`.

El modelo resuelve un problema acotado de triaje operativo: dado un conjunto de metricas de carga, decidir si la infraestructura necesita escalado o revision. Es relevante unicamente como prototipo educativo o como pieza de demostracion de pipelines de datos sinteticos, no como componente de produccion. Los parametros ajustados se serializan como JSON portable y la inferencia solo requiere Python 3, sin red ni dependencias de terceros.

El proyecto incluye un dataset de entrenamiento asociado (`stacklift/worker-capacity-screen-data`) y declara una evaluacion sobre 160 ejemplos de test retenidos con una precision de 0,84375. No dispone de descargas ni interacciones en el momento de la consulta y su fecha de creacion es el 7 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Arbol de decision supervisado (no transformer) |
| Parametros totales | no disponible (parametros serializados como JSON portable) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada tabular de 5 campos) |
| Tipos de cuantizacion | no aplica |
| Idiomas soportados | en |
| Licencia | Apache-2.0 |
| Formato de pesos | JSON portable (no safetensors, no GGUF) |

## Arquitectura y entrenamiento

La arquitectura es un arbol de decision clasico de aprendizaje supervisado, ajustado sobre 640 ejemplos generados mediante muestreo aleatorio con semilla fija 1729. Las variables de entrada documentadas son `requests_per_second`, `worker_count`, `requests_per_worker_second`, `memory_used_gb` y `memory_limit_gb`; la salida es una etiqueta categorica de capacidad, con `scale_or_review` como ejemplo. Los datos proceden de reglas de dominio simplificadas y de rangos de entrada muestreados, no de mediciones reales de ningun sistema en produccion.

No hay informacion sobre el numero de tokens de entrenamiento (no aplica), composicion del dataset mas alla de su origen sintetico, ni sobre tecnicas de RLHF, DPO o decodificacion especulativa. La innovacion tecnica destacable es la portabilidad: los parametros del arbol se serializan en JSON y la inferencia se ejecuta con Python 3 estandar, sin red ni dependencias de terceros, lo que permite desplegarlo en entornos restringidos. El autor advierte explicitamente que no es compatible con los pipelines automaticos de Transformers.

## Capacidades

- Clasificacion tabular binaria o multiclase de cargas de servicio de inferencia a partir de cinco metricas numericas.
- Prediccion determinista: dada la misma entrada, el arbol produce siempre la misma etiqueta.
- Ejecucion sin dependencias: solo requiere Python 3, sin red ni librerias de terceros.
- Integracion sencilla en scripts de revision de capacidad mediante la clase `Model` del modulo `inference`.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues: el dominio esta documentado en ingles.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Triaje de capacidad en un panel interno: dado un conjunto de metricas de carga simuladas, el modelo emite una etiqueta `scale_or_review` que un operador humano usa como primer filtro antes de revisar el sistema real.
- Prototipo de pipeline de datos sinteticos: sirve para demostrar el flujo completo de generacion de dataset, entrenamiento de arbol y serializacion a JSON en un entorno de investigacion.
- Pruebas de integracion en CI: al no requerir dependencias, se puede ejecutar como paso de validacion en un pipeline que compruebe que las predicciones sobre un conjunto de entradas fijas se mantienen estables.
- Material docente: ejemplo minimo de clasificacion supervisada con semilla reproducible para cursos de machine learning aplicado.
- Simulacion de reglas de escalado: permite comparar heuristicas de capacidad frente a un arbol entrenado sobre reglas de dominio simplificadas.
- Entorno aislado sin red: su despliegue en sistemas air-gapped es viable por la ausencia de dependencias externas.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Accuracy (test retenido) | 0,84375 |
| Ejemplos de test | 160 |
| Ejemplos de entrenamiento | 640 |
| Prediccion de ejemplo | scale_or_review |

No se han publicado resultados de benchmarks en la informacion disponible mas alla de la evaluacion interna del autor sobre datos sinteticos del mismo dominio ilustrativo. No hay comparacion con MMLU, HumanEval, GSM8K ni otras suites estandar, que no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo no usa GPU.
- GPU recomendadas: ninguna; la inferencia es en CPU con Python 3.
- Cabe en cualquier maquina con interprete de Python 3, incluidos entornos embebidos y contenedores minimos.
- Opciones de despliegue: ejecucion directa del modulo `inference`; no es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; al ser un arbol de decision serializado en JSON, la latencia por prediccion es del orden de microsegundos a milisegundos, aunque el autor no publica mediciones.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| stacklift/worker-capacity-screen | Arbol de decision tabular | no disponible (JSON) | no aplica | Apache-2.0 | Hugging Face |
| Alternativas de clasificacion tabular (scikit-learn, XGBoost) | Arboles y ensembles | configurables por el usuario | no aplica | BSD/MIT segun libreria | Amplia |
| Modelos de lenguaje para clasificacion | Transformer | miles de millones | miles de tokens | variable | Hugging Face |

No se dispone de una comparativa directa con modelos publicados equivalentes en la informacion proporcionada. Frente a librerias genericas de clasificacion tabular como scikit-learn o XGBoost, este modelo ofrece portabilidad sin dependencias pero carece de flexibilidad y de validacion sobre datos reales.

## Limitaciones y advertencias

- Los datos de entrenamiento son sinteticos y provienen de muestreo aleatorio con semilla y de reglas de dominio simplificadas, no de mediciones reales.
- El autor advierte que las metricas no son evidencia de generalizacion en el mundo real.
- Entradas fuera de los rangos documentados o de tematicas distintas pueden producir predicciones poco fiables.
- No debe usarse para decisiones consecuenciales sin validacion independiente.
- Sesgos conocidos: no documentados; al ser datos sinteticos, los sesgos reflejan las reglas de generacion, no poblaciones reales.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero el modelo puede emitir etiquetas incorrectas fuera de distribucion.
- Limitacion de idioma: documentado solo en ingles.
- Licencia Apache-2.0: permite uso comercial y modificacion con atribucion, pero el autor desaconseja explicitamente el uso en produccion sin validacion.
- No es compatible con pipelines automaticos de Transformers, lo que limita su integracion en stacks estandar de Hugging Face.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/stacklift/worker-capacity-screen
- Dataset de entrenamiento: https://huggingface.co/datasets/stacklift/worker-capacity-screen-data
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion disponible.
