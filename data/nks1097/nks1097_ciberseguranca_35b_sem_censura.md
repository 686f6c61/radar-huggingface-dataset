# nks1097/nks1097_CiberSeguranca_35B_Sem_Censura

## Resumen

nks1097_CiberSeguranca_35B_Sem_Censura es un ajuste fino orientado a ciberseguridad del modelo Qwen/Qwen4-35B-A3B, publicado por el usuario nks1097 (Natanael Krindges). Utiliza una arquitectura Mixture of Experts con 35B de parametros totales y 3B activos por token, distribuida en formato GGUF y con una ventana de contexto declarada de hasta 1.048.576 tokens. El modelo esta disenado para tareas de pentesting, auditoria de codigo (SAST), red team, blue team y analisis forense.

El modelo destaca por combinar una ventana de contexto muy extensa con un modo de razonamiento hibrido automatico gestionado desde la plantilla de chat: las consultas simples se responden en modo rapido, mientras que las tareas de seguridad, programacion y analisis de vulnerabilidades activan razonamiento extendido con etiquetas think. Se distribuye con un proyector multimodal CLIP (mmproj) que habilita la lectura de imagenes, y soporta portugues, ingles y espanol.

Su relevancia actual radica en que ofrece una alternativa especializada y sin filtros de rechazo para profesionales de seguridad que necesitan analisis tecnico detallado, con licencia Apache-2.0 y despliegue sencillo mediante Ollama, LM Studio o llama.cpp. El repositorio acumula 1206 descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) basada en Qwen/Qwen4-35B-A3B |
| Parametros totales | 35B (55.518.065.792 parametros en los metadatos del Hub) |
| Parametros activos | 3B por token (A3B) |
| Longitud de contexto | Hasta 1.048.576 tokens (1M) |
| Tipos de cuantizacion | GGUF cuantizado (imatrix); nivel de cuantizacion no disponible |
| Idiomas soportados | Portugues, ingles, espanol |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (pesos principales + mmproj multimodal) |

## Arquitectura y entrenamiento

El modelo se construye sobre la arquitectura Mixture of Experts de Qwen4-35B-A3B, con 35B de parametros totales y 3B activos por token, lo que reduce el coste computacional de inferencia frente a un modelo denso de tamano equivalente. Se distribuye en formato GGUF cuantizado con imatrix, un metodo de cuantizacion que optimiza la asignacion de bits por capa usando una matriz de importancia calibrada con datos de muestra.

No se han publicado en la informacion disponible detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de tecnicas como RLHF o DPO durante el ajuste fino. La innovacion tecnica destacada en la model card es el enrutamiento dinamico de razonamiento integrado en la plantilla de chat: el modelo decide automaticamente entre modo rapido (sin razonamiento) y modo profundo (con etiquetas think) segun el tipo de consulta, y el usuario puede forzar manualmente el modo ON/OFF via API o LM Studio. El adaptador multimodal mmproj emplea un proyector CLIP para la lectura de imagenes.

## Capacidades

- Generacion de texto tecnico especializado en ciberseguridad, con respuestas sin recusas genericas ni filtros moralistas.
- Auditoria estatica de codigo (SAST) orientada a vulnerabilidades del OWASP Top 10: inyeccion SQL, XSS, SSRF, deserializacion y RCE.
- Simulacion de red team y pentesting: estructuracion de pruebas de intrusion, enumeracion, validacion de fallos y creacion de scripts de auditoria etica.
- Defensa blue team: generacion de reglas SIEM, YARA y Sigma, analisis forense de logs y hardening de entornos Linux y Windows.
- Ingenieria inversa y analisis de scripts: desofuscacion de payloads en PowerShell, Base64, Python y C/Assembly en entornos controlados.
- Vision multimodal mediante el adaptador mmproj: analisis de capturas de pantalla, diagramas de arquitectura de red y flujos tecnicos.
- Modo de razonamiento hibrido automatico con etiquetas think, activado para tareas de seguridad, hacking, programacion y analisis de vulnerabilidades.
- Multilingue nativo en portugues, ingles y espanol.
- Identidad y prefijo operacional del modelo: "nks1097 [Ciberseguranca]: ".
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explicitamente; el modo de razonamiento extendido sugiere capacidad de multi-step reasoning, pero no se documenta formalmente.

## Casos de uso

