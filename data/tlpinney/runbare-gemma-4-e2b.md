# tlpinney/runbare-gemma-4-e2b

## Resumen

runbare-gemma-4-e2b es una distribucion optimizada para Apple Silicon del modelo Google Gemma 4 E2B-IT, publicada por el usuario tlpinney. No se trata de un modelo nuevo entrenado desde cero, sino de una conversión del checkpoint oficial de Google (a traves de la version ya cuantizada de mlx-community) a un formato de pesos y kernels Metal propios, empaquetados junto a un servidor de inferencia llamado runbare-gemma4. El objetivo es ejecutar Gemma 4 E2B en modo bare-metal sobre GPUs Apple M3 y M4, sin dependencias de terceros y con un consumo de RAM GPU de solo 1,22 GiB.

El modelo base es Gemma 4 E2B-IT, un transformer de 35 capas con atencion hibrida: ventana deslizante con dimension de cabeza de 256 y atencion completa con RoPE proporcional de dimension 512. La dimension oculta es 1536, la FFN GeGLU es de doble anchura (6144/12288) y 20 capas comparten KV, dejando 15 caches KV activas. Los pesos se almacenan en 4 bits con cuantizacion afin de MLX (group_size=64) en BF16, y la tabla de embeddings por capa (embed_tokens_per_layer) se mapea en memoria desde CPU.

Su relevancia es acotada pero concreta: demuestra que un modelo de ~5.100 millones de parametros puede servirse en un portatil Apple con latencia competitiva frente a MLX (1,31x mas rapido en el benchmark de 10 transcripciones) y con un servidor compatible con la API de OpenAI integrado. Es una pieza orientada a desarrolladores que quieran desplegar Gemma 4 en hardware Apple sin cadena de dependencias Python.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido: 35 capas, atencion sliding-window (dh=256) + atencion completa con RoPE proporcional (dh=512), FFN GeGLU de doble anchura |
| Parametros totales | 5.104.297.539 (segun safetensors) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (la model card menciona un prefijo KV de system prompt de ~9,6 MB, sin cifra de tokens) |
| Tipos de cuantizacion | 4 bits afin MLX, group_size=64, pesos BF16 |
| Idiomas soportados | no disponible |
| Licencia | Gemma Terms of Use |
| Formato de pesos | safetensors (repo de 3,6 GB), empaquetado con metallib propietario para Apple9 |
| Dimension oculta | 1536 |
| Capas con KV compartida | 20 de 35 (15 caches KV activas) |
| RAM GPU activa | 1,22 GiB |
| Tokenizer | BPE de 262.000 tokens |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Gemma 4 E2B-IT de Google: un transformer de 35 capas que combina atencion de ventana deslizante con dimension de cabeza 256 y atencion completa con RoPE proporcional de dimension 512. La FFN GeGLU tiene doble anchura (6144/12288) sobre una dimension oculta de 1536, y 20 de las 35 capas comparten las proyecciones KV, reduciendo el numero de caches KV activas a 15. La tabla de embeddings por capa (PLE) se mapea desde CPU en lugar de residir en GPU.

Sobre el entrenamiento del modelo base no hay informacion en la model card: no se detallan tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO. La contribucion de esta publicacion es de ingenieria de inferencia, no de entrenamiento. Incluye un metallib de 145 KB para Apple9 (M3/M4) con soporte nativo de bfloat en Metal 3.1, simdgroup_matrix de 8x8 en bfloat, desquantizacion de 4 bits factorizada en FMA, FlashAttention-2 para prefill y Split-K8 SDPA, y una cabeza LM de 4 bits con pesos estacionarios WS4/WS8/WS16. El host runbare-gemma4 anade decodificacion especulativa por prompt-lookup exacta en modo greedy con rollback O(1) y desquantizacion de filas PLE por mmap de copia cero, saltando vision_tower y audio_tower.

## Capacidades

