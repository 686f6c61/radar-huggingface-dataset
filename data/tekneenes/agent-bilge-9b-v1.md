# tekneenes/Agent-Bilge-9B-v1

## Resumen

Agent-Bilge-9B-v1 es un ajuste fino especializado en llamada de funciones (function calling), uso de herramientas y MCP (Model Context Protocol) construido sobre BILGEM-AI/Bilge-9B-base, un modelo de 9.031 millones de parámetros con arquitectura Qwen3ForCausalLM desarrollado por TÜBİTAK BİLGEM. La publicación corre a cargo del usuario independiente tekneenes y no está afiliada oficialmente a TÜBİTAK BİLGEM. El modelo está orientado a turco e inglés y se distribuye en pesos BF16 fusionados.

El problema que resuelve es la ausencia de modelos open-weight capaces de emitir llamadas a herramientas fiables en turco: el modelo base sin ajustar obtiene 0/13 llamadas correctas en el benchmark del autor, mientras que esta versión alcanza 11/13 (84,6 %) en llamadas reales y 12/15 (80 %) en el cómputo global. Emplea el esquema JSON estándar de Hermes/Qwen3 con etiquetas `tools` y `tool_call`, compatible con vLLM (`--tool-call-parser hermes`), Ollama, LM Studio, n8n, LangChain y clientes MCP.

El entrenamiento se realizó íntegramente en `bfloat16` nativo mediante LoRA (r=128, alpha=256) en dos fases sobre 30.512 ejemplos verificados en JSON (13,22 M de tokens) más una etapa de calibración de relevancia de herramientas de 3.000 ejemplos, ejecutado en NVIDIA A100 de 80 GB. El repositorio ocupa 18,1 GB y la licencia es bilge-community-1.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (Qwen3ForCausalLM) |
| Parametros totales | 9.031.693.312 (9,03 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrenamiento con max_length=2048) |
| Tipos de cuantizacion | BF16 nativo; GGUF Q4_K_M (~5,15 GiB) y Q8_0 (~8,94 GiB) en repositorio separado |
| Idiomas soportados | turco (tr), inglés (en) |
| Licencia | bilge-community-1.0 (other) |
| Formato de pesos | safetensors (BF16 fusionado); GGUF en repo aparte |

## Arquitectura y entrenamiento

El modelo parte de BILGEM-AI/Bilge-9B-base, un transformer causal de la familia Qwen3 con 9.031 millones de parámetros. El ajuste se realizó en dos etapas con LoRA en `bfloat16` puro:

- **Etapa 1 (SFT principal de tool calling):** 30.512 ejemplos únicos verificados en JSON (29.712 de entrenamiento y 800 de validación), compuestos por 18.000 de `atasoglu/turkish-function-calling-20k`, 3.512 de `Tuguberk/turkish-hermes-function-calling`, 6.000 de `cisimcik/turkish-chat-max-25k` y 3.000 de `m-a-p/CodeFeedback-Filtered-Instruction`. Configuración LoRA r=128, alpha=256, batch=32, lr=8e-5, max_length=2048, 929 pasos, 143,9 minutos en A100 80 GB. Pérdida final de validación 0,3699 y precisión de token del 90,31 % sobre 13,22 M de tokens.
- **Etapa 2 (calibración de relevancia sin herramienta):** 3.000 ejemplos (1.800 de repetición de llamadas a herramienta y 1.200 negativos donde se proporcionan etiquetas `tools` pero se requiere respuesta en texto plano en turco), con LoRA r=32, lr=3e-5 y 13,9 minutos. Posteriormente se fusionó en un único modelo BF16.

La innovación técnica destacable es el uso del esquema Hermes/Qwen3 de etiquetas `tools` y `tool_call` con JSON estrictamente validado, lo que permite integración directa con parsers de tool calling de vLLM y con clientes MCP sin adaptadores adicionales.

## Capacidades

- Generación de texto conversacional en turco e inglés.
- Llamada de funciones y uso de herramientas con salida JSON estricta, incluyendo verificación de tipos de argumento (`str`, `int`, `float`, `bool`, `enum`).
- Llamadas paralelas a múltiples herramientas en una misma turno (escenario de doble herramienta evaluado en el benchmark).
- Integración con MCP (Model Context Protocol).
- Detección de relevancia: responde en texto plano cuando no se requiere llamar a ninguna herramienta, pese a recibir etiquetas `tools` en el prompt de sistema.
- Finalización limpia de secuencia (EOS) en 15/15 casos del benchmark.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido.

