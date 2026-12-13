# Xylolabs/Ministral-3-14B-Instruct-2512-Tenstorrent-Tensix

## Resumen

Ministral-3-14B-Instruct-2512-Tenstorrent-Tensix es una versión cuantizada del modelo mistralai/Ministral-3-14B-Instruct-2512-BF16, adaptada específicamente para su ejecución sobre aceleradores NPU de Tenstorrent (arquitecturas Tensix Wormhole y Blackhole). El trabajo lo firma Xylolabs, un estudio centrado en cuantización de bloques de coma flotante (BFP) para hardware no convencional, y se apoya en su cadena de herramientas tensix-bfp-gptq y tensix-runner. El resultado es un conjunto de pesos que ya no se sirve como un modelo genérico de Hugging Face, sino como artefactos empaquetados por formato para TT-NN, tt-metal y tt-forge.

El modelo hereda la arquitectura y capacidades del Ministral-3-14B-Instruct-2512 original de Mistral AI (14.000 millones de parámetros, transformer decoder-only con instrucciones afinadas y soporte multilingüe en once idiomas). La innovación de esta ficha es la cuantización selectiva: capas MLP en bfloat4_b, atención en bfloat8_b y el resto en bf16, con dos variantes (text-BFP4 y text-BFP8) que equilibran tamaño y fidelidad respecto al BF16 de referencia. Se elimina explícitamente la torre de visión y su proyector, por lo que el modelo es solo de texto.

Su relevancia actual es doble: por un lado, demuestra que modelos de 14B pueden servirse en NPUs de Tenstorrent con una degradación medible y acotada (KL medio de 0,01849 para BFP4 y 0,00046 para BFP8 frente a BF16); por otro, ofrece un camino reproducible para desplegar LLMs en hardware alternativo a GPU, con métricas de prefill y decodificación publicadas sobre Blackhole.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Ministral-3-14B-Instruct-2512) |
| Parametros totales | 14 000 millones (14B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | BFP4 (MLP bfloat4_b, atencion bfloat8_b, resto bf16) y BFP8 (atencion y MLP bfloat8_b, resto bf16) |
| Idiomas soportados | en, fr, es, de, it, pt, nl, zh, ja, ko, ar |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (empaquetados por carpeta: text-bfp4/, text-bfp8/) |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only de 14.000 millones de parámetros afinado para instrucciones, con tokenizador multilingüe y plantilla de chat propia. Sobre esa base, Xylolabs aplica una cuantización de bloques de coma flotante (block floating point) entrenada con GPTQ, materializada en dos exportaciones: text-BFP4 (MLP en bfloat4_b, atención en bfloat8_b y resto en bf16, 10,576 GB empaquetados) y text-BFP8 (atención y MLP en bfloat8_b, resto en bf16, 15,609 GB empaquetados). La torre de visión y su proyector se excluyen del empaquetado, de modo que el resultado es estrictamente texto.

La validación de fidelidad se hace por divergencia KL sobre 12.104 posiciones de texto en inglés y coreano (WikiText-2 test y Wikipedia en coreano), en formato plano y con plantilla de chat, con un límite de KL medio de 1,5 veces la referencia Q4_K_M. Los valores reportados son 0,01849 (BFP4) y 0,00046 (BFP8). En hardware Blackhole se verifica además que 32 tokens greedy coinciden con transformers sobre los mismos pesos y que las capas 0, 20 y 39 alcanzan un PCC de al menos 0,99996. No se documentan en la información disponible detalles sobre el dataset de preentrenamiento, número de tokens, RLHF/DPO ni innovaciones de decodificación especulativa del modelo base.

## Capacidades

- Generación de texto y razonamiento en once idiomas (en, fr, es, de, it, pt, nl, zh, ja, ko, ar).
- Seguimiento de instrucciones y conversación multi-turno mediante plantilla de chat.
- Generación de código y matemáticas (heredadas del modelo base Instruct; no se detallan métricas en esta ficha).
- Solo texto: la torre de visión y el proyector están excluidos del empaquetado.
- No se documenta soporte explícito de tool calling ni de function calling en la información proporcionada.
- No se documenta modo thinking, audio ni otras capacidades especiales.
- Ejecutable tanto en transformers (con dtype bfloat16) como en NPUs Tensix mediante tt-metal, TT-NN y tt-forge.

## Casos de uso

- Despliegue en NPUs Tenstorrent: servir el modelo en Wormhole o Blackhole usando las carpetas text-bfp4 o text-bfp8 con tt-metal y tt-transformers, aprovechando el prefill de 2.937 tok/s y la decodificación de 20,4 tok/s medidos en Blackhole para cargas de batch 1.
- Inferencia de bajo consumo: con 76,1 W de potencia de decodificación en Blackhole, el modelo es adecuado para entornos con restricciones energéticas donde una GPU no es viable.
- Asistentes conversacionales multilingües: la cobertura de once idiomas permite atender usuarios en español, francés, alemán, italiano, portugués, neerlandés, chino, japonés, coreano y árabe con un único modelo.
- Generación de código en pipelines internos: el modelo base Instruct permite autocompletar y explicar código; conviene validar la calidad tras la cuantización BFP4 antes de usarlo en producción.
- Prototipado en hardware alternativo: investigadores que evalúan NPUs pueden usar esta ficha como referencia reproducible de cuantización BFP con métricas KL publicadas.
- Sustitución de GPU en entornos edge o on-premise: el tamaño empaquetado de 10,576 GB (BFP4) facilita el despliegue en nodos con memoria limitada frente a los 15,609 GB de BFP8.
- Evaluación de fidelidad de cuantización: comparar text-BFP4 y text-BFP8 sobre el mismo prompt permite medir el impacto de la cuantización en tareas concretas antes de fijar un formato.

## Benchmarks y rendimiento

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2, un chip p300c, batch 1, decodificación trazada sin MTP, relojes de fábrica, media de 3 ejecuciones con tensix-runner 5fd3503 sobre TT-NN 0.83.0):

