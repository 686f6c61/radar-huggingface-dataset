# Xylolabs/RLDX-1.1-FT-GR1-Tenstorrent-Tensix

## Resumen

RLDX-1.1-FT-GR1-Tenstorrent-Tensix es un paquete de pesos cuantizados del modelo de visión-lenguaje-acción (VLA) RLWRLD/RLDX-1.1-FT-GR1, adaptado por Xylolabs para ejecutarse sobre aceleradores Tenstorrent Tensix (arquitectura Blackhole). No es un modelo nuevo: es una exportación de inferencia del checkpoint base, empaquetada en formatos de coma flotante por bloques (BFP8 y BFP4) y pensada para ser consumida por `tensix-runner`, la herramienta de ejecución de Xylolabs sobre hardware Tenstorrent.

El modelo base resuelve el problema de control robótico de extremo a extremo: recibe cuatro fotogramas de una cámara, el estado articular actual (29 articulaciones) y una instrucción en lenguaje natural, y produce una secuencia de 40 pasos de objetivos articulares para el robot GR-1 (humanoide de Fourier). Combina una torre de visión, un módulo de movimiento y un transformer de acción, con un cabezal de lenguaje que se omite en esta exportación al no ser necesario para la política.

La relevancia actual es doble: por un lado, demuestra que es posible cuantizar una política VLA de tamaño medio (pesos empaquetados de 5,2 a 7,0 GB) manteniendo la fidelidad de acción frente al checkpoint BF16 original; por otro, es una de las pocas exportaciones públicas orientadas a hardware Tenstorrent en el ámbito de la robótica. La model card reporta fidelidad verificada sobre 16 casos de validación, aunque el propio autor advierte que dichos casos se usaron también para seleccionar hiperparámetros, por lo que no constituyen un conjunto de test independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA): torre de vision + modulo de movimiento + transformer de accion; exportado en coma flotante por bloques (BFP) |
| Parametros totales | no disponible (pesos empaquetados: 6.980.347.728 bytes en BFP8 y 5.243.414.168 bytes en BFP4 para los tres shards) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (la politica consume 4 fotogramas y una instruccion; produce 40 pasos de accion) |
| Tipos de cuantizacion | BFP8 (315 matrices BFP8 + 1 proyeccion BF16) y BFP4 (126 matrices BFP4 GPTQ + 190 matrices BFP8); embeddings, tablas de posicion, normas y sesgos en BF16 |
| Idiomas soportados | no disponible |
| Licencia | RLWRLD Model License v2.0 (license: other) |
| Formato de pesos | safetensors (3 shards por variante), empaquetado para `tensix-runner` |

## Arquitectura y entrenamiento

La arquitectura del modelo base es un VLA compuesto por tres bloques: una torre de visión que procesa cuatro fotogramas RGB de 256×256×3 (en los instantes t−6, t−4, t−2 y t), un módulo de movimiento que integra el estado articular de 29 articulaciones (brazo izquierdo, mano izquierda, brazo derecho, mano derecha y cintura) y un transformer de acción que genera 40 pasos de objetivos articulares condicionados por una instrucción textual. En esta exportación, la torre de visión, el módulo de movimiento y el transformer de acción se mantienen en BFP8 en ambas variantes; solo el decodificador se degrada a BFP4 GPTQ en la variante BFP4. El cabezal de lenguaje no se incluye porque no interviene en la política.

