# nitinkumar01/autocaptions-models

## Resumen

AutoCaptions models no es un modelo entrenado por su autor, sino un repositorio de conversiones a formato GGML de modelos de reconocimiento automático del habla (ASR) de terceros, empaquetadas para su uso con whisper.cpp dentro del plugin AutoCaptions para Adobe Premiere Pro. El repositorio lo mantiene el usuario nitinkumar01 y su función es servir de CDN de pesos que el plugin descarga en la primera ejecución para generar subtítulos offline en hinglish, hindi e inglés. Los pesos no se modifican más allá de la conversión de formato.

El paquete principal incluye tres ficheros: una conversión a GGML fp16 del modelo Oriserve/Whisper-Hindi2Hinglish-Apex (licencia Apache-2.0), el binario GGML de openai/whisper-large-v3-turbo (licencia MIT) y el modelo de detección de actividad de voz Silero VAD v6.2 en GGML (licencia MIT). Adicionalmente, en una carpeta separada `gpu-<hash>/` se distribuye un backend CUDA de ggml compilado para la versión del plugin junto con las DLL del runtime CUDA 12 y cuBLAS de NVIDIA.

Su relevancia es acotada: no aporta innovación en arquitectura ni en entrenamiento, sino que resuelve la distribución reproducible de artefactos ASR para un caso de uso muy concreto (subtitulado offline en entornos de edición de vídeo con mezcla de hindi e inglés). El tamaño total del repositorio es de 4,3 GB, coherente con incluir una conversión de un modelo Whisper de tamaño grande y el turbo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder de tipo Whisper (modelos originales); conversión a GGML para whisper.cpp. Incluye además un modelo VAD (Silero) |
| Parametros totales | no disponible (el repositorio no publica recuento de parámetros; depende de cada fichero: Apex deriva de un Whisper de tamaño grande, large-v3-turbo tiene 809 M en el modelo original) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s por segmento, propia de la arquitectura Whisper; el repositorio no lo documenta) |
| Tipos de cuantizacion | GGML fp16 (fichero Apex); los demás ficheros se distribuyen en el formato GGML que genera whisper.cpp, sin detallar cuantización en la model card |
| Idiomas soportados | hi (hindi), en (inglés); el modelo Apex está especializado en hinglish |
| Licencia | Apache-2.0 para el repositorio; los componentes individuales tienen licencias propias (Apache-2.0 para Apex, MIT para Whisper y Silero VAD, CUDA EULA para las DLL de NVIDIA) |
| Formato de pesos | GGML (`.bin`), más DLL de backend CUDA (`ggml-cuda.dll`, `cudart64_12.dll`, `cublas64_12.dll`, `cublasLt64_12.dll`) |

## Arquitectura y entrenamiento

El repositorio no entrena ningún modelo. Los ficheros principales son conversiones de formato de modelos Whisper: un encoder-decoder transformer con atención completa sobre ventanas de audio de 30 segundos, preprocesado log-Mel y decodificación autorregresiva de tokens de texto. El fichero `ggml-apex.bin` proviene de Oriserve/Whisper-Hindi2Hinglish-Apex, un ajuste fino de Whisper orientado a la transliteración y transcripción de habla mezclada hindi-inglés; `ggml-large-v3-turbo.bin` es la conversión estándar de whisper.cpp del modelo turbo de OpenAI, con 4 capas de decoder en lugar de 32 para reducir latencia. El tercer componente, `ggml-silero-v6.2.0.bin`, es un detector de actividad de voz que segmenta el audio antes de pasarlo al ASR.

No se documentan en la información disponible los datos de entrenamiento, el número de tokens, la composición del dataset ni si hubo RLHF o DPO en los modelos originales. La única intervención técnica del autor es la conversión a GGML fp16 y el empaquetado del backend CUDA (`ggml-cuda.dll`) compilado contra la versión concreta del plugin, junto con las DLL redistribuibles de CUDA 12 y cuBLAS.

## Capacidades

- Transcripción de voz a texto offline en hindi, inglés y habla mezclada hinglish.
- Generación de subtítulos con marcas de tiempo por segmento, apta para postproducción de vídeo.
- Detección de actividad de voz (VAD) mediante Silero v6.2 para recortar silencios y segmentar el audio antes de la transcripción.
- Ejecución en CPU mediante whisper.cpp y aceleración en GPU NVIDIA mediante el backend CUDA incluido.
- Funcionamiento sin conexión una vez descargados los pesos, sin llamadas a APIs externas.
- No soporta tool calling, function calling, razonamiento multi-paso, visión, audio de entrada más allá de la transcripción ni modo thinking: es exclusivamente un pipeline ASR.

## Casos de uso

