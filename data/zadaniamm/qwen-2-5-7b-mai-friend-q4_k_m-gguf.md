# zadaniamm/qwen-2.5-7b-mai-friend-Q4_K_M-GGUF

## Resumen

`zadaniamm/qwen-2.5-7b-mai-friend-Q4_K_M-GGUF` es una cuantizacion en formato GGUF (tipo Q4_K_M) de un fine-tuning derivado de Qwen2.5-7B, publicada por el usuario zadaniamm. El modelo base del que procede es `zadaniamm/qwen-2.5-7b-mai-friend-merged-bf16`, un checkpoint fusionado (merged) que a su vez parte de la familia Qwen2.5 de Alibaba. La conversion a GGUF se realizo con llama.cpp mediante el espacio GGUF-my-repo de ggml.ai, lo que indica que el proceso fue automatizado y no incluye ajustes manuales de tokenizer ni de plantilla de chat.

El interes de esta ficha es acotado: no se trata de un modelo original ni de una release oficial, sino de un artefacto de cuantizacion de un fine-tuning personal de 7.615.616.512 parametros (unos 7,6 mil millones) orientado al idioma indonesio. El repositorio ocupa 4,7 GB y acumula 164 descargas y 0 likes en el momento de la consulta, lo que sugiere un uso muy minoritario. La licencia declarada es CC-BY-NC-4.0, es decir, no permite uso comercial.

