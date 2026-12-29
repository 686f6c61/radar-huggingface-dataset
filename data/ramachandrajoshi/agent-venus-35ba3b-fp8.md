# ramachandrajoshi/Agent-Venus-35BA3B-FP8

## Resumen
Agent-Venus-35BA3B-FP8 es una cuantizacion no oficial en FP8 de inclusionAI/Agent-Venus-35BA3B, un modelo multimodal de tipo MoE disenado para tareas de agente, razonamiento, uso de herramientas y control de ordenador. La conversion ha sido realizada por la comunidad (ramachandrajoshi) siguiendo la receta y el diseno de ficheros de Qwen/Qwen4-35B-A3B-FP8, la version FP8 oficial del modelo base sobre el que se afinio Agent-Venus. El resultado reduce el peso de 114 GB a 60 GB, manteniendo sin cuantizar la atencion, los routers, los expertos compartidos, el tower de vision y las embeddings.

El checkpoint publica 56.823.261.843 parametros de pesos completos en el Hub, con una ventana de contexto y una arquitectura cuyos valores concretos no aparecen en la informacion proporcionada (el nombre comercial indica 35B totales y A3B de activacion). La actualizacion del 26 de diciembre de 2026 sustituye la cabeza de prediccion multi-token (MTP) por la de Qwen/Qwen4-35B-A3B-FP8, lo que mejora la tasa de aceptacion en decodificacion especulativa y eleva el rendimiento de 206 a 288 tokens/s en codigo/JSON y de 149 a 188 tokens/s en chat. El modelo esta bajo licencia Apache-2.0 y soporta ingles y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer multimodal (tipo qwen4_moe), con atencion y atencion lineal, tower de vision y cabeza MTP para decodificacion especulativa |
| Parametros totales | 56.823.261.843 (metadatos del Hub); el nombre indica 35B |
| Parametros activos | No disponible de forma numerica; el nombre indica A3B (aproximadamente 3B activos) |
| Longitud de contexto | No disponible en la informacion proporcionada (las pruebas de servicio usan 16K como longitud maxima configurada) |
| Tipos de cuantizacion | FP8 E4M3 con escalas de bloque 128x128 en expertos MoE; FP8 E4M3 con escala global en la tabla de embeddings N-gram (PLE); resto de componentes sin cuantizar; activaciones cuantizadas dinamicamente |
| Idiomas soportados | Ingles y chino (en, zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria transformers; compatible con vLLM) |

## Arquitectura y entrenamiento
El modelo base es un MoE multimodal orientado a agentes, con 40 capas de expertos, atencion estandar combinada con atencion lineal, tower de vision, routers y expertos compartidos. La cuantizacion FP8 aplicada en esta conversion afecta exclusivamente a los expertos MoE de las 40 capas (FP8 E4M3, escalas de bloque 128x128) y a la tabla de embeddings N-gram PLE (FP8 E4M3 con una escala global); la atencion, la atencion lineal, los routers, los expertos compartidos, el tower de vision, las embeddings, el `lm_head` y las normas permanecen sin cuantizar respecto al modelo fuente. Las activaciones se cuantizan dinamicamente, por lo que no se empleo dataset de calibracion.

La cabeza MTP, que propone tokens para decodificacion especulativa, fue reemplazada por la de Qwen/Qwen4-35B-A3B-FP8 (revision `96ea0a8`): los 1.565 tensores `mtp.*` son identicos byte a byte a los de esa version, mientras que los otros 62.796 tensores, la configuracion y el tokenizer no cambian. La cabeza solo propone tokens y el modelo principal verifica cada uno, por lo que el cambio afecta a la velocidad y no a las respuestas; se recomienda `num_speculative_tokens` igual a 3. No se proporcionan detalles sobre datos de entrenamiento, numero de tokens, composicion del dataset ni etapas de RLHF o DPO del modelo base.

