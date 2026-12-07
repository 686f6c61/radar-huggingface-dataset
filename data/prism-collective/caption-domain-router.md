# prism-collective/caption-domain-router

## Resumen

Prism Collective: Visual caption domain router es un clasificador de texto muy ligero publicado por prism-collective que asigna descripciones textuales de imagenes (captions) a una categoria de dominio visual amplia, como por ejemplo "architecture". No es un transformer ni un checkpoint de aprendizaje profundo: se trata de un modelo de Naive Bayes multinomial sobre n-gramas de caracteres (de 2 a 4) entrenado con scikit-learn y serializado como JSON portable, lo que permite ejecutar la inferencia con Python 3 estandar y sin dependencias de terceros ni acceso a red.

El modelo resuelve un problema acotado de enrutamiento previo: dado un texto que describe una imagen, decidir a que dominio visual pertenece para poder dirigirlo despues a un pipeline de generacion de datos sinteticos o de etiquetado mas especializado. Su relevancia es practica y de prototipado: al ser extremadamente barato de desplegar, sirve como componente inicial en arquitecturas de enrutamiento o como ejemplo reproducible de clasificacion sin infraestructura de GPU.

Las cifras publicadas por el autor son deliberadamente modestas y deben interpretarse con cautela: la evaluacion reporta una exactitud de 1,0 sobre tan solo 8 ejemplos de test, un conjunto demasiado pequeno para inferir capacidad de generalizacion. El modelo solo declara soporte para ingles y su licencia es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Naive Bayes multinomial sobre n-gramas de caracteres (2 a 4), entrenado con scikit-learn (alpha=0,5) |
| Parametros totales | no disponible (parametros serializados como JSON portable, no es un checkpoint neuronal) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (clasificador de texto por n-gramas, sin ventana de contexto definida) |
| Tipos de cuantizacion | no aplica (parametros en JSON, sin pesos en coma flotante que cuantizar) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | JSON portable (no safetensors, no GGUF, no compatible con pipelines automaticos de Transformers) |

## Arquitectura y entrenamiento

El modelo es un clasificador Naive Bayes multinomial sobre n-gramas de caracteres de longitud 2 a 4, ajustado con scikit-learn y con suavizado alpha de 0,5. Los parametros ajustados se serializan como JSON portable en lugar de como checkpoint de transformer, por lo que la inferencia solo requiere Python 3, sin red ni dependencias de terceros, y no es compatible con los pipelines automaticos de Transformers. El repositorio del dataset de entrenamiento es prism-collective/caption-domain-router-data.

No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion detallada del dataset ni si se aplicaron tecnicas de RLHF o DPO (no aplicables a esta familia de modelos). La model card describe los ejemplos como textos ilustrativos escritos de forma independiente, con dos ejemplos por clase reservados para test, y advierte explicitamente de que el modelo es un prototipo pequeno cuyas metricas no constituyen evidencia de generalizacion en el mundo real. No se documentan innovaciones tecnicas como decodificacion especulativa o atencion lineal, ya que no proceden en este tipo de arquitectura.

## Capacidades

- Clasificacion de texto: asigna una descripcion de imagen a una categoria de dominio visual amplia (por ejemplo, "architecture").
- Etiquetado de captions: util para preetiquetar descripciones textuales de imagenes antes de un procesamiento posterior.
- Enrutamiento por dominio: puede actuar como primer eslabon de un pipeline que derive cada caption a un modelo o proceso especializado.
- Inferencia sin dependencias: ejecutable con Python 3 puro, sin red ni librerias de terceros.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible (es un clasificador, no un modelo generativo).
- Capacidades multilingues: solo ingles declarado.
- Capacidades especiales (modo thinking, vision, audio): no disponibles; el modelo no procesa imagenes, solo texto que las describe.

## Casos de uso

