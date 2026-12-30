# peter220569/Qwen4-35B-A3B-CyberSec-Nokeepai

## Resumen

`peter220569/Qwen4-35B-A3B-CyberSec-Nokeepai` es un ajuste fino mediante LoRA del modelo `nokeepai/Qwen4-35B-A3B-Unbound` (a su vez derivado de `Qwen/Qwen4-35B-A3B`, un transformer híbrido con mezcla de expertos publicado por el equipo Qwen el 4 de diciembre de 2026). El objetivo declarado es especializarlo en tareas de ciberseguridad (el tag incluye `cybersecurity`) mediante SFT supervisado sobre un dataset de más de 190.000 filas, manteniendo la licencia Apache-2.0 del modelo base.

El modelo sigue la nomenclatura "35B-A3B", que indica 35.000 millones de parámetros totales con aproximadamente 3.000 millones activos por token, una configuración MoE típica de la familia Qwen4 diseñada para inference eficiente con calidad de un modelo mucho mayor. El autor indica explícitamente que es un "rerun" limpio desde el checkpoint BF16 de `nokeepai/Qwen4-35B-A3B-Unbound` v2.0, descartando una línea anterior basada en `OpenUncensored/...` por motivos de linaje.

El estado en el momento de la consulta (30 de diciembre de 2026) es de entrenamiento en curso: no hay checkpoints publicados todavía, los pesos descargables no están disponibles y el repositorio contiene principalmente scripts de entrenamiento, conversión y evaluación. Los artefactos (adaptadores BF16 y packs NVFP4-Basalt) se irán subiendo bajo `runs/e1/`, `runs/e2/` y `runs/e3/` a medida que complete cada época.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con atención lineal + atención dispersa y mezcla de expertos (MoE), según la familia Qwen4 |
| Parámetros totales | 35.000 millones (según nomenclatura "35B-A3B") |
| Parámetros activos | ~3.000 millones (según nomenclatura "A3B") |
| Longitud de contexto | Hasta 1.048.576 tokens (configuración local `--max-context 1048576` reportada en scripts); contexto nominal del base no disponible |
| Tipos de cuantización | NVFP4 (packs Basalt para NVIDIA Blackwell), PLE-Q8_0, BF16; GGUF no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (base), adaptadores LoRA, packs NVFP4-Basalt, DFlash2 |

## Arquitectura y entrenamiento

El modelo base `Qwen/Qwen4-35B-A3B` emplea una arquitectura híbrida que combina atención lineal y atención dispersa (sparse attention), además de mezcla de expertos con ~3.000 millones de parámetros activos sobre ~35.000 millones totales. Sobre ese base, `nokeepai/Qwen4-35B-A3B-Unbound` produjo una versión v2.0 en BF16 sin censura; `peter220569` aplica sobre ella un LoRA de rango r=32 (1.862.205.440 parámetros entrenables) con Unsloth SFTTrainer, secuencia de 32.768 tokens, LR 1e-5 con scheduler coseno, batch efectivo 16 (micro-batch 1 × grad_accum 16), `max_grad_norm` 1.0 y 3 épocas (35.772 steps totales, 11.924 por época).

El dataset es v3 "exact" con 190.778 filas de train (SHA-256 `aafedefc9b0c...`) y 9.959 de validación (SHA-256 `0c7a59c5...`), estratificado por fuente con semilla 1337 y eval_size 1024, evaluado cada 1000 steps con checkpoints cada 500. El entrenamiento corre en una H200 con ~6 s/step tras el warmup, ETA aproximada de 20 h por época y 60 h totales. La pérdida es token-weighted con grad-accum exacto. El flujo completo (ver scripts) incluye generación de packs NVFP4-Basalt para NVIDIA Blackwell con PLE-Q8_0, repack no calibrado de expertos, DFlash2 y verificación por SHA-256 tanto del base como del pack.

## Capacidades

- Generación de texto, razonamiento y matemáticas (heredadas del base Qwen4-35B-A3B).
- Generación y análisis de código; la especialización declarada es ciberseguridad (tareas de seguridad ofensiva/defensiva según el dataset v3).
- Capacidad multimodal: el pack NVFP4-Basalt incluye vision tower, según la model card de `nokeepai/Qwen4-35B-A3B-Unbound-Basalt`.
- Soporte de razonamiento largo thanks to la ventana de ~1 M tokens en el setup Basalt reportado.
- Tool calling / function calling: no confirmado explícitamente para este ajuste; disponible en el base según la familia Qwen4.
- Capacidades de agente multi-paso: heredadas del base, no verificadas específicamente en este ajuste.
- Idiomas: no disponible (el modelo base Qwen4 soporta varios idiomas, pero no se documenta para este ajuste).
- DFlash2 y MTP (multi-token prediction) en los packs Basalt de `nokeepai`, no confirmados en el ajuste.

## Casos de uso

- Análisis de vulnerabilidades y triaje de hallazgos de SAST/DAST: el ajuste se ha entrenado sobre un dataset específicamente de ciberseguridad, por lo que se espera mayor precisión en clasificación de CVEs, redacción de descripciones de impacto y priorización de parches que el base sin ajustar.
- Asistente de respuesta a incidentes: con ventana de hasta 1 M tokens en el formato Basalt, puede ingerir logs de sistema extensos, alertas de SIEM y trazas de red en una sola sesión para correlacionar eventos y proponer hipótesis de intrusión.
- Generación y revisión de reglas de detección (Sigma, YARA, Snort/Suricata): el modelo puede redactar reglas a partir de una descripción de amenaza y revisar falsos positivos, aprovechando la especialización en dominio.
- Automatización de pentesting asistido: integrado como agente con tool calling (si el base lo mantiene tras el ajuste), puede planificar reconocimiento, ejecutar herramientas mediante llamadas a funciones y redactar informes finales.
- Formación y evaluación en ciberseguridad: generación de preguntas tipo MCQ y casos de estudio CVSS (el propio autor usa `local_eval_seknowledge.py` para evaluar con preguntas MCQ/CVSS).
- Clasificación y enriquecimiento de indicadores de compromiso (IOCs): procesar batches de IPs, hashes y dominios para asignar TTPs de MITRE ATT&CK.
- Copiloto de análisis de malware en texto plano: desensamblado comentado, extracción de cadenas, inferencia de comportamiento a partir de reportes, siempre con el modelo expuesto vía Basalt local para no exfiltrar muestras.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

