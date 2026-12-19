# nks1097/Muse-Glimmer-1.5-30B-Uncensored-NKS1097_CYBERSECURITY_EDITION-GGUF

## Resumen

Muse-Glimmer-1.5-30B-Uncensored-NKS1097_CYBERSECURITY_EDITION-GGUF es una edición especializada en ciberseguridad del modelo Muse-Glimmer 1.5 30B, publicada por el autor independiente Natanael Krindges (nks1097) en formato GGUF para su uso con llama.cpp, Ollama y LM Studio. El modelo se presenta como una variante "uncensored" orientada a pentesting, auditoría de código, red team y blue team, con una ventana de contexto declarada de hasta 1.048.576 tokens y soporte multimodal mediante un proyector CLIP (`mmproj`).

Los metadatos del Hub indican 27.854.794.240 parámetros en los pesos completos y un tamaño de repositorio de 20,8 GB. El modelo declara soporte para portugués, inglés y español, y se distribuye bajo licencia Apache-2.0. La model card describe un modo de razonamiento híbrido automático que ajusta el esfuerzo de razonamiento según el tipo de consulta, con etiquetas think y protocolo de canales `to=self` / `to=user`.

Es relevante ahora porque combina una ventana de contexto muy grande, multimodalidad y cuantización GGUF lista para ejecutarse en hardware de consumo (20-24 GB de VRAM), lo que facilita el despliegue local en flujos de trabajo de seguridad ofensiva y defensiva. No obstante, el repositorio no presenta descargas ni "likes" en el momento de la consulta, y no se han publicado benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (la model card no detalla la arquitectura interna; se describe como multimodal con proyector CLIP) |
| Parametros totales | 27.854.794.240 (según metadatos del Hub; la model card indica "30B") |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | Hasta 1.048.576 tokens (declarado en la model card) |
| Tipos de cuantizacion | GGUF cuantizado (archivo principal de ~16,9 GB); proyector multimodal en F16 (~3,85 GB) |
| Idiomas soportados | Portugués, inglés y español |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (pesos principales + `mmproj` GGUF para visión) |

## Arquitectura y entrenamiento

La model card no especifica la arquitectura del transformer subyacente, el número de capas, la dimensión de los embeddings ni si emplea atención lineal, decodificación especulativa u otras optimizaciones. Sí se indica que el modelo es multimodal nativo, con un proyector CLIP (`mmproj`) en F16 que permite el análisis de imágenes, capturas de pantalla y diagramas. El tamaño de los pesos completos (27,85 mil millones de parámetros) es coherente con un modelo denso de la familia de 30B, aunque no se confirma explícitamente.

En cuanto al entrenamiento, no se proporcionan datos sobre el número de tokens, la composición del dataset ni si se aplicaron técnicas de RLHF, DPO o ajuste por instrucciones. La model card sí describe un mecanismo de razonamiento híbrido automático implementado en el `chat_template`: las consultas de identidad y saludos se responden en modo rápido (`reasoning_effort = 'low'`, fuerza 8), mientras que las consultas de pentesting, hacking, análisis de vulnerabilidades, scripts y programación activan automáticamente el modo profundo (`reasoning_effort = 'xhigh'`, fuerza 512). El usuario o la aplicación pueden sobrescribir manualmente el nivel de esfuerzo entre `low`, `medium`, `high` y `xhigh`. El modelo utiliza etiquetas think y un protocolo de canales `to=self` / `to=user`.

## Capacidades

- Generación de texto conversacional en portugués, inglés y español.
- Auditoría estática de código (SAST) orientada a vulnerabilidades del OWASP Top 10 (SQLi, XSS, SSRF, deserialización, RCE) con sugerencias de corrección.
- Simulación de red team y pentesting: estructuración de pruebas de intrusión, enumeración, validación de fallos y automatización de scripts éticos.
- Defensa y blue team: creación de reglas para SIEM, YARA y Sigma, análisis forense y hardening de Linux y Windows.
- Ingeniería inversa y análisis de scripts: desofuscación de payloads en PowerShell, Base64, Python y C/Assembly en entornos controlados.
- Visión multimodal mediante `mmproj`: análisis de capturas de pantalla, diagramas de red y flujos técnicos.
- Modo de razonamiento híbrido automático con control manual de `reasoning_effort` (`low`, `medium`, `high`, `xhigh`).
- Soporte multilingüe nativo en portugués, inglés y español.
- No se menciona soporte explícito de tool calling, function calling ni agentes multi-paso en la información disponible.

## Casos de uso

