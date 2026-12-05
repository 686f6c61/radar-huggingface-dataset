# pnnbao-ump/VieNeu-TTS-q4-gguf

## Resumen

VieNeu-TTS-q4-gguf es una cuantización a 4 bits en formato GGUF del modelo VieNeu-TTS, un sistema de síntesis de voz (text-to-speech) en vietnamita con clonación de voz instantánea desarrollado por Phạm Nguyễn Ngọc Bảo (usuario pnnbao-ump). El modelo está pensado para ejecutarse en dispositivo (on-device), incluso sobre CPU, y genera audio a 24 kHz a partir de una referencia de voz de entre 3 y 5 segundos. Esta variante concreta empaqueta el modelo base en GGUF para facilitar su despliegue en entornos con recursos limitados.

El modelo se apoya en un backbone de tipo Qwen 0.5B en formato de chat (lenguaje) acoplado al códec de audio NeuCodec, con una ventana de contexto de 2048 tokens compartida entre texto y habla. Con 552.914.304 parámetros totales y un repositorio de 0,8 GB, es un modelo compacto orientado a inferencia local y offline. La model card indica que esta versión está obsoleta y recomienda migrar a VieNeu-TTS v3 Turbo, que ofrece audio a 48 kHz y clonación de voz instantánea en tiempo real sobre CPU.

Es relevante ahora porque ocupa un nicho muy específico (TTS vietnamita con clonación de voz y ejecución offline en CPU) y porque su licencia Apache 2.0 facilita el uso comercial, si bien su estado de mantenimiento y su limitación a un único idioma condicionan su adopción en producción.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone Qwen 0.5B (LM en formato chat) + codec NeuCodec (ONNX, con cuantización) |
| Parametros totales | 552.914.304 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens compartidos entre texto y habla |
| Tipos de cuantizacion | q4 (GGUF); el codec NeuCodec soporta ONNX y cuantización |
| Idiomas soportados | vietnamita (vi); con code-switching vietnamita-inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repositorio de 0,8 GB) |

## Arquitectura y entrenamiento

El modelo combina un backbone de lenguaje Qwen de 0,5B parámetros en formato de chat con el códec de audio NeuCodec, que soporta exportación a ONNX y cuantización. La salida es una forma de onda sintetizada a 24 kHz. La ventana de contexto de 2048 tokens se comparte entre la secuencia de texto y la de habla, lo que condiciona la longitud máxima de las entradas procesables en una sola pasada. El modelo incluye watermarking (marca de agua) en el audio generado.

El entrenamiento se realizó sobre aproximadamente 1000 horas de voz vietnamita de alta calidad (dataset VieNeu-TTS-1000h), con preentrenamiento sobre el dataset Emilia y el dataset VieNeuCodec. La model card menciona como mejoras respecto a la versión de 140 horas una pronunciación más precisa y estable, soporte de code-switching vietnamita-inglés, mejor fidelidad en la clonación de voz y síntesis en tiempo real o más rápida tanto en CPU como en GPU. No se detalla en la información disponible el uso de RLHF, DPO ni otras etapas de alineación.

## Capacidades

- Síntesis de voz en vietnamita de alta calidad a 24 kHz.
- Clonación de voz instantánea a partir de una referencia de 3 a 5 segundos.
- Soporte de múltiples voces de referencia (10 voces predefinidas: masculinas y femeninas, con acentos del norte y del sur).
- Code-switching entre vietnamita e inglés dentro de una misma locución.
- Ejecución totalmente offline, sin dependencias de red.
- Síntesis en tiempo real o más rápida sobre CPU o GPU.
- Interfaz mediante API de Python, CLI y aplicación Gradio.
- Watermarking del audio generado.
- No se documentan en la información disponible capacidades de tool calling, agentes ni visión.

## Casos de uso

