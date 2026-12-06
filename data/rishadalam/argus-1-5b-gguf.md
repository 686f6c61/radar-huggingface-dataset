# rishadalam/Argus-1.5B-GGUF

## Resumen

Argus-1.5B-GGUF es un modelo conversacional de 1.543.714.304 parametros (aproximadamente 1,5 mil millones) publicado por el usuario rishadalam en Hugging Face. Se distribuye unicamente en formato GGUF, cuantizado en Q4_K_M, y esta pensado para su uso con llama.cpp y Ollama. El nombre del archivo de pesos (Qwen2.5-1.5B-Instruct.Q4_K_M.gguf) indica que deriva de Qwen2.5-1.5B-Instruct, un modelo de la familia Qwen2 de Alibaba, aunque el autor no lo confirma explicitamente en la model card.

La model card es extremadamente escueta: se limita a indicar que el modelo fue afinado y convertido a GGUF con Unsloth, y a mostrar comandos de ejemplo para llama-cli y llama-mtmd-cli. No se documentan datos de entrenamiento, composicion del dataset, licencia, idiomas ni resultados de evaluacion. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el tamano total del repo es de 1,0 GB.

Por su tamano y formato, el interes practico del modelo radica en su despliegue ligero en hardware de consumo, no en capacidades frontier. Cualquier evaluacion seria requiere contrastarlo con el modelo base del que parece derivar, ya que la informacion publicada por el autor no permite verificar el alcance real del afinamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2, segun el nombre del archivo de pesos; no confirmado en la model card) |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el modelo base Qwen2.5-1.5B-Instruct soporta 32.768 tokens; el autor no lo especifica) |
| Tipos de cuantizacion | Q4_K_M (unico archivo publicado) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La model card no describe la arquitectura. Por el nombre del archivo de pesos (Qwen2.5-1.5B-Instruct.Q4_K_M.gguf) y la etiqueta qwen2 del repositorio, cabe inferir que se trata de un transformer decoder-only de la familia Qwen2, con 1.543.714.304 parametros, afinado mediante fine-tuning y posteriormente convertido a GGUF con la libreria Unsloth. El autor afirma que el entrenamiento fue "2x faster with Unsloth", lo que sugiere el uso de LoRA o QLoRA sobre el modelo base, pero no se detalla el metodo exacto, el numero de tokens de entrenamiento ni la composicion del dataset.

No hay informacion sobre RLHF, DPO, decodificacion especulativa, atencion lineal ni ninguna otra innovacion tecnica. Tampoco se especifica si el afinamiento fue supervisado (SFT) o si incluyo preferencias. Cualquier afirmacion sobre el proceso de entrenamiento mas alla de lo citado seria especulativa.

## Capacidades

- Generacion de texto conversacional multi-turno, segun la etiqueta conversational del repositorio.
- Instrucciones en formato chat, invocables con llama-cli --jinja (plantilla Jinja de chat).
- Compatibilidad con endpoints (etiqueta endpoints_compatible), lo que sugiere uso via API compatible con OpenAI en plataformas de despliegue.
- El comando llama-mtmd-cli aparece en la model card, pero no hay evidencia de que el modelo sea multimodal; probablemente sea una plantilla generica de la model card.
- Capacidades de codigo, matematicas, tool calling o agentes: no documentadas por el autor.
- Capacidades multilingues: no documentadas.

## Casos de uso

- Prototipado rapido de asistentes conversacionales en local: al ser un GGUF Q4_K_M de 1,5B, se puede cargar con llama.cpp u Ollama en un portatil y probar flujos de chat sin infraestructura cloud.
- Despliegue en dispositivos con recursos limitados: el archivo Q4_K_M ocupa aproximadamente 1 GB, por lo que cabe en GPUs de consumo con 4 GB o menos de VRAM y en CPU con RAM suficiente.
- Fine-tuning posterior sobre el modelo: al derivar de Qwen2.5-1.5B-Instruct y estar etiquetado con unsloth, sirve como punto de partida para nuevos ajustes con LoRA en una sola GPU.
- Integracion en pipelines compatibles con OpenAI: la etiqueta endpoints_compatible permite enchufarlo en frameworks que esperan una API tipo OpenAI, util para pruebas de integracion.
- Chatbot de soporte interno de bajo coste: para tareas de clasificacion, resumen o respuesta a preguntas frecuentes donde no se requiere razonamiento complejo.
- Educacion y experimentacion: modelo pequeno y ligero para ensenar tecnicas de cuantizacion, conversion a GGUF y despliegue con llama.cpp.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,2-1,5 GB con la cuantizacion Q4_K_M (el archivo pesa cerca de 1 GB y hay overhead de contexto y KV cache).
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM; RTX 3050, RTX 4060, RTX 4090, A100 o H100 funcionan sin problema, aunque las GPU de gama alta estan sobredimensionadas para este modelo.
- Cabe en GPU de consumo: si, en practicamente todas las GPU dedicadas modernas y en muchas integradas con memoria compartida suficiente.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), Ollama (la model card incluye un Modelfile), y cualquier runtime compatible con GGUF. No se menciona soporte de vLLM ni TGI para este repositorio.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Argus-1.5B-GGUF | 1,54B | no disponible | GGUF Q4_K_M | no disponible | Hugging Face (0 descargas) |
| Qwen2.5-1.5B-Instruct | 1,54B | 32.768 tokens | safetensors, GGUF | Apache 2.0 (modelo base de Qwen) | Hugging Face, ampliamente usado |
| Llama 3.2 1B Instruct | 1,24B | 128.000 tokens | safetensors, GGUF | Llama 3.2 Community License | Hugging Face, ampliamente usado |
| Gemma 2 2B Instruct | 2,6B | 8.192 tokens | safetensors, GGUF | Gemma Terms of Use | Hugging Face, ampliamente usado |

La comparativa se basa en caracteristicas publicas de los modelos alternativos; no hay datos de rendimiento de Argus-1.5B-GGUF que permitan comparar calidad.

## Limitaciones y advertencias

- La model card no especifica licencia, lo que impide determinar si el uso comercial esta permitido; hay que contactar con el autor o asumir el riesgo.
- No se documentan los datos de entrenamiento ni el metodo de afinamiento, por lo que no se puede evaluar el riesgo de sesgos introducidos.
- Riesgo de alucinacion inherente a un modelo de 1,5B; no apto para tareas que requieran alta fidelidad factual sin verificacion.
- Idiomas soportados no declarados; el rendimiento fuera del ingles y el chino (idiomas principales del modelo base Qwen) es incierto.
- Longitud de contexto no declarada; aunque el modelo base soporte 32.768 tokens, el afinamiento podria haberla reducido.
- Repositorio con 0 descargas y 0 likes: sin validacion por parte de la comunidad, sin issues ni discusiones que permitan detectar problemas.
- Solo se publica una cuantizacion (Q4_K_M); no hay versiones en FP16, Q8_0 ni otras, lo que limita la evaluacion de la perdida por cuantizacion.
- El uso de llama-mtmd-cli en la model card puede confundir: no hay evidencia de capacidades multimodales.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/rishadalam/Argus-1.5B-GGUF
- Unsloth (herramienta de fine-tuning y conversion): https://github.com/unslothai/unsloth
- Modelo base probable, Qwen2.5-1.5B-Instruct: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Ollama: https://ollama.com
