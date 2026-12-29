# obadx/muaalem-fastconformer-base-v1

## Resumen

muaalem-fastconformer-base-v1 es un modelo de la familia Muaalem desarrollado por el usuario obadx en Hugging Face, orientado al analisis de recitacion del Coran (tajwid) sobre audio en arabe. Se trata de un fastconformer con cache aware y soporte de streaming, con 110.179.670 parametros (unos 110 millones) y pesos en safetensors, exportado tambien a LiteRT/TFLite para ejecucion en dispositivo.

El modelo resuelve una tarea concreta: detectar y clasificar fenomenos de la recitacion coranica (ghonna, hams o jahr, istitala, itbaq, qalqla, safeer, shidda o rakhawa, tafashie, tafkheem o taqeeq, tikraar, fonemas y silencios) a partir de audio, con metricas por fenomeno medidas en error de fonema (PER). Su relevancia actual radica en que permite validacion automatica de recitacion en tiempo real y en navegador, sin enviar audio a servidores, gracias a la exportacion int8 streaming en LiteRT.

La model card esta generada automaticamente por el Trainer y contiene secciones sin completar ("More information needed"), por lo que buena parte de los datos de entrenamiento y uso previsto no esta documentada por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | fastconformer-cache-aware |
| Parametros totales | 110.179.670 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (exportacion LiteRT streaming); no se documentan otras |
| Idiomas soportados | no disponible (etiquetas: arabe, quran) |
| Licencia | qml-1.1 (license: other) |
| Formato de pesos | safetensors; exportacion LiteRT/TFLite |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura fastconformer con cache aware, disenada para inferencia en streaming: mantiene estado de cache entre fragmentos de audio, lo que permite procesar flujos continuos sin recalcular todo el contexto. Los tags del repositorio incluyen streaming, litert y quran, y el modelo se genero con el Trainer de transformers, lo que confirma un ajuste fino supervisado sobre una base fastconformer (la model card deja vacio el campo del modelo base).

El autor no documenta el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO. Los hiperparametros registrados son: learning rate 0.0001, train batch size 4, eval batch size 32, semilla 10, optimizador AdamW con betas (0.9, 0.999) y epsilon 1e-08, scheduler coseno y 15 epocas. En la tabla de entrenamiento se observa un paso de 72.675 pasos por media epoca y la evolucion de la loss de validacion desde 0.6909 en la epoca 0.5 hasta valores alrededor de 0.33 hacia las epocas 6 a 7, con metricas PER por fenomeno que se estabilizan en valores altos (cercanos a 1.0) en la mayoria de categorias.

## Capacidades

- Analisis de audio de recitacion coranica en arabe: clasificacion de fenomenos de tajwid por segmento.
- Metricas por fenomeno: ghonna, hams o jahr, istitala, itbaq, qalqla, safeer, shidda o rakhawa, tafashie, tafkheem o taqeeq, tikraar, fonemas y silencios.
- Inferencia en streaming con cache aware sobre audio continuo.
- Ejecucion en dispositivo mediante exportacion int8 en LiteRT/TFLite, sin subida de audio a servidor.
- Integracion con el paquete quran-transcript 0.12.0 en el demo en navegador.
- No se documentan capacidades de generacion de texto, tool calling, agentes, vision ni audio generativo.
- Capacidades multilingues no disponibles: solo se etiqueta arabe y quran.

## Casos de uso

