# TeraLab-it/Titanium-1.0

## Resumen

Titanium 1.0 es un adaptador LoRA (147,6 MB) entrenado por TeraLab sobre el modelo multimodal `google/gemma-4-E4B-it`. Su objetivo es reducir el peso en memoria del modelo base (de 15,25 GB a 8,67 GiB en cuantizacion 4-bit NF4 con doble cuantizacion) y mejorar el rendimiento en razonamiento, matematicas, STEM y codigo, con enfasis en italiano e ingles. El adaptador se entrena en tres fases con QLoRA (rango 16, alpha 32) sobre las proyecciones de atencion, MLP y PLE.

La propuesta diferencial es un pipeline de inferencia que activa por defecto un modo de razonamiento extendido ("Deep Thinking", con etiquetas think), decodificacion voraz y un mecanismo de auto-reparacion de codigo Python (hasta dos reintentos si detecta errores de sintaxis). El autor publica cifras de mejora sobre benchmarks propios no vistos durante el entrenamiento: de 26,39% a 71,25% de media en 60 pruebas, aunque advierte que las muestras son pequenas (8-24 preguntas por benchmark) y que parte de la mejora proviene del pipeline de inferencia, no solo del adaptador.

El modelo esta pensado para despliegue en dispositivo (movil con PocketPal AI, escritorio con Ollama o LM Studio, servidor con FastAPI) y se distribuye bajo licencia Apache 2.0. El repositorio incluye plantilla de chat, tokenizador y un motor de inferencia listo para usar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA/QLoRA sobre transformer multimodal (Gemma 4 E4B) |
| Parametros totales | No disponible (adaptador de 147,6 MB; el modelo base no detalla su conteo en la informacion proporcionada) |
| Parametros activos | No disponible (no se indica que el modelo base sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4-bit NF4 con doble cuantizacion (bitsandbytes); GGUF Q4_K_M (5,3 GB) |
| Idiomas soportados | Italiano (it) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA); GGUF disponible en repo separado |

## Arquitectura y entrenamiento

El adaptador se entrena con QLoRA en tres fases (rango 16, alpha 32) sobre las proyecciones de atencion, MLP y PLE, partiendo de `google/gemma-4-E4B-it` cargado en 4-bit NF4 con doble cuantizacion. Las torres de vision y audio del modelo base se mantienen en precision completa y se excluyen de la cuantizacion (`llm_int8_skip_modules` incluye `lm_head`, `vision_tower`, `audio_tower`, `embed_vision` y `embed_audio`). El entrenamiento completo requirio aproximadamente 93 minutos en una unica NVIDIA T4.

Los datos de entrenamiento combinan matematicas, STEM, codigo e italiano, aunque la informacion disponible no detalla el numero de tokens ni la composicion exacta del dataset. El pipeline de inferencia incorpora tres innovaciones: un canal de razonamiento dedicado (Deep Thinking, activado por defecto), un "completion guard" que fuerza al modelo a emitir una respuesta final legible, y un mecanismo de auto-reparacion que detecta errores de sintaxis en bloques Python y solicita al modelo corregirlos hasta dos veces. El autor reconoce explicitamente que parte de las mejoras medidas provienen de este pipeline y no solo del adaptador.

## Capacidades

- Generacion de texto conversacional en italiano e ingles.
- Razonamiento extendido mediante modo "Deep Thinking" (etiquetas think) activado por defecto.
- Razonamiento matematico y resolucion de problemas STEM (mejoras reportadas en GSM8K ITA y Global-MMLU STEM ITA).
- Generacion de codigo Python con auto-reparacion de errores de sintaxis (hasta dos reintentos).
- Cumplimiento de restricciones logicas y de formato en italiano.
- Capacidades multimodales heredadas del modelo base (torres de vision y audio presentes en la arquitectura, aunque no se detallan en la informacion proporcionada).
- Despliegue en dispositivo: movil (PocketPal AI), escritorio (Ollama, LM Studio) y servidor (FastAPI con endpoints `/health` y `/v1/chat`).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explicita en la informacion proporcionada.

