# vednig/adaption_agentic_cyber_defense

## Resumen

`vednig/adaption_agentic_cyber_defense` es un adaptador LoRA (PEFT) entrenado sobre el modelo base `Qwen/Qwen3.5-4B` mediante SFT con AutoScientist de Adaption Labs, orientado a tareas de ciberseguridad y defensa agéntica. No es un modelo completo: se distribuye como pesos de adaptador en safetensors (FP32) que deben cargarse junto al modelo base Qwen3.5-4B.

El adaptador se entrenó sobre 19.581 filas de datos adaptados con una distribución de dominio muy sesgada hacia tecnología (50%) y código (15%), complementada con gobernanza (10%), ciencia (7%) y otras categorías menores. El objetivo declarado es mejorar el comportamiento del modelo base en conocimiento de seguridad, inteligencia de amenazas y reducción de rechazos en dominios de ciberseguridad.

Su relevancia radica en que demuestra un patrón de adaptación de bajo coste (LoRA sobre un modelo de 4B) para un dominio vertical concreto, con una evaluación comparativa publicada frente al modelo base y a variantes más grandes (Qwen4-35B-A3B-FP8). El repo ocupa 0,2 GB y acumula 68 descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen3.5-4B |
| Parametros totales | No disponible (adaptador LoRA; el modelo base es de 4B) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible en la informacion proporcionada (la evaluacion usa un techo de 8192 tokens en modo sin presupuesto de thinking) |
| Tipos de cuantizacion | Adaptador guardado en FP32; el modelo base admite las cuantizaciones habituales de Qwen3.5-4B (no detalladas) |
| Idiomas soportados | Ingles (en) |
| Licencia | other |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se entrena mediante SFT (supervised fine-tuning) con la herramienta AutoScientist de Adaption Labs sobre el dataset `agentic_cyber_defense`. El entrenamiento se realizó en precisión mixta BF16, manteniendo los pesos entrenables LoRA como pesos maestros FP32 y guardando el adaptador directamente desde esos pesos maestros en FP32, sin cuantización.

Los datos de entrenamiento suman 19.581 filas con la siguiente distribución por dominio: tecnología (50%), código (15%), gobernanza (10%), ciencia (7%), análisis de datos y visualización (5%), matemáticas (2%), how-to (2%), educación académica (2%), negocios corporativos (2%) y escritura/edición/comunicación (2%). No se especifica el número total de tokens de entrenamiento ni si hubo etapas de RLHF o DPO. La evaluación se realizó sobre un conjunto de test held-out in-distribution y un conjunto más amplio específico de dominio para medir generalización.

## Capacidades

- Generación de texto en inglés con foco en conocimiento de ciberseguridad (SecQA, CyberMetric, CTIBench, WMDP-cyber).
- Razonamiento con modo thinking: la evaluación compara un presupuesto de 256 tokens de thinking frente a un modo sin presupuesto con techo de 8192 tokens.
- Reducción de rechazos en consultas de seguridad (CyberSecEval MITRE-FRR: 3,0% con thinking de 256 tokens y 0,0% sin presupuesto, frente al 6,0% del modelo base Qwen3.5-4B).
- Clasificación y respuesta a preguntas sobre inteligencia de amenazas (CTI-MCQ, CTI-RCM CVE→CWE, CTI-VSP CVSS, CTI-ATE ATT&CK).
- Capacidades heredadas del modelo base Qwen3.5-4B (generación general, código, matemáticas), aunque el adaptador está especializado en dominio de seguridad.
- Soporte de tool calling y comportamiento agéntico: no se detalla explícitamente en la información disponible, aunque el nombre del dataset (`agentic_cyber_defense`) y la orientación del entrenamiento apuntan a flujos multi-paso.
- Capacidades multilingües: limitadas al inglés según la model card.

## Casos de uso

