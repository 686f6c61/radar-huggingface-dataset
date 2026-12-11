# ronke21/rlcl-Qwen2.5-3B-Instruct-igbo-s124

## Resumen

El modelo `rlcl-Qwen2.5-3B-Instruct-igbo-s124` es un ajuste fino (fine-tuning) del modelo base Qwen2.5-3B-Instruct, publicado por el usuario ronke21 en Hugging Face. Por los tags del repositorio (`rlcl`, `forgetting`, `lora-merged`) y la nomenclatura del identificador (`igbo-s124`), se trata de un experimento de investigación centrado en el olvido catastrófico (catastrophic forgetting) durante el ajuste fino sobre el idioma igbo, con una semilla o configuración identificada como `s124`. El modelo resultante es la fusión (merge) de un adaptador LoRA sobre el modelo base, empaquetado en formato completo de transformers.

El modelo conserva la arquitectura y el tamaño del Qwen2.5-3B-Instruct original: 3.085.938.688 parámetros según los pesos en safetensors, lo que lo sitúa en la categoría de modelos pequeños aptos para hardware de consumo. La relevancia de esta publicación es principalmente académica: sirve como artefacto reproducible para estudiar cómo el ajuste fino en una lengua de bajos recursos (igbo, Nigeria) afecta al rendimiento del modelo en sus capacidades originales.

No obstante, conviene señalar que el repositorio tiene un acceso restringido (gated), acumula únicamente 2 descargas y no incluye model card con detalles de entrenamiento, licencia ni idiomas soportados. Es, por tanto, un artefacto de investigación de nicho, no un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 3.085.938.688 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el base Qwen2.5-3B-Instruct soporta hasta 32.768 tokens, segun la familia Qwen2.5) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; cuantizaciones GGUF/AWQ no publicadas por el autor) |
| Idiomas soportados | no disponible (el identificador sugiere igbo; el base soporta multilingue, pero no hay confirmacion en el repo) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Libreria | transformers |
| Tamano del repositorio | 6.2 GB |
| Modelo base | Qwen/Qwen2.5-3B-Instruct |
| Acceso | restringido (gated) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del Qwen2.5-3B-Instruct: un transformer decoder-only denso con atención de tipo causal, normalización RMSNorm y sesgos QKV, tal como define la familia Qwen2.5. El modelo no introduce cambios arquitectónicos propios; el ajuste fino se realizó mediante LoRA y posteriormente se fusionó en los pesos completos, como indica el tag `lora-merged`. El resultado son pesos densos estándar compatibles con `transformers` y con `text-generation-inference`.

No se dispone de información sobre el dataset de entrenamiento, el número de tokens utilizados, la composición de los datos en igbo ni si hubo etapas de RLHF o DPO posteriores. El tag `forgetting` sugiere que el experimento mide o documenta la degradación de capacidades del modelo base tras el ajuste, pero el repositorio no incluye resultados ni metodología. El sufijo `s124` apunta a una semilla o ejecución concreta dentro de una serie de experimentos, lo que refuerza el carácter de artefacto de investigación reproducible más que de modelo final.

## Capacidades

- Generación de texto conversacional, heredada del modelo base Qwen2.5-3B-Instruct.
- Ajuste orientado al idioma igbo, presumiblemente para mejorar la generación en esa lengua (no confirmado en la model card).
- Capacidades del modelo base potencialmente preservadas o degradadas: razonamiento, código, matemáticas y multilingüismo, sin datos que cuantifiquen el grado de olvido.
- Soporte de tool calling y function calling: no confirmado en este ajuste; el base Qwen2.5-Instruct lo soporta, pero el fine-tuning puede haberlo alterado.
- Capacidades de agente y razonamiento multi-paso: no confirmadas.
- Modo thinking, visión o audio: no disponibles.

## Casos de uso

