# nuvoid/radiance-z-image-turbo-iq8r

## Resumen

`nuvoid/radiance-z-image-turbo-iq8r` es una conversion cuantizada del modelo de generacion de imagenes **Tongyi-MAI/Z-Image-Turbo** (Apache-2.0), empaquetada en el contenedor propietario RAD2 para el motor de inferencia Radiance. El modelo original es un text-to-image destilado de 8 pasos, y esta variante aplica cuantizacion IQ8R (round-to-nearest con busqueda de escala, sin datos de calibracion) sobre el encoder de texto (Qwen3-4B) y los bloques del DiT.

El artefacto ocupa 10,02 GiB (10.758.984.192 bytes) y contiene 838 tensores, de los cuales 697 estan cuantizados a int8 rotado (dominio Hadamard de 128 vias, `transform=fwht128`) y 141 permanecen en bf16 o f32. El error de cuantizacion maximo reportado es 7,343e-03. La relevancia practica es la reduccion de huella de memoria para servir generacion de imagenes 1024x1024 en 8 pasos de Euler sin guidance, con soporte de tensor parallelism (`tp: 1` o `tp: 2`) y carga de LoRAs en runtime.

Es un artefacto muy reciente (creado el 16 de diciembre de 2026) con 0 descargas y 0 likes, y el propio autor advierte de que no se ha probado en carga sobre un fleet antes de su publicacion. Debe tratarse como material experimental hasta validacion propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (diffusion transformer) con encoder de texto Qwen3-4B; arquitectura declarada `zimage` en el contenedor RAD2 |
| Parametros totales | no disponible (el repo pesa 10,8 GB; el archivo `.rad` 10,02 GiB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ8R: int8 rotado (`transform=fwht128`), escala u8 por bloque `[1 x 256]` de K bajo escala bf16 por fila; `i8a8h` con activaciones int8 bajo la misma rotacion; `group=128` en las salidas de atencion del DiT |
| Idiomas soportados | no disponible (el prompt se procesa con Qwen3-4B, pero no se declara lista de idiomas) |
| Licencia | Apache-2.0 (heredada de Tongyi-MAI/Z-Image-Turbo) |
| Formato de pesos | `.rad` (contenedor RAD2, propietario de Radiance); no se distribuyen safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo subyacente es un text-to-image basado en un diffusion transformer (DiT) con un encoder de texto Qwen3-4B. La variante Turbo es un modelo destilado que genera en 8 pasos Euler sin classifier-free guidance, usando un schedule `linspace(1, 1/8, 8)` desplazado por 3 (el mismo que emplea diffusers), a 1024x1024 por defecto. El modelo base Z-Image se convierte con el mismo procedimiento pero toma pasos y guidance de la peticion.

La conversion a IQ8R aplica cuantizacion round-to-nearest con busqueda de escala y sin datos de calibracion (RTN). Cada capa lineal del language model del encoder de texto y de los bloques del DiT (incluidos los refinadores de caption y de ruido) pasa a int8 rotado: codigos -127..127 en el dominio Hadamard de 128 vias, con escala u8 por cada `[1 x 256]` de K bajo una escala bf16 por fila. Las salidas de atencion del DiT conservan una escala bf16 por cada 128 (`group=128`) porque sus 3840 columnas se reparten como 1920 por rango en dos tarjetas, y los bloques de 128 tilean mientras que los de 256 no. Permanecen en bf16 los tensores que se leen una vez por pasada o menos: tabla de embeddings, embedders de caption e imagen, pad tokens, MLP de timestep, modulaciones, capa de salida y VAE; las q/k norms quedan en f32. La ultima capa y la norm final del language model, que el DiT no lee, no se incluyen. No se dispone de datos sobre el dataset de entrenamiento original, el numero de tokens ni si hubo RLHF o DPO.

## Capacidades

- Generacion de imagenes text-to-image a 1024x1024 por defecto, en 8 pasos Euler sin guidance.
- Inferencia con schedule de ruido fijo (`linspace(1, 1/8, 8)` desplazado por 3) en la variante Turbo.
- Carga de LoRAs en runtime en el layout de ComfyUI o de diffusers, con `max-lora-rank: 128` para archivos de rango 128.
- Servido mediante API HTTP en `POST /v1/images/generations`, con respuesta en `b64_json`.
- Soporte de tensor parallelism con `tp: 1` o `tp: 2` (reparto de las 3840 columnas de atencion en dos rangos de 1920).
- Gestion de ciclo de vida en el fleet de Radiance mediante `priority` y `ttl`.
- No se declaran capacidades de tool calling, agentes, vision de entrada, audio ni modo de razonamiento.

## Casos de uso

- Generacion de ilustraciones y assets para web: el modelo produce imagenes 1024x1024 en 8 pasos, lo que permite generar variantes de un mismo prompt en segundos y servir un endpoint interno de assets sin depender de APIs externas.
- Prototipado de conceptos de diseno: con un endpoint `POST /v1/images/generations` y respuesta en base64, se puede integrar en un panel interno donde el disenador itera prompts y guarda las salidas directamente como PNG.
- Personalizacion de estilo con LoRAs: la carga en runtime de LoRAs en layout ComfyUI o diffusers (hasta rango 128) permite cambiar el estilo visual sin reiniciar el servicio ni recargar el modelo base.
- Generacion de imagenes en pipelines de datos sinteticos: al ser un modelo destilado de 8 pasos, el coste por imagen es bajo y resulta viable generar lotes grandes de imagenes etiquetadas para entrenar o evaluar otros modelos.
- Despliegue en infraestructura con dos GPU: el soporte de `tp: 2` reparte el DiT en dos tarjetas, lo que permite servir el modelo en nodos con dos aceleradores de memoria media en lugar de exigir una GPU de gran memoria.
- Servicio multi-modelo en un fleet Radiance: la configuracion por `fleet.yaml` con `priority` y `ttl` permite convivir con otros modelos en el mismo nodo y descargar el modelo tras 10 minutos de inactividad.
- Evaluacion comparativa de cuantizacion: al publicarse el error maximo de cuantizacion (7,343e-03) y la receta exacta, sirve como referencia para medir la perdida de calidad de IQ8R frente al checkpoint original en bf16.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El unico dato cuantitativo de calidad es el error de cuantizacion maximo reportado por el autor: 7,343e-03 (informe top-20). No hay FID, CLIP score ni comparativas numericas frente al modelo original.

## Requisitos de hardware

- VRAM estimada: el archivo `.rad` ocupa 10,02 GiB; con `tp: 1` hay que sumar activaciones del DiT y del encoder de texto Qwen3-4B a 1024x1024, por lo que se necesita una GPU con al menos 16 GB y, en la practica, 24 GB para margen. Con `tp: 2` el reparto es de 1920 columnas por rango en las salidas de atencion, lo que reduce la memoria por tarjeta.
- GPU recomendadas: no hay datos de rendimiento publicados; por memoria, encajan tarjetas de 24 GB o mas (RTX 4090, L40S, A10G de 24 GB) y, para `tp: 2`, pares de tarjetas de 16-24 GB. No se especifican A100 ni H100.
- Cabe en consumer GPU: si, en tarjetas de 24 GB como la RTX 4090 con `tp: 1`, segun el tamano del contenedor; no hay confirmacion del autor.
- Opciones de despliegue: exclusivamente el motor Radiance 2.10.0 o posterior, mediante `rad-convert` para la conversion y el servidor HTTP en el puerto 8084. No hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI, y no se distribuyen pesos en safetensors ni GGUF.
- Latencia y throughput: no disponibles. El modelo Turbo usa 8 pasos Euler, lo que reduce el numero de evaluaciones del DiT frente a un modelo no destilado, pero no se publican tiempos medidos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nuvoid/radiance-z-image-turbo-iq8r | no disponible (10,02 GiB en int8) | no disponible | sin benchmarks; error de cuantizacion max. 7,343e-03 | Apache-2.0 | solo formato `.rad` para Radiance |
| Tongyi-MAI/Z-Image-Turbo | no disponible | no disponible | sin datos en la informacion disponible | Apache-2.0 | Hugging Face, checkpoint original |
| Z-Image (base) | no disponible | no disponible | sin datos en la informacion disponible | Apache-2.0 | Hugging Face; convertible con la misma receta |

No se dispone de datos de benchmarks ni de especificaciones de parametros de los modelos comparables en la informacion proporcionada, por lo que la comparativa se limita a licencia, formato y disponibilidad.

## Limitaciones y advertencias

- El autor indica explicitamente que el artefacto no se ha probado en carga sobre un fleet en el momento de la publicacion; hay que verificar antes de usarlo en produccion.
- El formato `.rad` es propietario de Radiance y solo se sirve con Radiance 2.10.0 o posterior; no es portable a otros motores de inferencia.
- La cuantizacion IQ8R es RTN sin datos de calibracion, con un error maximo de 7,343e-03; no hay evaluacion publicada de la degradacion perceptual frente al checkpoint en bf16.
- La ultima capa y la norm final del language model del encoder de texto no se incluyen en el contenedor, lo que impide reutilizar el encoder para tareas de lenguaje.
- No se declara lista de idiomas soportados; el comportamiento multilingue del encoder Qwen3-4B no esta verificado en este artefacto.
- Riesgo de alucinacion visual y de sesgos: no hay informacion sobre sesgos del modelo original ni sobre su comportamiento con prompts sensibles.
- La licencia Apache-2.0 permite uso comercial, pero se hereda del modelo original y debe conservarse la atribucion a Tongyi MAI.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de comunidad ni de validacion independiente.
- El schedule de 8 pasos sin guidance esta fijado en la variante Turbo; cambiar pasos o guidance requiere usar el modelo base Z-Image.

## Enlaces

- Hugging Face: https://huggingface.co/nuvoid/radiance-z-image-turbo-iq8r
- Modelo original: https://huggingface.co/Tongyi-MAI/Z-Image-Turbo
- Repositorio del motor Radiance: `stilldeadcode/radiance` (version 2.10.0, referenciada en la model card)
- Receta de conversion: `z-image-turbo-iq8r.recipe`, incluida en el propio repositorio de Hugging Face
- Checksum: `z-image-turbo-iq8r.rad.sha256`, incluido en el repositorio (sha256 `f29df62e6284cebf3d09c60b2241fca10bb7b50256d02d19dc14521d6034471d`)
