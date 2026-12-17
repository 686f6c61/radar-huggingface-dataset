# wangzi6224/TBDub-Student-MLX-8bit

## Resumen

TBDub Student MLX 8-bit es una conversión cuantizada del modelo TBDub Student de TaoLiveAIGC, un sistema de lip-sync (sincronización labial) guiado por audio que genera la región de la boca en vídeo a 512×512 píxeles, 25 fps y con audio de entrada a 16 kHz. El modelo está pensado para tareas de doblaje de vídeo (video-dubbing) y generación de talking-head, y esta variante concreta lo adapta al ecosistema MLX para ejecutarse en Apple silicon.

El repositorio no entrena ni ajusta el modelo original: parte de los pesos oficiales de TaoLiveAIGC/TBDub y aplica únicamente una cuantización affine de 8 bits (grupo 64) a las capas lineales del transformer (30 bloques), manteniendo el VAE en BF16 tal como en la configuración oficial. Incluye además los pesos auxiliares necesarios: el VAE de Wan2.2-TI2V-5B, el encoder de audio HuBERT-large-ll60k de Facebook y el embedding de prompt nulo.

Su relevancia radica en que permite ejecutar un pipeline de lip-sync de calidad casi idéntica al modelo BF16 (PSNR de 54,0 dB en el fotograma completo y 53,3 dB en la zona de la boca) con un pico de memoria GPU de aproximadamente 15 GB frente a los 21 GB del BF16, lo que lo hace viable en equipos Apple con memoria unificada. La licencia es Apache 2.0, igual que las tres obras upstream.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion (30 bloques) con VAE de Wan2.2 y encoder de audio HuBERT-large-ll60k |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (MLX affine, group 64) en capas lineales del transformer; BF16 en VAE |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo es un sistema de generación de vídeo condicionado por audio para lip-sync, construido sobre un transformer de difusión de 30 bloques. La señal de audio se procesa mediante HuBERT-large-ll60k (facebook), que actúa como encoder de características de audio a 16 kHz, mientras que la generación visual emplea el VAE de Wan2.2-TI2V-5B. El pipeline genera la región de la boca a 512×512 y 25 fps, e incluye un embedding de prompt nulo (`null_prompt_emb`) para condicionamiento sin texto.

Esta variante no ha sido reentrenada ni ajustada: los pesos provienen directamente de las publicaciones oficiales de TaoLiveAIGC/TBDub. El único cambio numérico es la cuantización a 8 bits de las capas lineales del transformer (2085 tensores verificados byte a byte frente a una cuantización independiente realizada con MLX en Swift). El VAE se convierte de FP32 a BF16, y HuBERT se guarda en safetensors sin modificación de valores. TBDub deriva de X-Dub (KlingAIResearch) y DiffSynth-Studio.

## Capacidades

- Generación de lip-sync guiado por audio: sincroniza el movimiento de la boca con una pista de audio de entrada a 16 kHz.
- Generación de vídeo talking-face a 512×512 y 25 fps.
- Doblaje de vídeo (video-dubbing): sustituye la región labial de un vídeo existente para adaptarlo a un nuevo audio.
- Condicionamiento por audio mediante HuBERT-large-ll60k.
- Ejecución nativa en Apple silicon mediante la librería MLX.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión general ni multilingüismo más allá del audio de entrada.

## Casos de uso

