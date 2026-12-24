# vanch007/inworld-voice-isolator-v1.5-mlx

## Resumen

Inworld Voice Isolator v1.5 MLX es un paquete de pesos y runtime en MLX puro para Apple Silicon del modelo de separacion de voz `inworld/voice-isolator` v1.5, desarrollado originalmente por Inworld AI y portado a MLX por vanch007. El modelo resuelve el problema de aislar voz humana limpia a partir de audio mezclado con ruido, musica y efectos, y tambien de separar pistas de voces y acompanamiento en estereo.

Cuenta con 131 millones de parametros totales: un nucleo denoiser de 64 millones y cabezas de separacion en dos pistas (vocales y acompanamiento) en estereo, con procesado a 48 kHz en float32/bf16. La relevancia de este port reside en que elimina por completo la dependencia de PyTorch y torchaudio en tiempo de ejecucion, usando un kernel Metal propio para el selective-scan de Mamba y `mx.fft` para STFT/iSTFT, lo que reduce el consumo de memoria y acelera la inferencia respecto a la referencia PyTorch en MPS.

La licencia es Apache-2.0 y el repositorio ocupa aproximadamente 0,5 GB. No es un modelo de lenguaje, sino un modelo de audio orientado a mejora de voz y separacion de fuentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Denoiser basado en Mamba (selective-scan) con STFT/iSTFT; cabezas de separacion en dos pistas |
| Parametros totales | 131 M (64 M nucleo denoiser + cabezas 2-stem estereo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio; procesa clips, no secuencias de texto) |
| Tipos de cuantizacion | bf16 y fp32 (fp16 no recomendado: produce NaN en capas Mamba/STFT en MLX) |
| Idiomas soportados | no disponible (independiente del idioma; procesa audio) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`denoiser_v15.safetensors`), runtime MLX |
| Frecuencia de muestreo | 48 kHz |
| Libreria | mlx |
| Modelo base | inworld/voice-isolator |

## Arquitectura y entrenamiento

El modelo emplea un nucleo denoiser de 64 millones de parametros basado en Mamba con selective-scan, combinado con transformadas STFT/iSTFT para el procesado en dominio tiempo-frecuencia. Sobre ese nucleo se anaden cabezas de separacion en dos pistas en estereo que permiten separar vocales y acompanamiento. El port a MLX implementa un kernel Metal personalizado para el selective-scan de Mamba y usa `mx.fft` para las transformadas, sin dependencias de PyTorch ni torchaudio.

No se dispone en la informacion proporcionada de detalles sobre el dataset de entrenamiento, el numero de tokens o horas de audio, la composicion de los datos ni si se aplicaron tecnicas de RLHF o similares. Tampoco se documentan innovaciones de entrenamiento especificas mas alla de la arquitectura Mamba y el diseno de las cabezas de separacion.

## Capacidades

- Aislamiento de voz en primer plano (`policy foreground`) a 48 kHz con un nucleo de 64 M de parametros en mono.
- Separacion en dos pistas estereo (`policy vocals`): vocales limpias y pista residual de acompanamiento, efectos y musica, con 131 M de parametros.
- Modo intermedio `both` para combinar comportamiento de primer plano y separacion.
- Reduccion de ruido de fondo con suelos de ruido reportados entre -90 y -97 dB en modo `foreground` y entre -78 y -83 dB en huecos de voz en modo `vocals`.
- Procesado de audio complejo con dialogos intensos y gritos sobre explosiones y musica en modo `vocals`.
- Generacion de pista residual (`--residual`) para conservar el audio de fondo separado.
- Inferencia sin dependencias de PyTorch/torchaudio, solo MLX en Apple Silicon.
- No dispone de capacidades de generacion de texto, codigo, vision, tool calling ni agentes.

## Casos de uso

- Limpieza de podcasts y entrevistas: el modo `foreground` elimina ruido de fondo y deja la voz con un suelo de ruido de -90 a -97 dB, adecuado para publicacion directa sin postprocesado pesado.
- Produccion de voiceovers y locuciones: el aislamiento mono a 48 kHz con 2,43 GB de memoria permite procesar grabaciones con ruido ambiental en equipos Apple de gama media.
- Postproduccion de cine y videojuegos: el modo `vocals` separa dialogos intensos y gritos del acompanamiento y los efectos, conservando ambos como pistas independientes para mezcla posterior.
- Restauracion de archivos de audio historicos o grabaciones de campo: la reduccion de ruido y la separacion de fuentes permiten recuperar voz inteligible de material degradado.
- Extraccion de pistas para doblaje o traduccion: la separacion de vocales y acompanamiento facilita reemplazar la voz original manteniendo musica y efectos sincronizados.
- Preprocesado para pipelines de reconocimiento de voz (ASR): aislar la voz antes de pasar el audio a un sistema ASR reduce errores en entornos ruidosos.
- Procesado de audio en tiempo casi real en macOS: con 11,59x tiempo real en modo `foreground` sobre M3 Max, es viable integrarlo en flujos de captura o edicion interactiva.

