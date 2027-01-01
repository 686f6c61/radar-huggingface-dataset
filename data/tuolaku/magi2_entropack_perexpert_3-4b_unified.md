# tuolaku/magi2_entropack_perexpert_3.4b_unified

## Resumen
MAGI-2 EntroPack Per-Expert 3.4b Unified es un empaquetado en un unico archivo `.safetensors` de los 41 fragmentos del repositorio `entropack_perexpert_3.4b_sharded`, derivado del modelo base `Alissonerdx/MAGI-2-ComfyUI`. Lo publica el usuario `tuolaku` y su funcion es facilitar la carga directa del modelo cuantizado en ComfyUI mediante el nodo `MAGI-2 · Load Model`, sin necesidad de gestionar los 41 shards originales.

Se trata de un modelo de generacion de video (etiqueta `video-generation`) con arquitectura de mezcla de expertos (MoE) cuantizada con el formato propietario `magi2_entropack_v1` de EntroPack 0.1.10. La variante es "Per-Expert 3.4b", con `chunk_experts=32` y `non_moe_bpp=8.0`, un objetivo de 3,4 bits por parametro (`target_bpp`) y modo mixto por slab (`per_slab_bpp_mode`, `mixed_bpp`). Segun la model card, el archivo ocupa 216.528.356.016 bytes (aproximadamente 216,53 GB), contiene 10.000 tensores y 856 pesos logicos.

Es relevante para desarrolladores que trabajan con pipelines de generacion de video en ComfyUI, ya que reduce la gestion de archivos a un unico punto de carga y expone de forma explicita los metadatos de cuantizacion que el runtime necesita para reconstruir los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) cuantizada con formato `magi2_entropack_v1` (EntroPack 0.1.10); detalles de arquitectura del modelo base no disponibles |
| Parametros totales | No disponible (la etiqueta "3.4b" corresponde al objetivo de cuantizacion `target_bpp`, no al numero de parametros) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | `target_bpp=3.4`, `mixed_bpp=true`, `per_slab_bpp_mode=true`, `non_moe_bpp=8.0`, `chunk_experts=32` |
| Idiomas soportados | No disponibles |
| Licencia | MAGI Model Community License Agreement v1.0 (`license: other`) |
| Formato de pesos | `safetensors`, formato `magi2_entropack_v1`; un unico archivo de 216.528.356.016 bytes, 10.000 tensores, 856 pesos logicos |

## Arquitectura y entrenamiento
La model card no describe la arquitectura interna del modelo base, solo los metadatos de cuantizacion del empaquetado. El modelo emplea un esquema MoE donde los expertos se agrupan en 32 chunks (`chunk_experts=32`) y se cuantizan de forma independiente mediante EntroPack, un formato de cuantizacion por slabs con tasa de bits por parametro variable (`per_slab_bpp_mode=true`, `mixed_bpp=true`). Las partes no pertenecientes a MoE se conservan a 8 bits por parametro (`non_moe_bpp=8.0`), mientras que el objetivo global es de 3,4 bits por parametro (`target_bpp=3.4`).

No se dispone de informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset, fases de ajuste (RLHF, DPO u otras) ni innovaciones tecnicas del modelo original. El repositorio no modifica los pesos: es un reempaquetado de los 41 shards originales, y la validacion documentada confirma que las 10.000 claves de tensores coinciden con el indice fuente y que las muestras de tensores `raw` y `ep_slab` son identicas byte a byte a los shards originales. No se ha ejecutado una validacion completa de generacion de video en este repositorio.

## Capacidades
- Generacion de video dentro del ecosistema ComfyUI, segun la etiqueta `video-generation` y la libreria `magi-2`.
- Carga en un unico archivo por parte del nodo `MAGI-2 · Load Model` y del lector `EntroPackSlabReader` (`single=True`, `chunk_experts=32`, `non_moe=8.0`, `target=3.4`, `mixed=True`).
- Reconstruccion de pesos cuantizados por slabs y por chunks de expertos mediante el runtime de EntroPack.
- Compatibilidad con la instalacion `MAGI-2-ComfyUI` version 0.2.18 o superior junto con el runtime de EntroPack.
- Capacidades multilingues: no disponibles.
- Tool calling, uso de agentes, razonamiento multi-paso, vision o audio: no disponibles en la informacion proporcionada.

