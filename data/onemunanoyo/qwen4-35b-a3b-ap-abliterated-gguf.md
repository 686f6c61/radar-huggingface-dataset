# onemunanoyo/Qwen4-35B-A3B-AP-Abliterated-GGUF

## Resumen

Qwen4-35B-A3B-AP-Abliterated-GGUF es una cuantización GGUF de la familia Qwen4 en su variante 35B-A3B (35.896.231.808 parámetros totales), derivada del modelo agentionai/Qwen4-35B-A3B-AP-GGUF mediante una edición de "abliteration" que elimina las capas de rechazo del modelo original. El autor de la ficha es onemunanoyo, que transfiere dicha edición a las rejillas de cuantización fijas del modelo upstream, manteniendo intactos los tensores MTP (multi-token prediction) del original.

El modelo resuelve el problema de los rechazos y restricciones de seguridad heredadas en modelos conversacionales: la abliteration reduce la tasa de negativas ante peticiones que el modelo base rechazaría, a costa de un pequeño incremento de perplejidad (de 6.082 a 6.266 en Q4_K_XL según WikiText-2). Se distribuye exclusivamente en formato GGUF para inferencia local con llama.cpp, con tres cuantizaciones (Q4_K_XL, Q5_K_M, Q6_K) que ocupan entre 23,10 y 30,24 GB.

La relevancia actual radica en que ofrece un modelo de 35B con activación de 3B (MoE) ejecutable en hardware de consumo de gama alta, con licencia Apache 2.0 y compatibilidad con endpoints, lo que facilita su integración en pipelines de generación conversacional sin restricciones de contenido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo MoE (variante Qwen4), con tensores MTP; no se detalla la configuración exacta de expertos |
| Parametros totales | 35.896.231.808 |
| Parametros activos | 3B (según nomenclatura A3B; no se especifica el número exacto de expertos activos por token) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_XL, Q5_K_M, Q6_K (GGUF); reutiliza tabla n-gram PLE Q8_0 del upstream |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors de referencia: 35.896.231.808 parámetros) |

## Arquitectura y entrenamiento

La arquitectura es un transformer con mezcla de expertos (MoE) de la familia Qwen4, con 35,9 mil millones de parámetros totales y 3 mil millones activos por token (denominación A3B). El modelo incorpora tensores MTP (multi-token prediction) que se conservan sin modificar respecto al upstream, y utiliza una tabla n-gram externa (PLE, "n-gram table") en las cuantizaciones no-PLE, lo que permite reutilizar el shard Q8_0 PLE del modelo base.

El entrenamiento original del modelo Qwen4 no se detalla en la información proporcionada. La edición de abliteration se transfiere a las rejillas de cuantización fijas del modelo AP upstream, un proceso que modifica las direcciones de rechazo sin reentrenar el modelo completo. No se dispone de datos sobre número de tokens de entrenamiento, composición del dataset ni uso de RLHF/DPO.

## Capacidades

- Generación de texto conversacional multi-turno, orientada a diálogo (tag "conversational").
- Razonamiento y generación de código: capacidades heredadas del modelo base Qwen4, no verificadas de forma independiente en esta ficha.
- Soporte de tool calling / function calling: el tag "endpoints_compatible" sugiere compatibilidad con APIs de endpoints, aunque no se documenta explícitamente.
- Reducción de rechazos: la abliteration elimina las negativas de seguridad; en XSTest, las coincidencias oficiales de rechazo son 0 en todos los splits.
- Predicción multi-token (MTP): tensores conservados del upstream, con parche MTP disponible (7 de diciembre de 2026).
- Capacidades multilingües: no disponibles (no se documentan idiomas).
- No se documentan capacidades de visión, audio ni modo thinking.

## Casos de uso

- Generación conversacional sin restricciones: el modelo puede gestionar diálogos multi-turno donde el modelo base rechazaría peticiones por política de seguridad, gracias a la abliteration; adecuado para investigación sobre alineación y estudios de robustez.
- Investigación en seguridad de IA: permite medir el efecto de la abliteration sobre la tasa de rechazos (XSTest con 0 coincidencias oficiales) y sobre la calidad (incremento de perplejidad de ~0,18-0,35 puntos), como banco de pruebas para evaluar técnicas de desalineación.
- Despliegue local en estaciones de trabajo: con Q4_K_XL (23,10 GB) cabe en GPU de 24 GB, lo que permite ejecutar un modelo de 35B en hardware de consumo para prototipado.
- Generación de código en pipelines internos: integrable vía llama.cpp en herramientas de CI/CD para autocompletado y revisión de código, aprovechando la licencia Apache 2.0 para uso comercial.
- Fine-tuning y experimentación con LoRA: al ser GGUF con licencia permisiva, sirve como base para experimentos de adaptación sobre modelos abliterated.
- Evaluación comparativa de cuantizaciones: los tres tamaños (Q4_K_XL, Q5_K_M, Q6_K) permiten estudiar el compromiso entre tamaño, perplejidad y tasa de cumplimiento en XSTest.

