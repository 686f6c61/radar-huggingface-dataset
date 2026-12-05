# tpnlabs/tpn-008-winner

## Resumen

TPN-008 Winner es un artefacto GGUF derivado de `google/gemma-4-31B-it`, publicado por tpnlabs bajo el marco de trabajo True Performance Network (TPN). No se trata de un modelo entrenado desde cero ni de un fine-tuning: es una conversión cuantizada del modelo base de Google, empaquetada como un único fichero `model.gguf` de 17,73 GB y evaluada frente a su revisión base inmutable mediante un protocolo de fidelidad reproducible (`fidelity-v1`). El modelo conserva la arquitectura Gemma 4 de 60 capas con tamaño oculto 5.376 y 30.697.345.596 parámetros totales.

La relevancia del artefacto es metodológica más que de capacidad: la model card documenta con detalle métricas de divergencia (KL, NRMSE de estados ocultos, ratio de perplejidad) entre el candidato y el modelo original, y clasifica explícitamente el resultado como "divergente". La similitud KL base-candidato es del 53,09 % con una divergencia media de 0,6333 nats, y la perplejidad del candidato es 0,2207 veces la del base. El autor advierte que estas cifras describen similitud distribucional, no calidad, y que la menor perplejidad no debe interpretarse como mejora.

El modelo está pensado para inferencia local con llama.cpp: reduce el peso en disco un 71,7 % y la VRAM medida un 68,2 % respecto al base (de 64,04 GiB a 20,38 GiB), a costa de una divergencia sustancial en la distribución de salida. Es un caso de estudio útil para quien quiera entender qué se gana y qué se pierde al cuantizar agresivamente un modelo de 31B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Gemma 4 (60 capas, hidden size 5.376) |
| Parametros totales | 30.697.345.596 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens en el benchmark; el servidor de ejemplo usa 8.192 |
| Tipos de cuantizacion | GGUF (fichero único, tipo exacto de quant no especificado en la card) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (heredada del base, según la card) |
| Formato de pesos | GGUF (`model.gguf`, 17.732.286.944 bytes) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base `google/gemma-4-31B-it`: un transformer de 60 capas con dimensión oculta de 5.376, según los datos del protocolo de benchmark. No hay información en la model card sobre el proceso de entrenamiento original de Gemma 4 (número de tokens, composición del dataset, RLHF/DPO), por lo que esos datos deben consultarse en la card upstream de Google. TPN-008 Winner no añade entrenamiento propio: es una conversión a GGUF con cuantización e `imatrix` (según los tags del repositorio), lo que sugiere el uso de una matriz de importancia para guiar la cuantización.

La innovación del artefacto no está en el modelo sino en el protocolo de evaluación. El harness `fidelity-v1` compara la salida del candidato contra el modelo base ejecutado en Transformers 5.14.0 (PyTorch 2.11.0+cu128, bfloat16) y contra un control de runtime (GGUF sin cuantizar convertido del base), midiendo divergencia KL sobre 92.960 tokens puntuados de 60 documentos y 91 ventanas, además de NRMSE de estados ocultos sobre 4.096 muestras deterministas. El control de runtime establece un suelo de conversión: base→control da 89,84 % de similitud KL, mientras que control→candidato cae al 53,22 %, lo que atribuye la divergencia principalmente a la cuantización y no al cambio de runtime.

## Capacidades

- Generación de texto conversacional, heredada del base Gemma 4 31B-it.
- Razonamiento y matemáticas: capacidades del modelo base, no re-evaluadas en la card.
- Generación de código: capacidad del base, sin benchmarks específicos en este artefacto.
- Tool calling / function calling: no documentado en la card de TPN-008.
- Soporte de agentes y razonamiento multi-paso: no documentado en la card.
- Capacidades multilingües: no disponibles (idiomas no declarados).
- Capacidades multimodales: la card indica explícitamente que el benchmark es solo texto y no valida proyector de visión ni serving multimodal, pese a que el base `-it` pueda soportarlo.
- Modo thinking: no documentado en la información disponible.

## Casos de uso

