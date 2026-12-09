# vikasghodke/supertonic-3-fp16-onnx

## Resumen

Supertonic 3 fp16 ONNX es una compilación en media precisión (fp16) del modelo de síntesis de voz Supertonic 3, desarrollado originalmente por Supertone. Este repositorio concreto es un espejo (mirror) del trabajo de huwaiza, publicado por vikasghodke, que empaqueta el modelo para su ejecución en navegador mediante ONNX Runtime Web con aceleración WebGPU. El objetivo es hacer viable la síntesis de voz local en el navegador: mientras que la versión original en fp32 ocupa 398 MB, esta compilación reduce el peso a 201 MB sin pérdida perceptible de calidad sonora según las pruebas del autor.

El modelo resuelve el problema de desplegar TTS de calidad en entornos web sin depender de servidores ni de subidas de datos del usuario. Está pensado para aplicaciones de lectura en voz alta offline, como el lector Timbre (timbrereads.com), donde el usuario descarga el modelo una vez y la inferencia ocurre íntegramente en su equipo. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el repositorio upstream fue archivado el 9 de septiembre de 2026, lo que convierte este espejo en una copia de preservación.

La arquitectura subyacente no está detallada en la información disponible; el paquete se compone de cuatro submodelos ONNX (vector_estimator, vocoder, text_encoder y duration_predictor). No se especifican parámetros totales ni longitud de contexto, ya que se trata de un sistema TTS y no de un modelo de lenguaje generativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (sistema TTS compuesto por cuatro submodelos ONNX: vector_estimator, vocoder, text_encoder, duration_predictor) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16 (todos los submodelos salvo duration_predictor, que se mantiene en fp32); se probo int8 y se descarto por degradacion severa |
| Idiomas soportados | no disponible |
| Licencia | BigScience Open RAIL-M (pesos); codigo de ejemplo MIT (Supertone Inc.) |
| Formato de pesos | ONNX (fp16 y fp32) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo original ni sobre los datos de entrenamiento (número de tokens, composición del corpus, uso de RLHF o DPO). Lo que sí documenta la model card es la estructura del paquete de inferencia: cuatro grafos ONNX independientes que se encadenan para producir audio. El `vector_estimator` (128,4 MB en fp16) y el `vocoder` (50,7 MB) concentran la mayor parte del peso, mientras que el `text_encoder` ocupa 18,4 MB y el `duration_predictor` apenas 3,7 MB.

La innovación técnica destacable de esta compilación es el proceso de conversión a fp16. Una llamada directa a `convert_float_to_float16` genera un grafo que no carga, porque los nodos `Cast` originales siguen emitiendo float32 donde el grafo convertido espera float16. La solución aplicada consiste en redirigir únicamente los casts del grafo original a FLOAT16, dejando intactos los casts de frontera que añade el conversor para `keep_io_types`; en la práctica, dos nodos. Las entradas y salidas permanecen en float32, de modo que el código cliente no requiere cambios. Además, el `duration_predictor` se dejó deliberadamente en fp32 tras comprobar que una conversión a int8 producía 3,29 s de audio donde fp32 generaba 7,65 s, comprimiendo el habla al 43% del tiempo necesario y volviéndola ininteligible.

## Capacidades

- Síntesis de voz (text-to-speech) a partir de texto plano, con salida de audio.
- Ejecución en navegador mediante ONNX Runtime Web y WebGPU, sin backend servidor.
- Inferencia local y offline: el modelo se descarga una vez y el texto del usuario no se sube a ningún servidor.
- Control del número de pasos de muestreo (las mediciones se hicieron con 8 pasos).
- Predicción de duración de los segmentos de habla mediante un submodelo dedicado.
- No se documentan capacidades de clonación de voz, control de emociones, multilingüismo ni tool calling; no disponible.

## Casos de uso

- Lectura en voz alta de documentos en el navegador: el modelo se integra en una web que descarga los 201 MB una vez y sintetiza párrafos localmente, como hace Timbre en timbrereads.com/read-aloud. Es adecuado porque elimina la latencia de red y la subida de texto a terceros.
- Aplicaciones de accesibilidad: lectores de pantalla o asistentes para personas con discapacidad visual que necesitan voz sintética sin conexión, con la ventaja de que el procesamiento ocurre en el dispositivo del usuario.
- Herramientas de productividad offline: extensiones o PWA que convierten artículos, correos o apuntes en audio mientras el usuario trabaja sin conexión.
- Privacidad por diseño en sectores regulados: la inferencia local evita enviar contenido sensible (informes médicos, documentos legales) a servidores externos, lo que facilita el cumplimiento de requisitos de protección de datos.
- Prototipado rápido de interfaces de voz: al ejecutarse en WebGPU sobre Chrome o Safari recientes, permite validar experiencias TTS en un navegador de escritorio sin montar infraestructura.
- Distribución de contenido educativo en zonas con conectividad limitada: una vez descargado el modelo, la síntesis funciona sin red, útil para entornos con ancho de banda intermitente.