El proceso de cuantización lo realiza la herramienta `tensix-bfp-gptq` de Xylolabs. Para BFP4 se aplica GPTQ con calibración sobre los episodios 995 a 998 (distintos de los 16 casos de validación) y un damping dividido (0,001 para `mlp.down_proj`, 0,01 en el resto). La primera proyección del codificador de estado (`action_model.state_encoder.layer1.W`) se mantiene en BF16 en la variante BFP8 tras comprobar que el redondeo a BFP8 provocaba fallos en el caso 03-1. No se dispone de información sobre el volumen de datos de entrenamiento del modelo base ni sobre si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Generación de secuencias de acción robótica: 40 pasos × 29 articulaciones por inferencia, a partir de 4 fotogramas y una instrucción.
- Percepción visual multi-fotograma: procesa 4 imágenes RGB de 256×256 en instantes t−6, t−4, t−2 y t.
- Condicionamiento por lenguaje natural: acepta una instrucción textual en los metadatos del fichero de observación.
- Integración de estado propioceptivo: consume 29 valores float32 de articulaciones en orden brazo izquierdo, mano izquierda, brazo derecho, mano derecha y cintura.
- Control de humanoide GR-1: los objetivos articulares están calibrados para ese robot concreto.
- Reproducibilidad determinista: acepta un tensor `noise` (1×40×64) para replicar exactamente un caso.
- Ejecución sobre Tenstorrent Tensix (Blackhole) mediante `tensix-runner`; no está pensado para GPU convencional ni para llama.cpp/Ollama.
- Tool calling, agentes multi-paso, capacidades multilingües o modo thinking: no disponibles en esta exportación.

## Casos de uso

- Manipulación robótica con instrucciones en lenguaje natural: el modelo traduce una orden como "coge el objeto de la mesa" en una secuencia de 40 objetivos articulares para el GR-1, adecuado para entornos de laboratorio con instrucciones variables.
- Investigación en políticas VLA: sirve como referencia cuantizada para comparar fidelidad BFP8/BFP4 frente al checkpoint BF16 original, con métricas de MSE, coseno y RMSE ya reportadas.
- Despliegue en hardware Tenstorrent: permite ejecutar la política en aceleradores Blackhole sin GPU NVIDIA, útil en entornos con restricciones de proveedor o de consumo energético.
- Validación de pipelines de cuantización: la herramienta `tensix-bfp-gptq` y los scripts de exportación permiten reproducir el proceso sobre otros checkpoints de la familia RLDX.
- Replay y depuración de episodios: el tensor `noise` y los ficheros de observación (`gr1-cases/03-1.safetensors`, etc.) permiten reproducir casos concretos y analizar transiciones críticas, como el salto de la articulación 24 entre los pasos 12 y 13.
- Benchmarking de fidelidad de cuantización en robótica: los 16 casos con umbrales definidos (nMSE ≤ 0,001, coseno ≥ 0,995, nRMSE ≤ 0,05) ofrecen un protocolo replicable para evaluar otras exportaciones.

## Benchmarks y rendimiento

La model card reporta fidelidad de decodificación frente al checkpoint BF16 original sobre 16 observaciones y tensores de ruido idénticos, con aritmética float32 y TF32 desactivado. Cada fragmento de acción 40×29 debía cumplir los tres límites simultáneamente.

| Variante | Casos superados | MSE normalizado máximo (≤ 0,001) | Coseno mínimo (≥ 0,995) | RMSE normalizado máximo (≤ 0,05) |
|---|---:|---:|---:|---:|
| Xylolabs BFP8 | 16/16 | 0,00028362 | 0,99985927 | 0,01684103 |
| Xylolabs BFP4 | 16/16 | 0,00006168 | 0,99996963 | 0,00785340 |

