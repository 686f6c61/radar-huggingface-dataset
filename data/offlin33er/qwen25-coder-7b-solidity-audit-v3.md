# Offlin33er/qwen25-coder-7b-solidity-audit-v3

## Resumen

El modelo `Offlin33er/qwen25-coder-7b-solidity-audit-v3` es un adaptador LoRA (QLoRA) sobre el modelo base `Qwen/Qwen2.5-Coder-7B-Instruct`, desarrollado por el usuario Offlin33er. Su propósito es especializar un modelo de código generalista en la detección de vulnerabilidades en contratos inteligentes escritos en Solidity, una tarea crítica en el ecosistema de finanzas descentralizadas (DeFi) donde los fallos de seguridad pueden provocar pérdidas económicas directas.

Se trata de la tercera iteración de una familia de adaptadores (V1, V2, V3) entrenados con instrucciones de auditoría derivadas de etiquetas de múltiples firmas de auditoría. La innovación de V3 reside en un proceso de verificación de tercer nivel que redujo las filas con etiquetas de reserva (fallback) de 406 a 52 sobre un total de 2.472, mejorando la calidad del dataset de entrenamiento. El adaptador mantiene la misma receta QLoRA que V2 (r=32, cuantización NF4, 1 época, 139 pasos).

El modelo es relevante porque demuestra un enfoque práctico de ajuste fino eficiente (el adaptador ocupa solo 0,2 GB) sobre un modelo de 7B parámetros, con métricas de detección reportadas (F1 de 0,986) y una auditoría honesta de fuga de datos (leakage) en su evaluación. Está pensado como herramienta de seguridad defensiva, no como sustituto de una auditoría profesional.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-Coder) con adaptador LoRA (PEFT) |
| Parámetros totales | 7B (modelo base) + adaptador LoRA de bajo rango (r=32) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (heredada del modelo base Qwen2.5-Coder-7B-Instruct) |
| Tipos de cuantización | Entrenamiento en NF4 (QLoRA); cuantizaciones de inferencia no especificadas |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-Coder-7B-Instruct, un transformer decoder-only de 7B parámetros. El ajuste fino se realizó mediante QLoRA con rango r=32 y cuantización NF4, durante 1 época equivalente a 139 pasos de entrenamiento, usando la librería TRL (SFT). El dataset de entrenamiento es `Offlin33er/solidity-audit-instruct-v3`, que parte de la versión V2 y aplica una pasada de verificación de tercer nivel que reclasifica las filas residuales de reserva (de 406 a 52 de 2.472).

La taxonomía de etiquetas se estandarizó a 8 clases canónicas a partir de etiquetas originales de múltiples firmas de auditoría. El autor documenta explícitamente que la reducción de ruido en las etiquetas de reserva no mejoró la coincidencia de tipo de hallazgo (0,449 en V3 frente a 0,485 en V2, diferencia de 3 filas dentro del ruido de muestreo), pero sí mejoró la detección (recall de 0,971 a 0,986). El prompt de sistema debe ser el de la taxonomía V3 del dataset card, ya que el modelo fue entrenado con él de forma literal.

## Capacidades

- Detección de vulnerabilidades en contratos inteligentes Solidity (reentrancy, manipulación de allowance, errores aritméticos, entre otras clases canónicas).
- Clasificación del tipo de hallazgo dentro de una taxonomía de 8 clases canónicas.
- Generación de texto conversacional orientada a tareas de auditoría (pipeline text-generation, conversacional).
- Razonamiento sobre código fuente de contratos inteligentes.
- Capacidad de código generalista heredada del modelo base Qwen2.5-Coder-7B-Instruct.
- Soporte de tool calling y agentes: no documentado específicamente para el adaptador (heredado potencialmente del base, no confirmado).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Revisión automatizada de contratos antes de despliegue: el modelo analiza el código Solidity pegado y devuelve hallazgos clasificados según la taxonomía V3, útil como primera pasada en un pipeline de CI/CD de seguridad.
- Triaje de auditorías: prioriza qué contratos o fragmentos requieren revisión manual de un auditor humano, reduciendo el tiempo de análisis inicial.
- Herramienta educativa para desarrolladores Solidity: explica patrones de vulnerabilidad detectados en fragmentos de código, apoyándose en la capacidad conversacional del modelo base.
- Integración en el proyecto Solidity Audit Scanner: el adaptador es parte de un Space de Hugging Face que expone la funcionalidad de escaneo de contratos.
- Detección de regresiones de seguridad en revisiones de código: comparar hallazgos entre versiones de un contrato para identificar vulnerabilidades introducidas en cambios.
- Análisis de contratos de terceros autorizados: revisión defensiva de código que el usuario tiene permiso explícito de auditar, como paso previo a una auditoría profesional formal.
- Generación de informes estructurados de hallazgos: el modelo produce salidas con tipo de vulnerabilidad que pueden parsearse para alimentar sistemas de gestión de incidencias.

