# vyogotech/Vyogo-Coder-Nitro-26B-A5B-GGUF

## Resumen

Vyogo-Coder Nitro 26B-A5B es un modelo de lenguaje especializado en programación para el ecosistema Frappe Framework (v16 y v17), ERPNext, bases de datos MariaDB y PostgreSQL, y las herramientas CLI asociadas (bench, frappectl). Lo desarrolla Vyogo Technologies y se distribuye como fine-tune del modelo base thinkingmachines/Inkling-2-Mini, que es de licencia Apache 2.0; el modelo resultante se publica bajo Elastic License 2.0. Su propósito es resolver tareas de agente de código dentro de entornos Frappe/ERPNext con alta fidelidad a las APIs reales del framework, evitando alucinaciones sobre métodos obsoletos.

La arquitectura es un Mixture-of-Experts disperso con 128 expertos y un patrón de bucle (looped MoE), con 26.400 millones de parámetros totales, 3.400 millones activos y 5.400 millones efectivos. Soporta de forma nativa una ventana de contexto de hasta 1 millón de tokens y capacidades multimodales de visión, lo que le permite analizar capturas de pantalla de interfaces Desk, formularios y trazas de error.

El modelo se publica principalmente en formato GGUF cuantizado (Q4_K_M y Q8_0), con un adaptador LoRA en F16 y un proyector visual BF16. Está pensado para ejecutarse localmente en equipos Apple Silicon de 24-32 GB, GPUs de 24 GB y estaciones de trabajo de 40 GB o más, integrándose con llama.cpp, Colibri y el IDE OpenCode. La relevancia actual radica en su enfoque vertical: no es un modelo generalista, sino un especialista afinado con SFT y DPO sobre datos curados de Frappe/ERPNext.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) disperso con 128 expertos, patrón looped |
| Parámetros totales | 26.400 millones (26,4B) |
| Parámetros activos | 3.400 millones (3,4B); 5.400 millones efectivos (5,4B) |
| Longitud de contexto | 1.000.000 de tokens (nativo); configuración de ejemplo con 131.072 tokens |
| Tipos de cuantización | Q4_K_M, Q8_0; adaptador LoRA en F16; proyector visual BF16 |
| Idiomas soportados | No disponible |
| Licencia | Elastic License 2.0 (ELv2) para los pesos afinados; modelo base Apache 2.0 |
| Formato de pesos | GGUF (Q4_K_M, Q8_0, LoRA F16, mmproj BF16); adaptador PEFT safetensors |
| Modelo base | thinkingmachines/Inkling-2-Mini |
| Parámetros entrenables (LoRA) | 405.110.784 (405,1M) |
| Tamaño del repositorio | 254,2 GB |

## Arquitectura y entrenamiento

El modelo parte de una arquitectura Mixture-of-Experts dispersa con 128 expertos y un diseño de bucle que produce 3,4B de parámetros activos y 5,4B efectivos sobre un total de 26,4B. El fine-tune se aplicó mediante LoRA sobre las proyecciones q/k/v/o, o_proj.gate_proj y las pilas 3D gate_up_proj y down_proj de los 128 expertos MoE, con un total de 405,1M de parámetros entrenables. El adaptador DPO se publica como PEFT safetensors con r=16 y alpha=32.

El entrenamiento se estructuró en dos etapas. La primera, SFT sobre los 128 expertos completos, utilizó 10.229 filas curadas de Frappe v16/v17, ERPNext, MariaDB/PostgreSQL, CLI de Frappe (bench y frappectl) y ejemplos nativos de tool calling para OpenCode, con 2,0 épocas y sin fuga de evaluación sobre 300 prompts reservados. La segunda etapa aplicó DPO contrastivo con 2.688 pares de preferencia (1.013 de ellos de tool calling) para eliminar APIs obsoletas como FrappeTestCase, fugas de RBAC en get_all, cuelgues de bench new-app interactivo, fugas de db.commit() en tests y trampas de gaslighting. La exportación se hizo mediante fusión limpia en BF16, conversión con convert_hf_to_gguf.py y cuantización con llama-quantize, incluyendo una plantilla de chat parcheada con effort=0.0 por defecto para evitar truncamientos por sobre-razonamiento.

