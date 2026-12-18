# nks1097/nks1097_CiberSeguranca_Sem_Censura

## Resumen

nks1097_CiberSeguranca_Sem_Censura es un modelo de lenguaje especializado en ciberseguridad, publicado por el usuario nks1097 (Natanael Krindges) como un ajuste de Qwen/Qwen3.5-9B. Se distribuye en formato GGUF cuantizado y está orientado a investigadores de seguridad, analistas de SOC, pentesters y desarrolladores que necesitan respuestas técnicas sin rechazos genéricos. El modelo se presenta con una identidad operativa propia ("nks1097 [Cibersegurança]") y declara soporte nativo para portugués, inglés y español.

Con 8.953.803.264 parámetros en los pesos (aproximadamente 9B), el modelo ocupa 6,6 GB en el repositorio y se ofrece en una cuantización principal de unos 5,6 GB, más un proyector multimodal CLIP de unos 921 MB. La model card declara un contexto de hasta 262.144 tokens, lo que lo sitúa en la categoría de contexto largo. Su relevancia radica en ser un modelo pequeño, desplegable en GPU de consumo (6 GB de VRAM), con especialización declarada en auditoría de código, pentesting, defensa y análisis de malware.

La licencia declarada es Apache-2.0, heredada del modelo base, y el modelo se distribuye con integración directa para Ollama y LM Studio, además de compatibilidad con llama.cpp mediante el proyector multimodal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen/Qwen3.5-9B); detalles internos no disponibles |
| Parametros totales | 8.953.803.264 (aproximadamente 9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | Hasta 262.144 tokens (segun la model card) |
| Tipos de cuantizacion | GGUF cuantizado (tamano principal ~5,6 GB); nivel de cuantizacion exacto no disponible |
| Idiomas soportados | Portugues, ingles y espanol |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (texto) + mmproj GGUF (proyector multimodal CLIP) |

## Arquitectura y entrenamiento

El modelo es un ajuste (fine-tune) de Qwen/Qwen3.5-9B, según los metadatos del Hub y la model card. No se proporciona información sobre la arquitectura interna concreta (número de capas, dimensión de atención, tipo de atención, uso de decodificación especulativa u otras innovaciones). Tampoco se documentan el número de tokens de entrenamiento, la composición del dataset de ajuste, ni si se emplearon técnicas de RLHF, DPO o similares. La model card únicamente indica que el modelo fue "optimizado en formato GGUF" y "especialmente adaptado" para tareas de ciberseguridad, sin detallar el proceso de ajuste.

La única innovación técnica explícita es la inclusión de un proyector multimodal CLIP (`mmproj`) que habilita el análisis de imágenes y diagramas de red, aunque no se especifica qué encoder visual se emplea ni el procedimiento de alineación. El modelo mantiene una persona operativa con prefijo "nks1097 [Cibersegurança]:" que se activa en las respuestas, según la documentación del autor.

## Capacidades

- Generación de texto técnico en portugués, inglés y español.
- Auditoría estática de código (SAST): identificación y corrección de vulnerabilidades del OWASP Top 10 (SQL Injection, XSS, SSRF, deserialización).
- Simulación de red team y pentesting: elaboración de estrategias de intrusión, validación de fallos y automatización de scripts para auditoría ética.
- Defensa y blue team: creación de reglas de detección para SIEM, reglas YARA y Sigma, y hardening de sistemas Linux y Windows.
- Ingeniería inversa y análisis de malware: análisis de fragmentos ofuscados (PowerShell, Base64, Assembly) en entornos aislados.
- Capacidad multimodal declarada mediante el proyector CLIP: análisis de imágenes y diagramas de red.
- Modo conversacional (etiqueta `conversational` en el Hub).
- No se documenta soporte explícito de tool calling, function calling ni razonamiento multi-paso en agentes.

## Casos de uso

- Auditoría de código en pipelines de CI/CD: el modelo puede revisar diffs y ficheros fuente para detectar patrones del OWASP Top 10 (inyección SQL, XSS, SSRF) y proponer parches, integrándose como paso de revisión automatizada antes del merge.
- Triaje en un SOC: con un contexto declarado de hasta 262.144 tokens, puede analizar volúmenes grandes de logs, alertas y reglas SIEM en una sola sesión para resumir incidentes y sugerir reglas de detección.
- Generación de reglas YARA y Sigma: a partir de indicadores de compromiso o descripciones de comportamiento malicioso, el modelo redacta reglas de detección listas para revisión humana.
- Análisis de malware en laboratorio aislado: el modelo puede explicar el funcionamiento de fragmentos ofuscados en PowerShell, Base64 o Assembly, ayudando a un analista a documentar el comportamiento sin ejecutar el código.
- Hardening de sistemas: generación de guías y scripts de configuración segura para Linux y Windows (permisos, servicios, políticas), adaptadas al entorno del cliente.
- Formación y concienciación en ciberseguridad: al responder sin rechazos genéricos y en tres idiomas, sirve como asistente técnico en entornos educativos y de laboratorio para explicar vectores de ataque y contramedidas.
- Análisis de diagramas de red: gracias al proyector multimodal CLIP, puede interpretar diagramas de arquitectura e identificar puntos de exposición o segmentación deficiente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 6 GB de VRAM para el fichero GGUF principal (~5,6 GB), según la model card. El proyector multimodal añade aproximadamente 1 GB de VRAM adicional.
- RAM mínima en CPU: 8 GB para el modelo principal; 1,5 GB adicionales si se usa el proyector multimodal.
- GPU recomendadas por el autor: RTX 3060, RTX 4060 y similares con 6 GB o más de VRAM.
- Cabe en GPU de consumo: sí, en tarjetas con 6 GB o más de VRAM (RTX 3060, RTX 4060, etc.).
- Opciones de despliegue: Ollama (`ollama run hf.co/nks1097/nks1097_CiberSeguranca_Sem_Censura` o mediante `Modelfile`), LM Studio (botón de apertura directa o búsqueda), y llama.cpp (`llama-cli` con `--mmproj` para multimodal).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Especializacion |
|---|---|---|---|---|---|
| nks1097_CiberSeguranca_Sem_Censura | ~9B (8.953.803.264) | Hasta 262.144 tokens (declarado) | Apache-2.0 | GGUF + mmproj | Ciberseguridad |
| Qwen/Qwen3.5-9B (modelo base) | ~9B | no disponible en esta ficha | Apache-2.0 (segun metadatos) | safetensors/GGUF | Generalista |
| Alternativas de ciberseguridad de ~9B | no disponible | no disponible | no disponible | no disponible | no disponible |

El modelo base Qwen/Qwen3.5-9B es la referencia directa: comparte tamaño y licencia, pero no está especializado en ciberseguridad ni incluye la persona operativa ni el proyector multimodal. No se dispone de datos de benchmarks que permitan comparar el rendimiento del ajuste frente al base ni frente a otros modelos de ciberseguridad.

## Limitaciones y advertencias

- El modelo se presenta explícitamente como "sin censura" y sin filtros de rechazo, lo que incrementa el riesgo de generar contenido dañino o instrucciones de ataque si se usa fuera de un contexto autorizado.
- Riesgo de alucinación: no se han publicado benchmarks que validen la precisión técnica en tareas de ciberseguridad; las respuestas deben verificarse siempre por un profesional.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero la model card recomienda su uso para fines educativos, auditorías autorizadas y pentesting defensivo; el usuario asume la responsabilidad legal del uso.
- El contexto de 262.144 tokens es una declaración de la model card y no está verificado con benchmarks; el rendimiento real en contextos largos puede degradarse.
- El ajuste se ha realizado sobre un modelo base de terceros (Qwen/Qwen3.5-9B); no se documenta el proceso de entrenamiento ni la composición del dataset, lo que dificulta evaluar sesgos.
- La cuantización GGUF introduce pérdida de precisión frente a los pesos originales; no se especifica el nivel exacto de cuantización.
- El proyector multimodal CLIP añade capacidades de visión, pero no se documenta su calidad ni el encoder visual empleado.
- No se documenta soporte de tool calling ni de agentes multi-paso, lo que limita su integración en pipelines automatizados complejos.
- El modelo tiene 0 likes y 834 descargas en el momento de la consulta; es un proyecto de autor individual sin validación comunitaria extensa.

## Enlaces

- Hugging Face: https://huggingface.co/nks1097/nks1097_CiberSeguranca_Sem_Censura
- Apertura directa en LM Studio: lmstudio://open_from_hf?model=nks1097/nks1097_CiberSeguranca_Sem_Censura
- Ejecución en Ollama: https://huggingface.co/nks1097/nks1097_CiberSeguranca_Sem_Censura?local-app=ollama
- Demo en vídeo (Google Drive): https://drive.google.com/file/d/1LQzVPNBN0Uwj9PoKQu9lvYaVAtP5lwnm/view?usp=drive_link
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