## Benchmarks y rendimiento

Evaluación sobre 100 filas estratificadas de código retenido (greedy, seed 42):

| Métrica | V1 | V2 | V3 |
|---|---|---|---|
| Precisión de detección | 1,00 | 0,986 | 0,986 |
| Recall de detección | 1,00 | 0,971 | 0,986 |
| F1 de detección | 1,00 | 0,978 | 0,986 |
| Tasa de falsos positivos en código limpio | 0,00 | 0,033 | 0,033 |
| Coincidencia de tipo de hallazgo | 0,30 (laxa) | 0,485 (exacta canónica) | 0,449 (exacta canónica) |

Comprobación de fuga de datos (self-audit, 2026-11-26), solo 61 filas no vistas:

| Métrica (V3) | 100 filas | 61 filas no vistas | Baseline trivial |
|---|---|---|---|
| F1 de detección | 0,986 | 0,990 | 0,90 (siempre "vulnerable") |
| Coincidencia exacta de tipo | 0,449 | 0,471 (24/51) | 0,31 (clase mayoritaria) |

El autor advierte que la comparación de V1 no es directa (usaba coincidencia laxa sobre texto libre). La diferencia entre V2 y V3 en tipo de hallazgo no es estadísticamente decisiva con n=100.

## Requisitos de hardware

- El adaptador LoRA ocupa solo 0,2 GB; requiere cargar el modelo base Qwen2.5-Coder-7B-Instruct completo (aproximadamente 15 GB en FP16, unos 4-5 GB en cuantización de 4 bits).
- GPU recomendadas: A100 o H100 para inferencia en FP16 con alto throughput; RTX 4090 (24 GB) para FP16 o cuantización; RTX 3090/4080 para cuantización de 4-8 bits.
- Cabe en GPU de consumo: sí, mediante cuantización (por ejemplo, GGUF Q4) en GPUs con 8 GB o más de VRAM.
- Opciones de despliegue: vLLM, llama.cpp, Ollama, TGI, o carga directa con PEFT + Transformers (el adaptador requiere fusionarse o cargarse sobre el base).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen25-coder-7b-solidity-audit-v3 | 7B + LoRA r=32 | no disponible | Auditoría Solidity | apache-2.0 | Hugging Face (108 descargas) |
| Qwen2.5-Coder-7B-Instruct (base) | 7B | no disponible | Código generalista | apache-2.0 | Hugging Face |
| Modelos de auditoría Solidity especializados | no disponible | no disponible | Auditoría | no disponible | no disponible |

No se dispone de datos comparativos con otros adaptadores de auditoría Solidity en la información proporcionada.

## Limitaciones y advertencias

- No es sustituto de una auditoría profesional de seguridad; el propio autor lo indica explícitamente.
- Herramienta de seguridad defensiva: solo debe analizar contratos que el usuario esté autorizado a revisar.
- Tasa de falsos positivos del 3,3% en código limpio (un falso positivo persistente en un constructor de token-fee).
- Coincidencia exacta de tipo de hallazgo de solo 0,449; existen errores por ambigüedad semántica en las etiquetas de referencia (por ejemplo, clasificar una manipulación de allowance como "Arithmetic Error" cuando la firma la etiquetó como reentrancy).
- Fuga de datos parcial en la evaluación: 39 de 100 filas comparten código con el entrenamiento (duplicados exactos o ≥50% de similitud), aunque el autor reporta métricas sobre las 61 filas no vistas.
- El prompt de sistema debe ser el de la taxonomía V3 del dataset card; usar otro prompt puede degradar el rendimiento.
- Idiomas soportados no documentados; el modelo está orientado a código y probablemente responde mejor en inglés técnico.
- Sesgos conocidos: no documentados explícitamente.
- La ficha incluye un banner promocional de Oxford Digital (datasets de pago) que no forma parte del modelo técnico; conviene tratarlo como contenido comercial ajeno a la evaluación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Offlin33er/qwen25-coder-7b-solidity-audit-v3
- Dataset V3: https://huggingface.co/datasets/Offlin33er/solidity-audit-instruct-v3
- Dataset V2: https://huggingface.co/datasets/Offlin33er/solidity-audit-instruct-v2
- Dataset V1: https://huggingface.co/datasets/Offlin33er/solidity-audit-instruct
- Space Solidity Audit Scanner: https://huggingface.co/spaces/Offlin33er/solidity-audit-scanner
- Dashboard de entrenamiento (trackio): https://huggingface.co/spaces/Offlin33er/solidity-audit-sft-qwen25-coder-trackio
- Resultados de evaluación: https://huggingface.co/Offlin33er/qwen25-coder-7b-solidity-audit-v3/blob/main/eval_results.json
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct
- Oxford Digital datasets (banner comercial): https://oxforddigitals.com/datasets
- DataBazaar (banner comercial): https://databazaar.io/datasets/b6a088c8-fb9d-488e-a240-fa8215fd431b
