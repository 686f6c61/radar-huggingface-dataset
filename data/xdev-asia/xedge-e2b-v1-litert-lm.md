# xdev-asia/xedge-e2b-v1-litert-lm

## Resumen

xEdge E2B v1 es un ajuste fino (fine-tune) del modelo google/gemma-4-E2B-it orientado a la invocacion de herramientas (tool calling) en dispositivos moviles. Lo desarrolla xdev-asia y su proposito es que el asistente de la aplicacion xEdge (notas, recordatorios, tareas, calendario, busqueda de documentos, calculadora y graficos) seleccione la herramienta correcta en el primer intento sin activar el modo de razonamiento, que resulta lento en un telefono. El modelo se distribuye empaquetado como archivo `.litertlm` para el runtime LiteRT-LM de Google AI Edge.

Tecnicamente es un LoRA de rango 16 aplicado sobre las proyecciones de atencion del modelo base, con 5,4 millones de parametros entrenables. El artefacto publicado pesa 3,12 GB y contiene los pesos cuantizados a 4 bits con la receta blockwise `dynamic_wi4b32_afp32`, ademas de los codificadores de vision y audio heredados del modelo base. Soporta vietnamita e ingles y mantiene el pipeline any-to-any original (texto, imagen y audio como entrada).

Es relevante porque demuestra una estrategia de ajuste muy economica (2 h 27 min en un MacBook M3 Max) para especializar un modelo pequeno en una tarea acotada de agente, con una mejora medida del 69% al 100% en seleccion correcta de herramienta frente al modelo base sin razonamiento. No obstante, el propio autor advierte que el estado es experimental y que el archivo no se ha validado todavia en un dispositivo real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (texto, vision y audio) derivado de Gemma 4 E2B; ajuste LoRA sobre proyecciones de atencion |
| Parametros totales | no disponible (el adaptador LoRA tiene 5,4 M parametros entrenables) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 4096 tokens por defecto en el archivo `.litertlm`; KV cache de 8195, longitudes de prefill 128 y 1024 |
| Tipos de cuantizacion | 4 bits blockwise (`dynamic_wi4b32_afp32`) en el archivo publicado; el adaptador LoRA se distribuye en PEFT sin cuantizar |
| Idiomas soportados | vietnamita (vi) e ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM) y safetensors/PEFT para el adaptador LoRA |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-E2B-it, un transformer multimodal con torres de vision y audio. El ajuste se realizo con un LoRA de rango 16 (alpha 32, dropout 0,05) unicamente sobre las proyecciones `q_proj`, `k_proj`, `v_proj` y `o_proj` del modelo de lenguaje, dejando intactas las torres de vision y audio. Se emplearon 2960 conversaciones sinteticas (aproximadamente 95% en vietnamita y 5% en ingles) en el formato de tool-call de Gemma 4, calculando la perdida solo sobre las respuestas y llamadas a herramienta generadas por el modelo.

El entrenamiento consistio en 185 pasos de optimizador con lotes de 8 conversaciones (media epoca), tasa de aprendizaje 2e-4 con decaimiento coseno, precision bfloat16 sobre Apple MPS, y duro 2 h 27 min en un MacBook M3 Max con 36 GB de RAM. La perdida de validacion sobre 40 conversaciones reservadas bajo de 0,35 en el paso 25 a 0,057 al final. La conversion a LiteRT-LM se hizo con `litert-torch-nightly` 0.11.0.dev20261205. No se menciona uso de RLHF ni DPO; el ajuste es puramente supervisado sobre datos sinteticos.

## Capacidades

- Invocacion de herramientas (tool calling) sobre 15 herramientas concretas de la app xEdge: notas, recordatorios, tareas, calendario, busqueda de documentos, calculadora y graficos.
- Seleccion de herramienta y generacion de argumentos en un solo paso, sin modo de razonamiento, lo que reduce la latencia en dispositivo.
- Generacion de texto conversacional bilinguee vietnamita-ingles.
- Entrada multimodal: conserva los codificadores de vision y audio del modelo base (aunque no se han evaluado en este ajuste).
- Formato de llamada a herramienta compatible con el esquema de Gemma 4.
- Capacidad de abstenerse de llamar a una herramienta cuando la peticion no la requiere (evaluado en el conjunto de prueba).
- No se ha evaluado el razonamiento multi-paso ni el comportamiento con otros conjuntos de herramientas distintos de los 15 de entrenamiento.

## Casos de uso

- Asistente de productividad en aplicaciones moviles: el modelo interpreta una peticion en vietnamita o ingles y emite directamente la llamada a la herramienta adecuada (crear nota, fijar recordatorio, anadir evento), evitando el modo de razonamiento que consume cientos de segundos en el conjunto de prueba.
- Gestion de recordatorios y tareas: dado un enunciado como "nhac toi 2 trieu 4 vao thu sau", el modelo genera la llamada con fecha y cantidad, si bien el autor documenta un fallo concreto en la interpretacion de "2 trieu 4".
- Automatizacion de calendario: conversion de lenguaje natural a eventos con fecha, hora y titulo, adecuada para integrarse en un flujo de agente de un solo paso.
- Busqueda de documentos en dispositivo: el modelo puede enrutar consultas hacia la herramienta de busqueda documental sin enviar datos a la nube, gracias a su empaquetado LiteRT-LM para ejecucion local.
- Calculadora y generacion de graficos: enrutamiento de peticiones numericas o de visualizacion hacia las herramientas correspondientes con argumentos estructurados.
- Prototipado de asistentes de voz o camara en movil: al conservar los codificadores de audio y vision del modelo base, sirve como base para experimentar con entrada multimodal en dispositivo, aunque estas rutas no se han validado en este ajuste.
- Investigacion sobre ajuste eficiente: el repositorio de scripts (generador de datos, entrenamiento, mezcla, evaluacion y conversion) sirve como referencia reproducible para especializar modelos pequenos con LoRA en tareas de tool calling.

