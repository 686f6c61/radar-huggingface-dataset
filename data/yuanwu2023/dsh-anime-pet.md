# yuanwu2023/dsh-anime-pet

## Resumen

`yuanwu2023/dsh-anime-pet` no es un modelo de lenguaje en sentido estricto, sino un paquete de recursos (plugin, modelos de voz, modelo de reconocimiento de voz y assets gráficos) para el plugin "DeepSeek Harness" de escritorio, que añade una mascota anime con dos personajes ("Roxy" y "Eris") que conversan usando DeepSeek como cerebro. El repositorio agrupa cuatro ZIP: el plugin principal (138 MB), dos variantes del paquete de voz (CPU, 1,07 GB; GPU, 7,18 GB) basadas en GPT-SoVITS y Genie-TTS, y un modelo opcional de reconocimiento de voz (157 MB) basado en SenseVoiceSmall exportado a sherpa-onnx.

El interés técnico está en la integración: TTS local con dos motores (GPU y ONNX/CPU), ASR local para entrada de voz y visión mediante la API de DeepSeek (`deepseek-flash`). Todo el pipeline funciona en local salvo las llamadas al LLM y a la interfaz de visión, y solo es compatible con Windows. El repositorio ocupa 17,1 GB en total y la licencia se declara como `other`, con restricción explícita a uso personal y prohibición de uso comercial y de entrenamiento o clonación de voz de terceros.

La relevancia ahora es limitada: es un proyecto de nicho con 0 descargas y 1 like, orientado a usuarios de DeepSeek Harness, no a desarrolladores que evalúen modelos base. No publica parámetros, contexto ni benchmarks de un modelo propio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline multi-componente: TTS (GPT-SoVITS y Genie-TTS), ASR (SenseVoiceSmall exportado a sherpa-onnx), plugin de escritorio sobre DeepSeek Harness |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (se distribuyen motores ONNX para CPU y motores GPU, sin detalle de precision) |
| Idiomas soportados | Chino (zh) y japones (ja); el ASR SenseVoiceSmall soporta ademas en, ko y yue segun su model card original |
| Licencia | other (uso personal; prohibido uso comercial y entrenamiento/clonacion de voz) |
| Formato de pesos | ZIP con motores y assets; el ASR se distribuye como exportacion sherpa-onnx (dos ficheros verificados con SHA-256) |

## Arquitectura y entrenamiento

El paquete no entrena un modelo propio: ensambla componentes de terceros. Para la sintesis de voz usa GPT-SoVITS (MIT) y Genie-TTS (MIT) con modelos de voz derivados de audio original de anime y videojuegos, y ofrece dos backends: uno para GPU (requiere tarjeta NVIDIA, ~2,7 GB de VRAM) y otro para CPU basado en ONNX (~3 GB de RAM). Para el reconocimiento de voz usa SenseVoiceSmall (Apache-2.0) en su exportacion a sherpa-onnx (`csukuangfj/sherpa-onnx-sense-voice-zh-en-ja-ko-yue-2024-07-17`), cuyos dos ficheros se copian byte a byte.

La logica conversacional y la generacion de texto las aporta DeepSeek Harness a traves de la API de DeepSeek (con `deepseek-flash` por defecto para la interfaz de vision). El plugin gestiona dos personajes con memoria y prompts separados por rol, cambio de personaje en caliente sin reiniciar, y un fichero `owner.json` que impide reutilizar un directorio de datos entre personajes distintos. No se documenta numero de tokens de entrenamiento, composicion de dataset ni procesos de RLHF/DPO, porque no hay modelos entrenados por el autor.

## Capacidades

- Sintesis de voz local para dos personajes ("Roxy" y "Eris") con motores GPU y CPU (ONNX).
- Reconocimiento de voz local (ASR) para entrada por microfono y para transcripcion de video en tiempo real; el audio no se sube a la nube.
- Vision mediante API externa compatible: "ver la pantalla" y "comentar videos", con endpoint, modelo y clave configurables.
- Gestion de conversaciones multi-turno con memoria y prompts aislados por personaje.
- Cambio de personaje en caliente y cambio de version de voz dentro del mismo personaje.
- Mascota de escritorio limitada a la ventana de DeepSeek Harness, con animaciones Q版 y paquetes de stickers (172 de Roxy, 45 de Eris).
- Silencio real desde el menu contextual (deja de solicitar el servicio de voz).
- No ofrece tool calling ni razonamiento multi-paso propio; esas capacidades dependen del LLM subyacente de DeepSeek Harness.

