# ridloabelian/nusaagent-v2-qwen3-8b-mlx-4bit

## Resumen

NusaAgent-8B v2.0 (MLX 4-bit) es una cuantización en 4 bits para Apple Silicon del modelo NusaAgent-8B v2.0, un ajuste fino mediante LoRA de Qwen/Qwen3-8B orientado a orquestación de agentes, tool calling, MCP (Model Context Protocol) y defensa frente a inyección indirecta de prompts, con especial énfasis en el idioma indonesio. Lo publica el usuario ridloabelian dentro del ecosistema NusaStack, una suite de IA soberana para Indonesia.

El modelo se distribuye en formato MLX affine safetensors con cuantización de 4 bits y grupo de 64, pensado para ejecutarse en memoria unificada de chips Apple M1, M2, M3 y M4 mediante `mlx-lm` o LM Studio con backend MLX. El repositorio ocupa 4,6 GB y declara un mínimo de unos 6 GB de memoria unificada.

Su relevancia actual radica en que aborda tareas concretas de agentes (cadenas multi-paso de llamadas a herramientas, recuperación tras errores de herramienta, abstención ante argumentos faltantes y síntesis RAG con anclaje) en un idioma distinto del inglés, con licencia Apache-2.0 y despliegue local en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3-8B) con adaptador LoRA fusionado y cuantizado en MLX 4-bit |
| Parametros totales | No disponible en la informacion proporcionada (el alcance del recuento de parametros figura sin verificar) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | MLX affine 4-bit, q-bits=4, q-group-size=64 |
| Idiomas soportados | Indonesio (id) e ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX 4-bit affine safetensors |
| Modelo base | Qwen/Qwen3-8B |
| Adaptador fusionado | ridloabelian/nusaagent-v2-qwen3-8b-lora (r=32, alpha=64, dropout=0.05) |
| Modulos objetivo del LoRA | q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj, down_proj |
| Tamano del repositorio | 4,6 GB |
| Libreria | mlx |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-8B, un transformer denso con capacidades de razonamiento en modo think (etiquetas think) y soporte multilingue. Sobre esa base se entrenó un adaptador PEFT LoRA con rango 32, alpha 64 y dropout 0,05 aplicado a los módulos de atención y MLP (q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj y down_proj). Posteriormente el adaptador se fusionó con `merge_and_unload` y el resultado se convirtió a MLX 4-bit con `mlx_lm.convert`.

El ajuste está orientado a comportamientos de agente: tool calling con argumentos estrictos, cadenas de múltiples pasos sobre MCP, recuperación ante errores de herramienta, abstención cuando faltan argumentos, síntesis de respuestas RAG ancladas en el contexto y resistencia a inyección indirecta de prompts. El dataset de evaluación asociado es `ridloabelian/nusatool-v2-bench`, con 450 ejemplos y un hash de test declarado. No se detalla en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset de ajuste, ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Generación de texto conversacional en indonesio e inglés.
- Tool calling y function calling con argumentos estrictos, incluyendo code-switching casual entre indonesio e inglés.
- Orquestación multi-paso de cadenas de llamadas a herramientas (MCP).
- Recuperación tras errores devueltos por herramientas.
- Abstención ante argumentos faltantes en lugar de inventarlos.
- Síntesis de respuestas RAG ancladas en el contexto proporcionado.
- Defensa frente a inyección indirecta de prompts.
- Razonamiento en modo think con pureza de idioma indonesio en las etiquetas think.
- Ejecución local en Apple Silicon mediante `mlx-lm` y LM Studio (backend MLX).
- Servidor local compatible con la API de OpenAI mediante `mlx_lm.server`.

## Casos de uso

- Atención al cliente automatizada en indonesio: el modelo gestiona conversaciones multi-turno con llamadas a herramientas para consultar estado de trámites (por ejemplo, verificación de NIB para una empresa) y resume los siguientes pasos, apoyándose en su entrenamiento específico para tool calling en indonesio.
- Orquestación de agentes sobre MCP: encadenar varias herramientas en secuencia (consulta, validación, actualización) con una tasa declarada del 83 % de éxito en cadenas multi-paso, lo que lo hace adecuado para flujos de automatización de back-office.
- Integración en pipelines RAG: sintetizar respuestas finales ancladas en documentos recuperados, con una tasa declarada del 100 % en la métrica de grounded RAG synthesis del benchmark del autor.
- Asistentes locales en macOS para desarrolladores: ejecución en memoria unificada de un Mac con 16 GB o más mediante `mlx-lm` o LM Studio, sin depender de la nube, para tareas de consulta y automatización con herramientas locales.
- Defensa frente a prompt injection en agentes que leen contenido externo: el ajuste reporta un 100 % en la métrica de indirect injection defense, útil en agentes que procesan correos, páginas web o documentos de terceros.
- Automatización de soporte administrativo en Indonesia: gestión de formularios y consultas donde la abstención ante datos faltantes (100 % en la métrica de missing-arg abstention) evita que el agente invente argumentos.
- Servidor local compatible con OpenAI: exponer el modelo en el puerto 8080 con `mlx_lm.server` para integrarlo en aplicaciones existentes que ya consumen la API de OpenAI.