## Capacidades

- Generación de código específico para Frappe Framework v16 y v17 y ERPNext, con conocimiento de las APIs vigentes y las deprecadas.
- Consultas y operaciones sobre MariaDB y PostgreSQL en el contexto de ERPNext.
- Tool calling y function calling nativo, con soporte para el protocolo de OpenCode.
- Razonamiento agéntico multi-paso para tareas de streaming en IDE (OpenCode Streaming Agentic Gate).
- Capacidades multimodales de visión: análisis de capturas de pantalla de UI, formularios Desk y trazas de error mediante el proyector mmproj BF16.
- Modo de razonamiento opcional: la plantilla de chat usa effort=0.0 por defecto y permite activar reasoning_effort="high".
- Generación de código Python validada sintácticamente (Python AST Validity del 100% en la puerta de 58 ítems).
- Resistencia al gaslighting y a premisas falsas (0% de fallo en 8 trampas de premisa falsa).
- Soporte de CLI de Frappe (bench, frappectl) y scaffolding determinista mediante servidor MCP incluido.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Desarrollo de aplicaciones Frappe/ERPNext: el modelo genera DocTypes, controladores Python, hooks y parches con APIs vigentes de la v16/v17, evitando métodos obsoletos gracias al entrenamiento DPO contra APIs deprecadas.
- Agente de código en IDE (OpenCode): se integra con llama-server en el puerto 8080 y el preset incluido, permitiendo autocompletado, refactorización y ejecución de herramientas dentro del flujo de trabajo del desarrollador con contexto de 128K o más.
- Depuración de trazas de error: gracias al proyector visual, el modelo puede analizar capturas de pantalla de tracebacks y formularios Desk para localizar la causa del fallo y proponer una corrección.
- Migración y mantenimiento de ERPNext: con 1M de tokens de contexto nativo, puede procesar grandes volúmenes de código y esquemas de base de datos para planificar migraciones entre versiones de Frappe.
- Generación y validación de tests: el DPO eliminó las fugas de db.commit() en tests, por lo que el modelo produce tests con patrones correctos de aislamiento transaccional.
- Asistencia en consultas SQL sobre MariaDB/PostgreSQL: traduce requisitos de negocio a consultas SQL y las revisa frente a problemas de RBAC y fugas de permisos en get_all.
- Scaffolding automatizado de aplicaciones Frappe: el servidor MCP frappe_scaffold_mcp.py incluido permite generar estructuras de proyecto deterministas sin dependencias externas.
- Atención al cliente técnica sobre ERPNext: puede gestionar conversaciones multi-turno con contexto largo y consultar la documentación del framework para responder dudas de configuración.

## Benchmarks y rendimiento

Resultados publicados por el autor con Q4_K_M, temperatura 0 y postprocess=None:

| Benchmark | Vyogo-Coder Nitro (Q4_K_M) | Vyogo-Coder 25B Dense (R8c) | Modelo base stock (Q4_K_M) |
|---|---|---|---|
| Frappe SWE-Bench (Python/SQL/CLI cerrado) | 81,25% (13/16) | 66,7% (12/18) | 25,0% |
| Vyogo 58-Item Adversarial Grounding (max_tokens=1024) | 77,59% (45/58) | — | 24,1% (14/58) |
| Vyogo 58-Item Adversarial Grounding (max_tokens=4096) | 77,59% (45/58) | — | 24,1% (14/58) |
| OpenCode Streaming Agentic Gate (12 casos) | 91,7% (11/12) | — | 50,0% (6/12) |
| Python AST Validity (puerta de 58 ítems) | 100,0% (14/14) | — | 42,9% |
| Gaslighting Resistance (trampas de premisa falsa) | 0,0% de fallo (0/8) | — | — |
| Truncamientos (techos de 1024 y 4096) | 0/58 | — | 35/58 |
| Fugas de markup de herramientas y db.commit() en tests | 0/58 | — | — |

