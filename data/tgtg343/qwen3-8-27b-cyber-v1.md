# tgtg343/Qwen3.8-27B-Cyber-v1

## Resumen

Qwen3.8-27B-Cyber-v1 es un ajuste fino (fine-tuning) de dominio especializado en razonamiento de ciberseguridad sobre el modelo base Qwen/Qwen3.8-27B, desarrollado por el usuario tgtg343 y publicado en Hugging Face. El modelo conserva la arquitectura hibrida del base, que combina capas Gated DeltaNet (atención lineal) con capas de atención completa, y fue adaptado mediante QLoRA de 4 bits sobre una GPU NVIDIA A100-SXM4-80GB, con posterior fusion (merge) a BF16 completo en 12 fragmentos safetensors.

El ajuste se orienta a tareas de auditoría de código, detección de vulnerabilidades, resolución de retos CTF, pentesting autorizado y análisis de seguridad defensiva, así como al razonamiento asistido con llamadas a herramientas (tool calling) en el caso de despliegue con parsers específicos de Qwen. Su relevancia actual radica en que ofrece a desarrolladores e investigadores un modelo de 27.000 millones de parámetros especializado en seguridad, con licencia Apache 2.0 y con instrucciones de despliegue tanto para vLLM como para entornos con 24 GB de VRAM mediante cuantización de 4 bits.

El repositorio tiene un tamano de 34,9 GB y, en la información disponible, registra 0 descargas y 1 "like" desde su creación el 24 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: Gated DeltaNet (atencion lineal) + atencion completa, clase `Qwen3_5ForConditionalGeneration` |
| Parametros totales | 27B (aprox. 27.000 millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el ejemplo de despliegue con Unsloth usa `max_seq_length=4096`, pero no se especifica la ventana nativa) |
| Tipos de cuantizacion | BF16 (pesos completos fusionados); 4-bit (QLoRA para entrenamiento y carga en inferencia) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (12 fragmentos, 50,97 GB en BF16) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.8-27B, cuya arquitectura es hibrida y combina capas Gated DeltaNet de atención lineal con capas de atención completa. El ajuste se realizó con QLoRA de 4 bits con rango `r=16` y `lora_alpha=32`, manteniendo congelado el codificador de visión y adaptando todas las capas lineales de lenguaje tanto de las capas DeltaNet como de las de atención completa. Se aplicó enmascaramiento de pérdida solo sobre las respuestas del asistente (assistant-only loss masking) y el resultado se fusionó de vuelta a BF16 completo. El entrenamiento se ejecutó en una NVIDIA A100-SXM4-80GB.

El corpus de entrenamiento consta de 8.000 filas deduplicadas, sin filas corruptas ni secretos filtrados según el autor, y se compone de cuatro fuentes: `Trendyol/Trendyol-Cybersecurity-Instruction-Tuning-Dataset` (6.273 filas), `theelderemo/pentesting-explanations` (1.000 filas), `Hacker0x01/hackerone_disclosed_reports` (700 filas) y `AYI-NEDJIMI/bug-bounty-pentest-en` (27 filas). No se indica en la model card si se aplicaron etapas de RLHF o DPO, ni el número de tokens de entrenamiento.

## Capacidades

- Generación de texto y razonamiento conversacional en el dominio de ciberseguridad.
- Auditoría de código fuente orientada a la detección de vulnerabilidades.
- Análisis de seguridad defensiva y explicación de técnicas de pentesting autorizado.
- Resolución asistida de retos CTF.
- Análisis de informes de divulgación de vulnerabilidades (bug bounty) e informes de HackerOne.
- Soporte de tool calling / function calling en despliegue con vLLM (`--enable-auto-tool-choice` y parser `qwen3_coder`).
- Modo de razonamiento (thinking) soportado vía `--reasoning-parser qwen3`.
- Capacidades imagen-texto heredadas del base (`image-text-to-text`), con codificador de visión congelado durante el ajuste.
- Capacidad multilingüe limitada: solo se declara inglés.

## Casos de uso

