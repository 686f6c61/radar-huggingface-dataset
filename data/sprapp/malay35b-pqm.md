# sprapp/malay35b-pqm

## Resumen

malay35B (identificador original `sprapp/malay35b-pqm`, ahora distribuido como Oaica 35B Malay 260827) es un ajuste fino con continued-pretrain y SFT del modelo MoE Qwen3.6-35B-A3B, orientado especificamente al idioma malayo. Lo desarrolla sprapp (BCZ Singapore Pte Ltd) y su proposito es ofrecer un modelo de gran tamano con competencia reforzada en malayo sin renunciar al ingles, partiendo de la arquitectura hibrida de Qwen3.6 con atencion lineal Gated DeltaNet.

El modelo conserva la estructura del backbone original: 40 capas (30 de atencion lineal Gated DeltaNet y 10 de atencion completa), 256 expertos enrutados mas uno compartido por capa MoE, con enrutamiento top-8 y un vocabulario ampliado a 248.077 tokens (243 anadidos durante el continued-pretrain). Se distribuye exclusivamente en formato `.pqm`, un contenedor propietario empaquetado con Marlin y cuantizacion mixta Q4_K/Q6_K, que solo puede ejecutarse en el servidor de inferencia prism-engine (Rust/CUDA), tambien propietario y no incluido en el repositorio.

Su relevancia practica es doble: por un lado cubre un hueco poco atendido como es el de los modelos de gran tamano con entrenamiento especifico en malayo; por otro, ejemplifica un modelo de distribucion cerrada sobre pesos abiertos, donde las pesas base siguen siendo Apache-2.0 pero el empaquetado, la receta de entrenamiento y el motor de inferencia estan sujetos a licencia comercial separada. El repositorio ocupa 39,9 GB y no tiene descargas ni interacciones registradas en Hugging Face en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido con atencion lineal Gated DeltaNet (30 capas) y atencion completa (10 capas) |
| Parametros totales | 35B (denominacion del modelo base Qwen3.6-35B-A3B) |
| Parametros activos | Top-8 de 256 expertos enrutados + 1 experto compartido por capa MoE (cifra exacta de parametros activos no disponible) |
| Longitud de contexto | No disponible en la model card; el servidor se lanza con `--max-seq 8192` en los ejemplos |
| Tipos de cuantizacion | Mixta: Q4_K (embeddings, atencion qkv/output/gate, expertos enrutados), Q6_K (experto compartido, output), F32 (normas, puertas SSM); ~4,56 bits por peso efectivos |
| Idiomas soportados | Malayo (ms) e ingles (en) |
| Licencia | Propietaria BCZ (`bcz-proprietary`) para el contenedor `.pqm`, la receta CPT/SFT y prism-engine; pesos base Apache-2.0 |
| Formato de pesos | `.pqm` (Marlin-packed, mixed-precision, standalone sin GGUF); tokenizer separado en `.tok` |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.6-35B-A3B, un transformer MoE con `hidden_size=2048` y 40 capas en el que 30 capas usan atencion lineal Gated DeltaNet y 10 mantienen atencion completa. Cada capa MoE incorpora 256 expertos enrutados con enrutamiento top-8 mas un experto compartido. El vocabulario se amplio de 247.834 a 248.077 tokens (243 tokens nuevos) durante el continued-pretrain, lo que indica una adaptacion del tokenizer al malayo.

El entrenamiento consistio en un continued-pretrain seguido de un SFT sobre el backbone, con el objetivo de reforzar el malayo. La model card no detalla el volumen de tokens, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La innovacion tecnica mas destacable no esta en el entrenamiento sino en el empaquetado: el contenedor `.pqm` almacena los bytes de los expertos enrutados en crudo (opcion `--cpu-moe-passthrough`), de modo que el mismo fichero admite offload de expertos a RAM de CPU y permite ejecutar el modelo en GPUs de 8 GB. El repositorio incluye tambien un tower de vision separado (`sprappcom/qwen36-vision-tower`) para habilitar entrada de imagenes, que no forma parte del paquete por defecto.

## Capacidades

- Generacion de texto y razonamiento en malayo e ingles, con modo de razonamiento previo mediante etiquetas think (entre 100 y 900 tokens segun el prompt).
- Razonamiento aritmetico verificado en las pruebas de arranque del autor.
- Generacion de codigo, con limitaciones conocidas en prompts estrictos.
- Entrada de imagenes mediante el tower de vision separado `sprappcom/qwen36-vision-tower` (requiere integracion adicional).
- API compatible con OpenAI: `POST /v1/completions` y `POST /v1/chat/completions`, con soporte de streaming.
- Capacidad de ejecucion con offload parcial de expertos a RAM de CPU, lo que permite despliegue en hardware modesto.
- No se documenta soporte de tool calling, function calling ni uso como agente multi-paso en la informacion disponible.

## Casos de uso

