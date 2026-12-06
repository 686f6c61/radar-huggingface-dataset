# vyogotech/Vyogo-Coder-Mini-v1.1b-Ministral-3B-GGUF

## Resumen

Vyogo-Coder Mini v1.1b es un ajuste fino de `mistralai/Ministral-3-3B-Instruct-2512-BF16` orientado a tareas de programación y agentes sobre el ecosistema Frappe y ERPNext, publicado por Vyogo Technologies en formato GGUF. El modelo resuelve un problema acotado: permitir que desarrolladores de Frappeverse dispongan de un asistente de código autoalojado, sin coste por token, que funcione en portátiles de 8 a 16 GB de RAM. Se distribuye en dos cuantizaciones listas para usar, Q4_K_M (2,00 GiB) y Q8_0 (3,40 GiB), con 3.429.006.336 parámetros en sus pesos originales.

El entrenamiento se realizó sobre el mismo dataset de SFT multi-turno y Step-DPO con anclaje anti-alucinación que el modelo insignia de la familia, Vyogo-Coder v1.1b de 24B, cubriendo más de 25 aplicaciones del ecosistema Frappe. Además de su uso como asistente en IDE (VS Code, Continue, Cline, Ollama, llama.cpp), el autor lo posiciona como modelo borrador para decodificación especulativa del modelo de 24B, ya que ambos comparten el vocabulario Mistral Tekken de 131.072 tokens.

La relevancia actual del modelo es doble: por un lado, ofrece una alternativa de inferencia local para un nicho muy concreto (desarrollo ERP sobre Frappe) con métricas de evaluación publicadas en el repositorio; por otro, su licencia Elastic 2.0 permite uso interno gratuito pero prohíbe el revender como servicio gestionado, lo que condiciona su adopción en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Ministral-3-3B-Instruct-2512) |
| Parametros totales | 3.429.006.336 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens en la configuracion de despliegue recomendada (vocabulario Tekken de 131.072 tokens) |
| Tipos de cuantizacion | Q4_K_M (2,00 GiB) y Q8_0 (3,40 GiB); BF16 solo bajo acceso empresarial |
| Idiomas soportados | en (ingles) |
| Licencia | Elastic License 2.0 (ELv2) |
| Formato de pesos | GGUF (llama.cpp, Ollama); BF16 en canal empresarial |

## Arquitectura y entrenamiento

El modelo parte de Ministral-3-3B-Instruct-2512, un transformer decoder-only de 3B parámetros con tokenizador Mistral Tekken de 131.072 entradas. Sobre esa base, Vyogo Technologies aplicó un proceso de ajuste fino supervisado multi-turno (SFT) seguido de Step-DPO con anclaje anti-alucinación, empleando un dataset propio construido sobre más de 25 aplicaciones del ecosistema Frappeverse. La model card indica que los repositorios privados y de clientes quedaron excluidos del entrenamiento.

La innovación técnica más destacable no está en la arquitectura, sino en el empaquetado: se incluye una plantilla Jinja con llamadas a herramientas delimitadas por la etiqueta `[TOOL_CALLS]` de Mistral, que debe activarse con `--jinja` en llama.cpp, y se publica un servidor MCP (`serving/`) con la herramienta `load_skill` para proporcionar especificaciones CLI de `frappectl` en modo cerrado. Además, el modelo está diseñado para actuar como draft model en decodificación especulativa junto al modelo de 24B, al compartir vocabulario exacto.

## Capacidades

- Generación de código Python para el framework Frappe y ERPNext, con validación de sintaxis AST en las evaluaciones publicadas.
- Llamadas a herramientas (tool calling) mediante la plantilla Mistral `[TOOL_CALLS]`; la model card reporta cero fugas de marcado de herramientas en las suites de prueba.
- Uso como agente de codificación en IDE (VS Code, Continue, Cline) y en flujos multi-paso con herramientas MCP.
- Modo conversacional multi-turno con contexto de hasta 32.768 tokens en la configuración recomendada.
- Capacidad anti-alucinación y anti-sicofancia entrenada explícitamente (Step-DPO con anclaje).
- Soporte de decodificación especulativa como modelo borrador del flagship de 24B.
- Idiomas: únicamente inglés según la model card; no se declara soporte de castellano ni de otros idiomas.
- No se declaran capacidades de visión, audio ni modo de razonamiento extendido (thinking).

## Casos de uso

- Asistente de código en IDE para desarrolladores de Frappe/ERPNext: integrado vía Continue o Cline contra un `llama-server` local, genera y corrige controladores y hooks de Frappe sin enviar código a la nube, con 32.768 tokens de contexto para ficheros y trazas largas.
- Autocompletado y generación de scripts de migración en ERPNext: el ajuste sobre más de 25 apps Frappeverse permite producir parches y scripts de `bench` coherentes con las convenciones del framework, y la validación AST de las evaluaciones reduce el riesgo de código sintácticamente inválido.
- Agente CLI para `frappectl`: combinado con el servidor MCP incluido y la herramienta `load_skill`, resuelve escenarios de línea de comandos en modo cerrado; la model card reporta 5/13 y 7/13 en escenarios no vistos según cuantización, por lo que conviene usarlo con anclaje documental.
- Revisión de código en pipelines de CI: al ser un GGUF de 2 GiB ejecutable en CPU, puede desplegarse como paso de linting semántico o revisión de PRs en runners sin GPU, con coste por token nulo.
- Borrador para decodificación especulativa del modelo de 24B: emparejado en `llama-server` con `--model-draft`, acelera la inferencia del flagship al compartir el vocabulario Tekken de 131.072 tokens.
- Asistente interno autoalojado para equipos de soporte técnico de ERP: respuestas multi-turno sobre documentación interna, con la ventaja de que la licencia ELv2 permite uso interno gratuito y el modelo corre en portátiles de 8 a 16 GB.
- Despliegue en clúster con OpenShift AI/KServe: la imagen OCI publicada en GHCR (`ghcr.io/vyogotech/vyogo-coder-modelcar:mini-v1.1b-q4_k_m`) permite servir el modelo como ModelCar sin gestionar artefactos manualmente.

