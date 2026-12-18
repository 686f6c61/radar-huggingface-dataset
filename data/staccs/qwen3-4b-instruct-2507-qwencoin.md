# staccs/Qwen3-4B-Instruct-2507-Qwencoin

## Resumen

staccs/Qwen3-4B-Instruct-2507-Qwencoin es un derivado del modelo Qwen/Qwen3-4B-Instruct-2507 publicado por el usuario staccs en Hugging Face. Se trata de un "open bake": un repositorio que redistribuye el checkpoint base de Qwen3-4B-Instruct-2507 en dos formatos (safetensors en bfloat16 y una cuantizacion GGUF Q4_K_M para llama.cpp) junto con un archivo adicional de "circuits" que, segun la propia model card, ningun manifiesto cubre.

El modelo base es un transformer denso de 4.022.468.096 parametros de la familia Qwen3ForCausalLM, disenado para generacion de texto conversacional y con soporte de tool calling. La model card del autor es explícita al respecto: el estado del "bake" es abierto, la mayoria de las comprobaciones de la puerta de calidad estan pendientes o fallan, y el autor retira explicitamente las afirmaciones de versiones anteriores sobre circuitos SHA-256, QWork/1 o Leanify/1 incrustados en los pesos.

Por tanto, este repositorio debe entenderse como una redistribucion cuantizada del modelo base de Qwen, no como un modelo nuevo con capacidades adicionales verificadas. Su relevancia practica es limitada: ofrece una version GGUF Q4_K_M lista para llama.cpp de un modelo que ya esta disponible en el repositorio oficial de Qwen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso, familia Qwen3ForCausalLM (model_type: qwen3) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q4_K_M (GGUF); safetensors en bfloat16 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (bfloat16, 7,49 GiB en 3 archivos) y GGUF (Q4_K_M, 2,33 GiB) |

Datos adicionales del repositorio: tamano total del repo 16,1 GB, 3.547 descargas, 0 likes, creado el 2026-12-01 y actualizado el 2026-12-17. El archivo GGUF Q4_K_M ocupa 3,45 GiB en total (pesos 2,33 GiB). El repositorio incluye tambien un archivo `model-qwencoin-circuits.safetensors` sin manifiesto asociado.

## Arquitectura y entrenamiento

La arquitectura corresponde a la familia Qwen3ForCausalLM, un transformer denso de 4.022 millones de parametros. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si el modelo base utilizo RLHF o DPO, ya que la model card del autor no incluye esos datos y el repositorio es una redistribucion del checkpoint oficial de Qwen.

La model card del autor indica que no se ha realizado ninguna modificacion de pesos respecto al checkpoint base: el modo declarado es "card revision (no weights changed)", la construccion es "none" y no hay conversion de esta familia que haya pasado la puerta de calidad. El autor afirma que el checkpoint base no ha sido "abliterated" (es el modelo stock). La seccion de "Gate" muestra que las comprobaciones `forward-reads-circuit` falla y el resto (`stock-loader`, `base-identity`, `sha256-trace`, `leanify-trace`, `node-invariant`) estan pendientes, con evidencia ausente. Se menciona un commit upstream (`cdbee75f17c01a7cc42f958dc650907174af0554`) y un commit de bake, pero no hay verificacion de que el forward pass ejecute los tensores de circuitos.

## Capacidades

- Generacion de texto conversacional en el idioma y estilo del modelo base Qwen3-4B-Instruct-2507.
- Razonamiento y generacion de codigo heredados del modelo base (no verificados de forma independiente en este repositorio).
- Soporte de tool calling segun la sintaxis nativa de Qwen (`qwen_hermes` / `qwen_hermes_json`, con etiquetas de llamada a herramienta `<tool_call>...`), mencionada en la lista de trabajo del autor como pendiente de cablear.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo "thinking": no disponible en la informacion proporcionada.
- Vision, audio u otras modalidades: no disponibles en la informacion proporcionada.
- Los supuestos circuitos SHA-256, QWork/1 y Leanify/1 descritos en la model card no estan verificados y el autor retira las afirmaciones previas sobre su presencia en los pesos.

## Casos de uso

