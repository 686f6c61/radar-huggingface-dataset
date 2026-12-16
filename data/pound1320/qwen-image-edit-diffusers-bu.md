# Pound1320/Qwen-Image-Edit-Diffusers-BU

## Resumen

Qwen-Image-Edit-Diffusers-BU es un repositorio de conversión de pesos publicado por el usuario Pound1320 que reempaqueta los transformers de Qwen-Image-Edit-Rapid-AIO (obra original de Phr00t) en el formato esperado por la librería Diffusers. No se trata de un modelo entrenado desde cero, sino de una redistribución de pesos ya existentes: cada versión del modelo original se publica en su propia carpeta (`<version>/transformer`) con safetensors troceados de unos 5 GB y un `config.json` tomado del modelo base correspondiente.

El modelo subyacente es una variante de edición de imagen (pipeline `image-to-image`) derivada de Qwen/Qwen-Image-Edit-2509 y Qwen/Qwen-Image-Edit-2511, ambos bajo licencia Apache-2.0. La conversión facilita cargar cada versión directamente con `QwenImageTransformer2DModel.from_pretrained(..., subfolder=...)` y el pipeline `QwenImageEditPlusPipeline`, sin necesidad de manipular checkpoints monolíticos.

Es relevante para desarrolladores que ya trabajan con el ecosistema Diffusers y quieren integrar versiones concretas de Rapid-AIO en flujos de edición de imagen, aunque conviene tener en cuenta que el repositorio solo incluye el transformer: el text encoder, el tokenizer, el processor y el VAE deben cargarse desde el modelo base. Además, la mayoría de versiones están marcadas como NSFW.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion para edicion de imagen (`QwenImageTransformer2DModel`) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los tensores se copian sin recuantizar; el ejemplo de uso emplea `bfloat16`) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors troceados (~5 GB por shard) con archivo de indice y `config.json` |

## Arquitectura y entrenamiento

El repositorio no documenta el entrenamiento del modelo, ya que se limita a reempaquetar pesos ajenos. La arquitectura corresponde al transformer de Qwen-Image-Edit, cargado en Diffusers como `QwenImageTransformer2DModel` y utilizado dentro del pipeline `QwenImageEditPlusPipeline`. El proceso de conversión descrito por el autor consiste en descargar el `.safetensors` original de Phr00t, conservar los tensores del transformer sin recuantizar, trocearlos en ficheros de aproximadamente 5 GB con su índice y verificar que los nombres de tensor coinciden exactamente con los esperados por Diffusers antes de subir el resultado.

Las versiones `V.1` a `V.14.x` (incluidas `V.1-8step` y `V.9-Lite`) se construyen sobre Qwen/Qwen-Image-Edit-2509, mientras que `V.15` y posteriores (incluidas las carpetas con sufijo `-SFW`) se construyen sobre Qwen/Qwen-Image-2511. No se proporcionan datos sobre número de tokens de entrenamiento, composición del dataset ni técnicas de ajuste como RLHF o DPO.

## Capacidades

- Edicion de imagen a partir de una imagen de entrada (pipeline `image-to-image`).
- Carga selectiva por versión mediante `subfolder` en `from_pretrained`, lo que permite alternar entre releases sin descargar el repositorio completo.
- Compatibilidad nativa con la librería Diffusers y con el pipeline `QwenImageEditPlusPipeline`.
- Versiones etiquetadas como SFW (`V.15` y carpetas con sufijo `-SFW`) y versiones NSFW para el resto.
- No se documentan capacidades de generacion de texto, tool calling, agentes, vision multimodal ni modo de razonamiento, al tratarse de un modelo de difusion para edicion de imagen.

## Casos de uso

- Edicion de imagen en produccion con Diffusers: cargar una version concreta del transformer mediante `subfolder` y combinarla con el pipeline `QwenImageEditPlusPipeline` para aplicar transformaciones sobre imagenes de entrada dentro de un servicio ya basado en Diffusers.
- Experimentacion con distintas versiones de Rapid-AIO: el repositorio permite comparar releases (`V.1`, `V.9-Lite`, `V.15`, `V.16-SFW`, etc.) cambiando solo el parametro `subfolder`, lo que facilita evaluaciones A/B de calidad y velocidad.
- Flujos con requisitos de contenido: seleccionar las variantes `-SFW` o `V.15` cuando el producto final no puede incorporar material para adultos, y reservar las versiones NSFW a entornos controlados.
- Integracion en pipelines de generacion con requisitos de memoria: al trocear los pesos en shards de ~5 GB, es posible cargar el transformer en `bfloat16` en GPUs con VRAM limitada respecto a un checkpoint monolitico.
- Prototipado rapido de herramientas de edicion fotografica: usar el transformer convertido junto al text encoder, tokenizer y VAE del modelo base para construir demos locales sin depender de checkpoints propietarios.
- Investigacion sobre reempaquetado de modelos: el repositorio sirve como referencia de como adaptar checkpoints de difusion al layout de Diffusers verificando nombres de tensor y `config.json`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el ejemplo de uso carga el transformer en `bfloat16`, y el repositorio completo ocupa 796,8 GB, por lo que conviene descargar solo la carpeta de la version deseada.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: Diffusers (`QwenImageTransformer2DModel` + `QwenImageEditPlusPipeline`); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Base | Licencia | Disponibilidad |
|---|---|---|---|---|
| Pound1320/Qwen-Image-Edit-Diffusers-BU | Conversion a Diffusers del transformer | Qwen-Image-Edit-2509 / 2511 | Apache-2.0 | Hugging Face, 0 descargas |
| Phr00t/Qwen-Image-Edit-Rapid-AIO | Modelo original (checkpoint completo) | Qwen-Image-Edit-2509 / 2511 | Apache-2.0 (segun el repo de conversion) | Hugging Face |
| Qwen/Qwen-Image-Edit-2509 | Modelo base | - | Apache-2.0 | Hugging Face |
| Qwen/Qwen-Image-Edit-2511 | Modelo base | - | Apache-2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- La mayoria de versiones del repositorio estan marcadas como NSFW (todo excepto `V.15` y las carpetas con sufijo `-SFW`), por lo que no son aptas para productos dirigidos a menores ni para entornos sin control de contenido.
- El repositorio solo incluye el transformer y su `config.json`; sin el text encoder, tokenizer, processor y VAE del modelo base no es funcional.
- No es un modelo entrenado por el autor del repositorio: los pesos son obra de Phr00t y el reempaquetado no esta afiliado ni a Phr00t ni al equipo de Qwen.
- El tamano del repositorio (796,8 GB) hace inviable una descarga completa en la mayoria de entornos; es necesario descargar solo la subcarpeta de la version deseada.
- No hay informacion sobre sesgos, riesgo de alucinacion, idiomas soportados ni limites de contexto.
- La licencia Apache-2.0 aplica a los pesos base; conviene revisar las condiciones del repositorio original de Phr00t antes de un uso comercial.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no cuenta con validacion de la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Pound1320/Qwen-Image-Edit-Diffusers-BU
- Modelo original de Phr00t: https://huggingface.co/Phr00t/Qwen-Image-Edit-Rapid-AIO
- Modelo base Qwen-Image-Edit-2509: https://huggingface.co/Qwen/Qwen-Image-Edit-2509
- Modelo base Qwen-Image-Edit-2511: https://huggingface.co/Qwen/Qwen-Image-Edit-2511
