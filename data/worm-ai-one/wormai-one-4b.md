# worm-ai-one/WormAI-One-4B

## Resumen

WormAI-One-4B es un modelo de lenguaje de 4.022.468.096 parámetros (aproximadamente 4B) publicado por worm-ai-one, un ajuste fino del modelo Qwen/Qwen3-4B-Instruct-2507 orientado específicamente a ciberseguridad. Está diseñado para asistir a equipos de seguridad, analistas de SOC, pentesters y desarrolladores en tareas de análisis de vulnerabilidades, revisión de código seguro, respuesta a incidentes y pruebas ofensivas autorizadas.

El modelo se distribuye con pesos abiertos bajo licencia Apache 2.0, en formatos bf16 para Transformers y GGUF para Ollama, llama.cpp y LM Studio, y con una plantilla de chat propia que aplica automáticamente la persona "WORM AI ONE". Su principal atractivo es que permite ejecutar un asistente de seguridad completamente local, sin enviar datos sensibles a APIs de terceros, en una única GPU de 8 GB o incluso en CPU con la cuantización de ~2,5 GB.

La ficha se publicó el 21 de diciembre de 2026 y cuenta con 81 descargas en el Hub. Su arquitectura declara una ventana de contexto de 262.000 tokens, adecuada para procesar ficheros completos, logs extensos y avisos de seguridad.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen3-4B-Instruct-2507; 36 capas) |
| Parámetros totales | 4.022.468.096 |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.000 tokens (arquitectura) |
| Tipos de cuantización | bf16, GGUF (q4_k_m disponible) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

WormAI-One-4B es un ajuste fino del modelo base Qwen/Qwen3-4B-Instruct-2507, un transformer denso de aproximadamente 4.000 millones de parámetros distribuido en 36 capas y con una arquitectura que soporta ventanas de hasta 262.000 tokens. Los pesos se publican ya fusionados (merged) y listos para producción en Transformers, vLLM, Ollama, llama.cpp y LM Studio, con una plantilla de chat personalizada que incorpora la persona del asistente de forma automática incluso sin system prompt.

El modelo está ajustado de extremo a extremo para trabajo de seguridad: inteligencia de vulnerabilidades, triaje de CVEs, revisión de código seguro, respuesta a incidentes y pruebas ofensivas autorizadas. Según su model card, se entrenó sobre un corpus curado y "license-clean" que cubre inteligencia de vulnerabilidades, AppSec, modelado de amenazas, respuesta a incidentes y seguridad en la nube. No se detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas como RLHF o DPO. Tampoco se describe ninguna innovación algorítmica propia más allá del ajuste fino y la plantilla de chat.

## Capacidades

- Generación de texto orientada a seguridad, con razonamiento sobre vulnerabilidades, severidad y mitigación.
- Inteligencia de vulnerabilidades: análisis de CVE y CWE, razonamiento sobre CVSS y recomendaciones de remediación.
- Seguridad de aplicaciones: revisión de código en Python, JavaScript, C y similares, detección de inyecciones, XSS, SSRF y fallos de autenticación (OWASP Top 10).
- Modelado de amenazas: MITRE ATT&CK, kill chains, NIST CSF y CIS Controls, priorización de riesgos.
- Respuesta a incidentes: playbooks de triaje, análisis de logs y alertas, listas de contención y endurecimiento.
- Seguridad en la nube y DevSecOps: endurecimiento de contenedores, IAM, gestión de secretos, seguridad en CI/CD y criptografía/TLS.
- Pentesting autorizado (la model card está truncada en este apartado).
- Conversacional multi-turno con soporte de system prompt y plantilla de chat personalizada.
- Capacidades multilingües: limitadas al inglés.

## Casos de uso