## Casos de uso

- Asistente conversacional en movil sin conexion: el adaptador combinado con el GGUF Q4_K_M (5,3 GB) cabe en dispositivos con 8 GB de RAM mediante PocketPal AI, permitiendo conversaciones privadas en italiano e ingles sin enviar datos a la nube.
- Tutoria de matematicas y STEM en italiano: el modelo mantiene el rendimiento de GSM8K ITA (75%) y mejora Global-MMLU STEM ITA en 12,5 puntos, lo que lo hace adecuado para explicar problemas paso a paso con el canal de razonamiento visible.
- Generacion y correccion de codigo Python en entornos educativos o de prototipado: el auto-reparador de sintaxis reduce la tasa de respuestas invalidas, con una mejora reportada de 31,25% a 68,75% en MBPP pass@1.
- Servicio de API ligero en FastAPI: `create_fastapi_app()` expone `/health` y `/v1/chat`, util para desplegar un asistente interno con requisitos modestos de VRAM (8,67 GiB en 4-bit NF4).
- Razonamiento con restricciones de formato en italiano: la mejora de 25% a 56,25% en pruebas de logica y restricciones en italiano lo hace util para tareas de extraccion estructurada o validacion de reglas en ese idioma.
- Integracion en pipelines de escritorio con Ollama o LM Studio en Windows, macOS y Linux: el GGUF Q4_K_M permite ejecutar el modelo en portatiles sin GPU dedicada de gran VRAM.
- Evaluacion comparativa de tecnicas QLoRA: el repositorio incluye notebook de entrenamiento y resultados de benchmarks, lo que sirve como referencia reproducible para investigadores que estudian adaptadores de bajo rango sobre modelos multimodales.

## Benchmarks y rendimiento

Benchmarks no vistos durante el entrenamiento (60 pruebas, auditoria de solapamiento 0):

| Benchmark | Gemma 4 E4B | Titanium 1.0 | Delta |
|---|---:|---:|---:|
| ARC-Challenge, ciencia (N=24) | 4,17% | 87,50% | +83,33 pt |
| HumanEval Python, ejecutado (N=20) | 50,00% | 70,00% | +20,00 pt |
| Logica y restricciones, italiano (N=16) | 25,00% | 56,25% | +31,25 pt |
| Media | 26,39% | 71,25% | +44,86 pt |

Suite historica (56 pruebas fijas):

| Benchmark | Base | Titanium 1.0 | Delta |
|---|---:|---:|---:|
| GSM8K ITA, matematicas en italiano (N=16) | 75,00% | 75,00% | +0,00 pt |
| Global-MMLU STEM ITA (N=16) | 50,00% | 62,50% | +12,50 pt |
| MBPP Python, pass@1 ejecutado (N=16) | 31,25% | 68,75% | +37,50 pt |
| Identidad (N=8) | 43,75% | 100,00% | +56,25 pt |
| Media global | 50,00% | 76,56% | +26,56 pt |

Advertencia del autor: cada benchmark tiene entre 8 y 24 preguntas, por lo que una sola respuesta mueve la puntuacion entre 4 y 6 puntos; son indicadores de tendencia, no resultados de leaderboard. El modelo base se evaluo con ajustes por defecto (muestreo con temperatura 1,0, razonamiento desactivado, respuestas mas cortas), mientras que Titanium usa decodificacion voraz, Deep Thinking, completion guard y auto-reparacion de codigo. El 4,17% del base en ARC-Challenge refleja en gran medida que, con esos ajustes, a menudo no llegaba a una respuesta final legible por el evaluador.

## Requisitos de hardware

