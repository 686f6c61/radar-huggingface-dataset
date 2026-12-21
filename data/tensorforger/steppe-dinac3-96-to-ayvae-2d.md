# TensorForger/Steppe-dinac3-96-to-AyVAE-2D

## Resumen

Steppe dinac3_96 → AyVAE-2D es un traductor de latentes de imagen desarrollado por TensorForger que convierte representaciones latentes del códec dinac3_96 (96 canales, factor de compresión 16, codificador basado en Meta DINOv3) a latentes compatibles con el decodificador AyVAE-2D (48 canales, factor de compresión 8). El objetivo es dar a los usuarios de dinac3 acceso a los tres decodificadores de AyVAE y a los upscalers de la familia Steppe sin necesidad de recodificar la imagen original.

El modelo es un proyector residual pequeño (100M de parámetros nominales en el nombre del fichero) que mantiene fija la resolución original: una imagen de 1024×1024 produce una rejilla latente de 64×64 en la entrada y de 128×128 en la salida. Se distribuye en dos variantes, una de un paso destilada y otra base de cuatro pasos, ambas en formato safetensors y pensadas para integrarse en ComfyUI mediante el paquete Steppe.

Su relevancia es práctica: permite reutilizar latentes ya codificados por dinac3_96 con los decodificadores AyVAE y con los upscalers Steppe-AyVAE-2D, algo que hasta ahora exigía recodificar desde RGB. El repo ocupa aproximadamente 0,5 GB y la licencia es la de DINOv3 (dinov3-license), con restricciones de uso comercial que deben revisarse antes de desplegarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Traductor de latentes con proyección aprendida de la fuente y generación del residuo en espacio AyVAE; el codificador de origen dinac3_96 usa Meta DINOv3 |
| Parametros totales | 100M (según el nombre de los ficheros; no se detalla desglose) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de imagen, no de texto) |
| Tipos de cuantizacion | No disponible; los ficheros se distribuyen en safetensors y se ejecutan en BF16 según los ejemplos |
| Idiomas soportados | No disponible (modelo de imagen) |
| Licencia | dinov3-license (etiqueta `license: other`, `license_name: dinov3-license`) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El traductor recibe un tensor de forma `[B, 96, H/16, W/16]` correspondiente a un latente blanqueado de dinac3_96 v2.0 y produce un latente AyVAE de forma `[B, 48, H/8, W/8]`. La resolución original de la imagen se mantiene fija; los últimos 16 canales de la salida se rellenan con ceros, lo que representa una imagen opaca. Internamente, el modelo aplica una proyección aprendida sobre la fuente y genera el residuo en el espacio de AyVAE, en lugar de reconstruir el latente completo desde cero.

Se ofrecen dos variantes: una base que ejecuta cuatro pasos Euler corregidos con shift 1,25 (125,2 ms medianos a 1024² en una RTX 5090, batch uno, BF16 eager) y una versión de un paso destilada de la anterior (32,6 ms en las mismas condiciones). Los tiempos incluyen la transferencia CPU-GPU del latente sintético de entrada y la devolución del resultado, pero no la generación, el upscaling ni la decodificación del VAE. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO; el autor indica que el códec de referencia codificó imágenes RGB generadas con MOSS-Image SFT y Z-Image Turbo para producir los latentes de origen, y que el benchmark se realizó sobre 1.000 fotografías de Axis-V1.

## Capacidades

- Traducción de latentes de imagen de dinac3_96 v2.0 (y dflow_2b v0.9) a AyVAE-2D a la misma resolución de imagen.
- Compatibilidad con los tres decodificadores de AyVAE y con los upscalers Steppe-AyVAE-2D para ampliación 2× y 4×.
- Integración con ComfyUI mediante el paquete ComfyUI-Steppe y uso en Python con `load_translator`, `TranslateSettings` y `load_ayvae`.
- Ejecución en dos modos: un paso (destilado, más rápido) y cuatro pasos (base, mayor fidelidad).
- Soporte de semilla (`seed`) para reproducibilidad en la traducción.
- No es un modelo de texto: no tiene capacidades de generación de lenguaje, tool calling, agentes ni multilingüismo.

## Casos de uso

- Reutilización de latentes existentes: un pipeline que ya ha codificado imágenes con dinac3_96 puede traducir esos latentes a AyVAE sin volver a codificar desde RGB, ahorrando el coste del codificador DINOv3.
- Upscaling 2× y 4× en ComfyUI: tras la traducción, los latentes se envían a Steppe-AyVAE-2D y se decodifican con AyVAE High, lo que permite ampliar imágenes generadas o fotografías manteniendo detalle fino (plumaje, cabello, tejidos).
- Flujos de image-to-image con decodificadores alternativos: al disponer de tres decodificadores AyVAE, se puede comparar o seleccionar el decodificador según el tipo de imagen sin cambiar el latente de origen.
- Restauración y mejora de fotografías: el ejemplo del retrato en blanco y negro muestra traducción a 2× con upscaler HFF 0,87 y guidance 1,2, útil para ampliar retratos con detalle en ojos y barba.
- Prototipado rápido en Python: la API standalone permite integrar la traducción en scripts de investigación con control de semilla y tiempos de decenas de milisegundos por imagen a 1024².
- Evaluación comparativa de códecs: el benchmark sobre 1.000 imágenes de Axis-V1 (Patch FID, FID, PSNR) sirve para medir la pérdida introducida por la traducción frente a la decodificación nativa.