## Casos de uso

- **Atención al cliente en turco con backend de APIs:** el modelo emite bloques `tool_call` en JSON válido que un orquestador puede enrutar a consultas de pedidos, estado de cuentas o devoluciones, manteniendo respuestas en texto plano cuando la consulta no requiere herramienta.
- **Agentes MCP en pipelines de automatización:** al ser compatible con clientes MCP y con `--tool-call-parser hermes` en vLLM, se puede desplegar detrás de n8n o LangChain para flujos multi-paso con invocación de herramientas externas.
- **Asistentes de desarrollo para equipos turcoparlantes:** combinado con el dataset de instrucciones de código incluido en el entrenamiento, puede generar fragmentos de código y sugerir llamadas a funciones de una API interna descrita en las etiquetas `tools`.
- **Chatbots de soporte técnico con acceso a herramientas de diagnóstico:** el modelo decide cuándo consultar métricas o logs mediante herramientas y cuándo responder directamente, gracias a la etapa de calibración de relevancia.
- **Automatización de consultas estructuradas (clima, divisas, reservas):** las llamadas con argumentos tipados y enums permiten construir formularios dinámicos a partir de la salida JSON del modelo.
- **Evaluación y prototipado de agentes en turco:** sirve como referencia open-weight para comparar estrategias de tool calling frente a modelos más grandes, con pesos BF16 disponibles para reproducir el benchmark del autor.

## Benchmarks y rendimiento

El autor publica un benchmark propio de 15 escenarios (8 de herramienta única en turco, 2 de doble herramienta paralela en turco, 3 de MCP en inglés y 2 negativos sin herramienta), evaluado en BF16 nativo con `do_sample=False` y `repetition_penalty=1.0`, verificando esquema JSON y tipos de argumento.

| Modelo | Global (15) | Llamadas (13) | TR única (8) | TR paralela (2) | EN MCP (3) | Sin herramienta (2) | EOS limpio |
|---|---|---|---|---|---|---|---|
| Salesforce/Llama-xLAM-2-8b-fc-r | 13/15 (86,7 %) | 11/13 | 7/8 | 1/2 | 3/3 | 2/2 | 15/15 |
| NousResearch/Hermes-3-Llama-3.1-8B | 13/15 (86,7 %) | 11/13 | 7/8 | 1/2 | 3/3 | 2/2 | 15/15 |
| Qwen/Qwen3-8B (`enable_thinking=False`) | 13/15 (86,7 %) | 11/13 | 7/8 | 1/2 | 3/3 | 2/2 | 15/15 |
| Qwen/Qwen2.5-7B-Instruct | 13/15 (86,7 %) | 11/13 | 7/8 | 1/2 | 3/3 | 2/2 | 15/15 |
| tekneenes/Agent-Bilge-9B-v1 (este modelo) | 12/15 (80,0 %) | 11/13 | 7/8 | 1/2 | 3/3 | 1/2 | 15/15 |
| atasoglu/Turkish-Llama-3-8B-function-calling | 2/15 (13,3 %) | 0/13 | 0/8 | 0/2 | 0/3 | 2/2 | 13/15 |
| tekneenes/RaceOfTech-Bilge-9B-Instruct-v1 | 2/15 (13,3 %) | 0/13 | 0/8 | 0/2 | 0/3 | 2/2 | 15/15 |
| BILGEM-AI/Bilge-9B-base (base sin ajustar) | 2/15 (13,3 %) | 0/13 | 0/8 | 0/2 | 0/3 | 2/2 | 9/15 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- **VRAM para inferencia en BF16:** aproximadamente 18 GB de pesos, por lo que se necesitan alrededor de 20-22 GB de VRAM contando caché KV; encaja en una A100 40/80 GB, H100 o dos RTX 4090 en paralelo.
- **GGUF Q4_K_M (~5,15 GiB):** cabe en GPUs de consumo como RTX 3060 12 GB, RTX 4070 o RTX 4090, y en Apple Silicon con memoria unificada de 16 GB o más.
- **GGUF Q8_0 (~8,94 GiB):** requiere al menos 12 GB de VRAM o memoria unificada.
- **GPU recomendadas para producción:** A100 80 GB o H100 para BF16 con alto throughput; RTX 4090 para cuantización GGUF y uso local.
- **Opciones de despliegue:** vLLM con `--tool-call-parser hermes`, Ollama y LM Studio mediante los GGUF publicados, transformers con `device_map="auto"` y dtype `bfloat16`, además de text-generation-inference (el repo está marcado como compatible con endpoints).
- **Latencia y throughput:** no disponibles en la información proporcionada; el entrenamiento se ejecutó en 143,9 minutos sobre A100 80 GB con batch 32, pero no se reportan métricas de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Global benchmark (15) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Agent-Bilge-9B-v1 | 9,03 B | no disponible | 12/15 (80,0 %) | bilge-community-1.0 | HF (BF16, LoRA, GGUF) |
| Qwen3-8B | ~8 B | no disponible | 13/15 (86,7 %) | según Qwen | HF |
| Qwen2.5-7B-Instruct | ~7 B | no disponible | 13/15 (86,7 %) | según Qwen | HF |
| Hermes-3-Llama-3.1-8B | ~8 B | no disponible | 13/15 (86,7 %) | Llama 3.1 Community | HF |
| Llama-xLAM-2-8b-fc-r | ~8 B | no disponible | 13/15 (86,7 %) | según Salesforce | HF |
| Turkish-Llama-3-8B-function-calling | ~8 B | no disponible | 2/15 (13,3 %) | según Llama 3 | HF |

