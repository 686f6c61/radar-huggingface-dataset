# XeWay/NemoChonk-Nano-95B-A7B-AutoRound-Native-MXFP4

## Resumen
NemoChonk Nano 95B-A7B AutoRound Native MXFP4 es un empaquetado de inferencia en formato propietario de XeWay Native del modelo NemoChonk Nano (Mistral 5 Nano 95B-A7B), una mezcla de expertos (MoE) de 95.000 millones de parámetros totales con 7.000 millones activos por token. Lo publica el usuario XeWay a partir de la cuantización AutoRound W4A16-g64 de urakozz, derivada a su vez del checkpoint de vista previa de Mistral AI. El objetivo no es entrenar un modelo nuevo, sino ofrecer una distribución lista para ejecutar en GPUs Intel Arc (Alchemist y Battlemage) mediante el motor XeWay, con API compatible con OpenAI y Anthropic.

La relevancia de este paquete reside en cómo combina formatos: mantiene las 29 capas de expertos enrutados en MXFP4 sin doble cuantización (4,25 bits por peso), conserva 224 proyecciones gated-delta en AutoRoundG64Rot128, preempaqueta 190 matrices densas, de embedding y de cabeza en Q8_0, y añade la torre de visión Pixtral y el bloque MTP del propio modelo para decodificación especulativa. Todo ello en un único contenedor autocontenido de 57,4 GB (53,5 GiB), sin shards GGUF.

La ficha es pertinente ahora porque el modelo declara un contexto de hasta 1.048.576 tokens verificado en recuperación tipo needle a 117.671 tokens, soporte multimodal de imagen a texto, hasta 16 chats concurrentes con reutilización de prefijo y un reparto por capas entre varias tarjetas Intel Arc. Es un caso poco común de stack de inferencia nativo para hardware Intel en un modelo MoE de gran tamaño.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrida tipo NemoChonk: 32 bloques gated-delta-product (GDP), 8 bloques NoPE MQA/indexer, 4 bloques dense-FFN, 28 bloques latent-MoE y bloque MTP; torre de visión Pixtral |
| Parametros totales | 95B (según denominación 95B-A7B) |
| Parametros activos | 7B (10 expertos activos + 1 compartido de 512 enrutados por token) |
| Longitud de contexto | Hasta 1.048.576 tokens (`--max-context`); configuración generada por defecto: 131.072 tokens |
| Tipos de cuantizacion | Expertos enrutados MXFP4 sin pérdida (E2M1 + E8M0/32, 4,25 bpw); proyecciones gated-delta en AutoRoundG64Rot128 (4,25 bpw); 190 tensores densos/embed/head en Q8_0 (8,50 bpw); vectores, routers y normas en BF16/F32 exactos; visión Pixtral en BF16/F32 |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (enlace en la model card) |
| Formato de pesos | XeWay Native pack (`xeway-native-nemochonk-v1`, arquitectura `nemochonk`); sin shards GGUF |

## Arquitectura y entrenamiento
El modelo base es Mistral 5 Nano 95B-A7B en versión de vista previa: una arquitectura híbrida que combina 32 bloques gated-delta-product (GDP), 8 bloques NoPE MQA con indexer, 4 bloques dense-FFN y 28 bloques latent-MoE, más un bloque MTP (multi-token prediction) que actúa como drafter propio. Cada capa MoE enrutada dispone de 512 expertos con 10 activos y 1 compartido por token. La model card indica explícitamente que no existe tabla PLE/Engram. La parte multimodal se resuelve con una torre de visión Pixtral nativa almacenada en `vision.bin`/`vision.txt` con 277 tensores y 3.339.243.520 bytes, incluyendo torre y merger en BF16/F32 y una fila derivada `v.token_embd.img_break`.