- Aplicacion web de correccion de recitacion: el modelo procesa audio en streaming en el navegador mediante LiteRT int8 con quran-transcript 0.12.0, de modo que el usuario recibe avisos sobre errores de tajwid sin que su audio salga del dispositivo.
- Evaluacion automatica en academias de memorizacion: un sistema puede medir el PER por fenomeno (qalqla, ghonna, tafkheem) y generar informes objetivos de progreso por alumno y por lectura.
- Aplicacion movil de practica personal: al exportarse a LiteRT, puede embeberse en apps de telefono para retroalimentacion inmediata durante la recitacion, con baja dependencia de red.
- Investigacion en procesamiento de audio arabe: el modelo sirve como linea base cuantitativa con metricas PER por fenomeno para comparar tecnicas de reconocimiento y analisis de tajwid.
- Control de calidad en corpus de audio coranico: uso como filtro para detectar segmentos con silencios anormales o fenomenos mal pronunciados antes de incluir grabaciones en un dataset.
- Plataformas de formacion con privacidad reforzada: al ejecutarse en cliente, encaja en entornos donde no se permite transmitir audio de usuarios por requisitos de privacidad o normativos.
- Demostraciones interactivas en GitHub Pages o Hugging Face Spaces: el propio autor publica demos que ejecutan el modelo int8 en el navegador, utiles para validar la exportacion en nuevos dispositivos.

## Benchmarks y rendimiento

El model-index oficial esta vacio (`results: []`), por lo que no hay benchmarks en el sentido habitual (MMLU, HumanEval, etc.). La model card si reporta metricas de evaluacion en el conjunto de validacion:

| Metrica | Valor |
|---|---|
| Average Per | 0.8430 |
| Loss | 0.3115 |
| Per Ghonna | 0.8932 |
| Per Hams Or Jahr | 0.9602 |
| Per Istitala | 0.8115 |
| Per Itbaq | 1.0 |
| Per Phonemes | 0.0693 |
| Per Qalqla | 0.9862 |
| Per Safeer | 0.9972 |
| Per Shidda Or Rakhawa | 0.9966 |
| Per Tafashie | 0.6659 |
| Per Tafkheem Or Taqeeq | 0.9323 |
| Per Tikraar | 0.9607 |
| Silence Per | 0.0004 |

No se publican comparaciones con modelos similares en la informacion disponible.

## Requisitos de hardware

- Inferencia en GPU: con 110 millones de parametros, el modelo en precision completa ocupa alrededor de 440 MB de pesos; en fp16 unos 220 MB y en int8 unos 110 MB, mas overhead de activaciones y cache.
- Cabe en GPUs de consumo: cualquier GPU consumer moderna con 4 GB o mas de VRAM puede ejecutarlo en fp16 o int8; en CPU tambien es viable.
- Ejecucion en dispositivo: la exportacion LiteRT int8 streaming esta pensada para navegador y movil, segun el demo del autor.
- Opciones de despliegue: transformers (libreria declarada), LiteRT/TFLite para on-device, y en general exportaciones derivadas del formato safetensors. No se documentan configuraciones especificas para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma tarea (analisis de tajwid coranico con fastconformer) ni datos de rendimiento de alternativas.

## Limitaciones y advertencias

- La model card esta generada automaticamente y las secciones de descripcion, usos previstos, limitaciones y datos de entrenamiento no estan completadas por el autor.
- No se documenta el dataset de entrenamiento, su composicion ni su tamano, lo que impide evaluar sesgos o cobertura de recitadores y dialectos.
- Al estar especializado en recitacion coranica en arabe, su comportamiento fuera de ese dominio no esta garantizado.
- Riesgo de errores en fenomenos con PER alto (mayor error): Per Phonemes (0.0693), Per Tafashie (0.6659) y Per Istitala (0.8115) son las metricas mas bajas reportadas.
- La licencia es qml-1.1 (etiquetada como "other" en el Hub): no se detallan en la informacion disponible las condiciones de uso comercial, por lo que debe revisarse el archivo LICENSE antes de desplegarlo en produccion.
- No hay datos de latencia, throughput ni consumo en dispositivo, por lo que el rendimiento en tiempo real debe validarse en el hardware objetivo.
- El numero de likes y descargas (2 y 5870 respectivamente) sugiere un modelo poco contrastado por la comunidad; conviene validar su comportamiento en datos propios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/obadx/muaalem-fastconformer-base-v1
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/obadx/muaalem-fastconformer-base-v1-demo
- Aplicacion directa del Space: https://obadx-muaalem-fastconformer-base-v1-demo.static.hf.space
- Demo en GitHub Pages: https://obadx.github.io/quran-muaalem/
- Licencia: archivo LICENSE dentro del repositorio del modelo