## Casos de uso
- Generacion de video en ComfyUI con carga simplificada: el archivo unico evita configurar los 41 shards originales; basta con copiarlo a `ComfyUI/models/diffusion_models/MAGI-2/` (o `ComfyUI/models/magi2/`) y seleccionarlo en el nodo `MAGI-2 · Load Model`.
- Despliegue en entornos con almacenamiento gestionado por contenedores: al ser un unico `.safetensors`, se simplifica el montaje de volumenes y la descarga en clusters de inferencia donde no se pueden gestionar decenas de shards.
- Reproduccion de pipelines de experimentacion: el repositorio documenta la verificacion byte a byte de los tensores frente a los shards, lo que permite sustituir la ruta de carga fragmentada por una ruta unica sin alterar los pesos.
- Convivencia con la variante uniform: la model card indica que este modelo Per-Expert puede coexistir con `magi2_entropack_3.4b_unified.safetensors` (uniforme, `chunk_experts=64`, `non_moe_bpp=6.0`), permitiendo alternar configuraciones de cuantizacion en el mismo entorno.
- Integracion en flujos de trabajo artisticos o de prototipado rapido en ComfyUI: el nodo de carga reconoce directamente el formato `magi2_entropack_v1`, lo que reduce la configuracion manual de parametros de cuantizacion.
- Pruebas de compatibilidad del runtime: util para desarrolladores que validan `EntroPackSlabReader` con el modo `single=True` y los parametros de Per-Expert antes de desplegar el modelo en produccion.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: no disponible de forma explicita. El archivo ocupa aproximadamente 216,53 GB, por lo que la carga completa exige un entorno con capacidad de memoria y almacenamiento del orden de cientos de gigabytes; no consta si el runtime descarga y libera slabs de forma progresiva.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible; el tamano del archivo unico (216,53 GB) impide, en la practica, su carga en GPU de consumo con memoria convencional (24 GB o menos), salvo mecanismos de offload no documentados.
- Opciones de despliegue: ComfyUI con `MAGI-2-ComfyUI` 0.2.18 o superior y runtime de EntroPack; soporte en vLLM, llama.cpp, Ollama o TGI no disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Formato | Cuantizacion | Tamano de archivo | Licencia |
|---|---|---|---|---|
| `magi2_entropack_perexpert_3.4b_unified` (este) | safetensors (`magi2_entropack_v1`) | Per-Expert, `chunk_experts=32`, `non_moe_bpp=8.0`, `target_bpp=3.4` | 216.528.356.016 bytes | MAGI Model Community License v1.0 |
| `magi2_entropack_3.4b_unified` (variante uniform) | safetensors (`magi2_entropack_v1`) | Uniforme, `chunk_experts=64`, `non_moe_bpp=6.0`, `target_bpp=3.4` | No disponible | MAGI Model Community License v1.0 |
| `Alissonerdx/MAGI-2-ComfyUI` (`entropack_perexpert_3.4b_sharded`) | safetensors por shards (41 archivos) | Per-Expert, `chunk_experts=32`, `non_moe_bpp=8.0`, `target_bpp=3.4` | 216.528.496.344 bytes en 41 shards | MAGI Model Community License v1.0 |

## Limitaciones y advertencias
- El repositorio no modifica los pesos: cualquier limitacion del modelo base `Alissonerdx/MAGI-2-ComfyUI` se hereda directamente.
- No se ha ejecutado una validacion completa de generacion de video en este repositorio; la verificacion se limita a la integridad de tensores y a la apertura del archivo con `EntroPackSlabReader`.
- La etiqueta "3.4b" se refiere a `target_bpp` (objetivo de bits por parametro) y no al numero de parametros del modelo, lo que puede inducir a confusion.
- Este modelo Per-Expert (`chunk_experts=32`, `non_moe_bpp=8.0`) no es intercambiable con la variante uniform (`chunk_experts=64`, `non_moe_bpp=6.0`); cargar una configuracion incorrecta en el nodo puede fallar.
- Requiere `MAGI-2-ComfyUI` 0.2.18 o superior y el runtime de EntroPack instalado.
- La licencia MAGI Model Community License Agreement v1.0 impone condiciones de uso comercial, entrenamiento y uso aceptable; es necesario revisar `LICENSE` y `NOTICE` antes de cualquier despliegue en produccion.
- No hay informacion sobre sesgos, riesgo de alucinacion, cobertura idiomatica ni limitaciones de contexto.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/tuolaku/magi2_entropack_perexpert_3.4b_unified
- Modelo base: https://huggingface.co/Alissonerdx/MAGI-2-ComfyUI
- Repositorio de shards original: https://huggingface.co/Alissonerdx/MAGI-2-ComfyUI/tree/main/entropack_perexpert_3.4b_sharded
- Licencia: https://huggingface.co/Alissonerdx/MAGI-2-ComfyUI/blob/main/LICENSE
