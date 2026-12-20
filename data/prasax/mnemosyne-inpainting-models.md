# prasax/mnemosyne-inpainting-models

## Resumen

`prasax/mnemosyne-inpainting-models` es un repositorio de artefactos de modelos de inpainting de imagenes (eliminacion de objetos y relleno de regiones) publicado por el usuario prasax. No es un modelo entrenado desde cero: contiene conversiones a TorchScript de dos modelos de difusion desarrollados originalmente por HUST Vision Lab / VIVO AI Lab, denominados Moebius y PixelHacker, en sus checkpoints afinados sobre Places2.

El objetivo del repositorio es facilitar la inferencia local en Windows con PyTorch 2.5.1, empaquetando los nucleos del modelo en ficheros `.mnp` con gestion de dispositivo portable. Los nucleos no incluyen el sampler ni el VAE: para generar imagenes completas se necesita un sampler externo y el VAE SDXL (`madebyollin/sdxl-vae-fp16-fix`), que se distribuye por separado.

Es relevante porque ofrece pesos ya convertidos y verificables (con hashes SHA-256 en `model-files.json`) de dos modelos de inpainting de referencia, aunque el repositorio tiene 0 descargas y 0 likes en el momento de la consulta y su licencia HUSTVL 1.0 impone restricciones que deben revisarse antes de cualquier uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelos de difusion (latent diffusion) convertidos a TorchScript; PixelHacker usa atencion lineal con compuertas por bloques (blockwise gated linear attention) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo de imagen, no de texto) |
| Tipos de cuantizacion | no disponible (pesos TorchScript en `.mnp`; el VAE externo se ofrece en fp16) |
| Idiomas soportados | no disponible (modelo de imagen; sin capacidades de texto) |
| Licencia | hustvl-license-1.0 (etiquetada como `other` en Hugging Face) |
| Formato de pesos | TorchScript (`.mnp`), mas fichero `model-files.json` con hashes SHA-256 |

Datos adicionales del repositorio: tamano total de 4.4 GB, pipeline `image-to-image`, tags `image-inpainting`, `torchscript`, `object-removal`.

## Arquitectura y entrenamiento

El repositorio agrupa dos modelos de difusion para inpainting: Moebius y PixelHacker, ambos procedentes de HUST Vision Lab / VIVO AI Lab y afinados sobre el dataset Places2 (`ft_places2/diffusion_pytorch_model.bin`). La conversion a TorchScript preserva los pesos originales y anade gestion de dispositivo portable. PixelHacker incorpora una implementacion de atencion lineal con compuertas por bloques equivalente a la de referencia.

La interfaz de los nucleos TorchScript espera una entrada latente de forma `[2,9,64,64]`, un timestep entero `[1]` y IDs de condicionamiento `[2,10]`. El sampler y el VAE SDXL no estan incluidos y deben obtenerse por separado. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset (mas alla de Places2 en el afinado) ni sobre el uso de RLHF/DPO, que no aplica a modelos de difusion de imagen.

## Capacidades

- Inpainting de imagenes: relleno de regiones enmascaradas a partir de una imagen de entrada y una mascara.
- Eliminacion de objetos (`object-removal`): borrado de elementos no deseados y reconstruccion coherente del fondo.
- Generacion imagen-a-imagen condicionada por latentes y timesteps.
- Dos variantes intercambiables: Moebius y PixelHacker, con implementaciones de atencion distintas.
- Ejecucion local en Windows con PyTorch 2.5.1 mediante TorchScript.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes, capacidades multilingues ni modos de vision o audio.

## Casos de uso

- Eliminacion de objetos en fotografias: se pasa la imagen y una mascara binaria de la region a borrar; el modelo reconstruye el fondo coherente, util para limpieza de catalogo de producto.
- Retoque fotografico semi-automatico: integrado en un editor de escritorio en Windows, permite rellenar zonas seleccionadas por el usuario sin depender de servicios en la nube.
- Limpieza de imagenes de escenas de interior o exterior: al estar afinados sobre Places2, encajan mejor en fondos de interiores, paisajes y escenas cotidianas.
- Prototipado de investigacion en inpainting: los nucleos TorchScript permiten reproducir resultados de Moebius y PixelHacker con un sampler y VAE propios, sin reimplementar la red.
- Pipeline offline de anonimizacion visual: borrado de logos, matricula o rostros en lotes de imagenes antes de su publicacion, ejecutando todo en local.
- Comparativa de arquitecturas de atencion: al incluir Moebius y PixelHacker en el mismo formato, sirve para evaluar el impacto de la atencion lineal con compuertas frente a la atencion estandar en la misma tarea.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio ocupa 4.4 GB, por lo que los pesos en disco requieren al menos ese espacio; la VRAM necesaria para inferencia no esta documentada.
- La entrada latente es de forma `[2,9,64,64]`, lo que sugiere un coste de memoria moderado por paso de difusion, pero no se especifica el consumo total.
- No se indican GPU recomendadas (A100, H100, RTX 4090, etc.) ni si cabe en GPU de consumo; no disponible.
- Despliegue: los nucleos son TorchScript y estan pensados para ejecutarse con PyTorch 2.5.1 en Windows; se requiere ademas un sampler y el VAE SDXL `madebyollin/sdxl-vae-fp16-fix`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| prasax/mnemosyne-inpainting-models (Moebius + PixelHacker, TorchScript) | no disponible | no disponible | no disponible | hustvl-license-1.0 | Hugging Face, 0 descargas, 0 likes |
| hustvl/Moebius (original) | no disponible | no disponible | no disponible | HUSTVL License 1.0 | Hugging Face (revision 084ddbf) |
| hustvl/PixelHacker (original) | no disponible | no disponible | no disponible | HUSTVL License 1.0 | Hugging Face (revision b4d6c8e) |

No se dispone de datos de rendimiento ni de parametros para establecer una comparativa cuantitativa con otros modelos de inpainting.

## Limitaciones y advertencias

- Licencia HUSTVL 1.0: es una licencia propia con condiciones especificas; deben leerse los textos completos incluidos en el repositorio antes de cualquier uso, especialmente comercial.
- Los ficheros `.mnp` son solo nucleos TorchScript: no incluyen instalador, aplicacion, sampler ni VAE, por lo que no son un producto listo para usar.
- El VAE SDXL necesario se distribuye por separado y tiene su propia licencia.
- Al estar afinados sobre Places2, el rendimiento puede degradarse en dominios muy distintos (retratos, ilustracion, imagenes medicas, etc.).
- Riesgo de artefactos y reconstrucciones poco realistas en regiones grandes o con texturas complejas; no se han publicado evaluaciones cuantitativas.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso en produccion ni mantenimiento continuado.
- Fechas de creacion y actualizacion del repositorio (diciembre de 2026) deben verificarse antes de confiar en la vigencia de los artefactos.
- No hay soporte multilingue ni de texto: cualquier tarea de texto requiere otro modelo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/prasax/mnemosyne-inpainting-models
- Licencia HUSTVL: https://huggingface.co/prasax/mnemosyne-inpainting-models/blob/main/Moebius-HUSTVL.txt
- Moebius original: https://huggingface.co/hustvl/Moebius
- PixelHacker original: https://huggingface.co/hustvl/PixelHacker
- VAE SDXL fp16: https://huggingface.co/madebyollin/sdxl-vae-fp16-fix
- Codigo Moebius: https://github.com/hustvl/Moebius
- Codigo PixelHacker: https://github.com/hustvl/PixelHacker
