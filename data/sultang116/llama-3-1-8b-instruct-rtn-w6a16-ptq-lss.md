# Sultang116/Llama-3.1-8B-Instruct-RTN-W6A16-PTQ-LSS

## Resumen

Llama-3.1-8B-Instruct-RTN-W6A16-PTQ-LSS es un checkpoint cuantizado del modelo meta-llama/Llama-3.1-8B-Instruct, publicado por el usuario Sultang116. Se trata de una cuantización de pesos de solo peso (weight-only) a 6 bits con técnicas RTN (round-to-nearest, sin calibración), manteniendo las activaciones en bfloat16 (esquema W6A16). El objetivo declarado es servir como material de estudio para medir cómo la cuantización post-entrenamiento afecta al comportamiento de modelos de lenguaje empleados en simulación social (predicción de respuestas a encuestas y de efectos de tratamiento).

El modelo no introduce arquitectura nueva: hereda íntegramente la de Llama 3.1 8B Instruct de Meta, un transformer denso de 8.030.261.248 parámetros con 128.000 tokens de contexto. La relevancia de esta ficha es doble: por un lado, documenta un punto de operación poco habitual (6 bits, entre los 8 y 4 bits habituales); por otro, incluye métricas de calidad explícitas frente al modelo base en bfloat16, lo que permite evaluar el coste real de la cuantización.

El checkpoint se distribuye en formato compressed-tensors pack-quantized y está pensado para ejecutarse con vLLM 0.25.0, que en este ancho de bits selecciona el kernel HummingLinearKernel (el kernel Marlin solo soporta 4 y 8 bits). Es un artefacto de investigación, no un modelo afinado ni evaluado para usos generales de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Llama 3.1), decoder-only |
| Parametros totales | 8.030.261.248 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 128.000 tokens (heredada del modelo base Llama 3.1) |
| Tipos de cuantizacion | W6A16: pesos int6 simetricos, group size 128, observer memoryless_minmax; activaciones bfloat16; lm_head en bfloat16 |
| Idiomas soportados | no disponible (heredados del modelo base, no declarados en la model card) |
| Licencia | Llama 3.1 Community License |
| Formato de pesos | safetensors con compressed-tensors pack-quantized |

## Arquitectura y entrenamiento

La arquitectura es la del modelo base Llama 3.1 8B Instruct: un transformer decoder-only denso con atención por grupos (GQA), RoPE y normalización RMSNorm, sin mezcla de expertos. No hay entrenamiento adicional ni ajuste fino: el checkpoint es una transformación puramente de cuantización de los pesos del modelo base en la revisión `0e9e39f249a16976918f6564b8830bc894c89659`.

El proceso de cuantización emplea RTN (round-to-nearest) sin calibración, con pesos enteros de 6 bits, cuantización simétrica por grupos de tamaño 128, observer `memoryless_minmax` y exclusión de la capa `lm_head`, que se mantiene en bfloat16. Las activaciones no se cuantizan. El pipeline se construyó con llm-compressor 0.14.0.1 y compressed-tensors 0.19.0. La receta exacta está en `recipe.yaml` y los metadatos de construcción en `agent38_build.json`. El checkpoint incluye un fingerprint (`ckpt_sha`) y hashes SHA-256 por fichero en `SHA256SUMS` para verificación de integridad.

## Capacidades

- Generación de texto y razonamiento conversacional, heredados del modelo Instruct de Llama 3.1.
- Generación de código y resolución de problemas matemáticos, según las capacidades del modelo base.
- Soporte de tool calling y function calling, propio de la variante Instruct de Llama 3.1.
- Capacidades multilingües del modelo base (no cuantificadas de forma específica ni evaluadas en esta ficha).
- Modo de razonamiento multi-paso y uso como agente, en la medida en que lo permite el modelo base.
- Sin capacidades de visión ni audio: es un modelo exclusivamente de texto.
- No incorpora modos especiales (thinking, decodificación especulativa propia) más allá de los del modelo base.

## Casos de uso

