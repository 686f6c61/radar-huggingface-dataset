# ridloabelian/nusadialek-qwen3-4b-lora

## Resumen

NusaDialek-4B v1.0 es un adaptador LoRA entrenado sobre el modelo base Qwen/Qwen3-4B-Instruct-2507, desarrollado por el usuario ridloabelian. Su objetivo es dotar a un modelo generalista de capacidades especificas para ocho variedades linguisticas de Indonesia (indonesio, javanes, sundanes, minangkabau, banjar, banyumas, bugis, banjar y bew), incluyendo la conversion de registro sociolinguistico entre niveles de cortesia como Ngoko y Krama Inggil en javanes, o Loma y Lemes en sundanes. Ademas, normaliza mensajes con mezcla de codigo (code-switching) tipicos de pequenos comercios (UMKM) a JSON estructurado y realiza tareas de question answering anclado a contexto con abstencion estricta.

El adaptador tiene un rango LoRA de 32 y alpha de 64, entrenado en precision nativa bf16 sobre una NVIDIA L4. El repositorio ocupa aproximadamente 0,5 GB, lo que refleja que solo se distribuyen los pesos del adaptador, no el modelo completo. Se publica bajo licencia Apache-2.0, lo que facilita su integracion comercial, y esta disenado para complementar al modelo base Qwen3-4B-Instruct-2507, que aporta la capacidad generativa general y una ventana de contexto amplia.

La relevancia de este modelo radica en su enfoque en un nicho poco cubierto: el procesamiento de lenguas regionales indonesias con sensibilidad al registro de cortesia y a la mezcla de codigo. Los resultados declarados por el autor muestran mejoras sustanciales frente al modelo base sin ajustar en tareas de traduccion, precision de registro polite y generacion de JSON estricto, lo que lo hace util para aplicaciones de atencion al cliente, comercio electronico y sistemas RAG en el sudeste asiatico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (Low-Rank Adaptation) sobre transformer decoder-only Qwen3-4B-Instruct-2507 |
| Parametros totales | No disponible (adaptador LoRA; el modelo base Qwen3-4B tiene 4.000 millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible de forma explicita (heredada del modelo base Qwen3-4B-Instruct-2507) |
| Tipos de cuantizacion | No disponible en el adaptador; existe version GGUF Q4_K_M en repositorio separado |
| Idiomas soportados | id, jv, su, min, ban, bbc, bug, bjn, bew |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); GGUF disponible en repositorio separado |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA con rango 32 y alpha 64, entrenado en precision nativa bf16 sobre una GPU NVIDIA L4. Se aplica sobre el modelo base Qwen/Qwen3-4B-Instruct-2507, un transformer decoder-only de 4.000 millones de parametros con licencia Apache-2.0. El adaptador modifica los pesos del modelo base para especializarlo en tareas linguisticas de Indonesia sin necesidad de reentrenar el modelo completo, lo que reduce drásticamente los requisitos de computo y almacenamiento (0,5 GB frente a los aproximadamente 8 GB del modelo base en bf16).

Los datos de entrenamiento no se detallan en la informacion disponible (numero de tokens, composicion exacta del dataset, uso de RLHF/DPO). El autor referencia el dataset ridloabelian/nusadialek-bench, que contiene 400 casos de test no vistos (50 por cada una de las 8 variedades) y cubre tareas de traduccion, registro polite, JSON con mezcla de codigo y QA anclado. No se especifica si se emplearon tecnicas de alineacion adicionales como DPO o RLHF. La innovacion principal es la especializacion en registro sociolinguistico (Ngoko ↔ Krama Inggil, Loma ↔ Lemes) y en la normalizacion de mensajes UMKM a JSON estructurado para pipelines RAG (NusaStack).

## Capacidades

- Generacion de texto en ocho variedades linguisticas de Indonesia: indonesio (id), javanes (jv), sundanes (su), minangkabau (min), banjar (ban), banyumas (bbc), bugis (bug), banjar (bjn) y bew.
- Traduccion entre variedades y hacia/desde indonesio, con mejora medida en chrF++ y Token-F1 frente al modelo base.
- Conversion de registro de cortesia: Ngoko ↔ Krama Inggil en javanes y Loma ↔ Lemes en sundanes.
- Normalizacion de mensajes con mezcla de codigo (code-switching) a JSON estricto, orientado a pipelines RAG (NusaStack).
- Question answering anclado a contexto (grounded QA) con abstencion estricta cuando la respuesta no esta en el contexto.
- Soporte de conversacion multi-turno (heredado del modelo base Instruct).
- Capacidad de tool calling y function calling (heredada de Qwen3-4B-Instruct-2507, aunque no se valida especificamente en el adaptador).
- Capacidades multilingues limitadas a las variedades entrenadas; el modelo base aporta competencia general en otros idiomas.

## Casos de uso

