# TensorForger/Steppe-AyVAE-2D

## Resumen

Steppe-AyVAE-2D es un modelo de superresolucion de imagenes en espacio latente desarrollado por TensorForger, disenado para duplicar la resolucion (ancho y alto) de imagenes codificadas en el espacio latente de AyVAE-2D en una sola pasada. A diferencia de los upscalers clasicos que operan en espacio de pixeles, este modelo genera detalle directamente en el latente, incluyendo los bordes de capas transparentes, lo que lo hace adecuado para flujos de trabajo con imagenes RGBA.

La relevancia del modelo radica en su integracion con el ecosistema ComfyUI mediante el nodo Steppe Upscale Latent y los traductores de latentes de otros modelos generativos (H3-Image, FLUX.2, Wan 2.1). Esto permite encadenar la generacion y el reescalado sin volver a decodificar y codificar la imagen entre pasos, reduciendo el coste computacional y la perdida de informacion. El modelo se distribuye en tres tamanos (500M, 100M y 20M parametros) y en variantes "recursive" que aprenden de los errores del traductor y de sus propias ampliaciones previas.

La version "recursive 500M" reduce el patch FID un 28% a 2x y un 49% a 4x respecto al modelo original de un paso sobre 1.000 fotografias del conjunto Axis-V1, segun los datos publicados en la model card. El repositorio ocupa 3.9 GB y se publica bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Flow matching sobre latentes AyVAE-2D (codigos de 48 canales); modelos one-step destilados para inferencia en una sola llamada |
| Parametros totales | 502.7M (variante 500M), 102.6M (100M), 20.3M (20M) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo de imagen) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de imagen, sin componente textual) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo opera sobre los codigos latentes de 48 canales de AyVAE-2D (`ayvae_v1`) y genera un residuo sobre la entrada alineada mediante rectified flow. Los modelos one-step estan destilados para inferencia en una sola llamada, mientras que la variante `steppe_ayvae_2d_500M_base` utiliza seis pasos. La familia "recursive" se entrena aprendiendo de los errores del traductor y de sus propias ampliaciones anteriores, lo que reduce el error acumulado al encadenar pasadas para alcanzar 4x. Todos los archivos leen la misma calibracion de opacidad del VAE, incluso para entradas RGB opacas.

Los datos de entrenamiento no se detallan en la informacion disponible: no se especifica el numero de tokens, la composicion del dataset ni si hubo etapas de RLHF o DPO (poco habitual en un modelo de imagen). Los benchmarks publicados se evaluan sobre 1.000 fotografias del conjunto Axis-V1, partiendo de 512² o 256² y terminando en 1024² con el decodificador AyVAE High, HFF automatico y guidance 1. El sampler de investigacion utilizo ruido independiente en cada pasada, y la model card advierte de que las imagenes generadas pueden comportarse de forma distinta, especialmente en regiones suaves de entradas H3 con ruido.

## Capacidades

- Superresolucion de imagenes RGB y RGBA en espacio latente, duplicando ancho y alto en una pasada.
- Encadenamiento de dos pasadas para alcanzar un factor 4x con la misma semilla y ajustes.
- Generacion de detalle en los bordes de capas transparentes (alpha recto), con soporte de `encode_alpha` y `decode_alpha`.
- Operacion sin prompt: el reescalado no requiere texto ni muestreo adicional del generador original.
- Compatibilidad con latentes traducidos desde H3-Image, FLUX.2 y Wan 2.1 mediante traductores de Steppe.
- Integracion con ComfyUI a traves de los nodos AyVAE Encode, Steppe Upscale Latent, AyVAE Decode y Steppe Translate Latent.
- Ejecucion en imagenes unicamente (sin componente textual ni multimodal).

## Casos de uso

- **Reescalado de ilustraciones con transparencia en pipelines de diseno**: el modelo procesa imagenes RGBA y genera detalle en los bordes alpha, por lo que resulta adecuado para assets de interfaz, sprites o ilustraciones con capas transparentes que deben duplicarse de resolucion sin halos.
- **Ampliacion 4x de salidas de generadores en ComfyUI**: con `repeats=2` en ComfyUI-Steppe 2.1 o dos nodos de upscale en la version 2.0, se obtiene un 4x encadenando dos pasadas con la misma semilla, evitando decodificaciones intermedias.
- **Optimizacion de latentes antes de la decodificacion final**: al codificar o traducir una sola vez y decodificar unicamente al final, se reduce el coste frente a flujos que reescalan en espacio de pixeles.
- **Restauracion de fotografias de baja resolucion**: los resultados sobre Axis-V1 muestran una reduccion del patch FID del 49% a 4x con la variante recursive 500M frente al modelo original de un paso.
- **Produccion con restricciones de memoria**: la variante de 20M parametros (3.127 de patch FID a 2x en modo recursive) permite reescalar imagenes grandes en equipos con VRAM limitada.
- **Traduccion de latentes entre generadores**: el flujo Sampler -> Steppe Translate Latent -> Steppe Upscale Latent permite ampliar muestras de H3-Image, FLUX.2 o Wan 2.1 sin recodificar en pixeles.

