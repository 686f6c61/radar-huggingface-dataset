# socialtrait/flux-3-image-klein-infendpoint

## Resumen

FLUX.3 Image Klein es un modelo de generación de imágenes texto-a-imagen desarrollado por Black Forest Labs, sucesor de la familia FLUX.1. Este repositorio concreto, publicado por el usuario Socialtrait, no es el modelo original, sino un checkpoint de despliegue autocontenido que empaqueta los pesos del modelo base junto con el codigo de carga, un handler personalizado para Hugging Face Inference Endpoints y los artefactos de despliegue en Modal. El objetivo es facilitar el servicio de generación de imágenes sin depender de descargas externas en tiempo de ejecución.

El checkpoint incluye el transformador en dos formatos: los pesos originales en BF16 y una cuantización GGUF Q8_0 espejo del repositorio de Unsloth. Ademas, incorpora el text encoder (cuantizado a NF4 en tiempo de carga) y el VAE en FP32. El total de parámetros del transformador asciende a 5.548.681.984, y el repositorio ocupa 26,4 GB.

La relevancia de esta ficha radica en que documenta un caso práctico de despliegue reproducible de un modelo difusor de gran tamano en infraestructura de inferencia. El autor valida la generación de una imagen de 1024 x 1024 en una GPU NVIDIA A10 con un tiempo de generación de 15,47 segundos y un pico de memoria de 12,57 GiB, lo que ofrece datos concretos de viabilidad en hardware de gama media profesional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion texto-a-imagen (familia FLUX.3), transformador con text encoder y VAE |
| Parametros totales | 5.548.681.984 (transformador) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q8_0 (transformador), NF4 (text encoder en carga), BF16 (pesos originales), FP32 (VAE) |
| Idiomas soportados | no disponible |
| Licencia | flux-kommunity-license (otra, con terminos especificos de Black Forest Labs) |
| Formato de pesos | safetensors, GGUF |
| Tamano del repositorio | 26,4 GB |
| Pipeline | text-to-image |
| Libreria | diffusers |
| Resolucion por defecto | 1024 x 1024 |
| Pasos de inferencia por defecto | 16 |
| Semilla por defecto | 42 |

## Arquitectura y entrenamiento

El modelo base es FLUX.3 Image Klein, un modelo de difusion para generacion de imagenes de la familia FLUX desarrollada por Black Forest Labs. La arquitectura combina un transformador de difusion (con 5.548 millones de parametros), un text encoder y un VAE. El checkpoint de Socialtrait conserva los pesos originales en BF16 del transformador y del VAE, mientras que el text encoder se cuantiza a NF4 en el momento de la carga para reducir el consumo de memoria.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO, ya que la model card de este repositorio de despliegue no detalla el proceso de entrenamiento del modelo base. La innovacion destacable de este empaquetado es la integracion de un handler personalizado que resuelve todos los pesos desde el propio directorio del checkpoint, sin descargas secundarias, y la inclusion de un manifiesto con hashes SHA-256 para verificar la integridad de cada archivo de pesos. El loader suministrado desactiva el prompt upsampler opcional (no incluido) y no emplea offloading a CPU por defecto.

## Capacidades

- Generacion de imagenes texto-a-imagen a resolucion de 1024 x 1024 con 16 pasos de inferencia por defecto.
- Carga autocontenida: todos los pesos, tokenizadores, procesadores y configuraciones estan en el repositorio, sin dependencia de descargas externas.
- Doble modo de precision: GGUF Q8_0 por defecto (menor memoria) y BF16 explicito para GPUs con memoria suficiente.
- Verificacion de integridad offline mediante `verify_checkpoint.py`, con comprobacion de checksums SHA-256.
- Despliegue en Hugging Face Inference Endpoints mediante custom handler (`EndpointHandler`).
- Despliegue en Modal mediante `modal_app.py`, con API HTTP y secreto `FLUX_API_TOKEN`.
- API HTTP que devuelve una imagen JPEG en base64 en el campo `image` y metadatos de generacion en `metadata`.
- No se documentan capacidades de vision de entrada, audio, tool calling ni razonamiento multi-paso, al tratarse de un modelo de generacion de imagenes.

## Casos de uso

