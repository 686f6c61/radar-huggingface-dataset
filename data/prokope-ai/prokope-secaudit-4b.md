# ProKope-AI/ProKope-SecAudit-4B

## Resumen

ProKope-SecAudit-4B es un modelo de lenguaje especializado en auditoría de seguridad de código, desarrollado por ProKope-AI. Se trata de un fine-tuning de Qwen/Qwen3-4B-Instruct-2507 orientado a la detección de vulnerabilidades, clasificación CWE (Common Weakness Enumeration), análisis estático y remediación automatizada, con salida en JSON estructurado.

El modelo resuelve un problema concreto: integrar capacidades de revisión de seguridad dentro de pipelines de desarrollo sin depender exclusivamente de herramientas SAST tradicionales basadas en reglas. Al estar construido sobre un modelo conversacional de 4.000 millones de parámetros, permite interactuar en lenguaje natural con el código auditado y devolver resultados parseables por máquina.

Su relevancia radica en la combinación de tamaño reducido (desplegable en GPU de consumo), licencia Apache 2.0 y un enfoque específico en seguridad de aplicaciones, un nicho poco cubierto por modelos generalistas. El acceso al repositorio está restringido (gated) en Hugging Face y requiere aceptar las condiciones de uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3) |
| Parametros totales | 4.022.468.096 (aproximadamente 4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no documentadas) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3-4B-Instruct-2507, un transformer decoder-only con atención completa y mecanismos de razonamiento conversacional propios de la familia Qwen3. El fine-tuning se realizó sobre el checkpoint instruct de 2507, lo que aporta capacidades base de instrucción, tool calling y generación estructurada.

Los datasets de ajuste identificados en los metadatos son `hitoshura25/cvefixes`, `ismailtasdelen/SecureCodePairs` y `colin/PrimeVul`, todos ellos corpus orientados a pares código vulnerable / código corregido y a clasificación de debilidades CWE. No se han publicado detalles sobre número de tokens de entrenamiento, composición exacta del dataset, uso de RLHF/DPO ni hiperparámetros de ajuste. La salida estructurada en JSON sugiere un entrenamiento orientado a formato, aunque no se especifica la técnica empleada.

## Capacidades

- Detección de vulnerabilidades en código fuente y clasificación según CWE.
- Análisis estático asistido por lenguaje natural sobre fragmentos de código.
- Remediación automatizada: propuesta de parches y código corregido.
- Generación de salida en JSON estructurado, apta para consumo programático.
- Modo conversacional multi-turno para refinar hallazgos o preguntar sobre un fragmento.
- Capacidades heredadas de Qwen3-4B-Instruct-2507: generación de texto, razonamiento, código y matemáticas básicas.
- Soporte de tool calling / function calling (heredado del modelo base).
- Capacidades de agente y razonamiento multi-paso (heredadas del modelo base).
- Capacidad multilingüe limitada al inglés según los metadatos del Hub.

## Casos de uso

- Revisión de pull requests en CI/CD: el modelo se invoca sobre el diff de cada PR y devuelve un JSON con hallazgos CWE, severidad y parche sugerido, integrándose como paso de gate antes del merge.
- Auditoría de código legacy: análisis por lotes de repositorios antiguos para inventariar debilidades conocidas (inyección SQL, XSS, deserialización insegura) y priorizar remediaciones.
- Asistente de desarrollo en IDE: integrado vía endpoint compatible con TGI, responde consultas del desarrollador sobre seguridad de un fragmento concreto y propone alternativas seguras.
- Generación de informes de cumplimiento: a partir de los JSON de hallazgos se construyen informes mapeados a CWE para auditorías internas o revisiones de proveedores.
- Formación y concienciación: el modo conversacional permite explicar por qué un fragmento es vulnerable y cómo se explota, útil en programas de secure coding.
- Triage de alertas SAST: el modelo actúa como segunda opinión sobre alertas generadas por herramientas clásicas, reduciendo falsos positivos mediante razonamiento contextual.
- Remediación asistida en pipelines de parcheo: dado un hallazgo, el modelo genera el parche y un test de regresión que valida la corrección.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio incluye la etiqueta `eval-results`, pero no se han detallado métricas concretas (por ejemplo, precisión de detección CWE, F1 en PrimeVul o tasas de falsos positivos) en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 8-9 GB para pesos, más overhead de KV cache (el repositorio ocupa 8,1 GB).
- VRAM estimada en cuantización 8 bits: aproximadamente 4-5 GB; en 4 bits: aproximadamente 2,5-3 GB (estimaciones genéricas para un modelo de 4B; no confirmadas por el autor).
- GPU recomendadas para producción: A100 40GB, H100, L40S o A10G para servir con concurrencia.
- GPU de consumo: cabe en RTX 4090, RTX 3090, RTX 4080 y, con cuantización 4 bits, en GPUs de 8 GB como RTX 3070 o RTX 4060.
- Opciones de despliegue: transformers, Text Generation Inference (TGI, etiqueta `text-generation-inference` en el Hub), endpoints compatibles; llama.cpp/Ollama no están documentados oficialmente pero serían viables si se generan cuantizaciones GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ProKope-SecAudit-4B | 4B | no disponible | Auditoría de seguridad de código, CWE, remediación | Apache 2.0 | Gated en HF |
| Qwen3-4B-Instruct-2507 (base) | 4B | no disponible | Propósito general, instruct | Apache 2.0 | Público en HF |
| Modelos generalistas de 7-8B (p. ej. Llama 3.1 8B Instruct) | 8B | 128K (Llama 3.1) | Propósito general | Llama Community License | Público en HF |
| Herramientas SAST clásicas (Semgrep, CodeQL) | no aplica | no aplica | Análisis estático basado en reglas | Variable (open source / comercial) | Público |

La comparativa con modelos específicos de seguridad de código de tamaño similar no está disponible en la información proporcionada. Frente a su modelo base, ProKope-SecAudit-4B añade especialización en CWE y salida JSON; frente a SAST clásico, aporta razonamiento en lenguaje natural y remediación, a costa de menor determinismo y mayor coste computacional.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al entrenarse sobre datasets de CVEs y pares seguros/inseguros, puede sobrerrepresentar patrones frecuentes en esos corpus y pasar por alto vulnerabilidades menos comunes.
- Riesgo de alucinación: como todo LLM, puede inventar CWEs, referencias CVE o parches que no compilan; los hallazgos deben validarse con tests y revisión humana.
- Limitaciones de contexto e idioma: solo inglés según metadatos; la longitud de contexto no está documentada, lo que dificulta planificar análisis de ficheros grandes.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el acceso al repositorio es gated y requiere aceptar condiciones adicionales en Hugging Face que deben revisarse antes de desplegar en producción.
- Caveats para producción: no se han publicado benchmarks ni evaluaciones independientes; el número de descargas (4) y likes (0) indica un modelo muy reciente y poco validado por la comunidad. No se documentan cuantizaciones oficiales ni recetas de despliegue.
- El modelo está entrenado para seguridad de código; usarlo como asistente general puede dar resultados inferiores a su base Qwen3-4B.

## Enlaces

- Hugging Face: https://huggingface.co/ProKope-AI/ProKope-SecAudit-4B
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Dataset CVEfixes: https://huggingface.co/datasets/hitoshura25/cvefixes
- Dataset SecureCodePairs: https://huggingface.co/datasets/ismailtasdelen/SecureCodePairs
- Dataset PrimeVul: https://huggingface.co/datasets/colin/PrimeVul
