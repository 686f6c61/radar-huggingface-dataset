# Xylolabs/Qwen2.5-14B-Instruct-1M-Tensix-BFP8

## Resumen

Qwen2.5-14B-Instruct-1M-Tensix-BFP8 es una cuantizacion del modelo Qwen/Qwen2.5-14B-Instruct-1M, desarrollada por Xylolabs, orientada especificamente a la inferencia sobre aceleradores Tensix de Tenstorrent. El modelo base, creado por el equipo Qwen de Alibaba, es un transformer decoder-only de 14.770.033.664 parametros con una ventana de contexto extendida a 1 millon de tokens, entrenado para instrucciones y conversacion. Esta version aplica cuantizacion de punto flotante en bloque (block floating point, BFP) sobre los pesos para reducir el espacio en memoria y adaptar los tensores al formato de tiles que consumen las NPU Tensix.

La relevancia de esta ficha es doble. Por un lado, demuestra un flujo de despliegue de un LLM de 14B en hardware no-GPU (NPU de Tenstorrent), un nicho en crecimiento para inferencia de bajo consumo. Por otro lado, cuantifica el coste de precision de forma medible: el autor publica la divergencia KL media frente a BF16 para cada variante, lo que permite evaluar el compromiso entre tamano y calidad con datos concretos en lugar de afirmaciones cualitativas.

El repositorio incluye cuatro carpetas (BFP4, BFP4 packed, BFP8 y BFP8 packed) que comparten pesos pero difieren en empaquetado. La variante BFP8 ocupa 17,154 GB empaquetada y presenta una KL media de 0,00197 frente a BF16, mientras que BFP4 baja a 13,756 GB con una KL de 0,07850. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5), cuantizado en block floating point |
| Parametros totales | 14.770.033.664 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.000.000 tokens (heredada del modelo base) |
| Tipos de cuantizacion | BFP4 (bfloat4_b en gate/up del MLP, bfloat8_b en attention y down del MLP, resto bf16); BFP8 (bfloat8_b en attention y MLP, resto bf16); versiones packed en tiles Tensix |
| Idiomas soportados | en (segun la model card); el modelo base Qwen2.5 es multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors; carpetas packed en bytes de tiles Tensix |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only de la familia Qwen2.5, con 14.770.033.664 parametros, afinado para instrucciones y con extension de contexto hasta 1 millon de tokens mediante las tecnicas descritas en el informe tecnico Qwen2.5-1M. Esta version no reentrena el modelo: aplica cuantizacion post-entrenamiento de punto flotante en bloque sobre los pesos. En BFP8 se cuantizan a bfloat8_b las matrices de atencion y del MLP, manteniendo el resto en bf16; en BFP4 se baja a bfloat4_b las proyecciones gate y up del MLP, se mantiene bfloat8_b en atencion y en la proyeccion down del MLP, y el resto queda en bf16.

La innovacion tecnica principal es el empaquetado en tiles Tensix. Las carpetas `bfp4-packed/` y `bfp8-packed/` almacenan los mismos valores que sus equivalentes sin empaquetar, pero como bytes de tiles que carga `tensix-runner` (version e4361257 o posterior). El autor verifica tensor a tensor que los valores packed coinciden con los del grid salvo el signo del cero (-0.0 se carga como +0.0), por lo que las metricas de precision del grid se aplican tambien a las versiones packed. La evaluacion de divergencia KL cubre 16.184 posiciones de texto en ingles y coreano (test de WikiText-2 y Wikipedia en coreano). No se detallan en la informacion disponible los datos de entrenamiento del modelo base ni si hubo RLHF o DPO en esta etapa de cuantizacion.

## Capacidades

- Generacion de texto y conversacion multi-turno con plantilla de chat (`apply_chat_template`).
- Razonamiento y respuesta a instrucciones, heredados del ajuste Instruct del modelo base.
- Generacion de codigo y matematicas, capacidades propias de Qwen2.5-14B-Instruct.
- Ventana de contexto de hasta 1 millon de tokens, adecuada para documentos extensos y conversaciones largas.
- Capacidades multilingues del modelo base, aunque la model card solo declara ingles para esta version.
- Inferencia sobre NPU Tensix de Tenstorrent mediante `ttnn` y `tensix-runner`.
- Carga alternativa en transformers con `device_map="auto"` y dtype bfloat16 para la carpeta BFP8.

## Casos de uso