- Lectura de contenidos en vietnamita para aplicaciones de accesibilidad: el modelo convierte texto en voz a 24 kHz de forma offline, adecuado para lectores de pantalla o audiolibros en dispositivos sin conexión.
- Clonación de voz para doblaje y localización: con una referencia de 3 a 5 segundos se puede replicar una voz concreta para generar locuciones en vietnamita, útil en producción de contenido multimedia.
- Asistentes de voz embebidos en dispositivos de gama baja: al ejecutarse en CPU y en formato GGUF cuantizado a 4 bits, puede integrarse en hardware sin GPU dedicada.
- Generación de avisos y notificaciones habladas en vietnamita: la ventana de 2048 tokens permite sintetizar mensajes de longitud moderada en tiempo real para sistemas de atención telefónica o altavoces inteligentes.
- Prototipado rápido de productos de voz: la API de Python, la CLI y la demo Gradio permiten iterar sobre voces y textos sin infraestructura de servidor.
- Investigación en TTS multilingüe con code-switching: sirve como base para estudiar transiciones vietnamita-inglés y evaluar la fidelidad de clonación en un modelo compacto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 552,9 M de parámetros y cuantización q4 el peso del modelo es reducido (repositorio de 0,8 GB), por lo que la huella de memoria es moderada.
- GPU recomendadas: no se especifican modelos concretos; la model card indica que el modelo funciona en CPU o GPU y sugiere usar CPU o la versión cuantizada en caso de OOM de VRAM.
- Cabe en GPU de consumo: sí, previsiblemente en tarjetas de consumo actuales, aunque no se detallan modelos concretos en la información disponible.
- Opciones de despliegue: formato GGUF (compatible con runners de GGUF), API de Python, CLI y Gradio; el codec NeuCodec soporta ONNX.
- Latencia y throughput: la model card afirma síntesis en tiempo real o más rápida en CPU o GPU, sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Estado |
|---|---|---|---|---|---|
| VieNeu-TTS-q4-gguf (este) | 552,9 M | 2048 tokens | Vietnamita | Apache 2.0 | Obsoleto, recomienda migrar a v3 Turbo |
| VieNeu-TTS v3 Turbo | no disponible | no disponible | Vietnamita | no disponible | Versión recomendada por el autor (48 kHz) |
| VieNeu-TTS (base) | no disponible | 2048 tokens | Vietnamita | Apache 2.0 | Modelo base del que deriva esta cuantización |
| NeuTTS Air (Neuphonic) | no disponible | no disponible | no disponible | no disponible | Modelo base citado por el autor |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Modelo marcado como obsoleto y sin mantenimiento por el autor; se recomienda usar VieNeu-TTS v3 Turbo en su lugar.
- Soporte limitado al vietnamita (con code-switching a inglés); no es un modelo multilingüe general.
- Ventana de contexto de 2048 tokens compartida entre texto y habla, lo que limita la longitud de las entradas.
- Riesgo de clonación de voz fraudulenta: la clonación instantánea exige controles de consentimiento y uso responsable; el modelo incorpora watermarking, pero no elimina el riesgo de suplantación.
- La calidad de la clonación depende de la referencia: muestras poco claras producen peor coincidencia de voz.
- Requiere la dependencia del sistema eSpeak NG (libespeak) para su funcionamiento.
- Riesgo de alucinación o errores de pronunciación en textos fuera de dominio, aunque la model card no cuantifica tasas.
- No se documentan sesgos específicos en la información disponible.
- Licencia Apache 2.0 permite uso comercial, pero al estar obsoleto conviene evaluar la migración antes de desplegarlo en producción.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/pnnbao-ump/VieNeu-TTS-q4-gguf
- Modelo base: https://huggingface.co/pnnbao-ump/VieNeu-TTS
- Versión recomendada (v3 Turbo): https://huggingface.co/pnnbao-ump/VieNeu-TTS-v3-Turbo
- Repositorio GitHub: https://github.com/pnnbao97/VieNeu-TTS
- Modelo base citado (NeuTTS Air): https://huggingface.co/neuphonic/neutts-air
- Dataset VieNeu-TTS-1000h: https://huggingface.co/datasets/pnnbao-ump/VieNeu-TTS-1000h
- Dataset VieNeu-TTS-140h: https://huggingface.co/datasets/pnnbao-ump/VieNeu-TTS-140h
- Apoyo al autor: https://buymeacoffee.com/pnnbao
