# Smilyai-labs-beta-testers/starburst-r14-blender-deepseek-v41-flash

## Resumen

StarBurst-1220 es un ajuste fino completo (full fine-tune con adaptador LoRA fusionado en los pesos) de DeepSeek-V4.1-Flash-1214, desarrollado por Smilyai-labs. El objetivo es especializar un modelo base ya competente en codigo y uso de herramientas en tareas espaciales: generacion de codigo Blender/bpy para construir escenas 3D reales, computer use y flujos agenticos de multiples pasos.

Arquitectonicamente hereda la estructura MoE del base: 40 capas, hidden 5120, atencion MLA con 64 cabezas de consulta y 1 de clave/valor, 384 expertos enrutados mas 1 compartido con 6 activos, vocabulario de 129.280 tokens y una ventana de contexto de 1.048.576 tokens. El checkpoint se distribuye como safetensors denso en fp16 (48 shards, ~1,5 TB, 48.496 tensores) con 763,2 B de parametros contados desde las cabeceras, incluyendo torre de vision (259 tensores ViT + aligner de 4 tensores) y cabezas MTP de prediccion multi-token.

Su relevancia radica en que demuestra una mejora medible y verificable por ejecucion en un dominio donde los modelos generales fallan: pasa del 3,3 % al 15,6 % en el benchmark SBB (Smilyai Blender Bench), con un intervalo de confianza del 95 % de [+5,06, +19,69] puntos porcentuales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion MLA, 40 capas, hidden 5120, 64 cabezas Q / 1 KV / head_dim 512, 384 expertos enrutados + 1 compartido (6 activos), vocabulario 129.280, torre de vision ViT (patch 14x14x3 a 1024) + aligner a 5120, cabezas MTP |
| Parametros totales | 763,2 B en fp16 (expertos 545,0 B; tablas engram 196,7 B; cabezas MTP 14,2 B; atencion MLA 5,4 B; embed+head 1,3 B; vision + aligner 0,5 B) |
| Parametros activos | 6 de 384 expertos enrutados + 1 compartido (no se indica el total activo en la informacion disponible) |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | No disponible (el checkpoint se publica en fp16 denso; no se documentan variantes cuantizadas) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT para los pesos derivados del base + StarBurst Open Licence 1.0 (etiqueta `other`, `starburst-attribution`) |
| Formato de pesos | Safetensors denso fp16, 48 shards, ~1,5 TB, 48.496 tensores |

## Arquitectura y entrenamiento

El modelo parte de DeepSeek-V4.1-Flash-1214 y aplica un LoRA de rango 32 y alpha 32 (escala 1,0) sobre 46.374 pares A/B (92.748 tensores), con 11,056 B de parametros entrenables: 10,947 B en los expertos enrutados (99,0 %), 0,078 B en atencion, 0,029 B en el experto compartido y 0,002 B en engram. El entrenamiento uso una mezcla curada de 10.137 filas: 700 tareas Blender/bpy, 3.000 filas de matematicas, 1.404 ventanas de accion agentica y datos generales de instruccion previos. Se ejecutaron 900 pasos de optimizador con tope de 480 tokens y perdida final de 0,7547.

La fusion se realizo como W' = W_base_dequantised + (alpha/r) * B @ A, calculada en fp32 y almacenada en fp16, descartando todas las escalas de cuantizacion del base. El autor advierte que la fusion no es sin perdidas: frente a un recalculo exacto en fp32, la similitud coseno medida es 0,918 en `wkv`, 0,733 en `wq_b`, 0,920 en el experto `w2`, 0,338 en `w1` y 0,183 en `w3`. Los tensores de expertos con delta mas pequeno conservan solo una proyeccion parcial de la actualizacion. El error relativo global frente a la recomputacion fp32 es 1,7e-4 con coseno 1,0000, y el shard 03 pasa de 7,4 GB en el formato empaquetado del base a 27,5 GB en este checkpoint.

## Capacidades

- Generacion de codigo, con enfasis especifico en scripts Blender/bpy para construir escenas 3D (geometria, transformaciones, materiales, parentesco, pilas de modificadores).
- Razonamiento matematico, reforzado con 3.000 filas de matematicas en el conjunto de entrenamiento.
- Computer use y control de software de escritorio como parte de flujos agenticos.
- Soporte de agentes y razonamiento multi-paso, entrenado con 1.404 ventanas de accion agentica.
- Tool calling / function calling heredado del modelo base.
- Capacidades multimodales de imagen a texto: pipeline `image-text-to-text` con torre de vision ViT y aligner.
- Prediccion multi-token (MTP) mediante 1.224 tensores de cabezas MTP incluidas en fp16.
- Capacidades multilingues limitadas al ingles segun la metadata del modelo.

## Casos de uso