- Inferencia local en CPU o GPU de gama media con llama.cpp: la cuantizacion Q4_K_M (2,33 GiB de pesos, 3,45 GiB totales) permite ejecutar el modelo en equipos con 24 GB, 36 GB o 128 GB de memoria unificada (Strix Halo), segun la tabla del autor. Es adecuado para prototipos y despliegues en el borde donde no se requiere la maxima precision.
- Chat conversacional de proposito general: al ser un modelo instruct de 4B, sirve para asistentes de texto en aplicaciones con requisitos moderados de calidad y presupuesto de memoria ajustado.
- Generacion de codigo asistida en local: el modelo base Qwen3-4B-Instruct-2507 esta orientado a tareas de codigo y matematicas; la version cuantizada permite integrarlo en editores o scripts sin depender de la nube.
- Evaluacion de tool calling en pipelines de agentes: la model card menciona la sintaxis nativa de herramientas de Qwen; util para experimentar con function calling en entornos controlados, aunque el cableado de las herramientas propias del autor esta pendiente.
- Benchmarking de cuantizacion: comparar la salida de la version Q4_K_M frente al checkpoint bfloat16 del mismo repositorio para medir la degradacion introducida por la cuantizacion en tareas concretas.
- Reproduccion de experimentos de "open bake": investigadores interesados en el formato de "bake" y en la verificacion de integridad de pesos pueden usar el repositorio como caso de estudio de un bake incompleto, con la puerta de calidad documentada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni similares, y la busqueda web no aporta datos de rendimiento del modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: Q4_K_M requiere aproximadamente 3,45 GiB totales (2,33 GiB de pesos); safetensors en bfloat16 requiere 7,49 GiB de pesos en 3 archivos.
- GPU recomendadas: segun la tabla del autor, la cuantizacion Q4_K_M cabe en 24 GB, 36 GB y 128 GB Strix Halo. No se especifican modelos concretos de GPU (A100, H100, RTX 4090) en la informacion proporcionada.
- Cabe en GPU de consumo: si, la version Q4_K_M cabe en tarjetas con 8 GB o mas de VRAM; la version bfloat16 requiere al menos 8-10 GB para pesos mas overhead.
- Opciones de despliegue: llama.cpp con backends HIP, Vulkan y Metal (confirmado por el autor); transformers con safetensors; text-generation-inference y endpoints compatibles segun los tags del repositorio. TensorFold (ROCm, MLX, MPS) esta anunciado como "coming" con PRs abiertos, sin generacion de tokens verificada.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| staccs/Qwen3-4B-Instruct-2507-Qwencoin | 4.022 M | no disponible | apache-2.0 | Hugging Face (3.547 descargas) | Redistribucion cuantizada del base; bake incompleto |
| Qwen/Qwen3-4B-Instruct-2507 | 4.022 M | no disponible | apache-2.0 | Hugging Face (oficial) | Modelo base original; fuente de los pesos |
| Qwen3-4B (familia Qwen3) | ~4 B | no disponible | apache-2.0 | Hugging Face | Variante previa de la familia; datos de contexto no disponibles |

La comparativa se limita a los datos disponibles; no se dispone de informacion sobre modelos comparables de otros autores con el mismo tamano y contexto en la informacion proporcionada.

## Limitaciones y advertencias

- El autor declara explicitamente que el "bake" esta abierto: la puerta de calidad tiene comprobaciones pendientes y una que falla (`forward-reads-circuit`). No hay evidencia de que los supuestos circuitos se ejecuten en el forward pass.
- Las afirmaciones de versiones anteriores sobre circuitos SHA-256, QWork/1 y Leanify/1 incrustados en los pesos estan retiradas por el propio autor para este commit.
- El archivo `model-qwencoin-circuits.safetensors` no esta cubierto por ningun manifiesto; su proposito y contenido no estan verificados.
- El repositorio no incluye chat template ("Chat template: none upstream"); habra que aplicar la plantilla de Qwen3 manualmente o mediante el tokenizer del modelo base.
- Sesgos conocidos: no disponibles en la informacion proporcionada; al ser una redistribucion del modelo base, hereda los sesgos de Qwen3-4B-Instruct-2507.
- Riesgo de alucinacion: no evaluado en este repositorio; el modelo base es un modelo de 4B con las limitaciones tipicas de su escala.
- Restricciones de licencia: apache-2.0 permite uso comercial con atribucion y aviso de cambios; el autor no anade restricciones adicionales en la model card.
- El contenido de la model card incluye enlaces promocionales a un servicio de radio externo (fullstacc.fun) sin relacion tecnica con el modelo; deben ignorarse como fuente de informacion sobre el modelo.
- Los resultados de la busqueda web sobre "STACCS" corresponden a un juego de cartas sin relacion con este modelo y no deben usarse como referencia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/staccs/Qwen3-4B-Instruct-2507-Qwencoin
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- PRs de TensorFold mencionados en la model card: https://github.com/staccDOTsol/TensorFold/pull/4, https://github.com/staccDOTsol/TensorFold/pull/5, https://github.com/staccDOTsol/TensorFold/pull/6
- Enlace promocional incluido en la model card (sin relacion tecnica con el modelo): https://fullstacc.fun
