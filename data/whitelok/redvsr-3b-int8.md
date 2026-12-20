# whitelok/redvsr-3b-int8

## Resumen

RedVSR-3B INT8 es una conversión cuantizada a INT8 de solo pesos del modelo RedVSR-3B, un modelo de restauración y superresolución de vídeo e imagen derivado de la familia SeedVR2 de ByteDance. Lo publica el usuario whitelok en Hugging Face y está pensado para ejecutarse en el runtime nativo de evaluación EZVideoRepair sobre Apple Silicon (MPS). El paquete combina un DiT (Diffusion Transformer) con 210 matrices lineales empaquetadas en INT8 y 425 tensores en BF16, mientras que el VAE se mantiene íntegramente en BF16.

El modelo resuelve tareas de vídeo-a-vídeo y restauración de imagen: superresolución, reparación de texturas y reconstrucción de detalle en material degradado. Su relevancia práctica es que reduce el peso del checkpoint a 4,0 GB en el repositorio, lo que facilita su despliegue en equipos con memoria unificada limitada como los Mac con Apple Silicon, a cambio de una precisión de ejecución dependiente del runtime.

La arquitectura subyacente es un DiT de aproximadamente 3B parámetros (variante 3B de SeedVR2) con un VAE compartido para codificación y decodificación. No es un modelo de lenguaje: no genera texto ni código, sino que transforma píxeles de vídeo e imagen. La licencia declarada es `seedvr2-apache-2.0-only`, con matices importantes sobre las modificaciones de RedVSR que se detallan más abajo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer) con VAE BF16 compartido, derivado de SeedVR2-3B |
| Parametros totales | 3B (variante 3B de SeedVR2; aproximadamente 3.000 millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 weight-only (210 matrices lineales empaquetadas con escalas por fila de salida) + BF16 (425 tensores DiT y VAE completo) |
| Idiomas soportados | no disponible (modelo de vídeo/imagen, sin interfaz de lenguaje) |
| Licencia | seedvr2-apache-2.0-only (Apache-2.0 para componentes SeedVR2; sin concesión explícita para los cambios RedVSR) |
| Formato de pesos | safetensors (`weights/dit-1.safetensors`, `weights/vae.safetensors`, `weights/postprocess.safetensors`) + grafos TorchScript en `graphs/` y manifiesto de carga de DiT en 34 etapas |

## Arquitectura y entrenamiento

El modelo es una variante 3B de SeedVR2, un sistema de restauración de vídeo basado en Diffusion Transformer (DiT). El paquete incluye un DiT con 210 matrices lineales cuantizadas a INT8 con escalas por fila de salida, 425 tensores en BF16 y un VAE BF16 compartido para codificar y decodificar fotogramas. Los grafos TorchScript incluidos en `graphs/` corresponden al layout V1 y se cargan mediante un manifiesto de 34 etapas. La configuración evaluada usa `svrt_create_streaming_with_options` con prefetch activado y `svrt_restore_independent`, sobre MPS, con un lienzo de 688 × 512 píxeles y una imagen activa de 682 × 512.

No se dispone de información sobre el número de tokens o fotogramas de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO, porque el modelo no es de lenguaje y la model card no documenta el proceso de entrenamiento. La cadena de procedencia documentada es: SeedVR2-3B de ByteDance-Seed → Comfy-Org/SeedVR2 (referencia upstream común) → KDCCAI/redvsr-3b (checkpoint intermedio verificado) → whitelok/redvsr-3b-bf16 → whitelok/redvsr-3b-int8 (esta conversión). La model card advierte que la tarjeta de KDCCAI no documenta los pasos intermedios entre SeedVR2 y RedVSR.

Una innovación técnica destacable es el formato de empaquetado: los valores INT8 con signo se empaquetan dentro de almacenamiento BF16, de modo que un cargador BF16 convencional malinterpretaría los pesos. Este layout es distinto del usado por los ficheros ConvRot de Comfy-Org. Además, la cuantización es weight-only: la precisión de ejecución real depende del runtime, no del almacenamiento de pesos.

## Capacidades

- Restauración de vídeo (video-to-video): reparación de fotogramas degradados, eliminación de artefactos y reconstrucción de detalle.
- Superresolución de imagen y vídeo: ampliación de resolución manteniendo coherencia temporal entre fotogramas.
- Restauración de imagen fija: reparación de texturas y detalle en imágenes individuales.
- Procesamiento por streaming con prefetch: el runtime evaluado usa carga en streaming de las 34 etapas del DiT, lo que permite trabajar con memoria acotada.
- Ejecución en Apple Silicon vía MPS con el runtime nativo EZVideoRepair.
- No soporta generación de texto, código, matemáticas, tool calling, function calling, razonamiento multi-paso, agentes ni capacidades multilingües: no es un modelo de lenguaje.
- No se documentan modos de pensamiento (thinking), visión semántica ni audio; la entrada y salida son píxeles de vídeo o imagen.

## Casos de uso

- Restauración de archivo audiovisual: digitalización de material antiguo en baja resolución o con compresión agresiva, usando el modelo para reconstruir texturas y reducir artefactos fotograma a fotograma con coherencia temporal.
- Superresolución de vídeo para streaming o redes sociales: ampliación de clips rodados a 720p o 1080p hacia resoluciones mayores antes de la publicación, aprovechando el pipeline video-to-video.
- Limpieza de metraje de cámaras de vigilancia o dashcams: mejora de fotogramas ruidosos o con baja iluminación para facilitar la revisión humana, teniendo en cuenta que el modelo puede alterar texto fino y detalles pequeños.
- Postproducción de vídeo independiente en equipos Mac: el paquete INT8 de 4,0 GB cabe en la memoria unificada de un Mac con Apple Silicon y se ejecuta sobre MPS con el runtime EZVideoRepair, lo que permite flujos de restauración sin GPU dedicada.
- Restauración de imagen fija en lotes: reparación de fotografías escaneadas o capturas degradadas mediante el pipeline de image-restoration incluido en las etiquetas del modelo.
- Evaluación e integración en pipelines de investigación: el paquete incluye hashes SHA-256 (`hashes.json`), grafos TorchScript y manifiesto de carga, lo que facilita reproducir la configuración evaluada (lienzo 688 × 512, imagen activa 682 × 512) en experimentos comparativos frente al checkpoint BF16.
- Prototipado de restauración en local antes de escalar a infraestructura: al ser una conversión weight-only, sirve para validar calidad visual y latencia en un equipo de desarrollo antes de desplegar la versión BF16 en servidores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta una comprobación de fidelidad de la conversión: al comparar con el checkpoint original de ByteDance 3B redondeado a BF16 se encontraron diferencias en 212 de 635 tensores del DiT, mientras que el VAE y ambos embeddings de condicionamiento coincidieron. No se aportan métricas de PSNR, SSIM, LPIPS ni latencias medidas.

## Requisitos de hardware

- VRAM/memoria: el repositorio ocupa 4,0 GB; el DiT cuantizado a INT8 con 425 tensores BF16 y el VAE BF16 requieren memoria adicional en tiempo de ejecución no cuantificada en la información disponible. La configuración evaluada se ejecutó en MPS con lienzo de 688 × 512 píxeles.
- GPU recomendadas: Apple Silicon con MPS es el objetivo declarado (runtime nativo EZVideoRepair). No se documentan requisitos ni rendimiento en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: el tamaño de 4,0 GB sugiere que sí en tarjetas con 8 GB o más, pero no hay confirmación oficial ni runtime documentado para CUDA en esta ficha.
- Opciones de despliegue: runtime nativo EZVideoRepair con los directorios `graphs` y `weights` suministrados por separado, usando `svrt_create_streaming_with_options` con prefetch y `svrt_restore_independent`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de difusión de vídeo). Descarga mediante `hf download whitelok/redvsr-3b-int8 --local-dir ./redvsr-3b-int8`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precisión de pesos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| whitelok/redvsr-3b-int8 | 3B (DiT + VAE) | no aplica | INT8 weight-only + BF16 | seedvr2-apache-2.0-only (con matices) | Hugging Face, runtime EZVideoRepair |
| whitelok/redvsr-3b-bf16 | 3B (DiT + VAE) | no aplica | BF16 | seedvr2-apache-2.0-only (con matices) | Hugging Face (checkpoint base de esta conversión) |
| KDCCAI/redvsr-3b | 3B (DiT + VAE) | no aplica | no disponible | sin licencia separada documentada | Hugging Face (checkpoint intermedio verificado) |
| ByteDance-Seed/SeedVR2-3B | 3B | no aplica | BF16 | Apache-2.0 | Hugging Face y GitHub del proyecto SeedVR |
| Comfy-Org/SeedVR2 (3B) | 3B | no aplica | BF16 / ConvRot | Apache-2.0 | Hugging Face (referencia upstream común) |