- Generacion de texto y razonamiento conversacional, heredados del modelo instruct Gemma 4 E2B-IT.
- Capacidades multimodales del modelo base (vision y audio) presentes en el checkpoint original, aunque los tensores vision_tower y audio_tower se omiten deliberadamente en esta distribucion, por lo que no estan disponibles en la practica.
- Servidor HTTP/SSE compatible con la API de OpenAI, lo que permite integrarlo con clientes y SDK existentes.
- Cache de prefijo KV para system prompt de aproximadamente 9,6 MB, util para reutilizar contexto fijo entre peticiones.
- Decodificacion especulativa por prompt-lookup con verificacion greedy exacta y rollback O(1).
- Tokenizer BPE de 262.000 tokens con verificacion exacta (565/565 tokens en la prueba golden).
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente local en portatil Apple: el modelo cabe en 1,22 GiB de RAM GPU en un M3 o M4, lo que permite mantener un asistente conversacional residente sin afectar al resto del sistema.
- Servicio compatible con OpenAI en desarrollo: el host runbare-gemma4 expone HTTP/SSE con la misma interfaz, de modo que se puede sustituir un endpoint remoto por uno local sin cambiar el codigo cliente.
- Prototipado de agentes con contexto fijo: la cache de prefijo KV de system prompt (~9,6 MB) reduce el coste de repetir instrucciones largas en cada turno de un pipeline multi-paso.
- Generacion de texto en lote sobre hardware de escritorio: con ~103 tok/s efectivos en decodificacion especulativa sobre M3, es viable procesar transcripciones o resumenes de documentos en local.
- Evaluacion y comparacion de tecnicas de inferencia: el benchmark de 10 transcripciones con resultados frente a MLX (1,31x y 1,20x) sirve como referencia reproducible para medir optimizaciones de kernels Metal.
- Despliegue sin dependencias en entornos restringidos: al no requerir terceros y cargar en 991 ms en frio, encaja en estaciones de trabajo con politicas estrictas de paquetes.
- Pruebas de integracion continua de servidores LLM: el binario y los pesos deterministas con verificacion greedy exacta facilitan tests de regresion de tokens.

## Benchmarks y rendimiento

| Carga de trabajo | Metrica |
|---|---|
| Arranque en frio (pesos + tokenizer BPE de 262K) | 991 ms (142 ms de carga de pesos, 1,22 GiB de RAM activa) |
| Verificacion golden (gemma4_golden.json) | 32/32 tokens greedy exactos (plain y spec), 565/565 tokens de tokenizer exactos |
| Benchmark de 10 transcripciones (mediana de 3 ejecuciones) | 4.659,8 ms (1,31x frente a MLX gemma-plain 6.098,5 ms; 1,20x frente a MLX gemma-lookup 5.569,2 ms) |
| Decodificacion especulativa (prompt-lookup, greedy exacta) | ~103 tok/s efectivos sobre 303 tokens |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM GPU: 1,22 GiB activos en GPU segun la model card.
- GPU soportadas: Apple M3 y M4 (familia Apple9), con Metal 3.1 y soporte nativo de bfloat.
- No cabe ni esta soportado en GPUs NVIDIA, AMD o Intel: los kernels son un metallib especifico de Apple Silicon.
- Almacenamiento: repo de 3,6 GB; el metallib ocupa 145 KB y el host runbare-gemma4 aproximadamente 9,6 MB.
- Despliegue: servidor propio runbare-gemma4 con API compatible con OpenAI; no se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Rendimiento observado: 991 ms de arranque en frio y ~103 tok/s efectivos en decodificacion especulativa sobre un M3 con 100 GB/s de ancho de banda.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| runbare-gemma-4-e2b | 5.104.297.539 | no disponible | Gemma Terms of Use | Hugging Face, 0 descargas | Solo Apple Silicon, servidor OpenAI-compatible incluido |
| google/gemma-4-E2B-it | no disponible | no disponible | Gemma Terms of Use | Modelo base oficial | Pesos completos, incluye vision y audio |
| mlx-community/gemma-4-e2b-it-4bit | no disponible | no disponible | Gemma Terms of Use | Hugging Face | Cuantizacion MLX 4 bits, referenciada como linea base de rendimiento |

## Limitaciones y advertencias

- Solo funciona en Apple Silicon M3 y M4; no hay soporte para otras plataformas ni backends.
- Los tensores de vision y audio se omiten en esta distribucion, por lo que las capacidades multimodales del modelo base no estan operativas.
- No se especifican sesgos conocidos, riesgo de alucinacion ni limitaciones de idioma en la informacion disponible; deben asumirse los del modelo base Gemma 4 E2B-IT.
- La licencia es Gemma Terms of Use, con las restricciones de uso comercial y de redistribucion que impone Google; conviene revisarlas antes de un despliegue en produccion.
- El proyecto tiene 0 descargas y 0 likes, y fue creado y actualizado el mismo dia: no hay evidencia de uso en produccion ni de mantenimiento a largo plazo.
- El rendimiento medido (~103 tok/s) corresponde a decodificacion especulativa greedy sobre un M3; en otros modos de muestreo o hardware puede diferir.
- La longitud de contexto real no se documenta, lo que impide planificar cargas con ventanas largas sin medirla previamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tlpinney/runbare-gemma-4-e2b
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Checkpoint cuantizado de referencia: https://huggingface.co/mlx-community/gemma-4-e2b-it-4bit
