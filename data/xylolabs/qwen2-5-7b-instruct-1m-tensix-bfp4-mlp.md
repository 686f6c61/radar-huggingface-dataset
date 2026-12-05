# Xylolabs/Qwen2.5-7B-Instruct-1M-Tensix-BFP4-MLP

## Resumen

Qwen2.5-7B-Instruct-1M-Tensix-BFP4-MLP es una cuantizacion del modelo Qwen2.5-7B-Instruct-1M de Alibaba Qwen, adaptada por Xylolabs para su ejecucion en aceleradores NPU Tenstorrent Tensix. El modelo base es un transformer decoder-only de 7.615.616.512 parametros (7,6 mil millones) con una ventana de contexto extendida hasta 1 millon de tokens, disenado originalmente para generacion de texto, razonamiento e instrucciones en ingles.

La contribucion de Xylolabs no es un nuevo modelo, sino un pipeline de cuantizacion en formato block floating point (BFP) compatible con el stack ttnn/tt-metal de Tenstorrent. Concretamente, esta variante aplica bfloat4_b a las capas MLP y bfloat8_b a la atencion, manteniendo el resto en bf16, lo que reduce el peso empaquetado a 6,262 GB frente a los 15,23 GB del BF16 original. El resultado es un modelo que puede desplegarse en hardware Tensix con una degradacion de calidad medida (KL medio de 0,03451 frente a BF16).

Es relevante ahora porque el ecosistema de NPUs alternativas a GPU esta creciendo y la disponibilidad de pesos cuantizados especificos para Tensix es escasa. Este repositorio ofrece una ruta concreta para ejecutar un modelo de contexto largo en hardware Tenstorrent, con scripts de empaquetado y verificacion incluidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5), cuantizado en block floating point para Tensix |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | hasta 1.000.000 tokens (heredado del modelo base Qwen2.5-7B-Instruct-1M) |
| Tipos de cuantizacion | bfloat4_b (MLP), bfloat8_b (atencion y MLP en variante bfp8), bf16 para el resto; tambien disponible Q4_K_M via llama.cpp en el modelo base |
| Idiomas soportados | en (segun la model card); el modelo base Qwen2.5 soporta multiples idiomas, pero esta ficha declara solo ingles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (empaquetados en carpetas bfp4/ y bfp8/), con utilidades pack_tensix.py y verify_grid.py |

## Arquitectura y entrenamiento

El modelo base Qwen2.5-7B-Instruct-1M es un transformer decoder-only denso de 7,6 mil millones de parametros, afinado con instrucciones y con extension de contexto hasta 1 millon de tokens mediante tecnicas de atencion eficiente descritas en el informe tecnico Qwen2.5-1M (arXiv:2501.15383). No se dispone en la informacion proporcionada de detalles sobre el numero exacto de tokens de entrenamiento ni de la composicion del dataset.

La innovacion de esta variante reside en la cuantizacion post-entrenamiento en formato block floating point, implementada por Xylolabs en el repositorio tensix-bfp-gptq. Se ofrecen dos carpetas: bfp4/ (MLP en bfloat4_b, atencion en bfloat8_b, resto bf16) y bfp8/ (atencion y MLP en bfloat8_b, resto bf16). La model card reporta la divergencia KL respecto a BF16 medida sobre 16.184 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano): 0,03451 para bfp4, 0,00154 para bfp8 y 0,03061 para Q4_K_M de llama.cpp. Los scripts pack_tensix.py y verify_grid.py permiten empaquetar matrices individuales y verificar el round-trip en dispositivo Tensix.

## Capacidades

- Generacion de texto e instrucciones en ingles, heredadas del modelo base Qwen2.5-7B-Instruct-1M.
- Razonamiento multi-paso y respuesta a instrucciones complejas.
- Generacion de codigo y matematicas (capacidades propias de la familia Qwen2.5 Instruct).
- Contexto largo de hasta 1 millon de tokens, adecuado para documentos extensos y conversaciones multi-turno prolongadas.
- Soporte de chat template mediante apply_chat_template del tokenizador.
- Capacidades multilingues del modelo base (aunque la model card declara solo ingles).
- No se documenta en la informacion proporcionada soporte explicito de tool calling, vision, audio ni modo thinking para esta variante cuantizada.

## Casos de uso

