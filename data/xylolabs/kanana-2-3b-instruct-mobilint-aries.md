# Xylolabs/kanana-2-3b-instruct-Mobilint-ARIES

## Resumen

kanana-2-3b-instruct-Mobilint-ARIES es un paquete cuantizado y empaquetado en formato `.mxqpack` del modelo kakaocorp/kanana-2-3b-instruct, publicado por Xylolabs Inc. para su ejecución sobre la NPU Mobilint ARIES (MLA100). No es un modelo nuevo: es una conversión del SLM de 3B parámetros de Kakao a un formato propietario W8A16 (pesos en 8 bits, activaciones y salidas en 16 bits) que corre sobre el runtime `aries-rt` en `/dev/aries0`.

El modelo base, Kanana-2-3B-Instruct, es la segunda generación de SLM de Kakao, preentrenado desde cero sobre clústeres de TPU y afinado con supervisión y aprendizaje por refuerzo. Soporta coreano e inglés con un tokenizador optimizado para coreano y una ventana de contexto nativa de 32.768 tokens. Este paquete concreto está orientado a despliegue en hardware NPU, no a GPU convencional.

Su relevancia es acotada pero específica: permite ejecutar un SLM bilingüe coreano/inglés de 3B en una NPU de bajo consumo (24,66 W activos, 1,432 J/token medidos) con una pérdida de calidad mínima respecto a FP32 (KL de 0,0036 en WikiText-2, 97,66 % de coincidencia top-1).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3, segun tags del repo); detalles de capas no disponibles |
| Parametros totales | 3B (modelo base kanana-2-3b-instruct) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | 32.768 tokens (contexto nativo del modelo base) |
| Tipos de cuantizacion | W8A16 (Global8) en formato `.mxqpack` |
| Idiomas soportados | Coreano (ko), ingles (en) |
| Licencia | kanana-open-license (Kanana Open License Agreement) |
| Formato de pesos | `.mxqpack` (bundle para NPU Mobilint ARIES MLA100); no GGUF ni safetensors |

## Arquitectura y entrenamiento

El modelo base Kanana-2-3B-Instruct fue preentrenado desde cero por Kakao sobre clústeres de TPU y posteriormente sometido a fine-tuning supervisado y aprendizaje por refuerzo. La serie Kanana-2 incluye variantes de 3B, 1,3B y 0,9B; las versiones de 1,3B se derivan de la de 3B mediante un pipeline de poda en cascada y destilación (3B → 2B → 1,3B → 0,9B). Las variantes pequeñas emplean Sliding Window Attention con un esquema híbrido 3:1 de capas de ventana deslizante y atención completa, ventana de 1024 tokens, YaRN en las capas de atención completa y RoPE en las de ventana deslizante, lo que reduce el uso de KV-cache hasta un ~72,7 % a 32K de contexto. No se especifica si la variante de 3B aplica este mismo esquema.

El paquete de Xylolabs no altera la arquitectura: aplica cuantización W8A16 con agrupación Global8 y lo compila con `aries-open-compiler` (commit `ce5b43b`) para el runtime `aries-open-runtime` (>= `6217e32`). El modelo base referenciado es el commit `6a5d788996` de `kakaocorp/kanana-2-3b-instruct`.

## Capacidades

- Generación de texto en coreano e inglés con instrucciones.
- Razonamiento y seguimiento de instrucciones, reforzado mediante RL en el post-entrenamiento del modelo base.
- Tokenizador Kanana-2 con más de un 30 % de mejora de eficiencia en tokenización de coreano frente a la generación anterior.
- Contexto largo nativo de hasta 32.768 tokens.
- Ejecución en NPU Mobilint ARIES (MLA100) mediante `aries-rt` con decodificación greedy y prefill por lotes de 8 núcleos (`Global8`, `M=64`).
- Soporte de tool calling, agentes o modo de razonamiento extendido: no disponible en la información proporcionada.

## Casos de uso

- Asistentes conversacionales en coreano en dispositivos locales: el modelo gestiona diálogos multi-turno con hasta 32K tokens de contexto y una tokenización coreana optimizada, lo que reduce el coste por turno en comparación con tokenizadores genéricos.
- Despliegue en equipos con NPU ARIES sin GPU: el bundle `.mxqpack` se carga directamente en `/dev/aries0` mediante `aries-rt pack-llm`, con un consumo medido de 24,66 W activos, adecuado para estaciones de trabajo o appliances con presupuesto térmico limitado.
- Procesamiento de documentos largos en coreano e inglés: la ventana de 32.768 tokens permite resumir o extraer información de informes extensos en una sola pasada sin troceado agresivo.
- Aplicaciones de borde con requisitos de eficiencia energética: los 1,432 J/token medidos permiten estimar el coste energético de cargas de inferencia sostenidas en entornos con alimentación restringida.
- Traducción y asistencia bilingüe coreano-inglés: el modelo está entrenado en ambos idiomas y puede emplearse en herramientas internas de soporte o documentación para equipos mixtos.
- Prototipado de pipelines de generación de texto en entornos de investigación con hardware NPU: el paquete incluye manifiesto y hashes SHA-256 para verificar reproducibilidad antes de integrarlo en producción.

