# vycecrash/gemma4-26b-a4b-iq2-vyce

## Resumen

`gemma4-26b-a4b-iq2-vyce` es un snapshot sin modificar del repositorio `unsloth/gemma-4-26B-A4B-it-GGUF`, publicado por el usuario vycecrash con el objetivo de preservar una copia estable de un modelo que funciona, ante posibles cambios en el repositorio original. No se trata de un modelo nuevo ni de un afinado: los pesos se redistribuyen tal cual, bajo la licencia Apache 2.0 del modelo original.

El modelo subyacente es `google/gemma-4-26B-A4B-it`, un modelo de la familia Gemma 4 de Google con arquitectura Mixture of Experts (MoE): 25.233.142.046 parámetros totales y aproximadamente 4.000 millones de parámetros activos por token (de ahí la designación A4B). El sufijo "it" indica que es la variante instruida (instruction-tuned). El sufijo IQ2_XXS del fichero GGUF corresponde a una cuantización de muy baja precisión (2 bits) generada por Unsloth con calibración imatrix.

La relevancia de esta ficha es doble: por un lado documenta un artefacto de cuantización extrema que permite ejecutar un MoE de 26.000 millones de parámetros en hardware con recursos limitados; por otro, advierte de que el repositorio no aporta información técnica propia más allá de la procedente del modelo base y del cuantizador. La model card no incluye datos de entrenamiento, benchmarks ni idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) tipo transformer, familia Gemma 4 |
| Parametros totales | 25.233.142.046 (25,2 B) |
| Parametros activos | ~4 B por token (designacion A4B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF IQ2_XXS (calibrada con imatrix); otras cuantizaciones disponibles en el repo base de Unsloth |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`gemma-4-26B-A4B-it-UD-IQ2_XXS.gguf`) |
| Tamano del repositorio | 9,9 GB |
| Modelo base | unsloth/gemma-4-26B-A4B-it-GGUF (a su vez derivado de google/gemma-4-26B-A4B-it) |
| Fecha de descarga del snapshot | 2026-12-09 |

## Arquitectura y entrenamiento

La arquitectura es un transformer con capas Mixture of Experts, según la designación A4B del modelo base de Google. El repositorio no contiene información sobre el número de expertos, la estrategia de enrutamiento, la dimensión de las capas ni la composición del dataset de entrenamiento. Tampoco se documentan fases de RLHF, DPO u otras etapas de alineación, más allá de que se trata de la variante instruida del modelo.

El único proceso técnico documentado en este repositorio es la cuantización: Unsloth generó el fichero GGUF con cuantización IQ2_XXS (aproximadamente 2 bits por peso) calibrada mediante imatrix, una técnica que ajusta los parámetros de cuantización usando estadísticas de activaciones para reducir la pérdida de calidad en precisiones muy bajas. El resultado es un fichero de 9,9 GB que comprime un modelo de 25,2 B de parámetros en un tamaño manejable para hardware de consumo. Este repositorio no modifica ni reentrena nada: solo redistribuye el fichero.

## Capacidades