- Doblaje de vídeo a otros idiomas: el modelo regenera la región de la boca para que coincida con una pista de audio doblada, manteniendo el resto del fotograma intacto. Es adecuado porque opera específicamente sobre la zona labial a 512×512 y 25 fps.
- Localización de contenido formativo o corporativo: permite adaptar vídeos de ponentes a distintos idiomas sin regrabar, usando el pipeline de audio a 16 kHz y el VAE de Wan2.2.
- Prototipado en equipos Apple: al estar en formato MLX con cuantización de 8 bits, se puede ejecutar en Mac con memoria unificada (pico de ~15 GB) para experimentar con lip-sync sin GPU dedicada.
- Producción de avatares parlantes (talking-head) para marketing o e-learning: genera la animación labial a partir de un audio grabado, con salida de 512×512 a 25 fps.
- Investigación en sincronización labial: sirve como referencia cuantizada para comparar fidelidad frente al modelo BF16 (PSNR 54,0 dB global, 53,3 dB en la boca).
- Integración en pipelines de postproducción: al estar en safetensors y MLX, se puede cargar desde scripts Python con MLX en flujos de renderizado por lotes.
- Evaluación de cuantización: útil para estudiar el impacto de la cuantización affine de 8 bits (group 64) en modelos de difusión de vídeo.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| PSNR fotograma completo (8-bit vs BF16) | 54,0 dB |
| PSNR region boca (8-bit vs BF16) | 53,3 dB |
| Pico de memoria GPU (8-bit) | ~15 GB |
| Pico de memoria GPU (BF16) | ~21 GB |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible; los únicos datos de rendimiento son las métricas de fidelidad de cuantización y memoria indicadas.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: aproximadamente 15 GB de pico en GPU con la versión de 8 bits (frente a ~21 GB en BF16).
- GPU recomendadas: no disponible de forma explícita; el modelo está orientado a Apple silicon con MLX y memoria unificada.
- Cabe en consumer GPU: no disponible; el pico de ~15 GB sugiere que requiere GPUs con al menos 16 GB de memoria, aunque no se detallan modelos concretos.
- Opciones de despliegue: librería MLX (Apple silicon). No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TBDub Student MLX 8-bit (este) | no disponible | no disponible | PSNR 54,0 dB vs BF16; ~15 GB pico | Apache 2.0 | Hugging Face (MLX, safetensors) |
| TBDub Student (BF16 oficial, TaoLiveAIGC/TBDub) | no disponible | no disponible | Referencia BF16; ~21 GB pico | Apache 2.0 | Hugging Face |
| X-Dub (KlingAIResearch) | no disponible | no disponible | no disponible | no disponible | upstream de TBDub |
| Wan2.2-TI2V-5B (solo VAE usado aquí) | no disponible | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos suficientes para una comparativa numérica detallada con alternativas de lip-sync; los modelos listados son los relacionados en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible.
- Riesgo de alucinación: no disponible; al ser un modelo generativo de vídeo, puede producir artefactos en la región labial.
- Limitaciones de contexto o idioma: no se documentan idiomas soportados ni longitud de contexto.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se debe conservar LICENSE y NOTICE (incluye el NOTICE upstream de TBDub y la lista de cambios). Los autores upstream no avalan esta conversión.
- Caveat ético importante: los modelos de lip-sync modifican lo que una persona parece decir; se debe etiquetar el contenido generado donde sea requerido y no usarlo para engañar ni suplantar a personas sin consentimiento.
- El modelo solo genera la región de la boca (512×512, 25 fps) y requiere audio a 16 kHz; no es un generador de vídeo completo.
- Depende de pesos auxiliares (VAE de Wan2.2, HuBERT-large-ll60k, null_prompt_emb) incluidos en el repositorio de 9,6 GB.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin pipeline declarado.

## Enlaces

- Hugging Face: https://huggingface.co/wangzi6224/TBDub-Student-MLX-8bit
- Modelo base TBDub: https://huggingface.co/TaoLiveAIGC/TBDub
- Revisión concreta de TBDub: https://huggingface.co/TaoLiveAIGC/TBDub/tree/b1ac43698859d35bca475301834be9d6133472e2
- Wan2.2-TI2V-5B: https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B/tree/921dbaf3f1674a56f47e83fb80a34bac8a8f203e
- HuBERT-large-ll60k: https://huggingface.co/facebook/hubert-large-ll60k/tree/ff022d095678a2995f3c49bab18a96a9e553f782
