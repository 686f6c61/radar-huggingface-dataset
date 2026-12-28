# PotatoForge/qwen3.5-4b-int8-textonly

## Resumen

`PotatoForge/qwen3.5-4b-int8-textonly` es una version recortada y cuantizada a INT8 del modelo Qwen3.5-4B de Qwen, pensada exclusivamente como text encoder para MOSS-Image en ComfyUI. El autor, PotatoForge, elimina la torre de vision y la cabeza MTP del archivo cuantizado original de beycanai, conservando 828 tensores byte a byte identicos, y reduce el peso del fichero de 4,49 GiB a 3,93 GiB (4,22 GB).

Su relevancia es practica: ofrece la misma codificacion de prompt que el archivo original, pero con menos memoria, y funciona en GPUs de gama baja que no pueden cargar el encoder de 9B que MOSS-Image usa por defecto. No es un modelo de chat ni de generacion de texto: es un componente de un pipeline de generacion de imagenes y requiere un adaptador especifico (4B a 9B) para funcionar con MOSS-Image.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de Qwen3.5, version text-only (sin torre de vision ni cabeza MTP) |
| Parametros totales | 4B (según modelo base Qwen3.5-4B); no disponible el detalle tras recorte |
| Parametros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | No disponible en la model card |
| Tipos de cuantizacion | INT8 con esquema ConvRot (cuantizacion original de beycanai) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`qwen3.5_4b_int8_convrot_textonly.safetensors`, 3,93 GiB / 4,22 GB) |

## Arquitectura y entrenamiento

El modelo es un recorte del archivo `Qwen3.5-4B_int8_convrot.safetensors` publicado por beycanai, a su vez derivado de Qwen3.5-4B. PotatoForge elimina la torre de vision y la cabeza MTP (prediccion multi-token), componentes que no intervienen en la codificacion de prompts, y conserva los 828 tensores restantes sin modificar. La cuantizacion a INT8 sigue la tecnica ConvRot del archivo original; no se ha aplicado entrenamiento adicional ni una segunda cuantizacion.

No hay informacion en la model card sobre datos de entrenamiento, numero de tokens, composicion del dataset ni sobre etapas de RLHF o DPO. Tampoco se detalla la arquitectura interna del Qwen3.5-4B base mas alla de lo que indica el nombre y el hecho de ser un transformer con una torre de vision en la version completa.

## Capacidades

- Codificacion de prompts de texto para MOSS-Image: es la unica funcion pretendida del modelo.
- Salidas identicas bit a bit a las del archivo original de beycanai en la prueba realizada (20 prompts, 2.998 tokens).
- Sin entradas de imagen (torre de vision eliminada); ComfyUI muestra avisos de pesos faltantes que el autor califica de esperados.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas, tool calling o agentes; el modelo no esta pensado para chat.
- No se documentan capacidades multilingues especificas; la lista de idiomas figura como no disponible.
- No se documentan modos especiales como thinking o audio.

## Casos de uso

- Generacion de imagenes en ComfyUI con GPUs de 6 GB o menos: el fichero de 3,93 GiB cabe junto con el resto del pipeline en tarjetas como la GTX 1660 Super 6 GB con la que se verifico.
- Sustitucion directa del encoder cuantizado original de beycanai cuando se necesita reducir memoria sin cambiar los resultados de codificacion.
- Uso con MOSS-Image donde el encoder de 9B en W4A8 o W3A8 no es viable por falta de soporte de cuantizacion en el entorno: el 4B INT8 solo requiere soporte INT8 ConvRot y se aproxima mas al 9B que los encoders de 2B y 0,8B.
- Despliegue en entornos con poca VRAM pero que requieren calidad alta de codificacion: el autor lo recomienda como la mejor opcion por debajo del 9B, por encima del 2B INT8 y del 0,8B INT8.
- Evaluacion comparativa de encoders pequeños: permite medir la brecha de calidad entre el 4B con adaptador y el 9B original en un mismo pipeline, reutilizando el adaptador `moss_qwen35_4b_to_9b_1600_train.safetensors`.
- Integracion en repositorios de prueba o demos de ComfyUI: al pesar menos que el original y comportarse de forma identica en codificacion, sirve para validar pipelines sin distribuir el archivo de 4,49 GiB.
- Prototipado local de prompts en un pipeline de difusion: permite iterar sobre textos sin la carga de memoria del encoder de 9B, siempre que se cuente con la dependencia del adaptador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La unica verificacion reportada por el autor es de equivalencia: 20 prompts con 2.998 tokens codificados con el archivo de beycanai y con este fichero en ComfyUI sobre una GTX 1660 Super de 6 GB, con encodings identicos bit a bit. No se han medido memoria pico ni velocidad.