## Capacidades
- Generacion de texto multimodal (pipeline image-text-to-text): entrada de imagen y texto.
- Razonamiento con modo de pensamiento (las etiquetas think aparecen referenciadas en la informacion del modelo base).
- Uso de herramientas y function calling.
- Control de ordenador (computer-use) y comportamiento de agente.
- Razonamiento multi-paso para tareas de agente.
- Generacion de codigo y de JSON estructurado.
- Decodificacion especulativa mediante cabeza MTP (rendimiento medido en vLLM con 2x L40S).
- Capacidades multilingues limitadas a ingles y chino.

## Casos de uso
- Agente de atencion al cliente multimodal: el modelo combina entendimiento de imagenes y texto y soporta function calling, lo que permite resolver consultas con capturas o documentos adjuntos e invocar APIs internas en una misma conversacion.
- Automatizacion de navegador y control de ordenador: las etiquetas computer-use y agent indican que el modelo puede generar acciones sobre interfaces, adecuado para tareas repetitivas de RPA con verificacion visual.
- Generacion de codigo y JSON en produccion: con decodificacion especulativa (3 tokens de borrador) se miden 288 tokens/s en una sola peticion y 160 tokens/s en 6 peticiones paralelas sobre 2x L40S, adecuado para pipelines de extraccion estructurada.
- Asistentes de agente con razonamiento multi-paso: el modo de pensamiento y las capacidades de agente permiten planificar y ejecutar secuencias de llamadas a herramientas en flujos de trabajo automatizados.
- Analisis de documentos con imagenes: el pipeline image-text-to-text permite responder preguntas sobre capturas, diagramas o formularios en ingles y chino.
- Despliegue en vLLM como endpoint compatible: el tag `endpoints_compatible` y la receta de Qwen FP8 permiten servirlo con vLLM y cache KV en FP8/NVFP4; con `--kv-cache-dtype nvfp4` y 2x L40S al 70% de memoria se alcanzan 980.005 tokens de capacidad de cache con longitud maxima de 16K.
- Evaluacion rapida de modelos de agente: el checkpoint reducido a 60 GB frente a 114 GB facilita pruebas en GPUs de gama profesional para comparar recetas de cuantizacion.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible; el autor indica explicitamente que los benchmarks de la model card original no se volvieron a ejecutar sobre este checkpoint. Si se publican datos de rendimiento de decodificacion especulativa:

| Metrica | Antes (MTP original) | Despues (MTP actualizado) | Base Qwen4-35B-A3B-FP8 |
|---|---:|---:|---:|
| Chat, 1 peticion (tokens/s) | 149 (4 borradores) | 188 (3 borradores, recomendado) | 203 (4 borradores) |
| Chat, 6 paralelas (tokens/s) | no medido | 98 (3 borradores) | 100 (4 borradores) |
| Codigo/JSON, 1 peticion (tokens/s) | 206 (4 borradores) | 288 (3 borradores) | 305 (4 borradores) |
| Codigo/JSON, 6 paralelas (tokens/s) | 113 (4 borradores) | 160 (3 borradores) | 159 (4 borradores) |
| Aceptacion chat (4 borradores, global) | 28,3% | 35,1% | 42,7% |
| Aceptacion chat (3 borradores, global) | no aplica | 42,4% (recomendado) | no aplica |
| Aceptacion codigo/JSON (2 borradores, global) | 78,6% | 91,3% | no aplica |
| Aceptacion codigo/JSON (3 borradores, global) | no aplica | 85,6% (recomendado) | no aplica |

Medido en 2x L40S con tensor parallel 2, vLLM `0.36.0rc1.dev845+g22b45754a`, cache KV NVFP4, prefix caching y muestreo con `temperature=1.0`, `top_p=0.95`, `top_k=20`, prompts cortos de hasta 700 tokens de salida. El autor advierte que los conjuntos son pequenos y que diferencias de pocos puntos porcentuales son ruido.

