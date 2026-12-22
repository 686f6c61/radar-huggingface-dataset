# SZLHOLDINGS/SZL-Khipu-1.5B

## Resumen

SZL-Khipu-1.5B es un ajuste fino (fine-tune) de Qwen/Qwen2.5-1.5B-Instruct publicado por SZLHOLDINGS, orientado a la generación de planes de recuperación (retrieval) en modo "proposal-only" sobre identificadores (handles) suministrados por el usuario. El modelo se distribuye como checkpoint de investigación con la publicación explícitamente bloqueada (`publication_eligible: false`) y se etiqueta como adaptador (`szl-kind:adapter`) dentro del ecosistema "governed agent" del autor.

Técnicamente hereda la arquitectura Qwen2 de 1.500 millones de parámetros del modelo base, con entrenamiento mediante QLoRA sobre datos sintéticos propios del autor. Su relevancia es limitada fuera del ámbito del proyecto: la propia model card documenta un resultado negativo de abstención (2 de 6) que actúa como bloqueante de release, y advierte de que los recuentos sintéticos no establecen capacidad general ni garantía de rechazo.

No debe confundirse con un modelo de propósito general: es un artefacto de nicho para investigación sobre agentes con recuperación gobernada, con licencia Apache 2.0 heredada del base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), ajuste fino con QLoRA sobre Qwen/Qwen2.5-1.5B-Instruct |
| Parámetros totales | 1.500 millones (heredados del modelo base; recuento del Hub sin verificar) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (el base Qwen2.5-1.5B-Instruct soporta hasta 32.768 tokens, pero la card no lo confirma para este fine-tune) |
| Tipos de cuantización | No disponible (la card no documenta cuantizaciones publicadas; el repo contiene safetensors) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-1.5B-Instruct, un transformer decoder-only con atención causal estándar, y se ajusta mediante QLoRA (cuantización de bajo rango) según la etiqueta `qlora` de la card. El objetivo declarado es producir planes de recuperación "proposal-only" sobre handles proporcionados, es decir, el modelo propone qué recuperar pero no ejecuta ni autoriza ninguna acción.

Los datos de entrenamiento son sintéticos y generados por el propio autor ("small owner-run synthetic contract counts"), sin que se publique el número de tokens, la composición del dataset ni si hubo etapas de RLHF o DPO. La card incluye recibos firmados (`training_receipt.signed.json`, `eval_receipt.signed.json`) y un manifiesto de reproducibilidad, pero el propio pasaporte de evidencia aclara que la integridad documental no equivale a verificación de pesos ni a cualificación en runtime. No se documentan innovaciones técnicas destacables más allá del ajuste QLoRA y el contrato de "grounded-only" (respuestas ancladas a los handles suministrados).

## Capacidades

- Generación de texto en inglés orientada a planes de recuperación estructurados sobre handles.
- Modo "proposal-only": propone acciones de recuperación sin ejecutarlas ni autorizarlas.
- Comportamiento "grounded-only": el diseño busca anclar la salida a los identificadores proporcionados.
- Abstención: la card reporta un resultado de abstención de 2/6, insuficiente según el propio autor.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes multi-paso: etiquetado como `governed-agent`, pero sin evidencia de ejecución autónoma desplegada.
- Capacidades multilingües: solo inglés.
- Capacidades especiales (visión, audio, thinking mode): no disponibles.

## Casos de uso

