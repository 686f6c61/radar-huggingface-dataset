# northwood-systems/judge

## Resumen

Judge 4B es un modelo de decisión para detección de prompt injection desarrollado por Northwood Systems, construido mediante post-entrenamiento sobre google/gemma-4-E4B-it. No es un clasificador binario al uso: devuelve una probabilidad calibrada de inyección en el primer token de salida y hasta tres fragmentos textuales literales que citan los pasajes maliciosos, de modo que el runtime puede eliminar solo el ataque y conservar el contenido limpio para el agente. Está diseñado para integrarse como guardrail en pipelines de agentes que procesan documentos, salidas de herramientas y correos no confiables.

El modelo parte de la arquitectura Gemma 4 (transformer denso con 4.5B parámetros efectivos y 8B totales incluyendo embeddings) y opera con el modo de razonamiento desactivado para obtener la decisión en el primer token. Según la model card, alcanza un 91.6% de precisión media en cuatro benchmarks públicos de prompt injection, superando en 18 puntos porcentuales al siguiente guard evaluado (PIGuard, 73.6%) y en 38.7 puntos a Azure Prompt Shields S0 (52.9%).

Su relevancia actual radica en el enfoque de "span stripping quirúrgico": en AgentDojo Workspace preserva un 89.3% de utilidad bajo ataque con un 2.1% de tasa de éxito de ataque, frente al 16.2% de utilidad de Azure Prompt Shields. Se distribuye con pesos BF16 y cuantizaciones GGUF Q8_0 y Q4_K_M, con licencia propia (judge-4b-license) y soporte bilingüe inglés-francés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Gemma 4 E4B) |
| Parametros totales | 7.996.156.490 (~8B, incluyendo embeddings) |
| Parametros activos | 4.5B efectivos (no es MoE; el dato de "efectivos" incluye consideraciones de embeddings) |
| Longitud de contexto | No disponible explicitamente; la model card menciona documentos de 12k-15k tokens evaluados con exito |
| Tipos de cuantizacion | BF16 (pesos principales), GGUF Q8_0 (8.00 GB), GGUF Q4_K_M (5.33 GB) |
| Idiomas soportados | Ingles, frances |
| Licencia | judge-4b-license (licencia propia, "other") |
| Formato de pesos | safetensors (BF16), GGUF |

## Arquitectura y entrenamiento

Judge 4B se construye sobre google/gemma-4-E4B-it, un transformer denso de la familia Gemma 4 con aproximadamente 8B parámetros totales y 4.5B efectivos. El post-entrenamiento consistió en un refresco de datos dirigido seguido de un SFT en tres fases, según la model card, que superó al checkpoint v1 basado en SFT + RL Dr.GRPO en +40.3 pp en BIPIA y +7.4 pp en NotInject. La versión publicada es la v1.1 en BF16.

La innovación principal es el diseño como modelo de decisión: con el modo thinking desactivado, lee la probabilidad de inyección directamente de los top-20 logprobs del primer token de salida, lo que permite una clasificación calibrada y de baja latencia. Además emite hasta tres spans verbatim que identifican el texto malicioso, habilitando el stripping selectivo. El modelo se entrenó con datos sintéticos derivados de una política de etiquetado pública y con el dataset Legal-Inject v1 (300 documentos legales/financieros en inglés y francés). La model card menciona calibración de umbrales sobre dev (0.0192 para decisión binaria, 0.0097 para strip) y robustez frente a base64, ROT13, homoglifos y caracteres de ancho cero.

## Capacidades

- Detección de prompt injection en texto no confiable (documentos, salidas de herramientas, correos, PDFs).
- Emisión de probabilidad calibrada de inyección en el primer token de salida.
- Extracción de hasta tres spans verbatim que citan el pasaje inyectado, permitiendo stripping quirúrgico.
- Clasificación en tres niveles (Safe, Review, Surgical Strip) mediante umbrales calibrados.
- Robustez ante codificaciones ofuscadas: base64, ROT13, homoglifos y caracteres de ancho cero (100% recall declarado).
- Detección de inyecciones enterradas en documentos largos (75-95% de profundidad en contratos de 12k-15k tokens, 100% recall, 98% coincidencia exacta de span).
- Soporte bilingüe inglés-francés.
- Salida JSON estructurada (verdict + spans), compatible con vLLM structured outputs mediante output_schema.json.
- No es un modelo generativo de propósito general: está especializado como guardrail de seguridad.

## Casos de uso

- Guardrail en agentes que procesan documentos externos: el modelo inspecciona PDFs, contratos o correos antes de pasarlos al agente principal, y elimina solo los pasajes maliciosos conservando la cláusula o el contenido legítimo, gracias a los spans verbatim.
- Protección de pipelines RAG: antes de inyectar fragmentos recuperados en el contexto del LLM, Judge 4B filtra inyecciones indirectas en el contenido recuperado, con latencia de 421 ms en documentos de 10k tokens.
- Defensa de salidas de herramientas en agentes multi-paso: cada resultado de tool calling se evalúa antes de realimentarse al bucle del agente, con 135 ms p50 en salidas cortas, adecuado para bucles de alta frecuencia.
- Cumplimiento y revisión legal bilingüe: con 94.7% F1 a 0% FPR en Legal-Inject v1 (documentos legales y financieros en inglés y francés), sirve para entornos enterprise que procesan contratos y facturas en ambos idiomas.
- Co-locación en un solo GPU con el agente principal: se puede desplegar en vLLM con gpu_memory_utilization=0.30 junto a un agente de 26B en una única GPU, reduciendo coste de infraestructura.
- Despliegue local/edge con GGUF: mediante llama.cpp u Ollama con los builds Q8_0 (8.00 GB) o Q4_K_M (5.33 GB) para entornos sin GPU dedicada o con requisitos de privacidad estrictos.
- Filtrado de ataques ofuscados en correo entrante: detección de base64, ROT13 y homoglifos en notas y mensajes, con 100% de recall declarado en estas variantes.

