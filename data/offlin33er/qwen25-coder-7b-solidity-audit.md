# Offlin33er/qwen25-coder-7b-solidity-audit

## Resumen

El modelo `Offlin33er/qwen25-coder-7b-solidity-audit` es un adaptador LoRA (QLoRA) sobre el modelo base `Qwen/Qwen2.5-Coder-7B-Instruct`, desarrollado por el usuario Offlin33er en el marco del proyecto "Solidity Audit Scanner". Su propósito es generar informes estructurados de auditoría de seguridad para contratos inteligentes escritos en Solidity: dada una porción de código, el adaptador emite un bloque `## Finding: <tipo>` con análisis de funcionalidad, descripción del problema y recomendación, o bien un veredicto explícito de que no se ha identificado vulnerabilidad.

El adaptador se entrena mediante SFT (supervised fine-tuning) con QLoRA de rango 32 sobre todas las proyecciones de atención y MLP, utilizando un conjunto de 2.224 ejemplos de entrenamiento y 248 de validación construidos a partir de código auditado en Solodit. El resultado es un modelo especializado en una tarea vertical —detección de vulnerabilidades en Solidity— que hereda del modelo base Qwen2.5-Coder-7B-Instruct su ventana de contexto, sus capacidades de generación de código y su soporte de chat multi-turno.

Es relevante ahora porque aborda una necesidad concreta en el ecosistema de seguridad blockchain: la revisión automatizada de contratos antes de su despliegue. No obstante, el propio autor advierte que las métricas de detección perfectas son en gran medida un artefacto del conjunto de evaluación y que el modelo no sustituye una auditoría profesional. Existen versiones posteriores (V2 y V3) que corrigen parte de las limitaciones de esta V1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA/QLoRA |
| Parametros totales | 7B (modelo base) + adaptador LoRA r=32, alpha=32 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens durante el entrenamiento (heredada del modelo base, mayor en inferencia) |
| Tipos de cuantizacion | QLoRA NF4 con doble cuantización y cómputo en bf16 para el entrenamiento; el adaptador se distribuye en safetensors |
| Idiomas soportados | No disponible (el modelo base soporta multilingüe, pero la ficha no lo especifica) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador se construye sobre Qwen2.5-Coder-7B-Instruct, un transformer decoder-only de 7.000 millones de parámetros. El fine-tuning emplea TRL `SFTTrainer` con QLoRA: cuantización NF4 de doble precisión, cómputo en bf16, rango LoRA 32, alpha 32, dropout 0,05 y adaptadores aplicados a todas las proyecciones de atención y MLP. El entrenamiento se ejecutó durante 2 épocas (278 pasos, batch efectivo 16, longitud de secuencia 2.048) con optimizador paged AdamW de 8 bits, tasa de aprendizaje 2e-4, scheduler coseno y 10 pasos de warmup, en una única GPU Nvidia A10G de 24 GB durante aproximadamente 2 horas y 16 minutos.

Los datos proceden del conjunto `Offlin33er/solidity-audit-instruct`, con 2.224 ejemplos de entrenamiento y 248 de validación, construidos a partir de código auditado en Solodit. La pérdida de entrenamiento descendió de 1,21 en el paso 5 a aproximadamente 0,52 al final del ciclo coseno, con una precisión de token que pasó de 0,71 a 0,86. No se menciona uso de RLHF ni DPO; el proceso es exclusivamente SFT supervisado.

## Capacidades

- Generación de informes estructurados de auditoría de seguridad en Solidity con el formato `## Finding: <tipo>`, incluyendo análisis de funcionalidad, descripción y recomendación.
- Detección binaria de vulnerabilidades: distingue código vulnerable de código limpio y emite un veredicto explícito cuando no encuentra problemas.
- Clasificación de tipos de vulnerabilidad, aunque con granularidad limitada (coincidencia de tipo del 30% frente a la taxonomía de referencia).
- Análisis de código Solidity: comprensión de constructs propios del lenguaje (reentrancy, overflow aritmético, control de acceso, etc.).
- Conversación multi-turno gracias a la plantilla de chat del modelo base Qwen2.5-Coder-7B-Instruct.
- Herencia de las capacidades generales del modelo base: generación de código, razonamiento y matemáticas, aunque el adaptador está especializado y puede degradar el rendimiento en tareas generales.
- No se documenta soporte específico de tool calling, function calling ni modo thinking en la información disponible.

## Casos de uso

- Revisión previa al despliegue de contratos: el modelo analiza un contrato o fragmento y devuelve hallazgos candidatos que el equipo revisa antes de publicar en mainnet. Es adecuado por su formato de salida estructurado y su capacidad de distinguir código limpio de vulnerable.
- Triaje en pipelines de CI/CD: integrado como paso automatizado que marca contratos con posibles vulnerabilidades para revisión humana, reduciendo el volumen de código que llega a los auditores.
- Formación y concienciación en seguridad: el modelo genera explicaciones de por qué un patrón es peligroso y qué recomendación aplicar, útil en entornos educativos o de revisión interna.
- Auditoría de código heredado: análisis de contratos antiguos o de terceros para identificar constructs conocidos como problemáticos antes de integrarlos en un protocolo.
- Asistencia a auditores junior: como primera pasada que sugiere hallazgos y recomendaciones, que el auditor profesional valida y refina.
- Investigación sobre detección automática de vulnerabilidades: el adaptador y su conjunto de datos sirven como base para experimentos de fine-tuning y evaluación en seguridad de smart contracts.
- Documentación de hallazgos: generación de borradores de informes con descripción y recomendación que luego se incorporan a un informe de auditoría formal.

## Benchmarks y rendimiento

Evaluación medida sobre una muestra estratificada de n=100 del split de test retenido (70 filas vulnerables, 30 limpias, semilla 42, decodificación greedy, prompt de sistema exacto del entrenamiento, 512 tokens nuevos):

