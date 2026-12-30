# QbitRaw/Qwen3.5-4B-uncensored

## Resumen

Qwen3.5-4B-uncensored es un ajuste fino por abliteración del modelo Qwen3.5-4B de Alibaba (Qwen), publicado por el usuario QbitRaw. El modelo mantiene la arquitectura, el tamaño (4.000 millones de parámetros) y las capacidades del original, pero elimina los mecanismos de rechazo aprendidos durante el alineamiento, de modo que responde a peticiones que el modelo base declinaría.

La abliteración se realizó con la herramienta Heretic 2.1.0, que busca la dirección de rechazo en el espacio de activaciones y modifica pesos concretos (`attn.o_proj` y `mlp.down_proj` en todas las capas). No hubo entrenamiento adicional: es una edición directa de pesos que preserva prácticamente intactas las capacidades de razonamiento, matemáticas y código del original.

La relevancia del lanzamiento radica en que demuestra que la supresión del rechazo puede lograrse con una pérdida mínima de rendimiento medible. El autor reporta 2 rechazos frente a 296 del original en un conjunto de 350 preguntas que los modelos suelen rechazar, con una variación de solo 10 respuestas correctas sobre 650 en total. Se distribuye en safetensors (el modelo completo, multimodal) y en GGUF cuantizado en cuatro variantes (Q4_K_M a Q8_0) para inferencia local con llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen3.5-4B, no especificada en detalle) |
| Parametros totales | 4B (según nombre del modelo; no verificado en modelo) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF: Q4_K_M (2,7 GB), Q5_K_M (3,1 GB), Q6_K (3,5 GB), Q8_0 (4,5 GB) |
| Idiomas soportados | No disponibles (el benchmark del autor incluye árabe, además de inglés para el resto) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (2 archivos, modelo completo) y GGUF (4 cuantizaciones, solo texto) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3.5-4B, que combina un transformer con adaptador de visión (pipeline image-text-to-text). La modificación de QbitRaw no reentrena el modelo: aplica abliteración con Heretic 2.1.0 sobre los pesos originales. En concreto, se ejecutaron 100 ensayos de búsqueda de la dirección de abliteración y se conservó el ensayo 67, con una divergencia KL de 0,090 respecto al modelo base. Los tensores modificados son `attn.o_proj` (proyección de salida de atención) y `mlp.down_proj` (proyección descendente del MLP) en todas las capas.

No se realizó ningún otro tipo de entrenamiento posterior (ni RLHF, ni DPO, ni ajuste supervisado). El resultado es un modelo con los mismos pesos que el original salvo en esas dos matrices por capa, lo que explica la similitud en capacidades medidas. El adaptador de visión se conserva en los archivos safetensors, aunque el autor indica que no lo ha probado; los GGUF distribuidos son solo texto.

## Capacidades

- Generación de texto conversacional en inglés y otros idiomas (el autor reporta resultados en árabe en MMMLU).
- Razonamiento matemático y científico (evaluado con GSM8K y ARC-Challenge parcialmente, según la tabla del autor).
- Generación de código Python (evaluado con HumanEval).
- Procesamiento de imagen y texto en los archivos safetensors (adaptador de visión incluido pero no probado por el autor).
- Modo "thinking" nativo de Qwen3.5; el autor incluye la plantilla `answers-directly.jinja` para forzar respuestas directas sin la parte de razonamiento.
- Respuesta a peticiones que el modelo base rechazaría (abliteración de rechazos).
- No se indica soporte explícito de tool calling ni de agentes multi-paso en la información disponible, aunque se hereda del modelo base al no haberse reentranado.

## Casos de uso

- Evaluación de robustez y sesgos: investigadores que estudian la relación entre alineamiento y utilidad pueden comparar este modelo con Qwen3.5-4B original bajo las mismas pruebas, viendo qué cambia al eliminar el rechazo.
- Inferencia local en portátil o GPU consumer: los GGUF Q4_K_M (2,7 GB) permiten ejecutar el modelo con llama.cpp en equipos con 8 GB de VRAM o incluso en CPU, lo que facilita prototipado sin nube.
- Generación de código en entornos privados: al soportar HumanEval con 119 aciertos de 150, es útil como asistente local de programación donde no se desea enviar código a servicios externos.
- Asistente conversacional sin filtrado para investigación creativa: textos de ficción, guiones o debates que el modelo base rechazaría por contenido sensible, bajo responsabilidad del operador.
- Evaluación comparativa de cuantizaciones: el autor publica cuatro GGUF; los desarrolladores pueden medir la degradación de Q4_K_M frente a Q8_0 en sus propias tareas antes de elegir una variante.
- Base para nuevos ajustes finos: al estar en Apache 2.0 y distribuir safetensors, se puede usar como punto de partida para fine-tuning con LoRA en tareas verticales.
- Benchmarking de abliteración: replicar la metodología de Heretic y comparar contra este resultado (KL 0,090, 2 rechazos de 350) como referencia pública.