- Subtitulado automático en Adobe Premiere Pro: el plugin AutoCaptions descarga estos pesos y genera pistas de subtítulos sincronizadas sobre la línea de tiempo, sin subir el material a la nube, lo que es adecuado para contenido confidencial o con requisitos de privacidad.
- Transcipción de contenido hindi-inglés para creadores: el modelo Apex está ajustado para habla mezclada, de modo que evita el fallo típico de los Whisper genéricos al alternar idiomas dentro de una misma frase.
- Postproducción de entrevistas y podcasts en India: la combinación de VAD y ASR permite segmentar conversaciones largas y generar subtítulos revisables por el editor.
- Archivado y búsqueda de material audiovisual: la transcripción offline permite indexar bibliotecas de vídeo sin depender de servicios externos y con coste marginal nulo por hora procesada.
- Flujos de trabajo en máquinas sin GPU: whisper.cpp con los binarios GGML permite transcribir en CPU, útil en estaciones de edición sin tarjeta NVIDIA dedicada.
- Aceleración en equipos con GPU NVIDIA: la carpeta `gpu-<hash>/` incluye el backend CUDA y las DLL de cuBLAS, de modo que el plugin puede usar la GPU para reducir el tiempo de transcripción en proyectos largos.
- Integración en pipelines de subtitulado propios: al ser ficheros GGML estándar, pueden cargarse con whisper.cpp fuera del plugin, por ejemplo en scripts de procesamiento por lotes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de WER, latencia ni throughput para ninguno de los ficheros.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Como referencia, una conversión fp16 de un Whisper de tamaño grande ronda los 3 GB de pesos, y large-v3-turbo en fp16 alrededor de 1,6 GB; el repositorio no confirma estos valores para sus ficheros concretos.
- GPU recomendadas: cualquier GPU NVIDIA compatible con CUDA 12, ya que el pack incluye `cudart64_12.dll` y `cublas64_12.dll`; el autor no especifica modelos concretos.
- GPU de consumo: previsiblemente viable en tarjetas con 4-8 GB de VRAM para los ficheros individuales, aunque no está confirmado en la documentación.
- Despliegue: whisper.cpp (obligatorio para estos binarios GGML); no se documenta soporte para vLLM, TGI, llama.cpp ni Ollama, que no están orientados a ASR.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| AutoCaptions models (este repo) | no disponible (hereda de Whisper large y turbo) | no disponible (ventanas de 30 s) | hi, en, hinglish | Apache-2.0 (repo); componentes MIT/Apache-2.0 | GGML |
| openai/whisper-large-v3-turbo | 809 M | ventanas de 30 s | multilingüe (99 idiomas) | MIT | safetensors, GGML vía whisper.cpp |
| Oriserve/Whisper-Hindi2Hinglish-Apex | no disponible (deriva de Whisper large) | ventanas de 30 s | hi, en, hinglish | Apache-2.0 | safetensors y conversiones |
| Silero VAD v6.2 | no disponible (modelo pequeño de VAD) | no aplica (segmentos de audio) | independiente del idioma | MIT | GGML, ONNX, JIT |

La diferencia principal frente a los modelos originales es el empaquetado: este repositorio agrupa las conversiones y el backend CUDA listos para el plugin, mientras que los originales se distribuyen en safetensors y requieren conversión propia.

## Limitaciones y advertencias

- No es un modelo propio: el autor solo convierte formatos; cualquier mérito o defecto de calidad recae en los modelos originales de Oriserve, OpenAI y Silero.
- Sesgos: los heredados de Whisper en cuanto a acentos, variedades dialectales del hindi y calidad del audio; no se documentan evaluaciones al respecto.
- Riesgo de alucinación: Whisper es propenso a generar texto inventado en segmentos con silencio o ruido; el VAD incluido mitiga parcialmente este problema, pero no lo elimina.
- Cobertura de idiomas limitada a hindi e inglés; no es un modelo multilingüe general pese a derivar de Whisper.
- Licencias mixtas: el repositorio es Apache-2.0, pero las DLL de NVIDIA se distribuyen bajo la CUDA EULA y solo como componentes de AutoCaptions, sin licencia para otros usos; verificar la licencia de cada fichero antes de reutilizarlo.
- Los binarios están atados a la versión del plugin y al backend CUDA compilado; actualizar whisper.cpp o el plugin puede romper la compatibilidad del fichero `ggml-cuda.dll`.
- Sin métricas publicadas de calidad (WER) ni de rendimiento, por lo que no es posible comparar objetivamente su precisión con alternativas.
- Repositorio con cero descargas y cero likes en el momento de la consulta: sin validación comunitaria ni mantenimiento demostrado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/nitinkumar01/autocaptions-models
- Modelo original Apex: https://huggingface.co/Oriserve/Whisper-Hindi2Hinglish-Apex
- Modelo original Whisper large-v3-turbo: https://huggingface.co/openai/whisper-large-v3-turbo
- whisper.cpp: https://github.com/ggml-org/whisper.cpp
- ggml: https://github.com/ggml-org/ggml
- Silero VAD: https://github.com/snakers4/silero-vad
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Licencia MIT de Whisper: https://github.com/openai/whisper/blob/main/LICENSE
- Licencia MIT de Silero VAD: https://github.com/snakers4/silero-vad/blob/master/LICENSE
- CUDA EULA: https://docs.nvidia.com/cuda/eula/