## Benchmarks y rendimiento

Datos medidos por el autor del paquete en Mobilint MLA100 (PCIe 4.0 x8, firmware 1.2.8, Ryzen 5 9600X, 64 GB DDR5, Ubuntu 26.04.1 LTS, decodificación greedy, prefill por lotes `Global8` con `M=64`), evaluados sobre WikiText-2 de 256 tokens y prompts de chat EN+KO frente a Hugging Face FP32:

| Metrica | Valor |
|---|---|
| Precision | W8A16 (Global8) |
| Tamano del fichero | 3,89 GB |
| DRAM de la NPU | 3,00 GiB |
| Wiki KL | 0,0036 (97,66 % top-1) |
| Chat KL | 0,0046 (96,48 % top-1) |
| Velocidad (`tg128`) | 17,22 tok/s |
| TTFT@13 | 190,3 ms |
| Consumo activo | 24,66 W |
| Energia por token | 1,432 J/tok |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- NPU Mobilint ARIES (MLA100) con 3,00 GiB de DRAM ocupados por el bundle; es el único acelerador soportado por el formato `.mxqpack`.
- No hay soporte documentado para GPU consumer (RTX 4090 u otras) ni para CUDA; el paquete no es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Despliegue mediante `aries-open-driver` y `aries-rt` de `aries-open-runtime` (>= `6217e32`) sobre `/dev/aries0`.
- Entorno de referencia medido: Ryzen 5 9600X, 64 GB DDR5, Ubuntu 26.04.1 LTS, enlace PCIe 4.0 x8.
- Rendimiento medido: 17,22 tok/s en `tg128`, TTFT de 190,3 ms a 13 tokens, 24,66 W activos y 1,432 J/token.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware |
|---|---|---|---|---|---|
| kanana-2-3b-instruct-Mobilint-ARIES | 3B | 32.768 | `.mxqpack` (W8A16) | kanana-open-license | NPU Mobilint ARIES MLA100 |
| kakaocorp/kanana-2-3b-instruct | 3B | 32.768 | safetensors (FP/BF16) | kanana-open-license | GPU/CPU generica |
| kakaocorp/kanana-2-1.3b-instruct | 1,3B | 32.768 | safetensors | kanana-open-license | GPU/CPU, orientado a dispositivo |

La diferencia principal frente al modelo base es el formato y el hardware objetivo: el paquete de Xylolabs solo es utilizable en NPU ARIES, mientras que el original de Kakao corre en GPUs convencionales. Frente a la variante de 1,3B, el modelo de 3B ofrece mayor capacidad a cambio de más memoria y cómputo.

## Limitaciones y advertencias

- La licencia Kanana Open License Agreement restringe el uso a desarrollo y servicios propios; la distribucion comercial embebida en dispositivos de terceros requiere una licencia separada de Kakao Corp.
- El paquete solo funciona en NPU Mobilint ARIES (MLA100) con el runtime `aries-rt`; no es portable a GPU ni a otros aceleradores.
- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por Mobilint, Inc.; Mobilint y ARIES son marcas de Mobilint.
- Idiomas limitados a coreano e inglés; no se documenta soporte para castellano ni otras lenguas.
- La cuantizacion W8A16 introduce una degradacion medible aunque pequena (KL 0,0036 en WikiText-2, 97,66 % top-1); en tareas sensibles a la precision numerica conviene validar frente a FP32.
- No se han publicado evaluaciones de sesgo, alucinacion ni robustez en la informacion disponible.
- El rendimiento medido (17,22 tok/s) corresponde a decodificacion greedy con prefill por lotes; cargas con sampling o prompts muy largos pueden variar.
- El repositorio no registra descargas ni likes en el momento de la consulta, por lo que no hay evidencia de uso en produccion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/kanana-2-3b-instruct-Mobilint-ARIES
- Modelo base: https://huggingface.co/kakaocorp/kanana-2-3b-instruct (commit `6a5d7889964c4c590299d16e309eabab1f73f8a9`)
- Coleccion Kanana-2 SLM: https://huggingface.co/collections/kakaocorp/kanana-2-slm
- Blog de Kakao sobre Kanana-2 SLM: https://tech.kakao.com/posts/826
- Compilador: https://github.com/XylolabsInc/aries-open-compiler (commit `ce5b43b`)
- Runtime: https://github.com/XylolabsInc/aries-open-runtime (>= `6217e32`)
- Driver: https://github.com/XylolabsInc/aries-open-driver (commit `13c3856`)
- Benchmarks del paquete: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