- Auditoría de código en pipelines de CI/CD: el modelo puede analizar diffs y ficheros fuente para detectar patrones de SQLi, XSS o SSRF y proponer parches, aprovechando su ventana de contexto de hasta 1M tokens para revisar repositorios completos en una sola pasada.
- Pentesting autorizado: sirve para estructurar fases de enumeración, generar scripts de automatización y validar hallazgos en entornos de laboratorio, con el modo de razonamiento profundo activado automáticamente para consultas de seguridad.
- Operaciones de SOC y blue team: permite redactar reglas YARA, Sigma y consultas SIEM a partir de indicadores de compromiso o descripciones de incidentes, acelerando la respuesta ante alertas.
- Análisis forense y respuesta a incidentes: con el proyector multimodal puede revisar capturas de pantalla de consolas, diagramas de red o flujos de ataque y extraer conclusiones técnicas.
- Desofuscación de payloads en laboratorio: analiza scripts ofuscados en PowerShell, Base64, Python o C/Assembly para explicar su comportamiento y generar contramedidas, siempre en entornos controlados.
- Formación y concienciación en seguridad: genera explicaciones técnicas detalladas de vulnerabilidades y vectores de ataque para materiales formativos, sin las restricciones de rechazo de modelos alineados convencionales.
- Asistente local de desarrollo seguro: integrado en Ollama o LM Studio, puede revisar fragmentos de código y sugerir prácticas de hardening en equipos de desarrollo con GPU de 20-24 GB.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 20-24 GB de VRAM para el archivo GGUF principal (~16,9 GB), según la model card; alternativa de 24-32 GB de RAM en CPU u offload híbrido.
- Proyector multimodal: ~3,85 GB adicionales de VRAM o RAM en F16 para habilitar la visión.
- GPU recomendadas: no se especifican modelos concretos; por el rango de VRAM, encajan GPU de 24 GB como RTX 3090, RTX 4090 o RTX A5000, así como A100/H100 para despliegues de mayor throughput.
- Cabe en GPU de consumo: sí, en GPUs de 24 GB (RTX 3090/4090) con la cuantización GGUF de ~16,9 GB; en GPUs de 16 GB requeriría offload parcial a RAM.
- Opciones de despliegue: Ollama (`ollama run hf.co/nks1097/...`), LM Studio, llama.cpp (`llama-cli` con `--mmproj`), y cualquier runtime compatible con GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la información proporcionada. La siguiente tabla recoge únicamente los datos verificables del modelo frente a referencias genéricas de la misma categoría, marcando como "no disponible" los campos sin datos.

| Modelo | Parametros | Contexto | Licencia | Formato | Benchmarks |
|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Uncensored-NKS1097 Cybersecurity Edition | 27.854.794.240 | 1.048.576 tokens (declarado) | Apache-2.0 | GGUF | No disponibles |
| Alternativas de ~30B en GGUF | No disponible | No disponible | No disponible | GGUF | No disponible |
| Alternativas especializadas en ciberseguridad | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El modelo se presenta como "uncensored" y sin rechazos genéricos, lo que implica un riesgo elevado de generar contenido operativo sensible; su uso debe restringirse a auditorías autorizadas, laboratorios y fines educativos.
- Riesgo de alucinación no cuantificado: no hay benchmarks publicados que permitan estimar la fiabilidad en tareas de seguridad o código.
- La ventana de contexto de 1.048.576 tokens es una declaración de la model card sin verificación independiente; el rendimiento efectivo en contextos muy largos no está documentado.
- No se detalla la arquitectura, los datos de entrenamiento ni el proceso de alineación, lo que dificulta evaluar sesgos y robustez.
- El repositorio no registra descargas ni "likes", y la fecha de creación es reciente; no hay evidencia de uso en producción ni de mantenimiento continuado.
- La licencia Apache-2.0 permite uso comercial, pero el autor recomienda explícitamente fines educativos y auditorías autorizadas; el uso ofensivo no autorizado puede tener implicaciones legales.
- El soporte multilingüe se limita a portugués, inglés y español; no se garantiza calidad en otros idiomas.
- No se menciona soporte de tool calling ni de agentes, por lo que su integración en pipelines automatizados requeriría validación adicional.

## Enlaces

- Hugging Face: https://huggingface.co/nks1097/Muse-Glimmer-1.5-30B-Uncensored-NKS1097_CYBERSECURITY_EDITION-GGUF
- Ollama (ejecución directa): https://huggingface.co/nks1097/Muse-Glimmer-1.5-30B-Uncensored-NKS1097_CYBERSECURITY_EDITION-GGUF?local-app=ollama
- LM Studio (apertura directa): lmstudio://open_from_hf?model=nks1097/Muse-Glimmer-1.5-30B-Uncensored-NKS1097_CYBERSECURITY_EDITION-GGUF
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la información proporcionada.
