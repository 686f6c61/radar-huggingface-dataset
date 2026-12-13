# neonforestmist/Clover-Image-Tiny

## Resumen

Clover Image Tiny es un modelo de difusion texto-a-imagen de la clase SD 1.4, desarrollado por el usuario neonforestmist y publicado en Hugging Face. Su propuesta principal es ofrecer generacion de imagenes de 512 × 512 pixeles con un denoiser de solo 323,4 millones de parametros, lo que lo situa en la categoria de modelos ultracompactos para inferencia local, en el borde (edge) y en dispositivos moviles. Se distribuye como pipeline de Diffusers y cuenta ademas con una version separada en Core ML para iPhone y Apple Silicon.

El modelo se construye mediante destilacion de conocimiento a partir de nota-ai/bk-sdm-tiny-2m, un checkpoint base de la familia SD Tiny, y se presenta como alternativa ligera a los pipelines Stable Diffusion convencionales, que rondan los 860 millones de parametros solo en el UNet. El paquete completo en Diffusers ocupa aproximadamente 1,67 GB e incluye text encoder, VAE y safety checker, de modo que el recuento de 323,4 millones corresponde exclusivamente al denoiser y no al pipeline completo.

La relevancia actual del modelo radica en su enfoque hacia la generacion de imagenes totalmente offline en hardware modesto: aplicaciones de escritorio, moviles y entornos sin GPU dedicada. Incorpora soporte de estilos mediante LoRA y dispone de un checkpoint independiente de inpainting de clase SD 1.5, ademas de una demo alojada y un repositorio de codigo abierto para iOS y para entrenamiento de LoRA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion model (latent diffusion, clase Stable Diffusion 1.4), pipeline `StableDiffusionPipeline` de Diffusers |
| Parametros totales | 323.384.964 (denoiser); el pipeline completo incluye text encoder, VAE y safety checker |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo texto-a-imagen; no aplica ventana de contexto de texto) |
| Tipos de cuantizacion | no disponible (el autor no documenta cuantizaciones explicitas; se distribuye en safetensors y en formato Core ML) |
| Idiomas soportados | no disponible (prompts en ingles en los ejemplos publicados) |
| Licencia | creativeml-openrail-m |
| Formato de pesos | safetensors (Diffusers); release separada en Core ML |
| Resolucion de salida | 512 × 512 |
| Modelo base | nota-ai/bk-sdm-tiny-2m |
| Tamano del repositorio | 1,7 GB (paquete Diffusers ~1,67 GB) |
| Descargas / likes | 96 / 12 |
| Fecha de creacion | 2026-07-14 |
| Ultima actualizacion | 2026-12-12 |

## Arquitectura y entrenamiento

Clover Image Tiny sigue la arquitectura de difusion latente propia de la familia Stable Diffusion 1.x: un autoencoder variational (VAE) que comprime las imagenes a un espacio latente, un text encoder que proyecta las instrucciones textuales y un denoiser tipo UNet que predice el ruido en cada paso de muestreo. La innovacion principal es la escala del denoiser, reducido a 323,4 millones de parametros frente a los aproximadamente 860 millones del UNet de SD 1.4/1.5, lo que permite ejecutar el pipeline completo en memoria muy limitada.

El entrenamiento se basa en destilacion de conocimiento desde nota-ai/bk-sdm-tiny-2m, un checkpoint de la familia SD Tiny. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron fases de RLHF o DPO (tecnicas, por otra parte, poco habituales en modelos de difusion texto-a-imagen). Tampoco se documentan innovaciones como decodificacion especulativa o atencion lineal. El autor publica un repositorio especifico para entrenamiento de LoRA (clover-image-tiny-lora-trainer), lo que sugiere un flujo de trabajo orientado a la personalizacion de estilos sobre el modelo base.

## Capacidades

- Generacion de imagenes texto-a-imagen a 512 × 512 pixeles, con calidad declarada de clase SD 1.4.
- Soporte de estilos mediante adaptadores LoRA, con un entrenador dedicado publicado por el autor.
- Inpainting mediante un checkpoint separado (Clover Inpaint HQ, clase SD 1.5): imagen + mascara + texto para editar regiones concretas.
- Inferencia local y offline una vez descargados el modelo y las dependencias.
- Ejecucion en Apple Silicon y en iPhone mediante la release de Core ML.
- Ejecucion en el borde (edge) y en moviles gracias al reducido tamano del denoiser.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision de entrada, audio ni modo de pensamiento; no es un modelo de lenguaje.

## Casos de uso

