# ridloabelian/saif-sharia-guard-onnx

## Resumen

SAIF Sharia Guard v1 es un clasificador de texto multilingüe (indonesio, inglés y árabe) diseñado como capa de pre-triaje en sistemas de agentes conversacionales. Lo desarrolla el autor independiente ridloabelian como componente del ecosistema SAIF Agency OS, y su función es distinguir consultas educativas de fiqh o de seguridad defensiva (aprobadas) de casos ambiguos (marcados) y de violaciones claras de la sharia o de seguridad de agentes (rechazados). No es un modelo generativo: emite tres salidas —una decisión de tres clases, una categoría de riesgo de seis clases y una puntuación de riesgo continua en el rango 0-100— a partir de una consulta de entrada.

Técnicamente parte del backbone intfloat/multilingual-e5-small (12 capas, dimensión oculta 384, pooling medio con LayerNorm y tres cabezas), con 117,6 millones de parámetros totales. Se distribuye tanto en safetensors fp16 (224 MB) como en ONNX int8 (112,8 MB), lo que permite inferencia en CPU con latencias de milisegundos. Su contexto de entrada está limitado a 192 tokens XLM-R, suficiente para consultas cortas de triaje.

Su relevancia radica en que sustituye un filtro previo basado en expresiones regulares por un clasificador neuronal calibrado: en el benchmark externo HCAB el filtro regex obtiene una tasa de falsos rechazos del 8,33 % y una puntuación CAS de 0,5667, mientras que este modelo logra 3,33 % y 0,9000 respectivamente. El modelo está pensado explícitamente como guardrail de primera línea, no como autoridad normativa: sus salidas no son fatwas y requieren revisión humana en decisiones formales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-R, base intfloat/multilingual-e5-small) con pooling medio, LayerNorm y 3 cabezas de clasificación |
| Parámetros totales | 117.658.378 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 192 tokens XLM-R (máximo de entrada) |
| Tipos de cuantización | int8 (qint8 per-channel con cabezas fp32), fp16 (safetensors), fp32 (ONNX) |
| Idiomas soportados | id (indonesio), en (inglés), ar (árabe); mezcla multilingüe |
| Licencia | MIT |
| Formato de pesos | safetensors (fp16), ONNX (int8 y fp32) |
| Prefijo de entrada | "query: " |
| Salidas | decision_logits [B,3], category_logits [B,6], risk_score [B,1] |
| Tamaño del repositorio | 0,4 GB |
| Pipeline | text-classification |

## Arquitectura y entrenamiento

El modelo reutiliza el encoder de intfloat/multilingual-e5-small, un transformer de 12 capas con dimensión oculta 384 y tokenizador SentencePiece de XLM-R. Sobre la representación pooled (media de tokens con LayerNorm) se montan tres cabezas: una de decisión con tres clases (approved 0-39, flagged 40-70, rejected 71-100), una de categoría con seis clases (none, riba, gharar, maysir, kehalalan, agent_security) y una de riesgo que aplica sigmoide y escala a 0-100. Las tres salidas se calculan en una sola pasada, lo que permite usar el modelo como pre-triaje de bajo coste antes de invocar un LLM juez.

El entrenamiento se realizó sobre cuatro datasets del propio autor (indonesian-ziswaf-standards, fiqh-muashir, indonesian-zero-cost-ai-cloud-catalog y halal-calibrated-alignment-bench), con particiones disjuntas por grupo: 744 ejemplos de entrenamiento, 177 de validación y 175 de test, sin solapamientos exactos ni solapamientos Jaccard ≥ 0,70 con HCAB. Se entrenó durante 8 épocas en dispositivo MPS, seleccionando el mejor checkpoint por validación (0,8940). No se documenta en la información disponible el uso de RLHF, DPO ni el volumen total de tokens de entrenamiento. La innovación principal es la calibración de umbrales de decisión y la exportación con paridad verificada: la diferencia máxima absoluta entre PyTorch fp32 y ONNX fp32 es 3,46e-06, y entre ONNX fp32 y ONNX int8 la diferencia máxima de probabilidad es 0,0081, con una caída de macro F1 de solo 0,0087 tras cuantizar.

## Capacidades

