# Xylolabs/Qwen3.5-9B-Tenstorrent-Tensix-BFP4

## Resumen

Qwen3.5-9B-Tenstorrent-Tensix-BFP4 es una cuantizacion del modelo multimodal Qwen/Qwen3.5-9B (9.653.104.368 parametros), desarrollada por Xylolabs, orientada especificamente a la inferencia sobre aceleradores Tenstorrent Tensix (arquitecturas Wormhole y Blackhole). El modelo base, de la familia Qwen3.5 del equipo Qwen, es un transformer multimodal de tipo image-text-to-text con capacidades de agente nativo; esta version traslada sus pesos a formatos de bloque de coma flotante (bfloat4_b y bfloat8_b) que las NPU Tensix pueden ejecutar de forma nativa a traves de la pila tt-metal y ttnn.

El problema que resuelve es la brecha entre los modelos abiertos de gran tamano y el hardware de inferencia no-GPU: los formatos habituales (BF16, FP8, GGUF) no se mapean de forma directa a las tiles de Tensix, y esta ficha proporciona pesos ya empaquetados en el layout de tile que el runtime espera. La cuantizacion se aplica a las capas de atencion, DeltaNet y MLP, manteniendo el resto en bf16/float32, con una perdida medida en KL respecto a BF16 de 0,03473 para BFP4 y 0,00074 para BFP8.

Es relevante ahora porque el ecosistema Tenstorrent esta ganando traccion como alternativa de inferencia de bajo consumo, y este repositorio demuestra un flujo completo de cuantizacion (GPTQ sobre bloques BFP) con verificacion tensor a tensor y scripts de empaquetado reproducibles. El repositorio ocupa 46,4 GB e incluye cuatro variantes de pesos (BFP4, BFP4 empaquetado, BFP8 y BFP8 empaquetado).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con capas DeltaNet (hibrido atencion/estado), segun el modelo base Qwen3.5-9B |
| Parametros totales | 9.653.104.368 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (la demo de tt-metal menciona una variante "traced_128k", lo que sugiere soporte de hasta 128k tokens, sin confirmacion explicita) |
| Tipos de cuantizacion | BFP4 (bfloat4_b) y BFP8 (bfloat8_b) sobre atencion, DeltaNet y MLP; resto en bf16/float32; versiones empaquetadas en tiles Tensix |
| Idiomas soportados | no disponible (los benchmarks KL cubren ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (indexados), con carpetas bfp4/, bfp4-packed/, bfp8/, bfp8-packed/; compatible con transformers y con ttnn |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-9B es un transformer multimodal de la familia Qwen3.5, disenado para agentes multimodales nativos. La model card de esta cuantizacion menciona explicitamente capas de atencion, DeltaNet y MLP como los modulos cuantizados, lo que confirma una arquitectura hibrida que combina atencion clasica con capas DeltaNet (mecanismo de estado lineal). El pipeline declarado es image-text-to-text, por lo que el modelo procesa entradas de imagen y texto.

El proceso de cuantizacion de Xylolabs (repositorio tensix-bfp-gptq) aplica GPTQ sobre formatos de bloque de coma flotante, agrupando pesos en bloques con exponente compartido, que es el formato nativo de las tiles de Tensix. La validacion se realiza midiendo la divergencia KL frente a BF16 sobre 16.312 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano), tanto en texto plano como con la plantilla de chat, con un limite de KL medio de 1,5 veces la referencia Q4_K_M. No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base ni sobre si se aplico RLHF o DPO en esta version.

## Capacidades

- Generacion de texto y razonamiento multi-turno, heredadas del modelo base Qwen3.5-9B.
- Procesamiento de imagen y texto (pipeline image-text-to-text), con capacidad de responder preguntas sobre imagenes.
- Generacion de codigo y matematicas, segun las capacidades declaradas de la familia Qwen3.5.
- Soporte de tool calling y function calling, coherente con el enfoque de agentes nativos del modelo base.
- Razonamiento multi-paso y uso como agente, con plantilla de chat integrada.
- Capacidades multilingues: los benchmarks de calibracion cubren ingles y coreano; el conjunto completo de idiomas no esta documentado en esta ficha.
- Inferencia nativa en NPU Tenstorrent Tensix mediante tt-metal y ttnn, con formatos BFP4 y BFP8.
- Compatibilidad con transformers para ejecucion en GPU/CPU usando los pesos sin empaquetar (bfp4/, bfp8/).

## Casos de uso

