# ZETIC-ai/LFM3-Omni-2B-IQ9

## Resumen

LFM3-Omni-2B-IQ9 es un paquete de despliegue del modelo multimodal LiquidAI/LFM3-Omni-2B, empaquetado por ZETIC para ejecutarse en la NPU Hexagon del SoC Qualcomm Dragonwing IQ9 (QCS9075). No se trata de un modelo nuevo ni de un reentrenamiento: es una conversión del checkpoint original de Liquid AI (modelo omni que acepta texto, imagen, audio y vídeo y produce texto y voz) a un formato propietario `.ztc` optimizado para el runtime ixian Hexagon SDK de ZETIC.

El paquete cuantiza el modelo de lenguaje a 4 bits en bloques para la generación y a 8 bits para la ruta de prefill, mantiene los codificadores de visión y audio en fp16 e incluye un decodificador de voz derivado del checkpoint original. El resultado es un artefacto de 3,58 GB (ambas NSP) o 2,84 GB (una NSP) que se ejecuta íntegramente en el dispositivo, sin GPU ni servidor.

Su relevancia es práctica: demuestra que un modelo any-to-any de 2B parámetros puede correr en hardware edge con aceleración NPU a 62 tok/s de generación y TTS a 2,75× tiempo real, con latencias de primer token de 230-310 ms en entradas multimodales. Está pensado exclusivamente para el Dragonwing IQ9 bajo Qualcomm Linux (linux-arm64).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo omni de Liquid AI (LFM3-Omni) empaquetado para NPU Hexagon; arquitectura interna del transformer no detallada en la informacion disponible |
| Parametros totales | 2B (segun nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 2.048 posiciones por defecto; hasta 131.072 con `LFM3-Omni-2B.ztc` (dos NSP) y hasta 4.096 con `LFM3-Omni-2B-1nsp.ztc` (una NSP) |
| Tipos de cuantizacion | LM: 4 bits en bloques (generacion) y 8 bits (prefill); codificadores de vision y audio en fp16; decodificador de voz incluido |
| Idiomas soportados | no disponible |
| Licencia | lfm1.0 (licencia propia de Liquid AI, etiquetada como "other") |
| Formato de pesos | `.ztc` (paquete propietario de ZETIC: pesos, tokenizer, configs y checksums) |
| Entradas | texto, imagenes, audio, video (frames decodificados) |
| Salidas | texto y voz (24 kHz mono) |
| Hardware objetivo | Qualcomm Dragonwing IQ9 (QCS9075), NPU Hexagon, Qualcomm Linux linux-arm64 |
| Tamano del paquete | 3,58 GB (dos NSP) / 2,84 GB (una NSP) |
| SDK requerido | ixian Hexagon SDK 0.4.0 o superior |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base. Lo que sí detalla es el proceso de empaquetado: los pesos del LM se cuantizan a 4 bits en bloques para la generación y a 8 bits para el prefill, los codificadores de visión y audio se mantienen en fp16 y el decodificador de voz es una conversión derivada del checkpoint upstream (no los pesos originales). El paquete se genera a partir de la revisión `ce2458cbce4ad970f92032ed94e3d18d30b04f9c` de `LiquidAI/LFM3-Omni-2B`.

El despliegue se apoya en el runtime ixian Hexagon SDK, que distribuye el modelo entre una o dos NSP (unidades de procesamiento neuronal) del Hexagon. La variante de dos NSP permite contexto hasta 131.072 posiciones a cambio de unos 0,4 GB adicionales de memoria a 32.768; la de una NSP deja la segunda NPU libre para otras tareas pero limita el contexto a 4.096. No se dispone de información sobre el dataset de entrenamiento, el número de tokens ni si hubo RLHF o DPO en el modelo original.

## Capacidades

- Entrada multimodal: texto, imágenes (PNG, JPEG, BMP, GIF, PPM, o píxeles RGB/RGBA en memoria), audio (WAV, hasta 30 s por parte) y vídeo como frames decodificados.
- Salida de texto y de voz: TTS a 24 kHz mono, con modo voz-chat que emite texto y audio simultáneamente en streaming.
- Procesamiento de imágenes a resolución nativa manteniendo la relación de aspecto, redimensionadas a múltiplos de 32 píxeles.
- Conversación multi-turno mediante la CLI (`-i`).
- Preguntas sobre imagen y audio combinados en una misma petición (por ejemplo, responder a una pregunta hablada sobre una fotografía).
- Control del techo de píxeles por imagen mediante `GenerationConfig::max_image_pixels`.
- Ejecución totalmente on-device, sin conexión a servicios externos.
- No se documenta soporte explícito de tool calling, function calling ni razonamiento agéntico multi-paso en la información disponible.

## Casos de uso

- Asistencia visual en dispositivo: un operario fotografía un componente y dicta una pregunta por voz; el modelo responde en texto o voz sin salir del dispositivo, adecuado por la latencia de 310 ms hasta el primer token en entrada imagen+audio.
- Traducción o descripción de audio en campo: con hasta 30 s por fragmento de audio, se puede transcribir o interpretar notas de voz en entornos sin conectividad.
- Interfaces de voz para kioscos o electrodomésticos: el modo voz-chat con TTS a 2,75× tiempo real permite respuestas habladas fluidas en hardware empotrado.
- Accesibilidad: descripción de imágenes y lectura en voz alta para usuarios con discapacidad visual, ejecutándose localmente en el dispositivo Dragonwing IQ9.
- Inspección industrial con vídeo: procesando frames decodificados de una cámara, el modelo puede describir o responder preguntas sobre secuencias visuales en la propia línea de producción.
- Asistente documental con imágenes: responder preguntas sobre capturas, planos o diagramas manteniendo el contexto de conversación (hasta 131.072 posiciones con el paquete de dos NSP).
- Demostraciones de IA edge multimodal: prototipos que requieran entrada y salida de voz más visión sin depender de la nube, aprovechando la variante de una NSP para liberar una NPU.

## Benchmarks y rendimiento

Rendimiento medido en la misma placa Dragonwing IQ9 frente a la configuración más rápida probada de llama.cpp sobre sus NPU Hexagon:

| Carga de trabajo | llama.cpp | ZETIC | Aceleración |
|---|---:|---:|---:|
| Imagen + audio → primer token | 930 ms | 310 ms | 3,0× |
| Imagen → primer token | 620 ms | 230 ms | 2,7× |
| Texto a voz | 1,06× tiempo real | 2,75× tiempo real | 2,6× |
| Generación | 43 tok/s | 62 tok/s | 1,4× |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- Hardware obligatorio: Qualcomm Dragonwing IQ9 (QCS9075) con NPU Hexagon, bajo Qualcomm Linux (linux-arm64). No funciona en GPU convencional ni en CPU de escritorio.
- Almacenamiento: 3,58 GB para el paquete de dos NSP o 2,84 GB para el de una NSP.
- Memoria: contexto por defecto de 2.048 posiciones; ampliar a 32.768 cuesta aproximadamente 0,4 GB adicionales.
- SDK: ixian Hexagon SDK 0.4.0 o superior, distribuido por separado en GitHub (no incluido en el repositorio).
- Despliegue: API C++ `LLM` (`zetic_llm.h`) y CLI `zetic_lfm3_cli` (comandos `info`, `chat`, con `--media`, `--tts`, `-i`, `--ctx`).
- Rendimiento: 62 tok/s de generación y 230-310 ms hasta el primer token en entradas multimodales, según las mediciones del autor.
- No es compatible con vLLM, llama.cpp, Ollama ni TGI: el formato `.ztc` solo lo lee el runtime ixian.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrada/salida | Hardware | Licencia |
|---|---|---|---|---|---|
| LFM3-Omni-2B-IQ9 (este) | 2B | 2.048 por defecto, hasta 131.072 | texto/imagen/audio/video → texto/voz | Dragonwing IQ9 (NPU Hexagon) | lfm1.0 |
| LiquidAI/LFM3-Omni-2B (upstream) | 2B | no disponible en la informacion | texto/imagen/audio/video → texto/voz | GPU/CPU convencional | lfm1.0 |
| llama.cpp sobre Hexagon (referencia del autor) | 2B (mismo modelo) | no disponible | multimodal | Dragonwing IQ9 | según modelo base |

La comparación con alternativas de otros fabricantes (por ejemplo, modelos omni de 2B de otros proveedores) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Dependencia total del hardware: solo se ejecuta en el Dragonwing IQ9 con el SDK ixian 0.4.0 o superior; no hay ruta de despliegue en GPU, CPU de servidor ni otros aceleradores.
- El formato `.ztc` es propietario y no es interoperable con ecosistemas estándar (safetensors, GGUF).
- Audio limitado a 30 s por parte; para fragmentos más largos hay que dividirlos.
- El contexto por defecto es de solo 2.048 posiciones; una imagen de 1920×1080 consume unos 2.000 tokens de imagen, por lo que hay que ampliar el contexto explícitamente.
- La variante de una NSP limita el contexto a 4.096 posiciones.
- El decodificador de voz es una conversión derivada del checkpoint upstream, no los pesos originales, lo que puede introducir diferencias de calidad respecto al modelo base.
- Licencia lfm1.0: conviene revisar sus términos antes de uso comercial, ya que no es una licencia open source estándar.
- No se documentan idiomas soportados, sesgos conocidos ni tasas de alucinación.
- El repositorio tiene muy poca tracción (42 descargas, 0 likes) y fue creado en noviembre de 2026; la madurez del ecosistema es limitada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ZETIC-ai/LFM3-Omni-2B-IQ9
- Modelo base: https://huggingface.co/LiquidAI/LFM3-Omni-2B
- Revisión concreta del modelo base: https://huggingface.co/LiquidAI/LFM3-Omni-2B/tree/ce2458cbce4ad970f92032ed94e3d18d30b04f9c
- ixian Hexagon SDK (GitHub): https://github.com/zetic-ai/IxianHexagon
- Sitio de ZETIC: https://zetic.ai
