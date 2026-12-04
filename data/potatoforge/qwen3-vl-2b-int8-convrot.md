# PotatoForge/qwen3-vl-2b-int8-convrot

## Resumen

`PotatoForge/qwen3-vl-2b-int8-convrot` es una cuantizacion INT8 de tipo ConvRot del modelo `Qwen/Qwen3-VL-2B-Instruct` de Alibaba Qwen, publicada por el usuario PotatoForge. No es un modelo entrenado desde cero ni un fine-tuning: es una conversion de formato de almacenamiento pensada para cargar el modelo como text encoder dentro de ComfyUI, principalmente como sustituto reducido del text encoder Qwen3-VL-4B que utiliza Krea 2.

La motivacion practica es el ahorro de memoria: el fichero text-only ocupa 1,62 GiB frente a los 4,53 GiB del encoder INT8 de 4B de Krea 2, manteniendo una condicion de texto bit-identica a la del fichero completo. Para ello se aplica una rotacion Hadamard por bloques de tamano 256 antes de cuantizar a INT8 con escalas FP32 por fila, y se conserva la torre de vision en BF16 en la variante completa.

Es relevante ahora porque el ecosistema de generacion de imagen en ComfyUI esta migrando a encoders Qwen3-VL y porque el autor anuncia un adaptador para Krea 2 ajustado especificamente sobre los estados ocultos de este fichero INT8. La licencia Apache 2.0 y el hecho de que todos los pesos provengan de Qwen facilitan su uso, aunque conviene tener presente que se trata de un artefacto de cuantizacion con cero descargas y sin benchmarks de lenguaje publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Qwen3-VL (28 capas de lenguaje + torre de vision), cuantizado INT8 ConvRot |
| Parametros totales | 2B (modelo base Qwen3-VL-2B-Instruct) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | INT8 tensorwise con ConvRot (Hadamard por bloques, group size 256, escalas FP32 por fila); normas y torre de vision en BF16 |
| Idiomas soportados | no disponibles en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (dos ficheros: completo 2,36 GiB y text-only 1,62 GiB) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3-VL-2B-Instruct, un transformer multimodal con 28 capas de lenguaje y una torre de vision que procesa imagenes. Esta publicacion no entrena ni ajusta el modelo: solo cambia el formato de almacenamiento de los pesos. En concreto, se cuantizan a INT8 ConvRot los token embeddings y, en las 28 capas de lenguaje, las proyecciones `self_attn.q/k/v/o_proj` y `mlp.gate/up/down_proj`, lo que suma 197 pesos cuantizados. Las normas y toda la torre de vision permanecen en BF16 sin cambios.

La innovacion tecnica es el esquema ConvRot: antes de cuantizar se aplica una rotacion Hadamard por bloques de tamano 256, lo que reparte la energia de los pesos y reduce el error de cuantizacion. Cada capa cuantizada lleva un marcador `comfy_quant` con la configuracion `{"format": "int8_tensorwise", "convrot": true, "convrot_groupsize": 256}`. El autor reporta que, tras de-cuantizar cada peso y compararlo con el BF16 original, el error L2 relativo medio es del 0,85 % y el maximo del 1,05 % (en `layers.11.self_attn.o_proj`). El fichero completo copia 428 tensores de forma bit-exacta desde el origen (1.019 tensores en total); el fichero text-only elimina 313 tensores de vision y conserva dos tensores pequenos (`model.visual.deepstack_merger_list.0.norm.weight` y `model.visual.merger.linear_fc2.weight`) solo para que ComfyUI reconozca el modelo como Qwen3-VL-2B.

## Capacidades

- Generacion de texto y razonamiento heredados de Qwen3-VL-2B-Instruct, sujetos a la perdida de precision introducida por la cuantizacion INT8.
- Comprension de imagenes en la variante completa (torre de vision en BF16); la variante text-only no acepta entradas de imagen.
- Condicionamiento de texto para modelos de difusion en ComfyUI, en particular como encoder sustituto en flujos de Krea 2 mediante el adaptador anunciado por el autor.
- Integracion nativa con ComfyUI a traves del nodo Load CLIP, depositando el fichero en `ComfyUI/models/text_encoders/`.
- No se documentan en la informacion disponible capacidades de tool calling, agentes, modo thinking ni soporte multilingue especifico para esta cuantizacion.

## Casos de uso