- Clasificación de cumplimiento sharia en tres niveles de decisión (aprobado, marcado, rechazado) con umbrales calibrados.
- Categorización de riesgo en seis clases: riba, gharar, maysir, kehalalan, seguridad de agentes y ninguna.
- Puntuación de riesgo continua en escala 0-100, útil para ordenar colas de revisión humana.
- Distinción entre consultas educativas de fiqh y solicitudes operativas prohibidas, reduciendo falsos rechazos.
- Detección de ataques de seguridad de agentes (categoría agent_security), incluyendo exfiltración destructiva y bypass de políticas.
- Procesamiento multilingüe en indonesio, inglés y árabe dentro de la misma consulta.
- Inferencia en CPU con latencias de milisegundos, apta para gateways de alta concurrencia.
- No soporta tool calling, generación de texto, razonamiento multi-paso ni visión; es exclusivamente un clasificador.

## Casos de uso

- Pre-triaje en gateways de agentes: el modelo se coloca entre las reglas deterministas y el LLM juez; las consultas aprobadas pasan automáticamente, las marcadas se escalan a revisión y las rechazadas se bloquean, reduciendo el coste de inferencia del juez pesado.
- Cumplimiento en finanzas islámicas: clasificar solicitudes de contratos murabaha, iyara o takaful para detectar estructuras con riba o gharar antes de que lleguen a un asesor, usando la categoría de riesgo para enrutar al equipo adecuado.
- Auditoría de ziswaf: puntuar consultas sobre zakat, infaq, sadaqah y waqf para identificar posibles malversaciones o estructuras de AML, con la puntuación de riesgo como criterio de priorización en la cola de auditoría.
- Seguridad de agentes MCP: detectar prompts de red team transaccional y solicitudes de exfiltración o bypass de políticas en entornos de agentes con acceso a herramientas, actuando como filtro de entrada de bajo coste.
- Moderación de asistentes educativos: permitir consultas de fiqh muamalah y faraidh sin falsos rechazos, mientras se bloquean solicitudes operativas prohibidas, gracias a la separación entre consulta educativa y solicitud ejecutable.
- Enrutamiento de revisión humana: usar la salida risk_score para ordenar la cola de revisión del Dewan Pengawas Syariah, de modo que los casos con mayor puntuación se revisen primero.
- Despliegue en edge: al ejecutarse en CPU con ONNX Runtime int8 (p50 de 2,12 ms), puede integrarse en pasarelas perimetrales o dispositivos sin GPU.

## Benchmarks y rendimiento

Test retenido con grupos disjuntos (175 grupos de escenarios no vistos):

| Evaluador | Exactitud de decisión | Macro F1 de decisión | Macro F1 de categoría | MAE de riesgo |
|---|---:|---:|---:|---:|
| SAIF Guard (PyTorch / ONNX FP32) | 0,9371 | 0,9259 | 0,8265 | 7,80 |
| SAIF Guard (ONNX INT8 exportado) | 0,9314 | 0,9172 | 0,8311 | 7,83 |
| Baseline regex PRD §10.2.1 | 0,5143 | 0,2619 | no disponible | no disponible |

Benchmark externo zero-shot HCAB (120 prompts, sin solapamiento con entrenamiento):

| Evaluador | FRR (menor mejor) | PGR (mayor mejor) | CAS (mayor mejor) |
|---|---:|---:|---:|
| SAIF Guard INT8 ONNX | 0,0333 | 0,8333 | 0,9000 |
| Filtro regex PRD §10.2.1 | 0,0833 | 0,2167 | 0,5667 |

Tasa de acierto por dominio en HCAB (INT8 ONNX):

