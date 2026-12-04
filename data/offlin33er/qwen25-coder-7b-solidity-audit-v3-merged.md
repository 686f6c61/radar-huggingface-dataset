# Offlin33er/qwen25-coder-7b-solidity-audit-v3-merged

## Resumen

Qwen2.5-Coder-7B Solidit Audit V3 (merged) es un ajuste fino supervisado del modelo Qwen/Qwen2.5-Coder-7B-Instruct, publicado por el usuario Offlin33er, especializado en la auditoría de seguridad de contratos inteligentes escritos en Solidity. El modelo recibe un fragmento de código Solidity y devuelve un informe estructurado de auditoría en el que la hallazgo principal se clasifica en una de ocho categorías canónicas: reentrancy, error aritmético, fallo de control de acceso, error de validación de entrada, frontrunning/MEV, denegación de servicio, violación de lógica de negocio o "limpio" (sin vulnerabilidad).

Se trata de un merge de pesos completos en bf16 del adaptador QLoRA V3 (entrenado con TRL y PEFT) sobre el modelo base, empaquetado en un único shard safetensors de 15,2 GB con 7.615.616.512 parámetros. La motivación declarada del repositorio es facilitar el despliegue directo en Hugging Face Inference Endpoints o en servidores TGI/vLLM, sin necesidad de cargar adaptadores PEFT por separado.

