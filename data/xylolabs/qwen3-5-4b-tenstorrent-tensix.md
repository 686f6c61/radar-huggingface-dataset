# Xylolabs/Qwen3.5-4B-Tenstorrent-Tensix

## Resumen

Qwen3.5-4B-Tenstorrent-Tensix es una cuantizacion del modelo base Qwen/Qwen3.5-4B realizada por Xylolabs, optimizada especificamente para su ejecucion en aceleradores NPU de Tenstorrent con arquitectura Tensix (Wormhole y Blackhole). El modelo conserva la naturaleza multimodal del original (pipeline image-text-to-text) y emplea formatos de bloque en coma flotante (block floating point, BFP) propios del hardware Tensix: bfloat4_b y bfloat8_b. Se distribuye en cuatro carpetas con distintos niveles de compresion y empaquetado.

La propuesta de valor es permitir desplegar un modelo de 4B parametros con capacidades multimodales en hardware Tenstorrent, un ecosistema alternativo a las GPU convencionales. La cuantizacion se aplica selectivamente a las capas de atencion, DeltaNet y MLP, manteniendo el resto en bf16 o float32. La carpeta BFP4 ocupa 3,281 GB empaquetada, con una divergencia media de KL respecto a BF16 de 0,04447, mientras que la BFP8 sube a 5,065 GB con una KL de 0,00084.