## Requisitos de hardware

- VRAM estimada para inferencia: no medida por el autor; el fichero ocupa 3,93 GiB en disco, por lo que debe caber en memoria junto con el resto del pipeline.
- GPU recomendadas: no disponibles de forma explicita; el autor verifico el archivo en una GTX 1660 Super de 6 GB.
- Cabe en GPU de consumo: si, ha sido probado en una GTX 1660 Super 6 GB.
- Opciones de despliegue: ComfyUI con el nodo MOSS Smaller Encoder Adapter y el adaptador 4B; es el unico uso comprobado por el autor.
- Latencia y throughput: no disponibles.
- Requiere soporte de cuantizacion INT8 ConvRot en el entorno en que se cargue.

## Comparativa con modelos similares

| Encoder | Tamano (GiB) | Necesita adaptador | Notas |
|---|---:|---|---|
| Qwen3.5-9B W4A8 (PotatoForge) | 4,59 | No | Encoder para el que se diseno MOSS-Image |
| Qwen3.5-9B W3A8 (PotatoForge) | 3,78 | No | Mas pequeño que el 4B INT8, pero requiere W3A8 |
| Qwen3.5-4B INT8 (este) | 3,93 | Si (adaptador 4B) | Requiere solo INT8 ConvRot; mas cercano al 9B que el 2B y el 0,8B |
| Qwen3.5-2B INT8 (PotatoForge) | 1,81 | Si | Menor fidelidad al 9B |
| Qwen3.5-0.8B INT8 ConvRot (PotatoForge) | 0,72 | Si | El mas ligero de la familia |
| Original de beycanai `Qwen3.5-4B_int8_convrot.safetensors` | 4,49 | No aplica | Incluye torre de vision y cabeza MTP; misma codificacion de texto que este archivo |

## Limitaciones y advertencias

- No funciona por si solo con MOSS-Image: necesita el adaptador 4B del repositorio `moss-image-smaller-encoder`.
- Solo admite entrada de texto; no hay torre de vision. Los avisos de pesos faltantes en `visual...` son esperados.
- El autor advierte de diferencias respecto al encoder original de 9B, derivadas de usar un encoder mas pequeño con adaptador.
- Memoria pico y velocidad no han sido medidas.
- Solo se ha comprobado su uso con MOSS-Image, no en otros pipelines.
- Sesgos y riesgo de alucinacion: no documentados en la model card; al ser un encoder, el riesgo se traslada a la calidad de la codificacion del prompt.
- Restricciones de licencia: Apache 2.0, tanto el modelo base Qwen3.5-4B como la cuantizacion de beycanai; no se documentan restricciones comerciales adicionales.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: es un artefacto nuevo y sin validacion externa publica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PotatoForge/qwen3.5-4b-int8-textonly
- Modelo base Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Cuantizacion original de beycanai: https://huggingface.co/beycanai/Qwen-LM
- Repositorio MOSS-Image Smaller Encoder: https://github.com/bakapotatolord/moss-image-smaller-encoder
- Adaptador 4B a 9B (release): https://github.com/bakapotatolord/moss-image-smaller-encoder/releases/download/adapter-1600-train/moss_qwen35_4b_to_9b_1600_train.safetensors
- Encoder 9B W4A8: https://huggingface.co/PotatoForge/qwen3.5-9b-w4a8-textonly
- Encoder 9B W3A8: https://huggingface.co/PotatoForge/qwen3.5-9b-w3a8-textonly
- Encoder 2B INT8: https://huggingface.co/PotatoForge/qwen3.5-2b-int8-textonly
- Encoder 0,8B INT8 ConvRot: https://huggingface.co/PotatoForge/qwen3.5-0.8b-int8-convrot