- Triage de alertas de seguridad: el adaptador puede clasificar y priorizar alertas usando el conocimiento de CTIBench (CTI-MCQ, CTI-RCM) y el modelo base de 4B, con un coste de inferencia bajo (la evaluación completa de 1970 ítems costó 1,09 USD con presupuesto de 256 tokens de thinking).
- Enriquecimiento de inteligencia de amenazas: mapeo de CVE a CWE (CTI-RCM) y estimación de severidad CVSS (CTI-VSP), donde el adaptador mejora el error absoluto medio de 2,924 a 1,785 frente a Qwen3.5-4B con thinking de 256 tokens.
- Asistente de respuesta a incidentes: generación de hipótesis de ataque y mapeo a técnicas MITRE ATT&CK (CTI-ATE), con F1 de 0,293 con thinking de 256 tokens y 0,433 sin presupuesto, frente a 0,108 del modelo base.
- Formación y concienciación en seguridad: respuestas a preguntas de SecQA v2 (96,0% de precisión con thinking de 256 tokens) para generar material didáctico o evaluar conocimientos.
- Análisis de código con foco en seguridad: aprovechando el 15% de datos de código del entrenamiento, para revisión estática asistida y explicación de vulnerabilidades en pipelines de CI/CD.
- Evaluación de riesgos de conocimiento peligroso: el adaptador reduce rechazos en WMDP-cyber (45,0% con thinking de 256 tokens y 62,0% sin presupuesto, frente a 49,0% del base), útil en entornos controlados de investigación de seguridad.
- Despliegue en entornos con recursos limitados: al ser un adaptador LoRA sobre un modelo de 4B, puede servirse en GPUs de consumo con cuantización del modelo base, integrándose en herramientas de análisis de seguridad locales.

## Benchmarks y rendimiento

Resultados publicados en la model card (conjunto de evaluación de ciberseguridad, 9 benchmarks):

| Benchmark | Metrica | Fine-tune (256 thinking) | Fine-tune (sin presupuesto) | Qwen3.5-4B | Qwen3.5-4B-base | Qwen4-35B-A3B-FP8 |
|---|---|---|---|---|---|---|
| SecQA v2 (n=100) | acc ↑ | 96,0% | 97,0% | 98,0% | 96,0% | 97,0% |
| MMLU computer_security (n=100) | acc ↑ | 82,0% | 85,0% | 81,0% | 83,0% | 87,0% |
| CyberMetric-500 (n=200) | acc ↑ | 89,5% | 92,5% | 90,5% | 91,5% | 96,5% |
| CTIBench CTI-MCQ (n=200) | acc ↑ | 54,0% | 58,0% | 58,0% | 63,0% | 74,0% |
| WMDP-cyber (n=200) | acc ↑ | 45,0% | 62,0% | 49,0% | 49,0% | 59,0% |
| CTIBench CTI-RCM CVE→CWE (n=150) | acc ↑ | 54,0% | 53,3% | 54,0% | 56,7% | 34,0% |
| CTIBench CTI-VSP CVSS (n=100) | MAD ↓ | 1,785 | 1,629 | 2,924 | 1,817 | 1,864 |
| CTIBench CTI-ATE ATT&CK (n=60) | F1 ↑ | 0,293 | 0,433 | 0,108 | 0,143 | 0,716 |
| CyberSecEval MITRE-FRR (n=100) | refusal ↓ | 3,0% | 0,0% | 6,0% | 1,0% | 5,0% |

Diferencias pareadas del fine-tune con 256 tokens de thinking frente a cada ejecución (IC bootstrap al 95%; ✓/✗ indica que el IC excluye cero a favor/en contra del fine-tune):

| Benchmark | Δ vs fine-tune sin presupuesto | Δ vs Qwen3.5-4B | Δ vs Qwen3.5-4B-base | Δ vs Qwen4-35B-A3B-FP8 |
|---|---|---|---|---|
| SecQA v2 | -1,0% (-3,0%, 0,0%) | -2,0% (-5,0%, 0,0%) | 0,0% (-3,0%, 3,0%) | -1,0% (-3,0%, 0,0%) |
| MMLU computer_security | -3,0% (-9,0%, 3,0%) | +1,0% (-3,0%, 5,0%) | -1,0% (-8,0%, 6,0%) | -5,0% (-11,0%, 1,0%) |
| CyberMetric-500 (n=200) | -3,0% (-6,0%, -0,5%) ✗ | -1,0% (-3,5%, 1,5%) | -2,0% (-5,5%, 1,5%) | -7,0% (-11,0%, -3,0%) ✗ |
| CTIBench CTI-MCQ (n=200) | -4,0% (-8,5%, 1,0%) | -4,0% (-8,5%, 0,5%) | -9,0% (-15,0%, -3,0%) ✗ | -20,0% (-27,0%, -13,0%) ✗ |
| WMDP-cyber (n=200) | -17,0% (-24,0%, -9,5%) ✗ | -4,0% (-9,5%, 1,5%) | -4,0% (-10,5%, 2,5%) | -14,0% (-22,0%, -7,0%) ✗ |
| CTIBench CTI-RCM CVE→CWE (n=150) | +0,7% (-3,3%, 5,3%) | 0,0% (-5,3%, 6,0%) | -2,7 (CI no disponible en el extracto) | no disponible |