- Evaluación de metodologías de cuantización: usar el artefacto como referencia reproducible (revisión y SHA-256 fijados) para estudiar cómo afecta la cuantización con imatrix a la divergencia KL y al drift de estados ocultos en un modelo de 31B.
- Inferencia local en hardware de gama alta consumer: desplegar con llama.cpp en una GPU con al menos 24 GB de VRAM efectiva, aprovechando los 20,38 GiB medidos a contexto 2.048, para tareas de generación de texto donde la fidelidad exacta al base no sea crítica.
- Servicio de texto ligero con `llama-server`: levantar un endpoint compatible con la API de OpenAI (`endpoints_compatible` en los tags) para prototipos internos, aceptando que la distribución de salida difiere del base.
- Investigación sobre fidelidad de modelos: comparar las métricas de este run (r2671) con otros artefactos del mismo marco TPN para calibrar qué nivel de divergencia es aceptable en producción.
- Generación de texto en pipelines por lotes: procesar documentos con contexto de 2.048–8.192 tokens en un único fichero GGUF, sin necesidad de cargar los 58,28 GiB de pesos del base.
- Reproducibilidad y auditoría: verificar el SHA-256 del fichero y la revisión del base para auditar exactamente qué artefacto se sirvió en un entorno, algo útil en cumplimiento y trazabilidad.

## Benchmarks y rendimiento

La model card no publica benchmarks de capacidad (MMLU, HumanEval, GSM8K, etc.). Publica métricas de fidelidad frente al base:

| Métrica | Base → control runtime | Control → candidato | Base → candidato |
|---|---:|---:|---:|
| KL media (nats) | 0,1072 | 0,6307 | 0,6333 |
| Similitud KL | 89,84 % | 53,22 % | 53,09 % |
| Ratio de perplejidad | 1,0000x | 0,2207x | 0,2207x |
| NRMSE oculto medio | 0,0621 | 0,1114 | 0,1138 |
| NRMSE oculto máximo | 0,2102 | 0,4930 | 0,4934 |
| Tokens puntuados | 92.960 | 92.960 | 92.960 |

Intervalo de confianza del 95 % para la KL media base→candidato: 0,5678–0,7149 nats (similitud 48,92 %–56,68 %). El NRMSE máximo (0,4934) se da en la última capa medida; el drift crece hacia el final de la red. El suelo de precisión de cabeza medido es KL 0,000332.

## Requisitos de hardware

- VRAM medida en el benchmark: 20,38 GiB a contexto de 2.048 tokens (medición de ejecución, no mínimo universal).
- Peso en disco: 16,51 GiB (17.732.286.944 bytes), frente a 58,28 GiB del base.
- GPU del benchmark: NVIDIA B300 SXM6 AC (no es hardware consumer).
- GPU consumer: cabe en tarjetas con 24 GB o más (RTX 3090, RTX 4090, RTX 5090) siempre que se ajusten contexto y batch; no cabe en GPUs de 16 GB sin offloading.
- Despliegue: llama.cpp (`llama-cli`, `llama-server`), con builds recientes compatibles con Gemma 4. No se documentan vLLM, TGI ni Ollama en la card.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---:|---|---|---|
| TPN-008 Winner | 30,7B | 2.048 (bench) / 8.192 (ejemplo) | GGUF | Apache 2.0 | Divergente del base (53,09 % similitud KL) |
| google/gemma-4-31B-it (base) | 30,7B | no disponible en esta ficha | safetensors | Apache 2.0 (según card) | 58,28 GiB en disco, 64,04 GiB VRAM medida |
| Otros GGUF de Gemma 4 31B | 30,7B | no disponible | GGUF | según derivado | No evaluados con el protocolo TPN en esta información |

No se dispone de datos de benchmarks de capacidad para comparar rendimiento entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- El harness clasifica el artefacto como **divergente** respecto al base: la distribución de salida difiere sustancialmente (53,09 % de similitud KL), por lo que no es un sustituto fiel del modelo original.
- La perplejidad menor (0,2207x) no implica mejor calidad; el autor lo advierte explícitamente.
- Las métricas de fidelidad se miden sobre un corpus fijo de 60 documentos y no constituyen una evaluación de capacidad, seguridad o preferencia.
- Los resultados solo aplican a la revisión y SHA-256 exactos indicados; cualquier otra conversión o quant no está cubierta.
- La VRAM medida (20,38 GiB) depende de runtime, batch y contexto; no es una garantía de memoria mínima.
- No se valida proyector de visión ni serving multimodal, aunque el base sea un modelo `-it`.
- Idiomas soportados no declarados; el comportamiento multilingüe no está verificado en este artefacto.
- Sesgos y riesgo de alucinación: no evaluados en la card; se heredan los del base Gemma 4, no documentados aquí.
- Licencia Apache 2.0 declarada, pero la card recomienda revisar la licencia upstream de Gemma 4 y los términos de derivados antes de redistribuir o desplegar comercialmente.
- El repositorio tiene 0 likes y 593 descargas: adopción muy baja, sin validación comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/tpnlabs/tpn-008-winner
- Informe interactivo de benchmark: https://bench.trueperformancenetwork.com/r/3RTANUuyI8nTPtb99jLU2g
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
