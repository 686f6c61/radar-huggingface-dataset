# reverie-studio/FLUX.2-small-decoder

## Resumen

FLUX.2-small-decoder es un componente de decodificacion (VAE/decoder) perteneciente a la familia FLUX.2 de Black Forest Labs, distribuido en este repositorio como espejo no oficial por reverie-studio. El modelo original forma parte de la arquitectura de difusion FLUX.2, donde este decoder se encarga de transformar las representaciones latentes generadas por el modelo de difusion en imagenes en el espacio de pixeles. Con 62.373.347 parametros, es un componente relativamente ligero dentro del pipeline completo.

Este repositorio concreto no introduce modificaciones: se trata de una copia byte a byte de los ficheros del modelo original, alojada para que el servicio Mirage de Reverie descargue todos sus modelos desde un unico punto. Los pesos se distribuyen en formato safetensors y son compatibles con la libreria diffusers. La licencia es Apache 2.0, heredada del modelo original.

Es relevante para desarrolladores que trabajen con pipelines de generacion de imagenes FLUX.2 y necesiten un decoder compatible con diffusers, o para quienes quieran verificar la integridad de los pesos mediante los checksums SHA256 incluidos. No es un modelo de lenguaje ni un modelo de difusion completo: es una pieza del pipeline.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder de difusion (componente VAE/decoder de FLUX.2); arquitectura interna detallada no disponible |
| Parametros totales | 62.373.347 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica, no es modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`full_encoder_small_decoder.safetensors`, `diffusion_pytorch_model.safetensors`) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del decoder mas alla de su pertenencia al pipeline FLUX.2 y su compatibilidad con diffusers. Se distribuyen dos ficheros safetensors: uno correspondiente al encoder/decoder completo (`full_encoder_small_decoder.safetensors`) y otro con los pesos del modelo de difusion en formato PyTorch (`diffusion_pytorch_model.safetensors`). No se proporcionan datos sobre el numero de tokens de entrenamiento, composicion del dataset, ni tecnicas de alineacion como RLHF o DPO.

Este repositorio es un espejo sin cambios respecto al original de Black Forest Labs. No hay innovaciones tecnicas adicionales atribuibles a reverie-studio; cualquier detalle arquitectonico debe consultarse en la model card original, conservada como `ORIGINAL_README.md` dentro del repositorio.

## Capacidades

- Decodificacion de representaciones latentes a imagenes en el pipeline FLUX.2.
- Compatibilidad con la libreria diffusers para integracion en pipelines de generacion de imagenes.
- Verificacion de integridad mediante checksums SHA256 incluidos en el repositorio.
- No es un modelo de lenguaje: no genera texto, no soporta tool calling ni razonamiento multi-paso.
- No dispone de capacidades multilingues, vision por comprension ni audio.
- No dispone de modo thinking ni capacidades de agente.

## Casos de uso

- Generacion de imagenes con FLUX.2: el decoder se integra como componente final del pipeline de difusion para convertir los latentes en pixeles; es adecuado por su compatibilidad nativa con diffusers.
- Replicacion de pipelines en entornos aislados: al ser un espejo con checksums, permite desplegar el pipeline FLUX.2 descargando todos los componentes desde un unico origen controlado, util en infraestructuras con acceso restringido a Hugging Face.
- Verificacion de integridad de pesos: los ficheros `SHA256SUMS` permiten auditar que los pesos descargados coinciden byte a byte con los originales, util en pipelines de CI/CD que validan artefactos de modelos.
- Investigacion sobre decodificadores de difusion: al ser un componente aislado de 62M de parametros, sirve para estudiar el comportamiento del decoder de FLUX.2 de forma independiente al modelo de difusion.
- Desarrollo de servicios de inferencia gestionados: el servicio Mirage de Reverie lo utiliza como fuente unica de descarga; otros operadores pueden replicar este patron de espejo para sus propios servicios.
- Fine-tuning o experimentacion sobre el decoder: al estar bajo Apache 2.0 y en formato safetensors, es posible cargarlo con diffusers y experimentar con el componente de decodificacion sin depender del repositorio original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma especifica; con 62,3M de parametros, los pesos en precision completa (fp32) ocuparian aproximadamente 250 MB, y en fp16 unos 125 MB, aunque el pipeline FLUX.2 completo requiere mucha mas memoria.
- GPU recomendadas: no disponible; depende del pipeline FLUX.2 completo en el que se integre el decoder.
- Cabe en GPU de consumo: el decoder por si solo si, pero el pipeline completo de FLUX.2 requiere GPUs de gama alta o profesional.
- Opciones de despliegue: diffusers (libreria declarada); otras opciones como vLLM, llama.cpp, Ollama o TGI no aplican a este tipo de componente.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de modelos comparables en la informacion recibida.

## Limitaciones y advertencias

- Este repositorio es un espejo no oficial: no esta afiliado ni respaldado por Black Forest Labs, y cualquier problema debe contrastarse con el repositorio original.
- No es un modelo autonomo: requiere el resto de componentes del pipeline FLUX.2 para funcionar; no genera imagenes por si solo.
- La model card original se conserva como `ORIGINAL_README.md`; la informacion tecnica detallada debe consultarse alli.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar los terminos del modelo original por si hubiera condiciones adicionales no reflejadas en este espejo.
- Al ser una copia byte a byte, no incorpora mejoras ni correcciones respecto al original; los checksums permiten verificar que no ha habido manipulacion.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion (no aplica a un decoder) ni limitaciones de idioma.
- La fecha de creacion y actualizacion del repositorio (noviembre de 2026) y el bajo numero de descargas (215) sugieren un uso limitado; conviene validar la integridad antes de usarlo en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/reverie-studio/FLUX.2-small-decoder
- Modelo original: https://huggingface.co/black-forest-labs/FLUX.2-small-decoder