- Estudio de robustez frente a cuantización: sirve como punto intermedio entre W8A16 y W4A16 para medir la degradación de calidad en tareas de simulación social, comparando perplejidad y MMLU con el modelo en bfloat16.
- Simulación social y predicción de encuestas: el checkpoint se generó precisamente para evaluar cómo la cuantización altera la predicción de respuestas a encuestas y de efectos de tratamiento; se usaría como variante experimental dentro de un banco de pruebas con el modelo base como referencia.
- Despliegue con requisitos de memoria intermedios: al ocupar 7,5 GB en el repositorio, permite servir el modelo en GPUs donde el bfloat16 (unos 16 GB de pesos) no cabe con holgura, manteniendo una pérdida de calidad declarada del 0,60 % en perplejidad.
- Generación de texto asistida por lotes: con vLLM y contexto largo de 128.000 tokens, es adecuado para tareas de resumen y extracción sobre documentos extensos en entornos de investigación.
- Evaluación comparativa de kernels: útil para probar el HummingLinearKernel de vLLM frente a Marlin en anchos de bits no estándar (6 bits).
- Reproducibilidad de experimentos: los hashes SHA-256 y el fingerprint permiten verificar que el checkpoint usado en un estudio es exactamente el publicado.

## Benchmarks y rendimiento

Datos publicados en la model card (perplejidad de tokens sobre WikiText-2 raw test con ventanas no solapadas de 2048 tokens, y precisión MMLU 5-shot):

| Modelo | Perplejidad de tokens | Incremento de PPL | MMLU | Recuperación de MMLU |
|---|---|---|---|---|
| Llama-3.1-8B-Instruct (bf16) | 7,216 | — | 0,6827 | — |
| Este modelo (W6A16) | 7,259 | +0,60 % | 0,6795 | 99,54 % |

No se han publicado otros resultados de benchmarks (HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 7,5 GB solo para pesos; con overhead de activaciones y caché KV para 128.000 tokens de contexto, el consumo crece de forma significativa y conviene planificar decenas de GB para contextos largos.
- GPU recomendadas: A100 40/80 GB y H100 para contextos largos y alto throughput; en consumer, RTX 4090 (24 GB) o RTX 3090 permiten cargar los pesos con margen para contextos moderados.
- Cabe en GPU de consumo: sí, en tarjetas con 12-16 GB o más para contextos cortos; el contexto completo de 128.000 tokens requiere más memoria.
- Opciones de despliegue: vLLM 0.25.0 es el runtime declarado y probado (con HummingLinearKernel para WNA16 a 6 bits). No se documenta soporte en llama.cpp, Ollama ni TGI para este formato compressed-tensors.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Calidad declarada | Licencia |
|---|---|---|---|---|---|
| Este modelo (W6A16) | 8,03 B | 128.000 | W6A16 RTN, grupo 128 | PPL +0,60 %, MMLU 0,6795 | Llama 3.1 Community |
| Llama-3.1-8B-Instruct (bf16) | 8,03 B | 128.000 | ninguna | PPL 7,216, MMLU 0,6827 | Llama 3.1 Community |
| Checkpoints W8A16/W4A16 del mismo estudio | 8,03 B | 128.000 | W8A16 / W4A16 | no disponible en esta ficha | Llama 3.1 Community |

La comparación con otras cuantizaciones del mismo estudio (W8A16, W4A16, W3A16, W2A16) no está disponible con cifras en la información proporcionada.

## Limitaciones y advertencias

- Es un checkpoint de investigación para un paper en revisión; no está afinado ni evaluado para usos generales, y el autor lo declara explícitamente.
- La cuantización RTN sin calibración puede degradar tareas sensibles más allá de lo que reflejan la perplejidad y MMLU; no hay evaluaciones en HumanEval, GSM8K ni tareas de agentes.
- Riesgo de alucinación y sesgos heredados del modelo base Llama 3.1, no mitigados ni medidos en este checkpoint.
- El contexto de 128.000 tokens es el del modelo base; no se ha verificado su comportamiento tras la cuantización en ventanas largas.
- Restricciones de licencia: Llama 3.1 Community License, con obligación de cumplir la Acceptable Use Policy de Llama 3.1; revisar `LICENSE`, `USE_POLICY.md` y `NOTICE` antes de cualquier uso comercial.
- Compatibilidad limitada: requiere vLLM 0.25.0 y compressed-tensors 0.19.0; el kernel Marlin no soporta 6 bits, lo que restringe alternativas de despliegue.
- Idioma: no se declaran idiomas soportados ni se han evaluado capacidades multilingües en esta variante cuantizada.

## Enlaces

- Hugging Face: https://huggingface.co/Sultang116/Llama-3.1-8B-Instruct-RTN-W6A16-PTQ-LSS
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Código del estudio: https://anonymous.4open.science/r/ptq-lss-6112
- Política de uso de Llama 3.1: https://llama.meta.com/llama3_1/use-policy
