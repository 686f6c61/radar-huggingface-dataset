# salgr/SalgrAI_v4.1_Ultra_Full

## Resumen

SalgrAI v4.1 Ultra Full es un ajuste fino (fine-tune) del modelo Qwen/Qwen3-1.7B desarrollado por el usuario salgr, orientado a conocimiento, razonamiento, programacion y conversacion en ruso e ingles. Cuenta con 1.720.574.976 parametros (1,72B) y mantiene la arquitectura decoder-only de Qwen3 con una ventana de atencion completa de 40.960 tokens.

El modelo se presenta como una actualizacion directa de SalgrAI v4 Ultra Full, entrenada con un merge en espacio de pesos de LoRA r=128 sobre 2.378 conjuntos de datos nuevos generados y verificados mediante ejecucion de Python, con anclaje KL Top-64 de longitud completa. Su relevancia radica en que mejora simultaneamente todas las metricas de la suite propia SBKCB respecto a su version anterior y al modelo base Qwen3-1.7B, manteniendo un tamano que cabe en GPU de consumo.

Incluye una plantilla Jinja `no_think` incondicional que fuerza respuestas instantaneas sin etiquetas think, y conserva la plantilla nativa de tool calling de Qwen3. Se distribuye en safetensors BF16 y en cuantizaciones GGUF Q8_0 y Q4_K_M bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3 decoder-only (Qwen3ForCausalLM), 28 capas, hidden 2.048, 16 cabezas de consulta / 8 KV, head_dim=128, QK-RMSNorm, FFN 6.144, atencion completa |
| Parametros totales | 1.720.574.976 (1,72B), embeddings atados, vocab_size=151.936 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 40.960 tokens |
| Tipos de cuantizacion | BF16 (safetensors), GGUF Q8_0, GGUF Q4_K_M |
| Idiomas soportados | Ruso, ingles |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3-1.7B: transformer decoder-only con 28 capas, dimension oculta de 2.048, 16 cabezas de consulta y 8 cabezas KV con head_dim de 128, normalizacion QK-RMSNorm, FFN de 6.144 y atencion completa sobre una ventana de 40.960 tokens. Los embeddings estan atados y el vocabulario tiene 151.936 entradas.

El entrenamiento consiste en un LoRA de rango 128 aplicado sobre SalgrAI v4 Ultra Full, con 2.378 conjuntos de datos nuevos de fuga cero y sin censura de seguridad: codigo y depuracion ejecutados en Python, literatura y gramatica rusa con preguntas tipo EGE, geografia, historia, ciencia, informatica, tablas y logica verificadas en Python, IFEval y 1.485 dialogos de jerga y chat en ruso. Se empleo replay on-policy de longitud completa (max_new=768) con anclaje KL Top-64, y el merge se aplico a escala 0,45x. La plantilla de chat Jinja fuerza el modo `no_think` de forma incondicional, eliminando etiquetas think y el secuestro de `reasoning_content`.

## Capacidades

- Generacion de texto conversacional en ruso e ingles, con correccion de saludos informales y smalltalk en ruso.
- Razonamiento matematico y logico, con verificacion de tablas y contexto.
- Generacion, depuracion y trazado de codigo en Python.
- Conocimiento enciclopedico general (geografia, historia, ciencia, informatica).
- Soporte de tool calling mediante la plantilla nativa `<tool_call>` de Qwen3, compatible con Ollama y OpenCode CLI.
- Respuestas instantaneas sin modo thinking gracias a la plantilla `no_think` incondicional.
- Capacidades multilingues limitadas a ruso e ingles.
- Seguimiento de instrucciones y gestion de memoria y limites de conversacion.

## Casos de uso

- Atencion al cliente en ruso: el modelo gestiona conversaciones multi-turno con saludos informales y jerga rusa corregidos, sobre una ventana de 40.960 tokens que permite mantener contexto largo de la sesion.
- Asistente de programacion en Python: puede generar, depurar y explicar codigo, integrarse en pipelines de CI/CD mediante tool calling y responder sin etiquetas think para reducir latencia.
- Tutoria academica en ruso: entrenado con preguntas tipo EGE de literatura y gramatica, es adecuado para preparar examenes y resolver ejercicios de matematicas y logica.
- Chatbot de conocimiento general: responde consultas de geografia, historia y ciencia con verificacion de tablas y contexto, util como base para asistentes de documentacion.
- Agente multi-paso local: con tool calling nativo y despliegue en llama-server u Ollama, puede encadenar llamadas a herramientas en entornos de desarrollo sin depender de la nube.
- Evaluacion de modelos en entornos academicos: su suite SBKCB determinista y los informes JSON incluidos permiten reproducir comparativas frente a Qwen3-1.7B y otros modelos de 1,7B.

