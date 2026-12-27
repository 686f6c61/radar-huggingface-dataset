# ProKope-AI/ProKope-SecAudit-4B

## Resumen
ProKope-SecAudit-4B es un modelo de generacion de texto de 4.022 millones de parametros orientado a auditoria de seguridad en codigo, desarrollado por ProKope-AI. Se obtiene mediante ajuste fino (finetune) del modelo base Qwen/Qwen3-4B-Instruct-2507 y esta especializado en deteccion de vulnerabilidades, clasificacion CWE, analisis estatico y propuesta de remediacion automatizada, con salidas estructuradas en JSON.

El modelo emplea la arquitectura Qwen3 en un transformer denso de aproximadamente 4 mil millones de parametros activos (no es MoE). Esta pensado para integrarse en pipelines de analisis de codigo y flujos DevSecOps donde se requiere identificar patrones vulnerables y generar parches de forma conversacional, con soporte de tool calling propio de la familia base.

Es relevante en este momento porque los modelos especializados en seguridad suelen ser de gran tamano y dificiles de desplegar, mientras que esta variante de 4B busca ofrecer capacidades de auditoria en hardware mas modesto. El acceso es restringido (gated) y la licencia es propietaria (`prokope-proprietary`, etiquetada como `other`), lo que condiciona su uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3, denso) |
| Parametros totales | 4.022.468.096 (~4,02 B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | `prokope-proprietary` (etiqueta Hub: `other`), acceso restringido (gated) |
| Formato de pesos | safetensors (repo de 8,1 GB, libreria transformers) |

## Arquitectura y entrenamiento
El modelo es un ajuste fino supervisado sobre Qwen/Qwen3-4B-Instruct-2507, un transformer denso de la familia Qwen3. Los metadatos del Hub indican `base_model:finetune:Qwen/Qwen3-4B-Instruct-2507`, por lo que hereda la arquitectura y el tokenizador del modelo base. La informacion disponible no detalla hiperparametros de ajuste, regimen de entrenamiento ni la longitud de contexto nativa resultante.

En cuanto a datos, las etiquetas del Hub referencian tres conjuntos de datos: `hitoshura25/cvefixes` (parches CVE), `ismailtasdelen/SecureCodePairs` (pares de codigo seguro/inseguro) y `colin/PrimeVul` (corpus de vulnerabilidades en Python). No se especifica el volumen de tokens, la composicion exacta del dataset final ni si se aplico RLHF o DPO. El modelo esta marcado con la etiqueta `eval-results`, pero los resultados no se detallan en la informacion proporcionada.

## Capacidades
- Generacion de texto y razonamiento conversacional heredados del modelo base instruido.
- Deteccion de vulnerabilidades en codigo (etiqueta `vulnerability-detection`).
- Clasificacion y mapeo a CWE (Common Weakness Enumeration).
- Analisis estatico asistido (`static-analysis`).
- Remediatizacion automatizada: propuesta de parches seguros (`automated-remediation`).
- Salidas en JSON estructurado para facilitar integracion programatica (`structured-json`).
- Soporte de tool calling / function calling segun las capacidades del modelo base Qwen3.
- Razonamiento en multiples pasos para tareas de auditoria y agentes, dentro de las capacidades de la familia base.
- Multilingue limitado al ingles en el ajuste; el modelo base Qwen3 tiene soporte multilingue amplio, pero la ficha lo marca como `en`.

## Casos de uso
- Revision automatica en pull requests: el modelo puede analizar diffs de codigo y emitir hallazgos con identificador CWE en JSON, integrándose en gateways como GitHub Actions o GitLab CI para bloquear merges con vulnerabilidades.
- Triaje de vulnerabilidades en pipelines SAST: clasificar alertas de herramientas como Semgrep o SonarQube y reducir falsos positivos recomendando si un hallazgo es explotable.
- Generacion de parches de seguridad: a partir de un fragmento vulnerable, proponer una version corregida junto con su justificacion, aprovechando el entrenamiento en `cvefixes` y `SecureCodePairs`.
- Asistente de formacion para desarrolladores: chat multi-turno que explica por que un fragmento de codigo es inseguro y como remediarlo, en un entorno de e-learning interno.
- Auditoria de codigo Python heredado: el modelo esta entrenado con `PrimeVul`, un corpus centrado en Python, por lo que encaja en revisiones de bases de codigo Python con bajo mantenimiento.
- Enriquecimiento de inventarios de deuda tecnica: generacion de metadata estructurada (CWE, severidad sugerida, remediation) para poblar tableros de seguridad.
- Asistente en IDE o pre-commit hook: para senalar patrones peligrosos en local antes de enviar cambios, dado su tamano de 4B apto para entornos con GPU de consumo.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. El modelo incluye la etiqueta `eval-results` en el Hub, pero no se acompanan cifras de MMLU, HumanEval, GSM8K ni de benchmarks especificos de seguridad en la informacion proporcionada.

## Requisitos de hardware
- VRAM estimada en fp16/bf16: aproximadamente 8 GB solo de pesos (4,02 B x 2 bytes), mas overhead de KV cache y activaciones.
- En cuantizacion de 8 bits: entorno de 4-5 GB de VRAM.
- En cuantizacion de 4 bits: entorno de 2,5-3 GB de VRAM (viable en GPU de consumo).
- GPU adecuadas: cabe con holgura en GPU de 16-24 GB como RTX 4090, RTX A5000 o L4; tambien en A10G, A100 y H100 para despliegues con batching.
- Compatible con GPU de consumo: si, en tarjetas con 8 GB o mas en fp16, y en tarjetas de 4-6 GB usando cuantizacion de 4 bits.
- Opciones de despliegue: transformers nativo (libreria declarada), text-generation-inference (`text-generation-inference` y `endpoints_compatible` en los tags) y serving en Hugging Face Inference Endpoints. No se confirma compatibilidad con llama.cpp, Ollama ni vLLM.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Nota: el acceso es gated, por lo que el despliegue requiere aceptar las condiciones del repositorio en Hugging Face.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ProKope-SecAudit-4B | 4,02 B (denso) | No disponible | Auditoria de seguridad, CWE, remediacion | Propietaria (`prokope-proprietary`), gated | Restringida en HF |
| Qwen/Qwen3-4B-Instruct-2507 (modelo base) | ~4 B | No disponible en la ficha | Uso general, instrucciones | Segun la licencia de Qwen3 | Publico en HF |
| Modelos generalistas de codigo de ~3-7 B | Variable | Variable | Codigo general, sin foco CWE | Variable | Publicos |

La comparacion con otras alternativas especificas de seguridad de tamano similar no esta disponible en la informacion proporcionada. El modelo base Qwen3-4B-Instruct-2507 es el referente inmediato y, al ser de acceso publico, permite valorar si la especializacion justifica la restriccion de acceso del ajuste fino.

## Limitaciones y advertencias
- Licencia propietaria (`prokope-proprietary`) con acceso restringido (gated): no se permite uso comercial libre sin aceptar las condiciones de ProKope-AI.
- Solo declarado para ingles (`en`): el rendimiento en castellano no esta garantizado aunque el modelo base sea multilingue.
- Riesgo de falsos negativos y falsos positivos en deteccion de vulnerabilidades: como cualquier modelo generativo, puede alucinar CWEs o parches incorrectos que introduzcan nuevos bugs.
- La generacion de parches automatizados requiere revision humana antes de aplicar cambios en produccion.
- No se han publicado cifras de benchmark, por lo que no hay evidencia cuantitativa de precision en deteccion de vulnerabilidades.
- Longitud de contexto no documentada: no es posible asegurar el analisis de ficheros muy grandes sin chunking previo.
- El modelo se limita a analisis textual de codigo; no ejecuta pruebas dinamicas ni fuzzing.
- Desconocimiento de si se aplicaron mecanismos de alineacion/seguridad especificos durante el finetune (RLHF/DPO no documentados).

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/ProKope-AI/ProKope-SecAudit-4B
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Dataset CVEfixes (referenciado): https://huggingface.co/datasets/hitoshura25/cvefixes
- Dataset SecureCodePairs (referenciado): https://huggingface.co/datasets/ismailtasdelen/SecureCodePairs
- Dataset PrimeVul (referenciado): https://huggingface.co/datasets/colin/PrimeVul
