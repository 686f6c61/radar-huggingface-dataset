# TensorForger/Steppe-SDXL-to-AyVAE-2D

## Resumen

Steppe · SDXL → AyVAE-2D es un traductor de latentes desarrollado por TensorForger que convierte el latente final de cuatro canales de un modelo SDXL en un latente de 48 canales compatible con el decodificador AyVAE-2D, manteniendo fija la resolución original de la imagen. No es un modelo generativo de texto ni un difusor completo, sino una pieza de infraestructura de inferencia pensada para encadenarse a la salida de un sampler SDXL y alimentar directamente el VAE AyVAE-2D, lo que permite decodificar o ampliar imágenes SDXL con un decodificador de mayor fidelidad sin volver a muestrear.

El repositorio contiene dos variantes de 100M de parámetros: una versión de un solo paso (destilada de la de cuatro pasos) con 32,5 ms de latencia a 1024² en una RTX 5090, y una versión base de cuatro pasos con 125,2 ms. La relevancia práctica reside en que se integra en ComfyUI mediante el nodo Steppe Translate Latent y se combina con el upscaler Steppe-AyVAE-2D para obtener ampliaciones 2× o 4× (encadenando dos pasadas) a partir de una única ejecución del generador.

La ficha se publica bajo licencia MIT, con el repositorio ocupando 0,4 GB y sin métricas de descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de traducción de latentes (proyección aprendida del latente fuente más generación del residuo en espacio AyVAE); no disponible el detalle de capas |
| Parametros totales | 100M (ambas variantes: 1-step y base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de imagen); entrada `[B, 4, H/8, W/8]`, salida `[B, 48, H/8, W/8]` |
| Tipos de cuantizacion | No disponible; los pesos se distribuyen en safetensors BF16 (inferencia en BF16 eager) |
| Idiomas soportados | No disponible (modelo de imagen, sin componente textual) |
| Licencia | MIT |
| Formato de pesos | safetensors (`steppe_sdxl_to_ayvae_2d_100M_1step.safetensors`, `steppe_sdxl_to_ayvae_2d_100M_base.safetensors`) |

## Arquitectura y entrenamiento

El modelo actúa como traductor entre dos espacios latentes: recibe el latente de cuatro canales que produce el sampler de SDXL (forma `[B, 4, H/8, W/8]`) y emite un latente de 48 canales para AyVAE-2D con las mismas dimensiones espaciales. Según la model card, ambas variantes usan una proyección aprendida del latente fuente y generan el residuo en el espacio AyVAE. Los últimos 16 canales de la salida se dejan a cero, lo que representa una imagen opaca.

La variante de un paso fue destilada a partir de la variante base de cuatro pasos, que emplea cuatro pasos Euler corregidos con shift 1,25. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se usaron técnicas de RLHF o DPO (no aplicables a este tipo de modelo). La innovación destacable es precisamente la destilación a un paso: permite traducir el latente con una sola evaluación de red (32,5 ms a 1024²) sin pérdida apreciable de calidad según las comparativas visuales de la model card.

## Capacidades

- Traducción de latentes SDXL (4 canales) a latentes AyVAE-2D (48 canales) a resolución nativa, sin cambiar ancho ni alto.
- Compatibilidad con checkpoints de layout SDXL: SDXL 1.0, Refiner, SDXL Turbo, Animagine XL 4.0, Juggernaut XL v9 e Illustrious XL.
- Integración con ComfyUI mediante los nodos Load Steppe Translator, Steppe Translate Latent, Load AyVAE, AyVAE Decode y Steppe Upscale Latent.
- Encadenamiento con el upscaler Steppe-AyVAE-2D (modelo de 500M, un paso) para ampliación 2×; dos pasadas encadenadas para 4×.
- Funcionamiento en modo de un paso (sin guidance efectiva) o de cuatro pasos con Euler corregido.
- No incluye generación de texto, razonamiento, código, tool calling, capacidades de agente ni multilingüismo: es exclusivamente un componente de pipeline de imagen.

## Casos de uso

- Decodificación de alta fidelidad de imágenes SDXL en ComfyUI: tras ejecutar el sampler SDXL, se conecta el latente al nodo Steppe Translate Latent y la salida a AyVAE Decode, obteniendo una imagen final con el decodificador AyVAE sin repetir el muestreo.
- Ampliación 2× de imágenes generadas: insertando el nodo Steppe Upscale Latent con el modelo de 500M antes del decodificador, se obtiene una imagen al doble de resolución partiendo de un único pase del generador, lo que ahorra cómputo frente a re-muestrear a mayor resolución.
- Ampliación 4× en dos pasadas: encadenando dos veces el upscaler sobre el latente traducido se alcanza 4× manteniendo la coherencia del contenido original.
- Flujos img2img desde fotografía: cargando una imagen RGB, codificándola con `sdxl_vae.safetensors` y traduciendo el latente resultante, se puede decodificar o ampliar una fotografía real con AyVAE (la model card incluye un ejemplo con una foto de interior de tulipán a 2×).
- Restauración y mejora de detalle en pipelines de producción de arte digital: el traductor preserva la estructura del latente SDXL y delega el detalle fino en AyVAE High, útil para ilustración anime o fotorrealismo donde el VAE nativo de SDXL pierde textura.
- Integración en herramientas de terceros basadas en ComfyUI: al distribuirse como safetensors y con nodos publicados en ComfyUI-Steppe 2.0 (instalable vía ComfyUI-Manager o `comfy node install steppe`), se puede incorporar a workflows existentes sin reentrenar nada.
- Evaluación comparativa de decodificadores: permite comparar en igualdad de condiciones el decode nativo de SDXL frente a AyVAE High partiendo del mismo latente fuente y la misma semilla.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks cuantitativos (FID, CLIP score, PSNR, SSIM) en la información disponible. La model card únicamente aporta tiempos de inferencia medidos en una RTX 5090, batch uno, BF16 eager, mediana de 60 traducciones en caliente, incluyendo transferencias CPU-GPU de un latente sintético con semilla para 1024 × 1024:

