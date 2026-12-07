# phronesis-lab/argument-role-router

## Resumen

Argument-role-router es un clasificador de texto a nivel de frase desarrollado por phronesis-lab que asigna a cada oracion un rol discursivo dentro de un argumento (por ejemplo, "claim"). A pesar de estar etiquetado en Hugging Face con el pipeline `text-classification`, no es un transformer: se trata de un modelo Naive Bayes multinomial sobre n-gramas de caracteres (2 a 4 gramos) entrenado con scikit-learn con suavizado alpha=0.5, cuyos parametros se serializan en JSON portable.

El modelo resuelve un problema acotado: identificar la funcion retorica de una frase en un texto argumentativo, no evaluar su veracidad ni detectar falacias. Su interes practico reside en que la inferencia requiere unicamente Python 3, sin red ni dependencias de terceros, lo que lo hace extremadamente ligero y facil de integrar en entornos restringidos.

Se trata de un prototipo de escala muy reducida, entrenado con datos sinteticos e ilustrativos del propio autor, y con una evaluacion minima (8 ejemplos de test). Es relevante como pieza didactica o como componente auxiliar en pipelines de analisis del discurso, pero no como solucion de produccion para decisiones de consecuencias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Naive Bayes multinomial sobre n-gramas de caracteres (2-4 gramos) |
| Parametros totales | no disponible (pesos serializados en JSON portable) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no aplica (parametros en JSON, sin pesos neuronales) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | JSON portable (no safetensors, no GGUF) |

## Arquitectura y entrenamiento

El modelo es un clasificador Naive Bayes multinomial implementado con scikit-learn, con suavizado alpha=0.5, que opera sobre n-gramas de caracteres de longitud 2 a 4. Los parametros ajustados durante el entrenamiento se serializan como JSON portable en lugar de un checkpoint de transformer, lo que explica que la inferencia solo necesite Python 3 y ninguna dependencia de terceros ni acceso a red. No es compatible con los pipelines automaticos de Transformers.

El entrenamiento se realizo sobre el dataset `phronesis-lab/argument-role-router-data`, compuesto por ejemplos de texto ilustrativos redactados de forma independiente por el autor, con dos ejemplos por clase reservados para test. No se documenta el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO, ya que no aplica a esta familia de modelos.

## Capacidades

- Clasificacion de texto a nivel de frase para asignar roles discursivos (por ejemplo, "claim").
- Identificacion de la funcion retorica de una oracion dentro de un argumento.
- Inferencia sin dependencias: solo Python 3, sin red ni librerias de terceros.
- Ejecucion en entornos muy restringidos gracias al formato JSON portable.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No dispone de modo thinking, vision ni audio.
- Capacidad multilingue limitada al ingles.
- No es un detector de veracidad ni de falacias.

## Casos de uso

- Etiquetado auxiliar de discurso en corpus academicos: el modelo puede pre-etiquetar frases como "claim" en textos en ingles para acelerar la anotacion manual en estudios de analisis del discurso, dado su bajo coste de ejecucion.
- Componente de preprocesado en pipelines de NLP: al no requerir dependencias, puede insertarse como paso previo en un pipeline mayor que analice estructura argumentativa antes de pasar a modelos mas pesados.
- Docencia y prototipado de clasificadores: sirve como ejemplo minimo y reproducible de un clasificador Naive Bayes con serializacion JSON para cursos de NLP o experimentos iniciales.
- Despliegue en entornos aislados o air-gapped: su inferencia sin red ni terceros permite usarlo en sistemas con restricciones de conectividad o de instalacion de paquetes.
- Filtrado rapido de oraciones candidatas: puede marcar frases con rol de "claim" en grandes volumenes de texto en ingles con un coste computacional minimo, para su posterior revision.
- Pruebas de integracion y CI: al ser un artefacto JSON pequeno y determinista, resulta util como fixture en tests de pipelines de clasificacion.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Accuracy (held-out) | 0.875 |
| Ejemplos de test | 8 |
| Prediccion de ejemplo | claim |

Los datos proceden de ejemplos de test del mismo dominio ilustrativo, excluidos del entrenamiento. Con solo 8 ejemplos, la metrica no constituye evidencia de generalizacion en el mundo real, tal como advierte el propio autor.

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo no usa GPU, se ejecuta en CPU.
- GPU recomendadas: ninguna; no requiere acelerador.
- Cabe en cualquier consumer GPU y en cualquier CPU convencional.
- Opciones de despliegue: importacion directa del modulo `inference` en Python 3; no es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; al ser un Naive Bayes sobre n-gramas de caracteres, la latencia esperada es de orden de microsegundos a milisegundos por frase, aunque no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| phronesis-lab/argument-role-router | no disponible (JSON) | no disponible | accuracy 0.875 en 8 ejemplos | Apache-2.0 | Hugging Face |
| Clasificadores de discurso basados en transformers (p. ej. BERT fine-tuned) | cientos de millones | 512 tokens tipico | no disponible | variable | Hugging Face |
| Modelos de analisis de argumentacion tipo IBM ArgMining | no disponible | no disponible | no disponible | variable | repositorios academicos |

No se dispone de comparaciones directas publicadas con alternativas de la misma tarea en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado con datos sinteticos e ilustrativos del propio autor; los resultados no evidencian generalizacion real.
- Evaluacion con solo 8 ejemplos de test, lo que hace la metrica de accuracy estadisticamente fragil.
- Solo soporta ingles.
- No detecta veracidad ni falacias; unicamente asigna roles discursivos a nivel de frase.
- Entradas fuera de los rangos o tematicas documentadas pueden producir predicciones poco fiables.
- No debe usarse para decisiones de consecuencias sin validacion independiente.
- No es compatible con pipelines automaticos de Transformers.
- Licencia Apache-2.0 permite uso comercial, pero las limitaciones tecnicas desaconsejan su uso en produccion sin evaluacion previa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/phronesis-lab/argument-role-router
- Dataset de entrenamiento: https://huggingface.co/datasets/phronesis-lab/argument-role-router-data
