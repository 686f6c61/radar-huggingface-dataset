# Rzoro/pocket-counsel-qwen2.5-3b-instruct-lora

## Resumen

Pocket-counsel-qwen2.5-3b-instruct-lora es un adaptador LoRA (Low-Rank Adaptation) publicado por el usuario Rzoro sobre el modelo base Qwen/Qwen2.5-3B-Instruct. El adaptador esta orientado a tareas legales y a flujos de recuperacion aumentada por generacion (RAG) con capacidad agentica, segun indican sus etiquetas ("legal", "agentic-rag", "tool-use", "pocket-counsel"). Se distribuye como un repositorio PEFT de aproximadamente 0,4 GB, lo que corresponde unicamente a los pesos del adaptador y no al modelo completo.

El modelo hereda la arquitectura transformer decoder-only de Qwen2.5-3B-Instruct, con 3.000 millones de parametros y una ventana de contexto nativa de 32.768 tokens (ampliable mediante RoPE scaling, segun la documentacion del modelo base). El adaptador anade un ajuste fino especifico sobre el dataset Rzoro/legal-rag-suite, cuyo contenido detallado no se especifica en la informacion disponible.

La relevancia de esta publicacion es limitada y de nicho: se trata de un adaptador de investigacion con cero descargas y cero likes en el momento de la consulta, acceso restringido (gated) y licencia qwen-research derivada del modelo base. No debe confundirse con un modelo legal de proposito general ni con una solucion lista para produccion; su interes radica en servir como ejemplo de adaptacion LoRA para dominios especializados con soporte de tool calling.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA (PEFT) |
| Parametros totales | 3.000 millones (modelo base); tamano del adaptador LoRA no disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (heredada del modelo base Qwen2.5-3B-Instruct) |
| Tipos de cuantizacion | No disponible para el adaptador; el modelo base admite cuantizacion GGUF, AWQ, GPTQ y bitsandbytes |
| Idiomas soportados | Ingles (segun la model card); el modelo base soporta multiples idiomas, pero el adaptador solo declara ingles |
| Licencia | qwen-research (etiquetada como "other" en el repositorio) |
| Formato de pesos | safetensors (adaptador LoRA en formato PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-3B-Instruct, un transformer decoder-only con atencion por causalidad estandar, normalizacion RMSNorm, activacion SwiGLU y embeddings de tokens de gran vocabulario (aproximadamente 151.000 tokens, segun la documentacion del modelo base). El adaptador LoRA congela los pesos del modelo base e inserta matrices de bajo rango en las capas de atencion y proyeccion, lo que reduce drasticamente el numero de parametros entrenables y el coste de almacenamiento (0,4 GB en total).

El entrenamiento se realizo sobre el dataset Rzoro/legal-rag-suite, segun la etiqueta del repositorio. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset, el rango del LoRA, el alpha, la tasa de aprendizaje ni si se aplicaron tecnicas de RLHF o DPO adicionales. Las etiquetas "agentic-rag" y "tool-use" sugieren que el dataset incluye ejemplos de llamadas a herramientas y de razonamiento multi-paso sobre documentos legales, pero no se aporta evidencia cuantitativa de ello.

## Capacidades

- Generacion de texto en ingles con estilo instructivo, heredada de Qwen2.5-3B-Instruct.
- Razonamiento sobre documentos legales y respuestas basadas en contexto recuperado (RAG), segun la orientacion declarada del adaptador.
- Soporte de tool calling y function calling, heredado del modelo base y presumiblemente reforzado por el dataset de entrenamiento.
- Razonamiento agentico multi-paso orientado a tareas de recuperacion y consulta legal.
- Capacidades matematicas y de codigo basicas, heredadas del modelo base, aunque no se declaran como objetivo del adaptador.
- Capacidades multilingues del modelo base presentes, pero el adaptador solo declara ingles; el rendimiento en otros idiomas no esta documentado.
- No se declaran capacidades de vision, audio ni modo de razonamiento extendido (thinking mode).

## Casos de uso

- Asistente de consulta legal interna: el adaptador puede integrarse en un pipeline RAG que recupere fragmentos de normativa o contratos y genere respuestas citando el contexto, aprovechando la ventana de 32.768 tokens para incluir varios documentos en el prompt.
- Clasificacion y extraccion de clausulas contractuales: con tool calling puede invocar funciones que estructuren la salida (por ejemplo, extraer partes, plazos y penalizaciones) en lugar de generar texto libre.
- Soporte a la revision documental en despachos pequenos: al ser un adaptador de 0,4 GB sobre un modelo de 3.000 millones de parametros, puede desplegarse en hardware modesto para tareas de triaje y primera lectura.
- Prototipado de agentes legales multi-paso: las etiquetas "agentic-rag" y "tool-use" lo hacen adecuado para experimentar con cadenas de recuperacion, verificacion y respuesta en entornos de investigacion.
- Generacion de borradores de respuestas a consultas frecuentes: con contexto recuperado de una base de conocimiento legal, el modelo puede redactar respuestas preliminares que un profesional revise.
- Evaluacion comparativa de adaptadores LoRA en dominio legal: sirve como referencia para medir como un ajuste fino de bajo rango sobre un modelo de 3.000 millones afecta a tareas de RAG y tool use frente al modelo base sin adaptar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador requiere cargar el modelo base Qwen2.5-3B-Instruct. En fp16, el modelo base ocupa aproximadamente 6 GB; con cuantizacion de 8 bits, unos 3-4 GB; con 4 bits (bitsandbytes o GGUF Q4), unos 2-2,5 GB. El adaptador anade un overhead minimo (menos de 1 GB).
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para fp16 (RTX 3060 Ti, RTX 4060, RTX 4070); A100 o H100 no son necesarias para este tamano.
- Cabe en GPU de consumo: si, en tarjetas con 6-8 GB o mas, especialmente con cuantizacion de 4 u 8 bits.
- Opciones de despliegue: transformers con PEFT, vLLM (con soporte de adaptadores LoRA), llama.cpp u Ollama (fusionando el adaptador en el modelo base y convirtiendo a GGUF), TGI (con adaptadores LoRA).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; para un modelo de 3.000 millones de parametros se esperan decenas de tokens por segundo en GPU de consumo, pero no se aportan mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Pocket-counsel-qwen2.5-3b-instruct-lora | 3.000 M (base) + LoRA | 32.768 tokens | qwen-research | Gated en Hugging Face | Adaptador legal con tool use; sin benchmarks publicados |
| Qwen2.5-3B-Instruct | 3.000 M | 32.768 tokens | qwen-research | Publico en Hugging Face | Modelo base sin ajuste legal; benchmarks publicados por Alibaba |
| Llama-3.2-3B-Instruct | 3.200 M | 128.000 tokens | Llama 3.2 Community License | Publico (gated) | Contexto mayor; sin adaptacion legal especifica |
| Phi-3.5-mini-instruct | 3.800 M | 128.000 tokens | MIT | Publico | Contexto mayor y licencia permisiva; sin adaptacion legal |

La comparativa se limita a caracteristicas estructurales: no hay datos de rendimiento del adaptador que permitan una comparacion cuantitativa con estas alternativas.

## Limitaciones y advertencias

- Acceso restringido: el repositorio es gated y requiere aceptar condiciones en Hugging Face antes de descargarlo.
- Licencia qwen-research: restringe el uso comercial; es necesario revisar los terminos del modelo base Qwen2.5 antes de cualquier despliegue productivo.
- Solo declara soporte de ingles; el rendimiento en castellano u otros idiomas no esta documentado y puede degradarse respecto al modelo base.
- Riesgo de alucinacion elevado en dominio legal: un modelo de 3.000 millones de parametros con un adaptador LoRA no garantiza precision normativa; toda salida debe ser revisada por un profesional.
- Sin benchmarks publicados: no hay evidencia cuantitativa de mejora sobre el modelo base en tareas legales, RAG o tool use.
- Cero descargas y cero likes: no hay validacion comunitaria ni informes de uso independientes.
- El adaptador no incluye los pesos del modelo base; es necesario descargar Qwen/Qwen2.5-3B-Instruct por separado y fusionar o cargar el LoRA con PEFT.
- No se especifican hiperparametros del LoRA (rango, alpha, capas objetivo), lo que dificulta reproducir el entrenamiento.
- No debe utilizarse como asesoramiento legal automatizado sin supervision humana.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Rzoro/pocket-counsel-qwen2.5-3b-instruct-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/Rzoro/legal-rag-suite
- Documentacion de PEFT: https://huggingface.co/docs/peft
- Repositorio de Qwen2.5: https://github.com/QwenLM/Qwen2.5
