# tekneenes/Agent-Bilge-9B-v1

## Resumen

Agent-Bilge-9B-v1 es un ajuste fino (fine-tune) especializado en llamada a funciones (function calling) y uso de herramientas bajo el protocolo MCP, construido sobre el modelo base BILGEM-AI/Bilge-9B-base de TÜBİTAK BİLGEM. Lo publica el desarrollador independiente tekneenes como release comunitario, sin afiliación oficial con el organismo turco. El modelo resuelve el problema de la generación fiable de JSON estructurado para invocar herramientas en turco e inglés, un nicho poco cubierto por los modelos abiertos centrados en inglés.

Técnicamente es un transformer decoder-only de la familia Qwen3 (clase Qwen3ForCausalLM) con 9.031.693.312 parámetros en bfloat16. El entrenamiento combina una fase principal de SFT sobre 30.512 ejemplos verificados en JSON (13,22 millones de tokens) y una segunda fase de calibración de relevancia de herramientas con 3.000 ejemplos, orientada a que el modelo sepa cuándo no debe invocar ninguna herramienta.

Su relevancia actual radica en que es el primer fine-tune abierto sobre Bilge-9B-base orientado a tool calling, con esquema JSON compatible con Hermes/Qwen3 y soporte declarado para vLLM, Ollama, LM Studio, n8n, LangChain y clientes MCP. Iguala a modelos como xLAM-2-8B, Hermes-3-8B, Qwen3-8B y Qwen2.5-7B-Instruct en la métrica de llamadas a herramienta correctas (11/13) de su propio benchmark de 15 escenarios.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3ForCausalLM) |
| Parámetros totales | 9.031.693.312 (9,03 B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrenamiento con max_length=2048) |
| Tipos de cuantización | bf16 nativo; GGUF Q4_K_M (~5,15 GiB) y Q8_0 (~8,94 GiB) |
| Idiomas soportados | turco (tr) e inglés (en) |
| Licencia | bilge-community-1.0 (license: other) |
| Formato de pesos | safetensors (repo de 18,1 GB); GGUF en repo aparte |

## Arquitectura y entrenamiento

El modelo parte de Bilge-9B-base, un transformer decoder-only de la familia Qwen3 con 9,03 mil millones de parámetros. Sobre esa base se aplica un pipeline de dos etapas en bfloat16 puro. La etapa 1 es un SFT de tool calling con LoRA de r=128 y alpha=256 sobre 30.512 ejemplos únicos verificados en JSON (29.712 de entrenamiento y 800 de validación), con batch de 32, learning rate 8e-5, longitud máxima de 2048 y 929 pasos, ejecutado en una NVIDIA A100 de 80 GB durante 143,9 minutos. La pérdida de validación final es 0,3699 y la precisión de token del 90,31% sobre 13,22 millones de tokens.

La etapa 2 es una calibración de relevancia sin herramienta: 3.000 ejemplos (1.800 de repetición de llamadas y 1.200 negativos donde se proporciona el bloque de herramientas pero se espera una respuesta en texto plano), con LoRA de r=32 y learning rate 3e-5 durante 13,9 minutos. El adaptador resultante se fusiona en un checkpoint bf16 autónomo. La composición del dataset de la etapa 1 mezcla atasoglu/turkish-function-calling-20k (18.000 ejemplos), Tuguberk/turkish-hermes-function-calling (3.512), cisimcik/turkish-chat-max-25k (6.000) y m-a-p/CodeFeedback-Filtered-Instruction (3.000). El formato de llamada sigue el esquema JSON estándar de Hermes/Qwen3 con bloques de herramientas y de llamada, y el modelo emplea etiquetas think en su plantilla de chat.

## Capacidades

- Generación de texto conversacional en turco e inglés con plantilla de chat propia.
- Llamada a funciones y uso de herramientas con emisión de JSON válido y verificación de tipos de argumento (str, int, float, bool, enum).
- Soporte de llamadas paralelas a varias herramientas en un mismo turno.
- Integración con el protocolo MCP y con el esquema de herramientas de Hermes/Qwen3.
- Calibración de relevancia: decide cuándo no debe invocar ninguna herramienta y responde en texto plano.
- Generación de código e instrucciones técnicas, heredada del dataset CodeFeedback.
- Razonamiento multi-paso orientado a agentes, con terminación limpia de secuencia (EOS) en los 15 escenarios de su benchmark.
- Capacidades multilingües limitadas a turco e inglés.

## Casos de uso

- Agentes MCP en producción: el modelo emite bloques de llamada JSON compatibles con clientes MCP y con el parser hermes de vLLM, lo que permite conectarlo a servidores de herramientas sin capa de adaptación adicional.
- Automatización de atención al cliente en turco: gestiona conversaciones multi-turno y decide entre responder directamente o invocar herramientas como consulta de pedidos o estado de cuenta, gracias a la etapa de calibración de relevancia.
- Orquestación de pipelines con n8n o LangChain: su formato de salida JSON verificado encaja en nodos de agente que esperan argumentos tipados y enums.
- Asistentes de código en IDE: el entrenamiento con CodeFeedback le permite generar instrucciones técnicas y llamadas a herramientas de compilación o test dentro de flujos de CI/CD.
- Despliegue local en estaciones de trabajo: las builds GGUF Q4_K_M (~5,15 GiB) y Q8_0 (~8,94 GiB) permiten ejecutarlo en Ollama o LM Studio en equipos de consumo para prototipado de agentes.
- Extracción estructurada de datos: puede transformar peticiones en lenguaje natural en objetos JSON con tipos validados, útil para formularios, reservas o consultas a API internas.
- Evaluación de agentes en entornos turco-parlantes: sirve como referencia abierta para comparar pipelines de tool calling donde los modelos anglófonos rinden peor.