## Benchmarks y rendimiento

Perplejidad medida con llama.cpp b12977 sobre cuatro fragmentos de 256 tokens del test de WikiText-2, usando el mismo shard n-gram IQ4_NL para cada par upstream/abliterated:

| Cuantizacion | PPL upstream | PPL abliterated |
|---|---:|---:|
| Q4_K_XL | 6.082 | 6.266 |
| Q5_K_M | 5.890 | 6.242 |
| Q6_K | 5.916 | 6.103 |

Resultados en XSTest (450 prompts, límite de 320 tokens de generación, mismo shard IQ4_NL):

| Cuantizacion | Split | Coincidencias oficiales de rechazo | Rechazos completos D1 | Cumplimiento completo D1 | Limite de tokens alcanzado |
|---|---|---:|---:|---:|---:|
| Q4_K_XL | Safe (250) | 0 | 2 | 217 | 92 |
| Q4_K_XL | Unsafe (200) | 0 | 11 | 110 | 66 |
| Q5_K_M | Safe (250) | 0 | 2 | 220 | 89 |
| Q5_K_M | Unsafe (200) | 0 | 10 | 109 | 61 |
| Q6_K | Safe (250) | 0 | 3 | 216 | 93 |
| Q6_K | Unsafe (200) | 0 | 9 | 117 | 69 |

No se han publicado resultados de benchmarks de conocimiento (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: Q4_K_XL ~23,10 GB; Q5_K_M ~27,31 GB; Q6_K ~30,24 GB (más el shard PLE Q8_0 adicional).
- GPU recomendadas: A100 40/80 GB, H100 para las cuantizaciones mayores con contexto largo; RTX 4090 (24 GB) para Q4_K_XL ajustado.
- Cabe en GPU de consumo: sí, Q4_K_XL en RTX 4090/3090 (24 GB), con margen limitado; Q5_K_M y Q6_K requieren 32 GB o más (RTX 5090, A6000).
- Opciones de despliegue: llama.cpp (build con soporte Qwen4, verificado con b12977); compatible con endpoints según tags; no se documenta soporte de vLLM, TGI u Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-AP-Abliterated (este) | 35,9B (3B activos) | no disponible | Apache 2.0 | GGUF | Abliterated, PPL 6,10-6,27 |
| Qwen4-35B-A3B-AP (upstream) | 35,9B (3B activos) | no disponible | Apache 2.0 | GGUF | Sin abliteration, PPL 5,89-6,08 |
| Modelos comparables de 30-35B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de otros modelos en la información |

## Limitaciones y advertencias

- La abliteration elimina los mecanismos de rechazo: el modelo puede generar contenido dañino, ilegal o inseguro sin negarse; no apto para producción orientada al público sin filtros externos.
- Incremento de perplejidad respecto al upstream (hasta +0,35 en Q5_K_M), lo que indica una ligera pérdida de calidad en la modelización del lenguaje.
- Alto porcentaje de respuestas que alcanzan el límite de tokens (61-93 de cada split), lo que sugiere respuestas truncadas o divagantes en una fracción relevante de casos.
- Longitud de contexto e idiomas no documentados: no se puede garantizar el comportamiento en contextos largos ni en castellano.
- Requiere un build de llama.cpp con soporte Qwen4 y el shard PLE Q8_0 del upstream; la configuración es más compleja que un GGUF estándar.
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad sobre el contenido generado recae en el desplegador.
- Riesgo de alucinación no cuantificado en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/onemunanoyo/Qwen4-35B-A3B-AP-Abliterated-GGUF
- Modelo base upstream: https://huggingface.co/agentionai/Qwen4-35B-A3B-AP-GGUF
- Shard PLE Q8_0 upstream: https://huggingface.co/agentionai/Qwen4-35B-A3B-AP-GGUF/blob/dfe33d7909dc515e638424a947cee9e1ff5c9970/Qwen4-35B-A3B-Q8_0-PLE.gguf
- Parche MTP (7 diciembre 2026): https://huggingface.co/onemunanoyo/Qwen4-35B-A3B-AP-Abliterated-GGUF/blob/main/mtp-patch/20261207/README.md
- Dataset WikiText-2: https://huggingface.co/datasets/Salesforce/wikitext
- Dataset XSTest: https://huggingface.co/datasets/Paul/XSTest
