# Xylolabs/Nanbeige4.3-33B-Tenstorrent-Tensix-BFP4

## Resumen

Nanbeige4.3-33B-Tenstorrent-Tensix-BFP4 es una cuantizacion del modelo de lenguaje Nanbeige4.3-33B, desarrollado por el equipo Nanbeige, adaptada por Xylolabs para su ejecucion en las NPU Tensix de Tenstorrent. El modelo base es un transformer denso de 33.118.977.024 parametros (aproximadamente 33,1 mil millones) orientado a generacion de texto, con soporte para ingles y chino. Esta version concreta aplica cuantizacion de bloque en punto flotante de 4 bits (bfloat4_b) a las capas de atencion y MLP, manteniendo el resto de pesos en bf16.

La relevancia de esta publicacion radica en que demuestra un flujo de cuantizacion funcional para hardware acelerador no-GPU (las NPU Tensix de Tenstorrent), reduciendo el peso empaquetado a 22,07 GB frente a los 66,3 GB del repositorio original. El autor reporta una divergencia media de KL de 0,0702 respecto a BF16 sobre 16.220 posiciones de texto en ingles y coreano, lo que permite evaluar cuantitativamente la perdida de fidelidad introducida por la cuantizacion.

La ficha describe el modelo cuantizado tal como se distribuye: pesos en safetensors organizados en el directorio `bfp4/`, con metadatos de formato en `quant4.json` y utilidades de empaquetado y verificacion (`pack_tensix.py`, `verify_grid.py`) publicadas bajo licencia Apache 2.0. No se dispone de informacion sobre la longitud de contexto del modelo base en la documentacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia llama segun tags), no disponible el detalle exacto de capas y dimensiones |
| Parametros totales | 33.118.977.024 (aproximadamente 33,1 mil millones) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP4 (bfloat4_b) en atencion y MLP; resto en bf16; pesos empaquetados en formato de bloque de 4 bits |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (directorio `bfp4/`), con index `model.safetensors.index.json` y metadatos `quant4.json` |

## Arquitectura y entrenamiento

El modelo base Nanbeige4.3-33B es un transformer denso de aproximadamente 33,1 mil millones de parametros, etiquetado en Hugging Face dentro de la familia llama. La informacion proporcionada no detalla el numero de capas, la dimension oculta, el numero de cabezas de atencion ni la composicion del dataset de entrenamiento, por lo que estos datos deben considerarse no disponibles en esta ficha.

La innovacion tecnica de esta publicacion no reside en el entrenamiento sino en el proceso de cuantizacion: se aplica cuantizacion de bloque en punto flotante de 4 bits (bfloat4_b) a las matrices de atencion y MLP, mientras que el resto de los pesos permanece en bf16. El autor reporta una divergencia media de KL de 0,0702 frente a BF16 evaluada sobre 16.220 posiciones de WikiText-2 (test) y Wikipedia en coreano. El repositorio incluye scripts `pack_tensix.py` y `verify_grid.py` (procedentes de tensix-bfp-gptq v0.1.0) que permiten empaquetar las matrices en el formato Tensix y verificar el round-trip de los valores empaquetados, con soporte para `--device` para comprobar la conversion en la NPU.

## Capacidades

