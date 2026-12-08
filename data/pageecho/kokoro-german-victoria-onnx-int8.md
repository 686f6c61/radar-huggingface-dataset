# PageEcho/kokoro-german-victoria-onnx-int8

## Resumen

Kokoro German Victoria ONNX int8 es un espejo del export ONNX cuantizado a int8 del modelo kikiri-tts/kikiri-german-victoria, un ajuste fino en aleman de Kokoro-82M con una unica voz femenina llamada Victoria. Kokoro-82M es una arquitectura de sintesis de voz basada en StyleTTS 2 con 82 millones de parametros, y este derivado concreto lo publica PageEcho, desarrollador de una aplicacion de lectura offline para iOS e iPadOS, para garantizar que los ficheros exactos con los que se verifico su funcionalidad sigan disponibles de forma permanente.

El modelo resuelve la sintesis de voz en aleman en dispositivo (on-device), sin conexion a red, con un peso de tan solo 114,7 MB repartidos en dos ficheros: `model.int8.onnx` (114,2 MB) y `voices.bin` (0,5 MB). No es un modelo nuevo: los ficheros son identicos byte a byte a los del repositorio original de Benjamin Wegener, en la revision `bef5891ef3be95fd1d09234b0920143ad8d47b85`, e incluyen las notas de integracion que PageEcho documenta tras su uso en produccion en iOS.

Su relevancia actual radica en que demuestra un caso real de despliegue de TTS neuronal en movil con licencia Apache 2.0, sin dependencia de eSpeak (GPL-3) y con un front-end de grafema a fonema propio construido a partir de pronunciaciones de Wiktionary. La model card aporta mediciones concretas de calidad (WER del 3,9 % en frases periodisticas alemanas) que permiten evaluar el modelo con datos verificables.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Kokoro-82M (basada en StyleTTS 2), ajuste fino en aleman, cuantizacion dinamica de pesos int8 |
| Parametros totales | 82 millones (modelo base Kokoro-82M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | maximo 510 tokens de entrada por peticion |
| Tipos de cuantizacion | int8 (cuantizacion dinamica de pesos) |
| Idiomas soportados | aleman (de) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`model.int8.onnx`), voice pack binario (`voices.bin`) |

Otras especificaciones de inferencia:

| Parametro | Valor |
|---|---|
| Entradas | `tokens` int64 `[1, N]`, `style` float32 `[1, 256]`, `speed` float32 `[1]` |
| Salida | `audio` float32, 24 kHz, mono |
| Voice pack | `voices.bin`, float32 en crudo `[510, 256]`; la fila se elige por el numero de tokens |
| Voces | una sola (Victoria) |
| Tamano del repositorio | 0,1 GB |
| Ficheros | `model.int8.onnx` (114,2 MB), `voices.bin` (0,5 MB), `SHA256SUMS` |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Kokoro-82M, un modelo de sintesis de voz basado en StyleTTS 2 con 82 millones de parametros. StyleTTS 2 combina un codificador de estilo y un decodificador acustico con un discriminador basado en modelos de lenguaje para el entrenamiento adversario, lo que permite generar voz con prosodia natural a partir de un vector de estilo de 256 dimensiones. En este caso, el vector de estilo se selecciona del voice pack `voices.bin` en funcion del numero de tokens de la entrada, de modo que la fila elegida determina las caracteristicas de la voz Victoria.

El ajuste fino en aleman lo realizo kikiri-tts sobre el modelo base de hexgrad, y posteriormente Benjamin Wegener genero el export ONNX y aplico la cuantizacion dinamica de pesos a int8. No se dispone de informacion sobre el volumen de datos de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card original indica que no se realizo una comparacion formal entre int8 y fp32. Una innovacion destacable del ecosistema es el front-end de grafema a fonema propio de PageEcho, construido con pronunciaciones de Wiktionary (CC BY-SA 4.0) y un modelo pequeno para palabras fuera de la tabla, que evita la dependencia de espeak-ng.

## Capacidades

- Sintesis de voz en aleman con una unica voz femenina (Victoria).
- Generacion de audio a 24 kHz mono en formato float32.
- Control de velocidad de habla mediante la entrada `speed`.
- Seleccion de estilo de voz mediante el vector de 256 dimensiones del voice pack.
- Inferencia en dispositivo sin conexion a red, adecuada para aplicaciones moviles.
- Procesamiento de entradas de hasta 510 tokens por peticion, con necesidad de dividir frases largas en fragmentos.
- No soporta tool calling ni function calling (es un modelo TTS, no un LLM).
- No soporta agentes ni razonamiento multi-paso.
- No soporta vision ni audio de entrada.
- No dispone de modo thinking.

## Casos de uso

- Lectura por voz en aplicaciones moviles: PageEcho lo integra como la voz "Kokoro Deutsch" en su aplicacion de lectura offline para iOS e iPadOS, sintetizando texto aleman en el dispositivo sin enviar datos a servidores externos, lo que protege la privacidad del usuario.
- Audiolibros y contenido largo en aleman: el modelo puede narrar parrafos completos dividiendo el texto en fragmentos de hasta 510 tokens; su tamano de 114,7 MB permite incluirlo en el binario de la aplicacion sin inflar la descarga.
- Accesibilidad para personas con discapacidad visual: integrado en lectores de pantalla o aplicaciones de asistencia, convierte texto aleman en voz inteligible con una latencia adecuada para uso interactivo.
- Aprendizaje de aleman: la sintesis de pronunciacion con un front-end de grafema a fonema preciso (90,6 % de palabras exactas en el conjunto de validacion) permite generar ejemplos de pronunciacion para estudiantes.
- Sistemas de navegacion o avisos por voz sin conexion: el modelo puede generar indicaciones habladas en aleman en dispositivos sin conectividad, como sistemas de navegacion para vehiculos o dispositivos IoT.
- Prototipado rapido de interfaces de voz: al ser un modelo ONNX de 114 MB con licencia Apache 2.0, se puede integrar en pipelines de prueba con sherpa-onnx o en aplicaciones de escritorio para validar experiencias de voz antes de invertir en infraestructura mayor.
- Generacion de contenido multimedia: produccion de narraciones para videos, podcasts o material educativo en aleman con una voz consistente y sin coste por inferencia en la nube.

