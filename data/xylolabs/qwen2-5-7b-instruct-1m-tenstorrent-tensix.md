# Xylolabs/Qwen2.5-7B-Instruct-1M-Tenstorrent-Tensix

## Resumen

Xylolabs/Qwen2.5-7B-Instruct-1M-Tenstorrent-Tensix es una cuantizacion de Qwen2.5-7B-Instruct-1M, el modelo instructivo de 7.000 millones de parametros de Alibaba Qwen con ventana de contexto extendida a 1 millon de tokens, adaptada especificamente para su ejecucion en aceleradores Tenstorrent Tensix (Blackhole y Wormhole) mediante el stack tt-metal/ttnn. El trabajo lo firma Xylolabs, un proyecto comunitario independiente no afiliado a Tenstorrent Inc., y publica los pesos en formato de tiles Tensix empaquetados.

El modelo resuelve un problema muy concreto: llevar un LLM de 7B con contexto de 1M a hardware de inferencia no-GPU con presupuesto de memoria reducido, aplicando cuantizacion en bloque de punto flotante (block floating point, BFP) con los formatos nativos bfloat4_b y bfloat8_b del Tensix. Se ofrecen dos variantes empaquetadas: BFP4 (MLP en bfloat4_b, atencion en bfloat8_b, resto en bf16, 6,269 GB) y BFP8 (atencion y MLP en bfloat8_b, resto en bf16, 9,121 GB), con divergencias medidas frente a BF16 de 0,03451 y 0,00154 en KL medio respectivamente.