- Investigación sobre agentes con recuperación gobernada: el modelo sirve como banco de pruebas para estudiar cómo un LLM pequeño propone planes de retrieval sujetos a validación externa, gracias a su contrato "proposal-only".
- Evaluación de mecanismos de abstención: útil para medir y mejorar la tasa de rechazo ante consultas fuera de contrato, dado que el autor documenta explícitamente el resultado 2/6 como bloqueante.
- Prototipado de pipelines RAG con separación de responsabilidades: el modelo genera la propuesta de qué recuperar y un componente externo valida y autoriza, lo que permite estudiar arquitecturas de "human-in-the-loop".
- Auditoría y trazabilidad de decisiones: los recibos firmados y el pasaporte de evidencia permiten usar el artefacto como ejemplo de documentación verificable en proyectos de investigación reproducible.
- Experimentos de ajuste QLoRA sobre modelos de 1.5B: el checkpoint y su manifiesto de reproducibilidad sirven de referencia para replicar el proceso de fine-tuning de bajo rango.
- Docencia sobre límites de los fine-tunes pequeños: el caso ilustra por qué recuentos sintéticos no establecen capacidad general, útil en formación sobre evaluación rigurosa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única métrica documentada es el resultado de abstención de 2/6 mencionado en la model card, que el autor califica como bloqueante de release.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el tamaño del repo (3,3 GB) sugiere pesos en precisión de 16 bits, pero la card no lo confirma ni documenta cuantizaciones.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible (no se documentan cuantizaciones GGUF ni despliegues en consumer GPU).
- Opciones de despliegue: el Hub etiqueta `text-generation-inference` y `endpoints_compatible`; la card indica que se solicitó soporte de proveedor el 4 de octubre de 2026, sin proveedor listado en la observación del Hub.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| SZL-Khipu-1.5B | 1.5B (base Qwen2.5-1.5B-Instruct) | No disponible | Apache 2.0 | Hub, publicación bloqueada (`publication_eligible: false`) | Fine-tune QLoRA de nicho, solo inglés, resultado de abstención 2/6 |
| Qwen/Qwen2.5-1.5B-Instruct | 1.5B | 32.768 tokens (según el base) | Apache 2.0 | Hub, ampliamente desplegado | Modelo base de propósito general, multilingüe, con soporte de tool calling |
| Modelos de 1.5B comparables (p. ej. family Llama 3.2 1B) | ~1-1.5B | Variable | Licencias propias | Hub | No se dispone de datos de comparación en la información proporcionada |

La comparación relevante es con su propio modelo base: Khipu hereda arquitectura y licencia, pero restringe el alcance a un contrato de recuperación en inglés y no documenta mejoras medibles frente al base.

## Limitaciones y advertencias

- Resultado de abstención 2/6 documentado como bloqueante de release; `publication_eligible` permanece en `false`.
- Los recuentos sintéticos del autor no establecen capacidad general ni garantía de rechazo.
- Los planes generados requieren validación y autorización externas; la card no establece endpoint desplegado ni ejecución autónoma.
- Sesgos conocidos: no documentados en la información proporcionada; al ser un fine-tune sobre datos sintéticos del autor, el riesgo de sobreajuste al contrato es alto.
- Riesgo de alucinación: el diseño "grounded-only" busca mitigarlo, pero no hay evidencia publicada de su eficacia.
- Limitación de idioma: solo inglés.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el estado de investigación y la publicación bloqueada desaconsejan su uso en producción.
- Caveat para producción: la integridad de los recibos firmados no equivale a verificación de pesos, identidad del firmante ni cualificación en runtime; el pasaporte de evidencia lo indica explícitamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SZLHOLDINGS/SZL-Khipu-1.5B
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Command Lab (Space): https://huggingface.co/spaces/SZLHOLDINGS/szl-command-lab
- Código fuente canónico: https://github.com/szl-holdings/szl-forge/tree/main/khipu
- README revisado del autor: https://github.com/szl-holdings/szl-forge/blob/2b4d7a0f69e68d60cb0f35f09c9bac837d66acdc/khipu/card/README.md
- Solicitud de soporte de proveedor: https://huggingface.co/spaces/huggingface/InferenceSupport/discussions/12781
- Snapshot inmutable del repositorio: https://huggingface.co/SZLHOLDINGS/SZL-Khipu-1.5B/tree/7328262402e05b10bffa16cf6446da504b05f666
- Recibo de entrenamiento: https://huggingface.co/SZLHOLDINGS/SZL-Khipu-1.5B/raw/7328262402e05b10bffa16cf6446da504b05f666/training_receipt.signed.json
- Recibo de evaluación: https://huggingface.co/SZLHOLDINGS/SZL-Khipu-1.5B/raw/7328262402e05b10bffa16cf6446da504b05f666/eval_receipt.signed.json
- Evaluación de navegación: https://huggingface.co/SZLHOLDINGS/SZL-Khipu-1.5B/raw/7328262402e05b10bffa16cf6446da504b05f666/repro/agent-run-2026-07-16/eval-navigate-0.json
- Metadatos de publicación: https://huggingface.co/SZLHOLDINGS/SZL-Khipu-1.5B/raw/7328262402e05b10bffa16cf6446da504b05f666/publication.json
- Manifiesto de reproducibilidad: https://huggingface.co/SZLHOLDINGS/SZL-Khipu-1.5B/raw/7328262402e05b10bffa16cf6446da504b05f666/repro/MANIFEST.json
- Perfil del autor: https://huggingface.co/SZLHOLDINGS
- Sitio del proyecto: https://a-11-oy.com/
- Dataset del ecosistema: https://huggingface.co/datasets/SZLHOLDINGS/szl-lake
- Space de mapa del estate: https://huggingface.co/spaces/SZLHOLDINGS/estate-holo