La relevancia practica es limitada para produccion: se desconoce el dataset de fine-tuning, no hay benchmarks publicados, la model card es la plantilla generica de GGUF-my-repo y el unico idioma declarado es el indonesio. Resulta util, eso si, como ejemplo de despliegue local de un derivado de Qwen2.5 en hardware de consumo mediante llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5); no se detalla en la model card |
| Parametros totales | 7.615.616.512 (dato de safetensors del modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card; los ejemplos de llama.cpp usan `-c 2048` |
| Tipos de cuantizacion | Q4_K_M (esta variante); el repo base esta en bf16 |
| Idiomas soportados | Indonesio (id), segun el campo `language` |
| Licencia | CC-BY-NC-4.0 (no comercial) |
| Formato de pesos | GGUF (fichero `qwen-2.5-7b-mai-friend-merged-bf16-q4_k_m.gguf`); el base en safetensors/bf16 |
| Tamano del repositorio | 4,7 GB |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

La model card no aporta informacion sobre la arquitectura interna mas alla de la herencia de Qwen2.5, familia basada en transformers decoder-only con atencion causal, RoPE y normalizacion RMSNorm, aunque estos detalles no se confirman en la documentacion disponible. El checkpoint del que deriva esta etiquetado como "merged", lo que habitualmente indica la fusion de un adaptador (por ejemplo LoRA) con los pesos base mediante una herramienta como mergekit o PEFT; no se especifica el metodo exacto ni los hiperparametros de la fusion.

Tampoco se documentan los datos de entrenamiento: no hay numero de tokens, composicion del dataset, ni indicios de RLHF, DPO o SFT. La unica pista es el idioma declarado (indonesio) y el nombre "mai-friend", que sugiere un ajuste orientado a conversacion o acompanamiento, pero es una inferencia no verificada. La conversion a GGUF se hizo con llama.cpp y el espacio GGUF-my-repo, sin innovaciones tecnicas destacables (no hay decodificacion especulativa, atencion lineal ni variantes hibridas documentadas).

## Capacidades

- Generacion de texto en indonesio, idioma principal declarado por el autor.
- Conversacion multi-turno, presumiblemente con plantilla de chat de Qwen2.5 (no confirmado en la model card).
- Razonamiento basico y respuesta a instrucciones, heredados del modelo base Qwen2.5-7B.
- Generacion de codigo y matematicas: capacidad esperable por herencia de Qwen2.5, pero no verificada ni medida en este fine-tuning.
- Tool calling / function calling: no documentado; no se puede asumir que el fine-tuning lo preserve.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: limitadas al indonesio segun el campo `language`; el resto de idiomas no esta garantizado.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Prototipado local de asistentes conversacionales en indonesio: el GGUF Q4_K_M permite ejecutar el modelo en un portatil con GPU de consumo mediante llama.cpp u Ollama, util para validar ideas sin coste de API.
- Experimentacion con fine-tunings comunitarios: sirve como caso de estudio de como un adaptador fusionado se cuantiza y se despliega, comparando la salida con Qwen2.5-7B-Instruct original.
- Traduccion y redaccion asistida en indonesio: para tareas de resumen o reescritura de textos en ese idioma, siempre con revision humana dado el riesgo de alucinacion.
- Educacion e investigacion: uso en entornos academicos para estudiar el efecto de la cuantizacion Q4_K_M sobre un modelo ajustado, midiendo degradacion respecto a bf16.
- Chatbot de acompanamiento en prototipos no comerciales: el nombre "mai-friend" sugiere este proposito; valido solo en demos, nunca en produccion con usuarios reales sin evaluacion previa.
- Despliegue en edge o sin conexion: al ocupar 4,7 GB, cabe en dispositivos con 6-8 GB de VRAM o en CPU con suficiente RAM, util para entornos aislados.
- Pruebas de integracion con llama-server: el propio README ofrece comandos para levantar un servidor compatible con la API de OpenAI, lo que facilita pruebas de integracion en pipelines internos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 4,5-5,5 GB con Q4_K_M (4,7 GB de pesos mas overhead de contexto y cache KV).
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090; en datacenter, A100 o H100 solo si se necesita concurrencia alta, ya que el modelo es pequeno para esas GPUs.
- Cabe en GPU de consumo: si, en cualquier GPU con 6 GB o mas de VRAM; tambien en Apple Silicon con memoria unificada de 8 GB en adelante.
- Opciones de despliegue: llama.cpp (CLI y llama-server), Ollama, LM Studio, y potencialmente vLLM o TGI si se dispone de los pesos en safetensors del repo base.
- Latencia y throughput estimados: no disponibles; dependeran del hardware y de la longitud de contexto configurada (los ejemplos del README usan 2048 tokens).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| zadaniamm/qwen-2.5-7b-mai-friend-Q4_K_M-GGUF | 7,6 B | No disponible | CC-BY-NC-4.0 | Hugging Face (164 descargas) | Fine-tuning comunitario en indonesio, sin benchmarks |
| Qwen/Qwen2.5-7B-Instruct | 7,6 B | 32.768 tokens (ampliable) | Apache 2.0 (modelo oficial) | Hugging Face, muy extendido | Base oficial, benchmarks publicados, uso comercial permitido |
| Mistral-7B-Instruct-v0.3 | 7,2 B | 32.768 tokens | Apache 2.0 | Hugging Face | Alternativa generalista con buen soporte de tool calling |
| Llama-3.1-8B-Instruct | 8,0 B | 128.000 tokens | Llama 3.1 Community License | Hugging Face | Contexto mucho mayor y ecosistema amplio |

## Limitaciones y advertencias

- Licencia CC-BY-NC-4.0: prohibido el uso comercial sin autorizacion expresa del autor.
- Ausencia total de documentacion sobre el dataset de fine-tuning, lo que impide evaluar sesgos, contaminacion o calidad.
- Riesgo alto de alucinacion: no hay evaluaciones publicadas y el ajuste parece de tipo conversacional, propenso a respuestas plausibles pero incorrectas.
- Idioma limitado al indonesio segun el autor; el rendimiento en castellano u otros idiomas no esta garantizado y probablemente sea deficiente.
- Longitud de contexto no declarada; los ejemplos usan 2048 tokens, muy por debajo de los 32.768 de Qwen2.5-7B-Instruct.
- La cuantizacion Q4_K_M introduce perdida de precision respecto a bf16; sin benchmarks no se puede cuantificar el deterioro.
- Modelo de un autor individual con 0 likes y sin mantenimiento aparente: riesgo de abandono y falta de soporte.
- No se confirma que conserve tool calling ni la plantilla de chat original de Qwen2.5; verificar antes de integrar.
- No apto para produccion sin una evaluacion propia exhaustiva y sin revisar la procedencia legal de los datos de ajuste.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/zadaniamm/qwen-2.5-7b-mai-friend-Q4_K_M-GGUF
- Modelo base fusionado: https://huggingface.co/zadaniamm/qwen-2.5-7b-mai-friend-merged-bf16
- Espacio GGUF-my-repo: https://huggingface.co/spaces/ggml-org/gguf-my-repo
- Repositorio llama.cpp: https://github.com/ggerganov/llama.cpp
