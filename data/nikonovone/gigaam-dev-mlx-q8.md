# nikonovone/GigaAM-Dev-MLX-Q8

## Resumen

GigaAM-Dev-MLX-Q8 es una conversión optimizada para Apple Silicon del modelo de reconocimiento automático del habla (ASR) GigaAM-Dev-GGUF, publicado por el usuario nikonovone. Se trata de un modelo de transcripción de voz basado en arquitectura RNNT (Recurrent Neural Network Transducer), derivado de ai-sage/GigaAM-v4 y afinado por alesha-pro, orientado a dictado local en macOS con soporte principal para ruso e inglés.

La conversión no implica reentrenamiento: se conservan los bloques de cuantización Q8_0 originales y se reorganiza su disposición en memoria para aprovechar Metal y MLX en chips Apple Silicon. El objetivo declarado es reducir la latencia y el consumo de memoria en inferencia local, logrando una latencia mediana de 39,9 ms frente a los 60,1 ms de la versión GGUF original en un Apple M4 con 16 GB de memoria unificada.

El modelo se distribuye con pesos en dos formatos (un fichero nativo Hex y un safetensors para MLX) y requiere un runtime específico (fork de Hex con soporte MLX), ya que los cargadores genéricos como mlx-lm o Transformers no implementan esta disposición. Es relevante para desarrolladores que quieran integrar dictado offline en aplicaciones de macOS sin depender de servicios en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RNNT (Recurrent Neural Network Transducer) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (bloques de 8 bits con escalas FP16) |
| Idiomas soportados | Ruso (ru), ingles (en) |
| Licencia | MIT |
| Formato de pesos | GigaAM.q8 (nativo Hex, 264.306.688 bytes), metal.safetensors (MLX, 262.061.938 bytes) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura RNNT, un esquema de transcripción end-to-end que combina un encoder acústico con un predictor y una red conjunta para alinear secuencias de audio y texto. El modelo base es ai-sage/GigaAM-v4, convertido a GGUF por handy-computer y afinado posteriormente por alesha-pro usando datos sintéticos generados con Silero TTS. La variante Q8_0 fue la empleada como origen de esta conversión.

La contribución de nikonovone consiste exclusivamente en una reorganización de los tensores para MLX y Metal: 133 matrices Q8 con signo reordenadas y sus escalas FP16 originales, sin entrenamiento adicional. El fichero nativo Hex incluye una disposición alineada con entradas del predictor precalculadas. Se verificó que el decodificador nativo en C++ coincide con la implementación MLX Q8 previa en 25 entradas (voz sintética, silencio, ruido y clips truncados), aunque no se realizó una evaluación nueva de WER ni de precisión en condiciones reales.

## Capacidades

- Reconocimiento automático del habla (ASR) end-to-end con marcas de tiempo.
- Transcripción en ruso e inglés.
- Dictado local en macOS sobre Apple Silicon mediante MLX, Metal y Accelerate.
- Funcionamiento offline, sin dependencia de servicios en la nube.
- Integración con la API local de Hex (latencia mediana de 39,9 ms en pruebas sintéticas).
- Gestión automática de memoria: liberación de caché tras dos segundos y desmapeo de pesos tras tres minutos de inactividad.
- No dispone de tool calling, capacidades de agente, visión, audio generativo ni modo de razonamiento.

## Casos de uso

