# TendieLabs/DaisyRose-27B-exl3-6.00bpw-Qwen-MTP6

## Resumen

DaisyRose-27B es el primer modelo publicado por RadixArk, un modelo multimodal de razonamiento construido sobre Qwen3.8-27B y entrenado exclusivamente con aprendizaje por refuerzo, sin ajuste supervisado ni destilación. El entrenamiento se realizó sobre aproximadamente 1.200 tareas de agente de horizonte largo, con sesiones de hasta 1M de tokens, durante 18 días en 144 GPUs H200. El resultado principal es una mejora sustancial en tareas de terminal y de ingeniería de software: Terminal Bench 4.1 pass@1 pasa de 5,6 a 12,0.

La ficha que nos ocupa no es el modelo original, sino una cuantización de 6 bits en formato EXL3 (6,00 bpw) con el sufijo Qwen-MTP6, publicada por TendieLabs. Conserva la arquitectura, el tokenizador y la plantilla de chat del modelo base, así como la comprensión de imágenes y la ventana de contexto de 256K tokens, lo que la convierte en un reemplazo directo de Qwen3.8-27B en pilas de inferencia y post-entrenamiento existentes.

Su relevancia actual radica en que ofrece un modelo de razonamiento multimodal con capacidades de agente de horizonte largo en un paquete de 22,7 GB, apto para GPUs de gama alta de consumo con cuantización de 6 bits, bajo licencia Apache-2.0 y con pesos en safetensors compatibles con transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (hereda la de Qwen3.8-27B) |
| Parametros totales | 11.348.546.944 (según safetensors del repo; el modelo base declara 27B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 256K tokens |
| Tipos de cuantizacion | EXL3 a 6,00 bpw (esta ficha); el modelo base ofrece BF16, FP8 y NVFP4 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

DaisyRose-27B mantiene la arquitectura del modelo base Qwen3.8-27B, un transformer multimodal con comprensión de imágenes, tokenizador y plantilla de chat sin cambios. La innovación principal no está en la arquitectura sino en el procedimiento de entrenamiento: el modelo se entrenó únicamente con aprendizaje por refuerzo, sin ajuste supervisado ni destilación, sobre unas 1.200 tareas de agente de horizonte largo con sesiones de hasta 1M de tokens durante 18 días en 144 GPUs H200. El modelo base emplea un modo de razonamiento (thinking mode) con ajustes recomendados de temperatura 1,0, top_p 0,95, top_k 20, min_p 0 y esfuerzo de razonamiento xhigh.

La versión aquí descrita es una cuantización EXL3 de 6,00 bpw realizada por TendieLabs sobre los pesos del modelo original, con el sufijo Qwen-MTP6. No se dispone de información sobre el proceso de cuantización más allá del formato y el nivel de bits. El modelo base también publica un borrador DSpark para decodificación especulativa, aunque no se confirma que esta cuantización lo incluya.

## Capacidades

- Generación de texto y razonamiento multimodal con comprensión de imágenes (pipeline image-text-to-text).
- Razonamiento de horizonte largo en tareas de agente, con sesiones de hasta 1M de tokens durante el entrenamiento.
- Ejecución de tareas de terminal y de ingeniería de software (Terminal Bench, SWE Bench, DeepSWE).
- Razonamiento matemático y científico de nivel avanzado (GPQA Diamond, HLE).
- Seguimiento de instrucciones complejas (IFBench).
- Modo de razonamiento con etiquetas think y esfuerzo de razonamiento configurable (xhigh por defecto en la plantilla).
- Compatibilidad con endpoints (tag endpoints_compatible).
- Soporte de tool calling y function calling: no disponible explícitamente en la información proporcionada.
- Capacidades multilingües: no disponible.

## Casos de uso

- Automatización de tareas de terminal: el modelo puede operar en entornos de línea de comandos para ejecutar secuencias de comandos, depurar fallos y encadenar pasos multi-turno, aprovechando su entrenamiento específico en tareas de agente de horizonte largo y su puntuación de 12,0 en Terminal Bench 4.1.
- Ingeniería de software asistida: con 94,7 en SWE Bench Pro v2, resulta adecuado para resolver incidencias en repositorios reales, generar parches y validar cambios dentro de pipelines de CI/CD.
- Análisis de documentos e imágenes: al conservar la comprensión de imágenes del modelo base, puede extraer información de capturas, diagramas o documentos escaneados y combinarla con razonamiento textual en una sola sesión.
- Asistentes de investigación con contexto largo: su ventana de 256K tokens permite procesar artículos completos, bases de código extensas o historiales de conversación prolongados sin truncamiento.
- Razonamiento científico y técnico: con 90,7 en GPQA Diamond y 34,3 en HLE, sirve para responder preguntas de nivel experto en dominios como física, química o biología, con modo de razonamiento activado.
- Despliegue en hardware de gama alta de consumo: al ocupar 22,7 GB en cuantización de 6 bits, puede ejecutarse en GPUs con 24 GB o más de VRAM, lo que facilita prototipado local y entornos de desarrollo sin clústeres dedicados.
- Sustitución directa en pilas existentes: al mantener tokenizador, plantilla de chat y arquitectura de Qwen3.8-27B, se puede integrar como reemplazo en infraestructuras de inferencia y post-entrenamiento ya montadas para el modelo base.

## Benchmarks y rendimiento

Resultados publicados por el autor del modelo base (DaisyRose-27B en BF16/FP8, no específicos de esta cuantización EXL3):

| Benchmark | DaisyRose-27B | Qwen3.8-27B | Muse Glimmer-30B | Qwen3.6-35B-A3B | MiMo V2.6 Flash | Inkling 2 Small | Beam 1.0 | Muse Spark Open | GPT-6 Luna |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Parámetros activados | 27B | 27B | 30B | 3B | 15B | 17B | 23B | 42B | – |
| Parámetros totales | 27B | 27B | 30B | 35B | 309B | 594B | 501B | 816B | – |
| Terminal Bench 4.1 | 12,0 | 5,6 | 0,5 | 0,0 | 16,1 | 13,0 | 6,4 | 6,6 | 15,2 |
| Terminal Bench 2.1 | 75,5 | 73,0 | 51,7 | 44,9 | 87,6 | 81,3 | 80,1 | 76,4 | 73,0 |
| DeepSWE v1.1 | 46,2 | 42,2 | 4,4 | 0,0 | 67,9 | 72,1 | 43,3 | 60,0 | 66,6 |
| SWE Bench Pro v2 | 94,7 | 91,3 | 80,4 | 73,3 | – | 97,7 | – | 95,0 | – |
| HLE (solo texto) | 34,3 | 33,9 | 22,0 | 22,2 | 35,1 | 44,1 | 34,7 | 43,9 | 38,5 |
| IFBench | 82,4 | 79,5 | 77,0 | 64,4 | – | – | 79,6 | – | – |
| GPQA Diamond | 90,7 | 89,2 | 83,5 | 86,0 | 88,7 | 93,0 | 90,6 | 89,0 | 90,5 |

No se han publicado resultados específicos para la cuantización EXL3 de 6,00 bpw en la información disponible; los valores corresponden al modelo original en BF16/FP8, que según el autor difieren en menos de un punto entre sí en todos los benchmarks ejecutados en ambos formatos.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 22,7 GB para los pesos en EXL3 de 6,00 bpw, más el espacio para caché KV, que crece con la longitud de contexto hasta los 256K tokens.
- GPUs recomendadas: H200 o H100 para contextos largos y despliegue de producción; A100 80 GB como alternativa; RTX 4090 (24 GB) para inferencia en cuantización de 6 bits con contextos moderados.
- Cabe en GPU de consumo: sí, en GPUs con 24 GB o más de VRAM, como la RTX 4090, siempre que se limite la longitud de contexto para no agotar la memoria con la caché KV.
- Opciones de despliegue: transformers (librería declarada); no se confirma compatibilidad con vLLM, llama.cpp, Ollama o TGI para el formato EXL3 en la información proporcionada.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Contexto | Terminal Bench 4.1 | SWE Bench Pro v2 | Licencia | Disponibilidad |
| --- | ---: | ---: | ---: | ---: | --- | --- |
| DaisyRose-27B (esta ficha, EXL3 6 bpw) | 11,3B (según safetensors) | 256K | 12,0 (modelo base) | 94,7 (modelo base) | Apache-2.0 | Hugging Face |
| Qwen3.8-27B (modelo base) | 27B | 256K | 5,6 | 91,3 | No disponible | Hugging Face |
| Muse Glimmer-30B | 30B | No disponible | 0,5 | 80,4 | No disponible | Hugging Face |
| Qwen3.6-35B-A3B | 35B (3B activos) | No disponible | 0,0 | 73,3 | No disponible | Hugging Face |

## Limitaciones y advertencias

- La cuantización EXL3 de 6,00 bpw puede introducir degradación respecto al modelo original en BF16/FP8, aunque el autor del modelo base indica que las diferencias entre BF16 y FP8 son inferiores a un punto; no hay datos sobre EXL3.
- Discrepancia entre los parámetros declarados (27B en el modelo base) y los del repo safetensors (11,3B), lo que conviene verificar antes de dimensionar el despliegue.
- Riesgo de alucinación inherente a los modelos de razonamiento, especialmente en HLE (34,3) y en tareas de dominio muy específico.
- Idiomas soportados no documentados; no se garantiza un rendimiento multilingüe equilibrado.
- El entrenamiento se realizó exclusivamente con RL sobre unas 1.200 tareas de agente, lo que puede sesgar el comportamiento hacia ese tipo de tareas y reducir la generalización en otros dominios.
- Licencia Apache-2.0 permite uso comercial, pero conviene revisar la licencia enlazada del modelo base para confirmar condiciones adicionales.
- No se confirma soporte de tool calling ni compatibilidad con motores de inferencia distintos de transformers para este formato.
- El contexto de 256K exige gestión cuidadosa de la memoria KV en GPUs de consumo.

## Enlaces

- Repositorio de esta cuantización: https://huggingface.co/TendieLabs/DaisyRose-27B-exl3-6.00bpw-Qwen-MTP6
- Modelo base BF16: https://huggingface.co/RadixArk/DaisyRose-27B
- Modelo base FP8: https://huggingface.co/RadixArk/DaisyRose-27B-FP8
- Modelo base NVFP4: https://huggingface.co/RadixArk/DaisyRose-27B-NVFP4
- Borrador DSpark: https://huggingface.co/RadixArk/Qwen3.8-27B-DSpark
- Modelo Qwen3.8-27B: https://huggingface.co/Qwen/Qwen3.8-27B
- Blog de RadixArk: https://www.radixark.com/blog/daisyrose-27b
- Licencia del modelo base: https://huggingface.co/RadixArk/DaisyRose-27B/blob/main/LICENSE
- Paper de SWE Bench Pro v2: https://arxiv.org/html/2611.16289#S4.T3
- Leaderboard de Terminal Bench: https://www.tbench.ai/leaderboard
- Vals.ai Terminal Bench 4: https://www.vals.ai/benchmarks/terminal-bench-4
- Artificial Analysis Qwen3.8: https://artificialanalysis.ai/models/qwen3-8-27b
- Artificial Analysis Qwen3.6: https://artificialanalysis.ai/models/qwen3-6-35b-a3b
- Model card de Muse Glimmer-30B: https://huggingface.co/meta-models/Muse-Glimmer-30B
- Model card de Inkling 2 Small: https://thinkingmachines.ai/model-card/inkling-2-small/
- Model card de Beam 1.0: https://huggingface.co/reflection/Beam-1.0-501B-A23B
- Model card de Muse Spark Open: https://huggingface.co/meta-models/Muse-Spark-Open-816B-A42B
