# nicolasmafre/chatia-zeta-ft-gguf

## Resumen

ChatIA Zeta-FT v2 es un ajuste fino (fine-tuning) del modelo Llama 3.2 3B Instruct de Meta, desarrollado por el usuario nicolasmafre y publicado en Hugging Face bajo licencia MIT. El modelo se ha entrenado con QLoRA/LoRA mediante la librería Unsloth sobre la versión cuantizada en 4 bits del modelo base, y se distribuye exclusivamente en formato GGUF con cuantización Q4_K_M. Su propósito es actuar como el agente "Zeta" dentro de un orquestador multiagente llamado ChatIA, un sistema personal del autor.

La especialización del modelo es muy concreta: respuestas directas en portugués de Brasil, síntesis estricta de hechos y titulares proporcionados en el contexto (para reducir alucinaciones e invención de fuentes), y conocimiento operativo de los comandos y la arquitectura del propio orquestador ChatIA. El entrenamiento se realizó sobre un conjunto de datos muy reducido: 18 ejemplos auditados y aprobados, lo que sitúa al modelo más cerca de una prueba de concepto que de un modelo de propósito general.

Con 3.212 millones de parámetros y una ventana de contexto de entrenamiento de 2048 tokens, el modelo está pensado para ejecutarse en hardware modesto, incluso sin GPU NVIDIA dedicada, mediante Ollama o llama.cpp. Su relevancia es limitada fuera del ecosistema ChatIA, pero resulta un ejemplo ilustrativo de ajuste fino ligero con Unsloth para tareas de fidelidad al contexto y control de alucinaciones en un dominio cerrado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 3.2), ajuste fino con QLoRA/LoRA |
| Parametros totales | 3.212.749.888 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens en entrenamiento SFT; num_ctx recomendado de 4096 en Ollama |
| Tipos de cuantizacion | GGUF Q4_K_M (única publicada) |
| Idiomas soportados | Portugués de Brasil (pt); resto no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (Q4_K_M) |
| Modelo base | unsloth/Llama-3.2-3B-Instruct-bnb-4bit |
| Metodo de adaptacion | QLoRA/LoRA (r=16, lora_alpha=16, lora_dropout=0) |
| Capas objetivo LoRA | q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj, down_proj |
| Optimizador y scheduler | adamw_8bit, cosine, learning_rate=2e-4, 4 epocas |
| Dataset de entrenamiento | dataset_chatia_v2_aprovado.jsonl (18 ejemplos auditados) |
| Entorno de entrenamiento | Google Colab, GPU NVIDIA T4 16 GB |
| Tamano del repo | 4.0 GB |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura Llama 3.2 3B Instruct, un transformer decoder-only con atención por ventanas deslizantes y atención global alternadas, propio de la familia Llama 3.2. Sobre esta base cuantizada en 4 bits (bnb-4bit) se aplicó un ajuste fino supervisado (SFT) con QLoRA/LoRA mediante Unsloth, con rango 16, alpha 16 y dropout 0, apuntando a las siete proyecciones habituales (q, k, v, o, gate, up, down). El entrenamiento se ejecutó durante 4 épocas con optimizador adamw_8bit, scheduler cosine y tasa de aprendizaje 2e-4, con una longitud máxima de secuencia de 2048 tokens.

El conjunto de datos es extremadamente pequeño: 18 ejemplos auditados y aprobados tras un pipeline de generación estructurada (preparar_dataset_v2.py) y auditoría automatizada (auditar_dataset.py). La auditoría verificaba validez estructural del JSONL, ausencia de fugas de etiquetas internas de prompt/memoria, rango de longitud de respuestas (entre 60 y 1400 caracteres), eliminación de duplicados y respuestas muy similares por similitud de Jaccard, y comprobación de fuentes no respaldadas (si la respuesta cita un medio, el término debe aparecer en el contexto de entrada). Los objetivos declarados son la fidelidad al contexto, la prevención de eco de rótulos internos de orquestación y el dominio de los comandos del ecosistema ChatIA (enrutamiento /auto, bloqueo de modelos, segunda opinión /opiniao, indexación RAG con SQLite y embeddings, integración MCP, búsqueda web paralela). No se documenta uso de RLHF ni DPO.

## Capacidades