| Carpeta | Prefill pp512 (tok/s) | Primer token, prompt de 512 (ms) | Decode tg128 (tok/s) | Decode a profundidad 4096 (tok/s) | Potencia de decode (W) |
|---|---:|---:|---:|---:|---:|
| text-BFP8 | 2.937 | 174,3 | 20,4 | 19,6 | 76,1 |

Fidelidad respecto a BF16 (KL medio sobre 12.104 posiciones en inglés y coreano):

| Carpeta | Formatos | Tamano empaquetado (GB) | KL medio a BF16 |
|---|---|---:|---:|
| text-BFP4 | MLP bfloat4_b; atencion bfloat8_b; resto bf16 | 10,576 | 0,01849 |
| text-BFP8 | Atencion y MLP bfloat8_b; resto bf16 | 15,609 | 0,00046 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: NPUs Tenstorrent Tensix (Wormhole y Blackhole). No está pensado para GPU convencional, aunque puede cargarse en transformers con dtype bfloat16.
- Memoria en dispositivo: los pesos empaquetados ocupan 10,576 GB (BFP4) y 15,609 GB (BFP8) en disco; el consumo en DRAM del dispositivo no se detalla en la información disponible.
- GPU recomendadas: no aplica; el modelo está cuantizado para TT-NN, no para CUDA.
- ¿Cabe en GPU de consumo? No es el objetivo del empaquetado; la versión BF16 original podría cargarse en GPUs con suficiente VRAM, pero esta ficha no lo garantiza.
- Opciones de despliegue: tt-metal v0.81.1 con tt-transformers y `--use_hf_rope`, TT-NN 0.83.0, tt-forge, tensix-runner y los scripts pack_tensix.py y verify_grid.py incluidos en cada carpeta.
- Latencia y throughput: prefill de 2.937 tok/s y primer token en 174,3 ms para prompt de 512; decodificación de 20,4 tok/s a batch 1 y 19,6 tok/s a profundidad 4096, con 76,1 W en Blackhole.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Xylolabs Ministral-3-14B-Instruct-2512-Tenstorrent-Tensix (BFP4/BFP8) | 14B | no disponible | Apache-2.0 | Hugging Face, solo texto | Cuantizado para Tensix; KL 0,01849 (BFP4) y 0,00046 (BFP8); 10,576/15,609 GB |
| mistralai/Ministral-3-14B-Instruct-2512-BF16 | 14B | no disponible | Apache-2.0 | Hugging Face | Modelo base en BF16; incluye torre de visión; referencia de fidelidad |
| Ministral-3-14B-Instruct-2512 en Q4_K_M (referencia citada) | 14B | no disponible | Apache-2.0 | GGUF (formato habitual) | Usado como límite de KL (1,5x) en la validación de Xylolabs |
| Otros modelos 14B cuantizados para NPU | no disponible | no disponible | no disponible | no disponible | No se dispone de comparativas publicadas en la información proporcionada |

## Limitaciones y advertencias

- Solo texto: la torre de visión y el proyector están excluidos, por lo que no admite entradas de imagen.
- Cuantización BFP4 con KL medio de 0,01849: aceptable para muchas tareas, pero puede degradar razonamiento fino, matemáticas o código; conviene validar por caso de uso.
- Hardware específico: el empaquetado está pensado para Tensix (Wormhole, Blackhole); no es portable directamente a CUDA sin reconvertir.
- Requiere versiones concretas de software (tt-metal v0.81.1, TT-NN 0.83.0, `--use_hf_rope`); incompatibilidades de versión pueden romper la ejecución.
- Riesgo de alucinación inherente al modelo base; no se documentan mitigaciones adicionales en esta ficha.
- Sesgos: no se documentan evaluaciones de sesgo en la información disponible.
- Longitud de contexto no confirmada en la información proporcionada; verificar en la model card del modelo base antes de usarlo con prompts largos.
- Licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantías sobre el rendimiento en producción.
- El repositorio pesa 51,4 GB y contiene ambas carpetas; descargar solo la variante necesaria con `--include`.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Ministral-3-14B-Instruct-2512-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/mistralai/Ministral-3-14B-Instruct-2512-BF16
- Repositorio de código tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Documentación de Tenstorrent: https://docs.tenstorrent.com
- tt-metal: https://github.com/tenstorrent/tt-metal
- Benchmarks detallados: BENCHMARKS.md dentro del repositorio de Hugging Face
