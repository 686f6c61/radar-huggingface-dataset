# NomaDamas/embeddinggemma-2-audio-ane

## Resumen

EmbeddingGemma 2 audio tower for the Apple Neural Engine es la torre de audio del modelo multimodal google/embeddinggemma-2, convertida a un programa Core ML en fp16 que se ejecuta sobre el Neural Engine de Apple. Lo publica NomaDamas como parte del ecosistema de su herramienta im-not-llm y constituye la mitad de audio del pipeline multimodal de EmbeddingGemma 2; las mitades de texto e imagen se distribuyen en un repositorio separado (junmo-k/embeddinggemma-2-ane). No es un modelo generativo autonomo, sino un extractor de caracteristicas que convierte audio en tokens de embedding.

El artefacto expone cuatro funciones (`audio_125`, `audio_250`, `audio_500`, `audio_750`) que comparten un unico conjunto de pesos y cubren clips de aproximadamente 5, 10, 20 y 30 segundos de audio a 16 kHz. La entrada son tramas log-mel junto con tres mascaras de ejecucion, y la salida son los soft tokens de audio con forma `[1,S,512]`, que se inyectan en la secuencia de la torre de texto. El objetivo es habilitar inferencia de embeddings multimodales en hardware Apple sin depender de GPU dedicada.

La relevancia del modelo es practica: permite ejecutar la parte de audio de un modelo de embeddings multimodal en el Neural Engine con un consumo de memoria de aproximadamente 0,6 GB y una latencia de unos 0,4 segundos para un clip de 30 segundos en un M4 Max. La licencia declarada es Apache 2.0, aunque el uso queda sujeto a la Gemma Prohibited Use Policy de Google.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Torre de audio de google/embeddinggemma-2 convertida a Core ML ML Program (fp16), con cuatro funciones que comparten pesos |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible; cubre clips de audio de hasta 30 s a 16 kHz |
| Tipos de cuantizacion | fp16 (Core ML ML Program); no se documentan otras |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0, sujeta a la Gemma Prohibited Use Policy |
| Formato de pesos | Core ML (`.mlpackage`/ML Program); repo de 0,6 GB; incluye `manifest.json`, `selftest.json` y `selftest.bin` |
| Entrada | tramas log-mel del clip mas tres mascaras de ejecucion |
| Salida | soft tokens de audio `[1,S,512]` |
| Dimension de embedding | 512 |
| Funciones expuestas | `audio_125`, `audio_250`, `audio_500`, `audio_750` (aprox. 5, 10, 20 y 30 s) |
| Modelo base | google/embeddinggemma-2 |
| Libreria | coreml |
| Pipeline | feature-extraction |

## Arquitectura y entrenamiento

El artefacto es una conversion, no un entrenamiento nuevo. Se extraen del modelo original google/embeddinggemma-2 los submodulos `audio_tower.*` y `embed_audio.*` y se compilan como programa Core ML en precision fp16 orientado al Neural Engine. La torre de audio procesa tramas log-mel y produce soft tokens de 512 dimensiones que se concatenan a la secuencia que consume la torre de texto, de modo que el embedding final es multimodal. Las cuatro funciones (`audio_125` a `audio_750`) reutilizan los mismos pesos y solo cambian la longitud de clip soportada, lo que reduce el peso total del paquete.

El proceso de conversion lo realiza el script `scripts/ane/build_embeddinggemma2_audio.py` del proyecto im-not-llm. No se documentan en la informacion disponible los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO) ni innovaciones de decodificacion, ya que se trata de un modelo de embeddings y no de generacion. La validacion numerica se apoya en `selftest.json` y `selftest.bin`, que contienen vectores de referencia contra los que se comprueba cada funcion al cargarse.

## Capacidades