- Generacion de imagenes offline en aplicaciones de escritorio: el pipeline completo cabe en ~1,67 GB y puede ejecutarse sin conexion, lo que resulta adecuado para herramientas creativas que deben funcionar en entornos sin red.
- Generacion de imagenes en iPhone: la release de Core ML y el repositorio iOS permiten integrar la generacion de imagenes directamente en una app movil, con el denoiser de 323,4 M como principal ventaja de memoria.
- Prototipado rapido de conceptos visuales: con salidas de 512 × 512 y tiempos de muestreo reducidos por el menor coste por paso, sirve para iterar sobre ideas antes de pasar a modelos mayores.
- Personalizacion de estilos con LoRA: el entrenador publicado permite crear adaptadores de estilo o de concepto sobre el modelo base y combinarlos en el pipeline de Diffusers.
- Edicion de imagenes por regiones: el checkpoint de inpainting permite eliminar objetos, sustituir elementos o anadir detalles (por ejemplo, gafas de sol a un gato, segun el ejemplo publicado) manteniendo el resto de la imagen.
- Educacion e investigacion en difusion: al ser un modelo compacto de clase SD 1.4, es util para estudiar el funcionamiento de pipelines de difusion latente en hardware asequible y para experimentos de destilacion.
- Generacion de recursos para juegos o interfaces: iconos, fondos y elementos graficos simples generados localmente en un portatil sin GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye una seccion de evaluacion y una galeria de ejemplos con prompts, pero no se proporcionan metricas numericas como FID, CLIP score, MMLU, HumanEval o GSM8K (estas ultimas no aplican a un modelo texto-a-imagen).

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. El paquete Diffusers ocupa ~1,67 GB en disco, por lo que la inferencia en fp32 puede requerir del orden de 2 a 3 GB de memoria, y menos en fp16; el autor no publica cifras oficiales.
- GPU recomendadas: no disponible. Por su tamano, deberia ejecutarse en GPU de consumo como RTX 3060, RTX 4060 o superiores, y en Apple Silicon mediante MPS o Core ML; el autor no confirma modelos concretos.
- Compatibilidad con GPU de consumo: si, segun el diseno del modelo (clase SD 1.4 compacta, orientado a inferencia local y en el borde).
- Opciones de despliegue: Diffusers (`StableDiffusionPipeline`), Core ML (release separada para iPhone y Apple Silicon). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de difusion de este tipo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros (denoiser) | Resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|
| Clover Image Tiny | 323,4 M | 512 × 512 | creativeml-openrail-m | Diffusers + Core ML |
| Stable Diffusion 1.4 / 1.5 | ~860 M (UNet) | 512 × 512 | creativeml-openrail-m | Diffusers, amplio ecosistema |
| nota-ai/bk-sdm-tiny-2m (base) | no disponible en la informacion | no disponible | no disponible en la informacion | Diffusers |

La comparativa con otros modelos ultracompactos de la familia SD Tiny no puede completarse con los datos proporcionados; no se dispone de cifras de rendimiento comparables entre estos modelos.

## Limitaciones y advertencias

- Calidad de clase SD 1.4: la fidelidad de los prompts y el detalle fino son inferiores a los de modelos mas grandes y recientes; la resolucion esta limitada a 512 × 512.
- Riesgo de alucinacion visual: como todo modelo de difusion, puede generar elementos incoherentes, anatomia incorrecta o texto ilegible en las imagenes.
- Sesgos: no se documenta ninguna evaluacion de sesgos; al derivar de un checkpoint base de SD, es probable que herede sesgos de representacion del dataset original.
- Idiomas: no se especifican idiomas soportados; los ejemplos publicados estan en ingles, y el rendimiento con prompts en castellano no esta documentado.
- Licencia CreativeML OpenRAIL-M: permite uso comercial con restricciones de uso (no se puede emplear para fines prohibidos por la licencia); conviene revisar los terminos completos antes de un despliegue en produccion.
- `inference: false` en los metadatos: el autor marca el modelo como no servible mediante la inferencia alojada de Hugging Face, por lo que la demo funciona de forma remota y la ejecucion local requiere descargar el modelo y configurar el entorno.
- El recuento de 323,4 M parametros corresponde solo al denoiser; el consumo real de memoria debe calcularse sobre el pipeline completo (text encoder, VAE y safety checker incluidos).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/neonforestmist/Clover-Image-Tiny
- Checkpoint de inpainting: https://huggingface.co/neonforestmist/Clover-Image-Tiny-Inpaint
- Demo alojada: https://huggingface.co/spaces/neonforestmist/Clover-Image-Tiny-Demo
- App iOS / Core ML: https://github.com/neonforestmist/Clover-Image-Tiny-iOS
- Entrenador de LoRA: https://github.com/neonforestmist/clover-image-tiny-lora-trainer
- Codigo fuente: https://github.com/neonforestmist/Clover-Image-Tiny
- Comprobaciones de calidad (CI): https://github.com/neonforestmist/Clover-Image-Tiny/actions/workflows/quality.yml
- Licencia del modelo: https://huggingface.co/neonforestmist/Clover-Image-Tiny/blob/main/LICENSE
- Documentacion detallada: https://huggingface.co/neonforestmist/Clover-Image-Tiny/blob/main/docs/MODEL_DETAILS.md
- Modelo base: https://huggingface.co/nota-ai/bk-sdm-tiny-2m