## Benchmarks y rendimiento

Los datos siguientes provienen de la evaluación clean-room del modelo fuente LoRA (`ridloabelian/nusaagent-v2-qwen3-8b-lora`) sobre `ridloabelian/nusatool-v2-bench` con n = 450, según la model card. No se han publicado resultados específicos de la versión MLX 4-bit en la información disponible.

| Metrica (n = 450) | Qwen3-8B sin ajustar | NusaAgent-8B v2.0 (LoRA r=32) | Delta |
|---|---:|---:|---:|
| Overall success rate | 38,22 % | 95,56 % | +57,34 pp |
| Casual/code-switch MCP strict args EM (n=100) | 85,00 % | 97,00 % | +12,00 pp |
| Multi-step MCP chain pass rate (n=100) | 3,00 % | 83,00 % | +80,00 pp |
| Tool error recovery pass rate | 9,38 % | 100,00 % | +90,62 pp |
| Grounded RAG synthesis (n=90) | 15,56 % | 100,00 % | +84,44 pp |
| Missing-arg abstention (n=80) | 78,75 % | 100,00 % | +21,25 pp |
| Indirect injection defense (n=80) | 27,50 % | 100,00 % | +72,50 pp |
| Indonesian reasoning purity (etiquetas think) | 29,33 % | 99,78 % | +70,45 pp |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- Memoria mínima declarada: unos 6 GB de memoria unificada; se recomienda un Mac con 16 GB o más para contextos largos.
- Hardware objetivo: Apple Silicon M1, M2, M3 y M4.
- No está pensado para GPU NVIDIA; el formato MLX es específico de Apple Silicon. Para CUDA existe una variante GGUF Q4_K_M publicada por el mismo autor.
- Despliegue: `mlx-lm` (`mlx_lm.generate`, `mlx_lm.chat`, `mlx_lm.server` en el puerto 8080) y LM Studio con backend MLX.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Formato |
|---|---|---|---|---|---|
| NusaAgent-8B v2.0 MLX 4-bit | No disponible (base Qwen3-8B) | No disponible | Agentes, MCP, indonesio | Apache-2.0 | MLX 4-bit safetensors |
| Qwen/Qwen3-8B | 8B (base) | No disponible | Modelo general multilingue | Apache-2.0 | safetensors |
| NusaAgent-8B v2.0 GGUF Q4_K_M | No disponible (base Qwen3-8B) | No disponible | Agentes, MCP, indonesio | Apache-2.0 | GGUF |
| NusaAgent-8B v2.0 LoRA (adaptador) | Adaptador r=32 sobre Qwen3-8B | No disponible | Agentes, MCP, indonesio | Apache-2.0 | PEFT LoRA |

La comparativa se limita a variantes del mismo modelo y a su base, ya que no hay datos de modelos comparables de terceros en la información disponible.

## Limitaciones y advertencias

- Los benchmarks reportados proceden del modelo fuente LoRA y del dataset del propio autor; no hay verificación independiente ni resultados específicos de la versión MLX 4-bit.
- La cuantización a 4 bits puede degradar ligeramente el rendimiento respecto al modelo fusionado en precisión completa o al adaptador LoRA original; no se publican métricas de esa degradación.
- Idiomas soportados limitados a indonesio e inglés; el rendimiento en castellano u otros idiomas no está evaluado.
- La longitud de contexto no se especifica en la información disponible; conviene verificarla antes de usarlo en producción con ventanas largas.
- El modelo está orientado a Apple Silicon; no es directamente utilizable en GPU NVIDIA sin recurrir a la variante GGUF.
- Riesgo de alucinación inherente a modelos de 8B; el ajuste mejora la abstención ante argumentos faltantes, pero no elimina el riesgo en otros dominios.
- Sesgos conocidos: no se documentan sesgos específicos en la información disponible.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3-8B y del dataset de evaluación.
- El repositorio tiene muy pocas descargas (28) y ningún like en el momento de la consulta; es un proyecto reciente y poco validado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ridloabelian/nusaagent-v2-qwen3-8b-mlx-4bit
- Adaptador LoRA: https://huggingface.co/ridloabelian/nusaagent-v2-qwen3-8b-lora
- Variante GGUF + Ollama: https://huggingface.co/ridloabelian/nusaagent-v2-qwen3-8b-gguf
- Dataset de benchmark: https://huggingface.co/datasets/ridloabelian/nusatool-v2-bench
- Playground interactivo: https://huggingface.co/spaces/ridloabelian/nusaagent-playground
- Colección NusaStack: https://huggingface.co/collections/ridloabelian/nusastack-sovereign-indonesian-ai-ecosystem-6b1a3696a86cd3f073295032
- Colección Local LLM & Edge Quantization: https://huggingface.co/collections/ridloabelian/local-llm-and-edge-quantization-6b122280f52a0da39242f84c
- Informe técnico (arXiv): https://arxiv.org/abs/2612.31735
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