## Casos de uso

- Mascota de escritorio interactiva en Windows: el plugin coloca un personaje anime sobre la ventana de DeepSeek Harness, con chat, voz y stickers, usando DeepSeek como cerebro; adecuado para usuarios que ya trabajan con esa aplicacion.
- Asistente por voz en local: con el paquete de voz CPU (sin GPU, ~3 GB de RAM) y el ASR opcional, el usuario habla por microfono y recibe respuesta hablada sin enviar audio a la nube.
- Transcripcion local de videos: el modelo ASR SenseVoiceSmall convierte audio a texto en el equipo para que el personaje "comente" un video, sin subir la grabacion.
- Companion de juego o streaming: la interfaz de vision (endpoint compatible configurable) permite "mirar" la pantalla y generar comentarios; las funciones de pago estan desactivadas por defecto.
- Demostracion de pipeline TTS+ASR en escritorio: util para quien quiera ver integrados GPT-SoVITS/Genie-TTS y sherpa-onnx en una aplicacion real, aunque con licencia restringida.
- Personalizacion de personajes: el repositorio documenta como crear paquetes de personaje (`packages/dsh-anime-pet/characters/README.md`) con su modelo de mascota y su voz asociada.
- Pruebas de cambio de motor TTS: comparar calidad y latencia entre el backend GPU y el backend ONNX/CPU con el mismo personaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: ~2,7 GB para el paquete de voz GPU (tarjeta NVIDIA); el paquete CPU no requiere GPU y usa ~3 GB de RAM.
- GPU recomendadas: cualquier NVIDIA con al menos ~2,7 GB de VRAM libres; no se especifican modelos concretos (A100, H100, RTX 4090, etc.).
- Compatibilidad con GPU de consumo: si, el paquete GPU esta pensado para tarjetas NVIDIA de consumo con ~2,7 GB de VRAM; el paquete CPU permite prescindir de GPU.
- Almacenamiento: el repositorio completo ocupa 17,1 GB; los paquetes individuales van de 138 MB (plugin) a 7,18 GB (voz GPU).
- Opciones de despliegue: plugin de DeepSeek Harness en Windows con `install.cmd`; motores ONNX para CPU y motores GPU; el ASR usa sherpa-onnx. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. El repositorio no es un modelo base comparable con LLM o TTS de proposito general; sus componentes (GPT-SoVITS, Genie-TTS, SenseVoiceSmall) tienen sus propios repositorios y fichas, pero no se aportan datos comparativos en la informacion disponible.

## Limitaciones y advertencias

- Solo compatible con Windows; no hay soporte documentado para Linux ni macOS.
- Licencia `other` con restriccion expresa a uso personal: prohibido uso comercial y prohibido entrenar o sintetizar voces para suplantar a terceros. El autor advierte de posible retirada del repositorio si los titulares de derechos se oponen.
- Las voces, audios de referencia y frases originales provienen de anime y videojuegos; las imagenes son fan art, con riesgo de derechos de autor.
- Las funciones de vision y "ver videos" llaman a una API de pago (DeepSeek) y estan desactivadas por defecto en instalaciones nuevas.
- Depende de DeepSeek Harness como host; no es una libreria independiente ni una API de inferencia.
- El ASR se descarga en tiempo de ejecucion (~228 MB) y puede fallar segun la red; existe paquete offline con verificacion SHA-256.
- No se documentan sesgos, tasas de alucinacion ni limites de contexto propios, porque el texto lo genera el LLM de DeepSeek Harness.
- Repositorio con 0 descargas y 1 like: sin comunidad ni soporte contrastado.

## Enlaces

- Hugging Face: https://huggingface.co/yuanwu2023/dsh-anime-pet
- GPT-SoVITS: https://github.com/RVC-Boss/GPT-SoVITS
- Genie-TTS: https://github.com/High-Logic/Genie-TTS
- SenseVoice: https://github.com/FunAudioLLM/SenseVoice
- Exportacion sherpa-onnx de SenseVoiceSmall: https://huggingface.co/csukuangfj/sherpa-onnx-sense-voice-zh-en-ja-ko-yue-2024-07-17
- Espejo para China: https://hf-mirror.com/yuanwu2023/dsh-anime-pet