- Servicio de generacion de imagenes bajo demanda: el checkpoint se despliega como endpoint HTTP con un handler personalizado que carga los pesos montados directamente, adecuado para APIs de creacion de imagenes sin dependencias externas.
- Prototipado rapido en GPU de gama media: con la configuracion Q8_0 por defecto y un pico de 12,57 GiB en A10, permite validar flujos de generacion en hardware asequible antes de escalar.
- Generacion de imagenes reproducibles en CI: la semilla fija (42), los 16 pasos y los checksums verificables permiten integrar pruebas de regresion visuales deterministas en pipelines de integracion continua.
- Despliegue serverless con Modal: el `modal_app.py` permite publicar una API HTTP con autenticacion por token, util para entornos de demostracion o productos internos.
- Verificacion de integridad en produccion: `verify_checkpoint.py` permite comprobar offline que los pesos no han sido alterados antes de cargarlos, relevante en entornos con requisitos de auditoria.
- Generacion de imagenes fotograficas y retratos: la model card incluye un ejemplo de prompt ("A photographic portrait"), orientado a casos de creacion de contenido visual.
- Investigacion sobre cuantizacion de difusores: la combinacion de GGUF Q8_0 para el transformador y NF4 para el text encoder sirve como referencia para estudiar el impacto de la cuantizacion en la calidad de imagen.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta una prueba de humo (smoke test) de validacion, no un benchmark de rendimiento:

| Metrica | Valor |
|---|---|
| GPU de validacion | NVIDIA A10 |
| Resolucion generada | 1024 x 1024 |
| Tiempo de generacion (1 imagen) | 15,47 segundos |
| Pico de memoria GPU asignada | 12,57 GiB |
| Configuracion | Q8_0, 16 pasos, semilla 42, sin offloading |
| Pruebas de regresion en CPU | 29 superadas |
| Fecha de validacion | 6 de noviembre de 2026 |

## Requisitos de hardware

- VRAM estimada: aproximadamente 12,57 GiB en configuracion Q8_0 con 1024 x 1024 y 16 pasos (dato medido en A10). El modo BF16 requiere mas memoria, no cuantificada en la informacion disponible.
- GPU recomendadas: NVIDIA A10 como configuracion de referencia validada. Se requieren GPUs con capacidad CUDA y soporte BF16.
- GPU de consumo: no se confirma compatibilidad con GPUs de consumo; el pico de 12,57 GiB sugiere que tarjetas con 16 GB o mas (por ejemplo, RTX 4080/4090) podrian ser viables, pero no esta validado en la informacion proporcionada.
- Opciones de despliegue: Hugging Face Inference Endpoints con custom handler, Modal (`modal_app.py`), y carga local mediante `diffusers` con el loader `flux3_engine.py`.
- Latencia: 15,47 segundos por imagen en A10 (smoke test, no benchmark de throughput).
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|
| FLUX.3 Image Klein (este checkpoint) | 5.548.681.984 | 1024 x 1024, 16 pasos | flux-kommunity-license | Hugging Face, GGUF via Unsloth |
| FLUX.1 (familia previa de Black Forest Labs) | no disponible en la informacion | no disponible | no disponible | no disponible |
| Otros modelos texto-a-imagen | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones de modelos alternativos en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- Este repositorio no es un producto oficial de Black Forest Labs; esta mantenido por Socialtrait y no cuenta con el aval del desarrollador original.
- La licencia flux-kommunity-license impone terminos especificos de Black Forest Labs; es responsabilidad del usuario revisar `LICENSE.md` y `NOTICE.md` antes de cualquier uso comercial.
- La licencia del text encoder se conserva por separado en `text_encoder/LICENSE` y debe respetarse de forma independiente.
- El prompt upsampler opcional no esta incluido y esta desactivado en el loader suministrado, lo que puede afectar a la calidad de ciertos prompts complejos.
- No se documentan sesgos conocidos, riesgos de alucinacion visual ni limitaciones de idioma, ya que la model card no los detalla.
- El unico dato de rendimiento es una prueba de humo en A10; no hay benchmarks de calidad de imagen ni de throughput en produccion.
- El repositorio tiene un volumen de descargas muy bajo (108) y cero likes, lo que sugiere escasa validacion por parte de la comunidad.
- El codigo del handler y del loader ha sido modificado por Socialtrait; conviene auditar `handler.py`, `flux3_engine.py` y `model_config.py` antes de desplegar en produccion.
- El despliegue en Modal requiere instalar dependencias de Python y CUDA por separado; el checkpoint no es una imagen de contenedor ni de sistema operativo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/socialtrait/flux-3-image-klein-infendpoint
- Modelo base: https://huggingface.co/black-forest-labs/flux-3-image-klein
- GGUF de Unsloth: https://huggingface.co/unsloth/flux-3-image-klein-GGUF
- Licencia: LICENSE.md (incluido en el repositorio)
- Aviso legal: NOTICE.md (incluido en el repositorio)
- Model card original: README.upstream.md (incluido en el repositorio)
- Resultados de validacion: validation_results.json (incluido en el repositorio)
- Guia de despliegue: DEPLOYMENT.txt (incluido en el repositorio)