La distribución aquí publicada no entrena el modelo: es una reempaquetado de la cuantización AutoRound W4A16-g64 de urakozz (revisión `0014ce4321ab80f8347e16149e6bddeae0a8c6de`). Las innovaciones técnicas del empaquetado incluyen: preservar los 29 bloques de expertos enrutados (incluido el bloque MTP 40) en MXFP4 sin pérdida para evitar la doble cuantización; mantener 224 proyecciones gated-delta en AutoRoundG64Rot128 (códigos simétricos de 4 bits por grupo de 64 con una escala FP16 y rotación H128 normalizada previa, aplicada en tiempo de ejecución); y preempaquetar 190 matrices densas, de embedding y de cabeza en Q8_0, lo que según el autor reduce el tamaño en disco en 2,87 GB, el tiempo de arranque en torno al 34 % y habilita `nc_embed_q8_0` residente en GPU. También se convierte el tokenizador desde `tekken.json` (tekken-num3, 262.144 entradas de vocabulario, 532.391 merges y plantilla de chat de Mistral 5).

## Capacidades
- Generación de texto y razonamiento con arquitectura MoE de 95B totales y 7B activos.
- Entrada de imagen y salida de texto (pipeline `image-text-to-text`) mediante torre de visión Pixtral nativa con préstamo dinámico de visión.
- Contexto muy largo: hasta 1.048.576 tokens, con prueba verificada de recuperación tipo needle a 117.671 tokens y rechazo HTTP 400 por exceso de longitud a 139.183 tokens.
- Decodificación especulativa mediante el propio bloque MTP del modelo (`--spec 3`; `--spec 0` la desactiva).
- Hasta 16 chats concurrentes con partición temporal (`--batch N`), reutilización de prefijo y caché de conversación en RAM o disco.
- API compatible con OpenAI y Anthropic a través del motor XeWay.
- Soporte de reparto por capas entre varias tarjetas Intel Arc y offload opcional de expertos a RAM del host (`NC_SPILL=1`).
- No dispone de entrada de vídeo ni de generación de imágenes.
- No se documenta explícitamente soporte de tool calling o function calling en la información disponible; no disponible.

## Casos de uso
- Atención al cliente con contexto largo: el modelo puede mantener conversaciones multi-turno con hasta 1.048.576 tokens de contexto y reutilización de prefijo, lo que permite adjuntar historiales extensos o documentación de producto sin truncar.
- Procesamiento de documentos con imágenes: al aceptar imagen y texto, sirve para extraer información de capturas, formularios o diagramas y responder preguntas sobre ellos en el mismo flujo.
- Despliegue en estaciones locales con Intel Arc: para equipos con una o varias Arc Pro B70 de 32 GB, el paquete permite ejecutar un MoE de 95B con reparto por capas y offload a RAM, sin depender de GPUs NVIDIA.
- Servicio multi-cliente en una sola máquina: los 16 slots concurrentes con partición temporal y caché de conversación en RAM o disco encajan en backends internos con varios usuarios simultáneos.
- Recuperación sobre corpus extensos (RAG de largo alcance): el contexto verificado de más de 117K tokens permite pasar documentos completos en lugar de fragmentos, reduciendo pérdidas de contexto.
- Aceleración con decodificación especulativa: el bloque MTP integrado reduce la latencia de generación en cargas interactivas sin necesidad de un modelo drafter externo.
- Evaluación de cuantizaciones: al coexistir este paquete MXFP4 con las variantes INT3 e INT2 del mismo autor, sirve para comparar calidad, huella en disco y velocidad en el mismo motor.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

Los únicos datos medidos que aparecen en la model card son de infraestructura: la medición se realizó en 2× Intel Arc Pro B70 de 32 GB (`xe0` PCI `0000:03:00.0` + `xe1`), con reparto de capas 21 en dos tarjetas, y se cualificó `parallel 2` y un único slot `w9`. No se detallan cifras de throughput ni latencia en la parte disponible de la ficha; el texto se corta en ese punto.