- VRAM estimada en inferencia: 8,67 GiB con cuantizacion 4-bit NF4 y doble cuantizacion (frente a 15,25 GB de los pesos originales). Las torres de vision y audio permanecen en precision completa.
- GGUF Q4_K_M: 5,3 GB de peso, requiere aproximadamente 8 GB de RAM en movil (Android, iPhone, iPad).
- GPU recomendadas: el entrenamiento se realizo en una unica NVIDIA T4 (~93 minutos). Para inferencia en servidor se puede usar cualquier GPU NVIDIA compatible con bitsandbytes; no se detallan modelos concretos como A100, H100 o RTX 4090 en la informacion proporcionada.
- Cabe en GPU de consumo: si, gracias a la cuantizacion 4-bit NF4 (8,67 GiB) y al GGUF Q4_K_M (5,3 GB). No se especifican modelos exactos de RTX en la informacion disponible.
- Opciones de despliegue: Transformers + PEFT + bitsandbytes (Python), PocketPal AI (movil), Ollama y LM Studio (escritorio), FastAPI (servidor web via `create_fastapi_app()`). No se mencionan vLLM ni TGI en la informacion proporcionada.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Titanium 1.0 (adaptador sobre Gemma 4 E4B) | Adaptador 147,6 MB; base no detallado | No disponible | Apache 2.0 | Hugging Face (adaptador y GGUF) | Enfocado en italiano e ingles, razonamiento y codigo; pipeline propio de inferencia |
| Gemma 4 E4B-it (base) | No disponible | No disponible | No disponible en la informacion proporcionada | Hugging Face | Modelo base multimodal; referencia de comparacion en los benchmarks del autor |
| Otros adaptadores QLoRA sobre Gemma 4 | No disponible | No disponible | No disponible | No disponible | No se dispone de datos comparativos en la informacion proporcionada |

Nota: la informacion proporcionada solo incluye datos comparativos frente al modelo base `google/gemma-4-E4B-it`. No hay datos de otros modelos de la misma categoria (mismo tamano o misma tarea) para una comparativa mas amplia.

## Limitaciones y advertencias

- Sesgos conocidos: no se detallan sesgos especificos en la informacion proporcionada; al derivar de Gemma 4 E4B, hereda los sesgos del modelo base.
- Riesgo de alucinacion: no se cuantifica en la informacion disponible; el modo Deep Thinking y el completion guard reducen respuestas incompletas, pero no eliminan el riesgo.
- Limitaciones de contexto o idioma: solo se declaran italiano e ingles; no se especifica la longitud de contexto soportada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base (`google/gemma-4-E4B-it`) tiene su propia licencia que debe verificarse por separado antes de uso comercial.
- Caveat de benchmarks: las muestras son pequenas (8-24 preguntas por benchmark) y el modelo base se evaluo con ajustes distintos (temperatura 1,0, sin razonamiento), por lo que las mejoras reportadas no son directamente comparables con resultados de leaderboard.
- Dependencia del pipeline: parte de la mejora reportada proviene del pipeline de inferencia (Deep Thinking, completion guard, auto-reparacion), no solo del adaptador; usar el adaptador con un motor generico sin ese pipeline puede dar resultados inferiores.
- Cuantizacion: las torres de vision y audio se mantienen en precision completa, lo que incrementa el consumo de memoria respecto a una cuantizacion uniforme.
- Madurez: el repositorio tiene 32 descargas y 0 likes en el momento de la consulta; es un proyecto reciente con validacion externa limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TeraLab-it/Titanium-1.0
- GGUF para dispositivo: https://huggingface.co/TeraLab-it/Titanium-1.0-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Web oficial: https://tera-lab.it/titanium
- Repositorio GitHub: https://github.com/maxpy9/teralab-titanium
- Notebook de entrenamiento: https://github.com/maxpy9/teralab-titanium/blob/main/notebooks/TERALAB_TITANIUM.ipynb
- Resultados de benchmarks: https://github.com/maxpy9/teralab-titanium/tree/main/benchmarks/results
- Metodologia y limites: https://github.com/maxpy9/teralab-titanium#metodologia-e-limiti
- Script de exportacion GGUF: https://github.com/maxpy9/teralab-titanium/tree/main/edge
- Ollama: https://ollama.com
