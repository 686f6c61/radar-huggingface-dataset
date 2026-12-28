# Xylolabs/LemonDecider-4B-preview-Tenstorrent-Tensix

## Resumen
LemonDecider-4B-preview-Tenstorrent-Tensix es una exportación cuantizada para hardware Tenstorrent (arquitectura Tensix) del modelo de decisión inclusionAI/LemonDecider-4B-preview, publicado por Xylolabs bajo licencia Apache 2.0. No es un modelo generativo al uso: responde preguntas de decisión tipificadas (elección entre opciones, probabilidad sí/no y puntuación ordinal) sobre un texto o un estado JSON, devolviendo probabilidades calibradas en un único pase directo, sin generar texto ni mantener bucles de chat.

El modelo base se apoya en un backbone híbrido Qwen3.5-4B de aproximadamente 4.000 millones de parámetros (atención lineal combinada con atención completa periódica) al que se añade una cabeza de lectura lineal sobre el último estado oculto, capaz de manejar hasta 255 opciones por pregunta y hasta 262.144 tokens de contexto por consulta. Esta variante de Xylolabs redistribuye los pesos en formatos `bfloat8_b` (bfp8) y `bfloat4_b` (bfp4) calibrados específicamente para las unidades Tensix de Tenstorrent, con el objetivo de ejecutar clasificación de decisiones en aceleradores Blackhole con un consumo de energía reducido (43 W medidos en el benchmark del autor).

