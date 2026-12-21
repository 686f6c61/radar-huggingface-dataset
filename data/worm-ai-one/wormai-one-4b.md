# worm-ai-one/WormAI-One-4B

## Resumen

WormAI-One-4B es un ajuste fino (fine-tune) de tipo QLoRA del modelo Qwen3-4B-Instruct-2507 de Alibaba Cloud, especializado en ciberseguridad defensiva, análisis de vulnerabilidades, codigo seguro y pruebas de penetracion autorizadas. Lo desarrolla el proyecto WORM AI ONE (worm-ai.one) y se publica bajo licencia Apache-2.0, heredada del modelo base. Con 4.000 millones de parametros, esta disenado para ejecutarse en hardware de consumo, con aproximadamente 8 GB de VRAM en fp16 o unos 3 GB en su version GGUF cuantizada.

El modelo resuelve la necesidad de un asistente de seguridad ligero y ejecutable localmente, sin depender de APIs externas, orientado a equipos que trabajan con OWASP Top 10, MITRE ATT&CK, NIST CSF, CIS Controls, analisis CVE/CWE, revision de codigo seguro, respuesta a incidentes y seguridad en cloud/DevSecOps. Su relevancia actual radica en la combinacion de tamano reducido, licencia permisiva y especializacion vertical en un dominio donde la privacidad de los datos y la ejecucion offline son criticas.