El autor menciona una evaluación local de 120 preguntas SecKnowledge con `OBSERVED_VALID_SAMPLE_DIFF` (MCQ 0.87 frente a 0.89 del pack antiguo, exact text 0/120) sobre el pack base, no sobre el ajuste entrenado. No hay cifras de MMLU, HumanEval, GSM8K ni de benchmarks específicos de ciberseguridad para este modelo.

## Requisitos de hardware

- VRAM estimada: en BF16, ~70 GB para 35 B parámetros totales más overhead de KV cache; en NVFP4/Basalt, ~18-20 GB para pesos y activaciones según el reparto de expertos (pack de 41,56 GiB verificado por SHA en los scripts del autor, probablemente incluyendo overhead y tokenizer).
- GPU recomendadas: H200 (usada por el autor para entrenamiento), Blackwell (NVFP4 packs Basalt), A100/H100 para BF16.
- Consumer GPU: el formato NVFP4 permite teóricamente caber en RTX 5090/5080 con 32/16 GB, aunque no hay medidas oficiales; en BF16 no cabe en consumer.
- Despliegue: Basalt-Ada v0.9.0-ada.2 (configuración `--kv nvfp4 --gpu-mode split --vision dynamic --ple-io ram`), con soporte de distribución en 2 GPUs (gpu 0,1). vLLM, llama.cpp, Ollama y TGI: no confirmados en la documentación de este ajuste.
- Latencia/throughput: no disponible; el entrenamiento reporta ~6 s/step en H200 con secuencia 32.768.

## Comparativa con modelos similares

| Modelo | Parámetros (totales/activos) | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| `peter220569/Qwen4-35B-A3B-CyberSec-Nokeepai` | 35 B / 3 B | ~1 M (Basalt) | Apache-2.0 | Entrenamiento en curso, sin pesos publicados |
| `nokeepai/Qwen4-35B-A3B-Unbound` | 35 B / 3 B | no disponible | Apache-2.0 | Disponible en BF16 |
| `Qwen/Qwen4-35B-A3B` | 35 B / 3 B | no disponible | Apache-2.0 | Disponible, official release |
| `nokeepai/Qwen4-35B-A3B-Unbound-Basalt` | 35 B / 3 B | ~1 M (Basalt) | Apache-2.0 | Disponible en NVFP4 |
| `oathbreaker-AI/qwen4-35b-a3b-abliterated` | 35 B / 3 B | no disponible | Apache-2.0 | Disponible (github) |

El ajuste CyberSec se diferencia del resto por la especialización declarada en ciberseguridad y por el dataset SFT de 190k filas; su rendimiento relativo frente a estos modelos en benchmarks no está publicado.

## Limitaciones y advertencias

- Modelo en entrenamiento: no hay checkpoints publicados el 30/12/2026; el README declara "training in progress" y artefactos "to come" por época. No es utilizable en producción actualmente.
- Sesgos y seguridad: al derivar de un modelo "Unbound" sin censura y ajustarse en ciberseguridad, el modelo puede generar contenido ofensivo y no dispone de mitigaciones de alineamiento de fábrica; requerirá salvaguardas externas en aplicaciones.
- Riesgo de alucinación: como todo LLM, especialmente en preguntas técnicas de seguridad con números de CVE, versiones concretas o exploits, no debe confiarse sin verificación.
- Migración de linaje: la versión anterior (`peter220569/Qwen4-35B-A3B-CyberSec`) se declara "forbidden lineage" en el README; frascos y resultados de esa versión no son comparables.
- Diferencia de packs: el pack local fue reemplazado por uno convertido remotamente con distinto payload de expertos; la paridad con el pack antiguo se marca como `OBSERVED_VALID_SAMPLE_DIFF` y no se debe afirmar equivalencia.
- Licencia Apache-2.0 permite uso comercial, pero el autor no documenta la composición del dataset v3 en detalle (fuentes, permisos de datos), lo que supone un riesgo de compliance para producción.
- Sin documentación de idiomas ni de soporte de cuantizaciones GGUF/Ollama; los artefactos NVFP4 requieren hardware Blackwell.
- Ids de HF: 0 descargas y 0 likes, sin pipeline declarada — no hay evidencia de adopción comunitaria ni de validación independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/peter220569/Qwen4-35B-A3B-CyberSec-Nokeepai
- Dataset: https://huggingface.co/datasets/peter220569/cybersec_V3
- Modelo base: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Base oficial Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Pack Basalt del base: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-Basalt
- Repo LoRA del base: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-LoRA
- Blog AMD sobre ejecución en Ryzen AI Max: https://www.amd.com/en/blogs/2026/run-qwen4-35b-a3b-on-amd-ryzen-ai-max-agentic-and-pcs-radeon-gpus.html
- Abliterated derivado: https://github.com/Oathbreaker-AI/qwen4-35b-a3b-abliterated