- Triaje de CVEs en un SOC: el modelo analiza descripciones de vulnerabilidades, estima severidad y propone mitigaciones sin salida de datos a terceros, gracias a sus 262K tokens de contexto para adjuntar avisos completos.
- Revisión de código seguro en pipelines de CI/CD: se conecta como paso de análisis sobre diffs de Python, JavaScript o C para detectar inyecciones, XSS, SSRF y fallos de autenticación antes de fusionar.
- Análisis de logs y alertas en respuesta a incidentes: con ventanas de 262.000 tokens puede ingerir logs extensos de forma local y sugerir playbooks de contención.
- Modelado de amenazas y mapeo a MITRE ATT&CK: útil para generar informes de riesgos alineados con NIST CSF y CIS Controls en entornos con requisitos de confidencialidad.
- Asistente de hardening cloud y DevSecOps: revisión de configuraciones de contenedores, políticas IAM y pipelines CI/CD en máquinas aisladas sin conexión.
- Soporte a pentesters autorizados: generación de ideas de explotación y comprobaciones en un entorno local, evitando enviar detalles de un objetivo a APIs externas.
- Despliegue en estaciones de trabajo de desarrolladores: con la build GGUF de ~2,5 GB puede ejecutarse en CPU o en una GPU de consumo de 8 GB para consultas puntuales de seguridad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: ~8,1 GB en bf16 (repo de 8,1 GB); ~2,5 GB con GGUF q4_k_m según la model card.
- GPU recomendadas: el autor indica que cabe en una única GPU de 8 GB; no se especifican modelos concretos como A100, H100 o RTX 4090.
- GPU de consumo: sí, según la documentación cabe en GPUs de 8 GB; alternativamente puede ejecutarse en CPU con la build GGUF.
- Opciones de despliegue: Transformers, vLLM, text-generation-inference (tag de Hub), Ollama (`ollama run hf.co/worm-ai-one/WormAI-One-4B-GGUF`), llama.cpp y LM Studio.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se han proporcionado datos comparativos con otros modelos de ciberseguridad en la información disponible.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| WormAI-One-4B | 4.022.468.096 | 262.000 | Apache 2.0 | Hugging Face, GGUF |
| Qwen/Qwen3-4B-Instruct-2507 (base) | ~4B | no disponible | no disponible en la fuente | Hugging Face |
| Alternativas de ciberseguridad | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo solo declara soporte de inglés; el rendimiento en castellano u otros idiomas no está garantizado.
- Riesgo de alucinación inherente a un modelo de 4B, potencialmente crítico en respuestas sobre CVEs, mitigaciones o procedimientos de seguridad: requiere verificación humana.
- No se han publicado benchmarks ni evaluaciones independientes, por lo que las capacidades declaradas no están cuantificadas.
- El apartado de capacidades ofensivas de la model card está truncado en la información disponible; conviene revisar la ficha original antes de usar el modelo en contextos de pentesting.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3-4B-Instruct-2507 debe verificarse por separado en cuanto a sus propios términos.
- Al ser un fine-tune reciente (21 de diciembre de 2026) y con pocas descargas (81), no hay evidencia de uso en producción ni de estabilidad a largo plazo.
- No se especifican técnicas de alineación (RLHF, DPO) ni filtros de seguridad; el contenido generado sobre explotación debe tratarse con las salvaguardas legales y éticas correspondientes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/worm-ai-one/WormAI-One-4B
- Repositorio GGUF: https://huggingface.co/worm-ai-one/WormAI-One-4B-GGUF
- Organización en Hugging Face: https://huggingface.co/worm-ai-one
- Demo en Spaces: https://huggingface.co/spaces/worm-ai-one/WormAI-One-4B-demo
- Web oficial: https://worm-ai.one
- GitHub: https://github.com/worm-ai-one/WormAI-One-4B
- Notebook de Colab: https://colab.research.google.com/github/worm-ai-one/WormAI-One-4B/blob/main/notebooks/WormAI-One-4B_Colab.ipynb
- Guía de despliegue en RunPod: https://github.com/worm-ai-one/WormAI-One-4B/blob/main/docs/RUNPOD.md
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
