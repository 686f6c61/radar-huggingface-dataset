# oneiron-dev/Ouro-1.4B-LoopMax-Fast

## Resumen

Ouro-1.4B-LoopMax-Fast es un paquete de inferencia y pesos pre-cuantizados publicado por oneiron-dev que ejecuta el modelo Ouro-1.4B de ByteDance junto con el drafter LoopMax de Haiquan Lu, Zigeng Chen y Xinchao Wang. Ouro es un transformer con bucle (looped transformer) de 1.400 millones de parametros y ventana de contexto no disponible en la informacion proporcionada. LoopMax reutiliza las capas del propio Ouro para proponer bloques de tokens que Ouro verifica en un solo paso, lo que acelera la decodificacion mediante decodificacion especulativa sin salir de un unico modelo.

El aporte de este repositorio no es un modelo nuevo, sino un runtime en Python con kernels Triton, captura de grafos CUDA y dos ficheros de pesos cuantizados (W4A16 con cabeza FP8, y FP8). Segun la model card, sobre una unica RTX 4090 con 48 prompts, un usuario y decodificacion greedy, el modelo pasa de 76,66 tok/s con los pesos originales decodificando token a token a 1.012,94 tok/s con el fichero pequeno y LoopMax, un factor de 13,21x. De ese factor, 7,02x corresponden a LoopMax con los pesos originales intactos y el resto a la cuantizacion.

