# XeWay/Qwen3.8-Flash-Next-AutoRound-Native-INT4

## Resumen

Qwen3.8-Flash-Next-AutoRound-Native-INT4 es un empaquetado en formato propietario XeWay Native del modelo Qwen3.8-Flash-Next, una arquitectura de mezcla de expertos (MoE) con 48 capas, dimensión oculta de 2560, 512 expertos enrutados con 10 activos por token y una ventana de contexto de hasta 262.144 tokens. Lo publica el usuario XeWay y deriva de la cuantización AutoRound W4A16 de Intel (`Intel/Qwen3.8-Flash-Next-W4A16-AutoRound`), a su vez basada en el modelo original `Qwen/Qwen3.8-Flash-Next`.

El paquete está diseñado específicamente para el motor de inferencia local XeWay, orientado a GPU Intel Arc (Alchemist y Battlemage), con API compatible con OpenAI y Anthropic. Su rasgo diferencial es que los expertos que no caben en VRAM permanecen en RAM del sistema, lo que permite ejecutar un modelo de este tamaño en una sola tarjeta Intel Arc con 48-64 GB de RAM. Incluye además torre de visión Qwen3-VL, un drafter MTP propio y una tabla n-gram por capa (`ple.bin`).

El repositorio ocupa 127,1 GB (118,4 GiB) y no es compatible con llama.cpp ni vLLM: requiere el motor XeWay. Está pensado para despliegues locales con capacidad multimodal (imagen y vídeo) y contexto largo, no para servidores convencionales basados en CUDA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con 48 capas, hidden 2560, 512 expertos enrutados (10 activos por token), atención GDN/QSA, hyper-connections (4 streams) y torre de visión Qwen3-VL |
| Parametros totales | no disponible (el tamaño del repo es 127,1 GB / 118,4 GiB en INT4) |
| Parametros activos | no disponible (10 de 512 expertos activos por token) |
| Longitud de contexto | hasta 262.144 tokens (`--max-context`); configuración generada por defecto: 131.072 |
| Tipos de cuantizacion | Expertos: AutoRound4 group-128 (4,125 bpw); proyecciones: Q8_0 (8,5 bpw); router, hyper-connections y normas: BF16/F32/F16; tabla n-gram: Q8_0; cabeza de salida: Q8_0; embeddings: BF16. Media ~5,58 bpw con tabla n-gram, ~4,39 bpw sin ella |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-1.0 (etiquetada como `other` en Hugging Face) |
| Formato de pesos | XeWay Native pack (`xeway-native-auto-round-v1`, arquitectura `qwen4exp`); sin GGUF ni safetensors estándar para el LM; visión en `vision.safetensors` |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-Flash-Next emplea una arquitectura MoE con 48 capas de tronco, dimensión oculta de 2560 y 512 expertos enrutados de los que se activan 10 por token. Incorpora mecanismos de atención GDN y QSA, un indexador y hyper-connections de 4 streams. La torre de visión sigue el formato Qwen3-VL: 27 bloques, dimensión de proyección 2560, 334 tensores. El paquete incluye un drafter MTP propio (bloque 48) con 26 tensores densos y 512 expertos en Q8_0, más una tabla n-gram por capa de 320.001.536 filas × 160 en Q8_0 (`ple.bin`, 50,67 GiB).

La cuantización procede de AutoRound W4A16 de Intel (revisión `4c67bf686b7f7fd386bae6b07ab59e8ff1d5b897`). Los expertos enrutados se almacenan como AutoRound4 con códigos empaquetados de 64 B más una escala FP16 por cada 128 valores. Las proyecciones de atención, GDN, QSA, indexador y expertos compartidos usan 301 filas Q8_0 nativas (3.767.091.200 B). El resto de tensores mantiene sus formas de origen BF16/F32/F16. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

La innovación técnica destacable es el drafter MTP con verificación contra la salida del propio modelo: la decodificación especulativa no altera la salida greedy (paridad medida 3/3). El motor soporta `--spec 4 --draft mtp` y `--spec 0` para desactivar el drafting. También admite KV cache en int8 (`--kv int8`) y lectura selectiva de filas de la tabla n-gram (solo unas pocas por token).

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento (etiquetas think en la plantilla de chat, con tokens de control propios 248058/248059).
- Capacidad multimodal de imagen y vídeo: torre de visión Qwen3-VL nativa en `vision.safetensors` con visión dinámica en CPU; imágenes vía API y vídeo mediante el muestreador de frames del servidor.
- Tool calling y function calling mediante los tokens de control `<tool_call>`, `</tool_call>`, `<tool_response>` y `</tool_response>` (IDs 248066-248069).
- Soporte de agentes y razonamiento multi-paso gracias al contexto de hasta 262.144 tokens.
- Decodificación especulativa con drafter MTP propio verificado.
- Ejecución por lotes con múltiples slots de chat (medido con dos chats simultáneos).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Compatibilidad de API con OpenAI y Anthropic a través del motor XeWay.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto largo gracias a sus hasta 262.144 tokens de ventana, manteniendo el historial completo de la conversación y documentos de referencia sin truncar.
- Análisis de documentos con imágenes: la torre de visión Qwen3-VL permite procesar capturas, escaneos y diagramas junto a texto, útil para extracción de información de facturas, informes o documentación técnica.
- Procesamiento de vídeo local: el muestreador de frames del servidor permite analizar grabaciones para resumen, detección de eventos o generación de descripciones, sin enviar datos a la nube.
- Asistentes de código con tool calling: los tokens de control de tool calling permiten integrar el modelo en flujos que invocan herramientas externas (ejecución de código, consultas a APIs, acceso a ficheros) para tareas de generación y revisión de código.
- Agentes multi-paso en local: con contexto largo y soporte de tool calling, el modelo puede encadenar pasos de razonamiento y acciones sobre herramientas en entornos donde la privacidad exige ejecución local en hardware Intel Arc.
- Despliegue con API compatible OpenAI/Anthropic: permite sustituir endpoints en la nube por un servidor local XeWay sin reescribir los clientes existentes, útil para prototipado y entornos con requisitos de soberanía de datos.
- Ejecución multi-chat en una sola tarjeta: los slots de batch permiten atender dos conversaciones concurrentes en una única Intel Arc B70, adecuado para estaciones de trabajo individuales o pequeños equipos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los únicos datos de rendimiento proporcionados son de paridad de la decodificación especulativa (3/3 en salida greedy) y mediciones de concurrencia con una tarjeta Intel Arc B70 a concurrencia 1 y 2, sin cifras concretas de throughput o latencia.