| Métrica | Resultado |
|---|---|
| Precisión de detección de vulnerabilidades | 1,00 (70/70 filas marcadas correctamente) |
| Recall de detección | 1,00 (ninguna fila vulnerable omitida) |
| Tasa de falsos positivos en código limpio | 0,00 (30/30 filas limpias correctamente descartadas) |
| Coincidencia de tipo de hallazgo vs taxonomía de referencia | 0,30 (21/70, coincidencia normalizada por subcadena/palabra clave) |

El autor advierte explícitamente que la puntuación perfecta de detección es en gran medida un artefacto del conjunto de datos: las filas vulnerables provienen de informes de auditoría reales donde los fragmentos presentan señales superficiales fuertes, y las filas limpias son código curado no vulnerable. Separar ambas es mucho más fácil que una auditoría real. La coincidencia de tipo del 30% refleja que el modelo detecta que el código es defectuoso pero etiqueta el fallo de forma más gruesa que la taxonomía de referencia (por ejemplo, "integer overflow" de referencia frente a "arithmetic error" predicho, o "reentrancy" frente a "frontrunning"). No se han publicado resultados en benchmarks públicos estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 7B en bf16 requiere aproximadamente 14-16 GB; en cuantización de 8 bits, unos 8-10 GB; en 4 bits, unos 5-6 GB. El adaptador LoRA añade una sobrecarga mínima (el repositorio ocupa 0,3 GB).
- GPU recomendadas: para bf16, una A100 de 40 GB, H100 o RTX 4090 de 24 GB. Para cuantización de 4-8 bits, una RTX 3090, RTX 4080 o similar con 12-24 GB.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090, RTX 4080 y GPUs con al menos 8 GB si se cuantiza a 4 bits.
- Opciones de despliegue: vLLM, llama.cpp, Ollama y TGI para el modelo base; el adaptador PEFT se puede fusionar con el base o cargar mediante `PeftModel.from_pretrained`. El script de uso documentado emplea `transformers` con `device_map="auto"`.
- Latencia y throughput estimados: no disponibles en la información proporcionada. El entrenamiento se completó en 2h16m en una A10G, pero no se documentan métricas de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Offlin33er/qwen25-coder-7b-solidity-audit (V1) | 7B + LoRA r=32 | 2.048 en entrenamiento | Auditoría Solidity | Apache 2.0 | Hugging Face (102 descargas) |
| Offlin33er/qwen25-coder-7b-solidity-audit-v2 | 7B + LoRA | No disponible | Auditoría Solidity, taxonomía de 8 clases, 48,5% de coincidencia de tipo | Apache 2.0 | Hugging Face |
| Offlin33er/qwen25-coder-7b-solidity-audit-v3 | 7B + LoRA | No disponible | Auditoría Solidity, resolución de fallback verificada, F1 de detección 0,986 | Apache 2.0 | Hugging Face |
| Qwen/Qwen2.5-Coder-7B-Instruct (base) | 7B | No disponible en esta ficha | Generación de código general | Apache 2.0 | Hugging Face |

La comparativa más directa es con las versiones V2 y V3 del mismo autor, que corrigen la taxonomía y mejoran la coincidencia de tipos. No se dispone de datos de benchmarks cruzados con otros modelos de auditoría de smart contracts en la información proporcionada.

## Limitaciones y advertencias

- Entrenado sobre aproximadamente 2.500 fragmentos auditados, con cobertura estrecha: cerca de 200 tipos de vulnerabilidad aparecen 6 veces o menos cada uno, lo que limita la generalización a tipos poco representados.
- La longitud de secuencia de 2.048 tokens trunca algunas descripciones más largas durante el entrenamiento.
- La evaluación se realizó sobre n=100 estratificado del split retenido, no sobre un benchmark público; no se reclama ninguna puntuación cruzada entre benchmarks.
- La puntuación perfecta de detección es en gran medida un artefacto del conjunto de datos y no debe interpretarse como "auditor listo para producción".
- La coincidencia de tipo de hallazgo es baja (30%), por lo que las etiquetas de vulnerabilidad pueden ser imprecisas o demasiado gruesas.
- Riesgo de alucinación: puede generar hallazgos plausibles pero incorrectos o descripciones que no se corresponden con el código analizado.
- No sustituye una auditoría profesional: los hallazgos son candidatos para revisión humana.
- Herramienta de seguridad defensiva: solo debe auditar contratos para los que se tenga autorización.
- La model card incluye un banner promocional de Oxford Digital con enlaces a datasets de pago; conviene tratarlo como contenido promocional ajeno a la ficha técnica del modelo.
- Licencia Apache 2.0: permite uso comercial, pero debe conservarse el aviso de licencia y atribución correspondiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Offlin33er/qwen25-coder-7b-solidity-audit
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/Offlin33er/solidity-audit-instruct
- Versión V2: https://huggingface.co/Offlin33er/qwen25-coder-7b-solidity-audit-v2
- Versión V3: https://huggingface.co/Offlin33er/qwen25-coder-7b-solidity-audit-v3
- Demo (Solidity Audit Scanner): https://huggingface.co/spaces/Offlin33er/solidity-audit-scanner
- Dashboard de entrenamiento (trackio): https://huggingface.co/spaces/Offlin33er/solidity-audit-sft-qwen25-coder-trackio
- Resultados de evaluación: https://huggingface.co/Offlin33er/qwen25-coder-7b-solidity-audit/blob/main/eval_results.json
- Banner promocional del autor (Oxford Digital): https://oxforddigitals.com/datasets
- Dataset en DataBazaar: https://databazaar.io/datasets/b6a088c8-fb9d-488e-a240-fa8215fd431b
