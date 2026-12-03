# Oulasong/HunyuanVideo-Foley-XXL-mlx-8bit

## Resumen

HunyuanVideo-Foley XXL MLX 8-bit es una conversión del generador de audio para vídeo HunyuanVideo-Foley de Tencent, adaptada para ejecutarse en Apple Silicon mediante la librería MLX. El modelo original recibe un vídeo silencioso y genera la banda sonora sincronizada con la imagen (efectos de sonido, foley), opcionalmente guiada por un prompt de texto. Esta versión, publicada por el usuario Oulasong, empaqueta el pipeline completo —generador XXL cuantizado a 8 bits, decodificador DAC, y los codificadores SigLIP2, Synchformer y CLAP— en formato safetensors para MLX.

El modelo resuelve el problema de la generación automática de audio sincronizado con vídeo (video-to-audio), una tarea any-to-any que combina comprensión visual, alineación temporal y síntesis de audio. La relevancia de esta conversión radica en que elimina la dependencia de PyTorch y permite ejecutar el pipeline en hardware de Apple con un consumo de memoria moderado: según la model card, un clip de 8 segundos tarda 60 segundos con 50 pasos y 8,6 GB de pico de memoria en un M3 Max de 36 GB, frente a los 116 segundos del generador PyTorch original en MPS.

El modelo cuenta con 5.134.014.848 parámetros totales según los safetensors, un repositorio de 7,1 GB y está publicado bajo la licencia Tencent Hunyuan Community, que no se aplica en la Unión Europea, el Reino Unido ni Corea del Sur. La longitud de contexto, los idiomas soportados y los tipos de cuantización adicionales no están disponibles en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de difusión video-to-audio (generador XXL + DAC VAE + codificadores SigLIP2, Synchformer y CLAP) |
| Parametros totales | 5.134.014.848 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit (group size 64); timestep embedder y capa final en bf16 |
| Idiomas soportados | no disponible |
| Licencia | tencent-hunyuan-community (no aplica en UE, Reino Unido ni Corea del Sur) |
| Formato de pesos | safetensors (MLX) |
| Libreria | mlx-audio |
| Tamano del repo | 7,1 GB |
| Modelo base | tencent/HunyuanVideo-Foley |
| Frecuencia de muestreo de salida | 48 kHz mono |

## Arquitectura y entrenamiento

El pipeline combina un generador de difusión (XXL) que opera sobre latentes de audio, un decodificador DAC VAE que convierte latentes de 50 Hz a audio de 48 kHz, y tres codificadores de condicionamiento: SigLIP2 (torre de visión, google/siglip2-base-patch16-512), Synchformer (codificador visual para sincronización temporal) y CLAP (codificador de texto, laion/larger_clap_general). La conversión a MLX mantiene la correspondencia numérica con el código PyTorch original: el error relativo en float32 es de 6,5e-6 para el generador, 2,1e-6 para DAC, 3e-6 para CLAP, 2,4e-6 para SigLIP2 y 1,2e-6 para Synchformer. Con las mismas características y ruido, el generador de 8 bits queda dentro del 2 % del PyTorch bf16, con las mismas puntuaciones de calidad.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en la información proporcionada. La model card menciona un modo `--fast` que emplea un muestreador de segundo orden con 30 pasos y guidance en el primer 80 %, reduciendo el cómputo a la mitad; en la evaluación del autor (4 clips, 2 semillas, métricas DeSync, CLAP y Audiobox PQ) la puntuación queda dentro de la dispersión entre semillas del modo de 50 pasos por defecto.

## Capacidades

- Generación de audio sincronizado con vídeo (foley y efectos de sonido) a partir de un vídeo silencioso.
- Condicionamiento opcional mediante prompt de texto para dirigir el tipo de sonido generado.
- Sincronización temporal con la imagen gracias al codificador Synchformer.
- Comprensión visual mediante SigLIP2 y alineación texto-audio mediante CLAP.
- Salida de audio a 48 kHz mono.
- Modo rápido (`--fast`) con muestreador de segundo orden y 30 pasos.
- Empaquetado (`--mux`) del audio generado con el vídeo original en un MP4.
- Ejecución sin PyTorch, íntegramente en MLX sobre Apple Silicon.
- No se dispone de información sobre soporte de tool calling, agentes, capacidades multilingües o modo thinking.

## Casos de uso