## Benchmarks y rendimiento

Resultados publicados por el autor: 61 peticiones en vietnamita e ingles contra 15 herramientas, decodificacion greedy, una ejecucion por caso, pesos sin cuantizar sobre un MacBook (2026-12-06).

| Modelo | Herramienta correcta | Herramienta y argumentos correctos | Tiempo para 61 casos |
|---|---|---|---|
| Gemma 4 E2B original | 42 / 61 (69%) | 41 / 61 (67%) | 71 s |
| Gemma 4 E2B original, con razonamiento | 58 / 61 (95%) | 57 / 61 (93%) | 509 s |
| xEdge E2B v1 | 61 / 61 (100%) | 59 / 61 (97%) | 60 s |

Los dos fallos corresponden a la lectura de "2 trieu 4" como 2.000.000 en lugar de 2.400.000 y a la redaccion de un titulo de recordatorio en vietnamita para una peticion en ingles. El autor advierte que estas cifras proceden de pesos sin cuantizar, no del archivo de 4 bits, y que el conjunto de prueba no es independiente de los datos de entrenamiento.

## Requisitos de hardware

- El archivo `.litertlm` ocupa 3,12 GB, por lo que la inferencia en dispositivo requiere al menos ese espacio de almacenamiento mas el overhead del runtime LiteRT-LM.
- Disenado para ejecucion en telefonos moviles mediante LiteRT-LM; no se han publicado requisitos minimos de RAM ni de SoC.
- El entrenamiento se realizo en un MacBook M3 Max con 36 GB de RAM, lo que da una idea del hardware necesario para reproducir el ajuste.
- Para el adaptador LoRA (21 MB) sobre el modelo base se necesita el hardware que requiera google/gemma-4-E2B-it, no especificado en la informacion disponible.
- Opciones de despliegue: LiteRT-LM es el runtime objetivo; no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia: 60 s para 61 casos con pesos sin cuantizar en un MacBook, es decir, aproximadamente 1 s por peticion en ese entorno; no hay datos de latencia en dispositivo movil.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| xEdge E2B v1 | no disponible (LoRA de 5,4 M sobre Gemma 4 E2B) | 4096 tokens | Tool calling en vietnamita e ingles, on-device | Apache-2.0 | Hugging Face (`.litertlm` y LoRA) |
| google/gemma-4-E2B-it | no disponible en la informacion | no disponible en la informacion | Modelo base multimodal any-to-any | no disponible en la informacion | Hugging Face |
| litert-community/gemma-4-E2B-it-litert-lm | no disponible en la informacion | no disponible en la informacion | Version oficial empaquetada para LiteRT-LM, 2,59 GB con cuantizacion mixta 2/4/8 bits | no disponible en la informacion | Hugging Face |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada, por lo que la comparacion se limita a tamano, enfoque y disponibilidad.

## Limitaciones y advertencias

- Estado experimental: el archivo se genero e inspecciono, pero no se ha validado en un dispositivo real.
- Las metricas publicadas corresponden a los pesos sin cuantizar, no al archivo de 4 bits distribuido.
- El conjunto de prueba comparte generadores y tipos de peticion con los datos de entrenamiento; el 97% debe tratarse como cota superior hasta validarlo con peticiones nuevas.
- Solo 61 casos y una unica ejecucion: diferencias de pocos puntos son ruido estadistico.
- Solo se midio seleccion de herramienta y argumentos; no se evaluo la calidad conversacional general, la entrada de imagen o audio, ni el comportamiento con otros conjuntos de herramientas.
- Fallos documentados: interpretacion incorrecta de cantidades en vietnamita ("2 trieu 4") y mezcla de idioma en titulos de recordatorio.
- Cobertura linguistica limitada a vietnamita e ingles; no se ha evaluado en castellano.
- El adaptador LoRA solo modifica las proyecciones de atencion del modelo de lenguaje; las torres de vision y audio permanecen sin ajustar y sin evaluar.
- Licencia Apache-2.0, igual que el modelo base, sin restricciones adicionales conocidas para uso comercial, aunque conviene verificar los terminos del modelo base Gemma.
- El archivo es mas grande (3,12 GB) que la version oficial de LiteRT-LM del modelo base (2,59 GB) por no emplear cuantizacion mixta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/xdev-asia/xedge-e2b-v1-litert-lm
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Version oficial LiteRT-LM del modelo base: https://huggingface.co/litert-community/gemma-4-E2B-it-litert-lm
- Repositorio con scripts de datos, entrenamiento, evaluacion y conversion: https://github.com/xdev-asia/xedge-model
- Runtime LiteRT-LM: https://github.com/google-ai-edge/LiteRT-LM
