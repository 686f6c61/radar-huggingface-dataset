# yeowon/qwen3_asr_1.7b_ko-MLX-4bit

## Resumen

`yeowon/qwen3_asr_1.7b_ko-MLX-4bit` es una versión cuantizada a 4 bits en formato MLX del modelo de reconocimiento automático del habla (ASR) en coreano `TeamUNIVA/qwen3_asr_1.7b_ko`, que a su vez es un ajuste fino de `Qwen/Qwen3-ASR-1.7B`. El autor de la cuantización es el usuario de Hugging Face `yeowon` (identificado en la model card como Yun Yeowon), y su objetivo es hacer viable la inferencia de un modelo ASR de 2.038 millones de parámetros en Apple Silicon (M1/M2/M3/M4) con un consumo de memoria muy reducido.

El modelo resuelve un problema muy concreto: ejecutar transcripción de voz en coreano en hardware de consumo Apple sin renunciar a una arquitectura de calidad. La cuantización reduce el peso de 4.480,9 MB en BF16 a 1.099,6 MB en INT4 con `group_size=64`, un ahorro del 75,5 %, manteniendo el codificador de audio en 176,4 MB y el decodificador de texto en 923,2 MB. En un M1 Pro de 16 GB se carga en aproximadamente 0,43 segundos y transcribe a un RTF medio de 0,133x (unas 7,5 veces más rápido que tiempo real).

Es relevante ahora porque el ecosistema MLX de Apple está creciendo como alternativa local a CUDA para inferencia de modelos pequeños, y este repositorio ofrece pesos listos para usar junto con un script de inferencia (`mlx_quantized_asr.py`) y un servidor web de micrófono en streaming. La licencia Apache-2.0 facilita su integración comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder ASR basado en Qwen3 (audio tower + decodificador Qwen3 de 28 capas con embeddings ligados de 151.936 tokens) |
| Parametros totales | 2.038.052.480 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | MLX 4-bit con `group_size=64` (Linear 4-bit; Conv2D y Normalization en BF16); existen variantes BF16 e INT8 del mismo modelo base |
| Idiomas soportados | Coreano (ko) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), librería `mlx` |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura de Qwen3-ASR: un codificador de audio (`audio_tower.*`) que procesa la señal y un decodificador de texto (`model.*`) de 28 capas tipo Qwen3 con embeddings ligados de 151.936 tokens. En esta versión MLX, las capas lineales del codificador y del decodificador se cuantizan a 4 bits con `group_size=64`, mientras que las convoluciones 2D y las capas de normalización se mantienen en BF16 para preservar estabilidad numérica. El resultado son 176,4 MB de codificador y 923,2 MB de decodificador.

El ajuste fino al coreano lo realizó TeamUNIVA sobre el modelo base `Qwen/Qwen3-ASR-1.7B`; no se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La model card tampoco especifica innovaciones de decodificación (especulativa, atención lineal, etc.); únicamente documenta el proceso de cuantización y las métricas de latencia y memoria en Apple M1 Pro.

## Capacidades

- Reconocimiento automático del habla en coreano a partir de audio (WAV y otros formatos soportados por `soundfile`).
- Transcripción de audio de duración variable; los ejemplos de la model card cubren desde 2,50 s hasta 16,64 s.
- Inferencia en streaming en tiempo real mediante servidor web integrado (`--serve --port 7860`) con entrada de micrófono.
- Carga rápida de pesos pre-cuantizados (aproximadamente 0,43 s en M1 Pro).
- Ejecución local en Apple Silicon sin dependencia de CUDA ni de servicios en la nube.
- No se documentan capacidades de tool calling, agentes, visión, audio generativo ni razonamiento multi-paso; es un modelo especializado en ASR.

## Casos de uso

- Transcripción de clases y conferencias en coreano: el modelo procesa audio de decenas de segundos a RTF 0,133x en un M1 Pro, por lo que una hora de audio se transcribe en unos 8 minutos en local, sin subir datos a la nube.
- Subtitulado automático de vídeos: integrado en un pipeline que extrae audio con `ffmpeg` y llama a `engine.transcribe()`, genera subtítulos en coreano para contenido grabado en un Mac.
- Dictado por voz en aplicaciones de escritorio: el servidor de micrófono en streaming del repositorio permite construir una herramienta de dictado en coreano para macOS con latencia baja y sin conexión.
- Asistentes de voz locales: al ejecutarse en Apple Silicon con 1,1 GB de memoria, puede convivir con otros modelos en un mismo equipo y alimentar un pipeline de STT → LLM → TTS completamente local.
- Investigación en ASR coreano: sirve como línea base cuantizada para comparar calidad y latencia frente a modelos más grandes o a variantes BF16/INT8 del mismo modelo.
- Procesamiento por lotes de archivos de audio en un portátil: la carga en 0,43 s y el bajo consumo de memoria permiten transcribir carpetas completas de grabaciones en un M1/M2 sin GPU dedicada.
- Aplicaciones de accesibilidad: transcripción en tiempo real de conversaciones presenciales en coreano en un portátil Apple, sin enviar audio a servidores externos.