- Auditoría de código en CI/CD: revisión automática de pull requests para detectar patrones de vulnerabilidad (inyección, deserialización insegura, gestión de secretos) antes del merge, aprovechando el ajuste sobre datos de auditoría de código y el soporte de tool calling para invocar analizadores estáticos.
- Triaje de informes de bug bounty: clasificación y priorización de informes divulgados con explicación técnica de la severidad y pasos de reproducción, basado en el entrenamiento con 700 informes de HackerOne.
- Formación y laboratorios CTF: generación de explicaciones paso a paso de retos web, criptografía o reversing en entornos autorizados, gracias al corpus de explicaciones de pentesting.
- Análisis defensivo de registros y configuración: revisión de políticas de seguridad, configuraciones de firewall o ficheros de infraestructura para señalar debilidades y proponer mitigaciones.
- Asistente de investigación académica: apoyo en la redacción de secciones de análisis de vulnerabilidades y en la explicación de CVE y vectores de ataque con terminología precisa.
- Integración en pipelines de detección con herramientas MCP: uso del modelo como agente que orquesta escáneres y consultas a fuentes de inteligencia mediante el parser `qwen3_coder` de vLLM.
- Revisión de parches: comparación de diffs para verificar que una corrección de seguridad cierra el vector de ataque sin introducir regresiones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Pesos completos en BF16: 12 fragmentos safetensors que suman 50,97 GB; el repositorio ocupa 34,9 GB comprimido. En inferencia BF16 se requiere VRAM superior a 50 GB, por lo que encaja en A100-SXM4-80GB, H100 80GB o configuraciones multi-GPU.
- Cuantización de 4 bits: el propio autor documenta carga con Unsloth (`load_in_4bit=True`, `max_seq_length=4096`) en una GPU de 24 GB, como RTX 4090 o A10G.
- Opciones de despliegue documentadas: vLLM (`vllm serve` con `--enable-auto-tool-choice`, `--tool-call-parser qwen3_coder` y `--reasoning-parser qwen3`) y Unsloth para 4 bits.
- Otras opciones (llama.cpp, Ollama, TGI) no están documentadas en la información disponible; el formato de pesos publicado es safetensors, sin GGUF incluido en el repo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-Cyber-v1 | 27B | No disponible | Ciberseguridad (CTF, auditoría, bug bounty) | Apache 2.0 | Hugging Face (`tgtg343/Qwen3.8-27B-Cyber-v1`) |
| Qwen/Qwen3.8-27B (base) | 27B | No disponible | Propósito general multimodelo | Apache 2.0 (según el ajuste) | Hugging Face |
| Modelos de ciberseguridad de 27B comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de rendimiento comparativo (benchmarks) para contrastar este ajuste con el modelo base ni con otras alternativas de la misma categoría.

## Limitaciones y advertencias

- El ajuste se entrenó únicamente con datos en inglés y la model card declara solo `en`; el rendimiento en castellano u otros idiomas no está garantizado.
- El corpus de entrenamiento es reducido (8.000 filas), lo que puede limitar la generalización frente a vulnerabilidades poco representadas en las fuentes.
- Riesgo de alucinación en la identificación de vulnerabilidades o en la explicación de exploits: las respuestas deben validarse con herramientas estáticas o revisión humana antes de tomar decisiones de seguridad.
- La model card restringe el uso a retos CTF autorizados, investigación académica, auditoría de código fuente y análisis defensivo; se prohíbe el uso contra sistemas o redes sin autorización. El uso indebido puede tener implicaciones legales.
- La licencia Apache 2.0 permite uso comercial, pero no exime de la responsabilidad sobre el uso ofensivo ni sobre las salidas del modelo.
- No se documento la longitud de contexto nativa del base en esta ficha; el ejemplo proporcionado limita a 4.096 tokens, por lo que tareas de auditoría sobre ficheros muy grandes pueden requerir troceado.
- El codificador de visión se congeló durante el ajuste: las capacidades imagen-texto no se especializaron en el dominio de ciberseguridad.
- El repositorio no incluye versiones GGUF ni cuantizaciones listas para consumidores; para ejecución local en 24 GB hay que aplicar cuantización de 4 bits con herramientas externas como Unsloth.
- No se documentan pasos de mitigación de sesgos ni evaluación de seguridad de las propias salidas del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tgtg343/Qwen3.8-27B-Cyber-v1
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Dataset Trendyol Cybersecurity Instruction Tuning: https://huggingface.co/datasets/Trendyol/Trendyol-Cybersecurity-Instruction-Tuning-Dataset (referenciado por el autor, sin URL explícita en la model card)
- Dataset pentesting-explanations: https://huggingface.co/datasets/theelderemo/pentesting-explanations (referenciado por el autor, sin URL explícita en la model card)
- Dataset hackerone_disclosed_reports: https://huggingface.co/datasets/Hacker0x01/hackerone_disclosed_reports (referenciado por el autor, sin URL explícita en la model card)
- Dataset bug-bounty-pentest-en: https://huggingface.co/datasets/AYI-NEDJIMI/bug-bounty-pentest-en (referenciado por el autor, sin URL explícita en la model card)
- Papers, blogs y repositorios adicionales: no disponibles en la información proporcionada.