- Analisis de documentos extensos: el contexto de hasta 1 millon de tokens permite procesar libros, expedientes o bases de codigo completas en una sola pasada, sin fragmentacion.
- Despliegue en hardware Tenstorrent: la carpeta bfp4/ esta pensada para ejecutarse en NPUs Tensix mediante ttnn, con un peso empaquetado de 6,262 GB que encaja en la memoria de estos aceleradores.
- Prototipado de inferencia en entornos con restricciones de memoria: la variante bfp8/ ofrece una divergencia KL muy baja (0,00154) con 9,114 GB, util cuando se prioriza fidelidad sobre compresion.
- Generacion de codigo en pipelines internos: el modelo base soporta instrucciones de programacion; esta variante permite integrarlo en flujos sobre hardware Tensix.
- Resumen y extraccion de informacion en corpus largos: combinacion de contexto de 1M tokens con cuantizacion bfp4 para tareas de recuperacion y sintesis sobre grandes volumenes de texto.
- Investigacion en cuantizacion: el repositorio incluye scripts de empaquetado y verificacion que sirven como referencia para estudiar el impacto de bfloat4_b/bfloat8_b en modelos transformer.
- Evaluacion comparativa de hardware: permite medir latencia y throughput de un modelo de 7B en NPUs Tensix frente a GPU, usando los formatos empaquetados.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.). Si aporta metricas de fidelidad de cuantizacion:

| Carpeta / formato | Tamano empaquetado (GB) | KL medio a BF16 |
|---|---|---|
| bfp4/ (MLP bfloat4_b, atencion bfloat8_b) | 6,262 | 0,03451 |
| bfp8/ (atencion y MLP bfloat8_b) | 9,114 | 0,00154 |
| BF16 (Qwen2.5-7B-Instruct-1M) | 15,23 | 0 |
| Q4_K_M (llama.cpp) | 4,683 | 0,03061 |

La KL se calcula sobre 16.184 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano). No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 6,262 GB para bfp4/, 9,114 GB para bfp8/ y 15,23 GB para BF16.
- Hardware objetivo: NPUs Tenstorrent Tensix, con el stack ttnn/tt-metal y tt-forge.
- GPU consumer: los pesos en safetensors pueden cargarse en GPU con transformers (dtype bfloat16 y device_map auto), pero la cuantizacion BFP solo se aprovecha en Tensix; en GPU se cargaria como bf16.
- Opciones de despliegue: transformers (carga directa), ttnn para empaquetado y ejecucion en Tensix; no se documenta soporte de vLLM, TGI ni Ollama para esta variante.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Herramientas incluidas: pack_tensix.py y verify_grid.py para empaquetar matrices y verificar el round-trip en dispositivo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / hardware |
|---|---|---|---|---|
| Xylolabs/Qwen2.5-7B-Instruct-1M-Tensix-BFP4-MLP | 7,6B | 1M tokens | Apache 2.0 | BFP4/BFP8 para Tensix |
| Qwen/Qwen2.5-7B-Instruct-1M (base) | 7,6B | 1M tokens | Apache 2.0 | BF16 safetensors, GPU |
| Qwen2.5-7B-Instruct (sin 1M) | 7,6B | 128K tokens (tipico) | Apache 2.0 | BF16, GGUF, etc. |
| Q4_K_M del base via llama.cpp | 7,6B | 1M tokens | Apache 2.0 | GGUF, CPU/GPU |

La ventaja de esta variante es la integracion con Tensix y el menor peso empaquetado; su limitacion es que no aporta mejoras de calidad frente al base y depende de hardware especifico.

## Limitaciones y advertencias

- Solo se declara soporte de ingles en la model card, aunque el modelo base es multilingue.
- La cuantizacion bfp4 introduce una divergencia KL de 0,03451 frente a BF16, superior a la de bfp8 (0,00154); puede degradar tareas sensibles a precision.
- Riesgo de alucinacion inherente al modelo base Qwen2.5-7B-Instruct-1M, no mitigado por la cuantizacion.
- La cuantizacion BFP esta pensada para hardware Tensix; en GPU se carga como bf16 y se pierde la ventaja de compresion.
- No se documentan resultados de benchmarks de tareas, por lo que la calidad real en produccion debe validarse empiricamente.
- La licencia Apache 2.0 se hereda del modelo base; los cambios estan listados en NOTICE.
- El repositorio tiene un numero bajo de descargas (170) y cero likes, lo que sugiere poca validacion comunitaria.
- No se documenta soporte de tool calling ni de agentes para esta variante.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-7B-Instruct-1M-Tensix-BFP4-MLP
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct-1M
- Repositorio de codigo tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Blog Qwen2.5-1M: https://qwenlm.github.io/blog/qwen2.5-1m/
- Paper Qwen2.5-1M: https://arxiv.org/abs/2501.15383
- Licencia: https://huggingface.co/Xylolabs/Qwen2.5-7B-Instruct-1M-Tenstorrent-Tensix/blob/main/LICENSE