El modelo resulta relevante para quienes trabajan con el stack tt-metal, ttnn y tt-forge, ya que ofrece pesos listos para cargar en Tensix con scripts de empaquetado y verificacion incluidos. La licencia Apache 2.0 del modelo base se mantiene, lo que facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con atencion, DeltaNet y capas MLP (detalle completo no disponible) |
| Parametros totales | 4B (heredados del modelo base Qwen3.5-4B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfloat4_b (BFP4) y bfloat8_b (BFP8) para atencion, DeltaNet y MLP; resto bf16/float32 |
| Idiomas soportados | no disponible (la evaluacion KL cubre ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (carpetas sin empaquetar) y tensores empaquetados como tiles Tensix (carpetas `-packed`) |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-4B emplea una arquitectura que combina capas de atencion con DeltaNet y bloques MLP, segun se deduce de la descripcion de las carpetas cuantizadas. No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo original. La model card de esta cuantizacion no aporta esos datos.

La innovacion tecnica principal de esta version es la cuantizacion en formatos de bloque en coma flotante (BFP) nativos de Tensix. Las carpetas `bfp4/` y `bfp8/` almacenan los pesos en formato de rejilla convencional, mientras que `bfp4-packed/` y `bfp8-packed/` los guardan como bytes de tiles Tensix, listos para cargar con tensix-runner (commit 1cd8d64 o posterior). La verificacion tensor a tensor confirma que ambas variantes son identicas salvo por el signo del cero. La evaluacion de divergencia KL se realizo sobre 16.312 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano), en formato plano y con plantilla de chat, con un limite de KL media de 1,5 veces la referencia Q4_K_M.

## Capacidades

- Generacion de texto y conversacion multi-turno mediante plantilla de chat.
- Procesamiento de imagen y texto (pipeline image-text-to-text), heredado del modelo base multimodal.
- Razonamiento y respuesta a preguntas generales.
- Capacidades multilingues (el modelo base Qwen3.5 es multilingue; la evaluacion de esta cuantizacion cubre ingles y coreano).
- Soporte de tool calling y function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion disponible.
- Modo thinking (etiquetas think): no confirmado en la informacion disponible.
- Ejecucion en hardware Tensix (Wormhole, Blackhole) mediante ttnn y tt-metal.

## Casos de uso

- Despliegue en aceleradores Tenstorrent: cargar la carpeta `bfp4-packed/` o `bfp8-packed/` con tensix-runner para ejecutar inferencia en NPUs Wormhole o Blackhole, aprovechando el empaquetado nativo en tiles.
- Investigacion en cuantizacion BFP: comparar la divergencia KL entre BFP4 (0,04447) y BFP8 (0,00084) frente a BF16 para estudiar el impacto de la precision en modelos multimodales de 4B.
- Prototipado multimodal en entornos Tensix: usar el pipeline image-text-to-text para tareas de descripcion de imagenes o respuesta visual a preguntas sobre hardware Tenstorrent.
- Validacion de pipelines tt-metal: ejecutar el demo `text_demo.py` de tt-metal v0.81.1 con el test `traced_128` para verificar la integracion del modelo en el stack.
- Evaluacion de calidad de cuantizacion: emplear los scripts `pack_tensix.py` y `verify_grid.py` para comprobar la equivalencia tensor a tensor entre carpetas empaquetadas y sin empaquetar.
- Desarrollo de aplicaciones de chat en ingles y coreano: aprovechar la evaluacion KL sobre WikiText-2 y Wikipedia coreana para desplegar asistentes conversacionales en esos idiomas con precision controlada.
- Benchmarking de hardware: medir latencia y throughput de un modelo de 4B en NPUs Tensix frente a alternativas en GPU, usando las distintas carpetas segun el compromiso tamano/precision deseado.

## Benchmarks y rendimiento

| Carpeta | Tamano empaquetado (GB) | KL media a BF16 |
|---|---|---|
| Xylolabs BFP4 (`bfp4/`) | 3,281 | 0,04447 |
| Xylolabs BFP4 empaquetada (`bfp4-packed/`) | 5,474 | 0,04447 |
| Xylolabs BFP8 (`bfp8/`) | 5,065 | 0,00084 |
| Xylolabs BFP8 empaquetada (`bfp8-packed/`) | 7,258 | 0,00084 |

La KL se calculo sobre 16.312 posiciones de texto en ingles y coreano, con un limite de KL media de 1,5 veces la referencia Q4_K_M. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPUs Tenstorrent con arquitectura Tensix (Wormhole y Blackhole). No esta pensado para GPU convencionales en su formato empaquetado.
- VRAM estimada: no aplica en el sentido habitual; el modelo reside en la memoria DRAM del dispositivo Tensix. Los tamanos de las carpetas van de 3,281 GB (BFP4) a 7,258 GB (BFP8 empaquetada).
- GPU recomendadas: no disponible para ejecucion nativa; el codigo de ejemplo con transformers usa `device_map="auto"` con dtype bfloat16, lo que requeriria una GPU con memoria suficiente para el modelo en bf16 (no especificada).
- Compatibilidad con GPU de consumo: la carpeta sin empaquetar podria cargarse en transformers con bf16, pero no se detalla el requisito de memoria; las carpetas empaquetadas requieren Tensix.
- Opciones de despliegue: tt-metal v0.81.1 (compilado segun su INSTALLING.md), ttnn, tensix-runner (commit 1cd8d64 o posterior), tt-forge y transformers para la variante sin empaquetar.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-4B-Tenstorrent-Tensix | 4B | no disponible | BFP4 / BFP8 | Apache 2.0 | Tensix (Wormhole, Blackhole) |
| Qwen/Qwen3.5-4B (base) | 4B | no disponible | bf16 (original) | Apache 2.0 | GPU / CPU |
| Otras cuantizaciones Q4_K_M de Qwen3.5-4B | 4B | no disponible | Q4_K_M (GGUF) | Apache 2.0 | GPU / CPU (llama.cpp) |

La comparativa se limita al modelo base y a la referencia Q4_K_M mencionada en la model card. No se dispone de datos de rendimiento de tareas para comparar directamente con alternativas.

## Limitaciones y advertencias

- La cuantizacion BFP4 introduce una divergencia KL media de 0,04447 respecto a BF16, considerablemente mayor que la de BFP8 (0,00084); puede degradar la calidad en tareas sensibles.
- El modelo esta disenado y verificado para hardware Tensix; su ejecucion en GPU o CPU no esta validada en la model card.
- La evaluacion de calidad se limita a texto en ingles y coreano (WikiText-2 y Wikipedia coreana); no hay datos sobre otros idiomas ni sobre tareas multimodales.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion ni limitaciones de contexto del modelo base en esta ficha.
- Las carpetas empaquetadas requieren tensix-runner 1cd8d64 o posterior y tt-metal v0.81.1; versiones distintas pueden no ser compatibles.
- La licencia Apache 2.0 permite uso comercial, pero se debe conservar el aviso de cambios en `NOTICE` y la atribucion al modelo base.
- El repositorio tiene 180 descargas y 0 likes en el momento de la consulta, lo que indica una validacion comunitaria limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-4B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Repositorio de codigo tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Tensix-runner: https://github.com/XylolabsInc/tensix-runner/tree/1cd8d64fb829993e939e63bf24aa222678e4f3c6
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Benchmarks completos: https://huggingface.co/Xylolabs/Qwen3.5-4B-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/Xylolabs/Qwen3.5-4B-Tenstorrent-Tensix/blob/main/LICENSE