- Generacion de texto autoregresiva en ingles y chino.
- Razonamiento y respuesta a instrucciones mediante plantilla de chat (`apply_chat_template`).
- Ejecucion en Transformers 5.22.2 o superior con `AutoModelForCausalLM` y `AutoTokenizer`, cargando pesos en bf16 y `device_map="auto"`.
- Despliegue en hardware Tenstorrent Tensix mediante ttnn, con conversion de tensores a `ttnn.bfloat4_b` y layout `TILE_LAYOUT`.
- Empaquetado y verificacion de matrices en formato BFP4 mediante herramientas incluidas (`pack_tensix.py`, `verify_grid.py`).
- Soporte de tool calling, function calling, agentes o modo thinking: no disponible en la informacion proporcionada.
- Capacidades de vision, audio o multimodalidad: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue en aceleradores Tenstorrent: el modelo esta empaquetado especificamente para las NPU Tensix, por lo que encaja en entornos que ya utilizan tt-metal y ttnn y quieren ejecutar un LLM de 33B sin depender de GPU NVIDIA.
- Inferencia con huella de memoria reducida: al pasar de 66,3 GB a 22,07 GB empaquetados, permite alojar el modelo en nodos con memoria limitada en el acelerador, manteniendo las capas no cuantizadas en bf16.
- Evaluacion de cuantizacion BFP4: investigadores pueden reproducir la metrica de KL (0,0702) y comparar la fidelidad de bfloat4_b frente a BF16 usando los scripts de verificacion incluidos.
- Generacion de texto en ingles y chino: adecuado para aplicaciones de resumen, redaccion o respuesta a preguntas en esos dos idiomas, que son los declarados por el modelo.
- Prototipado de pipelines de cuantizacion: el repositorio tensix-bfp-gptq v0.1.0 sirve como referencia para cuantizar otros modelos de la familia llama al formato Tensix.
- Investigacion en hardware alternativo: util para equipos que evaluan NPU frente a GPU en cargas de generacion de texto con modelos de 33B y quieren medir el impacto del formato de bloque de 4 bits.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Tamano empaquetado (GB) | 22,070 |
| Divergencia media KL a BF16 | 0,0702 |
| Posiciones evaluadas | 16.220 (WikiText-2 test y Wikipedia en coreano) |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria del acelerador: el paquete BFP4 ocupa 22,07 GB empaquetados; el modelo cargado en bf16 para el quickstart de Transformers requiere aproximadamente 66 GB de memoria (tamano del repositorio original).
- GPU recomendadas: no especificadas en la informacion; el destino principal es la NPU Tensix de Tenstorrent, no GPU.
- Compatibilidad con GPU de consumo: no confirmada; un modelo de 33B en bf16 no cabe en GPU de consumo de 24 GB sin cuantizacion adicional, y esta version esta pensada para Tensix.
- Opciones de despliegue: Transformers 5.22.2 o superior (carga en bf16), y ejecucion nativa en Tenstorrent mediante ttnn/tt-metal con `ttnn.as_tensor` y `ttnn.bfloat4_b`.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Herramientas auxiliares: `pack_tensix.py` y `verify_grid.py` para empaquetado y verificacion en dispositivo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato/hardware | Notas |
|---|---|---|---|---|---|
| Nanbeige4.3-33B (base) | 33,1B | no disponible | apache-2.0 | safetensors, bf16 | Modelo original sin cuantizar |
| Nanbeige4.3-33B-Tenstorrent-Tensix-BFP4 | 33,1B | no disponible | apache-2.0 | safetensors BFP4, Tensix | Cuantizacion para NPU Tenstorrent, 22,07 GB, KL 0,0702 |
| Alternativas de 33B en GPU | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de datos de rendimiento de tareas para comparar con modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion BFP4 introduce una divergencia media de KL de 0,0702 frente a BF16; puede degradar la calidad en tareas sensibles a la precision numerica.
- Solo se declaran los idiomas ingles y chino; el rendimiento en castellano no esta verificado ni soportado oficialmente.
- No se dispone de informacion sobre la longitud de contexto del modelo base, lo que impide garantizar conversaciones o documentos largos.
- El modelo esta orientado a hardware Tenstorrent Tensix; el quickstart con Transformers carga los pesos en bf16 y no aprovecha la cuantizacion BFP4, por lo que el ahorro de memoria solo se materializa en la NPU.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documentan evaluaciones de veracidad en la informacion disponible.
- No se documentan sesgos conocidos ni evaluaciones de seguridad en la informacion proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero debe conservarse el aviso `NOTICE` con los cambios realizados y la atribucion al modelo base.
- El repositorio tiene 203 descargas y 0 likes en el momento de la consulta; se trata de una publicacion reciente (creada el 2026-11-12) con validacion limitada por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Nanbeige4.3-33B-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-33B
- Repositorio de codigo tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Benchmarks del autor: https://huggingface.co/Xylolabs/Nanbeige4.3-33B-Tenstorrent-Tensix-BFP4/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/Xylolabs/Nanbeige4.3-33B-Tenstorrent-Tensix/blob/main/LICENSE