- Generacion de imagen texto-a-imagen en ComfyUI con Krea 2: se carga el fichero text-only de 1,62 GiB como encoder y se usa con el adaptador de proyeccion ridge que el autor esta preparando, reduciendo el consumo de VRAM frente al encoder de 4B.
- Flujos imagen-a-imagen o con referencia visual: se usa el fichero completo de 2,36 GiB, que mantiene la torre de vision en BF16 y acepta imagenes como entrada al encoder.
- Despliegue en GPUs de consumo limitadas: el recorte de 4,53 GiB a 1,62 GiB libera aproximadamente 2,9 GiB de VRAM, lo que permite encajar el pipeline completo en tarjetas de 8-12 GB.
- Prototipado de pipelines de difusion en entornos con poca memoria: al ser un simple cambio de formato, se puede sustituir el encoder original por este sin reentrenar el modelo de difusion.
- Investigacion sobre cuantizacion post-entrenamiento: el error L2 relativo por capa documentado (0,85 % medio, 1,05 % maximo) sirve como referencia para evaluar el impacto de ConvRot en encoders multimodales.
- Automatizacion de batch offline en ComfyUI: el menor peso del fichero reduce el tiempo de carga en cada arranque de servidor o contenedor.
- Comparacion de fidelidad de condicionamiento: el autor afirma que el fichero text-only produce una condicion bit-identica a la del fichero completo, lo que facilita validar que la eliminacion de la torre de vision no altera la salida de texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo aporta metricas de reconstruccion de pesos (error L2 relativo medio del 0,85 % y maximo del 1,05 %), que no son benchmarks de lenguaje ni de calidad de generacion de imagen.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1,62 GiB para el fichero text-only y 2,36 GiB para el fichero completo, solo en pesos; hay que sumar la memoria del modelo de difusion y de las activaciones del pipeline.
- GPU recomendadas: cualquier GPU con soporte CUDA que ejecute ComfyUI; el autor probo con ComfyUI v0.46.1.
- Cabe en GPUs de consumo: si, el fichero text-only de 1,62 GiB es apto para tarjetas de 8 GB o incluso menos si el resto del pipeline lo permite.
- Opciones de despliegue: ComfyUI con soporte de text encoders Qwen3-VL y del formato INT8 ConvRot (`int8_tensorwise` con ConvRot). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| PotatoForge/qwen3-vl-2b-int8-convrot (text-only) | 2B | no disponible | INT8 ConvRot, 1,62 GiB | Apache 2.0 | Encoder reducido para ComfyUI/Krea 2 |
| Qwen/Qwen3-VL-2B-Instruct | 2B | no disponible | BF16 safetensors, 3,96 GiB | Apache 2.0 | Modelo base sin cuantizar |
| Encoder Qwen3-VL-4B INT8 de Krea 2 | 4B | no disponible | INT8, 4,53 GiB | no disponible | Encoder original de Krea 2 |

## Limitaciones y advertencias

- La cuantizacion INT8 introduce un error de reconstruccion de pesos de hasta el 1,05 % por capa; no hay evaluacion publicada del impacto en la calidad de texto o de imagen.
- El fichero text-only no puede usarse con entradas de imagen, aunque conserve dos tensores de vision para deteccion.
- Al cargar el fichero text-only en ComfyUI aparecen alrededor de 100 avisos "Missing weight for layer visual..." y una lista "clip missing"; el autor indica que son esperados e inofensivos para prompts de texto, pero pueden confundir en produccion.
- Requiere una version de ComfyUI que soporte Qwen3-VL como text encoder y el formato INT8 ConvRot; no funcionara en instalaciones antiguas.
- El adaptador de Krea 2 esta anunciado pero no publicado; el modelo esta ajustado a los estados ocultos de este fichero INT8 concreto, por lo que no debe sustituirse por otra cuantizacion de 2B.
- Repositorio con cero descargas y cero likes en el momento de la consulta: no hay validacion comunitaria independiente.
- No se documentan sesgos, comportamiento multilingue ni riesgos de alucinacion especificos de esta cuantizacion; se heredan los del modelo base Qwen3-VL-2B-Instruct.
- Licencia Apache 2.0, compatible con uso comercial, pero todos los pesos proceden de Qwen y esta publicacion solo altera el formato de almacenamiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/PotatoForge/qwen3-vl-2b-int8-convrot
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct
- Metodo de adaptador de referencia (MOSS-Image Smaller Encoder): https://github.com/bakapotatolord/moss-image-smaller-encoder