Es relevante ahora porque demuestra que la decodificacion especulativa con drafter acoplado a las capas del modelo permite alcanzar mas de 1.000 tok/s en una GPU de consumo con menos de 3 GB de memoria, abriendo la inferencia de un modelo de 1.4B a entornos de un solo usuario con latencia muy baja. La contrapartida, explicitada por el autor, es que los pesos cuantizados no reproducen exactamente el texto original: en 48 problemas de prueba el fichero pequeno coincidio con el texto de los pesos originales en solo 11 y acerto uno menos. El modo bf16 (`--quant-mode bf16`) descarga los pesos originales, requiere unos 5 GB de VRAM y mantiene 7,02x de aceleracion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped transformer (Ouro-1.4B) con drafter acoplado LoopMax; runtime con kernels Triton y grafos CUDA |
| Parametros totales | 1.400 millones (modelo base Ouro-1.4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W4A16 con cabeza FP8 (`prequant/w4a16_fp8head`, 1,067 GiB) y FP8 (`prequant/fp8`); opcion bf16 sin cuantizar |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (pesos propios del runtime; los cuantizados solo cargan en este runtime, no en Transformers) |

## Arquitectura y entrenamiento

El modelo base es Ouro-1.4B de ByteDance, un transformer con bucle (looped transformer): las capas se aplican recurrentemente en lugar de apilar una capa distinta por paso, lo que permite reutilizar la misma matriz de pesos para el drafter. LoopMax, desarrollado por Haiquan Lu, Zigeng Chen y Xinchao Wang, es un drafter de decodificacion especulativa que comparte las capas de Ouro: propone un bloque de tokens y Ouro verifica el bloque completo en una pasada. El runtime de oneiron-dev garantiza que el texto emitido con drafting sea identico token a token al de la decodificacion secuencial, y usa kernels Triton, captura de grafos CUDA y compilacion de kernels en el primer arranque (los arranques posteriores cuestan menos de un segundo).

No hay datos de entrenamiento, numero de tokens, composicion del dataset ni etapas de RLHF o DPO en la informacion disponible; el repositorio es una cuantizacion y un runtime sobre los modelos upstream, no un entrenamiento. Los dos ficheros pre-cuantizados (W4A16 con cabeza FP8 y FP8) se generaron para evitar descargar y cuantizar los pesos completos en cada arranque. La cuantizacion es un cambio de modelo: altera la distribucion de pesos y por tanto el texto generado.

## Capacidades

- Generacion de texto conversacional y autoregresiva en modo de un solo usuario.
- Decodificacion especulativa con LoopMax que verifica bloques de tokens sin alterar la salida respecto a la decodificacion secuencial.
- Razonamiento y generacion de codigo: no disponible en la informacion proporcionada (no se detallan capacidades especificas del modelo base).
- Tool calling y function calling: no disponible.
- Capacidades de agente y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (idiomas no declarados en la model card).
- Capacidades especiales: modo de cuantizacion seleccionable en el runtime (`w4a16_fp8head`, `fp8`, `bf16`), decodificacion greedy con `--min-match 10` y comparacion against autoregresivo con `--compare-ar`.

## Casos de uso

- Generacion de texto de baja latencia en escritorio: con el fichero W4A16 + FP8 y LoopMax se superan 1.000 tok/s en una RTX 4090, lo que permite completar respuestas de cientos de tokens en decimas de segundo en aplicaciones interactivas de un solo usuario.
- Prototipado de tecnicas de decodificacion especulativa: el runtime sirve de banco de pruebas para evaluar drafters acoplados a las capas del modelo, con comparacion directa frente a la decodificacion secuencial integrada en el script.
- Asistentes conversacionales locales sin nube: el requisito de menos de 3 GB de VRAM permite ejecutar el modelo junto a otras aplicaciones en una GPU de consumo, manteniendo la conversacion en local.
- Evaluacion de calidad de cuantizacion: el script permite lanzar los mismos 48 problemas con pesos cuantizados y con pesos bf16 para medir coincidencia textual y tasa de acierto antes de decidir la variante de despliegue.
- Integracion en pipelines de generacion por lotes de un solo flujo: el runtime no es un servidor batcheado, por lo que encaja en procesos secuenciales como generacion de resumenes, etiquetado o completado en una unica GPU dedicada.
- Investigacion sobre transformers con bucle: los modelos Ouro permiten estudiar la reutilizacion de capas y su efecto en la latencia y la calidad, comparando el modo bf16 con y sin LoopMax (7,02x de aceleracion con los pesos originales).

## Benchmarks y rendimiento

| Metrica | Original Ouro-1.4B (token a token) | W4A16 + FP8 Head con LoopMax | BF16 con LoopMax |
|---|---|---|---|
| Velocidad (tok/s) | 76,66 | 1.012,94 | no disponible en tok/s (7,02x sobre 76,66) |
| Aceleracion relativa | 1x | 13,21x | 7,02x |
| VRAM | no disponible | menos de 3 GB | unos 5 GB |
| Coincidencia textual con pesos originales | referencia | 11 de 48 | identico por definicion |
| Aciertos en la prueba | referencia | uno menos que la referencia | referencia |

Condiciones de la medicion: una RTX 4090, 48 prompts, un usuario, decodificacion greedy, segun la model card. El factor de 13,21x combina LoopMax y la cuantizacion; con los mismos pesos en ambos lados, LoopMax aporto 7,02x sobre los originales y 5,66x sobre el fichero pequeno. La segunda variante pre-cuantizada, FP8, es mayor, mas lenta y puntuo peor en la prueba del autor, que recomienda empezar por la pequena. No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM: menos de 3 GB con el fichero W4A16 + FP8 Head (1,067 GiB de pesos) y unos 5 GB en modo bf16 con los pesos originales.
- GPU: NVIDIA con soporte de Triton y grafos CUDA; las mediciones se hicieron en una RTX 4090. No hay datos de otras GPU en la informacion disponible.
- GPU de consumo: si cabe, con el tier cuantizado, en cualquier GPU NVIDIA con al menos 3 GB de VRAM libre (no se confirma prueba en modelos concretos).
- Despliegue: el runtime propio `fast_serve_ouro_loopmax.py` con `torch`, `transformers`, `triton`, `safetensors` y `huggingface_hub`. Los pesos cuantizados no cargan en Transformers ni se menciona soporte de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: 1.012,94 tok/s en RTX 4090 con decodificacion greedy y un usuario; primer arranque con compilacion de kernels (espera adicional) y arranques posteriores en menos de un segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Velocidad medida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ouro-1.4B (ByteDance) | 1.400 M | no disponible | 76,66 tok/s en RTX 4090 token a token | no disponible | pesos originales en Hugging Face |
| Ouro-1.4B-LoopMax (haiquanlu) | 1.400 M | no disponible | 7,02x sobre los originales con el runtime de oneiron | no disponible | drafter en Hugging Face |
| Ouro-1.4B-LoopMax-Fast (oneiron-dev) | 1.400 M | no disponible | 1.012,94 tok/s en RTX 4090 | Apache 2.0 | Hugging Face, runtime y pesos cuantizados |

No se dispone de datos de benchmarks ni de otros modelos comparables de 1,4B en la informacion proporcionada.

## Limitaciones y advertencias

- Los pesos cuantizados producen un modelo ligeramente distinto: en la prueba del autor coincidieron con el texto de los pesos originales en 11 de 48 casos y acertaron uno menos. Si se necesita exactitud textual, usar `--quant-mode bf16`.
- El runtime esta disenado para un usuario y una GPU NVIDIA; no es un servidor con batching.
- Los ficheros cuantizados solo cargan con este runtime, no mediante Transformers.
- El primer arranque compila los kernels GPU, con una espera adicional; los siguientes arrancan en menos de un segundo.
- Las cifras de aceleracion se miden contra la decodificacion token a token del propio runtime, no contra otros motores de inferencia.
- La variante FP8 es mayor, mas lenta y obtuvo peor resultado que la W4A16 + FP8 Head; el autor recomienda esta ultima.
- Sesgos conocidos, riesgo de alucinacion e idiomas soportados: no disponible.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones de los modelos base upstream (ByteDance/Ouro-1.4B y haiquanlu/Ouro-1.4B-LoopMax), cuya licencia no figura en la informacion disponible.

## Enlaces

- Repositorio: https://huggingface.co/oneiron-dev/Ouro-1.4B-LoopMax-Fast
- Modelo base: https://huggingface.co/ByteDance/Ouro-1.4B
- Drafter LoopMax: https://huggingface.co/haiquanlu/Ouro-1.4B-LoopMax
- Metadatos de la release en JSON: https://huggingface.co/oneiron-dev/Ouro-1.4B-LoopMax-Fast/resolve/main/oneiron-release.json
- Referencia arXiv citada en las etiquetas: arXiv:2612.11533
