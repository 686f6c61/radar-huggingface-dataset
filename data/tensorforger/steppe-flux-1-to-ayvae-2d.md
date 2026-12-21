# TensorForger/Steppe-Flux.1-to-AyVAE-2D

## Resumen

Steppe · FLUX.1 → AyVAE-2D es un traductor de latentes (latent translator) desarrollado por TensorForger que convierte latentes de 16 canales del VAE de FLUX.1 en latentes de 48 canales compatibles con AyVAE-2D. No es un modelo generativo de texto ni de imagen: es un modulo auxiliar de image-to-image que se inserta en un pipeline de difusion para permitir la decodificacion y el reescalado de latentes con AyVAE-2D sin regenerar la imagen desde cero.

El modelo esta pensado para el ecosistema ComfyUI y se distribuye como un safetensors de aproximadamente 100M de parametros (fichero `steppe_flux_1_to_ayvae_2d_100M_1step.safetensors`), con variantes de uno y cuatro pasos. Acepta latentes de generadores que comparten el VAE de FLUX.1 (FLUX.1 dev, Schnell, Kontext, Krea, Fill, Depth, Canny), ademas de HiDream, Kandinsky, Z-Image, Chroma, Lumina Image 2.0, OmniGen2, LongCat-Image, Ovis-Image, Boogu-Image y NewBie, siempre que el latente de 16 canales se entregue desempaquetado.

Su relevancia actual es practica: permite encadenar un generador existente con AyVAE-2D para decodificar con mayor fidelidad de detalle o para aplicar un upscaler latente (Steppe-AyVAE-2D, 500M, un paso) sin volver a ejecutar el generador. El repositorio ocupa 0.5 GB y se publica bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Traductor de latentes (latent translator) sobre latentes de 16 canales; arquitectura interna no detallada en la model card |
| Parametros totales | Aproximadamente 100M (segun el nombre del fichero `steppe_flux_1_to_ayvae_2d_100M_1step.safetensors`) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (no aplica; modelo de imagen) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (no aplica; modelo de imagen) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del traductor. Lo que si especifica es su contrato de entrada y salida: recibe un latente de forma `[B, 16, H/8, W/8]` (el VAE de FLUX.1) y devuelve un latente de forma `[B, 48, H/8, W/8]` compatible con AyVAE-2D, manteniendo fijas la anchura y la altura originales. Los ultimos 16 canales de la salida se rellenan con ceros, lo que representa una imagen opaca. El latente de entrada debe estar desempaquetado: una secuencia de tokens de transformer aplanada requiere desempaquetarse antes.

El modelo se ofrece en variantes de uno y cuatro pasos. En la variante de un paso, el traductor ignora la guia (guidance); en la de cuatro pasos se emplean valores de guidance en torno a 1.1. La card indica que los parametros recomendados para el traductor son `steps=0`, `hff=-1`, `guidance=1` y ruido por defecto. No se publican datos sobre el dataset de entrenamiento, el numero de tokens, ni si hubo etapas de ajuste fino o refuerzo.

## Capacidades

- Traduccion de latentes de 16 canales (VAE de FLUX.1) a latentes de 48 canales (AyVAE-2D) a la misma resolucion espacial.
- Compatibilidad con multiples generadores que usan el VAE de FLUX.1: FLUX.1 dev, Schnell, Kontext, Krea, Fill, Depth y Canny.
- Compatibilidad con HiDream (I1 Full, I1 Dev, I1 Fast, E1.1), Kandinsky (5.0 T2I Lite, ImageSR 2.0), Z-Image, Z-Image Turbo, Chroma, Lumina Image 2.0, OmniGen2, LongCat-Image, LongCat-Image-Edit, Ovis-Image, Boogu-Image y NewBie.
- Integracion nativa en ComfyUI mediante los nodos `Load Steppe Translator`, `Steppe Translate Latent`, `Load AyVAE` y `AyVAE Decode`.
- Encadenamiento con el upscaler latente Steppe-AyVAE-2D (500M, un paso) para reescalado 2x, y con dos pasadas para 4x, ejecutando el generador una sola vez.
- Soporte de variantes de uno y cuatro pasos.
- No soporta generacion de texto, razonamiento, codigo, tool calling, agentes ni capacidades multilingues.

## Casos de uso