## Benchmarks y rendimiento

Datos publicados en la model card del autor (no verificados de forma independiente):

| Benchmark | Q4_K_M (2,00 GiB) | Q8_0 (3,40 GiB) |
|---|---|---|
| Conversacional retenido y anti-alucinación (40) | 36/40 (90,0%) | 32/40 (80,0%) |
| Frappe SWE-Bench zero-shot (30) | 12/30 (40,0%) | no disponible |
| Suite de humo CUDA GGUF en vivo (8 por cuantización) | 6/8 | 7/8 |
| Escenarios CLI `frappectl` no vistos (13, closed-book) | 5/13 (38,5%) | 7/13 (53,8%) |

En Frappe SWE-Bench Q4_K_M se reportan 30/30 AST de Python válidos, 0 tareas con bugs de Frappe v16 y 0 fugas de `frappe.db.commit()` en tests. No se han publicado resultados en benchmarks estándar como MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada: 4 GB o más para Q4_K_M; 6-8 GB para Q8_0 (según la model card, encaja en RTX 4050/4060, T4 y L4).
- CPU: cualquier portátil de 8-16 GB de RAM puede ejecutar Q4_K_M en CPU; Mac M1-M4 con memoria unificada también es un objetivo declarado.
- GPU recomendadas: RTX 4050/4060, T4, L4 para Q8_0; GPUs de 4 GB o más para Q4_K_M. No se mencionan A100 ni H100, innecesarias para este tamaño.
- Cabe en GPU de consumo: sí, en cualquier GPU con 4 GB o más de VRAM para Q4_K_M y 6-8 GB para Q8_0.
- Opciones de despliegue: llama.cpp (`llama-server` con `--jinja -fa on`), Ollama (`ollama run hf.co/...:Q4_K_M`), OpenShift AI/KServe con runtime `vyogo-coder-llamacpp` e imagen OCI ModelCar en GHCR.
- Parámetros de muestreo recomendados por el autor: `--temp 0.15 --min-p 0.01 --repeat-penalty 1.05`, contexto de 32.768 y `--n-gpu-layers 99`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Vyogo-Coder Mini v1.1b (3B) | 3,43B | 32.768 (recomendado) | Elastic 2.0 | GGUF | Ajuste específico Frappe/ERPNext; draft model del 24B |
| Vyogo-Coder v1.1b (24B, flagship) | 24B (base Devstral) | no disponible | Elastic 2.0 | GGUF | Misma familia, mejor rendimiento, requiere más VRAM |
| Ministral-3-3B-Instruct-2512 (modelo base) | 3B | no disponible | Apache 2.0 | BF16 | Base generalista sin ajuste Frappe; licencia más permisiva |
| Qwen2.5-Coder-3B (referencia de categoría) | 3B | no disponible | Apache 2.0 | safetensors, GGUF | Modelo de código generalista; no especializado en Frappe |

No se dispone de datos de benchmarks comparativos directos entre estos modelos en la información proporcionada; la comparación se limita a parámetros, licencia y formato.

## Limitaciones y advertencias

- Licencia Elastic 2.0: uso interno autoalojado gratuito, pero prohibido revender como servicio gestionado o alojado de terceros sin licencia comercial de Vyogo Technologies.
- Los pesos BF16, los derechos de servicio comercial y el ajuste fino personalizado requieren contacto directo con el autor.
- El modelo solo declara inglés; no hay evidencia de calidad en castellano ni en otros idiomas.
- Especialización estrecha: el ajuste está orientado a Frappe/ERPNext, por lo que su rendimiento en código generalista puede ser inferior al de modelos base de tamaño similar.
- Riesgo de alucinación presente pese al entrenamiento anti-alucinación; los resultados en escenarios CLI no vistos (38,5% en Q4_K_M) son bajos y el autor recomienda emparejarlo con el servidor MCP `load_skill` para anclaje documental.
- El contexto recomendado en los comandos de ejemplo es de 32.768 tokens, aunque el vocabulario Tekken es de 131.072 entradas; no se especifica la ventana máxima real del modelo base.
- Los benchmarks son autoinformados por el autor y se publican dentro del repositorio (`eval_reports/`), sin verificación independiente.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de adopción comunitaria.
- La fecha de creación del repositorio (2026-12-06) es posterior a la del modelo base citado; conviene verificar la procedencia y el linaje de los pesos antes de usarlo en producción.

## Enlaces

- Hugging Face: https://huggingface.co/vyogotech/Vyogo-Coder-Mini-v1.1b-Ministral-3B-GGUF
- Modelo base: https://huggingface.co/mistralai/Ministral-3-3B-Instruct-2512-BF16
- Modelo insignia de la familia (24B): https://huggingface.co/vyogotech/Vyogo-Coder-v1.1b-Devstral-24B-GGUF
- Modelo baseline v1 (24B): https://huggingface.co/vyogotech/Vyogo-Coder-v1-Devstral-24B-GGUF
- Imagen OCI ModelCar: ghcr.io/vyogotech/vyogo-coder-modelcar:mini-v1.1b-q4_k_m
- Contacto comercial y acceso a BF16: dev@vyogo.tech
- Licencia Elastic 2.0: https://www.elastic.co/licensing/elastic-license