- Enrutamiento previo en pipelines de datos sinteticos: dado un caption generado o recopilado, clasificarlo por dominio visual para dirigirlo al generador o filtro adecuado; encaja por su coste practicamente nulo de inferencia.
- Etiquetado rapido de catalogos de imagenes: procesar descripciones textuales de assets y asignarles un dominio amplio como paso previo a una revision humana o a un modelo mas costoso.
- Prototipado de sistemas de clasificacion: servir de linea base reproducible en entornos con restricciones de dependencias, ya que solo necesita Python 3.
- Filtrado y organizacion de datasets: agrupar captions por tema para construir subconjuntos de entrenamiento o de evaluacion mas homogeneos.
- Componente educativo o de demostracion: ilustrar el flujo completo de entrenamiento y despliegue de un clasificador ligero serializado en JSON.
- Despliegue en entornos aislados: al no requerir red ni librerias externas, puede integrarse en sistemas con conectividad restringida o auditoria estricta de dependencias.
- Preetiquetado en anotacion asistida: sugerir un dominio al anotador humano para acelerar la revision, siempre con validacion posterior.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son los de la evaluacion del autor sobre un conjunto de test reservado del mismo dominio ilustrativo:

| Metrica | Valor |
|---|---|
| Exactitud (accuracy) | 1,0 |
| Ejemplos de test | 8 |
| Prediccion de ejemplo | architecture |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La exactitud de 1,0 sobre 8 ejemplos no debe interpretarse como rendimiento representativo.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo se ejecuta en CPU con Python 3 estandar y parametros en JSON.
- GPU recomendadas: ninguna; no requiere aceleracion por hardware.
- Compatibilidad con GPU de consumo: no aplica (no necesita GPU).
- Opciones de despliegue: ejecucion directa con el modulo de inferencia incluido en el repositorio; no es compatible con vLLM, llama.cpp, Ollama ni TGI, ni con pipelines automaticos de Transformers.
- Latencia y throughput estimados: no disponibles; al ser un clasificador de n-gramas, la latencia esperada es muy baja, pero no se aportan mediciones.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones de modelos comparables en la informacion proporcionada, por lo que la comparacion cuantitativa no esta disponible. A modo de contexto cualitativo:

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| prism-collective/caption-domain-router | Naive Bayes sobre n-gramas de caracteres | no disponible (JSON) | no disponible | Apache-2.0 | Hugging Face |
| Clasificadores de texto basados en transformers (familia generica) | Transformer encoder | no disponible | no disponible | variable | Hugging Face |
| Modelos de lenguaje generativos para etiquetado zero-shot | Transformer decoder | no disponible | no disponible | variable | Hugging Face |

No se han encontrado en la informacion disponible modelos comparables concretos con metricas publicadas para esta tarea de enrutamiento de dominios de captions.

## Limitaciones y advertencias

- La exactitud de 1,0 se calcula sobre solo 8 ejemplos de test; es una muestra demasiado pequena para inferir generalizacion.
- El autor advierte explicitamente de que se trata de un prototipo pequeno y de que las metricas no son evidencia de generalizacion en el mundo real.
- Entradas fuera de los rangos o tematicas documentados pueden producir predicciones poco fiables.
- Solo se declara soporte para ingles; los captions en otros idiomas pueden degradar el rendimiento.
- No debe usarse para decisiones consecuentes sin validacion independiente.
- Riesgo de sesgo derivado de un dataset de ejemplos ilustrativos escritos de forma independiente, cuya composicion no se detalla.
- Riesgo de alucinacion en el sentido de asignar una categoria incorrecta con alta confianza cuando el texto de entrada se aleja de los patrones vistos en entrenamiento.
- La licencia Apache-2.0 permite uso comercial, pero no se ofrece ninguna garantia sobre el rendimiento en produccion.
- No es compatible con pipelines automaticos de Transformers, lo que exige integrar el modulo de inferencia propio del repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/prism-collective/caption-domain-router
- Dataset de entrenamiento: https://huggingface.co/prism-collective/caption-domain-router-data
- No se han encontrado en la busqueda web papers, blogs, repositorios adicionales ni demos asociados a este modelo.