La arquitectura subyacente es la del transformer Qwen3-4B-Instruct-2507, sobre el que se aplico un ajuste QLoRA (4-bit NF4, rango 16, alpha 32) con datos de instruccion de ciberseguridad, cuyos pesos se fusionaron posteriormente en el modelo base y se exportaron tambien a GGUF para su uso con Ollama y llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3-4B-Instruct-2507) |
| Parametros totales | 4.000 millones (4B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | fp16 (safetensors fusionado) y GGUF (para Ollama/llama.cpp) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (fp16 fusionado) y GGUF |

## Arquitectura y entrenamiento

WormAI-One-4B parte del modelo denso Qwen3-4B-Instruct-2507, un transformer de 4.000 millones de parametros publicado por Qwen (Alibaba Cloud) bajo Apache-2.0. Sobre esa base se aplico un ajuste fino supervisado mediante QLoRA en cuantizacion 4-bit NF4, con rango LoRA de 16 y alpha de 32. La funcion de perdida se calculo unicamente sobre las respuestas del asistente, lo que es habitual en ajustes de instruccion para alinear el estilo de respuesta sin penalizar el contexto del usuario. Tras el entrenamiento, los adaptadores LoRA se fusionaron en los pesos base y el resultado se exporto tanto a safetensors en fp16 como a GGUF.

Los datos de entrenamiento proceden de tres conjuntos publicos bajo licencia Apache-2.0: Trendyol/Trendyol-Cybersecurity-Instruction-Tuning-Dataset (instrucciones de seguridad defensiva), AlicanKiraz0/Cybersecurity-Dataset-Fenrir-v2.1 (instrucciones de seguridad defensiva) y PentesterFlow/OffsecCyber (analisis de vulnerabilidades, CVE/CWE y razonamiento ofensivo/web-appsec). No se especifica el numero total de tokens de entrenamiento ni si se aplicaron tecnicas de RLHF o DPO adicionales. Tampoco se documentan innovaciones tecnicas propias mas alla del ajuste QLoRA y la fusion de pesos.

## Capacidades

- Generacion de texto tecnico en el dominio de ciberseguridad, con una persona de asistente consistente ("WORM AI ONE").
- Cobertura de marcos y estandares: OWASP Top 10, MITRE ATT&CK, NIST CSF y CIS Controls.
- Analisis de vulnerabilidades y remediacion con referencias a CVE y CWE.
- Revision de codigo seguro y recomendaciones de practicas de desarrollo seguro.
- Metodologia de pruebas de penetracion autorizadas.
- Respuesta a incidentes y seguridad en cloud/DevSecOps.
- Criptografia aplicada y conceptos relacionados.
- Capacidad de seguir instrucciones mediante plantilla de chat (chat template de Qwen).
- Soporte de tool calling y razonamiento multi-paso: no documentado explicitamente en la model card; hereda las capacidades del modelo base Qwen3-4B-Instruct-2507, pero no se confirma en la informacion disponible.
- Capacidades multilingues: limitadas al ingles segun la etiqueta de idioma del modelo.

## Casos de uso

- Revision de codigo seguro en pipelines de CI/CD: el modelo puede analizar fragmentos de codigo y sugerir correcciones frente a inyeccion SQL, XSS o deserializacion insegura, integrándose como paso de revision automatica en pull requests.
- Asistencia en analisis de vulnerabilidades: dado un CVE o CWE, el modelo puede explicar el impacto, la causa raiz y los pasos de remediacion, util para triaje en equipos de seguridad.
- Soporte a equipos de respuesta a incidentes: genera playbooks y guias de contencion basadas en MITRE ATT&CK y NIST CSF, ejecutandose localmente para no exponer datos sensibles a servicios externos.
- Formacion y concienciacion en seguridad: actua como tutor interactivo para explicar OWASP Top 10 o practicas de desarrollo seguro a desarrolladores no especialistas.
- Auditoria de configuraciones cloud y DevSecOps: ayuda a revisar politicas IAM, configuraciones de contenedores o pipelines y proponer endurecimiento (hardening).
- Pentesting autorizado en entornos aislados: asistente para planificar y documentar pruebas sobre sistemas propios o con autorizacion explicita, con recordatorios de alcance legal.
- Despliegue en estaciones de trabajo con recursos limitados: al caber en ~8 GB de VRAM en fp16 o ~3 GB en GGUF, puede ejecutarse en portatiles o equipos sin GPU dedicada de gama alta mediante Ollama.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 8 GB en fp16 (safetensors fusionado); aproximadamente 3 GB en la build GGUF cuantizada.
- GPU recomendadas: cualquier GPU con 8 GB o mas de VRAM para fp16 (por ejemplo, RTX 3060 Ti, RTX 4060 Ti, RTX 4070, A10, L4); para la version GGUF, GPUs con 4-6 GB o incluso CPU.
- Cabe en GPU de consumo: si, en modelos como RTX 3060 12 GB, RTX 4060 8 GB, RTX 4070 y superiores; en GGUF puede ejecutarse en equipos sin GPU dedicada.
- Opciones de despliegue: transformers (Python), Ollama (`ollama run hf.co/worm-ai-one/WormAI-One-4B-GGUF`), llama.cpp mediante GGUF; vLLM y TGI no estan documentados en la model card.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WormAI-One-4B | 4B | No disponible | Ciberseguridad (defensiva y pentest autorizado) | Apache-2.0 | Hugging Face (safetensors y GGUF) |
| Qwen/Qwen3-4B-Instruct-2507 (base) | 4B | No disponible en la informacion | Proposito general, instrucciones | Apache-2.0 | Hugging Face |
| Modelos de ciberseguridad de 7B-8B (por ejemplo, variantes fine-tune de Llama/Mistral) | 7B-8B | Variable | Ciberseguridad | Variable (algunas con restricciones) | Hugging Face |

WormAI-One-4B se posiciona como una alternativa mas ligera que los fine-tunes de ciberseguridad basados en modelos de 7B-8B, con la ventaja de una licencia Apache-2.0 permisiva y ejecucion en hardware de consumo. Frente a su modelo base Qwen3-4B-Instruct-2507, sacrifica generalidad a cambio de especializacion en seguridad. No se dispone de datos de benchmarks que permitan comparar rendimiento cuantitativo con alternativas.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; al entrenarse sobre datasets publicos de ciberseguridad, puede heredar sesgos de esos conjuntos.
- Riesgo de alucinacion: la propia model card advierte de que las salidas pueden contener errores y recomienda verificar comandos y codigo antes de ejecutarlos en produccion.
- Limitaciones de contexto o idioma: el modelo solo declara soporte de ingles; la longitud de contexto no se especifica en la informacion disponible.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero se debe preservar la atribucion al modelo base Qwen/Qwen3-4B-Instruct-2507 y al proyecto WORM AI ONE.
- Caveats para produccion: el modelo esta orientado a seguridad defensiva y pruebas autorizadas; su uso para actividades ofensivas no autorizadas queda fuera del proposito declarado. No se han publicado evaluaciones formales de seguridad ni de robustez frente a jailbreaks.
- Uso responsable: la model card insiste en ejecutar comandos ofensivos solo sobre sistemas propios o con autorizacion explicita.

## Enlaces

- Hugging Face: https://huggingface.co/worm-ai-one/WormAI-One-4B
- Sitio web del proyecto: https://worm-ai.one/
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Dataset Trendyol Cybersecurity Instruction Tuning: https://huggingface.co/datasets/Trendyol/Trendyol-Cybersecurity-Instruction-Tuning-Dataset
- Dataset Cybersecurity-Fenrir-v2.1: https://huggingface.co/datasets/AlicanKiraz0/Cybersecurity-Dataset-Fenrir-v2.1
- Dataset OffsecCyber: https://huggingface.co/datasets/PentesterFlow/OffsecCyber
- Build GGUF (referenciada en la model card): https://huggingface.co/worm-ai-one/WormAI-One-4B-GGUF
