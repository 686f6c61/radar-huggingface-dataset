# ursuswh/psmith-qwen2.5-coder-7b-autoraft-v3

## Resumen

psmith-qwen2.5-coder-7b-autoraft-v3 es un adaptador LoRA (con variantes rslora y qlora) publicado por el usuario ursuswh sobre el modelo base unsloth/Qwen2.5-Coder-7B-Instruct-bnb-4bit. El objetivo declarado del proyecto es la generacion de codigo especializada en PowerShell, complementada con tecnicas de RAG multi-fuente y entrenamiento tipo RAFT (Retrieval-Augmented Fine-Tuning), orientado a tareas de generacion de codigo con recuperacion de contexto.

El modelo hereda la arquitectura transformer decoder-only de Qwen2.5-Coder-7B, con aproximadamente 7.600 millones de parametros y una ventana de contexto de 32.768 tokens (segun las especificaciones publicas de la familia Qwen2.5-Coder). El adaptador publicado ocupa 0,2 GB, lo que es coherente con un LoRA de rango bajo sobre el modelo base cuantizado en 4 bits.

La relevancia de esta ficha radica en que se trata de un ajuste muy especifico de nicho (PowerShell + RAG), con cero descargas y cero likes en el momento de la consulta, licencia no declarada y acceso restringido. Es un artefacto de investigacion personal mas que un modelo listo para produccion, y debe evaluarse con cautela antes de cualquier uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-Coder) con adaptador LoRA/rsLoRA/QLoRA |
| Parametros totales | 7,6 mil millones (modelo base Qwen2.5-Coder-7B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (heredada del modelo base Qwen2.5-Coder-7B) |
| Tipos de cuantizacion | El adaptador se publica en safetensors; el base referenciado esta en bnb-4bit; admite fusion y cuantizacion posterior (GGUF, AWQ, GPTQ) segun tooling estandar |
| Idiomas soportados | en (declarado en la model card) |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT); el base en bnb-4bit |
| Libreria | peft |
| Tamano del repositorio | 0,2 GB |
| Acceso | restringido (gated) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-Coder-7B-Instruct, un transformer decoder-only con atencion por causalidad estandar, RoPE y capas de normalizacion RMSNorm. El base referenciado por el autor es la version cuantizada en 4 bits de Unsloth (bnb-4bit), lo que sugiere un flujo de entrenamiento con QLoRA sobre GPU de consumo. El adaptador combina tecnicas LoRA, rsLoRA (rank-stabilized LoRA) y QLoRA, segun los tags del repositorio.

El entrenamiento se enmarca en el paradigma RAFT (Retrieval-Augmented Fine-Tuning), en el que el modelo aprende a generar respuestas condicionadas a documentos recuperados, distinguiendo entre pasajes relevantes y distractores. Los tags indican "multi-source-rag", lo que apunta a un dataset con multiples fuentes de recuperacion. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si hubo fases de RLHF o DPO posteriores al ajuste supervisado. Tampoco se documentan innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, etc.).

## Capacidades