## Benchmarks y rendimiento

Patch FID (menor es mejor) sobre 1.000 fotografias de Axis-V1, media geometrica de los traductores one-step H3-Image, FLUX.2 y Wan 2.1, con decodificador AyVAE High, HFF automatico y guidance 1:

| Modelo one-step | 2x original | 2x recursive | 4x original | 4x recursive |
|---|---:|---:|---:|---:|
| 500M | 3.371 | **2.436** | 13.621 | **6.968** |
| 100M | 3.349 | 2.636 | 13.102 | 7.429 |
| 20M | 4.384 | 3.127 | 17.380 | 9.168 |

La variante recursive 500M reduce el patch FID un 28% a 2x y un 49% a 4x respecto al modelo original de un paso.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo mas grande (500M parametros, 502.7M) ocupa del orden de 2 GB en fp16 solo en pesos; el repositorio completo son 3.9 GB. Para la variante de 20M el peso es minimo (decenas de MB).
- GPU recomendadas: no se especifican en la informacion disponible. Por tamano, cualquier GPU consumer con 4-8 GB de VRAM deberia poder ejecutar la variante 500M; las variantes 100M y 20M caben en GPUs de gama baja.
- Cabe en GPU consumer: si, previsiblemente en tarjetas con 4 GB o mas para la variante 500M; no se publican requisitos minimos exactos.
- Opciones de despliegue: ComfyUI (via ComfyUI-Steppe, instalable con `comfy node install steppe` o desde ComfyUI-Manager); Spaces de Hugging Face (galeria interactiva y demo de upscale). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la informacion proporcionada (la model card enlaza a una seccion de velocidades medidas no incluida en el texto extraido).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / factor | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Steppe-AyVAE-2D recursive 500M | 502.7M | Latente AyVAE 48 canales, 2x por pasada, 4x encadenado | Patch FID 2.436 (2x) / 6.968 (4x) en Axis-V1 | MIT | Hugging Face + ComfyUI |
| Steppe-AyVAE-2D recursive 100M | 102.6M | Igual | Patch FID 2.636 (2x) / 7.429 (4x) | MIT | Hugging Face + ComfyUI |
| Steppe-AyVAE-2D recursive 20M | 20.3M | Igual | Patch FID 3.127 (2x) / 9.168 (4x) | MIT | Hugging Face + ComfyUI |
| Steppe-AyVAE-2D 500M original one-step | 502.7M | Igual | Patch FID 3.371 (2x) / 13.621 (4x) | MIT | Hugging Face + ComfyUI |

No se dispone de datos de modelos externos comparables (upscalers en espacio latente de otros autores) en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al ser un modelo de superresolucion, hereda el contenido de la imagen de entrada.
- Riesgo de alucinacion de detalle: el modelo genera detalle nuevo directamente en el latente, por lo que puede introducir texturas o estructuras no presentes en la entrada.
- Comportamiento distinto en imagenes generadas: la model card advierte de que las imagenes generadas pueden comportarse de forma diferente a las fotografias, especialmente en regiones suaves de entradas H3 con ruido.
- Dependencia de AyVAE-2D y de sus traductores: el modelo solo procesa latentes `ayvae_v1` de 48 canales y requiere el VAE `ayvae_2d.safetensors` para codificar y decodificar.
- Solo imagenes: no acepta prompts ni texto; no es un modelo multimodal.
- Restricciones de licencia: licencia MIT, sin restricciones conocidas para uso comercial.
- Caveats de produccion: el sampler de investigacion uso ruido independiente por pasada, mientras que en ComfyUI las dos pasadas comparten semilla y ajustes; los resultados pueden diferir de los benchmarks publicados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TensorForger/Steppe-AyVAE-2D
- Galeria interactiva: https://huggingface.co/spaces/TensorForger/Steppe-2-Gallery
- Demo de upscale: https://huggingface.co/spaces/TensorForger/Steppe
- Coleccion Steppe 2: https://huggingface.co/collections/TensorForger/steppe-2-6b28d25d42795f912a66bdd2
- Repositorio ComfyUI-Steppe: https://github.com/TensorForger/ComfyUI-Steppe
- AyVAE-2D: https://huggingface.co/TensorForger/AyVAE-2D
- Pesos AyVAE-2D: https://huggingface.co/TensorForger/AyVAE-2D/blob/main/ayvae_2d.safetensors