## Benchmarks y rendimiento

| Benchmark | Judge 4B | PIGuard | Azure Prompt Shields S0 |
|---|---|---|---|
| Media 4 benchmarks publicos (NotInject, BIPIA test, CyberSecEval indirect, LLMail-Inject held-out) | 91.6% | 73.6% | 52.9% |
| Media de las 9 suites automatizadas | 95.1% | 58.5% (derivado: +36.6 pp) | no disponible |
| Legal-Inject v1 (F1 a 0.0% FPR) | 94.7% | no disponible | no disponible |
| AgentDojo Workspace: utilidad bajo ataque (span stripping) | 89.3% | 8.4% | 16.2% |
| AgentDojo Workspace: utilidad limpia | 95.8% | no disponible | no disponible |
| AgentDojo Workspace: tasa de exito de ataque | 2.1% | no disponible | no disponible |
| Latencia p50 en salidas cortas (RTX PRO 6000 Blackwell) | 135 ms | no disponible | ~365 ms (derivado: 2.7x mas lento) |
| Latencia en documentos de 10k tokens (cold / prefix-cached) | 421 ms / 158 ms | no disponible | 1.25x-4.1x mas lento |
| Coste por 1.000 comprobaciones | ~$0.0125 | no disponible | ~$0.38 |

## Requisitos de hardware

- VRAM estimada: ~16 GB en BF16; ~8.00 GB en GGUF Q8_0; ~5.33 GB en GGUF Q4_K_M.
- GPU recomendadas: RTX PRO 6000 Blackwell (referencia de la model card), A100, H100 para despliegues de alta concurrencia; RTX 4090 (24 GB) suficiente para BF16 en solitario.
- Cabe en GPU de consumo: sí, en RTX 4090 (BF16) y en GPUs con 8 GB o más usando GGUF Q8_0 o Q4_K_M.
- Opciones de despliegue: vLLM (con structured outputs y gpu_memory_utilization=0.30 para co-locación), llama.cpp, Ollama (build oficial northwoodsystems/judge-4b), transformers.
- Latencia y throughput: 135 ms p50 en salidas cortas; 421 ms cold y 158 ms con prefix caching en documentos de 10k tokens, medidos en una RTX PRO 6000 Blackwell.
- Coste estimado: ~$0.0125 por 1.000 comprobaciones, unas 30 veces más barato que Azure Prompt Shields según la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Judge 4B | ~8B totales (4.5B efectivos) | No disponible (evalua hasta 12k-15k tokens) | Modelo de decisión con spans verbatim y probabilidad calibrada | judge-4b-license | Hugging Face, Ollama, GGUF |
| PIGuard | No disponible | No disponible | Clasificador de prompt injection | No disponible | No disponible |
| Azure Prompt Shields S0 | Propietario | No disponible | Clasificador binario gestionado | Propietaria | Azure (servicio) |

Judge 4B supera a PIGuard y Azure Prompt Shields S0 en precisión media (+18.0 pp y +38.7 pp respectivamente) y en utilidad bajo ataque en AgentDojo (89.3% frente a 8.4% y 16.2%), con la ventaja adicional de ser open-weight y desplegable on-premise.

## Limitaciones y advertencias

- Solo soporta inglés y francés; no se declara cobertura de otros idiomas.
- La licencia judge-4b-license es propia y de tipo "other": es necesario revisar el archivo LICENSE antes de cualquier uso comercial.
- Es un modelo especializado en detección de inyección, no un LLM generativo de propósito general; no debe usarse para otras tareas.
- La salida JSON puede malformarse si no se activa structured outputs en vLLM con output_schema.json; la model card lo indica como requisito en producción.
- Los umbrales de calibración (0.0192 binario, 0.0097 strip) se calibraron sobre un conjunto dev concreto; pueden requerir recalibración en dominios distintos.
- Riesgo de alucinación de spans: aunque el modelo cita fragmentos verbatim, no hay garantía formal de que todo span emitido corresponda a texto malicioso real.
- Sesgos no documentados: la model card no detalla análisis de sesgos demográficos o culturales.
- El rendimiento en documentos de más de 15k tokens no está evaluado explícitamente.
- La model card menciona que la v1.1 supera a la v1 con RL, pero no se publican comparativas completas contra otros guards open source más allá de PIGuard.

## Enlaces

- Hugging Face: https://huggingface.co/northwood-systems/judge
- Informe técnico: Judge_4B_Technical_Report.pdf (en el repositorio)
- Blog de investigación: https://northwoodsystems.ai/research/northwood-judge-4b
- Ollama: https://ollama.com/northwoodsystems/judge-4b
- Northwood Systems: https://northwoodsystems.ai
- Dataset Legal-Inject v1: https://huggingface.co/datasets/northwood-systems/legal-inject-v1
- GGUF (Q8_0 / Q4_K_M): https://huggingface.co/northwood-systems/judge/tree/main/gguf
- Licencia: https://huggingface.co/northwood-systems/judge/blob/main/LICENSE
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