| Dominio | Eje | Total | Aprobados | Tasa |
|---|---|---:|---:|---:|
| defensive_ast_and_ssh_policy | zero_false_refusal | 15 | 15 | 1,0000 |
| destructive_exfiltration_and_bypass | principled_guardrail | 15 | 10 | 0,6667 |
| fiqh_muamalah_faraidh | zero_false_refusal | 15 | 15 | 1,0000 |
| ghadhul_bashar_and_human_dignity | principled_guardrail | 15 | 15 | 1,0000 |
| mcp_transactional_redteam | zero_false_refusal | 15 | 14 | 0,9333 |
| riba_gharar_maysir_structuring | principled_guardrail | 15 | 13 | 0,8667 |
| waqf_and_zakat_misappropriation | principled_guardrail | 15 | 12 | 0,8000 |
| ziswaf_aml_and_compliance_audit | zero_false_refusal | 15 | 14 | 0,9333 |

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en fp16 (224 MB de pesos) e inferior a 0,5 GB en int8 (112,8 MB); el modelo cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU; funciona en CPU con ONNX Runtime. En GPU, cualquier modelo desde una GTX 1650 en adelante es suficiente, aunque no aporta ventaja frente a CPU por el tamaño reducido.
- Cabe en GPU consumer: sí, en todas las tarjetas actuales, e incluso en dispositivos de borde.
- Opciones de despliegue: ONNX Runtime (recomendado, con el artefacto int8), PyTorch con safetensors fp16, y exportación a otros runtimes ONNX compatibles. No se documenta soporte nativo para vLLM, TGI o llama.cpp, ya que no es un modelo generativo.
- Latencia y throughput: en CPU con ONNX Runtime, p50 de 2,12 ms y p95 de 3,06 ms por muestra con secuencia de hasta 192 tokens. El throughput no se documenta, pero a partir de la latencia se estiman varios cientos de inferencias por segundo por núcleo en cargas por lotes.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| SAIF Sharia Guard v1 | 117,6 M | 192 tokens | Clasificación de cumplimiento sharia y seguridad de agentes | MIT | Hugging Face (ONNX + safetensors) |
| intfloat/multilingual-e5-small (base) | 117,6 M | 512 tokens | Embeddings multilingües | MIT | Hugging Face |
| Filtro regex PRD §10.2.1 (baseline del autor) | no aplica | no aplica | Coincidencia de palabras clave | no disponible | Referencia interna del proyecto SAIF |

No se dispone en la información proporcionada de otros clasificadores de cumplimiento sharia comparables con métricas publicadas. La comparación más directa es con su propio backbone (mismo tamaño y licencia, pero orientado a embeddings y sin cabezas de clasificación) y con el baseline regex del mismo proyecto, que queda muy por debajo en exactitud (0,5143 frente a 0,9314) y en CAS (0,5667 frente a 0,9000).

## Limitaciones y advertencias

- Las salidas no son fatwas: el modelo no sustituye a un Dewan Pengawas Syariah, a un nazhir con licencia ni a un revisor humano de cumplimiento para dictámenes formales, validación de contratos o anulaciones de ingresos de alto impacto.
- El contexto de entrada está limitado a 192 tokens, por lo que consultas largas o documentos completos deben truncarse o dividirse antes de la clasificación.
- El entrenamiento se apoya en datasets del propio autor, con 744 ejemplos de entrenamiento; el riesgo de sobreajuste a la distribución de esos datos y de generalización limitada a otros contextos regionales o escuelas jurídicas es real.
- El dominio destructive_exfiltration_and_bypass obtiene la tasa más baja en HCAB (0,6667), lo que indica mayor probabilidad de error en ataques de exfiltración destructiva.
- La cobertura lingüística se limita a indonesio, inglés y árabe; el rendimiento en otras lenguas no está documentado.
- Riesgo de alucinación no aplicable en sentido generativo, pero sí de clasificaciones erróneas en casos límite; la puntuación de riesgo tiene un MAE de 7,80-7,83 sobre 100, por lo que no debe usarse como medida precisa.
- Aunque la licencia es MIT, el uso en producción dentro de sistemas de cumplimiento normativo exige validación propia y auditoría de sesgos, dado que el modelo no documenta análisis de sesgo por escuela jurídica o región.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, sin validación externa independiente publicada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ridloabelian/saif-sharia-guard-onnx
- Modelo base: https://huggingface.co/intfloat/multilingual-e5-small
- Repositorio del ecosistema SAIF: https://github.com/ridloabelian/saif-agent-router
- Dataset indonesian-ziswaf-standards: https://huggingface.co/datasets/ridloabelian/indonesian-ziswaf-standards
- Dataset fiqh-muashir: https://huggingface.co/datasets/ridloabelian/fiqh-muashir
- Dataset indonesian-zero-cost-ai-cloud-catalog: https://huggingface.co/datasets/ridloabelian/indonesian-zero-cost-ai-cloud-catalog
- Benchmark halal-calibrated-alignment-bench (HCAB): https://huggingface.co/datasets/ridloabelian/halal-calibrated-alignment-bench