## Requisitos de hardware
- VRAM estimada: el repositorio ocupa 68,3 GB; los pesos FP8 rondan 60 GB, por lo que la inferencia necesita al menos 2 GPUs de 48 GB en tensor parallel 2 (configuracion usada en las mediciones: 2x L40S). No se proporcionan estimaciones para cuantizaciones de menor precision.
- GPUs recomendadas: 2x L40S (configuracion de referencia), A100 80GB o H100 para ejecucion en una sola GPU o con mayor margen de cache.
- GPU de consumo: no cabe en una RTX 4090 de 24 GB con los pesos en FP8 completos; no se han publicado versiones GGUF o de cuantizacion inferior en la informacion disponible.
- Opciones de despliegue: vLLM (recomendado, con decodificacion especulativa y `num_speculative_tokens=3`); libreria transformers. No se mencionan llama.cpp, Ollama ni TGI.
- Cache KV y capacidad: con `--gpu-memory-utilization 0.7` y 16K de longitud maxima en 2x L40S, la cache admite 520.898 tokens en BF16, 741.180 en FP8 y 980.005 en NVFP4.
- Latencia y throughput: 188 tokens/s en chat y 288 tokens/s en codigo/JSON con una peticion; 98 y 160 tokens/s con 6 peticiones paralelas (2x L40S, NVFP4, 3 borradores).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento observado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Agent-Venus-35BA3B-FP8 (este) | 56,8B segun metadatos (nombre 35B-A3B) | no disponible | 188 tok/s chat, 288 tok/s codigo/JSON (2x L40S) | Apache-2.0 | Hugging Face, 121 descargas |
| inclusionAI/Agent-Venus-35BA3B | no disponible | no disponible | no disponible | no disponible en la informacion | Hugging Face (modelo base) |
| Qwen/Qwen4-35B-A3B-FP8 | no disponible | no disponible | 203 tok/s chat, 305 tok/s codigo/JSON (2x L40S) | no disponible en la informacion | Hugging Face (referencia oficial FP8) |

La comparativa se limita a estas tres referencias porque la informacion proporcionada no incluye otros modelos comparables con datos verificables.

## Limitaciones y advertencias
- Es una conversion no oficial de la comunidad, no publicada por inclusionAI; el autor no ha reejecutado los benchmarks del modelo base sobre este checkpoint, por lo que no hay evidencia de calidad tras la cuantizacion.
- La cabeza MTP se ha sustituido por la de Qwen/Qwen4-35B-A3B-FP8; no fue afinada sobre Agent-Venus, aunque solo propone tokens y el modelo principal los verifica. La version con la cabeza original sigue disponible en la revision `e40fdc1`.
- La validacion de pesos reporta un error relativo maximo del 2,7% en tensores cuantizados y tensores sin cuantizar identicos; las pruebas de servicio son smoke tests (aritmetica, codigo, chino, hechos, color de imagen, una llamada a herramienta), no evaluaciones de precision.
- No hay datos publicados sobre sesgos, tasas de alucinacion ni comportamiento en contextos largos mas alla de la capacidad de cache medida a 16K.
- Soporte de idiomas limitado a ingles y chino; el rendimiento en castellano no esta documentado.
- Licencia Apache-2.0 del checkpoint; las condiciones del modelo base no aparecen detalladas en la informacion proporcionada.
- La decodificacion especulativa debe configurarse con 3 borradores; otros valores pueden degradar el rendimiento (con 4 borradores la aceptacion global en chat baja al 35,1%).
- Los datos de velocidad provienen de conjuntos de prompts pequenos; diferencias de pocos puntos porcentuales son ruido segun el autor.

## Enlaces
- Hugging Face: https://huggingface.co/ramachandrajoshi/Agent-Venus-35BA3B-FP8
- Modelo base: https://huggingface.co/inclusionAI/Agent-Venus-35BA3B
- Referencia FP8 oficial: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Paper referenciado en los tags: arxiv:2612.39625 (sin URL directa en la informacion proporcionada)
- Revision con la cabeza MTP original: revision `e40fdc1` del repositorio del modelo