## Benchmarks y rendimiento

Los benchmarks disponibles corresponden a un clip de 38 segundos de una escena de accion compleja (*Tears of Steel*) ejecutado en un Apple M3 Max de 128 GB:

| Modo / politica | Backend y precision | Tiempo (clip 38 s) | Velocidad | Memoria pico | Notas |
|---|---|---|---|---|---|
| `foreground` (64 M mono) | MLX `bf16` | 3,28 s | 11,59x RT | 2,43 GB Metal | 1,81x mas rapido y -62,8 % RAM frente a PyTorch MPS |
| `foreground` (64 M mono) | PyTorch MPS `bf16` | 5,95 s | 6,39x RT | 6,54 GB | Referencia oficial PyTorch |
| `vocals` (131 M estereo 2-stem) | MLX `bf16` | 12,58 s | 3,02x RT | 6,11 GB Metal | 1,77x mas rapido y -71,2 % RAM frente a PyTorch MPS |
| `vocals` (131 M estereo 2-stem) | PyTorch MPS `bf16` | 22,27 s | 1,71x RT | 21,20 GB | OOM en 16 GB; ajustado en 24 GB |
| `vocals` (131 M estereo 2-stem) | PyTorch MPS `fp32` | 32,03 s | 1,19x RT | 25,61 GB | OOM en 16 GB y 24 GB |

No se han publicado resultados de benchmarks de calidad objetiva (por ejemplo, SDR, SI-SNR o PESQ) en la informacion disponible; las cifras anteriores son de rendimiento y memoria.

## Requisitos de hardware

- VRAM/memoria unificada estimada para inferencia: 2,43 GB en modo `foreground` (bf16) y 6,11 GB en modo `vocals` estereo 2-stem (bf16).
- GPU recomendadas: Apple Silicon con Metal; los benchmarks se realizaron en un Apple M3 Max de 128 GB.
- Compatibilidad con equipos consumer: el modo `foreground` cabe en Macs de 8-16 GB; el modo `vocals` cabe comodamente en Macs de 16 GB o mas (la referencia PyTorch MPS requeria 21-25 GB y hacia OOM en 16 GB).
- Opciones de despliegue: MLX puro mediante el repositorio `vanch007/mlx-voice-isolator` (CLI `mlx-voice-isolate`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: 11,59x tiempo real en `foreground` y 3,02x tiempo real en `vocals` sobre M3 Max con bf16.
- Precision: usar bf16 o fp32; fp16 produce NaN en las capas Mamba/STFT de MLX.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / formato | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inworld Voice Isolator v1.5 MLX (este) | 131 M (64 M denoiser + cabezas) | Audio 48 kHz, safetensors MLX | 11,59x RT (`foreground`), 3,02x RT (`vocals`) en M3 Max | Apache-2.0 | Hugging Face + GitHub |
| inworld/voice-isolator (referencia PyTorch) | 131 M | Audio 48 kHz, pesos PyTorch | 6,39x RT (`foreground`), 1,71x RT (`vocals`) en M3 Max MPS | Apache-2.0 | Hugging Face |
| Otras soluciones de separacion de voz (p. ej. Demucs, separadores genericos) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de datos comparativos con otros modelos de separacion de voz como Demucs o Spleeter; la unica comparacion documentada es frente a la implementacion PyTorch de referencia del mismo modelo.

## Limitaciones y advertencias

- En modo `foreground` o `both`, los gritos extremos sobre explosiones pueden suprimirse como ruido; para dialogos intensos en escenas de accion se recomienda el modo `vocals`.
- fp16 no es funcional en MLX para este modelo: produce NaN en las capas Mamba/STFT; hay que usar bf16 o fp32.
- El modelo esta orientado exclusivamente a Apple Silicon con MLX; no hay soporte documentado para GPU NVIDIA, CPU generica ni otros backends.
- No se documentan sesgos especificos, pero al ser un modelo de separacion de audio puede degradar voces no estandar, susurros o voces muy superpuestas.
- Riesgo de artefactos o perdida de calidad en audio con multiples hablantes simultaneos o musica muy densa; no se aportan metricas objetivas de calidad en la informacion disponible.
- La licencia Apache-2.0 permite uso comercial con atribucion a Inworld AI por la arquitectura y los pesos originales y a Vanch Ye por el port MLX.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria documentada.
- No se especifican limitaciones de duracion maxima de clip ni de memoria para audios muy largos.

## Enlaces

- Hugging Face: https://huggingface.co/vanch007/inworld-voice-isolator-v1.5-mlx
- Modelo base: https://huggingface.co/inworld/voice-isolator
- Codigo MLX en GitHub: https://github.com/vanch007/mlx-voice-isolator
