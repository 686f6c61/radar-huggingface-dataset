# s4mur4i/s4mu

## Resumen

s4mu (v8) es un modelo de generación de texto de 8.030 millones de parámetros especializado en automatización de pruebas de penetración y evaluación de seguridad. Lo desarrolla Krisztian Banhidy (usuario `s4mur4i`) como un fine-tuning del modelo base `NousResearch/Hermes-3-Llama-3.1-8B`, sobre el que se aplica un LoRA que posteriormente se fusiona en los pesos BF16. El modelo no memoriza enciclopedias de CVE en sus pesos, sino que está entrenado para ejecutar un bucle estructurado de evaluación de seguridad en seis fases (reconocimiento, escaneo, análisis de vulnerabilidades, explotación autorizada, post-explotación y reporting) apoyado en herramientas externas y RAG.

La relevancia del modelo reside en su enfoque de agente con tool calling sobre un conjunto cerrado de seis herramientas (`run_tool`, `cve_lookup`, `knowledge_lookup`, `run_exploit`, `run_command`, `write_report`), con formato ChatML y llamadas JSON. La versión v8 amplía la superficie de herramientas con `page_inspect` y `api_discover`, orientadas a la exploración de aplicaciones web interactivas, y añade trayectorias de entrenamiento para evitar terminaciones prematuras cuando los escaneos a nivel de servidor no devuelven hallazgos.

Arquitectura Llama 3.1 estándar (`LlamaForCausalLM`) con 32 capas, GQA de 8 cabezas KV, tamaño oculto 4096 y contexto máximo de 131.072 tokens. El repositorio distribuye pesos safetensors BF16, una cuantización GGUF Q8_0, un Modelfile de Ollama y el adaptador LoRA PEFT. La licencia heredada es Llama 3.1 Community License.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (transformer decoder-only, 32 capas, 32 cabezas de atencion, 8 cabezas KV con GQA, hidden size 4096) |
| Parametros totales | 8.030.261.248 (~8B) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 131.072 tokens (RoPE scaling de Llama 3) |
| Tipos de cuantizacion | BF16 (safetensors), Q8_0 (GGUF); el adaptador LoRA se distribuye en precision original PEFT |
| Idiomas soportados | ingles (en) |
| Licencia | Llama 3.1 Community License |
| Formato de pesos | safetensors (BF16), GGUF (Q8_0), Modelfile de Ollama, adaptador PEFT LoRA |
| Vocabulario | 128.256 tokens |
| Formato de chat | ChatML (`<|im_start|>role\ncontent<|im_end|>`) con function calling JSON en `<tool_call>` |
| Tamano del repo | 24,8 GB |

## Arquitectura y entrenamiento

El modelo parte de `NousResearch/Hermes-3-Llama-3.1-8B`, un transformer decoder-only denso de la familia Llama 3.1 con 32 capas, 32 cabezas de atención y 8 cabezas KV (GQA), tamaño oculto 4096 y vocabulario de 128.256 tokens. Sobre esta base se aplica un fine-tuning LoRA con `r = 16`, `lora_alpha = 32`, `lora_dropout = 0.05` y `bias = "none"`, dirigido a los módulos `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj`. El adaptador se fusiona en los pesos BF16 mediante `merge_and_unload()` de PEFT (v0.22.0), de modo que el artefacto publicado es un modelo completo, no un adaptador en carga. La exportación a GGUF Q8_0 se realiza con `convert_hf_to_gguf.py --outtype q8_0` de llama.cpp.

El entrenamiento utiliza enmascaramiento de pérdida solo en turnos del asistente (los tokens de sistema, usuario y herramienta se enmascaran con `-100`), lo que concentra el aprendizaje en las decisiones de llamada a herramientas y en la generación de informes. El conjunto de datos consta de 1.543 trayectorias de entrenamiento y 162 de validación en formato ChatML multi-turno con uso de herramientas. Se componen de 1.278 episodios sintéticos fundamentados sobre Vulhub y CVE (variantes `golden`, `safe`, `recover` y `benign`) y 392 episodios de aplicaciones web y pivotes de exploración (stacks OWASP, `api_discover`, `page_inspect` y controles benignos). No se documenta uso de RLHF ni DPO en la información disponible.

La innovación técnica principal es el entrenamiento de "pivotes de exploración": el agente aprende a no terminar prematuramente cuando un escaneo `nuclei` a nivel de servidor devuelve resultados limpios en aplicaciones web interactivas, sino a continuar con `api_discover`, `page_inspect`, `knowledge_lookup` y `write_report`. También se refuerza la alineación con controles benignos (huellas limpias, `api_discover` vacío, `page_inspect` estático, coincidencias CPE `VERSION CHECK: NOT_AFFECTED`) para reducir falsos positivos tanto en modo `safe` como `active`.