## Benchmarks y rendimiento

La model card incluye mediciones de latencia y memoria, pero no resultados de benchmarks de calidad ASR (WER, CER) frente a otros modelos. Se reproducen las métricas de inferencia disponibles:

| Configuracion | Memoria total | Memoria encoder | Memoria decoder | Tiempo total (3 audios, 26,34 s) | RTF medio | Velocidad vs tiempo real |
|---|---|---|---|---|---|---|
| MLX BF16 (original) | 3.887,3 MB | 605,5 MB | 3.281,7 MB | 5.533,3 ms | 0,210x | 4,8x |
| MLX INT8 (decoder 8-bit) | 2.349,1 MB | 605,5 MB | 1.743,5 MB | 3.707,1 ms | 0,141x | 7,1x |
| MLX INT4 (encoder+decoder 4-bit, este modelo) | 1.099,6 MB | 176,4 MB | 923,2 MB | 3.499,4 ms | 0,133x | 7,5x |

Medición realizada en Apple M1 Pro de 16 GB con tres audios de prueba (`example_1.wav` 2,50 s, `example_2.wav` 7,20 s, `example_3.wav` 16,64 s). No se han publicado resultados de benchmarks de precisión (WER/CER) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: aproximadamente 1,1 GB en INT4 (frente a 3,9 GB en BF16 y 2,3 GB en INT8).
- GPU recomendadas: Apple Silicon M1, M2, M3 o M4 (probado en M1 Pro de 16 GB). No es compatible con CUDA ni con GPUs NVIDIA/AMD mediante MLX.
- Cabe holgadamente en cualquier Mac con Apple Silicon; el consumo de 1,1 GB deja margen para otros procesos en equipos de 8 GB o más.
- Opciones de despliegue: librería `mlx` con el script `mlx_quantized_asr.py` incluido en el repositorio; servidor web integrado con `--serve --port 7860`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: RTF medio 0,133x (7,5x tiempo real) y carga del modelo en 0,43 s en M1 Pro.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `yeowon/qwen3_asr_1.7b_ko-MLX-4bit` (este) | 2.038 M | No disponible | MLX 4-bit, safetensors | Apache-2.0 | Hugging Face, 195 descargas |
| `TeamUNIVA/qwen3_asr_1.7b_ko` (base) | No disponible | No disponible | Pesos originales (BF16/FP16) | Apache-2.0 | Hugging Face |
| `Qwen/Qwen3-ASR-1.7B` (modelo original) | No disponible | No disponible | Pesos originales | No disponible en la información | Hugging Face |

No se dispone de datos de benchmarks de calidad (WER/CER) para comparar el rendimiento relativo entre estas variantes. La comparación se limita a parámetros, formato, licencia y disponibilidad.

## Limitaciones y advertencias

- Especializado exclusivamente en coreano; no se garantiza calidad en otros idiomas.
- No se han publicado métricas de precisión (WER/CER) en la información disponible, por lo que no es posible evaluar la degradación introducida por la cuantización a 4 bits frente al modelo BF16.
- La cuantización INT4 puede introducir errores adicionales en nombres propios, términos técnicos o audio con ruido; conviene validar con muestras representativas antes de producción.
- Riesgo de alucinación inherente a los modelos generativos: el decodificador puede producir texto plausible que no corresponda al audio, especialmente en segmentos silenciosos o ruidosos.
- Dependencia exclusiva de MLX y Apple Silicon: no ejecutable en GPUs NVIDIA, AMD ni en entornos Linux con CUDA sin reconversión.
- La model card incluye llamadas a donaciones y solicitudes de modelos; no debe interpretarse como aval técnico ni como parte del modelo.
- Aunque la licencia es Apache-2.0, conviene verificar las condiciones del modelo base `Qwen/Qwen3-ASR-1.7B` antes de un despliegue comercial.
- El repositorio tiene 195 descargas y 0 likes en el momento de la consulta; es un proyecto de autor individual sin validación comunitaria amplia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yeowon/qwen3_asr_1.7b_ko-MLX-4bit
- Modelo base (ajuste fino coreano): https://huggingface.co/TeamUNIVA/qwen3_asr_1.7b_ko
- Modelo original Qwen3-ASR: https://huggingface.co/Qwen/Qwen3-ASR-1.7B
- Foro de discusión del modelo: https://huggingface.co/yeowon/qwen3_asr_1.7b_ko-MLX-4bit/discussions
- Aplicación Talkit (grabador de escritorio): https://github.com/muzuksazo/desktop-recorder
- Apoyo al autor (Buy Me a Coffee): https://buymeacoffee.com/tripleyoung
