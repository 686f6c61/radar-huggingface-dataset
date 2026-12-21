# Xylolabs/kanana-2-30b-a3b-instruct-2601-NVFP4

## Resumen

`Xylolabs/kanana-2-30b-a3b-instruct-2601-NVFP4` es una version cuantizada en NVFP4 (4 bits, formato de punto flotante de NVIDIA) del modelo instructivo `kakaocorp/kanana-2-30b-a3b-instruct-2601`, desarrollado por Kakao Corp. y cuantizado por Xylolabs. El modelo original pertenece a la familia Kanana-2, disenada especificamente para IA agentica con enfasis en tool calling, seguimiento de instrucciones complejas y razonamiento logico.

La arquitectura es un transformer MoE (Mixture of Experts) con MLA (Multi-head Latent Attention), 30.000 millones de parametros totales y solo 3.000 millones activos por token, lo que permite alto throughput con un coste computacional reducido. Soporta una longitud de contexto nativa de 32.768 tokens y 6 idiomas (coreano, ingles, japones, chino, tailandes y vietnamita).

La relevancia de esta ficha concreta radica en la cuantizacion NVFP4: reduce el peso del repositorio a 18,0 GB, lo que facilita el despliegue en GPUs con menos memoria que la version BF16, manteniendo una divergencia KL media de 0,08907 frente al modelo de referencia en configuracion W4A16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con MLA (Multi-head Latent Attention), tipo `deepseek_v3` |
| Parametros totales | 30B |
| Parametros activos | 3B (128 expertos, 6 seleccionados, 2 compartidos, 48 capas, 1 capa densa) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | NVFP4 (W4A16 y W4A4), cuantizacion de 4 bits con `modelopt_fp4` |
| Idiomas soportados | Coreano, ingles, japones, chino, tailandes y vietnamita |
| Licencia | Kanana License (`license: other`, `kanana-license`) |
| Formato de pesos | safetensors (repo de 18,0 GB) |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura MoE con MLA: 48 capas, de las cuales solo 1 es densa, 128 expertos con 6 seleccionados por token y 2 expertos compartidos. El vocabulario es de 128.256 tokens, con un tokenizador entrenado especificamente para los 6 idiomas soportados, con una mejora declarada de mas del 30 % en eficiencia de tokenizacion para coreano. El modelo base fue entrenado por Kakao Corp. con datos que, segun la model card, no incluyen datos de usuarios de Kakao.

La variante cuantizada de Xylolabs aplica NVFP4 mediante `modelopt_fp4` sobre los pesos del checkpoint instructivo (`4a781fe502`). Se ofrecen dos configuraciones: W4A16 (pesos en 4 bits, activaciones en 16 bits) y W4A4 (pesos y activaciones en 4 bits). La evaluacion de fidelidad se realizo en una unica GPU NVIDIA H200 tomando el modelo BF16 como referencia, sobre 80 fragmentos de WikiText-2, 35 fragmentos sinteticos de chat y 39 fragmentos de prosa reservados, a 512 tokens.

## Capacidades

- Generacion de texto conversacional en modo instruct.
- Razonamiento logico y resolucion de problemas complejos (la familia incluye una variante thinking separada).
- Tool calling y function calling, con enfasis declarado en IA agentica.
- Seguimiento de instrucciones complejas y razonamiento multi-paso para agentes.
- Soporte multilingue en 6 idiomas: coreano, ingles, japones, chino, tailandes y vietnamita.
- Contexto largo de hasta 32.768 tokens para documentos extensos y conversaciones multi-turno.
- Compatible con `text-generation-inference` y `endpoints_compatible`.

## Casos de uso

- Atencion al cliente automatizada en coreano y otros idiomas asiaticos: el modelo gestiona conversaciones multi-turno con hasta 32.768 tokens de contexto, suficiente para mantener el historial completo de una sesion y consultar bases de conocimiento extensas sin truncar.
- Agentes con tool calling en produccion: la arquitectura MoE con 3B parametros activos permite ejecutar bucles de razonamiento y llamadas a funciones con alto throughput, adecuado para orquestadores que invocan APIs externas en varios pasos.
- Generacion de codigo asistida: el modelo puede integrarse en pipelines de CI/CD o asistentes de IDE mediante function calling, con la ventaja de la cuantizacion NVFP4 para reducir el coste de inferencia en GPUs de centro de datos.
- Procesamiento de documentos largos multilingues: con 32.768 tokens de contexto y tokenizador optimizado para coreano, es adecuado para resumen, extraccion de entidades y QA sobre contratos o informes en varios idiomas.
- Razonamiento sobre problemas matematicos y logicos: la variante instructiva resuelve tareas de razonamiento paso a paso, y la familia dispone de un checkpoint thinking para problemas de mayor dificultad.
- Despliegue en entornos con VRAM limitada: al ocupar 18,0 GB en NVFP4, el modelo cabe en GPUs de 24 GB (como la RTX 4090) en configuracion W4A16, abriendo casos de uso de inferencia local o en nodos de borde con GPU.
- Traduccion y localizacion entre los 6 idiomas soportados: el tokenizador especifico y el entrenamiento multilingue permiten tareas de traduccion y adaptacion de contenido con mejor eficiencia de tokens.