No se dispone de datos de rendimiento comparativo entre estas variantes más allá de la comprobación de fidelidad de tensores mencionada en la model card.

## Limitaciones y advertencias

- La restauración puede alterar texturas, rotulación fina y movimiento; hay que comparar el resultado con el original antes de confiar en detalles pequeños.
- La conversión no es idéntica al original: 212 de 635 tensores del DiT difieren respecto al checkpoint de ByteDance 3B redondeado a BF16.
- Los pesos INT8 están empaquetados dentro de almacenamiento BF16; un cargador BF16 estándar los interpretará mal. Es obligatorio usar el runtime y los grafos compatibles.
- La cuantización es weight-only: la precisión de ejecución depende del runtime, no del formato de almacenamiento.
- El layout es distinto del de los ficheros ConvRot de Comfy-Org, por lo que no son intercambiables.
- Licencia: Apache-2.0 cubre los componentes SeedVR2, pero el snapshot de KDCCAI no aporta licencia separada para los cambios RedVSR y este repositorio no concede derechos adicionales sobre ellos. Antes de redistribuir o usar comercialmente hay que confirmar los términos con los titulares de derechos.
- No hay información sobre sesgos, idiomas ni comportamiento fuera del dominio de restauración de vídeo e imagen.
- El modelo no es un LLM: no admite prompts de texto, tool calling ni razonamiento; cualquier expectativa en ese sentido es un error de uso.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validación comunitaria publicada.