## Requisitos de hardware
- VRAM estimada: el pack ocupa 57,4 GB (53,5 GiB) en disco; con reparto de capas 21 en dos tarjetas de 32 GB cabe completo en VRAM. Con una sola tarjeta de 32 GB o menos, parte de los pesos queda en RAM del host o se lee del archivo (`NC_SPILL=1` opcional para offload de expertos).
- GPU recomendadas: Intel Arc Alchemist y Battlemage; medido en 2× Intel Arc Pro B70 de 32 GB. Configuraciones de 4, 6 y 8 tarjetas, así como formas Alchemist y de menor VRAM, están sin medir en hardware según el autor (cubiertas solo por tests unitarios de ajuste y layout de XeWay).
- GPU de consumo: no disponible; el motor XeWay está orientado a Intel Arc y no se documentan requisitos para GPUs de consumo NVIDIA o AMD.
- Opciones de despliegue: exclusivamente el motor XeWay (librería `xeway`), con API compatible OpenAI y Anthropic; no hay shards GGUF, por lo que no se puede usar con llama.cpp, Ollama, vLLM ni TGI en este formato.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| XeWay/NemoChonk-Nano-95B-A7B-AutoRound-Native-MXFP4 (este) | 95B totales / 7B activos | Hasta 1.048.576 tokens | XeWay Native pack, 57,4 GB | mistral-5-ecosystem-open-weight-license | Hugging Face, 0 descargas |
| XeWay/NemoChonk-Nano-95B-A7B-AutoRound-Native-INT3 | 95B totales / 7B activos | Hasta 1.048.576 tokens | XeWay Native pack, 48,6 GB | mistral-5-ecosystem-open-weight-license | Hugging Face |
| XeWay/NemoChonk-Nano-95B-A7B-AutoRound-Native-INT2 | 95B totales / 7B activos | Hasta 1.048.576 tokens | XeWay Native pack, 36,9 GB | mistral-5-ecosystem-open-weight-license | Hugging Face |
| urakozz/NemoChonk-Nano-95B-A7B-Preview-W4A16-g64-AutoRound | 95B totales / 7B activos | no disponible | AutoRound W4A16-g64 | mistral-5-ecosystem-open-weight-license | Hugging Face |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95B totales / 7B activos | no disponible | Pesos originales | mistral-5-ecosystem-open-weight-license | Hugging Face |

Las tres variantes de XeWay difieren solo en la cuantización de expertos (MXFP4 sin pérdida, AutoRound3 grupo 128 a 3,25 bpw y AutoRound2 grupo 128 a 2,25 bpw) y en el tamaño resultante. No se dispone de benchmarks comparativos entre ellas en la información proporcionada.

## Limitaciones y advertencias
- Formato propietario: solo se ejecuta con el motor XeWay; no es compatible con llama.cpp, Ollama, vLLM ni TGI, lo que limita la portabilidad.
- Hardware restringido: orientado a Intel Arc; las configuraciones de 4, 6 y 8 tarjetas, Alchemist y VRAM reducida no están medidas en hardware.
- Modelo en vista previa (`Preview`): puede haber cambios en el checkpoint base y en el comportamiento.
- Idiomas soportados no documentados; no se puede asumir cobertura multilingüe más allá de lo que indique el modelo base.
- Sin soporte de vídeo ni generación de imágenes, pese a ser un pipeline image-text-to-text.
- Licencia `mistral-5-ecosystem-open-weight-license`: conviene revisar sus términos antes de uso comercial; no es una licencia permisiva estándar.
- Riesgo de alucinación y sesgos: no se documentan evaluaciones de seguridad ni de sesgo en la información disponible.
- El contexto máximo de 1.048.576 tokens es una capacidad del motor; el uso real a esa longitud depende de la memoria disponible y del reparto entre VRAM y RAM.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin validación comunitaria.

## Enlaces
- Repositorio principal: https://huggingface.co/XeWay/NemoChonk-Nano-95B-A7B-AutoRound-Native-MXFP4
- Variante INT3: https://huggingface.co/XeWay/NemoChonk-Nano-95B-A7B-AutoRound-Native-INT3
- Variante INT2: https://huggingface.co/XeWay/NemoChonk-Nano-95B-A7B-AutoRound-Native-INT2
- Cuantización AutoRound base: https://huggingface.co/urakozz/NemoChonk-Nano-95B-A7B-Preview-W4A16-g64-AutoRound
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Licencia: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/blob/main/LICENSE.md
- Motor XeWay: https://github.com/WelcomeToTheWeb/XeWay
