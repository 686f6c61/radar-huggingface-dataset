# Professorminta/mande-ia.v4

## Resumen

Mande-IA v4 es un asistente conversacional para bambara (bamanankan), frances e ingles desarrollado por Professor Issa Minta (Minta Services, Mali). No se trata de un modelo entrenado, sino de una publicacion configurada por prompt: utiliza los pesos sin modificar de meta-llama/Llama-3.1-8B-Instruct junto con un prompt de sistema y unos parametros de generacion propios del proyecto. El objetivo es ofrecer respuestas basicas en bambara para usuarios sin conexion fiable a internet.

El modelo se distribuye principlamente como un Modelfile para Ollama (unos 5 GB en cuantizacion Q4_K_M), con un contexto configurado por defecto de 8192 tokens, inferior al maximo de 128K que soporta la arquitectura Llama 3.1, para caber en equipos con 8 GB de RAM. Su relevancia radica en ser una de las escasas propuestas de IA local orientada a una lengua africana de bajos recursos, acompanada de metodologia de evaluacion abierta y un dataset lexico de bambara.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Llama 3.1, pesos sin modificar) |
| Parametros totales | 8 mil millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens por defecto (`num_ctx 8192`); maximo arquitectonico de 128K |
| Tipos de cuantizacion | Q4_K_M en Ollama |
| Idiomas soportados | Bambil (bm), frances (fr), ingles (en) |
| Licencia | llama3.1 |
| Formato de pesos | Modelfile para Ollama (base `llama3.1:8b`); no se publican safetensors propios |

## Arquitectura y entrenamiento

Mande-IA v4 emplea la arquitectura Llama 3.1 de Meta con 8 mil millones de parametros, sin ningun ajuste fino ni entrenamiento adicional. Toda la diferenciacion respecto al modelo base reside en el Modelfile: un prompt de sistema que define la identidad de Mande-IA, la instruccion de responder en el idioma del mensaje, frases cortas, ensenanza paso a paso, planes numerados y evitar inventar nombres, cifras, precios o enlaces; y unos parametros de generacion con temperatura 0.5, `num_ctx 8192` y penalizacion de repeticion 1.1.

No se ha utilizado ningun conjunto de datos de entrenamiento, como el propio autor indica explicitamente. Existe un experimento v5 no publicado con un primer test de LoRA sobre Llama 3.2 3B que solo se lanzara si supera en evaluacion a v3. El contexto por defecto se limita a 8192 tokens para ajustarse a 8 GB de RAM, aunque puede ampliarse con `/set parameter num_ctx 16384` a costa de mayor memoria.

## Capacidades

- Generacion de texto conversacional en bambara, frances e ingles.
- Respuestas en el idioma del mensaje del usuario, por instruccion de prompt.
- Explicaciones didacticas paso a paso y planes numerados para informes.
- Prevencion explicita de alucinacion de nombres, precios y enlaces mediante prompt de sistema (sin garantia tecnica).
- Ejecucion completamente offline una vez descargado el modelo, con Ollama.
- No dispone de tool calling ni function calling documentado.
- No dispone de capacidades de vision, audio ni modo de razonamiento explicito.
- Capacidades agenticas no documentadas.

## Casos de uso

- Ayuda escolar y explicaciones para hablantes de bambara: el modelo responde en su lengua y en frances a preguntas cotidianas con contexto de 8192 tokens, adecuado para conversaciones multi-turno de complejidad moderada.
- Despliegue en entornos sin internet fiable: al correr en Ollama con Q4_K_M y 8 GB de RAM, funciona en ordenadores modestos en zonas donde la conectividad no esta garantizada.
- Formacion y demos sobre IA local: el proyecto incluye un curso de Minta Academy y un video de demostracion en modo avion, por lo que sirve para ensenar el despliegue offline de modelos abiertos.
- Traduccion y asistencia linguistica frances-bambara: las instrucciones de prompt favorecen respuestas claras y cortas utiles para consultas sencillas.
- Exploracion de IA para lenguas africanas: como proyecto de codigo abierto con metodologia de evaluacion publica, sirve de base para investigar el tratamiento del bambara con modelos abiertos.
- Generacion de planes y borradores estructurados: el prompt propone planes numerados para informes, lo que resulta aplicable a tareas de redaccion administrativa sencilla.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica de forma explicita que no hay evaluacion cuantitativa publicada: las respuestas en bambara solo han sido revisadas informalmente por un hablante nativo. La metodologia de evaluacion es publica en el repositorio de GitHub, con preguntas separadas de datos de entrenamiento y puntuacion de 0 a 2 por significado correcto, bambara natural y respeto, pero los resultados solo se anadiran tras la evaluacion de al menos dos hablantes independientes.