Es relevante para desarrolladores que evaluan despliegues de LLM en silicio alternativo a NVIDIA/AMD: demuestra un pipeline completo de cuantizacion post-entrenamiento orientado a la disposicion de memoria de un NPU concreto (tiles Tensix), con herramientas de ejecucion y desempaquetado publicadas. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2.5), cuantizado en tiles Tensix |
| Parametros totales | 7.000 millones (modelo base Qwen2.5-7B-Instruct-1M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.000.000 tokens (heredada del modelo base) |
| Tipos de cuantizacion | bfloat4_b, bfloat8_b (block floating point), bf16 para capas residuales |
| Idiomas soportados | en (etiqueta de la model card; el modelo base Qwen2.5 soporta multiples idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | Tiles Tensix empaquetados (tensix_pack.json, quant4.json); safetensors en el repo |
| Tamano del repo | 13,2 GB |
| Variante BFP4 | 6,269 GB empaquetado; KL medio 0,03451 frente a BF16 |
| Variante BFP8 | 9,121 GB empaquetado; KL medio 0,00154 frente a BF16 |
| Hardware objetivo | Tenstorrent Tensix (Blackhole, Wormhole) via tt-metal/ttnn |
| Herramienta de ejecucion | tensix-runner (commit e4361257 o superior) |
| Herramienta de cuantizacion/desempaquetado | tensix-bfp-gptq |

## Arquitectura y entrenamiento

El modelo base Qwen2.5-7B-Instruct-1M es un transformer denso de 7.000 millones de parametros entrenado por Alibaba Qwen, con ajuste instructivo y una ventana de contexto extendida a 1 millon de tokens mediante tecnicas de escalado de contexto (RoPE con factores de escala y entrenamiento en secuencias largas). Los detalles exactos de composicion del dataset, numero de tokens de entrenamiento y si hubo RLHF/DPO no se especifican en la informacion proporcionada; corresponden al modelo base y no a esta cuantizacion.

La contribucion de Xylolabs es exclusivamente de cuantizacion post-entrenamiento: aplica block floating point con formatos nativos del Tensix (bfloat4_b, bfloat8_b) usando un procedimiento tipo GPTQ (el repo se llama tensix-bfp-gptq). La asignacion de precision es selectiva: en BFP4, las capas MLP van en bfloat4_b, la atencion en bfloat8_b y el resto en bf16; en BFP8, atencion y MLP van en bfloat8_b y el resto en bf16. Los pesos se almacenan como tiles Tensix empaquetados para que el runtime tt-metal/ttnn los cargue directamente sin reordenaciones costosas. La calidad de la cuantizacion se evalua con divergencia KL media frente a BF16 sobre 16.184 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano).

## Capacidades

- Generacion de texto en ingles con calidad cercana al modelo base en BFP8 y degradacion moderada en BFP4.
- Razonamiento multi-paso y seguimiento de instrucciones, heredados de Qwen2.5-7B-Instruct.
- Generacion de codigo y matematicas, segun las capacidades del modelo base Qwen2.5-7B-Instruct.
- Contexto largo de hasta 1 millon de tokens, apto para resumen y recuperacion sobre documentos extensos.
- Soporte de tool calling / function calling segun el formato de chat de Qwen2.5-Instruct (no se documenta en la model card de la cuantizacion).
- Capacidades multilingues del modelo base (Qwen2.5 cubre decenas de idiomas), aunque la model card etiqueta solo "en".
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito en la informacion disponible.

## Casos de uso

- Inferencia en aceleradores Tenstorrent: despliegue de un LLM instructivo de 7B en placas Blackhole o Wormhole usando tensix-runner, aprovechando los formatos BFP nativos para reducir el uso de memoria del NPU.
- Procesamiento de documentos largos: analisis, resumen y preguntas sobre contratos, informes o bases de codigo de cientos de miles de tokens gracias a la ventana de 1M del modelo base.
- Asistentes de codigo en entornos con hardware no-GPU: generacion y explicacion de codigo en pipelines internos donde se prefiere silicio Tenstorrent por consumo o disponibilidad.
- Evaluacion de cuantizacion en produccion: uso de las dos variantes (BFP4 y BFP8) para medir el compromiso entre huella de memoria (6,3 GB frente a 9,1 GB) y fidelidad (KL 0,0345 frente a 0,0015) antes de fijar una configuracion.
- Chatbot de atencion al cliente con contexto acumulado: conversaciones multi-turno con historial extenso, aprovechando el contexto de 1M y el ajuste instructivo del base.
- Investigacion en cuantizacion BFP: referencia reproducible para estudiar el impacto de bfloat4_b y bfloat8_b en capas MLP y de atencion, con metricas KL publicadas sobre ingles y coreano.
- Generacion aumentada por recuperacion (RAG) sobre corpus grandes: insercion de muchos fragmentos recuperados en un unico prompt sin truncar.

## Benchmarks y rendimiento

La model card publica unicamente metricas de fidelidad de cuantizacion (divergencia KL media frente a BF16 sobre 16.184 posiciones de WikiText-2 test y Wikipedia en coreano):

| Variante | Formatos | Tamano empaquetado (GB) | KL medio vs BF16 |
|---|---|---|---|
| Xylolabs BFP4 | MLP bfloat4_b; atencion bfloat8_b; resto bf16 | 6,269 | 0,03451 |
| Xylolabs BFP8 | Atencion y MLP bfloat8_b; resto bf16 | 9,121 | 0,00154 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card remite a un archivo BENCHMARKS.md del repositorio para comparativas adicionales, no incluido en los datos proporcionados.

## Requisitos de hardware

- Hardware objetivo: NPUs Tenstorrent Tensix (Blackhole y Wormhole); no es un modelo para GPU NVIDIA/AMD en su formato empaquetado.
- Huella de memoria: 6,269 GB para BFP4 y 9,121 GB para BFP8 en pesos empaquetados, mas memoria de activaciones y KV cache; con contexto de 1M tokens la KV cache domina el consumo y no se documenta su tamano.
- No cabe en GPU de consumo en formato Tensix; para GPU habria que desempaquetar a BF16 con tensix-bfp-gptq y usar el modelo base Qwen2.5-7B-Instruct-1M (aproximadamente 15 GB en BF16, o menos con cuantizaciones GGUF del base).
- Opciones de despliegue: tensix-runner (commit e4361257 o superior) sobre tt-metal/ttnn; tt-forge aparece como tag del repo.
- Desempaquetado a BF16: python -m tensix_bfp.packed unpack con tensix-bfp-gptq.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen2.5-7B-Instruct-1M-Tenstorrent-Tensix (BFP4/BFP8) | 7B | 1M | Tiles Tensix (bfloat4_b/bfloat8_b); NPU Tenstorrent | Apache 2.0 | Hugging Face, 112 descargas |
| Qwen/Qwen2.5-7B-Instruct-1M (base) | 7B | 1M | safetensors BF16; GPU/CPU | Apache 2.0 | Hugging Face, ampliamente usado |
| Qwen2.5-7B-Instruct (sin 1M) | 7B | 128K | safetensors, GGUF; GPU/CPU | Apache 2.0 | Hugging Face |
| Cuantizaciones GGUF de Qwen2.5-7B-Instruct-1M (p. ej. Q4_K_M) | 7B | 1M | GGUF; llama.cpp en CPU/GPU | Apache 2.0 | Comunidad |

La diferencia clave frente a las alternativas es el backend: esta cuantizacion solo es directamente ejecutable en NPUs Tenstorrent, mientras que el base y las GGUF cubren GPU y CPU. En fidelidad, BFP8 (KL 0,00154) es practicamente indistinguible de BF16; BFP4 (KL 0,03451) sacrifica mas calidad a cambio de un 31 % menos de memoria empaquetada.

## Limitaciones y advertencias

- Dependencia de hardware: los pesos empaquetados solo se cargan con tensix-runner sobre Tensix; no son utilizables directamente en vLLM, llama.cpp, Ollama o TGI.
- Requiere una version minima concreta de tensix-runner (e4361257 o superior); versiones anteriores pueden no interpretar los tiles.
- La variante BFP4 introduce una divergencia KL de 0,03451 frente a BF16, que puede degradar tareas sensibles a precision (matematicas, codigo, hechos raros); BFP8 es la opcion conservadora.
- La metrica KL se midio solo sobre 16.184 posiciones de ingles y coreano; no hay evaluacion de tareas ni de contextos cercanos a 1M tokens.
- La model card etiqueta el idioma como "en" aunque el base es multilingue; el soporte real de otros idiomas tras la cuantizacion no esta verificado.
- Riesgo de alucinacion inherente al modelo base Qwen2.5-7B-Instruct, no mitigado por la cuantizacion.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- Licencia Apache 2.0 con cambios documentados en NOTICE; el uso comercial esta permitido, pero conviene revisar el NOTICE por si impone atribuciones adicionales.
- Con 112 descargas y 0 likes, el modelo tiene muy poca validacion comunitaria; conviene probarlo en el caso de uso concreto antes de adoptarlo en produccion.
- El contexto de 1M tokens implica un consumo de KV cache muy elevado que no se cuantifica en la informacion disponible; el presupuesto de memoria del NPU puede limitar la longitud efectiva.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-7B-Instruct-1M-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct-1M
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks del autor: https://huggingface.co/Xylolabs/Qwen2.5-7B-Instruct-1M-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