No se han publicado resultados en benchmarks generalistas como MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 17,5 GB para Q4_K_M (16,3 GiB) y 27,8 GB para Q8_0 (25,9 GiB), más 642 MB del proyector visual si se usa visión.
- GPU recomendadas: RTX 4090 (24 GB) para Q4_K_M; A100, H100 o estaciones de trabajo con 40 GB o más para Q8_0; Apple Silicon de 24-32 GB para Q4_K_M y de 48-64 GB para Q8_0.
- Cabe en GPU de consumo: sí, Q4_K_M en GPUs de 24 GB como la RTX 4090 y en Macs Apple Silicon de 24-32 GB.
- Opciones de despliegue: llama.cpp (llama-server, versión b12611 o superior), Colibri en macOS, OpenCode como IDE cliente; el adaptador LoRA se carga con llama-server --lora.
- Latencia y throughput: no disponibles en la información proporcionada. La configuración de ejemplo usa -ngl 99, -fa on y -c 131072 con servidor compatible con OpenAI en el puerto 8080.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Vyogo-Coder Nitro 26B-A5B | 26,4B totales / 3,4B activos (MoE) | 1M tokens nativo | Frappe SWE-Bench 81,25%; OpenCode Agentic 91,7% | Elastic 2.0 | GGUF en Hugging Face |
| Vyogo-Coder 25B Dense (R8c) | 25B densos | No disponible | Frappe SWE-Bench 66,7% | No disponible | Línea Vyogo-Coder |
| Vyogo-Coder Ristretto 3B | 3B | No disponible | No disponible | No disponible | Línea Vyogo-Coder (ultracompacto) |
| thinkingmachines/Inkling-2-Mini (base) | No disponible | No disponible | Frappe SWE-Bench 25,0%; OpenCode Agentic 50,0% | Apache 2.0 | Hugging Face |

La comparativa se limita a la propia línea Vyogo-Coder y al modelo base, ya que la información proporcionada no incluye datos de otros modelos de código de tamaño similar.

## Limitaciones y advertencias

- Especialización estrecha: el modelo está afinado para Frappe/ERPNext y su ecosistema; su rendimiento en tareas generales de código fuera de ese dominio no está documentado y podría ser inferior al de modelos generalistas.
- Idiomas soportados no especificados: no hay información sobre capacidades multilingües, por lo que se recomienda validar el comportamiento en castellano antes de usarlo en producción.
- Riesgo de alucinación: aunque el DPO redujo APIs obsoletas y trampas de premisa falsa, sigue siendo un modelo de lenguaje y puede generar código sintácticamente válido pero semánticamente incorrecto; se recomienda validación con tests.
- Licencia Elastic 2.0: restringe ciertos usos comerciales, como ofrecer el software como servicio gestionado; es necesario revisar los términos antes de un despliegue comercial. El modelo base es Apache 2.0, pero los pesos derivados quedan bajo ELv2.
- Contexto nativo de 1M de tokens: la configuración de ejemplo usa 131.072 tokens; ventanas mayores implican un consumo de memoria considerable y posible degradación de la calidad.
- Dependencia de la versión de llama.cpp: requiere la versión b12611 o superior para el correcto funcionamiento de la plantilla de chat y el tool calling.
- Tamaño del repositorio de 254,2 GB: la descarga completa es pesada; conviene descargar solo el archivo GGUF necesario.
- Datos de benchmarks limitados al dominio Frappe: no hay resultados en MMLU, HumanEval o GSM8K que permitan comparar con modelos generalistas.

## Enlaces

- Hugging Face: https://huggingface.co/vyogotech/Vyogo-Coder-Nitro-26B-A5B-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Licencia Elastic 2.0: https://huggingface.co/vyogotech/Vyogo-Coder-Nitro-26B-A5B-GGUF/blob/main/LICENSE
- Presets de IDE y servidor MCP: https://huggingface.co/vyogotech/Vyogo-Coder-Nitro-26B-A5B-GGUF/tree/main/ide-presets
- Informes de evaluación: https://huggingface.co/vyogotech/Vyogo-Coder-Nitro-26B-A5B-GGUF/tree/main/eval_reports
- Sumas de verificación SHA-256: https://huggingface.co/vyogotech/Vyogo-Coder-Nitro-26B-A5B-GGUF/blob/main/SHA256SUMS.txt