- Dictado en aplicaciones de macOS: el modelo puede transcribir voz a texto en tiempo real dentro de apps nativas gracias a su integración con MLX y Metal, con latencia inferior a 50 ms en hardware Apple Silicon.
- Subtitulado offline de grabaciones en ruso o inglés: la salida con marcas de tiempo permite generar subtítulos para vídeo o audio sin conexión.
- Asistentes de voz locales para privacidad: al ejecutarse íntegramente en el dispositivo, es adecuado para aplicaciones que no pueden enviar audio a servidores externos.
- Transcripción de reuniones y notas de voz: la gestión automática de memoria y el desmapeo de pesos lo hacen viable en sesiones largas en equipos con 16 GB de memoria unificada.
- Accesibilidad: integración en herramientas de entrada por voz para usuarios con movilidad reducida en sistemas macOS.
- Pipelines de procesamiento por lotes en estaciones de trabajo Mac: transcripción de archivos de audio en scripts locales usando la API de Hex, aprovechando el formato Q8 para reducir el uso de memoria.
- Prototipado de sistemas ASR en investigación: base ligera para experimentar con RNNT y cuantización Q8 en entornos Apple Silicon.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La única medición reportada es de latencia: mediana de 39,9 ms con el runtime MLX frente a 60,1 ms con Hex 3.8.1 GGUF, sobre diez frases sintéticas variadas en un Apple M4 con 16 GB y macOS 27.2.1, con 650 ms entre peticiones y excluyendo captura de micrófono, pegado y arranque en frío. No se reportan cifras de WER.

## Requisitos de hardware

- VRAM estimada: aproximadamente 0,5 GB de pesos (repo de 0,5 GB); en Apple Silicon se usa memoria unificada.
- Hardware probado: Apple M4 con 16 GB de memoria unificada y macOS 27.2.1.
- Compatibilidad: exclusivamente Apple Silicon (MLX, Metal, Accelerate); no funciona en GPU NVIDIA ni en CPU x86 con este runtime.
- Cabe holgadamente en cualquier Mac con chip de la serie M; no se ha probado en otros modelos.
- Despliegue: requiere el fork de Hex (nikonovone/hex-gigaam-mlx) compilado en macOS. No es compatible con vLLM, llama.cpp, Ollama, TGI, mlx-lm ni Transformers.
- Latencia: 39,9 ms de mediana en la API local de Hex (M4, 16 GB); el rendimiento en otro hardware puede variar.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idiomas | Cuantizacion | Licencia | Runtime |
|---|---|---|---|---|---|
| GigaAM-Dev-MLX-Q8 (este) | RNNT | ru, en | Q8_0 | MIT | Hex fork + MLX (Apple Silicon) |
| alesha-pro/GigaAM-Dev-GGUF | RNNT | ru, en | Q8_0 (GGUF) | MIT | Hex (GGUF) |
| ai-sage/GigaAM-v4 | RNNT | ru (principal) | no disponible | no disponible | no disponible |

La diferencia principal frente a la versión GGUF original es la disposición de pesos para Metal y la reducción de latencia (39,9 ms frente a 60,1 ms). Frente al modelo base GigaAM-v4, esta variante añade el afinado con TTS sintético de alesha-pro y la conversión a MLX. No se dispone de datos de benchmarks comparativos de precisión entre las tres variantes.

## Limitaciones y advertencias

- Solo funciona en Apple Silicon con el fork específico de Hex; no es portable a otros runtimes ni plataformas.
- No se ha evaluado el WER ni la precisión en condiciones reales; la única verificación es una comprobación de regresión en 25 entradas sintéticas.
- Sesgo hacia grafías técnicas en palabras ambiguas, heredado del modelo original.
- Soporte limitado a ruso e inglés; otros idiomas no están cubiertos.
- La latencia reportada excluye captura de micrófono, pegado y arranque en frío, por lo que la experiencia real será mayor.
- El rendimiento medido corresponde a un único equipo (M4, 16 GB); otros chips y versiones de macOS pueden diferir.
- Licencia MIT con avisos upstream en el directorio licenses; es necesario conservar dichos avisos en redistribuciones.
- El modelo base es GigaAM-v4, cuya licencia y condiciones originales no están detalladas en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/nikonovone/GigaAM-Dev-MLX-Q8
- Modelo base GGUF: https://huggingface.co/alesha-pro/GigaAM-Dev-GGUF
- Modelo original: https://huggingface.co/ai-sage/GigaAM-v4
- Conversión GGUF intermedia: https://huggingface.co/handy-computer/gigaam-v4-e2e-rnnt-gguf
- Guía de compilación y configuración: https://github.com/nikonovone/hex-gigaam-mlx/tree/gigaam-mlx/macos/gigaam-mlx
- Fork de Hex: https://github.com/nikonovone/hex-gigaam-mlx/tree/gigaam-mlx
