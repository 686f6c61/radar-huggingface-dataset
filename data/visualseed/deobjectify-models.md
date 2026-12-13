# visualseed/deobjectify-models

## Resumen

De-Objectify pre-built models es un repositorio de artefactos Core ML preconvertidos para De-Objectify, una aplicacion de eliminacion de objetos en dispositivo (on-device) para Apple silicon. No se trata de un modelo unico, sino de una coleccion de diez paquetes de instalacion que empaquetan modelos de difusion y de superresolucion ya convertidos a Core ML, listos para descomprimir en la carpeta Models de la aplicacion. El autor es visualseed y el repositorio ocupa 40 GB.

El problema que resuelve es el de la distribucion y el despliegue: en lugar de que el usuario tenga que convertir manualmente pesos de Stable Diffusion o FLUX a Core ML en su propia maquina, el repositorio ofrece instalaciones byte-identicas a las que produce la receta del catalogo de la aplicacion, validadas en la maquina de referencia y fijadas por sha256. Incluye variantes de inpainting de Stable Diffusion 1.5, 2.1 y SDXL, una variante de SDXL con el LoRA de eliminacion OSOR fusionado, SDXL RORem destilado a 4 pasos, y FLUX.2 Klein 4B con y sin el LoRA object-remove de fal.

Es relevante ahora porque consolida en un solo repositorio el ecosistema de eliminacion de objetos y restauracion de imagen para el stack de Apple (Core ML), con licencias mixtas claramente separadas por artefacto y una trazabilidad criptografica de cada paquete. No es un modelo de lenguaje: no genera texto ni razona, sino que ejecuta inpainting y superresolucion de imagen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelos de difusion (SD 1.5, SD 2.1, SDXL 1.0, FLUX.2 Klein 4B) y redes de superresolucion (GFPGAN, Real-ESRGAN, BSRGAN), convertidos a Core ML |
| Parametros totales | No disponible por artefacto; FLUX.2 Klein es de 4B; el resto no se especifica |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelos de imagen) |
| Tipos de cuantizacion | No disponible (formato Core ML; no se detallan precisiones por artefacto) |
| Idiomas soportados | No disponible (no aplica a modelos de imagen) |
| Licencia | Mixta: CreativeML Open RAIL-M, CreativeML Open RAIL++-M, Apache-2.0 y BSD-3-Clause, segun artefacto (ver LICENSES.md) |
| Formato de pesos | Core ML, empaquetado en archivos zip con arbol Resources/ (familia SD) o layout plano (FLUX) |

## Arquitectura y entrenamiento

El repositorio no entrena modelos propios: redistribuye derivados preconvertidos de modelos base existentes. Los artefactos de la familia Stable Diffusion emplean arquitecturas de difusion latente con un modulo de inpainting (UNet condicionada por mascara); SDXL 1.0 inpainting 0.1 es la variante de mayor resolucion de esa familia. La variante sdxl-remove fusiona el LoRA de eliminacion OSOR (fase 2) en los pesos de SDXL Inpainting, y sdxl-rorem aplica RORem, una destilacion LCM a 4 pasos, sobre SDXL. Los artefactos FLUX.2 Klein 4B usan la arquitectura FLUX.2 en su variante pequena de 4B parametros, con y sin el LoRA object-remove de fal fusionado.

Los tres artefactos de superresolucion y restauracion son redes GAN: GFPGAN v1.4 para restauracion de caras, Real-ESRGAN x4plus anime 6B para arte y CGI, y BSRGAN x4 para fotografia de baja resolucion. No se dispone de informacion sobre el numero de tokens, la composicion del dataset ni sobre si hubo RLHF o DPO, ya que se trata de modelos de imagen y el autor no documenta el entrenamiento de los modelos base. La innovacion tecnica destacable es la conversion a Core ML y la verificacion por sha256 de cada paquete, que garantiza que la instalacion coincide exactamente con la generada por la receta del catalogo.

## Capacidades

- Eliminacion de objetos en imagenes mediante inpainting condicionado por mascara (SD 1.5, SD 2.1, SDXL, FLUX.2 Klein).
- Inpainting generico: relleno de regiones enmascaradas con contenido coherente con el contexto.
- Eliminacion de objetos especializada: variantes con LoRA OSOR y LoRA object-remove de fal fusionados para mejorar la calidad de la eliminacion.
- Generacion rapida de eliminaciones: SDXL RORem con destilacion LCM a 4 pasos.
- Restauracion de caras: GFPGAN v1.4 como control "Restore faces" del redimensionado por IA.
- Superresolucion x4: Real-ESRGAN x4plus anime 6B para ilustracion y CGI, y BSRGAN x4 para fotografia de baja resolucion.
- Ejecucion on-device en Apple silicon mediante Core ML (sin depender de servicios en la nube).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: no es un modelo de lenguaje.

## Casos de uso