Notas relevantes: el redondeo directo a BFP8 (round-to-nearest) falló el caso 03-1 (15/16, nRMSE 0,2259), lo que motivó mantener `action_model.state_encoder.layer1.W` en BF16. En el caso 03-1, incluso el checkpoint BF16 original falla los tres límites (nMSE 0,10954790, coseno 0,94527108, nRMSE 0,33098021) por una transición crítica de la mano derecha en los pasos 12 y 13. Los 16 casos se usaron también para seleccionar hiperparámetros, por lo que son un conjunto de selección, no de test independiente. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: aceleradores Tenstorrent Tensix (arquitectura Blackhole), no GPU convencional.
- VRAM estimada: no aplica; el modelo se ejecuta sobre memoria del acelerador Tensix. Tamaño de pesos: 6,98 GB (BFP8) y 5,24 GB (BFP4).
- GPU recomendadas: no disponibles; la model card no menciona soporte CUDA. La emulación se realizó en GPU para validación, pero el despliegue previsto es Tensix.
- Cabe en consumer GPU: no disponible; el formato empaquetado está pensado para `tensix-runner`.
- Opciones de despliegue: `tensix-runner` (revisión base `ceb8d65d`) con soporte RLDX en el commit `3331cce`, más `tensix-bfp-gptq` (commit `166a77d`). Configuración mediante `scripts/install.sh --ttsim bh` y `scripts/ttsim.sh bh`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RLDX-1.1-FT-GR1-Tenstorrent-Tensix (este) | no disponible (5,2–7,0 GB empaquetados) | no disponible | safetensors BFP8/BFP4 | RLWRLD Model License v2.0 | Hugging Face, 0 descargas |
| RLWRLD/RLDX-1.1-FT-GR1 (base) | no disponible | no disponible | safetensors BF16 | RLWRLD Model License v2.0 | Hugging Face |
| RLWRLD/RLDX-1-VLM | no disponible | no disponible | safetensors | no disponible | Hugging Face (revisión `2c0960df`) |

La comparación con alternativas de la misma categoría (políticas VLA para humanoides, como OpenVLA, π0 o RT-2) no está disponible en la información proporcionada; no se han incluido datos de rendimiento de esos modelos para no inventar cifras.

## Limitaciones y advertencias

- El modelo está especializado en el robot GR-1 con 29 articulaciones y 4 fotogramas de entrada; no es un modelo de propósito general ni acepta otras configuraciones sin readaptación.
- Los 16 casos de validación se usaron también para seleccionar hiperparámetros (damping GPTQ, proyección en BF16), por lo que la fidelidad reportada puede estar sobreestimada respecto a datos no vistos.
- El caso 03-1 falla incluso con el checkpoint BF16 original, lo que indica que la política base tiene transiciones inestables en al menos un escenario de contacto.
- La variante BFP4 usa GPTQ calibrado sobre episodios 995–998; su comportamiento fuera de esa distribución no está caracterizado.
- Licencia RLWRLD Model License v2.0: es necesario revisar `LICENSE.md` antes de cualquier uso comercial; la licencia es "other" y no equivale a Apache 2.0 ni MIT.
- Requiere hardware Tenstorrent Tensix y las revisiones concretas de `tensix-runner` y `tensix-bfp-gptq`; no es ejecutable en vLLM, llama.cpp, Ollama ni TGI.
- Riesgo de alucinación en el sentido de generar acciones no válidas o inseguras fuera del dominio de entrenamiento; no se dispone de información sobre sesgos del modelo base.
- Idiomas soportados no disponibles; la instrucción textual se procesa con el tokenizer de RLDX-1-VLM, pero no se documenta cobertura multilingüe.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que sugiere poca validación externa por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/RLDX-1.1-FT-GR1-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/RLWRLD/RLDX-1.1-FT-GR1
- Modelo VLM asociado (tokenizer y procesador): https://huggingface.co/RLWRLD/RLDX-1-VLM
- Repositorio `tensix-runner`: https://github.com/XylolabsInc/tensix-runner
- Commit RLDX en `tensix-runner`: https://github.com/XylolabsInc/tensix-runner/commit/3331cce
- Repositorio `tensix-bfp-gptq`: https://github.com/XylolabsInc/tensix-bfp-gptq
- Commit de release en `tensix-bfp-gptq`: https://github.com/XylolabsInc/tensix-bfp-gptq/commit/166a77d
- Documentación de Tenstorrent: https://docs.tenstorrent.com
- Papers referenciados en los tags: arXiv:2605.03269, arXiv:2505.09388, arXiv:2511.17441
