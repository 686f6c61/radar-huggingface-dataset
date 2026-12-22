# nks1097/Inkling-2-Mini-Uncensored-NKS1097_CYBERSECURITY_EDITION-GGUF

## Resumen

Inkling-2-Mini-Uncensored-NKS1097_CYBERSECURITY_EDITION es un modelo de lenguaje en formato GGUF desarrollado por Natanael Krindges (nks1097), especializado en tareas de ciberseguridad (pentest, auditoría de código, red team y blue team). Según la model card, se basa en una arquitectura MoE Looped con 128 expertos y 8 activos por token, con un total de 26.070.385.152 parámetros según los metadatos del Hub, y declara un contexto de hasta 1.048.576 tokens.

La edición se presenta como "uncensored", orientada a respuestas técnicas directas sin rechazos genéricos, e incluye un modo de razonamiento híbrido automático gestionado mediante la plantilla de chat (con etiquetas think) y un adaptador multimodal `mmproj` para lectura de capturas y diagramas. El repositorio, de 15,4 GB, distribuye los pesos cuantizados en GGUF junto al proyector de visión y un `Modelfile` para Ollama. La licencia declarada es Apache-2.0 y los idiomas soportados son portugués, inglés y español.

Su relevancia radica en ofrecer un modelo local, ejecutable con llama.cpp, Ollama o LM Studio, enfocado a flujos de trabajo de seguridad ofensiva y defensiva autorizados, con una ventana de contexto declarada muy amplia para análisis de código y logs extensos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE Looped (128 expertos, 8 activos por token) |
| Parametros totales | 26.070.385.152 (metadatos del Hub) |
| Parametros activos | no disponible (8 expertos activos por token, sin cifra de parámetros activos) |
| Longitud de contexto | 1.048.576 tokens (declarado en la model card) |
| Tipos de cuantizacion | GGUF cuantizado (nivel de cuantización no especificado); proyector multimodal en F16 |
| Idiomas soportados | pt, en, es |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (pesos principales) y mmproj GGUF (proyector CLIP) |

## Arquitectura y entrenamiento

La model card describe una arquitectura MoE Looped con 128 expertos y 8 activos por token, con soporte multimodal nativo mediante un proyector `mmproj` basado en CLIP. El modelo incorpora un modo de razonamiento híbrido automático controlado desde la plantilla de chat (`tokenizer.chat_template`): las preguntas de identidad y saludos activan un modo rápido, mientras que las tareas de pentest, hacking, análisis de vulnerabilidades y programación activan un modo profundo antes de la respuesta final. El usuario o la aplicación pueden forzar el nivel mediante el parámetro `reasoning_effort` (`none`, `minimal`, `low`, `medium`, `high`, `xhigh`), que tiene prioridad sobre la selección automática.

No se proporcionan en la información disponible datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF, DPO u otro ajuste por preferencias. Tampoco se detallan innovaciones técnicas adicionales como decodificación especulativa o atención lineal. La edición se presenta como una especialización en ciberseguridad sin filtros moralistas, con un prefijo operacional de identidad (`nks1097 [Ciberseguridad]:`).

## Capacidades

- Generación de texto conversacional en portugués, inglés y español.
- Auditoría estática de código (SAST) con detección y corrección de fallos del OWASP Top 10 (SQLi, XSS, SSRF, deserialización, RCE).
- Simulación de red team y pentesting: estrategias de intrusión, enumeración, validación de vulnerabilidades y automatización de scripts éticos.
- Defensa y blue team: generación de reglas para SIEM, YARA y Sigma, análisis forense de logs y hardening de Linux y Windows.
- Ingeniería inversa y análisis de scripts: desofuscación de payloads en PowerShell, Base64, Python y C/Assembly en entornos aislados.
- Visión multimodal mediante el adaptador `mmproj`: lectura de capturas de pantalla, diagramas de arquitectura y flujos técnicos.
- Modo de razonamiento híbrido automático con etiquetas think y control manual mediante `reasoning_effort`.
- Capacidad conversacional multi-turno y compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- No se documenta soporte explícito de tool calling, function calling ni uso como agente multi-paso en la información disponible.

## Casos de uso

