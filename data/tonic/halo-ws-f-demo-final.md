# Tonic/halo-ws-f-demo-final

## Resumen

halo-ws-f-demo-final es un checkpoint experimental derivado de Qwen/Qwen3-4B-Instruct-2507, publicado por el usuario Tonic en Hugging Face. No se trata de un modelo entrenado de forma convencional, sino de un artefacto de demostración de un pipeline de ensamblaje de pesos: el autor reemplaza bloques retenidos del modelo base por "payloads" emitidos por un adaptador denominado F. El resultado se distribuye como un checkpoint completo de 4.022.468.096 parámetros en safetensors, con licencia Apache-2.0.

El propio autor reconoce en la model card que el artefacto no constituye todavía un modelo reducido utilizable. La tasa de payloads válidos del adaptador es 0.0 (error relativo 0.043), de modo que los bloques reemplazados caen en un mecanismo de fallback y la perplejidad apenas cambia: 2.2779 a 2.2773 sobre una porción sembrada de WikiText-2. Es decir, el checkpoint demuestra el funcionamiento del pipeline de ensamblaje, no una mejora de capacidades.

El modelo se produjo para la White Circle Halo Competition (track ft-hf, modelo base Qwen/Qwen3-4B-Instruct-2507, fecha de corte el 10 de diciembre de 2026), con @Josephrp como líder de equipo. Su relevancia es, por tanto, metodológica y de investigación sobre weight space, no de uso productivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-4B-Instruct-2507) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos en safetensors, compatibles con cuantizacion posterior via herramientas estandar) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3-4B-Instruct-2507, un transformer decoder-only de aproximadamente 4.000 millones de parámetros. Sobre esa base, el autor no realiza un entrenamiento convencional: el proceso consiste en sustituir bloques retenidos del modelo por payloads generados por el adaptador F (variante final), en el marco del track ft-hf de la White Circle Halo Competition. Los datos de entrenamiento son generados de forma procedural para la competición, sin conjuntos de terceros.

La innovación técnica del artefacto es el propio pipeline de ensamblaje de pesos (weight space assembly), no una mejora del modelo. Según la model card, la tasa de payloads válidos del adaptador es 0.0 con un error relativo de 0.043, por lo que los bloques sustituidos activan el fallback y el comportamiento final equivale al del modelo base. No se documentan fases de RLHF, DPO ni detalles sobre el volumen de tokens de entrenamiento.

## Capacidades

- Generación de texto conversacional, heredada del modelo base Qwen3-4B-Instruct-2507.
- Razonamiento y matemáticas básicas propias de un modelo instruct de 4B parámetros.
- Generación de código, en la medida en que lo soporte el modelo base.
- Soporte de tool calling y function calling: no confirmado en la información proporcionada para este checkpoint.
- Capacidades de agente y razonamiento multi-paso: no confirmadas en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según la etiqueta de idioma del repositorio.
- Capacidades especiales (modo thinking, visión, audio): no disponibles en la información proporcionada.

## Casos de uso

- Investigación sobre ensamblaje de pesos: sirve como referencia reproducible de un pipeline que sustituye bloques de un modelo base por payloads de un adaptador, con métricas de tasa de validez y perplejidad.
- Reproducción de experimentos de competición: permite replicar la evaluación del track ft-hf sobre Qwen3-4B-Instruct-2507 con la porción sembrada de WikiText-2 descrita por el autor.
- Estudio de mecanismos de fallback: útil para analizar cómo se comporta un checkpoint cuando los payloads no superan el umbral de validez y se recurre a los pesos originales.
- Docencia y divulgación: ejemplo didáctico de un artefacto que demuestra un pipeline sin pretender mejorar el modelo base.
- Evaluación comparativa de perplejidad: punto de partida para medir el impacto (mínimo, en este caso) del reemplazo de bloques sobre un modelo instruct de 4B.
- Pruebas de infraestructura de despliegue: al ser un checkpoint completo en safetensors, permite validar pipelines de carga con transformers y text-generation-inference antes de usar modelos definitivos.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Perplejidad en WikiText-2 (porcion sembrada), modelo base | 2.2779 |
| Perplejidad en WikiText-2 (porcion sembrada), checkpoint ensamblado | 2.2773 |
| Tasa de payloads validos del adaptador F (final) | 0.0 |
| Error relativo de los payloads | 0.043 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 8 GB solo para pesos, más overhead de activaciones y caché KV.
- VRAM estimada en cuantización de 8 bits: en torno a 4-5 GB; en 4 bits: en torno a 2,5-3 GB (estimaciones para un modelo de 4B parámetros, no publicadas por el autor).
- GPU recomendadas: A100, H100 o L40S para despliegue en fp16 con concurrencia; RTX 4090, RTX 3090 o RTX 4080 para uso individual.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más en cuantizaciones de 8 o 4 bits.
- Opciones de despliegue: transformers (soporte declarado), text-generation-inference (etiqueta endpoints_compatible); vLLM, llama.cpp u Ollama no están confirmados en la información proporcionada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| halo-ws-f-demo-final | 4.022.468.096 | no disponible | apache-2.0 | Hugging Face | Checkpoint de demostración de pipeline; perplejidad equivalente al base |
| Qwen/Qwen3-4B-Instruct-2507 | ~4B | no disponible en la informacion proporcionada | licencia del modelo base de Qwen | Hugging Face | Modelo base instruct; referencia funcional del artefacto |
| Otros derivados de Qwen3-4B | ~4B | no disponible | variable | Hugging Face | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- El autor declara explícitamente que el artefacto demuestra el pipeline de ensamblaje y no un modelo reducido utilizable.
- La tasa de payloads válidos es 0.0: los bloques sustituidos activan el fallback y el comportamiento es el del modelo base, sin mejora medible.
- El checkpoint no aporta capacidades nuevas respecto a Qwen3-4B-Instruct-2507; usarlo en producción no ofrece ventajas frente al modelo base.
- Idiomas: solo inglés según la etiqueta del repositorio; no se garantiza un rendimiento adecuado en castellano.
- Riesgo de alucinación: el propio de un modelo instruct de 4B parámetros, no evaluado de forma específica en este checkpoint.
- Sesgos: no documentados en la información proporcionada; se heredan los del modelo base.
- Licencia Apache-2.0 para este checkpoint, con la salvedad de que los términos del modelo base de Qwen también aplican a los pesos originales.
- Contexto máximo, cuantizaciones validadas y soporte de tool calling no están documentados; conviene verificar antes de cualquier uso serio.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tonic/halo-ws-f-demo-final
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Dataset de la competición: https://huggingface.co/datasets/Tonic/halo-ws-data-ws3
- Repositorio del proyecto (referenciado en la model card): Josephrp/halo-1, rama `submission`
- White Circle Halo Competition: no se ha encontrado URL oficial en la búsqueda web
- Papers, blogs y demos adicionales: no disponibles en la información proporcionada