- Generacion automatizada de escenas 3D en Blender: el modelo escribe scripts bpy que construyen escenas completas con geometria, materiales y modificadores, evaluables por ejecucion directa en Blender; es el caso para el que fue entrenado y donde muestra la mejora medida en SBB.
- Pipelines de CAD y autorizacion 3D asistida: integrado en herramientas que traducen descripciones en lenguaje natural a operaciones sobre escenas, aprovechando el contexto de 1.048.576 tokens para mantener el estado completo de proyectos grandes.
- Automatizacion de tareas de computer use: el modelo puede operar interfaces de escritorio en flujos de varios pasos, util para RPA donde se requiere interpretar capturas (via la torre de vision) y emitir acciones.
- Agentes de codigo en produccion: con tool calling y ventanas de accion agentica entrenadas, puede integrarse en pipelines de CI/CD para generar, ejecutar y corregir codigo en tareas acotadas.
- Asistencia matematica y razonamiento tecnico: las 3.000 filas de matematicas del entrenamiento refuerzan tareas de calculo dentro de flujos de ingenieria y diseno.
- Prototipado de escenas para videojuegos o visualizacion arquitectonica: generacion de scripts reproducibles que construyen activos y escenas base, revisables por un artista antes de exportar.
- Evaluacion comparativa de modelos en dominios espaciales: el propio benchmark SBB publicado por el autor permite usar el modelo como referencia en tareas de construccion de escenas 3D.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados, `verified: false`). Benchmark SBB (Smilyai Blender Bench): 90 tareas de construccion de escenas Blender/bpy en 44 clusters de generador, evaluadas por ejecucion contra 867 aserciones de propiedades, decodificacion greedy con tope de 480 tokens y una sola muestra.

| Modelo | Pass@1 | Tasa | Filas sin escena generada |
|---|---|---|---|
| DeepSeek-V4.1-Flash-1214 (base) | 3/90 | 3,3 % | 54 |
| StarBurst-1220 | 14/90 | 15,6 % | 32 |

Mejora: +12,22 puntos porcentuales (3,3 % a 15,6 %), con IC del 95 % de [+5,06, +19,69] pp (bootstrap por cluster, 10.000 remuestreos, semilla 7). El autor indica que el benchmark resiste gaming: el test de mutacion rechaza 867/867 referencias corruptas, 4/4 controles negativos son rechazados, el oro pasa 90/90 y ninguna prompt ni respuesta dorada aparece literalmente en el corpus de entrenamiento (165.665 documentos). La n efectiva es cercana a 44 por el agrupamiento en clusters.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint fp16 ocupa ~1,5 TB, por lo que la inferencia en fp16 requiere un nodo multi-GPU con al menos ~1,5 TB de VRAM agregada mas margen para KV cache y activaciones. No se documentan variantes cuantizadas oficiales; cualquier cuantizacion (fp8, int4) seria conversion externa no soportada por el autor.
- GPU recomendadas: nodos multi-GPU de clase H100 (80 GB) o superiores; no cabe en una A100 de 80 GB individual ni en GPUs consumer.
- GPU consumer: no cabe en ninguna GPU consumer (RTX 4090, 3090, etc.) en fp16.
- Opciones de despliegue: carga estandar con safetensors y `transformers` (sin PEFT ni configuracion de cuantizacion); el tag `endpoints_compatible` sugiere compatibilidad con endpoints gestionados. No se documentan recetas de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SBB pass@1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| StarBurst-1220 | 763,2 B (fp16) | 1.048.576 | 15,6 % | MIT + StarBurst Open Licence 1.0 | Hugging Face (264 descargas, 2 likes) |
| DeepSeek-V4.1-Flash-1214 | ~503 B (citado; empaquetado fp4/fp8) | 1.048.576 | 3,3 % | MIT | Modelo base publico |
| Otros modelos de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparativa documentada por el autor es frente al modelo base, que es el mismo modelo sin el ajuste fino: StarBurst-1220 multiplica por casi cinco la tasa de exito en SBB a cambio de un checkpoint ~3 veces mayor en disco. No se proporcionan datos frente a otros modelos de codigo o agentes.

## Limitaciones y advertencias

- La fusion del LoRA en fp16 no es sin perdidas: los expertos con delta pequeno (`w1` coseno 0,338, `w3` coseno 0,183) conservan solo una proyeccion parcial de la actualizacion, lo que puede degradar capacidades del base ajenas al dominio entrenado.
- El ajuste es deliberadamente estrecho: 700 tareas Blender/bpy, 3.000 filas de matematicas y 1.404 ventanas agenticas sobre un modelo de 763 B; el riesgo de olvido catastrofico en otras tareas no esta cuantificado.
- La tasa de exito en SBB sigue siendo baja en terminos absolutos (15,6 %, 32 de 90 filas sin escena generada), por lo que no es apto para generacion de escenas sin supervision humana.
- El benchmark SBB es propiedad del mismo autor del modelo y los resultados estan marcados como no verificados; el intervalo de confianza es amplio ([+5,06, +19,69] pp) y la n efectiva es ~44 por agrupamiento en clusters.
- Idioma: solo ingles segun la metadata; no hay evaluacion multilingue.
- Licencia: doble regimen (MIT para los pesos derivados del base + StarBurst Open Licence 1.0 con clausula de atribucion); es necesario revisar `LICENSE-STARBURST.md` antes de uso comercial.
- Requisitos de despliegue extremos (~1,5 TB en fp16) sin cuantizaciones oficiales, lo que limita su uso a infraestructura de gran escala.
- Riesgo de alucinacion en generacion de codigo bpy: el modelo puede emitir scripts sintacticamente validos que no construyan la escena pedida, como reflejan las 32 filas sin escena del benchmark.
- El repositorio es de un espacio de beta testers (`Smilyai-labs-beta-testers`) con 264 descargas y 2 likes; madurez y soporte limitados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Smilyai-labs-beta-testers/starburst-r14-blender-deepseek-v41-flash
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Benchmark SBB (dataset): https://huggingface.co/datasets/Smilyai-labs/SBB
- Licencia StarBurst: https://huggingface.co/Smilyai-labs/StarBurst-1220/blob/main/LICENSE-STARBURST.md