## Enlaces

- Hugging Face: https://huggingface.co/whitelok/redvsr-3b-int8
- Checkpoint BF16 base: https://huggingface.co/whitelok/redvsr-3b-bf16
- Notas de conversión: https://huggingface.co/whitelok/redvsr-3b-int8/blob/main/CONVERSION.md
- Procedencia: https://huggingface.co/whitelok/redvsr-3b-int8/blob/main/PROVENANCE.json
- Aviso legal: https://huggingface.co/whitelok/redvsr-3b-int8/blob/main/NOTICE
- Licencia: https://huggingface.co/whitelok/redvsr-3b-int8/blob/main/LICENSE
- Checkpoint intermedio KDCCAI: https://huggingface.co/KDCCAI/redvsr-3b/tree/4ca1c1c993ec8b71bd0de348f126cd86113092c4
- Comfy-Org/SeedVR2: https://huggingface.co/Comfy-Org/SeedVR2/tree/a31b4bb015e3c4c5e0f518cfbe071c808e3929ce
- ByteDance-Seed/SeedVR2-3B: https://huggingface.co/ByteDance-Seed/SeedVR2-3B/tree/37255ff8cccfb01071b87f635a5948ca8d53117c
- Proyecto SeedVR (GitHub): https://github.com/ByteDance-Seed/SeedVR
