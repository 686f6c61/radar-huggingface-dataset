# netprojects/Qwen3.8-27B-hermes-adapted-MLX-2.5bit

## Resumen
Qwen3.8-27B-hermes-adapted-MLX-2.5bit es una cuantizacion en formato MLX (Apple Silicon) del modelo harness-hub/Qwen3.8-27B-hermes-adapted, a su vez un LoRA adaptado con refuerzo (AsyncGRPO) sobre Qwen/Qwen3.8-27B para ser el modelo de un agente tipo Hermes orientado a tareas de ingenieria de software y terminal. El build lo publica el usuario netprojects bajo licencia Apache 2.0, pesa 11.8 GB y emplea una mezcla de cuantizacion por capas: 2 bits en proyecciones gate y up del MLP, 3 bits en proyecciones down, 4 bits en todas las proyecciones de atencion (incluida la atencion lineal Gated DeltaNet) y 4 bits en embeddings y capa de salida (afina, grupo 64), con una media de aproximadamente 3.65 bits por peso.
Es relevante porque demuestra un esquema de compresion agresivo que permite ejecutar un modelo de 27B en Macs de 24 GB (y, en modo estresado, de 16 GB) manteniendo una fidelidad aceptable frente a bf16: 44/50 aciertos en GSM8K, 85.4 % de coincidencia de siguiente token y KL de 0.2461 frente a bf16. El modelo es solo de texto: el codificador de vision esta eliminado respecto del base. El autor recomienda el build de 6 bits y advierte de que este 2.5-bit ha sido reemplazado por un LayerFit-MLX-2.5bit algo mas pequeno (11.5 GB) y multimodal.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con atencion lineal Gated DeltaNet (familia Qwen3.8), con capa MTP incluida; adaptador LoRA (rango 32, alpha 64) fusionado |
| Parametros totales | no disponible (el repo declara un tamano de 11.8 GB para el build 2.5-bit; el recuento de parametros no esta verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX cuantizado mixto: 2-bit (MLP gate/up), 3-bit (MLP down), 4-bit (atencion, Gated DeltaNet, embeddings, salida), afina con grupo 64; media ~3.65 bit/peso; hay builds 2.5-bit, 3-bit, 4-bit, 6-bit, 8-bit y bf16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (libreria `mlx`, ejecutable con mlx-lm / mlx-vlm / LM Studio MLX) |

## Arquitectura y entrenamiento
El modelo hereda la arquitectura de Qwen3.8-27B, un transformer hibrido que combina atencion estandar con capas de atencion lineal Gated DeltaNet, segun se deduce de la descripcion del propio build (menciona proyecciones de "linear-attention (Gated DeltaNet)" cuantizadas a 4 bits). La base fue un adaptador LoRA entrenado por harness-hub con refuerzo (AsyncGRPO en TRL, rango 32, alpha 64) sobre Qwen/Qwen3.8-27B, con checkpoint en el paso 160 de 1000 planificados, destinado a operar como modelo de Hermes Agent en tareas de software engineering y terminal. El adaptador se fusiono sobre el modelo base y se convirtio a MLX con mlx-vlm; la capa MTP del base se conserva y el codificador de vision se elimina, por lo que esta es una variante solo de texto.

La cuantizacion no es uniforme: se asignan 2 bits a las proyecciones gate y up del MLP (mas tolerantes al error), 3 bits a las proyecciones down, y 4 bits a todas las proyecciones de atencion y a los embeddings y la capa de salida, usando cuantizacion afina con grupo de tamano 64. El resultado es una media de aproximadamente 3.65 bits por peso. El autor documenta los resultados del adaptador bajo Hermes Agent con el modo de razonamiento desactivado: SWE-bench Pro (hard 51) pasa de 29.4 % a 43.1 % y Terminal-Bench 2.1 de 44.7 % a 58.8 % respecto al base, consumiendo menos del 40 % de los turnos del base en las tareas que ambos resuelven y aproximadamente la mitad de tokens generados; con el modo de razonamiento desactivado iguala al base con su esfuerzo maximo (xhigh) con 3.5 a 4.4 veces menos tokens.

## Capacidades
- Generacion de texto orientada a agentes y conversaciones multi-turno.
- Ingenieria de software asistida: resolucion de tareas tipo SWE-bench y ejecucion de tareas de terminal (Terminal-Bench).
- Uso como backend de un arnés de agentes (Hermes Agent) con llamadas a herramientas del arnés y razonamiento en varios pasos.
- Adaptacion especifica a tareas de codigo sobre repositorios reales, gracias al entrenamiento con recompensa sobre trayectorias de agente.
- Modo de razonamiento configurable mediante la plantilla de chat (`enable_thinking`), aunque el autor recomienda dejarlo desactivado porque el adaptador se entreno y evaluo sin razonamiento.
- Razonamiento matematico basico: el build obtiene 44/50 en GSM8K (50 preguntas).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision: no soportada en este build (el codificador de vision se ha eliminado).
- Audio: no disponible.

## Casos de uso
- Agente de programacion en local para Mac: usar Hermes Agent apuntando al servidor OpenAI-compatible de mlx-lm (`mlx_lm.server --model ... --chat-template-args '{"enable_thinking": false}'`) para que el modelo proponga parches, ejecute comandos y resuelva issue de repositorios sin sacar codigo de la maquina.
- Asistente de terminal en un Mac de 24 GB: el build ocupa 11.8 GB y requiere ~13.8 GB de pico con un prompt de 8K tokens, por lo que cabe en un Mac con 24 GB y permite sesiones de terminal asistidas localmente.
- Revision y modificacion de codigo en pipelines internos: integrar via cliente OpenAI-compatible con el endpoint de mlx-lm y limitar el contexto a unos miles de tokens para mantener el uso de memoria dentro de los margenes recomendados.
- Tareas de refactorizacion por lotes: gracias al entrenamiento con recompensa orientado a reducir turnos y tokens (hasta ~2 veces menos tokens generados que el base en las tareas resueltas), encaja en flujos donde cada llamada tiene coste de contexto y se necesita una trayectoria corta.
- Evaluacion y prototipado de agentes de codigo en estaciones de trabajo sin GPU NVIDIA: sirve para validar arneses y prompts de agentes en hardware Apple Silicon antes de mover la carga a servir en GPU.
- Apps de escritorio con LM Studio (backend MLX): seleccionar este modelo como modelo de chat para un asistente local de codigo mientras el usuario trabaja, aceptando el coste en fidelidad de la cuantizacion 2.5-bit.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks propios del build 2.5-bit en la informacion disponible mas alla de GSM8K y las metricas de fidelidad frente a bf16. La tabla siguiente recoge los datos publicados en la model card para comparar los distintos builds del mismo modelo:

| Build | Tamano | Coincidencia de siguiente token vs bf16 | KL vs bf16 | GSM8K (50 preguntas) | Memoria pico con prompt de 8K | RAM de Mac sugerida |
|---|---|---|---|---|---|---|
| MLX bf16 (referencia) | 55.6 GB | referencia | referencia | 45/50 | 53.4 GB | 96 GB+ |
| MLX 8bit | 30.0 GB | 99.2 % | 0.0004 | 45/50 | 29.7 GB | 48 GB+ |
| MLX 6bit (recomendado) | 23.1 GB | 98.5 % | 0.0015 | 46/50 | 23.4 GB | 36 GB+ |
| MLX 4bit | 16.3 GB | 96.1 % | 0.0192 | 43/50 | 17.1 GB | 32 GB+ |
| MLX 3bit | 13.8 GB | 91.7 % | 0.0824 | 45/50 | 14.6 GB | 24 GB+ |
| MLX 2.5bit (este build) | 11.8 GB | 85.4 % | 0.2461 | 44/50 | 13.8 GB | 24 GB+ |

Resultados del adaptador (modelo base Qwen3.8-27B frente a hermes-adapted, bajo Hermes Agent y con el modo de razonamiento desactivado):

| Benchmark | Base | hermes-adapted | Condiciones |
|---|---|---|---|
| SWE-bench Pro (hard 51) | 29.4 % | 43.1 % | thinking off; <40 % de turnos del base en tareas compartidas y ~2x menos tokens generados |
| Terminal-Bench 2.1 | 44.7 % | 58.8 % | thinking off |
| Equivalencia con base xhigh | — | mismo nivel con thinking off | 3.5-4.4x menos tokens |

## Requisitos de hardware
- VRAM/RAM unificada estimada: 11.8 GB de pesos; pico medido de 13.8 GB con un prompt de 8K tokens. No aplica memoria separada de GPU: es un modelo MLX para Apple Silicon con memoria unificada.
- GPU/equipo recomendado: Mac de 24 GB o superior. La model card indica 24 GB+ como memoria sugerida; en 16 GB se considera un caso estresado (cerrar apps, mantener prompts de pocos miles de tokens).
- Ajuste fino de memoria: en Macs de 16 GB, subir el limite de memoria cableada con `sudo sysctl iogpu.wired_limit_mb=12800` (hasta reinicio).
- Opciones de despliegue: mlx-lm (`>=0.32.2`), incluyendo `mlx_lm.server` con slot OpenAI-compatible; mlx-vlm; LM Studio (backend MLX). Hay builds GGUF del mismo modelo para llama.cpp y Ollama (IQ2_M de 10.5 GB, Q3_K_M, Q4_K_M, Q6_K, Q8_0).
- Latencia y throughput: no disponibles; no se han publicado medidas de tokens por segundo para este build.
- Alternativas por memoria: 3-bit (13.8 GB) o LayerFit 3-bit (13.1 GB) en 24 GB; 4-bit (16.3 GB) en 32 GB; 6-bit (23.1 GB) en 36-48 GB; 8-bit (30.0 GB) en 64 GB; bf16 (55.6 GB) en 128 GB.

## Comparativa con modelos similares
No se dispone de datos comparativos con otros modelos de la misma categoria en la informacion proporcionada. La comparativa interna entre builds del mismo modelo es la siguiente:

| Modelo | Parametros | Contexto | Fidelidad vs bf16 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-hermes-adapted-MLX-2.5bit (este build) | 27B (segun nombre; sin verificar) | no disponible | 85.4 % next-token; KL 0.2461 | Apache 2.0 | Hugging Face, 315 descargas |
| Qwen3.8-27B-hermes-adapted-MLX-6bit | 27B (segun nombre; sin verificar) | no disponible | 98.5 % next-token; KL 0.0015 | Apache 2.0 | Hugging Face |
| Qwen3.8-27B-hermes-adapted-MLX-4bit | 27B (segun nombre; sin verificar) | no disponible | 96.1 % next-token; KL 0.0192 | Apache 2.0 | Hugging Face |
| Qwen3.8-27B-hermes-adapted-LayerFit-MLX-2.5bit (sucesor) | 27B (segun nombre; sin verificar) | no disponible | no disponible (el autor lo describe como mas cercano al original) | Apache 2.0 | Hugging Face |

No se han encontrado en la informacion disponible modelos alternativos externos con los que establecer una comparativa de rendimiento.

## Limitaciones y advertencias
- Cuantizacion agresiva: este build solo reproduce el 85.4 % de siguiente token de bf16 y tiene KL 0.2461, el peor de todos los builds. El propio autor califica el 6-bit como el equilibrio recomendado y orienta el 2.5-bit a Macs con poca memoria.
- Build sustituido: la model card marca este build como reemplazado por Qwen3.8-27B-hermes-adapted-LayerFit-MLX-2.5bit (11.5 GB, mas fiel al original y con soporte de imagenes). Este sigue publicado solo para configuraciones existentes.
- Solo texto: el codificador de vision se elimina, por lo que este build no acepta imagenes.
- Entrenado y evaluado con el modo de razonamiento desactivado: el autor recomienda mantenerlo asi (`enable_thinking: false`). Usarlo en modo razonamiento puede degradar la calidad y el consumo de tokens respecto a los numeros publicados.
- Las cifras de SWE-bench Pro y Terminal-Bench 2.1 son del adaptador completo bajo Hermes Agent, no del build cuantizado a 2.5 bits; no hay mediciones de esos benchmarks sobre esta cuantizacion concreta.
- Alucinacion y sesgos: no disponibles en la informacion proporcionada. Cualquier despliegue en produccion deberia contemplar evaluacion propia de alucinacion y calidad de codigo antes de automatizar acciones.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las obligaciones de atribucion al distribuir el modelo o derivados.
- No se dispone de longitud de contexto documentada para este build; la model card solo indica medir un prompt de 8K tokens para estimar la memoria pico (13.8 GB).
- El recuento de parametros no esta verificado; el tamano de 27B viene del identificador del modelo, no de un recuento de pesos documentado en esta ficha.
- 315 descargas y 0 likes en Hugging Face: la adopcion y validacion por parte de la comunidad son limitadas.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/netprojects/Qwen3.8-27B-hermes-adapted-MLX-2.5bit
- Modelo base (adaptador): https://huggingface.co/harness-hub/Qwen3.8-27B-hermes-adapted
- Modelo Qwen base: https://huggingface.co/Qwen/Qwen3.8-27B
- Hermes Agent: https://github.com/NousResearch/hermes-agent
- Build sucesor LayerFit 2.5-bit: https://huggingface.co/netprojects/Qwen3.8-27B-hermes-adapted-LayerFit-MLX-2.5bit
- Builds MLX del mismo modelo: https://huggingface.co/netprojects/Qwen3.8-27B-hermes-adapted-MLX-6bit, https://huggingface.co/netprojects/Qwen3.8-27B-hermes-adapted-MLX-8bit, https://huggingface.co/netprojects/Qwen3.8-27B-hermes-adapted-MLX-4bit, https://huggingface.co/netprojects/Qwen3.8-27B-hermes-adapted-MLX-3bit, https://huggingface.co/netprojects/Qwen3.8-27B-hermes-adapted-MLX-bf16, https://huggingface.co/netprojects/Qwen3.8-27B-hermes-adapted-MLX-adapter
- Builds GGUF del mismo modelo: https://huggingface.co/netprojects/Qwen3.8-27B-hermes-adapted-GGUF
- Listado de modelos del autor: https://huggingface.co/netprojects
