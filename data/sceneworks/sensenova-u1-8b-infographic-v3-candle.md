# SceneWorks/sensenova-u1-8b-infographic-v3-candle

## Resumen

sensenova-u1-8b-infographic-v3-candle es una conversión al ecosistema Candle (framework de tensores en Rust desarrollado por Hugging Face) del modelo SenseNova-U1-8B-MoT-Infographic-V3, un modelo de 8.000 millones de parámetros afinado por SenseNova para la generación de infografías. El repositorio lo publica SceneWorks y su función principal no es crear un modelo nuevo, sino ofrecer pesos cuantizados en formato GGML/GGUF listos para inferencia nativa con Candle en Windows y Linux, evitando la dependencia de MLX (exclusivo de macOS).

El modelo base emplea una arquitectura de tipo Mixture-of-Transformers (MoT), según se deduce del sufijo "MoT" del identificador, y está especializado en la síntesis de contenido visual estructurado tipo infografía. Esta conversión concreta proporciona dos niveles de cuantización: un tier q4 (Q4_1) derivado sin pérdida del tier q4 de MLX y un tier q8 (Q8_0) cuantizado a partir de los pesos en bf16. El repositorio ocupa 32,7 GB e incluye safetensors y bloques GGUF.

La relevancia actual del artefacto es de infraestructura: permite ejecutar un modelo de infografías de 8B en entornos Rust/Candle con cuantización de 4 y 8 bits, lo que facilita el despliegue multiplataforma (Windows/Linux) sin recurrir a stacks de Python o MLX. No obstante, la información pública disponible es muy limitada: no se detallan idiomas, pipeline ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Transformers (MoT), segun el identificador del modelo base; detalles no disponibles |
| Parametros totales | 8B (segun el identificador del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | q4 (Q4_1, convertido sin perdida desde MLX q4) y q8 (Q8_0, desde pesos bf16); normas y embeddings en denso |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF/GGML (bloques U8 `{base}.weight` con forma [out, in/32, block_bytes]), config.json con `quantization: {bits, storage: ggml}` |

## Arquitectura y entrenamiento

La model card de esta conversión no aporta detalles sobre la arquitectura interna ni sobre el proceso de entrenamiento del modelo base. El identificador del modelo original (SenseNova-U1-8B-MoT-Infographic-V3) indica una arquitectura Mixture-of-Transformers con 8.000 millones de parámetros, afinada específicamente para generación de infografías (la etiqueta "Infographic" y la versión "V3" sugieren una tercera iteración del ajuste). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO.

La innovación técnica documentada en este repositorio es exclusivamente de formato y despliegue: cada capa lineal cuantizada se representa como un único tensor U8 `{base}.weight` de forma [out, in/32, block_bytes], lo que permite una carga eficiente en Candle. El tier q4 se obtiene por conversión sin pérdida desde el tier q4 de MLX (mismo checkpoint `34f24bc8`), mientras que el q8 se cuantiza directamente desde los pesos bf16. Las capas de normalización y los embeddings permanecen en precisión densa. La construcción se realizó con `candle_gen::ggml_tier` del repositorio SceneWorks/inference.

## Capacidades

- Generación de infografías: el modelo base está afinado específicamente para producir contenido visual estructurado tipo infografía.
- Generación de texto y contenido multimodal: no disponible en detalle; el sufijo "U1" del modelo base sugiere una arquitectura unificada, pero la información pública no lo confirma.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (los idiomas no están declarados en la ficha).
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Generación automatizada de infografías para medios digitales: el modelo está afinado para este dominio concreto, por lo que puede producir borradores de infografía a partir de datos estructurados en pipelines editoriales.
- Despliegue en entornos Windows/Linux con Candle: al ofrecer tiers GGML nativos, permite integrar el modelo en aplicaciones Rust sin depender de Python ni de MLX, lo que encaja en productos de escritorio o servicios ligeros.
- Prototipado en hardware de consumo: el tier q4 (Q4_1) reduce el peso del modelo respecto a bf16 y facilita pruebas en GPU de gama media o incluso CPU.
- Investigación en cuantización: los dos tiers (q4 sin pérdida desde MLX y q8 desde bf16) permiten comparar el impacto de la cuantización en la calidad de salida de infografías.
- Servicios de generación de contenido visual bajo licencia permisiva: la licencia Apache 2.0 del repositorio facilita su integración en productos comerciales, siempre que se respeten las condiciones del modelo base.
- Evaluación comparativa de backends: sirve para contrastar el rendimiento de Candle frente a MLX en la misma tarea, dado que ambos tiers derivan del mismo checkpoint.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Como referencia orientativa, un modelo de 8B en q4 (Q4_1) requiere del orden de 5-7 GB de pesos, y en q8 (Q8_0) del orden de 8-10 GB, más overhead de activaciones y contexto; estas cifras no están confirmadas por el autor.
- GPU recomendadas: no disponible en la documentación.
- Compatibilidad con GPU de consumo: no confirmada; el tier q4 podría caber en GPUs con 8-12 GB de VRAM, pero no hay datos del autor que lo verifiquen.
- Opciones de despliegue: Candle (librería nativa del repositorio); el formato GGML/GGUF podría ser compatible con otras herramientas, pero la model card solo menciona Candle.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| sensenova-u1-8b-infographic-v3-candle | 8B | no disponible | safetensors, GGUF (Candle) | Apache 2.0 | Conversion Candle para Windows/Linux |
| SceneWorks/sensenova-u1-8b-infographic-v3-mlx | 8B | no disponible | MLX | Apache 2.0 (presumible) | Tier original para macOS |
| sensenova/SenseNova-U1-8B-MoT-Infographic-V3 | 8B | no disponible | no disponible | no disponible | Modelo base original |

No se dispone de información suficiente para comparar rendimiento con alternativas de la misma categoría (generación de infografías).

## Limitaciones y advertencias

- La información pública es muy escasa: no se declaran idiomas, pipeline, contexto ni benchmarks, lo que dificulta evaluar su idoneidad en producción.
- Al ser una conversión de cuantización, puede introducir degradación de calidad respecto a los pesos bf16 originales, especialmente en el tier q4, aunque el autor afirma que la conversión desde MLX q4 es sin pérdida.
- Riesgo de alucinación y sesgos: no documentado por el autor; debe asumirse el comportamiento típico de un modelo de 8B sin evaluación publicada.
- Restricciones de licencia: el repositorio es Apache 2.0, pero debe verificarse la licencia del modelo base SenseNova-U1-8B-MoT-Infographic-V3 antes de uso comercial.
- El soporte está limitado a Candle en Windows/Linux; para macOS se remite a los tiers MLX, lo que implica mantener dos stacks distintos.
- No hay garantías de mantenimiento: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere un artefacto recién publicado y sin validación comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/SceneWorks/sensenova-u1-8b-infographic-v3-candle
- Modelo base: https://huggingface.co/sensenova/SenseNova-U1-8B-MoT-Infographic-V3
- Tier MLX de referencia: https://huggingface.co/SceneWorks/sensenova-u1-8b-infographic-v3-mlx
- Repositorio de inferencia SceneWorks: https://github.com/SceneWorks/inference (referenciado como SceneWorks/inference en la model card)
- Candle (framework): https://github.com/huggingface/candle