## Benchmarks y rendimiento

La model card de la cuantizacion proporciona metricas de fidelidad frente al modelo BF16 de referencia (evaluadas en una H200, 512 tokens):

| Cuantizacion | Tamano | WikiText-2 KL | Chat KL | Held-out KL | Mean KL | Top-1 | Answers |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 (W4A16) | 18,03 GB | 0,07556 | 0,08361 | 0,10804 | 0,08907 | 88,45 % | 7/7 |
| Xylolabs NVFP4 (W4A4) | 18,03 GB | 0,17532 | 0,22419 | 0,22853 | 0,20935 | 82,72 % | 6/7 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible; la model card original de Kanana-2 incluye una tabla de evaluacion del modelo base que aparece truncada en los datos proporcionados.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 18 GB solo para pesos en NVFP4; con overhead de KV cache y activaciones, se recomienda al menos 24 GB para contexto moderado y 32 GB o mas para contexto completo de 32.768 tokens.
- GPU recomendadas: NVIDIA H200 (usada en la evaluacion de fidelidad), H100, A100 80 GB; en consumer, RTX 4090 (24 GB) puede ejecutar el modelo con contexto reducido.
- Cabe en GPU consumer: si, en RTX 4090 (24 GB) con margen ajustado; en GPUs de 16 GB no es viable en NVFP4.
- Opciones de despliegue: vLLM con `--quantization modelopt_fp4` (comando documentado en la model card), text-generation-inference y transformers. La cuantizacion NVFP4 requiere soporte de kernels FP4 en hardware NVIDIA Blackwell o compatible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; la arquitectura MoE con 3B parametros activos sugiere alto throughput, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs kanana-2-30b-a3b-instruct-2601-NVFP4 | 30B | 3B | 32.768 | Kanana License | Hugging Face (cuantizado) |
| kakaocorp/kanana-2-30b-a3b-instruct-2601 | 30B | 3B | 32.768 | Kanana License | Hugging Face (BF16) |
| kakaocorp/kanana-2-30b-a3b-thinking-2601 | 30B | 3B | 32.768 | Kanana License | Hugging Face (variante thinking) |

La comparativa con modelos de otros fabricantes (por ejemplo, MoE de 30B con 3B activos de otras familias) no esta disponible en la informacion proporcionada. La diferencia clave frente al modelo base es el formato: NVFP4 reduce el tamano a 18,0 GB y permite despliegue en GPUs de menor memoria, a cambio de una divergencia KL media de 0,08907 (W4A16) respecto al BF16.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al estar entrenado principalmente con datos en coreano e ingles, puede presentar sesgos culturales y linguisticos hacia esos idiomas.
- Riesgo de alucinacion: el modelo es de tipo instructivo y no incorpora mecanismos de verificacion factual; en tareas de razonamiento o generacion de codigo puede producir contenido incorrecto con alta confianza.
- Limitaciones de contexto e idioma: el contexto maximo es de 32.768 tokens; fuera de los 6 idiomas soportados el rendimiento puede degradarse notablemente. La cuantizacion W4A4 presenta mayor divergencia (Mean KL 0,20935) que W4A16 (0,08907), por lo que se recomienda W4A16 para tareas sensibles a la precision.
- Restricciones de licencia: la Kanana License (`license: other`) debe revisarse antes de uso comercial; no se garantiza compatibilidad con licencias permisivas como Apache 2.0 o MIT.
- Caveats para produccion: la cuantizacion NVFP4 requiere hardware y kernels especificos (NVIDIA Blackwell o soporte `modelopt_fp4` en vLLM); no funcionara en GPUs sin soporte FP4. El repo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de estabilidad en produccion.
- La model card indica que no se usaron datos de usuarios de Kakao en el entrenamiento, pero no detalla la composicion completa del dataset ni los procesos de RLHF/DPO.

## Enlaces

- Modelo cuantizado: https://huggingface.co/Xylolabs/kanana-2-30b-a3b-instruct-2601-NVFP4
- Modelo base: https://huggingface.co/kakaocorp/kanana-2-30b-a3b-instruct-2601
- Repositorio de cuantizacion Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Coleccion Kanana-2: https://huggingface.co/collections/kakaocorp/kanana-2
- Blog de pre-entrenamiento: https://tech.kakao.com/posts/807
- Blog de post-entrenamiento: https://tech.kakao.com/posts/808
- Blog teaser: https://tech.kakao.com/posts/804
- Checkpoint base: https://huggingface.co/kakaocorp/kanana-2-30b-a3b-base-2601
- Checkpoint mid: https://huggingface.co/kakaocorp/kanana-2-30b-a3b-mid-2601
- Checkpoint thinking: https://huggingface.co/kakaocorp/kanana-2-30b-a3b-thinking-2601
- Benchmarks detallados: https://huggingface.co/Xylolabs/kanana-2-30b-a3b-instruct-2601-NVFP4/blob/main/BENCHMARKS.md
- CSV de precision por tamano: https://huggingface.co/Xylolabs/kanana-2-30b-a3b-instruct-2601-NVFP4/blob/main/accuracy-by-size.csv