## Benchmarks y rendimiento

Las mediciones publicadas por PageEcho se realizaron en un Mac los dias 11 y 12 de noviembre de 2026, y describen el modelo junto con el front-end aleman propio de PageEcho, no el modelo de forma aislada.

| Metrica | Resultado |
|---|---|
| Tasa de error de palabra (WER) en 60 frases periodisticas alemanas transcritas con Whisper large-v3-turbo, con front-end de PageEcho | 3,9 % |
| Tasa de error de palabra (WER) en las mismas frases, con fonemas de eSpeak | 6,5 % |
| Precision exacta del front-end en palabras no vistas (held-out) | 90,6 % |
| Tasa de error de fonemas del front-end en palabras no vistas | 1,20 % |

No se midieron la velocidad ni el consumo de memoria en un iPhone, y no se realizo ninguna prueba de escucha subjetiva. La model card original indica una velocidad aproximadamente en tiempo real en la CPU de un telefono de gama Pixel, pero no se aportan cifras concretas de latencia o throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo pesa 114,7 MB en disco y, al ser int8, su huella en memoria es del orden de centenares de megabytes incluyendo el runtime ONNX.
- GPU recomendadas: no se especifican; el modelo esta disenado para CPU en dispositivos moviles.
- Cabe en GPU de consumo: si, en cualquier GPU consumer moderna (RTX 3060 o superior) e incluso en CPU.
- Cabe en dispositivos moviles: si, es su objetivo principal (iPhone, iPad, telefonos Android de gama Pixel).
- Opciones de despliegue: ONNX Runtime, sherpa-onnx (con instrucciones en el repositorio original), integracion nativa en aplicaciones iOS/iPadOS.
- Latencia y throughput estimados: aproximadamente tiempo real en CPU de telefono de gama Pixel segun la model card original; sin cifras formales publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Kokoro German Victoria ONNX int8 (este) | 82 M | 510 tokens | Aleman | Apache 2.0 | ONNX int8 | Voz unica, optimizado para movil |
| hexgrad/Kokoro-82M | 82 M | 510 tokens | Multiples | Apache 2.0 | Safetensors, ONNX | Modelo base multilingue, mas voces |
| kikiri-tts/kikiri-german-victoria | 82 M | 510 tokens | Aleman | Apache 2.0 | No disponible | Ajuste fino aleman original, sin cuantizar |
| Benjamin-Wegener/kokoro-german-victoria-onnx-int8 | 82 M | 510 tokens | Aleman | Apache 2.0 | ONNX int8 | Export original del que este es espejo |

No se dispone de datos de benchmarks comparativos entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Solo admite aleman y una unica voz (Victoria); no es multilingue ni permite cambiar de hablante.
- La entrada esta limitada a 510 tokens por peticion; las frases mas largas deben dividirse en fragmentos para evitar truncamientos.
- El caracter `ʏ` (u corta) no esta en el vocabulario; debe mapearse a `y` antes de tokenizar.
- Los nombres de los tensores y el voice pack difieren de Kokoro-82M: las entradas son `tokens`/`style`/`speed` y el voice pack tiene 510 filas en lugar de 512.
- Es una voz sintetica: su salida debe etiquetarse como generada por IA cuando la ley lo exija (por ejemplo, el articulo 50 del Reglamento europeo de IA).
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero la sintesis puede producir pronunciaciones incorrectas en palabras fuera del vocabulario del front-end (tasa de error de fonemas del 1,20 % en palabras no vistas).
- No se realizo una comparacion formal entre la cuantizacion int8 y fp32, por lo que se desconoce la perdida exacta de calidad respecto al modelo sin cuantizar.
- No se midieron velocidad ni memoria en iPhone, ni se hizo prueba de escucha subjetiva; las metricas de calidad se basan en transcripcion automatica con Whisper.
- Este repositorio es un espejo no afiliado ni respaldado por kikiri-tts, Benjamin Wegener ni hexgrad; para actualizaciones debe consultarse el repositorio original.
- La licencia Apache 2.0 permite uso comercial, pero deben conservarse los ficheros `LICENSE` y `NOTICE` sin modificar.

## Enlaces

- Repositorio del espejo: https://huggingface.co/PageEcho/kokoro-german-victoria-onnx-int8
- Repositorio original del export ONNX: https://huggingface.co/Benjamin-Wegener/kokoro-german-victoria-onnx-int8
- Modelo ajustado en aleman: https://huggingface.co/kikiri-tts/kikiri-german-victoria
- Modelo base Kokoro-82M: https://huggingface.co/hexgrad/Kokoro-82M
- Aplicacion PageEcho en App Store: https://apps.apple.com/app/id6755965837
- Sitio web de PageEcho: https://page-echo.com