- Analisis de documentos extensos: con 1 millon de tokens de contexto, el modelo puede procesar libros tecnicos, expedientes o bases de codigo completas en una sola pasada, algo inviable en modelos de contexto corto.
- Despliegue en hardware Tenstorrent: equipos con NPU Tensix pueden ejecutar un LLM de 14B en local sin GPU, usando las carpetas packed y `tensix-runner` para cargar los tiles directamente.
- Asistente de codigo en entornos con restricciones de GPU: la variante BFP8, con KL de 0,00197 frente a BF16, ofrece una degradacion minima para autocompletado y explicacion de codigo.
- Resumen y extraccion de informacion en corpus largos: la ventana de 1M permite resumir contratos o informes sin trocear el contenido, reduciendo perdida de contexto entre fragmentos.
- Prototipado de agentes conversacionales: la plantilla de chat y el ajuste Instruct permiten construir dialogos multi-turno con historial extenso.
- Evaluacion comparativa de cuantizacion: investigadores pueden usar las metricas KL publicadas y las carpetas BFP4/BFP8 para estudiar el impacto de la cuantizacion en block floating point sobre hardware NPU.

## Benchmarks y rendimiento

La model card no publica resultados en benchmarks estandar (MMLU, HumanEval, GSM8K). El autor proporciona unicamente divergencia KL media frente a BF16 sobre 16.184 posiciones de ingles y coreano:

| Variante | Formato | Tamano empaquetado (GB) | KL media vs BF16 |
|---|---|---|---|
| BFP4 | bfloat4_b + bfloat8_b + bf16 | 13,756 | 0,07850 |
| BFP4 packed | tiles Tensix | 13,764 | 0,07850 |
| BFP8 | bfloat8_b + bf16 | 17,154 | 0,00197 |
| BFP8 packed | tiles Tensix | 17,161 | 0,00197 |

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: BFP8 requiere aproximadamente 17,2 GB de almacenamiento de pesos; BFP4, unos 13,8 GB. La inferencia en transformers necesita ademas memoria para activaciones y cache KV, que crece con el contexto.
- Hardware objetivo: NPU Tensix de Tenstorrent, con `ttnn` y `tensix-runner` e4361257 o posterior.
- GPU: el modelo puede cargarse en transformers con `device_map="auto"` y bfloat16, por lo que cabe en GPUs con 24 GB o mas (RTX 4090, A100 40 GB, H100). En GPUs de 16 GB la variante BFP4 podria ajustarse, aunque no se confirma en la informacion disponible.
- Consumer GPU: si, en tarjetas de 24 GB como la RTX 4090 para BFP8, segun el tamano de pesos.
- Despliegue: transformers, `ttnn`, `tensix-runner` y scripts `pack_tensix.py` y `verify_grid.py` incluidos en el repo. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Xylolabs Qwen2.5-14B-Instruct-1M-Tensix-BFP8 | 14,77B | 1M | BFP4/BFP8 | Apache 2.0 | Tensix NPU, GPU |
| Qwen/Qwen2.5-14B-Instruct-1M | 14,77B | 1M | bf16 | Apache 2.0 | GPU |
| Qwen/Qwen2.5-14B-Instruct | 14,77B | 32.768 tokens (tipico) | bf16 | Apache 2.0 | GPU |

La ventaja diferencial frente al modelo base es el menor espacio en memoria y la compatibilidad con NPU Tensix, a costa de una divergencia KL medible. Frente a la version Instruct sin extension de contexto, esta variante mantiene la ventana de 1M. No se dispone de datos de rendimiento comparativo en benchmarks estandar.

## Limitaciones y advertencias

- La cuantizacion introduce divergencia respecto a BF16: KL media de 0,00197 en BFP8 y 0,07850 en BFP4, lo que puede degradar tareas sensibles a la precision.
- La model card declara solo ingles como idioma, aunque el modelo base es multilingue; el soporte real de otros idiomas no esta verificado en esta version.
- Riesgo de alucinacion inherente al modelo base, no evaluado en la informacion disponible.
- La ventana de 1M tokens implica un coste de memoria de cache KV elevado; no se han publicado cifras de VRAM para contextos largos.
- Las carpetas packed requieren `tensix-runner` e4361257 o posterior y hardware Tensix; no son portables a otros entornos sin conversion.
- Licencia Apache 2.0 permite uso comercial, pero se deben respetar los avisos del modelo base y el archivo NOTICE de los cambios.
- No se han publicado benchmarks estandar ni evaluaciones de sesgo en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-14B-Instruct-1M-Tensix-BFP8
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-14B-Instruct-1M
- Repositorio de codigo: https://github.com/XylolabsInc/tensix-bfp-gptq
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Blog Qwen2.5-1M: https://qwenlm.github.io/blog/qwen2.5-1m/
- Paper Qwen2.5-1M: arXiv:2501.15383
- BENCHMARKS.md: incluido en el repositorio de Hugging Face