| Variante | Pasos | Tiempo a 1024² (RTX 5090) |
|---|---:|---:|
| `steppe_sdxl_to_ayvae_2d_100M_1step.safetensors` | 1 | 32,5 ms |
| `steppe_sdxl_to_ayvae_2d_100M_base.safetensors` | 4 | 125,2 ms |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 100M de parámetros en BF16 los pesos ocupan aproximadamente 0,2 GB, por lo que el consumo dominante vendrá del pipeline SDXL y del decodificador AyVAE que lo acompañan.
- GPU recomendadas: la medición oficial se realizó en una RTX 5090; por tamaño del traductor, cualquier GPU consumer con suficiente VRAM para el pipeline completo (SDXL + AyVAE) debería poder ejecutarlo.
- Cabe en GPU consumer: sí, el traductor en sí es muy ligero; el requisito real lo marca el resto del pipeline.
- Opciones de despliegue: ComfyUI (vía ComfyUI-Steppe 2.0, instalable desde ComfyUI-Manager o con `comfy node install steppe`); instalación manual colocando el traductor en `models/latent_translate_models/` y `ayvae_2d.safetensors` en `models/vae/`. No se mencionan soportes para vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput estimados: 32,5 ms (1 paso) y 125,2 ms (4 pasos) por traducción a 1024² en RTX 5090, batch uno, BF16 eager.

## Comparativa con modelos similares

No se han identificado en la información disponible modelos directamente comparables (traductores de latentes SDXL a AyVAE-2D). Como referencia de la misma familia, el propio autor publica el upscaler Steppe-AyVAE-2D (500M, un paso), que opera en un espacio distinto (ampliación de latente) y se usa de forma complementaria, no alternativa.

| Modelo | Parámetros | Función | Licencia | Disponibilidad |
|---|---|---|---|---|
| Steppe · SDXL → AyVAE-2D (este) | 100M | Traducción de latente SDXL (4ch) a AyVAE-2D (48ch) | MIT | Hugging Face, ComfyUI |
| Steppe-AyVAE-2D | 500M | Upscaling de latente AyVAE-2D (2×) | No disponible en la información | Hugging Face, ComfyUI |
| AyVAE-2D | No disponible | Decodificador VAE de 48 canales | No disponible en la información | Hugging Face |

## Limitaciones y advertencias

- Solo acepta latentes con layout SDXL; SD 1.5 también tiene cuatro canales pero requiere otro traductor con pesos distintos.
- Si se usa el SDXL Refiner, debe traducirse la muestra final, no la intermedia.
- La variante de un paso ignora la guidance; debe dejarse en `steps=0`, `hff=-1`, `guidance=1` y ruido por defecto.
- Los detalles finos pueden variar entre ejecuciones aunque las semillas estén fijas.
- No es un modelo generativo autónomo: sin un sampler SDXL y un decodificador AyVAE no produce imágenes.
- Los últimos 16 canales de la salida se fijan a cero (imagen opaca); no hay soporte documentado para transparencia.
- No hay información sobre sesgos, alucinación (no aplica en el sentido textual) ni evaluación cuantitativa de calidad; las comparativas son visuales.
- Licencia MIT: permite uso comercial y modificación, pero conviene verificar las licencias de los checkpoints SDXL y de AyVAE con los que se combine.
- El repositorio no registra descargas ni likes en el momento de la consulta, por lo que no hay validación comunitaria amplia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/TensorForger/Steppe-SDXL-to-AyVAE-2D
- Galería interactiva: https://huggingface.co/spaces/TensorForger/Steppe-2-Gallery
- Demo de ampliación: https://huggingface.co/spaces/TensorForger/Steppe
- Colección Steppe 2: https://huggingface.co/collections/TensorForger/steppe-2-6b28d25d42795f912a66bdd2
- Repositorio ComfyUI-Steppe: https://github.com/TensorForger/ComfyUI-Steppe
- Upscaler Steppe-AyVAE-2D: https://huggingface.co/TensorForger/Steppe-AyVAE-2D
- Decodificador AyVAE-2D: https://huggingface.co/TensorForger/AyVAE-2D
- SDXL 1.0: https://huggingface.co/stabilityai/stable-diffusion-xl-base-1.0
- SDXL Refiner: https://huggingface.co/stabilityai/stable-diffusion-xl-refiner-1.0
- SDXL Turbo: https://huggingface.co/stabilityai/sdxl-turbo
- Animagine XL 4.0: https://huggingface.co/cagliostrolab/animagine-xl-4.0
- Juggernaut XL v9: https://huggingface.co/RunDiffusion/Juggernaut-XL-v9
- Illustrious XL: https://huggingface.co/OnomaAIResearch/Illustrious-xl-early-release-v0