- Decodificacion de mayor fidelidad en ComfyUI: tras generar con FLUX.1 Schnell, se conecta el latente del sampler a `Steppe Translate Latent` y la salida a `AyVAE Decode` en modo High, obteniendo detalles mas finos (venas de hojas, pestanas, brillos) que con la decodificacion bicubica del VAE original.
- Reescalado 2x sin regenerar: se inserta `Steppe Upscale Latent` con el modelo de 500M de Steppe-AyVAE-2D antes del decodificador, de modo que el generador se ejecuta una sola vez y el coste adicional se limita al traductor y al upscaler latente.
- Reescalado 4x en dos pasadas: encadenando dos pasadas del upscaler latente sobre el latente traducido, util para ampliar ilustraciones o fotografias generadas a resoluciones de impresion.
- Migracion de pipelines existentes a AyVAE-2D: proyectos que ya generan con FLUX.1, Z-Image, HiDream o Kandinsky pueden aprovechar las ventajas de decodificacion de AyVAE-2D sin cambiar su generador ni reentrenar nada.
- Integracion en flujos de trabajo de ComfyUI compartidos: la card incluye ficheros JSON de workflow (por ejemplo `examples/ginkgo.json`, `examples/hiker.json`, `examples/octopus.json`, `examples/cyclist.json`) que se pueden arrastrar al lienzo para reproducir resultados con semillas fijas.
- Prototipado de upscaling en produccion de imagen: al ser un modulo de 100M de parametros y un solo paso, el coste computacional anadido es bajo en comparacion con volver a muestrear con el modelo base, lo que lo hace adecuado para lotes grandes en entornos con GPU de gama media.
- Evaluacion comparativa de decodificadores: la galeria de la card compara recortes emparejados entre decodificacion bicubica nativa y el resultado tras traduccion y decodificacion con AyVAE-2D, lo que sirve como referencia para decidir si merece la pena adoptar AyVAE-2D en un pipeline concreto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye comparativas visuales cualitativas (recortes emparejados de bicubico frente a Steppe) y valores de HFF y guidance usados en los ejemplos, sin metricas cuantitativas como FID, PSNR o SSIM.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con aproximadamente 100M de parametros en el traductor, el peso en precision completa ronda los 0.4 GB, por lo que el consumo dominante proviene del generador y del decodificador AyVAE-2D, no del traductor.
- GPU recomendadas: no disponible en la informacion proporcionada. Al ser un modulo ligero, cabe esperar que funcione en GPUs consumer, pero la card no especifica modelos.
- Compatibilidad con GPU consumer: no confirmada en la card; el cuello de botella sera el generador de imagen y AyVAE-2D, no el traductor.
- Opciones de despliegue: ComfyUI (via ComfyUI-Steppe 2.0, instalable desde ComfyUI-Manager o con `comfy node install steppe`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Instalacion manual: el traductor va en `models/latent_translate_models/` y `ayvae_2d.safetensors` en `models/vae/`.
- Latencia y throughput: no disponibles. La card solo indica que la variante de un paso es mas rapida que la de cuatro pasos y que el modo Medium de AyVAE-2D prioriza velocidad frente a High.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Entrada | Salida | Licencia |
|---|---|---|---|---|---|
| Steppe · FLUX.1 → AyVAE-2D | Traductor de latentes | ~100M | Latente 16 canales (VAE FLUX.1) | Latente 48 canales (AyVAE-2D) | Apache 2.0 |
| Steppe-Wan2.1-to-AyVAE-2D | Traductor de latentes | No disponible | Latente 16 canales (VAE Wan 2.1) | Latente 48 canales (AyVAE-2D) | No disponible en la informacion |
| Steppe-AyVAE-2D | Upscaler latente | 500M | Latente AyVAE-2D | Latente AyVAE-2D reescalado | No disponible en la informacion |

La comparativa se limita a los modelos de la propia coleccion Steppe 2 de TensorForger, ya que la informacion proporcionada no incluye otros traductores de latentes comparables de terceros. La diferencia clave entre Steppe · FLUX.1 → AyVAE-2D y Steppe-Wan2.1-to-AyVAE-2D es el VAE de origen: el primero acepta latentes del VAE de FLUX.1 (tambien usado por Krea dev), mientras que el segundo acepta latentes del VAE de Wan 2.1, que tambien emplea Krea 2. Wan y SD 3.5 comparten 16 canales pero requieren sus propios traductores.

## Limitaciones y advertencias

- No es un modelo generativo: no produce imagenes desde texto ni desde ruido; solo transforma latentes existentes. Usarlo fuera de un pipeline con un generador y un decodificador AyVAE-2D no tiene sentido.
- El latente de entrada debe estar desempaquetado. Pasar una secuencia de tokens aplanada de un transformer produce resultados incorrectos.
- Solo acepta latentes de 16 canales del VAE de FLUX.1. Otros VAEs de 16 canales (Wan, SD 3.5) requieren traductores especificos.
- La variante de un paso ignora la guia; configurar `guidance` distinto de 1 en esa variante no tiene efecto.
- La card advierte de que los detalles finos pueden variar entre ejecuciones aunque las semillas esten fijadas.
- No se publican datos de entrenamiento, sesgos, tasas de alucinacion ni evaluaciones cuantitativas, por lo que no hay evidencia objetiva de calidad mas alla de la galeria visual del autor.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia de AyVAE-2D y de los generadores de origen, que pueden tener restricciones propias (por ejemplo, FLUX.1 dev y Krea dev tienen licencias no comerciales en algunos casos).
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el 2026-12-21, por lo que se trata de un modelo muy reciente y sin validacion comunitaria.
- No hay informacion sobre cuantizaciones disponibles ni sobre requisitos minimos de hardware.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/TensorForger/Steppe-Flux.1-to-AyVAE-2D
- Galeria interactiva: https://huggingface.co/spaces/TensorForger/Steppe-2-Gallery
- Demo de reescalado: https://huggingface.co/spaces/TensorForger/Steppe
- Coleccion Steppe 2: https://huggingface.co/collections/TensorForger/steppe-2-6b28d25d42795f912a66bdd2
- Repositorio ComfyUI-Steppe: https://github.com/TensorForger/ComfyUI-Steppe
- Modelo Steppe-AyVAE-2D: https://huggingface.co/TensorForger/Steppe-AyVAE-2D
- Modelo Steppe-Wan2.1-to-AyVAE-2D: https://huggingface.co/TensorForger/Steppe-Wan2.1-to-AyVAE-2D
- VAE AyVAE-2D: https://huggingface.co/TensorForger/AyVAE-2D/blob/main/ayvae_2d.safetensors
- FLUX.1 dev: https://huggingface.co/black-forest-labs/FLUX.1-dev
- FLUX.1 Schnell: https://huggingface.co/black-forest-labs/FLUX.1-schnell
- FLUX.1 Kontext dev: https://huggingface.co/black-forest-labs/FLUX.1-Kontext-dev
- FLUX.1 Krea dev: https://huggingface.co/black-forest-labs/FLUX.1-Krea-dev
- FLUX.1 Fill dev: https://huggingface.co/black-forest-labs/FLUX.1-Fill-dev
- FLUX.1 Depth dev: https://huggingface.co/black-forest-labs/FLUX.1-Depth-dev
- FLUX.1 Canny dev: https://huggingface.co/black-forest-labs/FLUX.1-Canny-dev
- HiDream I1 Full: https://huggingface.co/HiDream-ai/HiDream-I1-Full
- HiDream I1 Dev: https://huggingface.co/HiDream-ai/HiDream-I1-Dev
- HiDream I1 Fast: https://huggingface.co/HiDream-ai/HiDream-I1-Fast
- HiDream E1.1: https://huggingface.co/HiDream-ai/HiDream-E1-1
- Kandinsky 5.0 T2I Lite: https://huggingface.co/kandinskylab/Kandinsky-5.0-T2I-Lite
- Kandinsky ImageSR 2.0: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0
- Z-Image: https://huggingface.co/Tongyi-MAI/Z-Image
- Z-Image Turbo: https://huggingface.co/Tongyi-MAI/Z-Image-Turbo
- Chroma: https://huggingface.co/lodestones/Chroma
- Lumina Image 2.0: https://huggingface.co/Alpha-VLLM/Lumina-Image-2.0
- OmniGen2 (repackaged): https://huggingface.co/Comfy-Org/Omnigen2_ComfyUI_repackaged
- LongCat-Image: https://huggingface.co/Meituan-LongCat/LongCat-Image
- LongCat-Image-Edit: https://huggingface.co/Meituan-LongCat/LongCat-Image-Edit
- Ovis-Image (repackaged): https://huggingface.co/Comfy-Org/Ovis-Image
- Boogu-Image (repackaged): https://huggingface.co/Comfy-Org/Boogu-Image
- NewBie (repackaged): https://huggingface.co/Comfy-Org/NewBie-image-Exp0.1_repackaged