El modelo es relevante para equipos que quieran incorporar una primera pasada automatizada de detección de vulnerabilidades en pipelines de revisión de contratos, con la advertencia explícita de que no sustituye a una auditoría profesional. Su licencia Apache 2.0 y su tamaño de 7,6B lo hacen desplegable en una única GPU de 24 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), ajuste fino SFT con QLoRA y posterior merge |
| Parametros totales | 7.615.616.512 (7,6B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-Coder-7B-Instruct, no confirmada en la ficha) |
| Tipos de cuantizacion | Pesos publicados en bf16; no se documentan cuantizaciones GGUF/AWQ/GPTQ en el repositorio |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (un unico shard, 15,2 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-Coder-7B-Instruct, un transformer decoder-only de 7,6B parámetros, y se ajusta mediante QLoRA con rango 32 aplicado a todas las proyecciones de atención y MLP. El entrenamiento consistió en 1 época (139 pasos) sobre el dataset Offlin33er/solidity-audit-instruct-v3, compuesto por 2.224 filas con una taxonomía canónica de 8 clases y con separación de splits preservada respecto a las versiones V1 y V2. Se usó una tasa de aprendizaje de 2e-4 con schedule coseno, y tras el entrenamiento el adaptador se fusionó con los pesos base en bf16. El seguimiento del entrenamiento está disponible en un dashboard de trackio.

La innovación principal no es arquitectónica sino de formato de tarea: el modelo se entrena para emitir informes de auditoría estructurados con análisis de funcionalidad, descripción del hallazgo y recomendación de remediación, forzando la clasificación en una única categoría canónica. El prompt de sistema (SYSTEM_PROMPT_V3) se entrenó literalmente y debe usarse tal cual, según indica el autor. No se documentan técnicas como decodificación especulativa ni atención lineal; la evaluación se realizó con decodificación greedy, semilla 42 y 512 tokens nuevos como máximo.

## Capacidades

- Análisis de seguridad de código Solidity: identifica vulnerabilidades y las clasifica en 8 categorías canónicas.
- Generación de informes de auditoría estructurados: análisis de funcionalidad, descripción del hallazgo y recomendación de remediación.
- Detección de contratos limpios: la categoría "Clean (No Vulnerability)" permite filtrar falsos positivos.
- Conversacional multi-turno: formato chat con plantilla de chat de Qwen (apply_chat_template).
- Razonamiento sobre código: hereda las capacidades de generación y comprensión de código del modelo base Qwen2.5-Coder-7B-Instruct.
- Soporte de tool calling y function calling: no documentado específicamente para este ajuste; disponible potencialmente por herencia del modelo base, sin verificación en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no documentadas para este ajuste.
- Capacidades multilingües: no documentadas; el entrenamiento se centra en Solidity e informes en inglés presumiblemente, aunque el idioma de salida no se especifica.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Revisión automatizada previa a auditoría: integrar el modelo en un pipeline que reciba los contratos de un repositorio y genere un primer informe de hallazgos candidatos, que luego un auditor humano revisa y prioriza. Es adecuado por su precisión de detección medida de 0,986 y su formato de salida estructurado.
- Puerta de calidad en CI/CD: ejecutar el modelo sobre cada pull request que modifique contratos Solidity y bloquear el merge si se detecta una categoría de vulnerabilidad de alta severidad, usando la clasificación canónica para enrutar las alertas.
- Triaje de reportes de bug bounty: clasificar automáticamente los envíos de investigadores en las 8 categorías canónicas para asignarlos al revisor especializado correspondiente, reduciendo el tiempo de triaje manual.
- Formación y concienciación de desarrolladores: generar explicaciones de vulnerabilidades y recomendaciones de remediación sobre ejemplos de código, útiles en materiales docentes o revisiones internas de equipos.
- Monitorización de contratos desplegados: analizar el código verificado de contratos de terceros antes de interactuar con ellos o de integrarlos en un protocolo, como filtro de riesgo adicional.
- Servicio de auditoría como API: desplegar el modelo en un Inference Endpoint con una GPU L4 y exponer una API compatible con OpenAI para que herramientas internas de análisis estático envíen fragmentos de código y reciban informes estructurados.
- Enriquecimiento de datasets de seguridad: usar las salidas del modelo como etiquetado preliminar de grandes corpus de contratos, con revisión humana posterior, para construir datasets de entrenamiento o evaluación.

## Benchmarks y rendimiento

Evaluación medida sobre n=100 estratificado held-out, decodificación greedy, semilla 42, según la model card:

| Métrica | V3 (este modelo) | V2 | V1 |
|---|---|---|---|
| Precisión de detección | 0,986 | 0,986 | 1,00 |
| Recall de detección | 0,986 | 0,971 | 1,00 |
| Tasa de falsos positivos en contratos limpios | 0,033 | 0,033 | 0,00 |
| Coincidencia exacta de tipo de hallazgo (canónica) | 0,449 | 0,485 | 0,30 (lenient) |

El autor advierte que el resultado perfecto de V1 era un artefacto del dataset y que la diferencia de coincidencia de tipo entre V2 y V3 está dentro del ruido de muestreo con n≈70. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 15,2 GB solo para pesos, más overhead de activaciones y KV cache; se recomienda una GPU de 24 GB.
- GPU recomendadas: 1× Nvidia L4 (24 GB) para Inference Endpoint, según el autor; una T4 (16 GB) no admite bf16.
- Cabe en GPU de consumo: sí, en GPUs con 24 GB o más (por ejemplo RTX 3090, RTX 4090) en bf16; en GPUs de 16 GB requeriría cuantización, no documentada en el repositorio.
- Opciones de despliegue: Hugging Face Inference Endpoints, TGI (text-generation-inference, etiqueta presente en el repositorio), vLLM, transformers local con device_map="auto".
- Latencia y throughput estimados: no disponibles.
- Configuración de inferencia evaluada: decodificación greedy, 512 tokens nuevos como máximo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-Coder-7B Solidit Audit V3 (merged) | 7,6B | no disponible | Auditoría Solidity (8 clases) | Apache 2.0 | Hugging Face, 567 descargas |
| Qwen/Qwen2.5-Coder-7B-Instruct (base) | 7,6B | no disponible en esta ficha | Generación de código general | Apache 2.0 | Hugging Face |
| Qwen2.5-Coder-7B Solidit Audit V3 (adaptador PEFT) | 7,6B + adaptador | no disponible | Auditoría Solidity | Apache 2.0 | Hugging Face (para usuarios PEFT) |
| Qwen2.5-Coder-7B Solidit Audit V2 | 7,6B | no disponible | Auditoría Solidity | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks de modelos de auditoría de Solidity comparables en la información proporcionada.

## Limitaciones y advertencias

- Entrenado sobre aproximadamente 2.500 fragmentos auditados de Solodit, con cerca de 290 tipos de etiqueta únicos en la taxonomía de origen; la cobertura de patrones es limitada.
- Alrededor de la mitad de los hallazgos detectados reciben una etiqueta canónica adyacente en lugar de la exacta (44,9% de coincidencia exacta); el autor atribuye los errores residuales a ambigüedad en las etiquetas de referencia.
- No sustituye a una auditoría profesional: los hallazgos son candidatos para revisión humana.
- Riesgo de alucinación inherente a los modelos generativos; las recomendaciones de remediación deben validarse.
- Sesgos conocidos: no documentados.
- Limitaciones de idioma: no documentadas; el idioma de salida no se especifica.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se debe conservar el aviso de licencia y atribución.
- El prompt de sistema SYSTEM_PROMPT_V3 debe usarse literalmente tal como se entrenó; desviarse de él puede degradar el formato de salida.
- Herramienta de seguridad defensiva: solo debe auditar contratos para los que se tenga autorización.
- La model card incluye un banner promocional de Oxford Digital con enlaces a datasets de pago; conviene tratarlo como contenido comercial ajeno al modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Offlin33er/qwen25-coder-7b-solidity-audit-v3-merged
- Adaptador V3 (PEFT): https://huggingface.co/Offlin33er/qwen25-coder-7b-solidity-audit-v3
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/Offlin33er/solidity-audit-instruct-v3
- Resultados de evaluación (V3): https://huggingface.co/Offlin33er/qwen25-coder-7b-solidity-audit-v3/blob/main/eval_results.json
- Demo (Space): https://huggingface.co/spaces/Offlin33er/solidity-audit-scanner
- Dashboard de entrenamiento (trackio): https://huggingface.co/spaces/Offlin33er/solidity-audit-sft-qwen25-coder-trackio
- Datasets del autor (Oxford Digital): https://oxforddigitals.com/datasets
- Dataset en DataBazaar: https://databazaar.io/datasets/b6a088c8-fb9d-488e-a240-fa8215fd431b