- Generación de texto conversacional en modo instruido (chat), según la designación "it" del modelo base.
- Razonamiento y respuesta a instrucciones, heredado del ajuste del modelo original de Google.
- Capacidad de ejecución local en CPU/GPU mixta gracias al formato GGUF y a la cuantización de 2 bits.
- Compatibilidad con endpoints (tag `endpoints_compatible`), lo que sugiere uso en infraestructuras de inferencia gestionadas.
- Soporte de tool calling, agentes, visión, audio o modo thinking: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Preservación de artefactos en producción: el propósito declarado del repositorio es mantener una copia inmutable de un GGUF que funciona, de modo que un equipo pueda fijar la versión en su pipeline de despliegue sin depender de que el repo original de Unsloth permanezca inalterado.
- Inferencia local en estaciones de trabajo con VRAM limitada: con 9,9 GB de pesos en IQ2_XXS, el modelo puede cargarse en GPUs de consumo de 12-16 GB, permitiendo probar un MoE de 26 B en hardware que no soportaría la versión en fp16.
- Prototipado de asistentes conversacionales: al ser una variante instruida, sirve para validar flujos de chat multi-turno antes de invertir en una cuantización mayor o en el modelo completo.
- Evaluación comparativa de cuantizaciones: al existir otras variantes en el repo de Unsloth, este fichero permite medir la degradación de calidad de IQ2_XXS frente a cuantizaciones de 4 u 8 bits sobre las mismas tareas.
- Despliegue con llama.cpp u Ollama en entornos sin GPU dedicada: el formato GGUF permite ejecución con offload parcial a CPU, útil para demos y entornos de desarrollo.
- Integración en pipelines de CI para pruebas de regresión de prompts: un modelo local y pequeño en disco permite ejecutar tests automáticos de calidad de respuestas sin coste de API.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 10-12 GB para cargar el fichero IQ2_XXS completo en GPU, más overhead de contexto KV cache (dependiente de la longitud de contexto, no documentada).
- GPU recomendadas: RTX 4090 (24 GB), RTX 4080 (16 GB), RTX 4070 Ti Super (16 GB) o superiores; A100/H100 sobredimensionadas para esta cuantización, pero válidas para servir varias instancias.
- Cabe en GPU de consumo: sí, en modelos con 12 GB o más de VRAM; en GPUs de 8 GB requeriría offload parcial a CPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; el tag `endpoints_compatible` sugiere compatibilidad con endpoints de inferencia gestionados.
- Latencia y throughput: no disponibles. Al ser un MoE con ~4 B de parámetros activos, el coste por token debería ser inferior al de un denso de 26 B, pero no hay mediciones publicadas en este repositorio.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| gemma4-26b-a4b-iq2-vyce (este repo) | 25,2 B | ~4 B | no disponible | GGUF IQ2_XXS | Apache 2.0 | Hugging Face |
| unsloth/gemma-4-26B-A4B-it-GGUF | 25,2 B | ~4 B | no disponible | GGUF (varias) | Apache 2.0 | Hugging Face |
| google/gemma-4-26B-A4B-it | 25,2 B | ~4 B | no disponible | safetensors (original) | Apache 2.0 | Hugging Face |

La comparativa se limita a las variantes del mismo modelo base, ya que la información proporcionada no incluye datos de rendimiento ni especificaciones de modelos alternativos de otros fabricantes. No es posible comparar calidad, contexto o throughput con alternativas como Mixtral o Qwen-MoE sin datos verificables.

## Limitaciones y advertencias

- Repositorio de preservación, no de desarrollo: no aporta mejoras, afinado ni correcciones sobre el modelo base; cualquier bug o sesgo del original se hereda intacto.
- Cuantización de 2 bits: IQ2_XXS es una de las cuantizaciones más agresivas; se espera una degradación notable de calidad frente a fp16 o Q4, especialmente en razonamiento y matemáticas, aunque no hay mediciones publicadas en este repo para cuantificarla.
- Sin información de sesgos: la model card no documenta sesgos conocidos; deben consultarse los materiales del modelo base de Google.
- Riesgo de alucinación: inherente a los modelos de lenguaje; no hay evaluación específica en este repositorio.
- Idiomas y contexto no documentados: no se puede garantizar el comportamiento multilingüe ni la ventana de contexto sin consultar la documentación del modelo base.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar los términos del modelo base de Google y del repositorio de Unsloth, ya que este snapshot solo redistribuye.
- Trazabilidad limitada: el autor no firma checksums ni incluye procedimiento de verificación; la integridad del fichero depende de la confianza en el publicador.
- Fecha del snapshot (2026-12-09) y del modelo base: si el repositorio original de Unsloth se actualiza, este snapshot quedará desactualizado respecto a correcciones posteriores.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/vycecrash/gemma4-26b-a4b-iq2-vyce
- Repositorio base de Unsloth: https://huggingface.co/unsloth/gemma-4-26B-A4B-it-GGUF
- Modelo original de Google: https://huggingface.co/google/gemma-4-26B-A4B-it