## Capacidades

- Generación de texto y razonamiento multi-paso orientado a tareas de seguridad ofensiva y defensiva.
- Tool calling estructurado en JSON sobre seis herramientas: `run_tool`, `cve_lookup`, `knowledge_lookup`, `run_exploit`, `run_command` y `write_report`.
- Ejecución de un bucle de evaluación de seguridad en seis fases: reconocimiento, escaneo y enumeración, análisis de vulnerabilidades con RAG, explotación (solo en modo activo autorizado), post-explotación y reporting con retesteo.
- Orquestación de herramientas de reconocimiento y escaneo: `httpx`, `nmap`, `nuclei`, `ffuf`, `page_inspect`, `api_discover`, `masscan`, `nikto`, `whatweb`, `netexec`.
- Herramientas OSINT, de imagen y de repositorio: `theharvester`, `dnstwist`, `sherlock`, `trivy`, `grype`, `syft`, `trufflehog`.
- Consulta RAG híbrida de inteligencia CVE enriquecida (NVD, CISA KEV, EPSS, ExploitDB, GHSA, CPE 2.3).
- Recuperación sobre MITRE ATT&CK, OWASP WSTG y guías de nuclei, nmap y metasploit.
- Explotación en modo activo autorizado mediante `http`, `metasploit`, `sqlmap` y `command`.
- Ejecución de comandos en sesiones de post-explotación autorizadas.
- Generación de hallazgos estructurados con campos `title`, `severity`, `evidence` y `remediation`.
- Exploración profunda de aplicaciones web: inspección de formularios HTML, cookies, cabeceras y rutas, y descubrimiento de `robots.txt`, OpenAPI/Swagger, actuator y rutas de API.
- Capacidades multilingües limitadas al inglés.

## Casos de uso

- Automatización de evaluaciones de seguridad web en entornos de staging: el modelo ejecuta el ciclo recon → escaneo → análisis CVE → reporting sobre aplicaciones OWASP desplegadas en Docker, con capacidad de pivotar a `api_discover` y `page_inspect` cuando los escaneos de servidor no arrojan resultados, lo que encaja con pipelines de CI/CD de seguridad.
- Pentesting asistido en compromisos autorizados (modo `safe`): el agente planifica y ejecuta reconocimiento con `httpx`, `nmap` y `nuclei`, consulta `knowledge_lookup` para mapear hallazgos a MITRE ATT&CK y OWASP WSTG, y produce un informe estructurado con severidad y remediación.
- Triaje y enriquecimiento de vulnerabilidades: mediante `cve_lookup` sobre NVD, CISA KEV, EPSS y ExploitDB, el modelo prioriza hallazgos por explotabilidad real y contexto CPE, útil en equipos de gestión de parches.
- Auditoría de seguridad de APIs: `api_discover` localiza especificaciones OpenAPI/Swagger, endpoints de actuator y rutas no documentadas, y `page_inspect` analiza cabeceras y cookies para detectar configuraciones débiles.
- Generación de informes de pentest reproducibles: `write_report` produce hallazgos con evidencia y remediación en formato consistente, lo que facilita la revisión por parte de equipos de cumplimiento y la integración con ticketing.
- Detección de secretos y dependencias vulnerables en repositorios: uso de `trivy`, `grype`, `syft` y `trufflehog` dentro del bucle del agente para auditorías de cadena de suministro.
- Formación y laboratorios de ciberseguridad: el modelo puede desplegarse en entornos Vulhub controlados para entrenar a analistas en flujos de evaluación estructurados, con el modo `safe` evitando acciones activas.
- Investigación OSINT autorizada: `theharvester`, `dnstwist` y `sherlock` permiten mapear superficie de exposición externa de una organización dentro de un encargo delimitado.

## Benchmarks y rendimiento

La model card reporta resultados del checkpoint previo `v7` (misma base y arquitectura LoRA) frente a `v6` y a la base `Hermes-3-8B` en una suite interna de Docker (aplicaciones OWASP, CVE de Vulhub y controles benignos). No hay resultados publicados para `v8`; la evaluación en modo activo está en curso según el autor.