- Postproducción de vídeo: generar efectos de sonido sincronizados para clips silenciosos en flujos de edición sobre Mac, usando el pipeline MLX sin dependencias de CUDA ni PyTorch.
- Prototipado rápido de foley: con el modo `--fast` (35 segundos para un clip de 8 segundos en M3 Max) se pueden iterar variantes de sonido guiadas por prompt antes de fijar una versión final.
- Doblaje y localización de contenido: añadir ambiente y efectos a material audiovisual que llega sin pista de audio, con sincronización automática respecto a la imagen.
- Creación de contenido para redes y demos: generar bandas sonoras para vídeos cortos en un portátil Apple Silicon con 8,6 GB de pico de memoria, sin infraestructura de GPU dedicada.
- Integración en asistentes multimedia: el modelo se usa en ThunderTalk para la función "sound for a video", lo que demuestra su viabilidad como componente de una aplicación mayor.
- Investigación en generación audio-visual: servir como referencia reproducible en MLX para comparar con la implementación PyTorch original, gracias a la correspondencia numérica documentada.
- Automatización de catálogos audiovisuales: procesar lotes de clips silenciosos para dotarlos de audio ambiental antes de su publicación o archivo.

## Benchmarks y rendimiento

La model card proporciona mediciones de latencia y memoria, no benchmarks de calidad comparativos con otros modelos:

| Clip de 8 s (M3 Max, 36 GB) | Tiempo | Memoria pico |
|---|---|---|
| 50 pasos (por defecto) | 60 s | 8,6 GB |
| `--fast` (30 pasos, segundo orden) | 35 s | 8,6 GB |
| Generador PyTorch original en MPS (referencia) | 116 s | no disponible |

En la evaluación interna del autor (4 clips, 2 semillas, métricas DeSync / CLAP / Audiobox PQ) el modo `--fast` queda dentro de la dispersión entre semillas del modo de 50 pasos. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 8,6 GB de pico para el pipeline completo con el modelo cargado (medido en M3 Max de 36 GB).
- Hardware recomendado: Apple Silicon con al menos 16 GB de memoria unificada; la medición de referencia se hizo en M3 Max de 36 GB.
- No cabe en GPU consumer NVIDIA de forma nativa: el formato es MLX y requiere Apple Silicon; para CUDA habría que usar el modelo base PyTorch de Tencent.
- Opciones de despliegue: `mlx-audio` (con extra `v2a`), el paquete independiente `hunyuanvideo-foley-mlx` o la rama del pull request de mlx-audio mientras no haya release con soporte video-to-audio.
- Latencia: 60 s por clip de 8 segundos con 50 pasos; 35 s con `--fast` en M3 Max.
- Throughput: no disponible más allá de las mediciones por clip indicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| HunyuanVideo-Foley XXL MLX 8-bit (este) | 5.134 M | no disponible | tencent-hunyuan-community (excluye UE, RU, Corea del Sur) | Hugging Face, MLX | Conversión 8-bit para Apple Silicon; 60 s por clip de 8 s en M3 Max |
| tencent/HunyuanVideo-Foley (original) | no disponible | no disponible | tencent-hunyuan-community | Hugging Face, PyTorch | Generador PyTorch; 116 s por clip de 8 s en MPS |
| Alternativas de video-to-audio | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la información proporcionada |

No se dispone de información sobre otros modelos comparables de la misma categoría en la documentación aportada.

## Limitaciones y advertencias

- La licencia Tencent Hunyuan Community no se aplica en la Unión Europea, el Reino Unido ni Corea del Sur; el uso en esas jurisdicciones queda fuera del ámbito de la licencia.
- La conversión incorpora un término de atribución (NOTICE-MLX-PORT): si se usan o redistribuyen los pesos, hay que acreditar "MLX port of HunyuanVideo-Foley by realAllenSong (https://github.com/realAllenSong/hunyuanvideo-foley-mlx)".
- Solo funciona en Apple Silicon mediante MLX; no es desplegable en CUDA, ROCm ni CPU convencional sin recurrir al modelo base.
- La cuantización a 8 bits introduce una desviación de hasta el 2 % respecto al bf16 de PyTorch en el generador, según el autor.
- El soporte video-to-audio aún no está en una release estable de mlx-audio; requiere instalar desde la rama del pull request o el paquete independiente.
- No se dispone de información sobre sesgos, riesgo de alucinación, limitaciones de contexto o de idioma en la documentación proporcionada.
- El repositorio tiene 61 descargas y 0 likes, lo que indica una validación comunitaria muy limitada; conviene evaluar la calidad en el caso de uso concreto antes de producción.
- La licencia del modelo base y la del port deben revisarse conjuntamente antes de cualquier uso comercial.

## Enlaces

- Hugging Face: https://huggingface.co/Oulasong/HunyuanVideo-Foley-XXL-mlx-8bit
- Modelo base: https://huggingface.co/tencent/HunyuanVideo-Foley
- Repositorio del port MLX: https://github.com/realAllenSong/hunyuanvideo-foley-mlx
- Rama del pull request de mlx-audio: https://github.com/realAllenSong/mlx-audio/tree/feat/v2a-hunyuanvideo-foley
- ThunderTalk (aplicación que usa el modelo): https://github.com/realAllenSong/ThunderTalk
- SigLIP2: https://huggingface.co/google/siglip2-base-patch16-512
- CLAP: https://huggingface.co/laion/larger_clap_general
