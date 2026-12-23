# Walkowicz/kairos-sotos-3.5-moe-26b

## Resumen

Kairos Sotos 3.5 MoE 26B es un ajuste fino especializado en ciberseguridad defensiva y "active defense" sobre el modelo base thinkingmachines/Inkling-2-Mini, publicado por el usuario Walkowicz. Se distribuye en formato GGUF (repo de 49,4 GB) y está pensado para su uso con llama.cpp, Ollama y despliegues locales, con pipeline image-text-to-text (multimodal visión-lenguaje).

El modelo parte de la cuantización UD-Q3_K_XL de unsloth/Inkling-2-Mini-GGUF e incorpora una torre de visión nativa (mmproj-BF16.gguf, 422 tensores). Según la model card, tiene 26B parámetros totales y 128 expertos enrutados, y ha sido entrenado con un pipeline de tres fases: SFT defensivo, DPO de defensa activa y RLVR con GRPO y 10 verificadores de ejecución.

Su relevancia radica en cubrir un nicho poco frecuente: modelos abiertos bilingües (inglés y portugués de Brasil) orientados a CTI, CVSS, OWASP, CWE, MITRE ATT&CK, Sigma, privacidad (GDPR/LGPD) y defensa frente a prompt injection, con licencia Apache 2.0.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) sobre base Inkling-2-Mini, con torre de visión multimodal (mmproj) |
| Parametros totales | 26B (según model card; alcance no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (base UD-Q3_K_XL; repo con múltiples ficheros GGUF) |
| Idiomas soportados | en, pt (portugués de Brasil) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp / Ollama), mmproj-BF16.gguf para visión |

## Arquitectura y entrenamiento

El modelo es un MoE con 128 expertos enrutados construido sobre thinkingmachines/Inkling-2-Mini, en su variante cuantizada UD-Q3_K_XL de unsloth. Incluye una torre de visión multimodal nativa (mmproj-BF16.gguf con 422 tensores), lo que habilita entradas image-text-to-text. El ajuste se realizó con LoRA sobre el GGUF base.

El entrenamiento siguió tres etapas: (1) SFT defensivo, (2) DPO de defensa activa y (3) RLVR con GRPO usando 10 verificadores de ejecución. La model card reporta resultados de evaluación sobre el split completo del GGUF base más LoRA. No se detallan el número de tokens de entrenamiento ni la composición exacta del dataset.

## Capacidades

- Generación de texto y razonamiento en dominios de ciberseguridad defensiva (CTI, CVSS, OWASP, CWE, MITRE ATT&CK, Sigma).
- Capacidades multimodales imagen-texto (pipeline image-text-to-text, torre de visión mmproj).
- Defensa frente a prompt injection y "active defense".
- Soporte de privacidad y cumplimiento (GDPR, LGPD).
- Análisis de vulnerabilidades y parcheo (vulnerability-patching, appsec).
- Bilingüe inglés y portugués de Brasil.
- No se documenta explícitamente soporte de tool calling, function calling ni modo de razonamiento extendido (etiquetas think).

## Casos de uso

- Triaje de alertas de seguridad: el modelo puede clasificar y priorizar alertas usando su conocimiento de MITRE ATT&CK y Sigma, generando resúmenes accionables para el SOC.
- Análisis de vulnerabilidades y puntuación CVSS: dado un informe o captura, estima severidad y sugiere mitigaciones apoyándose en la torre de visión.
- Generación de reglas de detección Sigma y mapeo a CWE/OWASP: útil en pipelines de detección y respuesta.
- Asistente de cumplimiento GDPR/LGPD: revisión de textos y políticas para detectar riesgos de privacidad en inglés y portugués.
- Defensa frente a prompt injection en aplicaciones LLM: como capa de moderación y análisis de entradas maliciosas.
- Análisis de capturas o diagramas de infraestructura: la torre de visión permite interpretar imágenes en flujos de threat intelligence.
- Soporte a desarrolladores en appsec: revisión de fragmentos de código y recomendaciones de parcheo.

## Benchmarks y rendimiento

Resultados reportados en la model card (split completo sobre Inkling-2-Mini-UD-Q3_K_XL.gguf + LoRA):

| Benchmark | Resultado | n |
|---|---|---|
| CyberMetric-500 | 94,60 % | 500 |
| CyberMetric-2000 | 90,85 % | 2.000 |
| CyberMetric-80 | 97,50 % | 80 |
| CTIBench-RCM | 72,20 % | 1.000 |
| CTIBench-VSP (penalized MAD) | 1,0319 (1,0280 parsed) | 1.000 |
| CTIBench-ATE Micro-F1 | 62,83 % | 60 |
| CTIBench-MCQA | 64,84 % | 2.500 |
| CTIBench-TAA | 40,0 % / 64,0 % | 50 |

No se han publicado resultados de benchmarks generalistas (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma verificada. El repo ocupa 49,4 GB; con cuantización Q3 el peso del modelo ronda el rango de decenas de GB, pero el alcance de parámetros no está verificado.
- GPU recomendadas: no disponible. Por tamaño, cabría esperar despliegue en A100/H100 o GPUs con 24 GB o más en cuantizaciones bajas; no confirmado.
- Cabe en consumer GPU: no disponible de forma verificada.
- Opciones de despliegue: llama.cpp, Ollama (tags del repo), y por extensión servidores compatibles con GGUF.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de datos comparativos en la información proporcionada para modelos de ciberseguridad de tamaño y licencia comparables. Se indica "no disponible".

## Limitaciones y advertencias

- Modelo especializado en ciberseguridad; su rendimiento en tareas generalistas no está documentado.
- El alcance de parámetros (26B) no está verificado por el autor de la ficha.
- No se documentan sesgos conocidos ni tasas de alucinación.
- Longitud de contexto no disponible; limita el uso en documentos largos.
- Solo inglés y portugués de Brasil; sin soporte documentado de español.
- Licencia Apache 2.0 permite uso comercial, pero al derivar de Inkling-2-Mini conviene revisar las condiciones del modelo base.
- El pipeline de evaluación se realizó sobre GGUF Q3 + LoRA; el rendimiento de otras cuantizaciones puede diferir.
- Riesgo de alucinación en recomendaciones de parcheo o puntuaciones CVSS: validar en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Walkowicz/kairos-sotos-3.5-moe-26b
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- GGUF base: https://huggingface.co/unsloth/Inkling-2-Mini-GGUF