## Benchmarks y rendimiento

SBKCB V2.1 (300 tareas no vistas, verificador determinista, bf16, no_think, temp=0, max_new=1024):

| Modelo | Parametros | Total /300 | % | Knowledge /100 | Math & Logic /80 | Coding /70 | Instr & Mem /50 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Gemma 4 E2B (no_think) | ~2,3B eff | 234 | 78,0% | 76 | 69 | 42 | 47 |
| LFM3 1.7B (no_think) | 1,7B | 219 | 73,0% | 57 | 74 | 49 | 39 |
| SalgrAI v4.1 Ultra Full | 1,72B | 218 | 72,7% | 69 | 66 | 41 | 42 |
| SalgrAI v4 Ultra Full (prev) | 1,72B | 213 | 71,0% | 64 | 66 | 42 | 41 |
| Qwen3-1.7B (base, no_think) | 1,72B | 195 | 65,0% | 53 | 70 | 40 | 32 |
| Qwen3.5-2B (no_think) | 2,27B (1,94B text) | 192 | 64,0% | 60 | 62 | 32 | 38 |
| SalgrAI v3.5 Pro | 1,00B | 131 | 43,7% | 38 | 38 | 22 | 33 |
| Qwen3-0.6B (no_think) | 0,60B | 128 | 42,7% | no disponible | no disponible | no disponible | no disponible |

Otros resultados de la model card: SBKCB V2.0 216/300 (72,0%) y SBKCB V1.0 126/150 (84,0%), con Knowledge 73/90 (81%), Coding 19/20 (95%) y Conversation 34/40 (85%). En V2.1, Math & Logic incluye math_adv 20/20 (100%), logic 15/20 y table_ctx 10/16.

## Requisitos de hardware

- VRAM estimada: aproximadamente 3,5 GB en BF16, 1,71 GB en GGUF Q8_0 y 1,03 GB en GGUF Q4_K_M, mas overhead de contexto KV.
- GPU recomendadas: cabe en GPUs de consumo como RTX 3060 12 GB, RTX 4070, RTX 4090; para mayor throughput, A100 o H100.
- Cabe en GPU de consumo: si, en cualquier GPU con 4 GB o mas de VRAM en Q4_K_M.
- Opciones de despliegue: llama.cpp (`llama-server --jinja`), Ollama (Modelfile incluido), transformers y text-generation-inference.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SBKCB V2.1 | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| SalgrAI v4.1 Ultra Full | 1,72B | 40.960 | 218/300 (72,7%) | Apache-2.0 | Hugging Face (safetensors, GGUF) |
| Qwen3-1.7B (base) | 1,72B | 40.960 | 195/300 (65,0%) | Apache-2.0 | Hugging Face |
| LFM3 1.7B | 1,7B | no disponible | 219/300 (73,0%) | no disponible | no disponible |
| Gemma 4 E2B | ~2,3B eff | no disponible | 234/300 (78,0%) | no disponible | no disponible |
| Qwen3.5-2B | 2,27B (1,94B text) | no disponible | 192/300 (64,0%) | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; el entrenamiento declara ausencia de censura de seguridad, lo que puede aumentar el riesgo de respuestas inapropiadas.
- Riesgo de alucinacion: presente como en cualquier modelo de 1,7B; los datos de conocimiento enciclopedico son limitados.
- Limitaciones de contexto o idioma: solo ruso e ingles; el contexto maximo es de 40.960 tokens, pero el despliegue en Ollama usa num_ctx 32.768 por defecto.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero se recomienda revisar las obligaciones de atribucion.
- Caveats para produccion: el modelo es un ajuste comunitario con 0 descargas y 0 likes en el momento de la ficha; los benchmarks SBKCB son propios del autor y no comparables directamente con MMLU o HumanEval. En clientes OpenAI compatibles via Ollama es necesario pasar `reasoning_effort: none` para evitar el parser think por defecto de Qwen3.

## Enlaces

- Hugging Face: https://huggingface.co/salgr/SalgrAI_v4.1_Ultra_Full
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Version en ruso de la model card: README_RU.md en el mismo repositorio
- Informes de benchmarks: carpeta `eval/` del repositorio
- Ejemplo de chat: `chat_example.py` del repositorio