- Eliminacion de objetos en fotografia de producto: el usuario enmascara un objeto no deseado y el artefacto sdxl-remove o flux2-klein-remove rellena la region con el fondo coherente, aprovechando el LoRA de eliminacion fusionado para obtener resultados limpios sin pasos adicionales.
- Limpieza de imagenes para catalogos de e-commerce: procesado por lotes en un Mac con Apple silicon usando sd15-inpaint o sd21-inpaint, que son los artefactos mas ligeros de la familia SD y adecuados para volumen alto.
- Edicion rapida interactiva: sdxl-rorem, con destilacion LCM a 4 pasos, reduce el numero de pasos de inferencia y permite una experiencia casi en tiempo real en la app de escritorio.
- Restauracion de retratos antiguos o danados: combinacion de GFPGAN v1.4 (restauracion de caras) con BSRGAN x4 (fotografia de baja resolucion) dentro del flujo de redimensionado por IA.
- Escalado de ilustracion y arte digital: Real-ESRGAN x4plus anime 6B para aumentar la resolucion de imagenes de estilo anime o CGI sin perder detalle.
- Flujos de trabajo con FLUX.2 Klein 4B: el artefacto flux2-klein-inpaint permite inpainting de mayor calidad en un modelo de 4B bajo licencia Apache-2.0, adecuado para integraciones comerciales que requieran esa licencia.
- Despliegue offline y privado: todos los artefactos se ejecutan en local via Core ML, lo que permite procesar imagenes sensibles sin enviarlas a servidores externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. Al ser Core ML, el consumo se reparte entre memoria unificada de la GPU y la CPU del sistema Apple silicon; el repositorio no publica cifras por artefacto.
- GPU recomendadas: Apple silicon (familia M1, M2, M3, M4 y variantes Pro, Max y Ultra) como plataforma objetivo; no se documentan requisitos de GPU NVIDIA.
- Cabe en GPU consumer: si, en equipos Apple silicon con memoria unificada suficiente; el tamano del repositorio completo es de 40 GB, aunque cada zip se instala por separado.
- Opciones de despliegue: Core ML a traves de la aplicacion De-Objectify; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a modelos de imagen Core ML).
- Latencia y throughput: no disponibles. La unica indicacion de rendimiento es la destilacion LCM a 4 pasos de sdxl-rorem, que reduce el coste de inferencia frente a los pasos habituales de SDXL.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|
| De-Objectify pre-built models (este repo) | Variable (FLUX.2 Klein 4B; resto no disponible) | Coleccion de artefactos Core ML para inpainting y superresolucion | Mixta (RAIL-M, RAIL++-M, Apache-2.0, BSD-3-Clause) | Hugging Face, 40 GB, 0 descargas |
| stable-diffusion-inpainting (SD 1.5) | No disponible | Modelo base de inpainting | CreativeML Open RAIL-M | Hugging Face |
| diffusers/stable-diffusion-xl-1.0-inpainting-0.1 | No disponible | Modelo base de inpainting SDXL | CreativeML Open RAIL++-M | Hugging Face |
| black-forest-labs/FLUX.2-klein-4B | 4B | Modelo base de difusion | Apache-2.0 | Hugging Face |

La comparativa directa con alternativas de la misma categoria no esta disponible: este repositorio no es un modelo entrenado, sino un empaquetado de modelos base ya existentes en formato Core ML. Su valor diferencial frente a los modelos base es la conversion lista para usar y la verificacion por sha256, no el rendimiento del modelo en si.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona y no soporta tool calling ni agentes; cualquier evaluacion como LLM carece de sentido.
- Licencias mixtas: cada artefacto hereda la licencia de su modelo base (RAIL-M, RAIL++-M, Apache-2.0 o BSD-3-Clause). El uso comercial debe revisarse artefacto por artefacto en LICENSES.md; las licencias RAIL incluyen restricciones de uso.
- Dependencia de plataforma: los pesos estan en formato Core ML y estan pensados para Apple silicon; no son directamente utilizables en CUDA ni en otros stacks sin reconversion.
- Riesgo de artefactos visuales: como todo modelo de inpainting, puede generar contenido incoherente, texturas repetidas o bordes visibles en regiones grandes o complejas.
- Sesgos: no se documentan sesgos especificos, pero los modelos base de difusion pueden reproducir sesgos de sus datasets de entrenamiento.
- Sin datos de rendimiento: no hay benchmarks publicados ni cifras de latencia o throughput, lo que dificulta comparar su calidad frente a alternativas.
- Repositorio sin adopcion: 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en produccion por parte de la comunidad.
- El enlace al repositorio GitHub de la aplicacion aparece como "https://github.com" sin ruta concreta en la model card, lo que impide verificar la documentacion de la app.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/visualseed/deobjectify-models
- Licencias del repositorio: https://huggingface.co/visualseed/deobjectify-models/blob/main/LICENSES.md
- Modelo base SD 1.5 inpainting: https://huggingface.co/stable-diffusion-v1-5/stable-diffusion-inpainting
- Modelo base SD 2.1 inpainting: https://huggingface.co/sd2-community/stable-diffusion-2-inpainting
- Modelo base SDXL 1.0 inpainting 0.1: https://huggingface.co/diffusers/stable-diffusion-xl-1.0-inpainting-0.1
- LoRA OSOR (variante SDXL): https://huggingface.co/QinmingZhou/OSOR
- RORem merged: https://huggingface.co/visualseed/RORem-merged
- RORem original: https://huggingface.co/LetsThink/RORem
- FLUX.2 Klein 4B: https://huggingface.co/black-forest-labs/FLUX.2-klein-4B
- LoRA object-remove de fal: https://huggingface.co/fal/flux-2-klein-4B-object-remove-lora
- GFPGAN: https://github.com/TencentARC/GFPGAN
- Real-ESRGAN: https://github.com/xinntao/Real-ESRGAN
- BSRGAN: https://github.com/cszn/BSRGAN