Su relevancia actual reside en dos frentes: por un lado, ofrecer una alternativa de inferencia determinista y de baja latencia (~56 ms con 128 tokens de prompt, 17,7 decisiones/s) frente a la generación autoregresiva para tareas de enrutado, extracción de intención o evaluación de criterios; por otro, demostrar un flujo de cuantización calibrada (GPTQ sobre bloques bfp8/bfp4) que preserva prácticamente el comportamiento del modelo en BF16, con una concordancia Top-1 del 100 % en bfp8 y del 98,67 % en bfp4 sobre 75 peticiones held-out en inglés, chino y coreano.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida lineal + atención completa periódica (backbone Qwen3.5-4B) con cabeza de lectura lineal para clasificación de decisiones |
| Parametros totales | Aproximadamente 4.000 millones (modelo base de 4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 262.144 tokens por pregunta (plantilla incluida); sin truncado silencioso |
| Tipos de cuantizacion | bfloat8_b (bfp8) y bfloat4_b (bfp4), calibración GPTQ sobre 248 matrices de lenguaje; readout, embeddings, norms y parámetros SSM permanecen en BF16/FP32 |
| Idiomas soportados | No disponible (los benchmarks del autor cubren EN/ZH/KO) |
| Licencia | Apache 2.0 para los pesos del backbone (Qwen3.5, Alibaba Cloud); MIT para los componentes del protocolo de decisión (Denis Yarats) |
| Formato de pesos | safetensors con empaquetado Tensix (subcarpetas `bfp8/` y `bfp4/`, más `quant4.json`); tamaño total del repo 16,8 GB |

## Arquitectura y entrenamiento
El backbone es Qwen3.5-4B, un transformer híbrido que combina capas de atención lineal con capas de atención completa periódica (no causal, con SDPA en las capas de atención completa). Sobre el estado oculto del último token no rellenado se aplica una cabeza de lectura lineal que produce directamente distribuciones de probabilidad sobre hasta 255 opciones, una probabilidad afirmativa (`noul`) o una puntuación ordinal. Cada pregunta se renderiza con el protocolo incluido y se responde de forma independiente; si una petición excede el límite de contexto, el sistema lanza un error en lugar de recortar contenido.

El proceso de cuantización realizado por Xylolabs cuantiza 248 matrices de lenguaje en bloques Tensix `bfloat8_b` o `bfloat4_b` mediante calibración GPTQ (el repositorio asociado es `XylolabsInc/tensix-bfp-gptq`). Según el autor, el paquete empaquetado ocupa 5,07 GB en bfp8 y 3,28 GB en bfp4 (menos de 4,5 bits por peso en el segundo caso). El modelo base original procede de inclusionAI/LemonDecider-4B-preview (identificador de commit `7f64d78cc66e`), cuyos detalles de entrenamiento (número de tokens, composición del dataset, RLHF/DPO) no se especifican en la información disponible. Tampoco se documentan innovaciones de decodificación especulativa ni atención lineal adicionales más allá del diseño híbrido heredado.

## Capacidades
- Clasificación de decisiones tipificadas sobre texto o estado JSON: elección entre 1 y 255 opciones con probabilidades calibradas, selección final y nivel de confianza en [0, 1].
- Respuesta binaria con probabilidad afirmativa (`noul`) y criterios opcionales que describen los significados de falso y verdadero.
- Puntuación ordinal (`score`) sobre una lista de criterios ordenados (por ejemplo, baja/media/alta).
- Evaluación de 1 a 256 preguntas nombradas por petición, cada una con visibilidad completa del estado.
- Procesamiento de contexto muy largo (hasta 262.144 tokens por pregunta) para documentos extensos o estados JSON complejos.
- Modalidades limitadas a texto y JSON estructurado; sin soporte de imagen, vídeo ni audio.
- No genera texto libre ni mantiene conversaciones multi-turno: la salida es siempre probabilística y estructurada.
- Compatible con el ecosistema `transformers` (`DecisionModel` incluido en el paquete) y con Tenstorrent `ttnn` / `tensix-runner` leyendo `quant4.json`.
- Multiidiugüe según los benchmarks del autor (inglés, chino y coreano); el conjunto completo de idiomas soportados no está documentado.

## Casos de uso
- Enrutado de intención en atención al cliente: dado el transcript de un ticket, formular una pregunta de tipo `choice` con las categorías de intención (devolución, logística, cuenta, etc.) y obtener la probabilidad de cada una en un único pase, con contexto suficiente para hilos largos.
- Moderación y clasificación de contenido: usar preguntas `noul` (sí/no) encadenadas para decidir si un texto infringe políticas, con probabilidad calibrada que permite fijar umbrales de revisión humana.
- Extracción de campos desde JSON estructurado: definir varias preguntas `choice` o `score` sobre el mismo estado JSON (por ejemplo, estado de un pedido, prioridad, categoría) para obtener etiquetas consistentes sin generar texto.
- Orquestación de agentes y selección de herramientas: elegir la siguiente acción o herramienta entre un conjunto acotado de opciones mediante `choice`, usando la confianza devuelta para decidir si se delega a un modelo generativo.
- Evaluación de calidad y ranking ordinal: aplicar preguntas `score` con criterios ordenados (bajo/medio/alto) para priorizar incidencias, puntuar reseñas o clasificar urgencia.
- Despliegue en aceleradores Tenstorrent Blackhole: ejecutar la variante bfp4 o bfp8 en un chip p300c (~43 W medidos) para escenarios de borde o centros de datos con restricciones energéticas, con 17,7 decisiones/s a 128 tokens de prompt.
- Validación de pipelines de cuantización: usar la concordancia Top-1 y la divergencia KL frente a BF16 como referencia para calibrar exportaciones propias a bfp4/bfp8.

## Benchmarks y rendimiento
El autor publica dos conjuntos de mediciones: precisión frente a BF16 y rendimiento en Blackhole p300c.

Precisión (75 peticiones held-out EN/ZH/KO):

| Cuantización | Subcarpeta | Payload empaquetado | KL de decisión | Concordancia Top-1 | PCC de logits válidos | Suite de ejemplos |
|---|---|---:|---:|---:|---:|---:|
| Xylolabs bfp8 | `bfp8/` | 5,07 GB | 0,000112 | 100,00 % (75/75) | 0,999963 | 3/3 |
| Xylolabs bfp4 | `bfp4/` | 3,28 GB | 0,007082 | 98,67 % (74/75) | 0,997890 | 3/3 |

Rendimiento en un chip Blackhole p300c (180 W, batch 1, 8 opciones, prefill eager, `ttnn 0.83.0`, `tensix-runner` de 2026-12-21):

| Carpeta | Tokens de prompt | Mediana (ms) | Decisiones/s | Vatios |
|---|---:|---:|---:|---:|
| Xylolabs BFP8 `bfp8/` | 128 | 56,42 | 17,72 | 43,0 |
| Xylolabs BFP8 `bfp8/` | 512 | 103,98 | 9,62 | 43,0 |
| Xylolabs BFP4 `bfp4/` | 128 | 56,35 | 17,75 | 43,0 |
| Xylolabs BFP4 `bfp4/` | 512 | 103,26 | 9,68 | 43,0 |

No se han publicado resultados de benchmarks tipo MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware
- Inferencia en Tenstorrent: un chip Blackhole p300c (180 W de TDP, 43 W medidos en el benchmark) con `ttnn 0.83.0` y `tensix-runner`; consume `quant4.json` y las carpetas `bfp8/` o `bfp4/`.
- Inferencia en PyTorch/CUDA: requiere `transformers>=5.8,<6`, `torch>=2.9`, `safetensors>=0.8`; el ejemplo oficial carga el modelo en `cuda:0`. La VRAM necesaria para el paquete bfp8 (5,07 GB de payload) o bfp4 (3,28 GB) más estados de atención sobre contextos largos no está cuantificada por el autor.
- GPU recomendadas: no disponibles de forma explícita en la información proporcionada; el ejemplo de ejecución usa `cuda:0` sin especificar modelo de GPU.
- Compatibilidad con GPU de consumo: no confirmada; el payload bfp4 de 3,28 GB sugiere que podría caber en tarjetas de 8-12 GB para prompts cortos, pero no hay cifras oficiales de VRAM.
- Opciones de despliegue: `transformers` con `DecisionModel` del paquete, `ttnn`/`tensix-runner` en Tenstorrent. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 56,42 ms medianos y 17,72 decisiones/s con 128 tokens de prompt; 103,98 ms y 9,62 decisiones/s con 512 tokens en Blackhole p300c (bfp8).

## Comparativa con modelos similares
| Modelo | Ruta | Parámetros | Contexto | Concordancia/rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| LemonDecider-4B-preview-Tenstorrent-Tensix (bfp8) | Tenstorrent bfp8 | ~4B | 262.144 tokens | 100 % Top-1 vs BF16; 17,72 decisiones/s a 128 tokens en p300c | Apache 2.0 (pesos) / MIT (protocolo) | Hugging Face, repo 16,8 GB |
| LemonDecider-4B-preview-Tenstorrent-Tensix (bfp4) | Tenstorrent bfp4 | ~4B | 262.144 tokens | 98,67 % Top-1; 17,75 decisiones/s a 128 tokens | Apache 2.0 / MIT | Hugging Face |
| inclusionAI/LemonDecider-4B-preview | PyTorch BF16 | ~4B | 262.144 tokens | Referencia BF16 | Apache 2.0 / MIT | Hugging Face |
| LemonJev 4B (`lemonjev-4b-decision-20261202-v1`) | Paquete local propio | ~4B (base Qwen3.5-4B) | 262.144 tokens | No disponible | No disponible | Paquete local citado en la model card |

No se han proporcionado otros modelos comparables de la misma categoría en la información disponible.

## Limitaciones y advertencias
- El modelo no genera texto: cualquier expectativa de chat, resumen o razonamiento en lenguaje natural queda fuera de su ámbito.
- Riesgo de alucinación acotado pero no nulo: las salidas son probabilidades calibradas; en umbrales automáticos conviene revisar la confianza devuelta.
- La cuantización bfp4 reduce la concordancia al 98,67 % (1 de 75 casos discrepantes en las pruebas del autor) y aumenta la KL a 0,007082 frente a 0,000112 en bfp8.
- El conjunto de idiomas soportados no está documentado; los únicos validados son inglés, chino y coreano.
- Las peticiones que exceden los 262.144 tokens de contexto lanzan un error en lugar de truncar, lo que exige gestionar el límite en el cliente.
- El proyecto es comunitario e independiente; no está afiliado ni respaldado por Tenstorrent Inc., y las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a dicha empresa.
- La licencia Apache 2.0 cubre los pesos del backbone; el protocolo de decisión usa MIT. Verificar NOTICE y LICENSE antes de redistribuir en producción.
- El repositorio acumula descargas y likes nulos y se publicó en diciembre de 2026, por lo que la validación independiente es escasa.
- El ejemplo de carga requiere ejecutar código local incluido en el snapshot (`sys.path.insert`), lo que implica confiar en el paquete descargado.

## Enlaces
- Hugging Face: https://huggingface.co/Xylolabs/LemonDecider-4B-preview-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/inclusionAI/LemonDecider-4B-preview
- Guía de ejecución (Model Zoo): https://modelzoo.xylolabs.com/m/lemondecider-4b-preview-tenstorrent-tensix/
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: BENCHMARKS.md y accuracy-by-size.csv (incluidos en el repositorio del modelo)
