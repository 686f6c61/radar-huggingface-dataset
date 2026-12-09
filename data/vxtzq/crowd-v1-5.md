# Vxtzq/Crowd-v1.5

## Resumen
Crowd-v1.5 es un modelo de lenguaje de aproximadamente 1.000 millones de parametros desarrollado por el proyecto comunitario CrowdGPT (autor Vxtzq). Se presenta como la segunda arquitectura de un proyecto de entrenamiento distribuido en el que participantes aportan capacidad de computo para entrenar un modelo compartido. No es una release convencional de pesos preentrenados: se distribuye con pesos parcialmente entrenados para que los clientes de CrowdGPT los descarguen y continuen el entrenamiento de forma colectiva.

El modelo emplea una arquitectura transformer con atencion de consulta agrupada (GQA), RoPE, SwiGLU, weight tying y una ventana de contexto maxima de 2048 tokens. Incorpora un componente poco habitual denominado EngramMemory, una tabla de embeddings dispersa alojada en CPU con 227.865 buckets que actua como memoria asociativa de n-gramas. El vocabulario es de 151.669 tokens.

La relevancia de esta ficha es acotada: el propio autor indica que el entrenamiento ha fallado y que el estado es "training in progress". Los pesos contienen conocimiento linguistico parcial y no debe esperarse texto coherente. Resulta util como referencia de formato de pesos y definicion de arquitectura para el ecosistema CrowdGPT, no como modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con GQA, RoPE y SwiGLU |
| Parametros totales | 1.007.787.392 (~1B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | No disponible (pesos publicados en bf16) |
| Idiomas soportados | "ia" (codigo de idioma declarado; idioma no identificado) |
| Licencia | MIT |
| Formato de pesos | safetensors (model_bf16.safetensors, engram_bf16.safetensors) |
| Dimension oculta | 1536 |
| Capas | 24 |
| Cabezas de atencion | 16 (4 cabezas KV) |
| Dimension de cabeza | 96 |
| Dimension MLP | 2560 |
| Vocabulario | 151.669 |
| Weight tying | Si |
| Engram buckets | 227.865 (parametros en CPU) |
| Tamano del repo | 566,1 GB |

## Arquitectura y entrenamiento
La arquitectura es un transformer decoder-only de 24 capas con dimension oculta 1536 y MLP SwiGLU de dimension intermedia 2560. La atencion usa GQA con 16 cabezas de consulta y 4 cabezas KV (factor de repeticion 4), dimension de cabeza 96 y RoPE con theta 10000. La atencion es causal y fragmentada (chunked), con weight tying entre la matriz de embedding y la cabeza de salida. La inicializacion es una distribucion normal con sigma 0.02.

El elemento diferencial es EngramMemory: una tabla de embeddings dispersa de 227.865 buckets alojada en CPU que se consulta mediante hashing de pares de tokens consecutivos (multiplicador 1000003). Funciona como una memoria de n-gramas asociativa que complementa la atencion. El autor menciona 350 millones de parametros adicionales en CPU asociados a este componente.

El entrenamiento declara 30.000 millones de tokens, usando los datasets openbmb/Ultra-FineWeb-L3, HuggingFaceFW/fineweb y Vxtzq/CrowdGPT. No se documentan fases de RLHF, DPO ni ajuste por instrucciones. El autor indica explicitamente que el entrenamiento fallo y que el proceso sigue en curso, por lo que los pesos son parciales. No hay informacion sobre la composicion exacta del dataset ni sobre el regimen de entrenamiento distribuido.

## Capacidades
- Generacion de texto: capacidad limitada y parcial, segun el propio autor no debe esperarse coherencia.
- Razonamiento y matematicas: no documentado; improbable con pesos parciales.
- Generacion de codigo: no documentada.
- Tool calling / function calling: no soportado ni documentado.
- Agentes y razonamiento multi-paso: no soportado.
- Capacidades multilingues: el unico idioma declarado es "ia", sin identificacion clara.
- Memoria de n-gramas via EngramMemory: mecanismo interno, no una capacidad de usuario.
- Modo thinking, vision o audio: no disponibles.

## Casos de uso
- Investigacion sobre entrenamiento distribuido: el modelo sirve como definicion de arquitectura y formato de pesos de referencia para implementar clientes de CrowdGPT que descarguen y continuen el entrenamiento.
- Estudio de mecanismos EngramMemory: util para investigadores que quieran reproducir o analizar el componente de memoria asociativa de n-gramas en CPU frente a atencion puramente en GPU.
- Pruebas de infraestructura de inferencia: permite validar pipelines de carga de safetensors, tokenizer y ejecucion en bf16 antes de escalar a modelos mayores.
- Benchmarking de arquitecturas de ~1B con GQA y RoPE: sirve como caso base para comparar configuraciones de cabezas KV y dimension de cabeza.
- Desarrollo de herramientas de entrenamiento colaborativo: el repo y el codigo de inferencia (aunque marcado como obsoleto) sirven de punto de partida para integraciones.
- Docencia sobre fallos en entrenamiento: el caso documenta un entrenamiento fallido con 30B tokens, util para analizar causas y diagnosticos.
- No es adecuado para atencion al cliente, generacion de codigo en produccion, agentes ni ninguna tarea que requiera texto coherente.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia en bf16: aproximadamente 2 GB para el modelo principal (1B parametros a 2 bytes), mas overhead de activaciones y cache KV.
- Cache KV: con 4 cabezas KV de dimension 96 y 24 capas, el cache es reducido; a 2048 tokens supone decenas de MB en bf16.
- EngramMemory: la tabla de 227.865 x 1536 en CPU ocupa aproximadamente 1,4 GB en float32 o 0,7 GB en bf16, alojada en RAM, no en VRAM.
- GPU recomendadas: cualquier GPU consumer con 4-6 GB de VRAM es suficiente para el modelo principal (RTX 3060, RTX 4060, RTX 4090). Para entrenamiento o fine-tuning se requieren GPUs mayores (A100, H100) por el coste de optimizador y estados.
- Cabe en GPU consumer: si, en la mayoria de tarjetas con 4 GB o mas.
- Opciones de despliegue: el autor proporciona codigo de inferencia propio basado en PyTorch y safetensors, marcado como obsoleto y solo para pruebas. No hay soporte confirmado en vLLM, llama.cpp, Ollama ni TGI, y el componente EngramMemory complica la integracion con esos motores.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado | Disponibilidad |
|---|---|---|---|---|---|
| Crowd-v1.5 | ~1B | 2048 | MIT | Entrenamiento fallido / en curso | Pesos parciales en HF |
| TinyLlama-1.1B | 1,1B | 2048 | Apache 2.0 | Entrenado completo | Pesos completos, amplio ecosistema |
| Llama 3.2 1B | 1,2B | 128K | Llama 3.2 Community | Entrenado completo | Pesos completos, soporte en vLLM/llama.cpp |
| Qwen2.5-1.5B | 1,5B | 32K | Apache 2.0 | Entrenado completo | Pesos completos, amplio soporte |

La comparativa es meramente estructural: Crowd-v1.5 no es funcionalmente comparable porque sus pesos son parciales y el entrenamiento fallo. Frente a alternativas de ~1B completamente entrenadas, no ofrece garantias de coherencia ni soporte en motores de inferencia estandar.

## Limitaciones y advertencias
- Pesos parcialmente entrenados: el autor indica que el entrenamiento fallo y que no debe esperarse texto coherente.
- Estado "training in progress": la model card advierte que la version puede cambiar y que el codigo de inferencia sera deprecado.
- Riesgo elevado de alucinacion y salidas sin sentido por el estado incompleto de los pesos.
- Contexto limitado a 2048 tokens, muy por debajo de los modelos actuales de su tamano.
- Idioma declarado "ia" sin identificacion clara; no hay evidencia de capacidades multilingues reales.
- Sin fases de RLHF, DPO ni ajuste por instrucciones: no es un modelo de chat.
- Componente EngramMemory con parametros en CPU: complica el despliegue en motores estandar y anade dependencia de RAM.
- Licencia MIT: permite uso comercial segun los terminos, pero el estado del modelo hace inviable su uso en produccion.
- Repositorio de 566,1 GB: el peso del repo es desproporcionado para un modelo de 1B y puede encarecer la descarga.
- Sin benchmarks publicados: no hay evidencia cuantitativa de rendimiento.
- No recomendado para ninguna aplicacion en produccion.

## Enlaces
- Hugging Face: https://huggingface.co/Vxtzq/Crowd-v1.5
- Repositorio GitHub: https://github.com/Vxtzq/CrowdGPT
- Sitio del proyecto: https://crowdgpt.net
- Dataset Ultra-FineWeb-L3: https://huggingface.co/datasets/openbmb/Ultra-FineWeb-L3
- Dataset FineWeb: https://huggingface.co/datasets/HuggingFaceFW/fineweb
- Dataset CrowdGPT: https://huggingface.co/datasets/Vxtzq/CrowdGPT
