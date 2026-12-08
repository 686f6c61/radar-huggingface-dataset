# staccs/Seed-OSS-36B-Instruct-lecore-mlx

## Resumen

Seed-OSS-36B-Instruct-lecore-mlx es una cuantizacion mixta en formato MLX del modelo ByteDance-Seed/Seed-OSS-36B-Instruct, publicado por el usuario staccs. No es un modelo nuevo: es una redistribucion con pesos cuantizados a precision mixta (2, 3 y 4 bits por tensor lineal, embeddings en 4 bits y lm_head en 6 bits) pensada para ejecutarse en Apple Silicon mediante la libreria MLX. El modelo base fue desarrollado por ByteDance Seed y liberado bajo licencia Apache 2.0.

El interes de esta version concreta esta en el metodo de asignacion de bits: cada tensor lineal se cuantiza de forma aislada a 2, 3 y 4 bits y se mide el dano en la distribucion de siguiente token (divergencia KL frente a fp16) sobre un conjunto de calibracion, para despues asignar bits de forma voraz minimizando el dano por byte ahorrado. El resultado son 18,99 GB de pesos con 4,201 bits por peso efectivos, frente a los 15,82 GB y 3,500 bpw de una cuantizacion MLX estandar de 3 bits.

La relevancia practica es que permite ejecutar un modelo de 36.151.104.512 parametros en un Mac de 36 GB de memoria unificada, a costa de una perdida de calidad medida y acotada. El autor no publica benchmarks de tareas downstream, solo perplejidad, por lo que la evaluacion cualitativa queda en manos del usuario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Seed-OSS-36B-Instruct; no se detalla en la informacion disponible) |
| Parametros totales | 36.151.104.512 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | MLX affine de precision mixta: 2, 3 y 4 bits en tensores lineales (histograma: 8 tensores a 2 bits, 116 a 3 bits, 324 a 4 bits), embeddings a 4 bits, lm_head a 6 bits, grupo de 64 |
| Idiomas soportados | Ingles (segun la model card); resto no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (4 shards, 18,99 GB), libreria mlx |

## Arquitectura y entrenamiento

Esta ficha describe una cuantizacion, no un entrenamiento. El modelo base es Seed-OSS-36B-Instruct de ByteDance Seed, un transformer decoder-only de 36.151.104.512 parametros; la model card de esta redistribucion no detalla la arquitectura interna del base (atencion, capas, tipo de normalizacion) ni los datos de entrenamiento, RLHF o DPO empleados por ByteDance. Esos datos deben consultarse en la model card del modelo original.

La innovacion tecnica de esta version es el procedimiento de cuantizacion. Cada tensor lineal del decoder se cuantiza por separado (MLX affine, grupo 64 durante la medicion) a 2, 3 y 4 bits, y el dano se mide como KL(fp16 || cuantizado) sobre las distribuciones de siguiente token en una mezcla de calibracion de 3066 tokens de train de WikiText-2, 1022 tokens de codigo Python y una sonda estructurada propia (prosa, codigo, SQL, markdown). Partiendo de 4 bits en todos los tensores, se aplica repetidamente la degradacion con menor dano medido por byte ahorrado hasta encajar en el presupuesto de tamano. La conversion se hizo con `mlx_lm.convert` y un `quant_predicate` por capa. No hubo reentrenamiento.

Ademas, el repositorio incluye side shards opcionales (`model-qwencoin-circuits.safetensors` con 252 tensores y `model-leanify-circuits.safetensors` con 242 tensores) para circuitos de verificacion SHA-256 y un comprobador de warrants en Lean 4 compilado a RV32IM+Zba. Segun el autor, los pesos base no se modifican (0 bits alterados) para mantener compatibilidad con cargadores estrictos.

## Capacidades

- Generacion de texto y conversacion: pipeline declarado como text-generation y conversational en el modelo base.
- Razonamiento y codigo: el modelo base es un instruct de proposito general; la cuantizacion fue calibrada incluyendo codigo Python, SQL y markdown.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: la model card declara solo ingles; el resto no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion proporcionada.
- Ejecucion local en Apple Silicon mediante MLX con `mlx_lm.generate`, incluyendo limite de KV cache configurable (`--max-kv-size`).
- Servido mediante API compatible OpenAI `/v1` a traves de la herramienta `qwencoin run`, y servido con vLLM sobre safetensors segun el autor.

## Casos de uso

- Asistente de codigo en local sobre Mac: el modelo puede generar y explicar codigo Python y SQL en un portatil Apple Silicon de 36 GB, ya que los pesos ocupan 18,99 GB y la calibracion incluyo codigo fuente, lo que limita el dano de cuantizacion en ese dominio.
- Prototipado de chatbots sin GPU dedicada: con `mlx_lm.generate` y una ventana de KV configurable se puede levantar un endpoint conversacional en un Mac Studio o MacBook Pro, evitando costes de nube durante el desarrollo.
- Evaluacion de calidad de cuantizacion: el repo sirve como referencia reproducible para comparar perplejidad de una mezcla de precisiones frente a una cuantizacion uniforme de 3 bits (10,8602 frente a 12,1364 en WikiText-2 test).
- Procesamiento de documentacion tecnica en markdown: la sonda de calibracion incluye markdown y prosa, por lo que el modelo es adecuado para resumir y reescribir documentacion en ingles.
- Servido en infraestructura con vLLM: los safetensors pueden cargarse con `vllm serve` en un servidor con al menos 25 GiB de RAM/VRAM, lo que permite desplegar el modelo en una unica GPU de 40 o 80 GB.
- Verificacion de integridad de pesos: los circuitos Qwencoin y Leanify permiten comprobar con `uvx qwencoin doctor` que los pesos no han sido alterados, util en pipelines de suministro de modelos.
- Experimentacion con tecnicas de cuantizacion por capa: el histograma de bits y el metodo de seleccion voraz sirven de base para quien quiera replicar el procedimiento en otros modelos.