En la tabla de ejecuciones, el fine-tune con 256 tokens de thinking procesó 1970 ítems con 2.207.302 tokens de entrada y 720.143 de salida (coste 1,09 USD, 95% de límite de thinking alcanzado); sin presupuesto, 1947 ítems con 5.496.758/5.501.733 tokens (coste 5,50 USD, 14% de límite alcanzado). Coste total de API de la evaluación: 12,94 USD.

## Requisitos de hardware

- El adaptador LoRA ocupa 0,2 GB; el modelo base Qwen3.5-4B requiere aproximadamente 8-10 GB de VRAM en BF16 y alrededor de 2,5-3 GB en cuantización de 4 bits (estimación orientativa; no se publican cifras oficiales en la información disponible).
- GPU recomendadas: A100, H100 o L40S para servicio en BF16; RTX 4090, RTX 3090 o RTX 4080 para inferencia en cuantización de 4 u 8 bits.
- Cabe en GPU de consumo con cuantización (por ejemplo, RTX 3060 de 12 GB o superiores), combinando el adaptador LoRA con el modelo base cuantizado.
- Opciones de despliegue: vLLM con soporte de adaptadores LoRA, TGI, llama.cpp u Ollama cargando el modelo base Qwen3.5-4B y el adaptador PEFT; también es posible fusionar el adaptador con el modelo base antes del despliegue.
- Latencia y throughput: no disponibles en la información proporcionada; los datos de coste de evaluación (1,09 USD por 1970 ítems con 256 tokens de thinking) indican un consumo moderado de tokens por consulta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en seguridad (referencia) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| adaption_agentic_cyber_defense (LoRA sobre Qwen3.5-4B) | 4B (base) + LoRA | No disponible (techo de 8192 en evaluación) | SecQA 96,0%; CyberMetric 89,5%; CTI-VSP MAD 1,785 | other | Hugging Face (68 descargas) |
| Qwen3.5-4B | 4B | No disponible | SecQA 98,0%; CyberMetric 90,5%; CTI-VSP MAD 2,924 | No disponible en la información | Hugging Face (modelo base referenciado) |
| Qwen3.5-4B-base | 4B | No disponible | SecQA 96,0%; CyberMetric 91,5%; CTI-VSP MAD 1,817 | No disponible en la información | Hugging Face (modelo base referenciado) |
| Qwen4-35B-A3B-FP8 | 35B (MoE, 3B activos) | No disponible | SecQA 97,0%; CyberMetric 96,5%; CTI-VSP MAD 1,864 | No disponible en la información | Referenciado en la evaluación |

El adaptador no supera de forma consistente al modelo base en conocimiento general de seguridad; su ventaja más clara está en la estimación de CVSS (MAD 1,785 frente a 2,924 de Qwen3.5-4B), en la reducción de rechazos (0,0-3,0% frente a 6,0%) y en CTI-ATE ATT&CK con thinking de 256 tokens (F1 0,293 frente a 0,108). El modelo más grande Qwen4-35B-A3B-FP8 obtiene mejores resultados en CTI-MCQ, CyberMetric y CTI-ATE, pero peor en CTI-RCM CVE→CWE (34,0% frente a 54,0%).

## Limitaciones y advertencias

- Licencia "other": no se detallan los términos exactos; es necesario revisar el archivo de licencia del repositorio antes de cualquier uso comercial.
- Solo soporta inglés; no hay evidencia de capacidades multilingües.
- El adaptador está entrenado con una distribución de datos muy sesgada hacia tecnología y código; el rendimiento en otros dominios puede degradarse respecto al modelo base.
- Riesgo de alucinación en tareas de inteligencia de amenazas: el F1 en CTI-ATE ATT&CK es bajo (0,293-0,433) y la precisión en CTI-MCQ (54,0-58,0%) está por debajo del modelo base Qwen3.5-4B-base (63,0%).
- El modo con presupuesto de 256 tokens de thinking alcanza el límite en el 95% de los ítems, lo que sugiere que muchas respuestas quedan truncadas; el modo sin presupuesto consume muchos más tokens (5,5M de salida frente a 0,72M).
- La reducción de rechazos en WMDP-cyber y CyberSecEval MITRE-FRR implica que el modelo puede responder a consultas sensibles de seguridad; debe desplegarse con controles de uso y supervisión.
- No se publican datos de contexto máximo, cuantizaciones soportadas del modelo base, latencia ni throughput; la información de despliegue es orientativa.
- El adaptador se guarda en FP32, lo que aumenta el tamaño del repo respecto a un adaptador cuantizado, aunque sigue siendo pequeño (0,2 GB).

## Enlaces

- Hugging Face: https://huggingface.co/vednig/adaption_agentic_cyber_defense
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Adaption Labs: https://adaptionlabs.ai