- Investigación sobre olvido catastrófico: el modelo sirve como punto de comparación en experimentos que miden cuánto se degrada el rendimiento del base tras un ajuste fino en una lengua de bajos recursos, usando la semilla `s124` como referencia reproducible.
- Evaluación de fine-tuning en lenguas de bajos recursos: permite analizar la calidad de la generación en igbo frente al modelo base sin ajustar, en tareas de traducción o generación libre.
- Reproducción de experimentos académicos: al estar fusionado en safetensors, puede cargarse directamente con `transformers` para replicar pipelines de evaluación del olvido.
- Estudio de la fusión LoRA: útil para comparar el comportamiento de un adaptador fusionado frente al adaptador aplicado en tiempo de inferencia.
- Prototipado de asistentes conversacionales en igbo: con las cautelas propias de un modelo de 3B y sin garantías de calidad, para demos internas.
- Base para nuevos ajustes: punto de partida para experimentos de continuación de entrenamiento o de mitigación del olvido (replay, regularización).
- Docencia y formación: ejemplo práctico de pipeline LoRA-merge y de publicación de artefactos en Hugging Face.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en fp16: aproximadamente 6,2 GB solo para pesos, más overhead de activaciones y KV cache (del orden de 8-10 GB en contextos moderados).
- VRAM estimada en cuantización de 8 bits: en torno a 3,5-4 GB; en 4 bits, en torno a 2-2,5 GB (estimaciones para el tamaño de 3B, no publicadas por el autor).
- GPU recomendadas: A100, H100 o L40S para servicio concurrente; RTX 4090, RTX 3090 o RTX 4080 para inferencia individual en fp16.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más en fp16 y en tarjetas de 6 GB con cuantización de 4 bits.
- Opciones de despliegue: `transformers` (formato nativo), `text-generation-inference` (tag `endpoints_compatible`), vLLM y llama.cpp/Ollama previa conversión a GGUF (no publicada).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| rlcl-Qwen2.5-3B-Instruct-igbo-s124 | 3,09B | no disponible | no disponible | gated, 2 descargas | Ajuste de investigación en igbo |
| Qwen/Qwen2.5-3B-Instruct | 3,09B | 32.768 tokens | Apache 2.0 (familia Qwen2.5) | publico | Modelo base, multilingue, tool calling |
| Qwen/Qwen2.5-1.5B-Instruct | 1,54B | 32.768 tokens | Apache 2.0 | publico | Alternativa mas ligera de la misma familia |
| meta-llama/Llama-3.2-3B-Instruct | 3,21B | 128.000 tokens | Llama 3.2 Community License | gated | Comparable en tamano, contexto mayor |

## Limitaciones y advertencias

- No hay model card: se desconoce la licencia, los idiomas oficialmente soportados y las condiciones de uso comercial.
- Acceso restringido: requiere aceptar condiciones en Hugging Face, lo que limita su uso en pipelines automatizados.
- Riesgo elevado de olvido catastrófico: el propio tag `forgetting` indica que el ajuste puede haber degradado capacidades del base (razonamiento, código, matemáticas).
- Riesgo de alucinación: inherente a los modelos de 3B, agravado por un ajuste fino de investigación sin evaluación publicada.
- Sin benchmarks: no es posible verificar la calidad en igbo ni cuantificar la degradación respecto al base.
- Idiomas: el base es multilingüe, pero el ajuste puede haber sesgado la distribución hacia igbo; no confirmado.
- Uso en producción desaconsejado: sin garantías de licencia, sin evaluación y con 2 descargas, no hay evidencia de robustez.
- Sesgos: no documentados; los sesgos del corpus en igbo y del base Qwen2.5 no han sido evaluados en este artefacto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ronke21/rlcl-Qwen2.5-3B-Instruct-igbo-s124
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Repositorio oficial de Qwen2.5: https://github.com/QwenLM/Qwen2.5
- Paper técnico de Qwen2.5: https://arxiv.org/abs/2412.15115