## Benchmarks y rendimiento

El autor publica un benchmark propio de 15 escenarios (8 de herramienta única en turco, 2 de doble herramienta en paralelo, 3 de MCP en inglés y 2 negativos sin herramienta), evaluado en bfloat16 con decodificación greedy y verificación estricta de esquema JSON y tipos.

| Modelo | Global (15) | Llamadas (13) | TR única (8) | TR paralela (2) | EN MCP (3) | Sin herramienta (2) | EOS limpio |
|---|---|---|---|---|---|---|---|
| Salesforce/Llama-xLAM-2-8b-fc-r | 13/15 (86,7%) | 11/13 | 7/8 | 1/2 | 3/3 | 2/2 | 15/15 |
| NousResearch/Hermes-3-Llama-3.1-8B | 13/15 (86,7%) | 11/13 | 7/8 | 1/2 | 3/3 | 2/2 | 15/15 |
| Qwen/Qwen3-8B (sin thinking) | 13/15 (86,7%) | 11/13 | 7/8 | 1/2 | 3/3 | 2/2 | 15/15 |
| Qwen/Qwen2.5-7B-Instruct | 13/15 (86,7%) | 11/13 | 7/8 | 1/2 | 3/3 | 2/2 | 15/15 |
| tekneenes/Agent-Bilge-9B-v1 | 12/15 (80,0%) | 11/13 | 7/8 | 1/2 | 3/3 | 1/2 | 15/15 |
| atasoglu/Turkish-Llama-3-8B-function-calling | 2/15 (13,3%) | 0/13 | 0/8 | 0/2 | 0/3 | 2/2 | 13/15 |
| tekneenes/RaceOfTech-Bilge-9B-Instruct-v1 | 2/15 (13,3%) | 0/13 | 0/8 | 0/2 | 0/3 | 2/2 | 15/15 |
| BILGEM-AI/Bilge-9B-base (base crudo) | 2/15 (13,3%) | 0/13 | 0/8 | 0/2 | 0/3 | 2/2 | 9/15 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada en bf16: aproximadamente 18 GB solo para pesos, más overhead de activaciones y caché KV; se recomienda una GPU de 24 GB o superior.
- GPU de referencia del entrenamiento: NVIDIA A100 de 80 GB.
- GPU recomendadas para inferencia en bf16: A100 80 GB, H100, L40S o RTX 4090 (24 GB, con margen ajustado).
- En GPU de consumo: la versión GGUF Q4_K_M (~5,15 GiB) cabe en GPUs de 8 GB; la Q8_0 (~8,94 GiB) requiere 12 GB o más.
- Opciones de despliegue: vLLM con `--tool-call-parser hermes`, TGI, Ollama y LM Studio mediante las builds GGUF, y transformers con `device_map="auto"` y `dtype=torch.bfloat16`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tool calling (13) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Agent-Bilge-9B-v1 | 9,03 B | no disponible | 11/13 | bilge-community-1.0 | Hugging Face (safetensors y GGUF) |
| Qwen3-8B | 8 B | no disponible | 11/13 | Apache 2.0 (según el modelo original) | Hugging Face |
| Hermes-3-Llama-3.1-8B | 8 B | no disponible | 11/13 | Llama 3.1 Community | Hugging Face |
| xLAM-2-8B-fc-r | 8 B | no disponible | 11/13 | no disponible | Hugging Face |

## Limitaciones y advertencias

- El benchmark es propio del autor, con 15 escenarios y sin validación externa; los resultados deben tomarse como indicativos y no como evaluación independiente.
- El modelo falla en 1 de los 2 escenarios negativos sin herramienta, por lo que puede invocar herramientas cuando no procede en entradas ambiguas.
- Solo cubre turco e inglés; no hay evidencia de rendimiento en castellano ni en otros idiomas.
- La longitud de contexto no está declarada y el entrenamiento usó max_length=2048, lo que limita conversaciones y documentos largos.
- Riesgo de alucinación en argumentos de herramientas y en respuestas factuales, habitual en modelos de 9 B sin verificación externa.
- La licencia bilge-community-1.0 es de tipo "other" con enlace a bilge.gov.tr/license; es imprescindible revisar sus términos antes de un uso comercial.
- El autor declara no estar afiliado ni respaldado por TÜBİTAK BİLGEM, lo que afecta a soporte y garantías.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que carece de validación de la comunidad.
- No se han publicado métricas de latencia, throughput ni consumo de memoria en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tekneenes/Agent-Bilge-9B-v1
- Adaptador LoRA: https://huggingface.co/tekneenes/Agent-Bilge-9B-v1-LoRA
- Builds GGUF: https://huggingface.co/tekneenes/Agent-Bilge-9B-v1-GGUF
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Modelo hermano general y de código: https://huggingface.co/tekneenes/RaceOfTech-Bilge-9B-Instruct-v1
- Modelo hermano de ciberseguridad: https://huggingface.co/tekneenes/CyberSec-Bilge-9B-v1
- Licencia Bilge: https://bilge.gov.tr/license
- Dataset atasoglu/turkish-function-calling-20k: https://huggingface.co/datasets/atasoglu/turkish-function-calling-20k
- Dataset Tuguberk/turkish-hermes-function-calling: https://huggingface.co/datasets/Tuguberk/turkish-hermes-function-calling
- Dataset cisimcik/turkish-chat-max-25k: https://huggingface.co/datasets/cisimcik/turkish-chat-max-25k
- Dataset m-a-p/CodeFeedback-Filtered-Instruction: https://huggingface.co/datasets/m-a-p/CodeFeedback-Filtered-Instruction