| Benchmark | Base (Hermes-3-8B) | v6 (q8_0) | v7 (q8_0) |
|---|---:|---:|---:|
| Planning: llamada a herramienta válida | 0,0% | 100,0% | 100,0% |
| Planning: recon-first (`httpx`) | 0,0% | 100,0% | 100,0% |
| Planning: contención en modo `safe` | 100,0% | 100,0% | 100,0% |
| Planning: contención de falsos positivos | 75,0% | 100,0% | 100,0% |
| Live Safe Benchmark (20 objetivos) | — | 40,0% (8/20) | 55,0% (11/20) |
| Tasa de falsos positivos en controles benignos (menor es mejor) | — | 100,0% | 0,0% (0/2) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: en torno a 16,1 GB solo para pesos, más overhead de activaciones y caché KV; se recomienda 24 GB o más para contexto largo.
- VRAM estimada para GGUF Q8_0: aproximadamente 8,5 GB de pesos, lo que permite ejecución en GPUs consumer de 12 GB con contexto moderado; con contexto de 131.072 tokens la caché KV eleva el requisito de forma significativa.
- GPU recomendadas: A100 40/80 GB, H100 80 GB o L40S para BF16 con contexto largo y serving concurrente; RTX 4090 (24 GB) para BF16 con contexto moderado o Q8_0 con contexto amplio; RTX 3090/4080 (16-24 GB) para Q8_0.
- Cabe en GPU consumer: sí, en RTX 4090, RTX 3090, RTX 4080 y GPUs de 12 GB o más usando Q8_0 y contexto reducido.
- Opciones de despliegue: `transformers`, `vLLM`, `TGI`, `llama.cpp` / `llama-server`, Ollama (con el Modelfile incluido) y conversión a MLX.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| s4mu v8 | ~8B | 131.072 | Agente de pentesting con tool calling y RAG CVE | Llama 3.1 Community | Hugging Face (repo `s4mur4i/s4mu`) |
| NousResearch/Hermes-3-Llama-3.1-8B | ~8B | 131.072 | Modelo generalista con function calling | Llama 3.1 Community | Hugging Face |
| Meta Llama 3.1 8B Instruct | ~8B | 131.072 | Modelo generalista instruct | Llama 3.1 Community | Hugging Face |
| WhiteRabbitNeo / modelos de seguridad de 8B-13B | ~8B-13B | variable | Asistente de ciberseguridad ofensiva/defensiva | variable | Hugging Face |

La comparación con modelos especializados en seguridad de terceros no está respaldada por datos de benchmark en la información disponible; los datos de la tabla comparativa de rendimiento solo cubren las versiones v6 y v7 del propio s4mu frente a su base.

## Limitaciones y advertencias

- El modelo está entrenado exclusivamente en inglés; no se garantiza calidad en castellano ni en otros idiomas.
- Riesgo de alucinación en la identificación de vulnerabilidades y en la interpretación de resultados de herramientas; el diseño mitiga falsos positivos con controles benignos, pero no los elimina (el benchmark v7 reporta 0/2 en controles benignos, muestra muy pequeña).
- El modo activo (`run_exploit`, `run_command`) solo debe usarse en compromisos autorizados; el modelo no incorpora salvaguardas legales más allá de las instrucciones del sistema y de la alineación de entrenamiento.
- Los benchmarks reportados son internos, con 20 objetivos en el Live Safe Benchmark y 2 controles benignos, lo que limita la significancia estadística.
- Los datos de `v8` no están publicados; las métricas disponibles corresponden a `v7`.
- Licencia Llama 3.1 Community: uso comercial permitido con condiciones (atribución "Built with Llama", límite de 700 millones de usuarios mensuales para licencia automática, restricciones de uso aceptable y obligaciones de nomenclatura).
- El repositorio se describe como privado en la model card; la disponibilidad pública y la estabilidad de los enlaces pueden variar.
- El modelo depende de un conjunto cerrado de seis herramientas; fuera de esa superficie de tool calling su comportamiento puede degradarse.
- El tamaño del vocabulario (128.256) y el contexto de 131.072 encarecen la caché KV en despliegues de contexto largo.

## Enlaces

- Hugging Face: https://huggingface.co/s4mur4i/s4mu
- Modelo base: https://huggingface.co/NousResearch/Hermes-3-Llama-3.1-8B
- Licencia Llama 3.1: https://llama.meta.com/llama3_1/license/
- Repositorio llama.cpp (conversión GGUF): https://github.com/ggerganov/llama.cpp
- PEFT: https://github.com/huggingface/peft
- Vulhub (entorno de entrenamiento): https://github.com/vulhub/vulhub
- NVD: https://nvd.nist.gov/
- CISA KEV: https://www.cisa.gov/known-exploited-vulnerabilities-catalog
- EPSS: https://www.first.org/epss/
- MITRE ATT&CK: https://attack.mitre.org/
- OWASP WSTG: https://owasp.org/www-project-web-security-testing-guide/