## Requisitos de hardware

- VRAM estimada: no disponible de forma exacta. El paquete completo ocupa 118,4 GiB, pero el diseño permite que los expertos que no caben en VRAM residan en RAM del sistema.
- RAM del sistema: 48-64 GB es el rango práctico para una sola tarjeta, según la model card.
- GPU recomendadas: Intel Arc Alchemist y Battlemage; las mediciones de referencia se hicieron con una Intel Arc B70.
- Compatibilidad con GPU consumer: sí, en tarjetas Intel Arc consumer con el motor XeWay; no hay soporte indicado para GPU NVIDIA o AMD.
- Opciones de despliegue: exclusivamente el motor XeWay (no compatible con llama.cpp, vLLM ni TGI). La API es compatible con OpenAI y Anthropic.
- Latencia y throughput: no disponibles (solo se mencionan mediciones a concurrencia 1 y 2 sin cifras).
- KV cache: reducible con `--kv int8`.
- Tabla n-gram (`ple.bin`, 50,67 GiB): se lee del fichero por defecto o se mantiene en RAM con `--ple-io ram`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Motor |
|---|---|---|---|---|---|
| XeWay/Qwen3.8-Flash-Next-AutoRound-Native-INT4 (este) | MoE 512 expertos, 10 activos; total no disponible | 262.144 | AutoRound4 + Q8_0 (~5,58 bpw) | qwen-community-1.0 | XeWay (Intel Arc) |
| XeWay/Qwen3.8-Flash-Next-AutoRound-Native-INT3 | MoE 512 expertos, 10 activos; total no disponible | 262.144 | AutoRound3 group-128 (3,25 bpw); 113,9 GB | qwen-community-1.0 | XeWay (Intel Arc) |
| XeWay/Qwen3.8-Flash-Next-AutoRound-Native-INT2 | MoE 512 expertos, 10 activos; total no disponible | 262.144 | AutoRound2 group-128 (2,25 bpw); 98,8 GB | qwen-community-1.0 | XeWay (Intel Arc) |
| Intel/Qwen3.8-Flash-Next-W4A16-AutoRound | MoE 512 expertos, 10 activos; total no disponible | no disponible | AutoRound W4A16 | no disponible | no disponible |

No se dispone de datos de benchmarks que permitan comparar el rendimiento frente a alternativas de otros ecosistemas.

## Limitaciones y advertencias

- El formato es propietario (`xeway-native-auto-round-v1`): no funciona con llama.cpp, vLLM ni TGI; requiere el motor XeWay y, por tanto, GPU Intel Arc.
- La licencia `qwen-community-1.0` (etiquetada como `other`) impone condiciones específicas de uso comercial que deben revisarse en el enlace de licencia antes de desplegar en producción.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta: es un empaquetado de terceros (XeWay) sobre la cuantización de Intel, sin validación comunitaria amplia.
- La tabla n-gram `ple.bin` ocupa 50,67 GiB y su lectura desde disco puede afectar la latencia si no se usa `--ple-io ram`, que a su vez exige más RAM.
- El contexto máximo de 262.144 tokens depende de `--max-context`; la configuración generada arranca en 131.072, y la KV cache a plena longitud puede consumir VRAM o RAM significativa incluso con `--kv int8`.
- No hay información sobre sesgos, idiomas soportados ni tasas de alucinación; al ser una cuantización INT4 de un modelo MoE, puede degradar calidad respecto al modelo original en tareas sensibles a precisión numérica.
- Las mediciones publicadas se limitan a una tarjeta B70 con concurrencia 1 y 2; el rendimiento con más tarjetas o mayor concurrencia no está documentado.
- La torre de visión se ejecuta con visión dinámica en CPU, lo que puede convertirse en cuello de botella en cargas intensivas de imagen o vídeo.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/XeWay/Qwen3.8-Flash-Next-AutoRound-Native-INT4
- Variante INT3: https://huggingface.co/XeWay/Qwen3.8-Flash-Next-AutoRound-Native-INT3
- Variante INT2: https://huggingface.co/XeWay/Qwen3.8-Flash-Next-AutoRound-Native-INT2
- Modelo base (cuantización Intel): https://huggingface.co/Intel/Qwen3.8-Flash-Next-W4A16-AutoRound
- Modelo original: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Licencia: https://huggingface.co/Qwen/Qwen3.8-Flash-Next/blob/main/LICENSE
- Motor XeWay: https://github.com/WelcomeToTheWeb/XeWay