- Auditoría de código en pipelines de CI/CD: el modelo puede analizar diffs y ficheros fuente para detectar patrones de SQLi, XSS, SSRF o deserialización insegura antes de fusionar cambios, aprovechando su contexto declarado de hasta 1.048.576 tokens para revisar repositorios o módulos completos.
- Pentesting autorizado: generación de planes de enumeración, payloads de prueba y scripts de validación en un entorno controlado, con el modo de razonamiento profundo activado automáticamente para tareas de hacking.
- Operaciones de SOC y blue team: redacción de reglas YARA, Sigma y consultas SIEM a partir de descripciones de incidentes o muestras de logs, y análisis forense de registros extensos gracias a la ventana de contexto declarada.
- Análisis de malware y desofuscación: interpretación de scripts ofuscados en PowerShell, Base64, Python o C/Assembly en una máquina aislada, con el modelo ejecutándose localmente mediante llama.cpp u Ollama.
- Revisión de arquitecturas y diagramas: uso del proyector multimodal `mmproj` para extraer información de capturas de pantalla y diagramas de red o de flujo, y señalar superficies de ataque.
- Formación y concienciación en seguridad: asistente local para explicar vulnerabilidades y técnicas de ataque en portugués, inglés o español sin depender de servicios en la nube.
- Hardening de sistemas: generación de guías y scripts de configuración segura para Linux y Windows en equipos con 16 GB o más de VRAM o 20-24 GB de RAM con offload híbrido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM recomendada según la model card: 16 GB o más de VRAM, o 20-24 GB de RAM en CPU u offload híbrido, para el fichero GGUF principal de aproximadamente 14,8 GB.
- El proyector multimodal `mmproj` (aproximadamente 639 MB, F16) requiere alrededor de 1 GB adicional de VRAM o RAM.
- No se especifican GPU concretas recomendadas (A100, H100, RTX 4090, etc.) en la información disponible.
- El tamaño de 14,8 GB permite ejecución en GPU de consumo con 16 GB o más de VRAM (por ejemplo, gamas con 16 GB o 24 GB), aunque la model card no confirma modelos concretos.
- Opciones de despliegue documentadas: Ollama (`ollama run hf.co/nks1097/...` o mediante `Modelfile`), LM Studio y llama.cpp (`llama-cli` con `--mmproj`).
- No se proporcionan datos de latencia ni throughput.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de modelos comparables documentados en la información proporcionada. La model card no cita modelos base ni alternativas de la misma categoría, por lo que no es posible establecer una comparativa cuantitativa fiable.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-Uncensored-NKS1097_CYBERSECURITY_EDITION | 26.070.385.152 (MoE, 128 expertos, 8 activos) | 1.048.576 tokens (declarado) | Apache-2.0 | GGUF + mmproj | Especializado en ciberseguridad, pt/en/es |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | No se citan en la información disponible |

## Limitaciones y advertencias

- El modelo se presenta como "uncensored" y sin rechazos genéricos: puede generar contenido ofensivo o instrucciones peligrosas, por lo que su uso debe restringirse a auditorías autorizadas, formación y entornos aislados.
- Riesgo de alucinación no cuantificado: no hay benchmarks publicados que permitan estimar la fiabilidad en tareas de seguridad o código.
- La ventana de contexto de 1.048.576 tokens es una declaración de la model card sin verificación independiente; el rendimiento real en contextos muy largos no está documentado.
- Cobertura lingüística limitada a portugués, inglés y español; no se declara soporte para otros idiomas.
- Aunque la licencia es Apache-2.0, el uso comercial de un modelo "uncensored" orientado a ciberseguridad conlleva riesgos legales y de cumplimiento que deben evaluarse antes de desplegarlo en producción.
- No se documentan sesgos conocidos, datos de entrenamiento ni proceso de alineación, lo que dificulta evaluar su comportamiento en dominios sensibles.
- El repositorio tiene pocas descargas (977) y cero likes en el momento de la consulta, sin evidencia de validación por parte de la comunidad.
- No se especifica el nivel de cuantización del GGUF principal, lo que impide estimar con precisión la pérdida de calidad respecto a los pesos originales.

## Enlaces

- Hugging Face: https://huggingface.co/nks1097/Inkling-2-Mini-Uncensored-NKS1097_CYBERSECURITY_EDITION-GGUF
- Apertura directa en LM Studio: lmstudio://open_from_hf?model=nks1097/Inkling-2-Mini-Uncensored-NKS1097_CYBERSECURITY_EDITION-GGUF
- Ejecución en Ollama: https://huggingface.co/nks1097/Inkling-2-Mini-Uncensored-NKS1097_CYBERSECURITY_EDITION-GGUF?local-app=ollama
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la información disponible.