## Benchmarks y rendimiento

El autor publica una comparativa sobre 1.000 fotografías de Axis-V1 codificadas a 1024×1024, con decodificación nativa y traducida al mismo tamaño y sin upscaling. Patch FID se calcula con recortes nativos de 256×256. La información disponible solo incluye la primera fila completa:

| Ruta de decodificacion | Patch FID ↓ | FID ↓ | PSNR, dB ↑ |
|---|---:|---:|---:|
| Nativa | 0.684 | no disponible | no disponible |

Los valores de FID y PSNR para la ruta traducida no están disponibles en la información proporcionada. Tampoco se han publicado resultados de benchmarks de texto (MMLU, HumanEval, GSM8K), ya que el modelo no es de lenguaje.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con 100M de parámetros en BF16 el traductor ocupa del orden de 200 MB, pero el consumo total depende del codificador dinac3_96 (DINOv3) y del decodificador AyVAE-2D, que no se detallan.
- GPU recomendadas: el autor reporta tiempos en una RTX 5090; no se especifican requisitos mínimos ni pruebas en A100, H100 u otras GPU.
- Cabe en GPU de consumo: sí, el traductor por sí solo es pequeño; la viabilidad completa depende de los demás componentes del pipeline.
- Opciones de despliegue: paquete standalone de Steppe para Python, extensión ComfyUI-Steppe para ComfyUI y los espacios de Hugging Face del autor (galería interactiva y upscaler).
- Latencia y throughput: 32,6 ms (un paso) y 125,2 ms (cuatro pasos) medianos a 1024² en RTX 5090, batch uno, BF16 eager, incluyendo transferencias CPU-GPU del latente; no incluye generación, upscaling ni decodificación VAE.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia interna de la misma familia, el propio autor publica Steppe-AyVAE-2D (upscaler de 500M, un paso) y AyVAE-2D (decodificador), pero no se ofrecen tablas comparativas con alternativas externas de traducción de latentes.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Steppe dinac3_96 → AyVAE-2D | 100M | No aplica | Patch FID nativa 0.684; traducida no disponible | dinov3-license | Hugging Face, ComfyUI-Steppe |
| Steppe-AyVAE-2D | 500M | No aplica | No disponible | No disponible | Hugging Face |
| AyVAE-2D | No disponible | No aplica | No disponible | No disponible | Hugging Face |

## Limitaciones y advertencias

- Licencia dinov3-license: es una licencia con restricciones; debe revisarse el enlace LICENSE antes de cualquier uso comercial o redistribución.
- El traductor solo acepta latentes blanqueados de dinac3_96 v2.0 (y dflow_2b v0.9); otras versiones o códecs no son compatibles.
- El cargador VAE estándar de ComfyUI no tiene codificador nativo para dinac3_96, por lo que los ejemplos de imagen del repo son comparaciones y no un flujo completo de extremo a extremo.
- La salida rellena los últimos 16 canales con ceros, lo que asume imágenes opacas; no se documenta soporte para transparencia.
- Riesgo de alucinación visual: el autor advierte que los detalles finos generados en el upscaling difieren de la fotografía original (por ejemplo, hebras de pelo y cordones).
- Los tiempos reportados corresponden a una RTX 5090 y a un latente sintético; el rendimiento real dependerá del hardware y del pipeline completo.
- No se dispone de información sobre sesgos, idiomas (no aplica) ni evaluación en dominios distintos de Axis-V1.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TensorForger/Steppe-dinac3-96-to-AyVAE-2D
- Licencia: https://huggingface.co/TensorForger/Steppe-dinac3-96-to-AyVAE-2D/blob/main/LICENSE
- Galería interactiva: https://huggingface.co/spaces/TensorForger/Steppe-2-Gallery
- Upscaler (Space): https://huggingface.co/spaces/TensorForger/Steppe
- Colección Steppe 2: https://huggingface.co/collections/TensorForger/steppe-2-6b28d25d42795f912a66bdd2
- Repositorio ComfyUI-Steppe: https://github.com/TensorForger/ComfyUI-Steppe
- Códec de origen dinac3_96 v2.0: https://huggingface.co/data-archetype/dinac3_96
- dflow_2b v0.9: https://huggingface.co/data-archetype/dflow_2b/blob/main/RELEASES.md
- Decodificador AyVAE-2D: https://huggingface.co/TensorForger/AyVAE-2D/blob/main/ayvae_2d.safetensors
- Upscaler Steppe-AyVAE-2D: https://huggingface.co/TensorForger/Steppe-AyVAE-2D
- Dataset Axis-V1: https://huggingface.co/datasets/refine-axis/axis-v1_1k
