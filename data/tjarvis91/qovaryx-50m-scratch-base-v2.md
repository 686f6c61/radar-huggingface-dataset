# tjarvis91/qovaryx-50m-scratch-base-v2

## Resumen

Qovaryx 50M scratch base v2 es un modelo de lenguaje decoder-only de 50.055.552 parametros publicado por el usuario tjarvis91 en Hugging Face. Se distribuye como **pesos aleatorios sin entrenar**: no es un modelo funcional de generacion de texto, sino un punto de partida reproducible para experimentos de preentrenamiento desde cero. La model card lo declara explicitamente: "These are untrained random starting weights. They do not provide useful language generation".

La relevancia del artefacto es metodologica. Frente a la version v1, que requeria `trust_remote_code=True` y pesos en formato pickle, la v2 carga con `LlamaForCausalLM` estandar de `transformers` y usa safetensors en float32, lo que elimina la ejecucion de codigo del repositorio durante la carga. Ademas incorpora un tokenizer byte-level BPE de 32.000 entradas con marcadores de chat y de tool calling, plantilla ChatML, un script de entrenamiento inicial (`train.py`), un fichero de configuracion y un verificador (`verify_base.py`).

La arquitectura es un transformer denso tipo Llama con 24 capas, anchura 384, atencion con grouped-query attention (6 cabezas de consulta, 2 de clave/valor, tamano de cabeza 64), SwiGLU, RMSNorm pre-norm, RoPE con base 10.000 y embeddings atados. El contexto configurado es de 2.048 tokens. La licencia es Apache-2.0 con requisito de atribucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso tipo Llama (pre-norm RMSNorm, RoPE, SwiGLU, GQA, embeddings atados) |
| Parametros totales | 50.055.552 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 2.048 tokens (RoPE base 10.000) |
| Tipos de cuantizacion | no disponible (los pesos se publican en float32; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | en (el tokenizer esta centrado en ingles y Python; otros idiomas caen a bytes) |
| Licencia | Apache-2.0 con atribucion |
| Formato de pesos | safetensors, float32 |
| Capas | 24 |
| Anchura (hidden size) | 384 |
| Cabezas de atencion / KV | 6 / 2 (GQA, head size 64) |
| Anchura feed-forward | 1.024 |
| Vocabulario | 32.000 (byte-level BPE) |
| Embeddings atados | si (12.288.000 parametros, 24,5% del total) |
| Estado de entrenamiento | sin entrenar (inicializacion aleatoria reproducible) |
| Libreria | transformers (carga con AutoModelForCausalLM) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer decoder-only convencional con las decisiones de diseno tipicas de la familia Llama: normalizacion RMSNorm aplicada antes de cada subcapa (pre-norm), embeddings posicionales rotatorios (RoPE) con base 10.000, activacion SwiGLU en la capa feed-forward y grouped-query attention con 6 cabezas de consulta y 2 de clave/valor. Los embeddings de entrada y de salida estan atados, lo que concentra 12.288.000 parametros en esa matriz compartida. La model card justifica el cambio respecto a v1 (12 capas x 512) hacia una forma mas profunda y estrecha (24 capas x 384) citando resultados de MobileLLM segun los cuales, por debajo de los mil millones de parametros, la profundidad rinde mejor que la anchura.

No hay entrenamiento: los pesos son una inicializacion aleatoria reproducible. La inicializacion usa desviacion estandar 1/sqrt(fan-in), escala de los escritores residuales por 1/sqrt(2 x capas) y embeddings con 0,5/sqrt(anchura), siguiendo la practica de escalar la inicializacion con anchura y profundidad. El repositorio incluye un recetario de entrenamiento inicial (AdamW con master en fp32, `train.py`, `train_config.json` y `TRAINING.md`) pero no se ha ejecutado ningun preentrenamiento a escala: la unica evidencia empirica es un smoke test de 20 pasos cuyo propio autor advierte que no es una senal de calidad. Se descartaron explicitamente QK-norm, mixture-of-experts, multi-head latent attention y optimizadores de la familia Muon por no haber sido validados contra esta arquitectura en ejecuciones comparables.

## Capacidades

- Generacion de texto: no disponible en la practica; los pesos aleatorios producen salidas sin sentido.
- Razonamiento, codigo y matematicas: no disponibles (modelo sin entrenar).
- Tool calling / function calling: el tokenizer reserva los tokens `<|tool_call|>` (id 6) y `<|tool_result|>` (id 7), y la plantilla ChatML incluye marcadores de chat, pero el modelo no ha aprendido a usarlos.
- Agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas por diseno; el tokenizer esta centrado en ingles y Python y recurre a bytes para otros idiomas.
- Capacidad especial destacable: servir como base reproducible para preentrenamiento desde cero, con carga estandar en `transformers` sin `trust_remote_code` y pesos en safetensors.
- Tokenizer: byte-level BPE de 32.000 entradas con tokens de control (`<|pad|>` 0, `<|bos|>` 1, `<|eos|>` 2, `<|unk|>` 3, `<|im_start|>` 4, `<|im_end|>` 5, `<|tool_call|>` 6, `<|tool_result|>` 7, `<|reserved_0|>` a `<|reserved_7|>` 8-15) y plantilla ChatML.

## Casos de uso

- Experimentos de preentrenamiento a pequena escala: el modelo sirve como punto de partida para validar recetas de entrenamiento (learning rate, schedule, mezcla de datos) en un unico GPU de consumo antes de escalar a modelos mayores. Su tamano de 50M permite iterar en horas, no semanas.
- Investigacion sobre inicializacion: la inicializacion documentada (1/sqrt(fan-in), escalado residual por 1/sqrt(2 x capas), embeddings 0,5/sqrt(anchura)) permite estudiar el efecto de distintas estrategias de inicializacion sobre la estabilidad del entrenamiento en un modelo de 24 capas.
- Docencia y formacion: es un artefacto util para explicar la anatomia de un transformer decoder-only (GQA, RoPE, SwiGLU, embeddings atados) con un modelo que cabe en cualquier portatil y se carga con codigo estandar.
- Pruebas de infraestructura de entrenamiento: el smoke test incluido (20 pasos, CPU fp32 y RTX 5050 bf16) sirve para verificar pipelines de datos, checkpoints y logging antes de lanzar entrenamientos reales.
- Evaluacion comparativa de tokenizers: el repositorio publica mediciones sobre texto retenido (web en ingles, codigo Python y JSON con numeros) que permiten contrastar el tokenizer v2 con el de v1; el ahorro del 40,2% en tokens sobre codigo Python lo hace interesante para proyectos centrados en codigo.
- Desarrollo de herramientas de analisis de modelos: al ser un modelo pequeno con arquitectura estandar, es adecuado para probar utilidades de inspeccion de pesos, visualizacion de atencion o calculo de metricas de inicializacion sin coste de GPU.
- Base para fine-tuning controlado desde cero: equipos que quieran entrenar un modelo de dominio muy especifico (por ejemplo, un asistente para un lenguaje de configuracion concreto) pueden partir de esta arquitectura y tokenizer en lugar de recortar un modelo preentrenado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor declara explicitamente que no se hace ninguna afirmacion de calidad ni de rendimiento del modelo entrenado. Los unicos datos empiricos publicados son comprobaciones de integridad:

| Comprobacion | Resultado | Estado |
|---|---|---|
| Carga con `AutoModelForCausalLM`, sin `trust_remote_code` | `LlamaForCausalLM`, transformers 5.27.1, torch 2.15.0+cpu | Pass |
| Recuento de parametros | 50.055.552, coincide con la model card | Pass |
| Embeddings de entrada y salida atados | si | Pass |
| Forward pass, 4 x 256 tokens | logits finitos, forma [4, 256, 32000] | Pass |
| Perdida inicial en la muestra incluida | 10,49 frente a ln(32.000) = 10,37 | Pass |
| Round-trip del tokenizer (ingles, codigo, acentos, CJK, digitos) | exacto | Pass |
| Vocabulario, IDs especiales, saltos ChatML y RoPE configurado | coinciden con la release | Pass |
| Smoke test de 20 pasos, CPU, fp32 | perdida 10,47 -> 5,17, sin errores | Pass |
| Smoke test de 20 pasos, RTX 5050, bf16 | perdida 10,47 -> 5,13, sin errores | Pass |

La caida de perdida en el smoke test no es una senal de calidad: la muestra incluida son unas pocas frases plantilla y la bajada puede reflejar memorizacion.

## Requisitos de hardware

- VRAM estimada para inferencia: con 50M parametros en float32, los pesos ocupan aproximadamente 200 MB; en bf16, unos 100 MB. El forward pass con contexto de 2.048 tokens anade una cantidad marginal de memoria de activaciones.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM es suficiente para inferencia o entrenamiento ligero; el autor ha validado el smoke test en una RTX 5050. Para entrenamiento real a mayor escala de datos, una RTX 4090 o A100 acelera las iteraciones, pero no son necesarias.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU de consumo moderna (RTX 3050 en adelante) e incluso en CPU para pruebas.
- Opciones de despliegue: `transformers` (carga estandar con AutoModelForCausalLM), y por tanto integrable en vLLM o TGI como cualquier Llama; el repositorio no publica pesos GGUF, por lo que llama.cpp u Ollama requeririan conversion previa.
- Latencia y throughput estimados: no disponibles. Al ser un modelo sin entrenar, las mediciones de generacion carecen de interes practico.

## Comparativa con modelos similares

La comparacion relevante no es con modelos entrenados de 50M (que existen, como SmolLM-135M o los modelos pequenos de la familia Qwen), sino con otras bases de inicializacion reproducible. Se incluyen ambos tipos para contexto.

| Modelo | Parametros | Contexto | Estado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qovaryx 50M scratch base v2 | 50,1M | 2.048 | Sin entrenar (random init) | Apache-2.0 con atribucion | Hugging Face |
| Qovaryx 50M scratch base v1 | 50M aprox. | 1.024 | Sin entrenar (random init) | Apache-2.0 | Hugging Face (requiere `trust_remote_code`) |
| SmolLM2-135M | 135M | 8.192 (segun model card publica) | Entrenado | Apache-2.0 | Hugging Face |
| Modelos Llama de referencia (arquitectura) | variable | variable | Entrenados | Llama license | Hugging Face |

Frente a v1, la v2 mejora la seguridad de carga (safetensors, sin codigo remoto), profundiza la red (24 capas frente a 12), duplica el contexto y anade un tokenizer mas eficiente en codigo. Frente a SmolLM2-135M, la diferencia clave es que Qovaryx no esta entrenado: no compite en calidad, sino en servir de base reproducible. No se dispone de datos de benchmarks comparativos porque el modelo no los tiene.

## Limitaciones y advertencias

- El modelo no esta entrenado: sus salidas son ruido estadistico. No debe usarse para generacion, atencion al cliente, codigo ni ninguna tarea productiva sin un preentrenamiento previo.
- No se han publicado evaluaciones de sesgo, toxicidad o alucinacion porque no hay modelo entrenado que evaluar.
- El contexto esta limitado a 2.048 tokens por la base RoPE configurada (10.000); ampliarlo requeriria ajustar la base y validar el comportamiento.
- El tokenizer esta centrado en ingles y Python; otros idiomas caen a representacion por bytes, lo que degrada la eficiencia y la calidad potencial en esos idiomas. Ademas, separa los digitos uno a uno, lo que penaliza texto con muchos numeros (un 12,3% mas de tokens en JSON con numeros frente a v1).
- La licencia Apache-2.0 incluye un requisito de atribucion especifico descrito en la seccion Attribution de la model card; conviene revisarlo antes de redistribuir.
- El smoke test incluido no valida calidad; la caida de perdida observada puede deberse a memorizacion de la muestra plantilla.
- El repositorio incluye scripts (`train.py`, `verify_base.py`) que ejecutan codigo local; deben revisarse antes de ejecutarlos, aunque la carga del modelo en si ya no requiere codigo remoto.
- No se publican pesos cuantizados (GGUF, AWQ, GPTQ), por lo que el despliegue en llama.cpp u Ollama exigiria una conversion manual.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tjarvis91/qovaryx-50m-scratch-base-v2
- Version v1: https://huggingface.co/tjarvis91/qovaryx-50m-scratch-base
- Referencia citada sobre profundidad frente a anchura (MobileLLM): arXiv:2402.14905
- Referencia citada sobre SmolLM2: arXiv:2502.02737
- Referencia citada sobre grouped-query attention: arXiv:2305.13245
- Referencia citada sobre base RoPE y contexto: arXiv:2405.14591
- Referencia citada sobre inicializacion escalada con anchura y profundidad: arXiv:2203.03466
- Referencia adicional citada: arXiv:2405.18392
