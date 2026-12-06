# quantum-suite/HeartMuLa-3B-Quantum-MLX

## Resumen

HeartMuLa 3B — Quantum MLX es una conversión no oficial del modelo fundacional de música HeartMuLa (variante `happy-new-year`, 3B parámetros) al formato MLX, cuantizado en precisiones de 8, 6 y 4 bits para su ejecución en Apple Silicon. Lo publica el proyecto quantum-suite, que mantiene el ecosistema Quantum Music Composer, y empaqueta junto al modelo de lenguaje el decodificador HeartCodec (en fp32, compartido por las tres variantes) que convierte los tokens generados en audio. El modelo base genera canciones a partir de letras y etiquetas de estilo, y esta conversión está pensada para integrarse en dicha aplicación de escritorio, no como sustituto directo de la librería PyTorch original.

El repositorio no incluye el tokenizador (Llama-3), que se descarga desde el repositorio upstream `HeartMuLa/HeartMuLaGen`. La licencia es Apache-2.0, heredada del modelo original, y el peso total del repositorio es de 18,76 GB, aunque cada variante requiere aproximadamente entre 9,67 y 11,23 GB de descarga incluyendo el códec.

Es relevante porque permite ejecutar un modelo generativo de música de 3B parámetros en memoria unificada de 16 GB en equipos Mac, algo que en formato original (safetensors fp32/bf16) sería inviable en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de lenguaje transformer con decodificador de audio HeartCodec (no se detalla la arquitectura interna exacta en la model card) |
| Parametros totales | Aproximadamente 3B (modelo de lenguaje) + decodificador HeartCodec (tamaño no especificado) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 8 bits, 6 bits y 4 bits (MLX affine, group size 64, pesos `uint32` empaquetados con escalas y sesgos en `bfloat16`) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors re-troceados para MLX (shards propios), manifiesto `quantum-model.json` y `qmc-model.json` |

## Arquitectura y entrenamiento

El modelo base HeartMuLa es una familia de modelos fundacionales de música que genera canciones a partir de letras y etiquetas de estilo, según se describe en el paper arXiv 2601.10547. Esta conversión concreta no entrena ni ajusta nada: parte de los pesos de `HeartMuLa/HeartMuLa-oss-3B-happy-new-year` y `HeartCodec-oss-20260123` y aplica cuantización afín MLX sobre las capas lineales del backbone y del decodificador, con group size 64. La proyección de entrada y las cabezas de salida (`projection`, `codebook0_head`, `audio_heads.*`) se mantienen sin cuantizar, mientras que embeddings, normalizaciones y sesgos se guardan en `bfloat16`.

El códec incluido es únicamente la mitad decodificadora de HeartCodec (se descartan el encoder y el estado EMA), con normalización de pesos plegada y pesos en `float32` sin cuantizar, idénticos en las tres variantes. Los shards se han reorganizado respecto a los originales (4 + 2 shards) y los nombres de tensores del modelo de lenguaje se conservan, añadiendo `.scales` y `.biases` junto a cada peso cuantizado. No se detalla en la información disponible la composición del dataset de entrenamiento ni si hubo RLHF/DPO.

## Capacidades