- Atencion al cliente en comercio electronico local: el modelo puede interpretar mensajes de clientes en javanes, sundanes o indonesio coloquial y responder en el registro de cortesia adecuado (Krama Inggil o Lemes), mejorando la experiencia en plataformas de e-commerce indonesias.
- Normalizacion de pedidos de pequenos comercios (UMKM): convierte mensajes desestructurados con mezcla de codigo en JSON valido para su ingestion en sistemas de gestion de pedidos o pipelines RAG, con una tasa de exito estricto del 96,74% declarada por el autor.
- Sistemas RAG para documentacion regional: el modelo realiza QA anclado a contexto con abstencion estricta (94,74% de precision en abstencion), lo que lo hace adecuado para asistentes que deben responder solo con base en documentos recuperados y evitar alucinaciones.
- Traduccion asistida de contenido cultural: traduccion de materiales educativos, turisticos o administrativos entre indonesio y lenguas regionales, con mejora de chrF++ de 34,52 a 40,39 frente al modelo base.
- Moderacion y clasificacion de intenciones en chats: la precision de intencion en mensajes con mezcla de codigo alcanza el 100% en el benchmark declarado, util para enrutar conversaciones a departamentos o flujos automatizados.
- Preservacion linguistica y herramientas educativas: generacion de ejercicios o materiales en registro Krama Inggil y Lemes para ensenanza de lenguas regionales, aprovechando la capacidad de conversion de registro.
- Asistentes de voz o texto para administracion publica local: atencion de consultas ciudadanas en lengua regional con registro formal adecuado, desplegable en infraestructura modesta gracias al tamano del modelo base (4B) y a la disponibilidad de GGUF Q4_K_M.

## Benchmarks y rendimiento

Resultados declarados por el autor en NusaDialek-Bench Unseen Test (400 casos, 50 por variedad x 8). No verificados de forma independiente.

| Tarea / metrica | Qwen3-4B-Instruct-2507 sin ajustar | NusaDialek-4B v1.0 (LoRA r=32) |
|---|---:|---:|
| Translation chrF++ (n=136) | 34,52 | 40,39 |
| Translation Token-F1 (n=136) | 31,86% | 39,26% |
| Polite Register Accuracy Overall (n=80) | 11,25% | 70,00% |
| Jawa Krama Inggil & Sunda Lemes Acc (n=32) | 0,00% | 50,00% |
| Code-Switch JSON Strict Pass (n=92) | 0,00% | 96,74% |
| Code-Switch Intent Accuracy (n=92) | 0,00% | 100,00% |
| Grounded QA Overall Acc (n=92) | 73,91% | 88,04% |
| Strict Abstention Accuracy (n=38) | 97,37% | 94,74% |

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador LoRA anade aproximadamente 0,5 GB sobre el modelo base. El modelo base Qwen3-4B-Instruct-2507 en bf16 requiere alrededor de 8 GB de VRAM; en cuantizacion Q4_K_M (GGUF) se reduce a unos 2,5-3 GB.
- GPU recomendadas: NVIDIA L4 (usada en el entrenamiento), A100, H100 para despliegues de alta concurrencia; RTX 4090, RTX 3090, RTX 4070 Ti o superiores para inferencia en bf16. En cuantizacion Q4_K_M cabe en GPUs consumer con 4-6 GB de VRAM (RTX 3060, RTX 4060, etc.).
- Cabe en GPU consumer: si, tanto en bf16 (RTX 3090/4090 con 24 GB) como en cuantizacion GGUF Q4_K_M en GPUs de 6 GB o superiores.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama (via el repositorio GGUF: `ollama run hf.co/ridloabelian/nusadialek-qwen3-4b-gguf:Q4_K_M`), PEFT para carga del adaptador sobre el modelo base con transformers.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| NusaDialek-4B v1.0 (este) | 4B (base) + LoRA r=32 | No disponible | Apache-2.0 | Lenguas regionales de Indonesia, registro polite, JSON UMKM | Hugging Face (adaptador + GGUF) |
| Qwen3-4B-Instruct-2507 (base) | 4B | No disponible | Apache-2.0 | Modelo generalista multilingue | Hugging Face |
| Modelos especializados en indonesio de 7B (p. ej. variantes de Llama/Mistral ajustadas) | 7B | Variable | Variable | Indonesio general, sin cobertura de registro polite ni 8 variedades | Hugging Face (comunidad) |

No se dispone de datos de benchmarks comparativos con otros modelos especializados en lenguas regionales indonesias en la informacion proporcionada. La comparativa se limita al modelo base y a alternativas genericas de la comunidad.

## Limitaciones y advertencias

- Los benchmarks son declarados por el autor y no han sido verificados de forma independiente (campo `verified: false` en el model-index).
- La precision en registro polite para Jawa Krama Inggil y Sunda Lemes es solo del 50% en el benchmark declarado, lo que indica que la mitad de los casos de registro de maxima cortesia pueden fallar.
- La precision global de registro polite es del 70%, insuficiente para produccion sin supervision humana en contextos de alta sensibilidad.
- La precision de abstencion estricta (94,74%) es ligeramente inferior a la del modelo base (97,37%), lo que sugiere una pequena regresion en la capacidad de no responder cuando falta contexto.
- El modelo esta especializado en 8 variedades de Indonesia; su rendimiento en otras lenguas regionales o en indonesio formal fuera del dominio de entrenamiento no esta validado.
- Riesgo de alucinacion inherente a los modelos generativos, especialmente en tareas de traduccion o QA fuera del dominio de entrenamiento.
- Sesgos potenciales derivados de los datos de entrenamiento (no documentados en detalle), incluyendo posibles sesgos regionales o de registro.
- La licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantias sobre el rendimiento en produccion.
- El adaptador requiere cargar el modelo base Qwen3-4B-Instruct-2507, lo que implica aceptar su licencia y requisitos de hardware.
- No se especifica la longitud de contexto efectiva del adaptador; se hereda del modelo base pero no se valida en tareas de contexto largo.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/ridloabelian/nusadialek-qwen3-4b-lora
- Dataset de benchmark: https://huggingface.co/datasets/ridloabelian/nusadialek-bench
- Repositorio GGUF y Ollama: https://huggingface.co/ridloabelian/nusadialek-qwen3-4b-gguf
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