## Benchmarks y rendimiento

La model card no incluye benchmarks de calidad de voz (MOS, WER) ni comparaciones con otros sistemas TTS. Sí aporta mediciones de rendimiento en navegador con ONNX Runtime Web 1.31.1, WebGPU y 8 pasos de muestreo:

| Dispositivo | Carga | Velocidad en caliente | 5.000 palabras |
|---|---|---|---|
| MacBook (M3 Pro), Chrome 157 | 88 s | 24,7× tiempo real | sin paradas, margen de 7,0 s |
| iPhone 17, Safari 27 | 88 s | 12,0× tiempo real | no disponible |
| Android de gama baja (Snapdragon 685) | no completó la descarga en ninguna precisión | no disponible | no disponible |

No se han publicado resultados de benchmarks de calidad en la información disponible.

## Requisitos de hardware

- Espacio en disco y descarga: 201,2 MB para el paquete fp16 completo (frente a 398,1 MB en fp32).
- Memoria: no se especifica VRAM ni RAM necesaria; el modelo se ejecuta en el navegador con WebGPU, por lo que el límite práctico lo marca la GPU integrada o dedicada del dispositivo.
- GPU recomendadas: Apple Silicon (M3 Pro medido), iPhone 17 (medido); cualquier GPU compatible con WebGPU en Chrome o Safari recientes. No hay datos para GPUs de escritorio dedicadas (A100, H100, RTX 4090).
- Cabe en hardware de consumo: sí, al menos en MacBook con M3 Pro e iPhone 17; un Android de gama baja con Snapdragon 685 no completó la descarga.
- Opciones de despliegue: ONNX Runtime Web (WebGPU) en navegador; el formato ONNX también permite inferencia nativa con ONNX Runtime, aunque no se documenta en la ficha.
- Latencia y throughput: 24,7× tiempo real en MacBook M3 Pro con Chrome 157 y 12,0× en iPhone 17 con Safari 27; la carga inicial es de 88 s en ambos casos.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. La única comparación interna es entre la versión fp32 (398,1 MB) y esta fp16 (201,2 MB), que según el autor suena igual. No hay datos de otros sistemas TTS (por ejemplo, Piper, Kokoro o Coqui) en la información disponible, por lo que no se puede establecer una comparativa rigurosa de parámetros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- El repositorio upstream fue archivado el 9 de septiembre de 2026; este espejo existe para evitar que los ficheros desaparezcan, pero no hay mantenimiento activo.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso en producción ni validación comunitaria.
- El `duration_predictor` no se convirtió a fp16 ni a int8; la versión int8 produjo audio ininteligible (3,29 s frente a 7,65 s en fp32), por lo que cualquier intento de cuantizarlo de nuevo debe validarse con cuidado.
- La conversión a fp16 requiere el ajuste manual de los nodos `Cast`; una conversión directa genera un grafo que no carga.
- No se documentan idiomas soportados, sesgos, tasas de alucinación ni calidad subjetiva (MOS); no disponible.
- Licencia Open RAIL-M: permite uso comercial y redistribución, pero impone condiciones, en particular las restricciones de uso del Attachment A, que deben transmitirse a los usuarios finales como términos exigibles.
- El código de ejemplo es MIT y los pesos Open RAIL-M; una auditoría automática que lea un solo fichero LICENSE por archivo puede clasificar mal la licencia.
- Un Android de gama baja (Snapdragon 685) no completó la descarga, lo que limita el despliegue en dispositivos de gama entrada.
- No hay datos sobre el comportamiento con textos muy largos, idiomas distintos del inglés (si el modelo original los soporta) ni estabilidad en sesiones prolongadas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/vikasghodke/supertonic-3-fp16-onnx
- Espejo original de huwaiza: https://huggingface.co/huwaiza/supertonic-3-fp16-onnx
- Modelo base Supertonic 3: https://huggingface.co/supertone-oss-archive/supertonic-3
- Demo en vivo (Timbre): https://timbrereads.com/read-aloud
- Documentación de ONNX Runtime Web: https://onnxruntime.ai/docs/tutorials/web/
