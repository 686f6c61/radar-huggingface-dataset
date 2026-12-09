# Sultang116/Llama-3.1-70B-Instruct-RTN-W4A16-PTQ-LSS

## Resumen

Llama-3.1-70B-Instruct-RTN-W4A16-PTQ-LSS es un checkpoint de investigación publicado por el usuario Sultang116 en Hugging Face: una cuantización post-entrenamiento (PTQ) del modelo meta-llama/Llama-3.1-70B-Instruct de Meta, aplicada con el método RTN (round-to-nearest, sin calibración) en modo weight-only de 4 bits con activaciones en 16 bits (W4A16). No se trata de un modelo nuevo ni de un fine-tune, sino de una versión comprimida del Llama 3.1 70B Instruct original, pensada para estudiar cómo afecta la cuantización al comportamiento de los LLM en tareas de simulación social (predicción de respuestas a encuestas y de efectos de tratamiento).

El interés del checkpoint es metodológico: sirve como artefacto reproducible dentro de un estudio comparativo de PTQ (RTN, GPTQ y AWQ a 8 y 4 bits) frente al modelo base en bfloat16. El autor documenta de forma inusualmente rigurosa la receta de cuantización, las huellas SHA-256 de los ficheros y la pérdida de calidad medida en perplejidad, lo que lo convierte en un recurso útil para quien investigue el impacto de la cuantización agresiva en modelos de 70B.

La relevancia práctica es limitada: la propia model card lo declara como checkpoint de investigación "no ajustado ni evaluado para otros usos", y la degradación de perplejidad registrada (+49,98 % en WikiText-2) es muy elevada para un uso en producción. Está pensado para ejecutarse con vLLM y el kernel Marlin sobre hardware con suficiente memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1), pesos cuantizados W4A16 |
| Parametros totales | 11.193.820.256 (según safetensors del repo; el modelo base es de 70B, el recuento refleja los tensores empaquetados en 4 bits) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Llama 3.1 soporta 128K tokens) |
| Tipos de cuantizacion | W4A16: pesos int4, group size 128, simétrico, observer memoryless_minmax; activaciones bfloat16; lm_head excluido (bfloat16) |
| Idiomas soportados | no disponible |
| Licencia | Llama 3.1 Community License |
| Formato de pesos | safetensors con compressed-tensors (pack-quantized) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Llama 3.1 70B Instruct de Meta: un transformer decoder-only denso con atención por grupos (GQA) y RoPE, entrenado originalmente con un pipeline que incluye preentrenamiento masivo, ajuste supervisado y optimización por preferencias (RLHF/DPO). Sobre ese checkpoint (revisión 1605565b47bb9346c5515c34102e054115b4f98b) el autor aplica únicamente cuantización post-entrenamiento; no hay entrenamiento adicional ni calibración de datos.

La receta concreta es RTN (round-to-nearest) sin calibración, con pesos enteros de 4 bits, cuantización por grupos de tamaño 128, simetría estricta y observer memoryless_minmax; las activaciones se mantienen en bfloat16 y la capa lm_head se excluye de la cuantización. El empaquetado se realiza con compressed-tensors 0.19.0 y llm-compressor 0.14.0.1, y el resultado se ha verificado para cargar y generar con vLLM 0.25.0 usando el kernel Marlin. Al ser una cuantización weight-only, no hay innovaciones arquitectónicas propias: la única particularidad técnica es la elección deliberadamente simple de RTN (sin GPTQ ni AWQ) para aislar el efecto de la cuantización en el estudio.

## Capacidades

- Generación de texto y razonamiento conversacional, heredados del Llama 3.1 70B Instruct base.
- Seguimiento de instrucciones y conversaciones multi-turno.
- Generación de código y razonamiento matemático (capacidades del modelo base, no reevaluadas en esta versión).
- Soporte de tool calling y function calling (propio del Instruct base; no verificado en esta cuantización).
- Capacidades multilingües del modelo base (8 idiomas oficiales en Llama 3.1), aunque la model card no las documenta para esta versión.
- Uso previsto específico: simulación social basada en LLM, en concreto predicción de respuestas a encuestas y estimación de efectos de tratamiento.
- No dispone de visión, audio ni modo de razonamiento extendido (thinking mode).

## Casos de uso

