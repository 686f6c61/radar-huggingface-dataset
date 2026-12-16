# SarthakRawool/Wan2.1-T2V-1.3B-MLX-8bit-LowMem

## Resumen

Wan2.1-T2V-1.3B-MLX-8bit-LowMem es una compilación no oficial en formato MLX cuantizado a 8 bits del modelo de generación de vídeo a partir de texto Wan 2.1 T2V 1.3B, desarrollado originalmente por Wan-AI (Alibaba). La build ha sido creada por el usuario SarthakRawool para Shuttrr, un motor de vídeo local orientado a equipos Apple Silicon con memoria unificada limitada. El objetivo es ejecutar un modelo de difusión de vídeo de 1.300 millones de parámetros en Macs de 16 GB sin recurrir a swap.

La relevancia de esta ficha radica en que empaqueta en un único directorio todos los componentes necesarios (transformer de difusión, codificador de texto umT5-XXL también en 8 bits, tokenizador y VAE de Wan 2.1) con un tamaño de descarga de 7,9 GB, frente a los aproximadamente 17,5 GB de las partes originales del lanzamiento oficial. Incluye modos de bajo consumo que permiten mantener el modelo residente, liberar memoria antes de la decodificación o transmitir bloques del transformer desde el SSD, produciendo fotogramas idénticos bit a bit entre modos según las mediciones del autor.