- Inferencia en aceleradores Tenstorrent: el caso principal. Los pesos empaquetados en tiles (bfp4-packed/, bfp8-packed/) se cargan directamente con tensix-runner y permiten ejecutar el modelo en Wormhole o Blackhole sin conversion adicional, reduciendo el consumo energetico frente a GPU.
- Despliegue de bajo coste en produccion: la variante BFP4 ocupa 7,962 GB empaquetados (9,374 GB en la version packed), lo que permite servir un modelo de 9,6 mil millones de parametros en un unico dispositivo Tensix con una perdida de KL de 0,03473, aceptable para tareas de generacion general.
- Atencion al cliente multimodal: el pipeline image-text-to-text permite gestionar conversaciones multi-turno con contexto largo y entradas de imagen (capturas, documentos escaneados), usando la plantilla de chat del modelo base.
- Asistente de codigo en pipelines de CI/CD: con soporte de tool calling, el modelo puede integrarse en flujos de revision de codigo o generacion de parches, ejecutandose en hardware Tensix para descargar las GPU del equipo de desarrollo.
- Investigacion en cuantizacion: el repositorio incluye scripts (pack_tensix.py, verify_grid.py) y metricas KL comparativas entre BFP4 y BFP8, lo que lo convierte en un banco de pruebas para estudiar el impacto de la cuantizacion de bloque en modelos multimodales.
- Evaluacion de agentes multimodales: al ser un modelo de 9B con vision y tool calling, sirve para prototipar agentes que combinan percepcion visual y ejecucion de herramientas en entornos con restricciones de energia.
- Prototipado en transformers: la carpeta bfp4/ sin empaquetar se carga con AutoModelForCausalLM y dtype bfloat16, permitiendo validar el modelo en GPU convencional antes de desplegarlo en Tensix.

## Benchmarks y rendimiento

La model card proporciona unicamente metricas de divergencia KL respecto a BF16, no resultados de tareas estandar (MMLU, HumanEval, GSM8K).

| Variante | Formato | Tamano empaquetado (GB) | KL medio a BF16 |
|---|---|---|---|
| Xylolabs BFP4 (bfp4/) | Atencion, DeltaNet y MLP en bfloat4_b; resto bf16/float32 | 7,962 | 0,03473 |
| Xylolabs BFP4 packed (bfp4-packed/) | Igual que bfp4/, almacenado en tiles Tensix | 9,374 | 0,03473 |
| Xylolabs BFP8 (bfp8/) | Atencion, DeltaNet y MLP en bfloat8_b; resto bf16/float32 | 11,422 | 0,00074 |
| Xylolabs BFP8 packed (bfp8-packed/) | Igual que bfp8/, almacenado en tiles Tensix | 12,833 | 0,00074 |

El KL se mide sobre 16.312 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano), en texto plano y con plantilla de chat, con un limite de 1,5 veces la referencia Q4_K_M. No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: la variante BFP4 empaquetada ocupa 9,374 GB en disco y la BFP8 empaquetada 12,833 GB; el modelo completo en bf16 requeriria aproximadamente 19,3 GB solo de pesos.
- Hardware objetivo: NPU Tenstorrent Tensix, arquitecturas Wormhole y Blackhole, con la pila tt-metal (probado con v0.81.1) y ttnn.
- GPU convencionales: la carpeta bfp4/ sin empaquetar se puede cargar con transformers y device_map="auto" en GPU con al menos ~10-12 GB de memoria efectiva para BFP4; no se documentan requisitos minimos exactos.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Despliegue: tensix-runner (commit 1cd8d64 o posterior) para pesos empaquetados; tt-metal con la demo models/demos/blackhole/qwen36/demo/text_demo.py; transformers para los pesos sin empaquetar.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato/hardware | Licencia |
|---|---|---|---|---|
| Xylolabs/Qwen3.5-9B-Tenstorrent-Tensix-BFP4 | 9,65B | no disponible | BFP4/BFP8 para Tensix; safetensors | Apache 2.0 |
| Qwen/Qwen3.5-9B (base) | 9,65B | no disponible | BF16; transformers | Apache 2.0 |
| Qwen3.5-9B-Tenstorrent-Tensix (BFP8, repo anterior) | 9,65B | no disponible | BFP8 para Tensix | Apache 2.0 |

No se dispone de datos de rendimiento en tareas que permitan comparar frente a otras cuantizaciones (GGUF Q4_K_M, AWQ, GPTQ) mas alla de la referencia KL mencionada. La comparativa con alternativas de la misma categoria (otros modelos de 9B multimodales) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion BFP4 introduce una divergencia KL media de 0,03473 frente a BF16, notablemente superior a la de BFP8 (0,00074); para tareas sensibles a la precision conviene usar BFP8 o los pesos sin cuantizar.
- El modelo esta optimizado para Tensix; fuera de ese hardware, la ruta practica es cargar la carpeta bfp4/ con transformers, lo que no aprovecha las ventajas de la NPU.
- No se documentan los idiomas soportados oficialmente; la calibracion solo cubre ingles y coreano, por lo que el comportamiento en castellano no esta validado en esta ficha.
- La longitud de contexto no se especifica en la model card; la demo menciona una variante de 128k, pero no hay confirmacion formal.
- Riesgo de alucinacion inherente a los modelos de 9B, no cuantificado en la informacion disponible.
- Sesgos conocidos: no documentados en la informacion proporcionada.
- Licencia Apache 2.0, igual que el modelo base, lo que permite uso comercial; las modificaciones se detallan en NOTICE.
- El repositorio tiene 196 descargas y 0 likes en el momento de la consulta, lo que indica una validacion comunitaria limitada.
- La fecha de creacion (2026-11-11) y el modelo base Qwen3.5-9B implican que se trata de un modelo reciente; conviene verificar la compatibilidad con la version de tt-metal instalada (probado con v0.81.1).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-9B-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Repositorio de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Runtime tensix-runner (commit 1cd8d64): https://github.com/XylolabsInc/tensix-runner/tree/1cd8d64fb829993e939e63bf24aa222678e4f3c6
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Benchmarks completos: BENCHMARKS.md dentro del repositorio del modelo