- Auditoria de codigo en pipelines de CI/CD: el modelo puede analizar diffs y ficheros fuente en busca de patrones vulnerables (SQLi, XSS, SSRF) gracias a su contexto de hasta 1M tokens, lo que permite revisar repositorios completos o multiples ficheros en una sola pasada.
- Operaciones de SOC y respuesta a incidentes: analisis forense de logs extensos y generacion de reglas SIEM, YARA y Sigma adaptadas al entorno del cliente, aprovechando la ventana de contexto larga para correlacionar eventos de multiples fuentes.
- Ejercicios de red team autorizados: generacion de scripts de enumeracion, validacion de fallos y documentacion de hallazgos en entornos de laboratorio o con autorizacion explicita, con respuestas tecnicas sin recusas genericas.
- Hardening de sistemas Linux y Windows: revision de configuraciones, propuesta de politicas de seguridad y generacion de scripts de endurecimiento, con razonamiento extendido activado automaticamente para tareas de programacion.
- Ingenieria inversa y analisis de malware en sandbox: desofuscacion de payloads en PowerShell, Base64, Python y C/Assembly, con el modo profundo activado para maximizar la precision en tareas de analisis.
- Analisis de diagramas de red y capturas de pantalla: el adaptador mmproj permite interpretar diagramas de arquitectura y capturas de herramientas de seguridad para documentar superficies de ataque o revisar configuraciones visuales.
- Formacion y documentacion tecnica en portugues, ingles y espanol: generacion de material didactico y guias de seguridad para equipos multilingues.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni evaluaciones especificas de ciberseguridad (como CyberSecEval o CWE-Bench).

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 36,0 GB para el fichero GGUF principal; el adaptador mmproj anade unos 902 MB (aproximadamente 1 GB adicional).
- GPU recomendadas: la model card indica 24 GB+ de VRAM o 32-48 GB de RAM en modo CPU/offload hibrido MoE. No se especifican modelos concretos de GPU.
- Cabe en GPU de consumo: si, en GPUs con 24 GB o mas de VRAM (por ejemplo, RTX 4090) con offload parcial, o en configuracion hibrida CPU+GPU con 32-48 GB de RAM del sistema.
- Opciones de despliegue: Ollama (via `ollama run hf.co/nks1097/nks1097_CiberSeguranca_35B_Sem_Censura` o Modelfile local), LM Studio (boton de apertura directa o busqueda por ID), llama.cpp (llama-cli con --mmproj para vision).
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| nks1097_CiberSeguranca_35B_Sem_Censura | 35B totales / 3B activos (MoE) | 1.048.576 tokens | Apache-2.0 | GGUF | Hugging Face, Ollama, LM Studio |
| Qwen/Qwen4-35B-A3B (modelo base) | 35B totales / 3B activos (MoE) | No disponible en la informacion | Apache-2.0 | No disponible | Hugging Face |
| Alternativas especializadas en ciberseguridad de 35B MoE | No disponible | No disponible | No disponible | No disponible | No disponible |

El unico comparable directo identificable en la informacion proporcionada es el modelo base Qwen/Qwen4-35B-A3B, del que hereda arquitectura, licencia y tamano. No se dispone de datos de rendimiento comparativo entre el ajuste fino y el base, ni de otros modelos especializados en ciberseguridad de la misma categoria en la informacion disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion proporcionada; al tratarse de un ajuste fino sin filtros de rechazo, puede producir contenido ofensivo o instrucciones de ataque si se usa sin supervision.
- Riesgo de alucinacion: no se documenta evaluacion especifica; el modo de razonamiento extendido puede reducir errores en tareas complejas, pero no hay datos que lo confirmen.
- Limitaciones de contexto o idioma: el contexto declarado de 1M tokens no esta validado con benchmarks publicados; el soporte multilingue se limita a portugues, ingles y espanol.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero la model card recomienda usos educativos, auditorias autorizadas y pentesting defensivo; el uso ofensivo sin autorizacion queda fuera del proposito declarado y puede tener implicaciones legales.
- Caveat para produccion: el modelo esta orientado a investigacion y entornos controlados; su comportamiento sin filtros de rechazo requiere supervision humana y politicas de uso aceptable en despliegues productivos.
- El nivel de cuantizacion del fichero GGUF no esta especificado en la model card, lo que dificulta estimar la perdida de calidad frente a los pesos originales.
- El proyector multimodal mmproj anade una dependencia adicional (aproximadamente 1 GB) para las capacidades de vision.

## Enlaces

- Hugging Face: https://huggingface.co/nks1097/nks1097_CiberSeguranca_35B_Sem_Censura
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Ollama (ejecucion directa): `ollama run hf.co/nks1097/nks1097_CiberSeguranca_35B_Sem_Censura`
- LM Studio (apertura directa): lmstudio://open_from_hf?model=nks1097/nks1097_CiberSeguranca_35B_Sem_Censura
- Paper, blog o repositorio adicional: no disponible en la informacion proporcionada.
