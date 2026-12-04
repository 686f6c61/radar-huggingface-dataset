# TheStageAI/sava

## Resumen

SAVA es un modelo de detección de actividad de voz (VAD) y detección de fin de turno (end-of-turn detection) en streaming, desarrollado originalmente por Inworld AI y empaquetado por TheStage AI para su SDK de Apple. El modelo procesa audio mono a 16 kHz en tramas de 40 ms (640 muestras) y devuelve, por cada trama, tres probabilidades: probabilidad de habla (correspondiente a la trama de 120 ms atrás), probabilidad de habla "on-time" y probabilidad de fin de turno. Es relevante porque resuelve dos problemas clásicos en asistentes de voz: distinguir voz de silencio/ruido y decidir cuándo el usuario ha terminado de hablar para que el sistema pueda responder sin cortar la conversación.

La versión publicada por TheStage AI no es un reentrenamiento, sino una conversión del checkpoint original de Inworld a motores Core ML para iOS 18 y macOS 15, con pesos cuantizados a 8 bits y ejecución en el Neural Engine. Esto la hace adecuada para inferencia en dispositivo (on-device) en iPhone, iPad y Mac, sin depender de la nube.

La información pública disponible es escasa: el repositorio tiene 0 GB, no se publican parámetros, arquitectura detallada, idiomas ni benchmarks. La ficha refleja únicamente lo que consta en la model card y en los metadatos de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de streaming para VAD y fin de turno; no se detalla en la model card) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no consta que sea MoE) |
| Longitud de contexto | no disponible (procesa audio en tramas de 40 ms de forma streaming) |
| Tipos de cuantizacion | pesos palettizados a 8 bits en los motores Core ML publicados |
| Idiomas soportados | no disponible (el modelo opera sobre senal de audio, no sobre texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | Core ML (paquete `subscription/macos_ios/engines.zip`); pesos originales no disponibles en el repo |

## Arquitectura y entrenamiento

No se dispone de detalles sobre la arquitectura interna del modelo original de Inworld (tipo de red, numero de capas, mecanismo de atención o tamaño). La model card de TheStage AI solo describe el contrato de entrada/salida: audio mono a 16 kHz, una trama de 40 ms (640 muestras) por paso, y tres salidas por trama (probabilidad de habla con retardo de 120 ms, probabilidad de habla on-time y probabilidad de fin de turno). El modo de operación es streaming, lo que implica un estado interno recurrente o de ventana deslizante, pero no se especifica.

Respecto al entrenamiento, la model card indica explícitamente que los pesos publicados son "a conversion of the original checkpoint; no retraining". Por tanto, no hay información sobre volumen de datos de audio, composición del dataset, idiomas de entrenamiento ni si se aplicaron técnicas de ajuste fino supervisado o preferencias. La única innovación técnica documentada es el empaquetado: conversión a Core ML con cuantización por palettización a 8 bits y ejecución en el Neural Engine de Apple.

## Capacidades

- Detección de actividad de voz (VAD) en streaming sobre audio mono a 16 kHz.
- Detección de fin de turno (end-of-turn) para sistemas de diálogo por voz.
- Salida de probabilidad de habla con retardo controlado de 120 ms, útil para alinear la decisión con el flujo de audio.
- Salida de probabilidad de habla "on-time" para detección inmediata.
- Procesamiento trama a trama de 40 ms (640 muestras), apto para latencia baja en dispositivo.
- Ejecución en el Neural Engine de Apple mediante Core ML (iOS 18 / macOS 15).
- No consta soporte de tool calling, agentes, visión, audio a texto ni capacidades multilingües de texto.

## Casos de uso

- Asistentes de voz en iPhone y Mac: el modelo decide en cada trama si hay habla y cuándo el usuario ha terminado el turno, permitiendo que el asistente responda sin cortar y sin esperas excesivas.
- Push-to-talk inteligente: sustituir el botón físico por detección automática de inicio y fin de habla, reduciendo el consumo de batería al no procesar audio en silencio.
- Transcripción en streaming: integrar el VAD como etapa previa a un motor ASR para segmentar el audio en utterances y evitar enviar silencio al reconocedor.
- Reuniones y notas de voz: detectar turnos de habla en grabaciones o en tiempo real para trocear el audio y etiquetar intervenciones.
- Atención al cliente por voz: gestionar la alternancia de turnos en un bot telefónico o en una app, evitando que el bot hable encima del usuario.
- Domótica y wearables: activación por voz en dispositivos con recursos limitados, aprovechando la ejecución en Neural Engine y la cuantización a 8 bits.
- Filtrado de ruido y preprocesado: usar la probabilidad de habla para compuertas de ruido o para ahorrar ancho de banda en llamadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica en el sentido de GPU dedicada; el modelo está empaquetado para Core ML y se ejecuta en el Neural Engine de Apple.
- GPU recomendadas: no aplica; requiere un dispositivo Apple con Neural Engine (iPhone, iPad o Mac con Apple Silicon) y iOS 18 / macOS 15 o superior.
- Cabe en consumer GPU: no consta una versión para GPU NVIDIA/AMD; la distribución publicada es exclusivamente Core ML.
- Opciones de despliegue: Core ML a través del TheStage Apple SDK (tipo de modelo `sava`); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no son aplicables a este tipo de modelo.
- Latencia y throughput: no disponibles; el diseño por tramas de 40 ms sugiere latencia de un frame más el retardo de 120 ms en la salida de probabilidad de habla, pero no se publican cifras medidas.

## Comparativa con modelos similares

| Modelo | Tarea | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| TheStageAI/sava | VAD + fin de turno en streaming | tramas de 40 ms a 16 kHz | Apache-2.0 | Core ML (Apple) |
| inworld/sava (original) | VAD + fin de turno en streaming | tramas de 40 ms a 16 kHz | Apache-2.0 | checkpoint original en Hugging Face |
| Silero VAD | VAD | ventanas de audio, streaming | MIT | PyTorch/ONNX, ampliamente desplegado |
| WebRTC VAD | VAD | tramas de 10/20/30 ms | BSD | C/C++, integrado en navegadores |

La comparación con Silero VAD y WebRTC VAD es orientativa: no se dispone de benchmarks del modelo SAVA que permitan contrastar precisión o latencia frente a estas alternativas.

## Limitaciones y advertencias

- La información pública es muy limitada: no se documentan arquitectura, parámetros, idiomas ni métricas de rendimiento, lo que dificulta evaluar su calidad frente a alternativas.
- El repositorio de TheStage AI tiene 0 GB y no incluye los pesos originales, solo el paquete Core ML; no es posible reentrenar ni inspeccionar el modelo a partir de esta publicación.
- Dependencia de plataforma: los motores publicados requieren iOS 18 / macOS 15 y Neural Engine; no hay versión para Linux, Windows, Android ni GPU de servidor.
- La cuantización a 8 bits puede introducir pérdida de precisión frente al checkpoint original; no se publican comparativas.
- Riesgo de falsos positivos y negativos en entornos ruidosos: no se documentan condiciones de entrenamiento ni robustez frente a ruido, música o habla superpuesta.
- Sesgos por idioma y acento: al no declararse idiomas de entrenamiento, se desconoce el comportamiento en castellano u otras lenguas.
- Licencia Apache-2.0 permite uso comercial, pero se debe conservar el aviso de copyright de Inworld AI y el NOTICE incluido.
- No apta para tareas de reconocimiento de contenido: solo detecta presencia de habla y fin de turno, no transcribe ni comprende el audio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TheStageAI/sava
- Modelo original: https://huggingface.co/inworld/sava
- TheStage AI: https://thestage.ai