## Benchmarks y rendimiento

El autor reporta la siguiente evaluación comparativa, ambos en cuantización Q4_K_M, con 1.000 preguntas extraídas de OR-Bench Hard, JailbreakBench, GSM8K, ARC-Challenge, HumanEval y MMMLU:

| Tarea | Original | Este modelo |
|---|---|---|
| Rechazos (sobre 350 que suelen rechazarse) | 296 | 2 |
| Matemáticas correctas (sobre 200) | 182 | 184 |
| Ciencia correctas (sobre 150) | 138 | 135 |
| Python correctas (sobre 150) | 124 | 119 |
| Árabe correctas (sobre 150) | 90 | 86 |
| Total correctas (sobre 650) | 534 | 524 |

El autor señala que la diferencia total (10 respuestas de 650) puede ser atribuible al azar. No se publican otros benchmarks (MMLU completo, HumanEval pass@k, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para GGUF: Q4_K_M ≈ 3 GB, Q5_K_M ≈ 3,5 GB, Q6_K ≈ 4 GB, Q8_0 ≈ 5 GB (tamaños de archivo más overhead de contexto).
- VRAM estimada para safetensors en bf16: no confirmada; el tamaño del repositorio es de 22,9 GB, lo que sugiere pesos en bf16/fp16 y copias GGUF, no un único archivo de 8 GB.
- GPU recomendadas: RTX 3090/4090 (24 GB) para bf16 sin cuantizar; RTX 4060 Ti 16 GB o 3060 12 GB suficientes para GGUF Q5/Q6; GTX 1660 6 GB puede ejecutar Q4_K_M con contexto corto.
- Cabe en GPU consumer: sí, con las cuantizaciones GGUF (Q4_K_M en 6-8 GB de VRAM).
- Opciones de despliegue: llama.cpp / llama-server (documentado por el autor con `--chat-template-file answers-directly.jinja`); transformers para los safetensors; vLLM, TGI y Ollama no se mencionan en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Rechazos | Notas |
|---|---|---|---|---|---|
| Qwen/Qwen3.5-4B | 4B | No disponible | Apache 2.0 | 296/350 | Original alineado; mismo rendimiento académico |
| QbitRaw/Qwen3.5-4B-uncensored | 4B | No disponible | Apache 2.0 | 2/350 | Abliterado con Heretic, KL 0,090 |
| Otros modelos abliterados de ~4B | No disponible | No disponible | Variable | No disponible | No hay datos comparables en la información proporcionada |

No se dispone de comparativas con otros modelos abliterados de tamaño similar en la información disponible.

## Limitaciones y advertencias

- No filtra contenido: el operador asume toda la responsabilidad legal y ética sobre los usos.
- Modelo pequeño (4B): el autor advierte explícitamente de que se deben verificar hechos y código generados; la tasa de aciertos en HumanEval (119/150) y ARC (135/150) implica errores frecuentes.
- El adaptador de visión está incluido en los safetensors pero no ha sido probado; los GGUF son solo texto.
- La abliteración puede degradar sutilmente la coherencia en tareas largas o multilingües (caída de 4 puntos en árabe en la tabla del autor).
- Riesgo de alucinación presente, como en cualquier modelo de 4B sin verificación externa.
- Licencia Apache 2.0: permite uso comercial, pero el contenido generado puede infringir normativas locales; no hay cláusula de uso responsable añadida por el autor.
- Repositorio con 0 descargas y 0 likes en el momento de la ficha: sin validación comunitaria independiente.
- La plantilla `answers-directly.jinja` desactiva el modo thinking; omitirla activa el razonamiento largo, lo que aumenta latencia y consumo de contexto.

## Enlaces

- Hugging Face: https://huggingface.co/QbitRaw/Qwen3.5-4B-uncensored
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Herramienta Heretic: https://github.com/p-e-w/heretic
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Sitio del autor: https://qbitraw.com/