- Generación de texto conversacional en portugués de Brasil, con estilo directo y objetivo.
- Síntesis estricta de hechos, titulares y fragmentos proporcionados en el contexto, con señalización explícita cuando un dato no aparece en la fuente.
- Reducción de alucinaciones en cuanto a invención de fuentes externas y valores ausentes, mediante entrenamiento específico.
- Prevención de eco de rótulos internos de orquestación (por ejemplo, "Conversa anterior", "Pesquisa anterior", "Dados recentes da web") y de repetición de bloques redundantes.
- Conocimiento operativo de los comandos y la arquitectura del orquestador ChatIA: /auto, /zeta-ft, /claude, /azul, /command, /opiniao, /indexar, /mcp.
- Soporte de tool calling y function calling: no disponible (no documentado).
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad general; el modelo está orientado a un rol de agente concreto dentro de ChatIA.
- Capacidades multilingües: limitadas al portugués de Brasil según la model card; el resto no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Síntesis de noticias y RSS en portugués: el modelo recibe titulares y fragmentos en el contexto y produce un resumen que solo reporta lo que aparece en la fuente, señalando datos ausentes; adecuado por su entrenamiento específico en fidelidad al contexto.
- Agente de un orquestador multiagente: actúa como el rol "Zeta" dentro de ChatIA, respondiendo consultas y gestionando el enrutamiento mediante comandos como /auto o /opiniao; su conocimiento del ecosistema lo hace apropiado para este rol cerrado.
- Asistente conversacional local en portugués: despliegue con Ollama o llama.cpp en equipos sin GPU dedicada, gracias a la cuantización Q4_K_M y a los 3.2 mil millones de parámetros.
- Generación de respuestas con control de fuentes: en flujos donde se exige no citar medios que no estén en el contexto de entrada, el modelo ha sido entrenado para evitar fuentes no respaldadas.
- Integración con indexación RAG: el modelo conoce los comandos de indexación con SQLite y embeddings del orquestador, lo que permite usarlo como capa de interacción en pipelines de recuperación aumentada.
- Integración con servidores MCP: su conocimiento de la integración MCP 2.3.0 y de mcp_integracion.py lo hace adecuado como interfaz conversacional para herramientas externas en el ecosistema ChatIA.
- Prueba de concepto de ajuste fino ligero: sirve como ejemplo reproducible de QLoRA con Unsloth sobre Llama 3.2 3B en una GPU T4 de 16 GB, útil para experimentar con fidelidad al contexto en dominios cerrados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2-2.5 GB para la cuantización Q4_K_M de un modelo de 3.2 mil millones de parámetros, más overhead de contexto.
- GPU recomendadas: NVIDIA T4 16 GB (usada en entrenamiento), así como A100 o H100 para despliegues de mayor concurrencia; en consumer, RTX 3060 12 GB, RTX 4060 Ti 16 GB o RTX 4090.
- Cabe en GPU consumer: sí, en cualquier GPU con 6 GB o más de VRAM; también puede ejecutarse en CPU.
- Opciones de despliegue: Ollama (con Modelfile proporcionado por el autor), llama.cpp; vLLM y TGI no están documentados para este formato GGUF.
- Latencia y throughput estimados: no disponible.
- Configuración recomendada por el autor en Ollama: temperature 0.3, repeat_penalty 1.2, num_ctx 4096.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Especializacion |
|---|---|---|---|---|---|
| ChatIA Zeta-FT v2 | 3.2B | 2048 (entrenamiento) | GGUF Q4_K_M | MIT | Portugués de Brasil, fidelidad al contexto, ecosistema ChatIA |
| Llama 3.2 3B Instruct (base) | 3.2B | 128K (modelo original) | safetensors, GGUF | Llama 3.2 Community License | Propósito general, multilingüe |
| Modelos QLoRA de dominio sobre Llama 3.2 3B | ~3.2B | variable | GGUF | variable | Ajustes específicos de nicho |

La comparación con el modelo base es la más relevante: ChatIA Zeta-FT v2 hereda la arquitectura y el tamaño de Llama 3.2 3B Instruct, pero sacrifica generalidad y ventana de contexto (2048 tokens en entrenamiento frente a los 128K del original) a cambio de especialización en portugués de Brasil y control de alucinaciones en un dominio cerrado. No se dispone de datos de rendimiento comparativos.

## Limitaciones y advertencias

- El conjunto de entrenamiento es de solo 18 ejemplos, lo que limita la generalización y hace probable el sobreajuste al formato y dominio de ChatIA.
- Riesgo de alucinación fuera del dominio entrenado; la mitigación documentada se aplica a la síntesis de contexto, no a conocimiento general.
- Ventana de contexto de entrenamiento de 2048 tokens; aunque se recomienda num_ctx 4096 en Ollama, el comportamiento más allá de 2048 tokens no está validado.
- Idiomas: la model card solo declara portugués de Brasil; el rendimiento en castellano u otros idiomas no está documentado.
- Licencia MIT: permite uso comercial, pero el modelo base Llama 3.2 arrastra las condiciones de la Llama 3.2 Community License, que deben respetarse.
- El modelo está diseñado para un rol concreto dentro del orquestador ChatIA; su uso como asistente general puede producir respuestas pobres o fuera de formato.
- No se documentan sesgos específicos, pero al derivar de Llama 3.2 3B hereda los sesgos del modelo base.
- Solo se distribuye en GGUF Q4_K_M; no hay pesos en safetensors ni otras cuantizaciones publicadas.
- El repositorio tiene pocas descargas (547) y un solo "like", lo que indica escasa validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nicolasmafre/chatia-zeta-ft-gguf
- Modelo base: https://huggingface.co/unsloth/Llama-3.2-3B-Instruct-bnb-4bit
- Unsloth: https://github.com/unslothai/unsloth
- Ollama: https://ollama.com
- llama.cpp: https://github.com/ggerganov/llama.cpp