- Atencion al cliente en malayo: el modelo puede gestionar conversaciones multi-turno en malayo e ingles con un contexto de servicio de hasta 8192 tokens, adecuado para historiales de chat moderados y consultas de soporte en mercados malasio, singapurense o bruneano.
- Traduccion y localizacion ms-en: util para equipos que necesitan traducir documentacion tecnica o contenido de producto entre malayo e ingles con un modelo de gran tamano afinado especificamente en malayo.
- Generacion de contenido editorial en malayo: redaccion de articulos, resumenes y textos de marketing, aprovechando el continued-pretrain sobre corpus malayo.
- Procesamiento de documentos con imagenes: con el tower de vision acoplado, extraccion de informacion de formularios, facturas o capturas en malayo, enviando `max_tokens` de al menos 2000 para cubrir el bloque de razonamiento.
- Despliegue en estaciones de trabajo con GPU de consumo: gracias al offload de expertos a RAM, puede ejecutarse en una RTX 4060 Laptop de 8 GB con unos 5,8 GB de VRAM y 16 GB de RAM de sistema, lo que habilita prototipado local sin infraestructura de datacenter.
- Servicio de inferencia en produccion sobre A100: la configuracion validada por el autor (`--n-cpu-moe 36 --moe-cache-experts 2048`) mide 10,9 GB de VRAM mas 15,2 GiB de RAM paginada a unos 40 tok/s, suficiente para cargas de trabajo de un solo flujo con baja concurrencia.
- Asistencia a desarrolladores en malayo: explicacion de errores, generacion de fragmentos de codigo y documentacion tecnica bilingue, con validacion posterior obligatoria por los problemas conocidos de JSON estricto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta verificaciones de arranque (generacion coherente en ingles y malayo y razonamiento aritmetico correcto) y mediciones de rendimiento de inferencia: unos 40 tok/s en A100 80 GB con la configuracion de produccion, y salida coherente en RTX 4060 Laptop de 8 GB con offload de expertos.

## Requisitos de hardware

- VRAM en residencia completa: aproximadamente 19 GB de pesos mas memoria de trabajo para el batch.
- Configuracion de produccion en A100 80 GB: `--n-cpu-moe 36 --moe-cache-experts 2048 --max-batch 1 --max-seq 8192`, con 10,9 GB de VRAM y 15,2 GiB de RAM de host paginada, a unos 40 tok/s.
- Configuracion minima en GPU de consumo: RTX 4060 Laptop de 8 GB con `--n-cpu-moe 38 --moe-cache-experts 512`, unos 5,8 GB de VRAM y 16 GB de RAM de host.
- GPUs validadas: A100 (sm_80) y arquitecturas Ada/Ampere (sm_86/sm_89). No se documenta soporte para otras.
- Motor de despliegue: exclusivamente prism-engine (Rust/CUDA, propietario). No es compatible con vLLM, llama.cpp, Ollama ni transformers.
- Requiere un fichero de tokenizer separado (`malay35b.tok`) pasado mediante `PRISMX_TOKENIZER`; el contenedor `.pqm` no embebe tokenizer.
- Variables de entorno relevantes: `PRISMX_PQM_STANDALONE=1`, `PRISMX_PQM`, `PRISMX_MIN_TEMPERATURE=0.15`, `PRISMX_STRIP_THINK_OPENAI=1`.
- El primer argumento posicional del servidor es la ruta del modelo y el segundo la direccion de bind; invertirlos hace que el servidor ignore la direccion y use `0.0.0.0:8080`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato y motores | Observaciones |
|---|---|---|---|---|---|---|
| malay35B (este modelo) | 35B MoE (top-8 de 256 + 1 compartido) | No disponible (servicio a 8192) | ms, en | Propietaria BCZ sobre pesos Apache-2.0 | `.pqm` solo en prism-engine | Requiere motor propietario; offload a CPU |
| Qwen/Qwen3.6-35B-A3B | 35B MoE | No disponible | Multilingue (no detallado) | Apache-2.0 | Safetensors y ecosistema estandar | Modelo base; sin afinado en malayo |
| Alternativas abiertas de ~30-35B MoE | No disponible | No disponible | No disponible | No disponible | No disponible | No se dispone de datos verificados en la informacion proporcionada |

La comparacion cuantitativa con otros modelos de la misma categoria no esta disponible: no hay benchmarks publicados para malay35B ni datos de rendimiento de los modelos alternativos en la informacion consultada.

## Limitaciones y advertencias

- El formato `.pqm` es propietario y no puede cargarse con vLLM, llama.cpp, Ollama ni transformers; el motor prism-engine no se incluye en el repositorio y requiere contacto con sprappcom para obtener acceso.
- La licencia `bcz-proprietary` restringe el uso comercial del contenedor, la receta CPT/SFT y el motor; solo los pesos base heredados de Qwen3.6-35B-A3B permanecen bajo Apache-2.0. Es necesario revisar el fichero NOTICE antes de cualquier uso en produccion.
- Problema abierto conocido: perdida o duplicacion intermitente de sub-tokens en algunos prompts de codigo y aritmetica, con posible salida JSON malformada. Es obligatorio validar la salida estructurada aguas abajo.
- La decodificacion greedy (`temperature=0`) puede provocar colapso por repeticion o tokens basura; se recomienda `temperature >= 0.15`.
- El modelo siempre genera un bloque de razonamiento previo (etiquetas think) de 100 a 900 tokens; con `PRISMX_STRIP_THINK_OPENAI=1` ese bloque se elimina del contenido, por lo que hay que enviar `max_tokens` de al menos 1000 (2000 con imagenes) para evitar respuestas vacias con `finish_reason: "length"`.
- El modelo es solo texto por defecto; la vision exige acoplar un tower separado y no esta incluida en el paquete.
- Cobertura linguistica limitada a malayo e ingles; no se documenta rendimiento en otras lenguas.
- No se detallan sesgos conocidos ni datos sobre tasas de alucinacion; al ser un ajuste sobre un modelo base sin evaluacion publicada, el riesgo de alucinacion debe asumirse como el habitual en modelos de esta familia y validarse en el dominio de aplicacion.
- El repositorio no registra descargas ni interacciones, y la model card esta truncada en la seccion de vision, lo que limita la verificacion independiente de capacidades multimodales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sprapp/malay35b-pqm
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Fichero NOTICE con la atribucion y la licencia Apache-2.0: https://huggingface.co/sprappcom/oaica-35b-malay-260827/blob/main/NOTICE
- Tower de vision (referenciado en la model card): sprappcom/qwen36-vision-tower (ruta de Hugging Face no verificada en la informacion disponible)