- Extraccion de embeddings de audio: convierte clips de hasta 30 segundos a 16 kHz en soft tokens de 512 dimensiones.
- Integracion multimodal: los tokens de audio se insertan en la secuencia de la torre de texto de EmbeddingGemma 2 para producir embeddings conjuntos texto-audio.
- Ejecucion en Neural Engine: disenado especificamente para el ANE de Apple, con fp16.
- Multiples longitudes de clip: cuatro funciones cubren aproximadamente 5, 10, 20 y 30 segundos sin recargar pesos distintos.
- Verificacion de integridad: incluye vectores de referencia de autocomprobacion al cargar el modelo.
- No soporta generacion de texto, tool calling, function calling ni razonamiento multi-paso: es exclusivamente un extractor de caracteristicas.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Busqueda semantica de audio: indexar fragmentos de voz o sonido de hasta 30 segundos como embeddings de 512 dimensiones y recuperarlos por similitud coseno junto a consultas de texto, aprovechando que los tokens de audio encajan en la secuencia de la torre de texto.
- Clasificacion y agrupamiento de clips en dispositivos Apple: ejecutar la torre de audio en el Neural Engine de un Mac con M4 Max permite clasificar o agrupar audio localmente con unos 0,6 GB de memoria, sin enviar datos a la nube.
- Aplicaciones de accesibilidad en macOS/iOS: generar embeddings de audio en tiempo real para tareas de deteccion de eventos sonoros o emparejamiento con descripciones textuales, con latencia de aproximadamente 0,4 segundos por clip de 30 segundos.
- Moderacion de contenido multimedia: comparar embeddings de audio contra un conjunto de referencia de contenido prohibido, apoyandose en la Gemma Prohibited Use Policy como marco de uso.
- Prototipado de pipelines multimodales: usar `inl serve --multimodal --device ane` para validar rapidamente la parte de audio de EmbeddingGemma 2 antes de desplegar la version completa en otro hardware.
- Deduplicacion de archivos de audio: calcular embeddings de clips y detectar duplicados o versiones casi identicas mediante umbrales de similitud coseno, con la ventaja de que el modelo distingue bien clips reales (coseno >= 0,9996 frente al motor Metal).
- Investigacion en recuperacion multimodal: servir como componente de audio reproducible en experimentos que necesiten embeddings conjuntos texto-audio en hardware de consumo Apple.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Similitud coseno frente a google/embeddinggemma-2 fp32 (clip de voz) | 0,9998 |
| Similitud coseno frente a fp32 (audio dentro de un texto) | 0,99995 |
| Concordancia ANE vs. Metal en archivos mp3 reales | coseno >= 0,9996 |
| Concordancia en tonos puros | 0,9994 a 0,9998 (limite del fp16) |
| Latencia de un clip de 30 s en M4 Max | aproximadamente 0,4 s |
| Memoria en M4 Max | aproximadamente 0,6 GB (el motor Metal necesita varios GB) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, dado que se trata de un modelo de embeddings y no de generacion.

## Requisitos de hardware

- VRAM/memoria unificada: aproximadamente 0,6 GB en el Neural Engine de un M4 Max para un clip de 30 segundos; el motor Metal equivalente requiere varios GB.
- GPU recomendadas: no aplica GPU dedicada; el destino es el Apple Neural Engine de chips Apple Silicon (M-series). Se ha medido en un M4 Max.
- Cabe en hardware de consumo: si, en equipos Apple Silicon con Neural Engine; no esta pensado para GPU NVIDIA ni AMD.
- Opciones de despliegue: Core ML (libreria declarada), servidor `inl serve --multimodal --device ane` del proyecto im-not-llm. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo generativo.
- Latencia y throughput: aproximadamente 0,4 segundos por clip de 30 segundos en M4 Max; no se dispone de cifras de throughput para clips mas cortos ni para otros chips.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NomaDamas/embeddinggemma-2-audio-ane | Torre de audio Core ML para ANE | no disponible | clips de hasta 30 s a 16 kHz | Apache 2.0 (sujeta a Gemma Prohibited Use Policy) | Hugging Face, 13 descargas |
| google/embeddinggemma-2 | Modelo multimodal completo (texto, imagen, audio) | no disponible | no disponible | no disponible en la informacion proporcionada | Hugging Face (modelo base) |
| junmo-k/embeddinggemma-2-ane | Torres de texto e imagen en Core ML para ANE | no disponible | no disponible | no disponible en la informacion proporcionada | Hugging Face (repositorio complementario) |

No se dispone de datos de rendimiento comparativo con alternativas de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: solo cubre la torre de audio; requiere la torre de texto (y opcionalmente la de imagen) para producir embeddings multimodales completos.
- Dependencia de hardware: disenado exclusivamente para el Apple Neural Engine; no se ejecuta en GPU NVIDIA, AMD ni en CPU de forma documentada.
- Precision fp16: los tonos puros son el caso mas debil, con coseno de 0,9994 a 0,9998 frente a fp32; puede haber degradacion en senales sinteticas o muy limpias.
- Limite de duracion: los clips mas largos que 30 segundos no estan cubiertos por las funciones expuestas.
- Idiomas: no se documenta que idiomas soporta la parte de audio.
- Licencia: aunque se declara Apache 2.0, el uso queda sujeto a la Gemma Prohibited Use Policy de Google, lo que puede restringir determinados usos comerciales o sectores; conviene revisar `NOTICE`.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero la similitud de embeddings puede producir falsos positivos en tareas de recuperacion o moderacion si no se calibran los umbrales.
- Sesgos: no se documentan sesgos conocidos en la informacion disponible; al heredarse del modelo base, podrian aparecer sesgos presentes en los datos de entrenamiento de google/embeddinggemma-2.
- Madurez: el repositorio tiene 13 descargas y 0 likes, y fue creado y actualizado el mismo dia (29 de noviembre de 2026), por lo que su adopcion en produccion es limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NomaDamas/embeddinggemma-2-audio-ane
- Modelo base: https://huggingface.co/google/embeddinggemma-2
- Torres de texto e imagen en Core ML: https://huggingface.co/junmo-k/embeddinggemma-2-ane
- Proyecto im-not-llm: https://github.com/NomaDamas/im-not-llm
- Gemma Prohibited Use Policy: https://ai.google.dev/gemma/prohibited_use_policy
