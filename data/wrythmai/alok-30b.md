# WrythmAI/Alok-30B

## Resumen

Alok-30B es un modelo multimodal de razonamiento de 29.776.626.688 parámetros (aproximadamente 29,78B) desarrollado por Wrythm AI, fundada por Shivraj Gurjar, y publicado bajo licencia Apache 2.0. Se trata de un modelo denso (no MoE) que unifica generación de texto, razonamiento matemático y científico, ingeniería de software, automatización de terminal y grounding multimodal de documentos e interfaces gráficas, todo dentro de un único checkpoint. Su arquitectura se basa en el modelo base meta-models/Muse-Glimmer-1.5-30B y se distribuye en formato safetensors BF16 con la librería transformers.

El modelo destaca por combinar una ventana de contexto nativa de 1.000.000 de tokens con cuatro modos de razonamiento conmutables por petición mediante el parámetro `reasoning_effort` (off, low, medium y high), lo que permite ajustar la profundidad de cadena de pensamiento y la latencia sin cambiar de checkpoint. Además, cubre inglés y hindi (incluyendo escritura devanagari) y admite peticiones de imagen y texto, lo que lo sitúa en la categoría image-text-to-text.

Su relevancia actual radica en ofrecer capacidades de nivel frontera en un tamaño que cabe en una sola GPU o en configuraciones cuantizadas, con un ecosistema abierto que incluye cuantizaciones GGUF oficiales y un modelo asistente para decodificación especulativa. Con apenas 179 descargas y 1 like en el Hub en el momento de la consulta, se trata de un lanzamiento muy reciente (creado el 26 de diciembre de 2026) cuya adopción todavía está por consolidarse.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (image-text-to-text), basado en meta-models/Muse-Glimmer-1.5-30B |
| Parámetros totales | 29.776.626.688 (≈29,78B) |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 1.000.000 de tokens (1M) |
| Tipos de cuantización | BF16 (pesos maestros, 12 shards, 59,58 GB); FP8; GGUF Q8_0, Q6_K, UD-Q4_K_XL; mmproj para visión |
| Idiomas soportados | Inglés (en), hindi (hi) y multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (BF16) y GGUF |

## Arquitectura y entrenamiento

Alok-30B es un transformer denso de aproximadamente 29,78B de parámetros construido sobre el modelo base meta-models/Muse-Glimmer-1.5-30B. Al ser denso, todos los parámetros participan en cada token generado, lo que simplifica el despliegue frente a arquitecturas MoE pero implica un coste de cómputo proporcional al tamaño completo. El checkpoint integra capacidades de visión (pipeline image-text-to-text) y un mecanismo de razonamiento híbrido con cuatro niveles seleccionables por petición: `Alok Instant` (sin cadena de pensamiento), `Alok Low`, `Alok Medium` y `Alok High`, controlados mediante el campo `reasoning_effort` con valores `"off"`, `"low"`, `"medium"` y `"high"`.

La model card menciona etiquetas think para el modo de razonamiento, si bien el modo Instant se presenta con cero fugas de pensamiento (0/26). El ecosistema incluye un modelo asistente separado, Alok-30B-assistant (1,75 GB), descrito como un borrador paralelo por bloques DFlash-2 con cabeza de supervivencia D3Tree y DTW sin deriva, orientado a decodificación especulativa. Asimismo, el repositorio de GitHub citado incluye componentes como AlokMetalDecoderV4 y el motor Alok High. No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Generación de texto conversacional en inglés y hindi (incluida escritura devanagari).
- Razonamiento matemático y científico con cuatro niveles de profundidad controlables por petición.
- Generación de código e ingeniería de software, con verificación ejecutable de soluciones.
- Automatización de terminal y ejecución de comandos (CLI/SQLite).
- Capacidades multimodales de visión: grounding de documentos e interfaces gráficas de escritorio.
- Ventana de contexto nativa de 1.000.000 de tokens para tareas de contexto largo.
- Modo de razonamiento híbrido con conmutación instantánea entre Instant, Low, Medium y High.
- Soporte multilingüe más allá del inglés y el hindi (etiqueta multilenguaje en los metadatos).
- Compatibilidad con endpoints y despliegue vía transformers.

## Casos de uso