## Requisitos de hardware

- VRAM/RAM: minimo 8 GB de RAM, 16 GB recomendados, segun la model card; descarga de aproximadamente 5 GB.
- Cuantizacion: Q4_K_M, cuantizacion 4 bits de 8B parametros.
- GPU: no se especifican GPUs recomendadas; el modelo puede ejecutarse en CPU con Ollama y en GPUs de consumo con VRAM suficiente para la cuantizacion Q4_K_M.
- Despliegue: Ollama, mediante `ollama run professor-minta/mande-ia.v4`; el formato es un Modelfile sobre `llama3.1:8b`, por lo que el soporte fuera de Ollama depende de convertir a otros formatos de Llama 3.1.
- Latencia y throughput: no disponible; no se publican mediciones.
- Contexto ampliado: es posible con `num_ctx 16384`, a cambio de mayor consumo de memoria.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Estado |
|---|---|---|---|---|---|
| Mande-IA v4 | 8B | 8192 tokens (max 128K) | bm, fr, en | llama3.1 | Publicado |
| Mande-IA v3 | 3B (Llama 3.2) | 4096 tokens | bm, fr, en | llama3.1 | Publicado, unos 2 GB |
| Llama 3.1 8B Instruct | 8B | 128K | multilingue (sin bambara relevante) | llama3.1 | Modelo base de Meta |

No se han identificado en la informacion disponible otros modelos comparables en la misma categoria (IA local para bambara).

## Limitaciones y advertencias

- El bambara es limitado y puede contener errores: el modelo base recibio poca exposicion al bambara y no hay ajuste fino en esta lengua.
- La ortografia y el vocabulario del bambara varian entre regiones y hablantes.
- Modo offline: no conoce noticias, meteorologia ni precios actuales.
- Riesgo de alucinacion dentro que el prompt pide no inventar datos, no existe garantia tecnica; el autor advierte que puede equivocarse.
- No es adecuado para decisiones medicas, legales o financieras.
- Licencia llama3.1: el uso comercial esta sujeto a los terminos de la licencia de Meta para Llama 3.1, no es codigo abierto puro.
- No hay evaluacion cuantitativa publicada, por lo que no se puede medir su calidad frente al modelo base.
- Contexto real limitado por defecto a 8192 tokens, inferior al maximo de la arquitectura.

## Enlaces

- Hugging Face: https://huggingface.co/Professorminta/mande-ia.v4
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Ollama: https://ollama.com/professor-minta/mande-ia.v4
- Version anterior v3: https://huggingface.co/Professorminta/mande-ia.v3
- Space de demo v3: https://huggingface.co/spaces/Professorminta/mande-ia-chat
- Version en linea: https://ia.mintaservices.com
- Dataset lexico de bambara: https://huggingface.co/datasets/Professorminta/mande-ia-bambara-lexicon
- Codigo y evaluacion: https://github.com/Professor-minta/Mande-IA
- Directorio de evaluacion: https://github.com/Professor-minta/Mande-IA/tree/main/evaluation
- Cuaderno de entrenamiento v5: https://github.com/Professor-minta/Mande-IA/tree/main/entrainement
- Video de demostracion: https://www.youtube.com/watch?v=sOwDT0PDT3w
- Curso de Minta Academy: https://mintaservices.com/academy/08-ollama-mande-ia.html
- Colaboracion y datos: https://data.mintaservices.com
- Contacto: issa@mintaservices.com
