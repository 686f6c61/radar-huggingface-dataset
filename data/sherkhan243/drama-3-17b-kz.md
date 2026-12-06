# Sherkhan243/Drama-3-17B-KZ

## Resumen

Drama-3-17B-KZ es un modelo de texto a voz (TTS) derivado de fishaudio/drama-3, adaptado por el usuario Sherkhan243 para cubrir kazajo, ruso e ingles con soporte explicito de code-switching entre los tres idiomas. Aunque el nombre comercial indica "17B", el recuento real de parametros en los pesos safetensors es de 15.753.876.608 (aproximadamente 15,75 mil millones), lo que sugiere que la cifra del nombre es un redondeo o una referencia al modelo base sin podar. La arquitectura combina un esquema MoE (mixture of experts) con tecnicas de pruning, segun los tags del repositorio, y se distribuye en formato safetensors con pesos en fp8 para inferencia con vllm-omni.

El modelo resuelve un nicho concreto: sintesis de voz multilingue para el mercado centroasiatico, donde el kazajo suele estar infrarrepresentado en los TTS comerciales. Al partir de drama-3, hereda la pila de fish_omni y las capacidades del modelo original, pero anade ajuste para los tres idiomas objetivo. Es relevante ahora porque la mayoria de TTS open source de gran tamano se centran en ingles, chino o las principales lenguas europeas, y las alternativas para kazajo suelen ser modelos pequenos con calidad limitada.

El acceso esta restringido (gated): es necesario aceptar la licencia fish-audio-community-license-v1.0 en Hugging Face antes de descargar los pesos. El repositorio ocupa 21,3 GB y no registra descargas ni likes en el momento de redactar esta ficha, lo que indica que es un artefacto muy reciente y practicamente sin validacion comunitaria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con pruning, basada en fish_omni (text-to-speech) |
| Parametros totales | 15.753.876.608 (~15,75B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp8 (pesos publicados); otras no disponibles |
| Idiomas soportados | kazajo (kk), ruso (ru), ingles (en) |
| Licencia | fish-audio-community-license-v1.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un TTS construido sobre fishaudio/drama-3, que emplea la pila fish_omni. Los tags indican una arquitectura MoE (mixture of experts) con pruning y kernels bsgemm-moe, lo que implica que solo un subconjunto de expertos se activa por token, reduciendo el coste computacional frente a un denso equivalente. Los pesos se publican en fp8, lo que abarata la inferencia y el almacenamiento, y el modelo esta preparado para vllm-omni como motor de servicio.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo etapas de RLHF o DPO. Tampoco se detalla el proceso de adaptacion al kazajo, ruso e ingles: no se especifica si se hizo fine-tuning completo, LoRA u otra tecnica, ni cuantos datos por idioma se usaron. La unica innovacion documentada es el soporte explicito de code-switching entre los tres idiomas, lo que sugiere un entrenamiento con utterances que mezclan lenguas, habitual en hablantes bilingues de Kazajistan.

## Capacidades

- Sintesis de voz (text-to-speech) en kazajo, ruso e ingles.
- Code-switching: generacion de audio que alterna los tres idiomas dentro de una misma frase o parrafo.
- Salida de audio natural orientada a lectura y locucion.
- Integracion con vllm-omni para servir el modelo en produccion.
- Pesos en fp8 para reducir huella de memoria.
- No se documentan capacidades de vision, audio de entrada, tool calling ni razonamiento multi-paso; es un modelo exclusivamente TTS.

## Casos de uso

- Locucion de noticias en kazajo: el modelo puede leer articulos completos en kazajo con pronunciacion nativa, cubriendo un idioma con pocas alternativas TTS de calidad.
- Atencion al cliente bilingue kazajo-ruso: en Kazajistan es comun que el cliente empiece en kazajo y cambie al ruso; el soporte de code-switching permite respuestas habladas que reflejan ese patron sin cortes.
- Audiolibros y contenido educativo: conversion de material didactico en ruso e ingles a audio para plataformas de e-learning, con una sola instancia del modelo.
- Doblaje de videos corporativos: generacion de pistas de voz en los tres idiomas para formacion interna de empresas con plantilla multilingue.
- Accesibilidad: lectura en voz alta de documentos y webs para usuarios con discapacidad visual en kazajo, donde los lectores de pantalla suelen carecer de voces de calidad.
- Asistentes de voz embebidos: despliegue con vllm-omni detras de un servicio de IVR que responda en el idioma del interlocutor, detectado por el texto de entrada.
- Prototipado de interfaces conversacionales: generacion rapida de muestras de voz para pruebas de UX en los tres idiomas antes de contratar voces comerciales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: con pesos fp8 de ~15,75B parametros, la carga ronda los 16 GB solo para pesos; sumando activaciones y cache de inferencia, se recomienda un minimo de 24 GB para ejecucion comoda.
- GPU recomendadas: A100 40GB, H100 80GB o L40S para produccion; en consumer, RTX 4090 (24 GB) o RTX 3090 (24 GB) como minimo.
- Cabe en GPU consumer de gama alta (24 GB) en fp8; en tarjetas de 16 GB no es viable sin cuantizacion adicional, que no esta documentada.
- Despliegue: vllm-omni es el motor indicado por los tags; no se confirma soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Licencia | Contexto | Disponibilidad |
|---|---|---|---|---|---|
| Drama-3-17B-KZ | ~15,75B | kk, ru, en | fish-audio-community-license-v1.0 | no disponible | gated |
| fishaudio/drama-3 (base) | no disponible | no disponible | fish-audio-community-license-v1.0 | no disponible | no disponible |
| Alternativas TTS open source para kazajo | no disponible | kk | variable | no disponible | no disponible |

No se dispone de datos de benchmarks ni de modelos comparables verificados en la informacion proporcionada; la comparativa con alternativas concretas queda pendiente de validacion.

## Limitaciones y advertencias

- Acceso restringido: requiere aceptar la licencia en Hugging Face; no es descarga libre.
- Licencia fish-audio-community-license-v1.0: conviene revisar las clausulas de uso comercial antes de integrarlo en un producto, ya que las licencias comunitarias de fish-audio suelen imponer restricciones.
- Sin validacion comunitaria: 0 descargas y 0 likes; no hay evidencia publica de calidad ni de estabilidad.
- Riesgo de alucinacion acustica: como todo TTS generativo, puede producir prosodia incorrecta, omisiones o artefactos en textos largos o con nombres propios.
- Cobertura limitada a tres idiomas; fuera de kk, ru y en el comportamiento no esta documentado.
- No se documentan sesgos de genero, acento o dialecto; el kazajo tiene variacion regional que el modelo podria no cubrir.
- El etiquetado "17B" no coincide con el recuento real de parametros (~15,75B), lo que puede inducir a error en el dimensionamiento de infraestructura.
- No hay informacion sobre contexto maximo, por lo que no se puede garantizar la sintesis de textos muy largos en una sola pasada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sherkhan243/Drama-3-17B-KZ
- Modelo base: https://huggingface.co/fishaudio/drama-3
- Licencia: fish-audio-community-license-v1.0 (referenciada en la model card del repositorio)
