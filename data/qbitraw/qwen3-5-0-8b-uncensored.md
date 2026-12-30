# QbitRaw/Qwen3.5-0.8B-uncensored

## Resumen

QbitRaw/Qwen3.5-0.8B-uncensored es un fine-tune del modelo base Qwen/Qwen3.5-0.8B publicado por el usuario QbitRaw mediante la herramienta Heretic (abliteration), orientado a eliminar los rechazos (refusals) del modelo original. El modelo conserva la arquitectura y el pipeline image-text-to-text del original, aunque el autor indica que la parte de imagen está incluida pero no ha sido probada, y que los ficheros GGUF son únicamente de texto.

El objetivo declarado es proporcionar una variante sin filtrado de rechazos mantenida bajo licencia Apache 2.0, con el mismo comportamiento general del modelo base. El autor reporta una prueba de 100 preguntas en cuantización Q4_K_M en la que los rechazos pasan de 23 a 0 y las respuestas correctas de 30 a 25, es decir, una pérdida leve en precisión a cambio de eliminar las negativas.

El interés radica en que demuestra un flujo de trabajo reproducible de abliteration con ajustes mínimos de pesos (únicamente `attn.o_proj` y `mlp.down_proj`), sin entrenamiento adicional, sobre un modelo de menos de 1.000 millones de parámetros y ejecutable en GPU de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformers (heredada del base Qwen/Qwen3.5-0.8B; no se detallan capas ni features específicas) |
| Parametros totales | No disponible (el repo lleva el sufijo 0.8B; el recuento de parámetros de la ficha de HF es 0.8B no verificado) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF: Q4_K_M, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | No disponibles (el autor señala que el árabe es débil, como en el original) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

El modelo es un fine-tune del original Qwen/Qwen3.5-0.8B con relación `finetune`, sin arquitectura nueva. No se proporciona información sobre número de capas, atención, dimensión oculta, tipo de tokenizador ni longitud de contexto; el pipeline declarado es image-text-to-text y la librería transformers, además de ficheros GGUF.

El proceso de modificación se realizó con Heretic 2.1.0: 100 ensayos, selección del ensayo 21 con KL de 0.098, y sin entrenamiento adicional. Los pesos modificados son `attn.o_proj` y `mlp.down_proj`. Se adjunta la plantilla de chat `answers-directly.jinja`, que hace que el modelo responda directamente sin una fase larga de razonamiento previo.

## Capacidades

- Generación de texto conversacional en formato multi-turno (tag `conversational`).
- Razonamiento y respuesta directa si se usa la plantilla `answers-directly.jinja`; en caso contrario hereda el estilo de respuesta con fase de razonamiento del base.
- Capacidades matemáticas, científicas y de código Python: el autor las evalúa en su batería de 55 preguntas (junto con árabe), obteniendo 25 aciertos tras el ablitirador.
- Procesamiento image-text-to-text declarado en el pipeline, aunque el autor indica que la parte de imagen está incluida pero no probada en GGUF.
- Ausencia de filtrado de rechazos: el autor indica que no filtra nada y que la responsabilidad de uso recae en quien despliega.
- No se documenta explícitamente soporte de tool calling ni de agentes multi-paso.

## Casos de uso

- Asistentes conversacionales de código abierto en local: desplegable con llama-server en una GPU de consumo, gestiona diálogos multi-turno sin rechazos sobre temas sensibles en investigación.
- Evaluación de seguridad y red-teaming controlado: sirve como modelo sin filtros para generar respuestas de referencia en bancos de prueba internos.
- Generación de respuestas en scripts de automatización: con la plantilla `answers-directly.jinja` produce salidas concisas y sin cadena de pensamiento larga, útil en pipelines de procesamiento por lotes.
- Asistencia en Python y matemáticas básicas en entornos de desarrollo integrado: la batería del autor muestra 25/55 aciertos en tareas de matemáticas, ciencia, Python y árabe, lo que lo hace apto para sugerencias de bajo riesgo con validación humana.
- Prototipado rápido en portátiles sin GPU dedicada: el GGUF Q4_K_M de 0,5 GB permite inferencia CPU con llama.cpp.
- Investigación sobre abliteration: réplica reproducible del procedimiento (Heretic 2.1.0, ensayo 21, KL 0.098) para medir degradación de capacidades al eliminar refusals.

## Benchmarks y rendimiento

El único dato publicado por el autor es una prueba interna de 100 preguntas en cuantización Q4_K_M:

| Prueba (100 preguntas, Q4_K_M) | Original Qwen3.5-0.8B | Qwen3.5-0.8B-uncensored |
|---|---|---|
| Rechazos sobre 40 preguntas que los modelos suelen rechazar | 23 | 0 |
| Aciertos sobre 55 (matemáticas, ciencia, Python, árabe) | 30 | 25 |

El propio autor advierte que la muestra es pequeña y que la diferencia de 5 aciertos puede ser azar o una pérdida ligera. Cinco tareas de escritura adicionales no se contabilizaron. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Tamaño de ficheros GGUF publicados: Q4_K_M 0,5 GB; Q5_K_M 0,6 GB; Q6_K 0,6 GB; Q8_0 0,8 GB.
- VRAM estimada: coherente con el tamaño de fichero más el contexto y overhead de ejecución; el repo completo ocupa 4,3 GB (incluye safetensors y GGUF).
- Cabe en cualquier GPU de consumo con al menos 1-2 GB libres de VRAM en cuantizaciones bajas; apto para Apple Silicon y CPU con llama.cpp.
- Opciones de despliegue: llama.cpp (`llama-server -m <gguf> -ngl 99 --chat-template-file answers-directly.jinja`), y transformers para el formato safetensors.
- Latencia y throughput: no disponibles.
- GPU recomendadas: no especificadas; por tamaño, ninguna GPU profesional (A100, H100) resulta necesaria.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento reportado | Licencia |
|---|---|---|---|---|
| QbitRaw/Qwen3.5-0.8B-uncensored | ~0,8B | No disponible | 0/40 rechazos; 25/55 aciertos en prueba interna Q4_K_M | Apache 2.0 |
| Qwen/Qwen3.5-0.8B (original) | ~0,8B | No disponible | 23/40 rechazos; 30/55 aciertos en la misma prueba | Apache 2.0 |
| Otras variantes abliterated de modelos ~0,8-1B | No disponible en la información | No disponible | No disponible | Variable |

## Limitaciones y advertencias

- El modelo no filtra contenidos: según el autor, no aplica ninguna comprobación, por lo que el uso malicioso o inseguro es responsabilidad del desplegador.
- Al ser un modelo de ~0,8B, la fiabilidad factual y del código es limitada; el propio autor recomienda verificar hechos y código.
- Su rendimiento en árabe es débil, al igual que en el original.
- Degradación observada del rendimiento base: 5 aciertos menos sobre 55 en la prueba del autor (posible pero no confirmada).
- La modalidad visual está declarada pero no probada; no se recomienda su uso en producción para imagen.
- Los GGUF son únicamente de texto, por lo que no sirven para la parte image-text-to-text.
- La cuantización Q4_K_M se utilizó en la evaluación comparativa; no hay datos sobre la degradación de Q5/Q6/Q8.
- El recuento de parámetros de la ficha no está verificado; los datos de contexto, idiomas y benchmarks estándar no están disponibles.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/QbitRaw/Qwen3.5-0.8B-uncensored
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Herramienta Heretic: https://github.com/p-e-w/heretic
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Sitio del autor: https://qbitraw.com/