## Benchmarks y rendimiento

Los unicos datos publicados son de perplejidad sobre los pesos exactos distribuidos (tensores MLX dequantizados con `mx.dequantize` y ejecutados en bf16 en GPU), con secuencia 512. No se ejecutaron benchmarks de tareas downstream.

| Modelo | Tamano (GB) | bpw | WikiText-2 ppl (32704 tok) | Python-code ppl (8176 tok) |
|---|---|---|---|---|
| Referencia bf16 | – | 16 | 11,2952 | 4,4792 |
| Este repo (mezcla leCore Unicron) | 18,99 | 4,201 | 10,8602 | 4,5305 |
| MLX 3 bits estandar, grupo 64 | 15,82 | 3,500 | 12,1364 | 4,8896 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el autor indica un minimo de 25 GiB para servir los safetensors con vLLM/SGLang/Transformers; los pesos son 18,99 GB.
- Apple Silicon: funciona en un Mac de 36 GB de memoria unificada, aunque puede requerir elevar el limite de memoria cableada de la GPU (`sudo sysctl iogpu.wired_limit_mb=30000`).
- GPU recomendadas: no especificadas en la informacion disponible; por tamano, encaja en una A100 40 GB, A100 80 GB, H100 o L40S con margen para KV cache.
- GPU de consumo: no cabe en tarjetas de 24 GB (RTX 4090) con los pesos completos en memoria; no hay datos de variantes GGUF en este repositorio.
- Opciones de despliegue: `mlx_lm.generate` (Apple Silicon), `vllm serve` sobre safetensors, `uvx qwencoin run` con API OpenAI `/v1`, y SGLang/Transformers segun el autor.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este repo (Seed-OSS-36B-Instruct-lecore-mlx) | 36,15 B | no disponible | safetensors MLX mixto (4,201 bpw) | Apache 2.0 | Hugging Face, 66 descargas |
| ByteDance-Seed/Seed-OSS-36B-Instruct | 36,15 B | no disponible | safetensors bf16 | Apache 2.0 | Hugging Face (modelo base) |
| MLX 3 bits estandar del mismo base | 36,15 B | no disponible | safetensors MLX 3 bits (3,500 bpw) | Apache 2.0 | Referencia de comparacion en la model card |

No se dispone de datos de benchmarks de tareas para comparar el rendimiento funcional con otras alternativas de la misma categoria; la unica comparacion publicada es de perplejidad y tamano.

## Limitaciones y advertencias

- Solo se publican metricas de perplejidad a contexto corto (secuencia 512); el autor advierte explicitamente que esto no caracteriza por completo la calidad en uso real.
- En codigo Python la perplejidad empeora ligeramente frente a bf16 (4,5305 frente a 4,4792), aunque mejora frente a la cuantizacion uniforme de 3 bits.
- Idioma: la model card declara solo ingles; no hay evidencia de calidad en castellano ni en otros idiomas.
- Longitud de contexto no documentada en esta ficha; el ejemplo de uso fija `--max-kv-size 8192`, pero no confirma la ventana nativa del modelo base.
- Riesgo de alucinacion: no evaluado en la informacion disponible; es un modelo instruct de proposito general y debe validarse en el dominio de aplicacion.
- Sesgos: no documentados en la informacion disponible.
- Licencia Apache 2.0 permite uso comercial, pero las condiciones del modelo base deben verificarse en su model card original.
- La model card incluye promocion de un ecosistema propio (Qwencoin, Leanify, aichat.fyi) con terminos no estandar; conviene tratarla con cautela y verificar los side shards antes de usarlos en produccion.
- La cuantizacion mixta con tensores a 2 bits puede degradar tareas sensibles no cubiertas por la calibracion (prosa, codigo, SQL, markdown).
- No hay variantes GGUF en este repositorio, por lo que no es directamente usable con llama.cpp u Ollama.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/staccs/Seed-OSS-36B-Instruct-lecore-mlx
- Modelo base: https://huggingface.co/ByteDance-Seed/Seed-OSS-36B-Instruct
- Chat web del autor: https://aichat.fyi/?model=staccs/Seed-OSS-36B-Instruct-lecore-mlx
- Plugin Buzz: https://aichat.fyi/buzz?model=staccs/Seed-OSS-36B-Instruct-lecore-mlx
- Script de arranque: https://aichat.fyi/run.sh
- Coleccion Qwencoin Universal Models: https://huggingface.co/collections/staccs/qwencoin-universal-models-6b0f2c3099ecdf79a6e34e53
- Coleccion Leanify: https://huggingface.co/collections/staccs/leanify-6b14afe133d79537dcc10c04
- Leanify-1-Kernel: https://huggingface.co/staccs/Leanify-1-Kernel
- Verificador de circuitos en el navegador: https://huggingface.co/spaces/staccs/qwencoin-circuit-inspector
- Codigo fuente: https://github.com/staccdotsol/qwencoin
