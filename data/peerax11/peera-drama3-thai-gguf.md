# peerax11/peera-drama3-thai-gguf

## Resumen

Peera Drama3 Thai es una cuantización GGUF del modelo de síntesis de voz `fishaudio/drama-3`, desarrollada por el usuario `peerax11` y orientada específicamente al idioma tailandés, con soporte adicional de inglés y lao. Se trata de un modelo de texto a voz (TTS) con capacidad de clonación de voz y salida a 44,1 kHz en mono, empaquetado en un único archivo GGUF de 11,37 GiB.

El modelo subyacente es una arquitectura MoE de 35 000 millones de parámetros con 40 capas, que integra un backbone MoE, una torre de audio rápida y el códec Fish DAC a 44,1 kHz. La aportación principal de esta ficha es la cuantización agresiva a Q2_K (con capas L0 y L39 en Q4_K) junto con un ajuste secuencial de tipo Ridge que reduce el tamaño de 24,37 GiB a 11,37 GiB sin perder calidad de audio declarada, permitiendo su ejecución en GPU de consumo de 8, 12 y 16 GB o más mediante el motor `audio.cpp`.

Su relevancia radica en que democratiza la inferencia local de un modelo TTS de gran tamaño para tailandés, un idioma con relativamente pocos recursos abiertos de calidad, y lo hace con un formato y un motor que admiten caché inteligente de expertos en VRAM y ejecución en CPU o Vulkan.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Fish Audio Drama 3 (MoE, 40 capas) con torre de audio y códec Fish DAC 44,1 kHz |
| Parametros totales | 35B (backbone MoE) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K (capas L1-L38), Q4_K (capas L0 y L39), sin IQ2_XXS; per-expert imatrix y refit secuencial Ridge |
| Idiomas soportados | Tailandés (th), inglés (en), lao (lo) |
| Licencia | Fish Audio Community License Agreement v1.0 |
| Formato de pesos | GGUF (archivo único `peera_drama3_thai_12gb.gguf`, 11,37 GiB) |

## Arquitectura y entrenamiento

El modelo base `fishaudio/drama-3` emplea una arquitectura Mixture of Experts de 35 000 millones de parámetros distribuidos en 40 capas, combinada con una torre de audio rápida y un códec de audio Fish DAC que genera audio mono a 44,1 kHz. El pipeline es de texto a voz con capacidad de clonación de voz y de generación de diálogo con múltiples personajes.

La adaptación realizada por `peerax11` incluye una cirugía de vocabulario BPE sin pérdida que reduce el vocabulario de 252 288 a 24 448 tokens, conservando el léxico tailandés al 100 %, 10 000 palabras en inglés, caracteres lao, etiquetas de emoción como `[sighs]`, `[chuckles]`, `[laughs]`, `[gasps]` y la etiqueta `whisper`, además de los 4 172 tokens semánticos de audio. La cuantización usa Q2_K en las capas intermedias y Q4_K en las capas L0 y L39, con una matriz de importancia (imatrix) por experto y un refit secuencial Ridge en etapa 4 que, según el autor, preserva el 99,00 % de la masa Speech-VQ de los expertos enrutados y alcanza una similitud coseno de 0,999921 en la capa L39. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Síntesis de voz en tailandés, inglés y lao con salida a 44,1 kHz en mono.
- Clonación de voz a partir de muestras de referencia.
- Generación de diálogo con múltiples personajes y etiquetas de emoción (`[sighs]`, `[chuckles]`, `[laughs]`, `[gasps]`, etiqueta `whisper`).
- Normalización de texto tailandés en la aplicación complementaria: palabras de pronunciación difícil, números, fechas, horas y abreviaturas en inglés.
- Integración con agentes mediante un servidor MCP con 19 herramientas, según el proyecto asociado.
- Ejecución en GPU con caché inteligente de expertos en VRAM, y soporte de Vulkan y CPU.
- No se dispone de información sobre tool calling genérico, razonamiento multi-paso ni capacidades de visión o audio de entrada.

## Casos de uso