- Generacion de codigo, con enfasis declarado en PowerShell.
- Generacion de texto y respuesta conversacional multi-turno (pipeline text-generation, tag conversational).
- Razonamiento aumentado por recuperacion (RAG): el modelo esta entrenado para usar contexto documental inyectado en el prompt.
- RAG multi-fuente: capacidad de manejar pasajes procedentes de varias fuentes simultaneamente.
- Razonamiento sobre codigo y explicacion de fragmentos, heredado del base Qwen2.5-Coder.
- Soporte de tool calling y function calling: no disponible de forma explicita en la informacion; el base Qwen2.5-Coder-Instruct lo soporta, pero el adaptador no lo documenta.
- Capacidades de agente multi-paso: no documentadas para este adaptador.
- Capacidades multilingues: limitadas al ingles segun la model card, aunque el base Qwen2.5-Coder es multilingue.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Asistente de scripting PowerShell en entornos Windows: el adaptador esta entrenado especificamente para generar y explicar scripts de administracion, lo que reduce la tasa de errores sintacticos frente a un modelo generalista en este lenguaje de nicho.
- Generacion de scripts con documentacion recuperada: al estar entrenado con RAFT, el modelo puede recibir fragmentos de documentacion oficial de Microsoft y producir codigo alineado con la version y los cmdlets documentados, reduciendo alucinaciones de parametros.
- Automatizacion de tareas de administracion de sistemas: generacion de pipelines de despliegue, gestion de usuarios de Active Directory o tareas de mantenimiento programado a partir de una descripcion en lenguaje natural.
- Migracion de scripts legacy: el modelo puede reescribir scripts de versiones antiguas de PowerShell a versiones modernas, usando contexto recuperado de guias de migracion como soporte.
- Soporte interno a equipos de TI: chatbot de ayuda que responde consultas sobre cmdlets y buenas practicas, apoyado en una base documental corporativa inyectada como contexto.
- Generacion de tests y validacion de scripts: produccion de pruebas Pester o casos de validacion para scripts existentes, aprovechando la ventana de contexto de 32.768 tokens para incluir el script completo.
- Prototipado de pipelines RAG sobre dominios tecnicos: el adaptador sirve como referencia para experimentar con RAFT sobre otros lenguajes o dominios, dado su tamano reducido (0,2 GB) y su base cuantizada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia del base en 4 bits: aproximadamente 5-6 GB para pesos, mas overhead de contexto; en FP16, unos 15-16 GB.
- El adaptador LoRA en si ocupa 0,2 GB y se puede fusionar con el base o cargar por separado con PEFT.
- GPU recomendadas: RTX 3090/4090 (24 GB) para FP16 con contexto largo; RTX 3060 12 GB o superior para el base en 4 bits; A100 40/80 GB o H100 para servir a multiples usuarios en produccion.
- Cabe en GPU de consumo: si, con el base cuantizado en 4 bits (bnb-4bit) o en GGUF Q4_K_M.
- Opciones de despliegue: vLLM (tras fusionar el adaptador), TGI, llama.cpp/Ollama (requiere convertir a GGUF), transformers + PEFT para carga directa del adaptador.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| psmith-qwen2.5-coder-7b-autoraft-v3 | 7,6 B (LoRA sobre Qwen2.5-Coder-7B) | 32.768 | PowerShell + RAG/RAFT | no disponible | gated, 0 descargas |
| Qwen2.5-Coder-7B-Instruct | 7,6 B | 32.768 | Codigo general, multilingue | Apache 2.0 (segun el modelo base publico) | publico, ampliamente usado |
| DeepSeek-Coder-V2-Lite-Instruct | 15,7 B (MoE, 2,4 B activos) | 128.000 | Codigo general, multilingue | licencia propia DeepSeek | publico |
| CodeLlama-7B-Instruct | 6,7 B | 16.384 | Codigo general | Llama 2 Community License | publico |

El adaptador no aporta mejoras de contexto ni de tamano frente a su base; su valor diferencial es el ajuste especifico en PowerShell y RAG. Frente a alternativas como DeepSeek-Coder-V2-Lite, queda por debajo en contexto y en cobertura multilingue, aunque puede ser superior en el nicho concreto de PowerShell si el entrenamiento ha sido de calidad.

## Limitaciones y advertencias

- Licencia no disponible: no se puede asumir uso comercial sin consultar al autor; el acceso esta restringido (gated) y requiere aceptar condiciones.
- Idioma: la model card declara unicamente ingles, aunque el base es multilingue; el comportamiento en castellano no esta garantizado.
- Riesgo de alucinacion: los adaptadores RAFT pueden generar codigo que parece alineado con la documentacion recuperada pero que inventa parametros o cmdlets si el contexto es irrelevante o insuficiente.
- Sesgos: no documentados; al ser un ajuste de nicho con dataset no publicado, no hay evaluacion de sesgos.
- Sin benchmarks publicados: no existe evidencia cuantitativa de mejora frente al base en PowerShell ni en tareas generales.
- Cero traccion: 0 descargas y 0 likes en el momento de la consulta; sin validacion por parte de la comunidad.
- Dependencia del base cuantizado: el adaptador se entreno sobre bnb-4bit; fusionarlo con el base en FP16 puede degradar el comportamiento respecto al entrenamiento.
- Contexto heredado de 32.768 tokens: adecuado para scripts y documentacion moderada, insuficiente para repositorios completos.
- Sin soporte documentado de tool calling ni de agentes: no recomendable para pipelines agenticos sin validacion previa.

## Enlaces

- Hugging Face: https://huggingface.co/ursuswh/psmith-qwen2.5-coder-7b-autoraft-v3
- Modelo base (Unsloth, bnb-4bit): https://huggingface.co/unsloth/Qwen2.5-Coder-7B-Instruct-bnb-4bit
- Modelo base original (Qwen2.5-Coder-7B-Instruct): https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct
- Paper RAFT (Retrieval-Augmented Fine-Tuning): https://arxiv.org/abs/2403.10131
- Libreria PEFT: https://github.com/huggingface/peft
- Unsloth: https://github.com/unslothai/unsloth
- vLLM: https://github.com/vllm-project/vllm
- llama.cpp: https://github.com/ggerganov/llama.cpp