- Generación de música a partir de letras y etiquetas de estilo (text-to-music / text-to-audio).
- Producción de audio mediante el decodificador HeartCodec a partir de los tokens generados por el modelo de lenguaje.
- Tres niveles de cuantización (8, 6 y 4 bits) para ajustar uso de memoria y fidelidad.
- Ejecución nativa en Apple Silicon mediante MLX.
- No se documentan en la model card capacidades de tool calling, agentes, visión, audio de entrada ni modo de razonamiento.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Composición asistida en escritorio: integrado en Quantum Music Composer, el modelo permite generar borradores de canciones a partir de letras y estilos en un Mac con 16 GB de memoria unificada, sin depender de servicios en la nube.
- Prototipado rápido de ideas musicales: con la variante q4 (3,37 GB de modelo de lenguaje) se pueden generar varias propuestas en local para evaluar estilos antes de una producción más cuidada.
- Generación de bandas sonoras para vídeo o juegos: el pipeline text-to-audio permite crear fragmentos musicales a partir de descripciones de estilo, útil en flujos de trabajo de creadores individuales.
- Experimentación con cuantización: al ofrecer tres precisiones del mismo modelo, sirve para estudiar el impacto de 8/6/4 bits en la calidad del audio generado sobre el mismo hardware.
- Investigación en modelos fundacionales de música: permite reproducir y analizar el comportamiento del modelo HeartMuLa en entornos Apple sin montar un stack PyTorch/CUDA.
- Demos y aplicaciones educativas: al caber en 16 GB de memoria unificada, facilita talleres y demostraciones de generación musical en portátiles Mac.
- Evaluación de despliegue local frente a nube: útil para comparar latencia y coste de inferencia local frente a APIs de generación musical.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Memoria unificada recomendada: 16 GB para las tres variantes (según la model card).
- Descarga total por variante (incluyendo el códec compartido de 6,29 GB en fp32): 11,23 GB (q8), 10,45 GB (q6) y 9,67 GB (q4).
- Tamaño del modelo de lenguaje por variante: 4,94 GB (q8), 4,16 GB (q6) y 3,37 GB (q4).
- Hardware objetivo: Apple Silicon (MLX). No se documenta soporte para GPU NVIDIA ni CUDA.
- Despliegue: mediante Quantum Music Composer y su almacén de modelos compartido; no es un reemplazo directo para PyTorch ni para `heartlib`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HeartMuLa 3B — Quantum MLX (esta ficha) | ~3B | No disponible | MLX cuantizado (8/6/4 bits) | Apache-2.0 | Hugging Face (quantum-suite) |
| HeartMuLa/HeartMuLa-oss-3B-happy-new-year | ~3B | No disponible | Safetensors (PyTorch) | Apache-2.0 | Hugging Face (oficial) |
| HeartMuLa/HeartCodec-oss-20260123 | No disponible | No aplica | Safetensors | Apache-2.0 | Hugging Face (oficial) |

No se dispone de información sobre otros modelos de generación musical comparables en la búsqueda realizada; los resultados web obtenidos no son relevantes para esta comparativa.

## Limitaciones y advertencias

- Es una conversión no oficial: no procede del equipo HeartMuLa y no está validada por ellos.
- No es un reemplazo directo de la librería PyTorch ni de `heartlib`; solo funciona a través de Quantum Music Composer.
- El tokenizador no está incluido en el repositorio y debe descargarse de `HeartMuLa/HeartMuLaGen` en una revisión fijada.
- La cuantización a 4 y 6 bits puede degradar la calidad del audio generado respecto al modelo original; no se documentan métricas de dicha degradación.
- Solo se distribuye la mitad decodificadora del códec; no se puede usar para tareas que requieran el encoder.
- No se documentan sesgos, idiomas soportados ni limitaciones de contexto; se desconoce el comportamiento multilingüe.
- Riesgo de alucinación y de resultados musicales incoherentes inherente a los modelos generativos; no hay evaluación publicada.
- Aunque la licencia es Apache-2.0, conviene verificar las condiciones del modelo base y del códec upstream antes de un uso comercial.
- Requiere hardware Apple Silicon; no hay soporte documentado para otras plataformas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/quantum-suite/HeartMuLa-3B-Quantum-MLX
- Modelo base (lenguaje): https://huggingface.co/HeartMuLa/HeartMuLa-oss-3B-happy-new-year/tree/41d4faafc5bde6990bf8505daa70840fb3c4a3e7
- Códec base: https://huggingface.co/HeartMuLa/HeartCodec-oss-20260123/tree/58ec14fd02a123316e4fdaa9fe49fa7a902d1a6f
- Tokenizador (Llama-3): https://huggingface.co/HeartMuLa/HeartMuLaGen/tree/6f76e891c10ef8ae50fa6f2fb48fab783f3ce1d7
- Paper: https://arxiv.org/abs/2601.10547
- Repositorio de la librería original: https://github.com/HeartMuLa/heartlib
- Conversor Quantum Music Composer: https://github.com/exalandru/Quantum-Music-Composer