La comparativa se limita al benchmark propio del autor; no se dispone de resultados en benchmarks públicos para establecer una comparación independiente.

## Limitaciones y advertencias

- **Sesgos:** no se documentan análisis de sesgo en la información disponible; el entrenamiento se apoya en datasets de turco e inglés, por lo que el comportamiento fuera de esos idiomas no está garantizado.
- **Alucinación:** el modelo puede emitir llamadas a herramientas con argumentos plausibles pero incorrectos si el esquema de herramientas es ambiguo; se recomienda validación estricta de JSON en producción.
- **Contexto:** no se especifica la longitud máxima de contexto; el entrenamiento se realizó con `max_length=2048`, por lo que secuencias más largas pueden degradar la calidad de las llamadas.
- **Idioma:** soporte declarado solo para turco e inglés; otros idiomas no están cubiertos.
- **Licencia:** bilge-community-1.0 con enlace a https://bilge.gov.tr/license; es necesario revisar las condiciones antes de uso comercial, ya que no es una licencia permisiva estándar.
- **Afiliación:** publicación comunitaria de tekneenes, no afiliada ni respaldada oficialmente por TÜBİTAK BİLGEM.
- **Doble herramienta:** el modelo solo resuelve 1/2 escenarios de llamada paralela en el benchmark, igual que los modelos de referencia, pero conviene tenerlo en cuenta en flujos que requieran múltiples llamadas simultáneas.
- **Negativos sin herramienta:** 1/2 en el benchmark; puede emitir llamadas innecesarias cuando se proporcionan etiquetas `tools` en consultas que no las requieren.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tekneenes/Agent-Bilge-9B-v1
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Adaptador LoRA: https://huggingface.co/tekneenes/Agent-Bilge-9B-v1-LoRA
- Versiones GGUF: https://huggingface.co/tekneenes/Agent-Bilge-9B-v1-GGUF
- Modelo hermano (general y código): https://huggingface.co/tekneenes/RaceOfTech-Bilge-9B-Instruct-v1
- Modelo hermano (ciberseguridad): https://huggingface.co/tekneenes/CyberSec-Bilge-9B-v1
- Licencia: https://bilge.gov.tr/license
- Dataset: https://huggingface.co/datasets/atasoglu/turkish-function-calling-20k
- Dataset: https://huggingface.co/datasets/Tuguberk/turkish-hermes-function-calling
- Dataset: https://huggingface.co/datasets/cisimcik/turkish-chat-max-25k
- Dataset: https://huggingface.co/datasets/m-a-p/CodeFeedback-Filtered-Instruction
- Modelo comparable: https://huggingface.co/Salesforce/Llama-xLAM-2-8b-fc-r
- Modelo comparable: https://huggingface.co/NousResearch/Hermes-3-Llama-3.1-8B
- Modelo comparable: https://huggingface.co/Qwen/Qwen3-8B
- Modelo comparable: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Modelo comparable: https://huggingface.co/atasoglu/Turkish-Llama-3-8B-function-calling