- Doblaje y audiolibros en tailandés: el modelo convierte texto en voz a 44,1 kHz con control de emociones y susurros, adecuado para narrativa y ficción en un idioma con pocos recursos TTS de calidad.
- Producción de radionovelas y dramas de audio: las etiquetas de emoción y la capacidad de diálogo multi-personaje permiten generar escenas con varios hablantes y transiciones expresivas.
- Clonación de voz para accesibilidad: se puede generar una voz personalizada a partir de una muestra para leer contenido a personas con dificultades de habla, siempre que se respete la licencia.
- Atención al cliente localizada en tailandés y lao: integrado vía MCP en un flujo conversacional, el modelo puede sintetizar respuestas en tiempo real en mercados del sudeste asiático.
- Generación de contenido para vídeo y redes sociales: la salida a 44,1 kHz y el control de emociones permiten producir locuciones para piezas cortas sin depender de servicios en la nube.
- Prototipado de asistentes de voz en local: con 8-12 GB de VRAM y el motor `audio.cpp`, se pueden montar demos de TTS en equipos de consumo sin conexión a internet.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor únicamente reporta métricas internas de la cuantización: masa Speech-VQ del 99,00 % (8 688 de 10 240), similitud coseno de 0,999921 en la capa L39 y una reducción de tamaño del 53,3 % (de 24,37 GiB a 11,37 GiB).

## Requisitos de hardware

- VRAM estimada: 5,54 GiB en GPU de 8 GB, 7,17 GiB en GPU de 12 GB y carga completa en GPU de 16 GB o más, según el autor.
- GPU recomendadas: NVIDIA RTX con 8 GB, 12 GB o 16 GB o más de VRAM; también compatible con Vulkan y CPU.
- Cabe en GPU de consumo: sí, en tarjetas de 8 GB en adelante mediante la caché inteligente de expertos.
- Opciones de despliegue: motor oficial `0xShug0/audio.cpp` (v0.9.8+, Apache-2.0), con soporte de Vulkan y CPU; la aplicación `peerax11/peera-drama3-thai` incluye un botón de liberación de VRAM.
- Rendimiento declarado: 1,17× tiempo real en 8 GB, 1,20× tiempo real en 12 GB y 2-3× tiempo real o más en 16 GB o más.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Peera Drama3 Thai (esta ficha) | 35B MoE | no disponible | th, en, lo | Fish Audio Community License 1.0 | GGUF |
| fishaudio/drama-3 (base) | 35B MoE | no disponible | no disponible | Fish Audio Community License 1.0 | no disponible |
| Alternativas TTS tailandés open source | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la información proporcionada para comparar con otros modelos TTS de la misma categoría; la única referencia directa es el modelo base `fishaudio/drama-3`, del que esta ficha es una derivación cuantizada.

## Limitaciones y advertencias

- Licencia restrictiva: la Fish Audio Community License 1.0 permite uso gratuito para investigación, uso personal y uso comercial con ingresos totales inferiores a 500 000 USD anuales, pero prohíbe ofrecer el modelo como API TTS alojada sin autorización escrita de Fish Audio.
- Al ser una derivación, el uso comercial está sujeto a las condiciones del modelo base y al archivo NOTICE del repositorio.
- La cuantización Q2_K puede introducir artefactos en voces o emociones poco representadas, aunque el autor declare calidad completa; conviene validar en el dominio concreto antes de producción.
- Cobertura lingüística limitada a tailandés, inglés y lao; no hay información sobre otros idiomas.
- No se dispone de información sobre sesgos, riesgo de alucinación en texto o voz, ni sobre límites de longitud de entrada.
- El modelo requiere el motor `audio.cpp` v0.9.8 o superior; no es compatible directamente con vLLM, llama.cpp ni Ollama.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validación comunitaria publicada.

## Enlaces

- Hugging Face: https://huggingface.co/peerax11/peera-drama3-thai-gguf
- Modelo base: https://huggingface.co/fishaudio/drama-3
- Motor de inferencia `audio.cpp`: https://github.com/0xShug0/audio.cpp
- Aplicación Peera Drama3 Thai Studio: https://github.com/peerax11/peera-drama3-thai
- Licencia Fish Audio Community License 1.0: disponible en el archivo LICENSE del repositorio de Hugging Face
