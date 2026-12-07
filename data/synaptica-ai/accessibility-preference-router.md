# synaptica-ai/accessibility-preference-router

## Resumen

Synaptica accessibility-preference-router es un clasificador de texto extremadamente ligero publicado por synaptica-ai. Su funcion es enrutar peticiones en las que el usuario declara explicitamente una preferencia de accesibilidad en la interfaz (por ejemplo, aumentar el contraste o el tamano de fuente), devolviendo una etiqueta de categoria como `visual`. No es un modelo neuronal: se trata de un clasificador Naive Bayes multinomial sobre n-gramas de caracteres (2 a 4 gramos) entrenado con scikit-learn y serializado como JSON portable.

El modelo resuelve un problema acotado de clasificacion de intenciones dentro del dominio de accesibilidad, no de diagnostico medico. Su relevancia practica esta en que la inferencia solo requiere Python 3, sin red ni dependencias de terceros, lo que lo hace desplegable en entornos muy restringidos o embebidos. No es compatible con los pipelines automaticos de Transformers.

Se publica bajo licencia Apache-2.0, unicamente en ingles, y con un caracter claramente prototipico: la evaluacion reportada se basa en 8 ejemplos de test retenidos del mismo dominio ilustrativo, por lo que sus metricas no constituyen evidencia de generalizacion en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Naive Bayes multinomial sobre n-gramas de caracteres (2-4 gramos), entrenado con scikit-learn (alpha=0.5) |
| Parametros totales | no disponible (pesos serializados como JSON portable, no es un checkpoint Transformer) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (clasificador de texto, sin ventana de contexto definida) |
| Tipos de cuantizacion | no aplica (parametros en JSON, sin cuantizacion) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | JSON portable (no safetensors, no GGUF) |

## Arquitectura y entrenamiento

La arquitectura es un clasificador Naive Bayes multinomial sobre n-gramas de caracteres de longitud 2 a 4, entrenado con scikit-learn con suavizado alpha=0.5. Los parametros ajustados se serializan como JSON portable, de modo que la inferencia se ejecuta con Python 3 estandar sin dependencias de terceros ni acceso a red. No se trata de un Transformer y no es compatible con los pipelines automaticos de Transformers.

El conjunto de entrenamiento es `synaptica-ai/accessibility-preference-router-data`, compuesto por ejemplos de texto ilustrativos redactados de forma independiente por el autor, con dos ejemplos por clase reservados para test. No se documenta el numero total de tokens, la composicion del dataset ni procesos de RLHF o DPO. La innovacion tecnica, mas que arquitectonica, es la portabilidad: un artefacto JSON sin dependencias que puede ejecutarse en cualquier interprete de Python 3.

## Capacidades

- Clasificacion de texto para enrutar peticiones de preferencia de accesibilidad declaradas explicitamente.
- Prediccion de etiquetas de categoria (por ejemplo, `visual`) a partir de una cadena de texto.
- Inferencia sin red ni dependencias de terceros, solo con Python 3.
- Ejecucion en entornos restringidos o embebidos gracias al formato JSON portable.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No dispone de capacidades multilingues: unicamente ingles.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Enrutamiento de peticiones de accesibilidad en un formulario o chat: el modelo clasifica frases como "increase text contrast and font size" y dirige la solicitud al modulo de preferencias visuales correspondiente, gracias a su clasificacion por n-gramas de caracteres.
- Preprocesado en asistentes de soporte: como primera etapa ligera que etiqueta la intencion de accesibilidad antes de invocar un modelo mayor, reduciendo coste y latencia en el camino critico.
- Despliegue en entornos sin red: al requerir solo Python 3 y un JSON, puede integrarse en dispositivos o sistemas aislados donde no es posible instalar frameworks de deep learning.
- Prototipado rapido de flujos de accesibilidad: permite validar el diseno de categorias y el enrutamiento antes de invertir en un modelo neuronal.
- Filtrado previo en pipelines de datos: clasificar y separar menciones de preferencias de interfaz en corpus de texto en ingles para su posterior analisis.
- Educacion y demos: ejemplo didactico de clasificacion de texto con Naive Bayes y serializacion portable para ensenar el ciclo completo de un clasificador ligero.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Accuracy (test retenido) | 1.0 |
| Ejemplos de test | 8 |
| Prediccion de ejemplo | visual |

Los resultados proceden de 8 ejemplos retenidos del mismo dominio ilustrativo, excluidos del entrenamiento. El propio autor advierte que estas metricas no son evidencia de generalizacion en el mundo real. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo se ejecuta en CPU con Python 3 estandar.
- GPU recomendadas: no aplica; no requiere GPU.
- Cabe en cualquier consumer GPU y en practicamente cualquier CPU, dado que los pesos son un JSON portable de un clasificador Naive Bayes.
- Opciones de despliegue: ejecucion directa con Python 3 mediante el modulo `inference` incluido (clase `Model`, metodo `predict`); no es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles de forma documentada; por la naturaleza del clasificador cabe esperar latencia muy baja en CPU, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| synaptica-ai/accessibility-preference-router | Naive Bayes sobre n-gramas de caracteres | no disponible (JSON) | no aplica | apache-2.0 | Hugging Face |
| Clasificadores de intenciones basados en Transformers (p. ej. DistilBERT fine-tuned) | Transformer encoder | ~66 M (DistilBERT base) | ~512 tokens | variable | Hugging Face |
| Clasificadores lineales tipo TF-IDF + regresion logistica | Modelo lineal | no disponible | no aplica | variable | scikit-learn |

No se dispone de datos de rendimiento comparables publicados para este modelo frente a las alternativas citadas; la comparacion se limita a tipo de arquitectura, licencia y disponibilidad.

## Limitaciones y advertencias

- Modelo prototipico: la evaluacion se basa en 8 ejemplos de test del mismo dominio ilustrativo, sin evidencia de generalizacion real.
- Entrenado con ejemplos de texto redactados de forma independiente por el autor, lo que limita la diversidad y representatividad del dataset.
- Entradas fuera de los rangos o tematicas documentadas pueden producir predicciones poco fiables.
- Solo admite ingles; no hay soporte multilingue.
- No debe usarse para decisiones consecuenciales sin validacion independiente, segun advierte el propio autor.
- Disenado para clasificar preferencias de interfaz declaradas explicitamente, nunca diagnosticos medicos.
- No es compatible con pipelines automaticos de Transformers, lo que limita su integracion en stacks estandar de deep learning.
- No se documentan sesgos conocidos ni tasas de alucinacion; al ser un clasificador, el riesgo principal es la clasificacion erronea, no la generacion de texto.
- Licencia Apache-2.0: permite uso comercial, pero sin garantias y con la advertencia de validacion independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/synaptica-ai/accessibility-preference-router
- Dataset de entrenamiento: https://huggingface.co/datasets/synaptica-ai/accessibility-preference-router-data
- No se han encontrado en la busqueda web papers, blogs, repositorios adicionales ni demos asociados al modelo.