- Estudio de cuantización en simulación social: el escenario para el que fue creado; permite comparar las respuestas del modelo cuantizado con las del bf16 en tareas de encuestas sintéticas y medir la deriva conductual introducida por la compresión.
- Reproducción de resultados de investigación: el checkpoint incluye huellas SHA-256 y metadatos de build, lo que facilita replicar experimentos de PTQ en modelos de 70B con trazabilidad completa.
- Evaluación comparativa de métodos de cuantización: sirve como punto de referencia RTN W4A16 frente a variantes GPTQ y AWQ del mismo modelo base, dentro de un mismo marco experimental.
- Pruebas de despliegue de modelos grandes en hardware limitado: al reducir el peso a 4 bits, permite experimentar con inferencia de un 70B en configuraciones con menos VRAM, usando vLLM y el kernel Marlin.
- Validación de pipelines de compressed-tensors y vLLM: útil para verificar la carga, el empaquetado pack-quantized y la generación con versiones concretas de las herramientas (vLLM 0.25.0, compressed-tensors 0.19.0).
- Docencia y formación en cuantización: ejemplo documentado de una receta RTN completa, con receta YAML y metadatos de build, para ilustrar el proceso paso a paso.
- Investigación sobre robustez de agentes conversacionales: permite medir si la cuantización agresiva altera la coherencia en diálogos multi-turno antes de decidir desplegar versiones comprimidas.

## Benchmarks y rendimiento

La model card solo publica perplejidad de tokens en WikiText-2 raw test (ventanas no solapadas de 2048 tokens, criterio de los papers de GPTQ/AWQ):

| Modelo | Perplejidad de tokens | Incremento |
|---|---|---|
| Llama-3.1-70B-Instruct (bf16) | 3,778 | — |
| Este modelo (RTN W4A16) | 5,666 | +49,98 % |

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 39,5 GB en pesos empaquetados; con overhead de activaciones, KV cache y contexto, se recomienda al menos 48 GB de VRAM para uso básico y 80 GB o más para contextos largos.
- GPU recomendadas: A100 80 GB, H100 80 GB, o dos GPU con pipeline parallelism (el autor usó PP=2 con Ray sobre dos NVIDIA GB10).
- Cabe en GPU de consumo: una RTX 4090 (24 GB) no es suficiente para el checkpoint completo; sería necesario reparto multi-GPU o contextos muy reducidos.
- Opciones de despliegue: vLLM (verificado con 0.25.0 y kernel Marlin) es la vía soportada; llama.cpp u Ollama requerirían conversión adicional a GGUF, no documentada.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (RTN W4A16) | 70B (pesos int4) | no disponible | W4A16 RTN | Llama 3.1 Community | Hugging Face |
| meta-llama/Llama-3.1-70B-Instruct | 70B | 128K | bf16 | Llama 3.1 Community | Hugging Face |
| Variantes GPTQ/AWQ de Llama-3.1-70B | 70B | 128K | W4A16 / W8A16 | Llama 3.1 Community | Hugging Face (múltiples autores) |

La diferencia principal frente al modelo base es la compresión a 4 bits con la consiguiente pérdida de calidad (perplejidad +49,98 %); frente a variantes GPTQ y AWQ del mismo modelo, este checkpoint emplea RTN sin calibración, una receta más simple y habitualmente con mayor degradación. No se dispone de datos de rendimiento comparativos en la informacion proporcionada.

## Limitaciones y advertencias

- Degradación de calidad notable: incremento de perplejidad del 49,98 % en WikiText-2 respecto al bf16, muy superior al de métodos con calibración; no recomendable para producción sin evaluación adicional.
- Uso previsto restringido: la model card lo declara explícitamente como checkpoint de investigación para simulación social, no ajustado ni evaluado para otros fines.
- Riesgo de alucinación: heredado del modelo base y potencialmente amplificado por la cuantización agresiva; no se han medido tasas de alucinación en esta versión.
- Sesgos: no documentados para esta cuantización; se asumen los del Llama 3.1 70B Instruct original.
- Idiomas: no se especifican los idiomas soportados en la informacion disponible; se asume el multilingüismo del modelo base sin garantía tras la cuantización.
- Licencia: Llama 3.1 Community License, con restricciones de uso comercial y obligación de cumplir la Acceptable Use Policy de Meta y conservar los avisos de licencia.
- Sin mantenimiento aparente: 0 descargas y 0 likes en el momento de la consulta, lo que sugiere un artefacto de un estudio puntual sin soporte de la comunidad.
- Reproducibilidad condicionada: requiere versiones concretas de vLLM y compressed-tensors; otros entornos pueden no cargar el formato pack-quantized correctamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sultang116/Llama-3.1-70B-Instruct-RTN-W4A16-PTQ-LSS
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-70B-Instruct
- Código del estudio: https://anonymous.4open.science/r/ptq-lss-6112
- Política de uso aceptable de Llama 3.1: https://llama.meta.com/llama3_1/use-policy