Es importante señalar que se trata de una build no oficial, no avalada por Wan-AI, y que no es compatible con diffusers, ComfyUI ni con el código de referencia de Wan: solo puede cargarse mediante el motor Shuttrr.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusión (DiT) con 30 bloques para generación de vídeo texto-a-vídeo |
| Parametros totales | 1.300 millones (1.3B) en el transformer de difusión; el codificador de texto umT5-XXL añade parámetros adicionales no desglosados |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de difusión, no de lenguaje; la longitud de prompt no se especifica) |
| Tipos de cuantizacion | 8 bits (MLX affine, group size 64, escalas en bf16) para las 10 capas lineales de atención y FFN de cada bloque DiT y para los pesos 2D del codificador umT5; sesgos, normas, embeddings y cabeza de salida en bf16; tensores de modulación en fp32; VAE en fp32 |
| Idiomas soportados | No disponible (el tokenizador es google/umT5-xxl, multilingüe por diseño, pero la model card no detalla idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (formato MLX), empaquetado en 9 shards para el DiT; manifiesto shuttrr.json |

## Arquitectura y entrenamiento

El modelo subyacente es Wan 2.1 T2V 1.3B, un transformer de difusión (DiT) de 30 bloques que genera vídeo a partir de prompts textuales. Esta build cuantiza a 8 bits las 10 capas lineales de atención y FFN de cada bloque del DiT mediante cuantización afín de MLX con group size 64 y escalas en bf16, mientras que sesgos, normas, embeddings y la cabeza de salida permanecen en bf16 y los tensores de modulación en fp32. El codificador de texto es umT5-XXL, también cuantizado a 8 bits en sus pesos 2D (embedding, atención, FFN), con normas y sesgos posicionales en bf16; Shuttrr desquantiza un bloque cada vez durante la codificación del prompt. El VAE decodificador se mantiene en fp32.

Todos los componentes proceden del repositorio oficial Wan-AI/Wan2.1-T2V-1.3B. Los ficheros .pth originales se convirtieron a safetensors sin usar PyTorch ni ejecutar el código pickle (mediante el script pth_to_safetensors.py del repositorio de Shuttrr) y después se transformaron con shutter convert. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO, ya que la model card no lo detalla. La innovación técnica destacable de esta build es el conjunto de modos de gestión de memoria (resident, split, staged, stream_wide, stream_tight) que permiten ejecutar el modelo con picos de 4,6 a 6,5 GB en un Mac de 16 GB, con resultados idénticos bit a bit entre modos.

## Capacidades

- Generación de vídeo a partir de texto (text-to-video) con el transformer de difusión Wan 2.1 T2V 1.3B.
- Codificación de prompts mediante umT5-XXL cuantizado a 8 bits, con similitud coseno media por token de 0,99976 (peor token 0,9946) frente al codificador bf16 según mediciones del autor.
- Decodificación de vídeo con el VAE de Wan 2.1 en fp32, con soporte de decodificación por tiles (vae_tile) para resoluciones mayores.
- Gestión de memoria en varios niveles: modelo residente a velocidad completa, liberación antes de la decodificación o streaming de bloques del transformer desde el SSD.
- Ejecución en Apple Silicon mediante MLX (probado con MLX 0.32.5 en macOS 27.2).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni modo thinking, al tratarse de un modelo de difusión de vídeo y no de un modelo de lenguaje.
- No se documentan capacidades de visión, audio ni multilingües específicas más allá del tokenizador umT5.

## Casos de uso

- Generación de clips cortos en local en Macs de 16 GB: el modelo produce clips de 320x512 y 33 fotogramas por defecto en equipos con menos de 24 GB, con un pico de 4,94 a 6,48 GB según el modo de memoria, lo que permite generar vídeo sin depender de la nube ni de GPU dedicadas.
- Creación de prototipos de vídeo para previsualización de escenas: con 20 pasos de difusión y tiempos de 131 a 166 segundos por clip en un M5 de 16 GB, es adecuado para iterar sobre prompts y composiciones antes de producir con modelos mayores.
- Integración en pipelines de edición local con Shuttrr: la CLI (shutter download, shutter submit) permite automatizar la generación de clips desde scripts y encadenar prompts con semillas fijas para reproducibilidad.
- Evaluación de cuantización en Apple Silicon: la build incluye comparativas medidas entre codificador de texto 8 bits y bf16 (PSNR 30,6 dB, SSIM 0,969 en el clip de referencia), lo que la hace útil como caso de estudio de impacto de la cuantización en modelos de difusión.
- Generación de vídeo en entornos con memoria restringida: los modos stream_tight y staged permiten ejecutar el modelo con 4,6 a 4,9 GB de pico, útil en Macs con muchas aplicaciones abiertas o en equipos de 16 GB.
- Producción de clips de mayor resolución con decodificación por tiles: clips cortos de 480x832 funcionan con vae_tile (6,93 GB y 676 segundos para 33 fotogramas y 30 pasos en el build anterior), adecuados para piezas breves de redes sociales.
- Investigación sobre despliegue local de modelos de vídeo: el empaquetado autocontenido (DiT, umT5, tokenizador y VAE en un solo directorio con manifiesto shuttrr.json) facilita reproducir experimentos sin depender de múltiples repositorios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la información disponible, al no tratarse de un modelo de lenguaje. El autor sí publica mediciones de rendimiento y calidad en un MacBook Pro M5 de 16 GB (macOS 27.2, MLX 0.32.5, prompt "A red fox running through fresh snow in a pine forest, morning light, cinematic", seed 42):

| Configuracion | Resolucion | Fotogramas | Pasos | Modo de memoria | Pico | Tiempo |
|---|---|---|---|---|---|---|
| Build con codificador bf16 (rev. 709d9c4) | 320x512 | 33 | 20 | resident | 6,48 GB | 139 s |
| Build con codificador bf16 (rev. 709d9c4) | 320x512 | 33 | 20 | stream_tight | 4,94 GB | 131 s |
| Build anterior (DiT fp16 de Comfy-Org) | 320x512 | 33 | 20 | resident | 6,23 GB | 166 s |
| Build anterior | 320x512 | 33 | 20 | split | 6,23 GB | 153 s |
| Build anterior | 320x512 | 33 | 20 | staged | 4,61 GB | 163 s |
| Build anterior | 320x512 | 33 | 20 | stream_wide | 4,67 GB | 169 s |
| Build anterior | 320x512 | 33 | 20 | stream_tight | 4,67 GB | 160 s |
| Build anterior | 480x832 | 33 | 30 | staged con vae_tile | 6,93 GB | 676 s |
| Motor Shuttrr | 320x512 | 17 | 12 | no especificado | 6,4 GB | 54 s |

Mediciones de calidad de la cuantización del codificador de texto (8 bits frente a bf16, mismos 10 prompts más prompt negativo): similitud coseno por token de 0,99976 de media (peor token 0,9946). Clip del zorro a 320x512, 33 fotogramas, 20 pasos, seed 42, modo resident: PSNR 30,6 dB y SSIM 0,969 frente al clip con codificador bf16. Los fotogramas son idénticos bit a bit entre modos de memoria. No se midieron 480x832 a 81 fotogramas ni los modos con streaming a 480x832, que no cabían junto a aplicaciones normales en 16 GB.

## Requisitos de hardware

- VRAM/memoria unificada estimada para inferencia: 4,61 a 6,93 GB de pico según modo de memoria y resolución, medidos en un MacBook Pro M5 de 16 GB.
- GPU recomendadas: Apple Silicon con al menos 16 GB de memoria unificada (probado en MacBook Pro M5, Mac17,2, 16 GB); para clips de 480x832 a 81 fotogramas se necesita un Mac con más memoria.
- Cabe en GPU consumer: sí, en Macs de 16 GB con los modos de bajo consumo; no está pensado para GPU NVIDIA ni CUDA, ya que el formato es MLX.
- Opciones de despliegue: exclusivamente el motor Shuttrr (aplicación y CLI shutter); no es compatible con vLLM, llama.cpp, Ollama, TGI, diffusers ni ComfyUI.
- Latencia y throughput estimados: 131 a 166 segundos por clip de 320x512, 33 fotogramas y 20 pasos; 54 segundos para 320x512, 17 fotogramas y 12 pasos; 676 segundos para 480x832, 33 fotogramas y 30 pasos con decodificación por tiles.
- Tamaño de descarga: 7,9 GB (7,3 GiB), con el codificador de texto en 8 bits (6,04 GB) frente a los 13,2 GB con codificador bf16 y los aproximadamente 17,5 GB de las partes originales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wan2.1-T2V-1.3B-MLX-8bit-LowMem (esta build) | 1,3B (DiT) | No aplica | 131-166 s por clip 320x512/33f/20 pasos en M5 16 GB | Apache-2.0 | Hugging Face, solo vía Shuttrr |
| Wan-AI/Wan2.1-T2V-1.3B (original) | 1,3B (DiT) | No aplica | No disponible en la información | Apache-2.0 | Hugging Face, código de referencia |
| Build anterior de Shuttrr (DiT fp16 de Comfy-Org, umT5 bf16) | 1,3B (DiT) | No aplica | 153-169 s por clip 320x512/33f/20 pasos en M5 16 GB | Apache-2.0 | No disponible como repositorio separado |

No se dispone de datos de otros modelos de texto-a-vídeo comparables en la información proporcionada.

## Limitaciones y advertencias

- Build no oficial: no está hecha ni avalada por Wan-AI; cualquier problema de calidad o compatibilidad debe atribuirse a la conversión.
- Incompatibilidad de formato: no es un checkpoint de diffusers ni de ComfyUI, y el código de referencia de Wan no puede cargarlo; solo funciona con Shuttrr (versión 0.2.6 o posterior para leer ambos layouts de codificador de texto).
- Riesgo de alucinación visual: como todo modelo de difusión texto-a-vídeo, puede generar contenido incoherente o no fiel al prompt; no se documentan evaluaciones sistemáticas de fidelidad.
- Limitaciones de resolución y duración: en Macs de 16 GB los clips por defecto son de 320x512 y 33 fotogramas; los clips de 480x832 a 81 fotogramas no caben en 16 GB junto a aplicaciones normales y requieren un Mac mayor.
- Diferencias por cuantización: el clip generado con codificador de texto 8 bits frente a bf16 tiene PSNR 30,6 dB y SSIM 0,969, con diferencias en la posición y zancada del zorro; no es una reproducción exacta.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Idiomas: no se detallan los idiomas soportados; el tokenizador umT5-XXL es multilingüe, pero no hay evaluación de calidad por idioma.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero al ser una build derivada conviene revisar el NOTICE incluido y la licencia del modelo base.
- Caveats de producción: los tiempos medidos son cotas superiores (había otras aplicaciones abiertas); el rendimiento depende de la versión de MLX y de macOS; el streaming desde SSD requiere almacenamiento rápido y puede afectar a la latencia.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/SarthakRawool/Wan2.1-T2V-1.3B-MLX-8bit-LowMem
- Modelo base: https://huggingface.co/Wan-AI/Wan2.1-T2V-1.3B
- Repositorio de Shuttrr: https://github.com/sarthakrawool/shuttrr
- Revisión con codificador bf16: https://huggingface.co/SarthakRawool/Wan2.1-T2V-1.3B-MLX-8bit-LowMem/tree/709d9c4f88b386a38cb2044b58009912a314e464
- Tokenizador de referencia: https://huggingface.co/google/umt5-xxl