- Asistencia en ingeniería de software: el modelo puede resolver tareas de programación con verificación ejecutable de pruebas, integrándose en pipelines de CI/CD para corregir y validar parches antes de fusionarlos, gracias a su modo High con pass@4 del 100% en Stateful SWE.
- Atención al cliente en hindi e inglés: al soportar ambos idiomas y una ventana de 1M tokens, puede gestionar conversaciones multi-turno extensas y recuperar información de historiales largos sin truncar el contexto.
- Automatización de terminal y bases de datos: con el modo Medium alcanza un 100% en CLI/SQLite según los datos del autor, lo que lo hace apto para agentes que ejecutan comandos y consultas SQL de forma verificable.
- Analysis documental multimodal: el pipeline image-text-to-text permite extraer y razonar sobre información de documentos e interfaces gráficas, útil en tareas de grounding de escritorio y formularios.
- Tutorización matemática y científica: los niveles Low y High permiten adaptar la profundidad de razonamiento a la dificultad del problema, con un rendimiento del 100% en HLE Physics en modo Low.
- Razonamiento de contexto largo: su ventana de 1.000.000 de tokens permite analizar repositorios completos, libros o registros extensos en una sola pasada.
- Respuestas de baja latencia: el modo Instant (sin cadena de pensamiento) ofrece respuestas inmediatas con un 86,59% en HumanEval y un 95,0% en GSM8K, adecuado para aplicaciones interactivas sensibles a la latencia.
- Despliegue con decodificación especulativa: combinando el modelo maestro con Alok-30B-assistant se puede acelerar la generación en entornos de producción.

## Benchmarks y rendimiento

Los datos provienen de la model card del autor; no se indican las condiciones exactas de evaluación para todas las métricas.

| Modo | Benchmark | Resultado |
|---|---|---|
| Instant (off) | ARC-C | 96,7% |
| Instant (off) | GSM8K | 95,0% |
| Instant (off) | HumanEval | 86,59% |
| Low | HLE Physics | 100,0% |
| Low | ARC-C | 96,7% |
| Low | MATH-500 | 78,0% |
| Low | MBPP | 77,5% |
| Medium | FrontierCode SWE | 92,9% |
| Medium | CLI/SQLite | 100,0% |
| Medium | HLE | 92,9% |
| High | HumanEval ZO | 95,12% (96,34% p@4) |
| High | Stateful SWE | 92,9% (100% p@4) |
| High | GUI y HLE | 100% |

La model card cita además un 95,8% en una categoría de razonamiento científico y matemático cuyo benchmark concreto no se detalla en la información disponible. No se han publicado comparativas de estos resultados con modelos similares en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para BF16: los pesos maestros ocupan 59,58 GB en 12 shards, por lo que la inferencia en BF16 requiere al menos dos GPU de 80 GB (A100/H100) o una única GPU con memoria suficiente y soporte de FP8 (el repositorio incluye un motor FP8).
- Cuantizaciones GGUF: Q8_0 (98,92% de retención de calidad declarada), Q6_K (98,63%) y UD-Q4_K_XL (96,42%), lo que permite reducir la huella para caber en GPUs de consumo de gama alta.
- GPU recomendadas: A100 o H100 de 80 GB para BF16; RTX 4090 (24 GB) viable con cuantizaciones agresivas como UD-Q4_K_XL.
- Cabe en GPU de consumo solo con cuantización; en BF16 no es viable en una RTX 4090.
- Opciones de despliegue: librería transformers (pipeline image-text-to-text), GGUF vía llama.cpp/Ollama, más los scripts y motores del repositorio de GitHub (AlokMetalDecoderV4, Alok High). No se confirma soporte de vLLM o TGI en la información disponible.
- Decodificación especulativa: la integración con Alok-30B-assistant (1,75 GB) está orientada a acelerar la generación.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría o tamaño, por lo que no se puede elaborar una tabla comparativa fiable.

## Limitaciones y advertencias

- Es un lanzamiento muy reciente (creado en diciembre de 2026) con adopción limitada (179 descargas, 1 like), por lo que la madurez de sus herramientas y comunidad está por verificar.
- Los benchmarks proceden de la model card del propio autor y, en varios casos, no se especifican las condiciones de evaluación ni el detalle de los benchmarks citados (por ejemplo, la categoría del 95,8%).
- El modelo base es meta-models/Muse-Glimmer-1.5-30B, por lo que puede heredar sesgos y limitaciones del mismo; no se documentan análisis de sesgo.
- Riesgo de alucinación inherente a los modelos de lenguaje densos, especialmente en el modo Instant sin cadena de pensamiento.
- El soporte de idiomas verificado se limita a inglés e hindi; el alcance real del etiquetado "multilingüe" no está documentado.
- El modo Instant presenta fugas de razonamiento reportadas como cero, pero no hay evaluación independiente que lo confirme.
- La licencia Apache 2.0 permite uso comercial, pero el modelo se apoya en un modelo base cuyas condiciones de uso conviene revisar.
- El tamaño en BF16 (59,58 GB) y el contexto de 1M requieren hardware de gama alta y configuraciones de memoria específicas para producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WrythmAI/Alok-30B
- Cuantizaciones GGUF oficiales: https://huggingface.co/WrythmAI/Alok-30B-GGUF
- Modelo asistente (drafter): https://huggingface.co/WrythmAI/Alok-30B-assistant
- Repositorio de código en GitHub: https://github.com/wrythmai/Alok-30B
- Colección oficial: https://huggingface.co/collections/WrythmAI/alok-30b-6b2f8e1718d2a81a94884c5a
- Sitio web de Wrythm AI: https://wrythm.tech
- Cuenta de X: https://x.com/wrythmai
- Contacto: ai@wrythm.tech
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
