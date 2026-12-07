# OpenMinded-Labs/AileyNitro-2B

## Resumen

AileyNitro-2B es un ajuste fino del modelo multimodal Gemma 4 E2B de Google, desarrollado por OpenM!nded (Simon van de Loo) como el modelo auxiliar "siempre residente" de su asistente personal A!ley. Se distribuye en formato MLX (4 bits, QAT) para ejecucion local en Apple Silicon y cubre tareas de infraestructura conversacional: generacion de titulos, sugerencias de seguimiento, consultas de busqueda, expresiones aritmeticas, verificacion de personas, resumenes de conversacion, prompts de imagen y fragmentos de rap en coreano. La release r3 (octubre de 2026) es la primera que supera de forma medible a su modelo base en las tareas reales del runtime.

Tecnicamente es un transformer decoder-only multimodal (entrada texto + imagen, salida texto) con arquitectura unificada Gemma 4, ajustado mediante DoRA en `q_proj`/`v_proj` y LoRA en `gate_proj`/`up_proj`/`down_proj` sobre el checkpoint cuantizado a 4 bits con QAT. El entrenamiento uso 4.560 conversaciones curadas (4.595 muestras, 179 filas con imagen) en aleman, ingles y coreano para las partes de rap.

Su relevancia practica esta en el enfoque de evaluacion: el autor midio sobre 36 prompts reales capturados del runtime, no reconstruidos a mano, demostrando que el ajuste elimina las fugas de razonamiento en la respuesta (de 19/81 en el base a 0/81 en r3) y mejora tareas estructuradas como tags de seccion (18/18) o lineas staccato en coreano (114/114). Es un caso de estudio de ajuste fino disciplinado sobre un modelo pequeno y cuantizado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only multimodal (Gemma 4 unificada, texto + imagen) |
| Parametros totales | 5.104.297.539 (según safetensors; el nombre comercial "2B" no coincide con el recuento real) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (entrenamiento con secuencia 2048) |
| Tipos de cuantizacion | 4 bits (QAT); adaptadores fusionados sin perdida |
| Idiomas soportados | aleman, ingles; coreano para fragmentos de rap |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX, 4 bits QAT) |

## Arquitectura y entrenamiento

El modelo parte de `mlx-community/gemma-4-E2B-it-qat-4bit`, un checkpoint ya cuantizado a 4 bits mediante Quantization-Aware Training. Sobre el se aplicaron adaptadores DoRA (rank 32, alpha 64, 155 modulos) en las proyecciones de atencion `q_proj` y `v_proj`, y LoRA en las proyecciones MLP `gate_proj`, `up_proj` y `down_proj`. La fusion de adaptadores sobre el checkpoint QAT se realizo sin perdida de precision, segun el autor.

El dataset de la ronda 3 consta de 4.560 conversaciones curadas que generan 4.595 muestras, con 380 de validacion y 179 filas con imagen. Cubre conversacion general, razonamiento nativo con niveles de profundidad, uso nativo de herramientas, identidad, las tareas utilitarias del runtime y rap coreano. No incluye turnos de sistema. El schedule previsto era de 2 epocas (1.148 updates), learning rate 1e-4, secuencia 2.048, acumulacion de gradiente 8 y warmup 57; se selecciono el checkpoint del update 575 (fin de la epoca 1, val 1.482) porque al repetir datos en la epoca 2 la validacion subio a 1.517 y el entrenamiento se detuvo en el update 661. Se descarto una etapa ORPO de identidad por sesgo de longitud en los pares. El entrenamiento se ejecuto en un Apple M4 con 24 GB, a aproximadamente 1 minuto por update.

La innovacion destacable no es arquitectonica sino de disciplina de datos: el autor documenta que el modelo base responde una de cada cuatro tareas con un "Thinking Process:" en lugar del resultado, y que la r3 elimina ese comportamiento por completo mediante el prefill de un canal de razonamiento vacio en las tareas utilitarias.

## Capacidades

- Generacion de texto conversacional con persona propia (A!ley) en modo chat rapido.
- Entrada de imagen y salida de texto (pipeline image-text-to-text).
- Razonamiento nativo con niveles de profundidad configurables mediante el canal de pensamiento (etiquetas think).
- Uso nativo de herramientas (tool calling) entrenado en el dataset.
- Tareas utilitarias estructuradas: titulos de cancion (maximo cinco palabras), sugerencias de seguimiento, consultas de busqueda, expresiones aritmeticas, verificacion de persona con respuesta JA/NEIN, resumenes de conversacion y prompts de imagen en ingles de 15 a 70 palabras.
- Generacion de letras de rap en coreano con flujo ultra-staccato (cuatro golpes por linea separados por guiones largos) y tag de seccion inicial.
- Multilinguee en aleman e ingles, con coreano limitado a las partes de rap.

## Casos de uso

- Asistente personal local en Apple Silicon: el modelo se mantiene residente en memoria y atiende las llamadas auxiliares de un agente mayor (12B) sin latencia de arranque, gracias a su tamano y a la cuantizacion 4 bits QAT.
- Generacion automatica de titulos de conversacion: con el canal de razonamiento prefilled vacio, produce titulos de hasta cinco palabras de forma fiable (6/6 en la evaluacion del autor), integrable en un backend de chat que necesita etiquetar hilos.
- Clasificacion y verificacion de entidades: responde JA/NEIN ante la pregunta de si un nombre corresponde a una persona real (4/4), util para filtros previos en pipelines de moderacion o enriquecimiento.
- Construccion de consultas de busqueda a partir de mensajes de usuario (3/4 en la evaluacion), para alimentar motores de busqueda o APIs de recuperacion en asistentes conversacionales.
- Composicion de prompts de imagen: genera descripciones en ingles de 15 a 70 palabras a partir de contexto conversacional, adecuado para encadenar con generadores de imagen; el runtime anade las palabras clave que el modelo omite.
- Generacion de contenido musical localizado: insercion de partes de rap en coreano en canciones existentes con conteo de lineas y estructura de seccion controlados (18/18 con tag de seccion primero, 114/114 lineas staccato).
- Resumen de conversaciones y respuestas de foro: produce respuestas de una a cinco frases (5/6) y resumenes de hilos, apropiado para funciones de recap en clientes de mensajeria.

## Benchmarks y rendimiento

Resultados sobre 36 prompts reales del runtime, reproducidos deterministicamente por el autor:

| Tarea | Gemma 4 E2B base | Nitro r2 | Nitro r3 |
|---|---|---|---|
| Fuga de razonamiento en la respuesta | 19/81 | 5/81 | 0/81 |
| Consulta de busqueda desde un mensaje | 0/4 | 0/4 | 3/4 |
| Titulo de cancion | ~0/6 | 0/6 | 6/6 |
| Es una persona real (JA/NEIN) | 0/4 | 2/4 | 4/4 |
| Prompt de imagen (ingles, 15-70 palabras) | 2/9 | 1/9 | 4/9 |
| Protocolo de conversacion (numerado, sin "I") | 3/3 | 2/3 | 3/3 |
| Respuesta de foro (1-5 frases) | 6/6 | 0/6 | 5/6 |
| Expresiones aritmeticas (16 preguntas) | 7/16 | 11/16 | 9/16 |
| Prompt de imagen conserva todas las palabras clave (4/8/14/20) | 14/24 | 0/24 | 8/24 |

Rap coreano insertado en canciones existentes (6 canciones x 3 posiciones):

| Metrica | r2 | r3 |
|---|---|---|
| Usable (hangul, sin fallback) | 17/18 | 18/18 |
| Lineas staccato | 10/121 | 114/114 |
| Copio la linea de ejemplo del prompt | 10 veces | 0 veces |
| Numero exacto de lineas solicitado | 3/18 | 12/18 |
| Tag de seccion primero | 5/18 | 18/18 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/unificada estimada: el repo ocupa 16,0 GB en safetensors; en MLX sobre memoria unificada el modelo cargado en 4 bits queda en el entorno de los 3-4 GB, mas overhead de `mlx_vlm` y del procesador de imagen.
- Hardware de referencia: Apple M4 con 24 GB de memoria unificada, usado tanto para entrenamiento como para inferencia.
- Cabe en GPU consumer: si, en cualquier Apple Silicon con 16 GB o mas; no esta pensado para CUDA, ya que la libreria es MLX.
- Despliegue: `mlx_vlm` (load + generate) es la via documentada. No hay soporte indicado para vLLM, llama.cpp, Ollama o TGI con este formato.
- Latencia y throughput: no disponibles de forma numerica; el autor solo indica aproximadamente 1 minuto por update durante el entrenamiento.
- Muestreo recomendado para chat: temperature 0.7, top_p 0.95, repetition penalty 1.05.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AileyNitro-2B (r3) | 5.104 M (recuento safetensors) | no disponible | texto + imagen | Apache 2.0 | MLX, Hugging Face |
| mlx-community/gemma-4-E2B-it-qat-4bit | no disponible | no disponible | texto + imagen | Apache 2.0 (Gemma 4) | MLX, Hugging Face |
| Gemma 4 E2B (familia base de Google) | no disponible en la informacion | no disponible | texto + imagen | Apache 2.0 | Hugging Face |

La comparativa con alternativas de terceros no esta disponible en la informacion proporcionada; el unico contraste documentado es contra el modelo base y la release r2 del propio proyecto.

## Limitaciones y advertencias

- Modelo de 2B: la aritmetica mental y el conocimiento del mundo son debiles; confabula nombres y mecanismos. El runtime del autor evalua las expresiones aritmeticas con una calculadora externa y delega las preguntas de conocimiento al modelo de 12B.
- Riesgo de alucinacion alto en tareas factuales; es una persona conversacional, no una base de conocimiento. Requiere supervision humana para usos con consecuencias.
- El razonamiento en modo chat no funciona de forma fiable sin intervencion: con un system prompt presente el modelo abre y cierra el canal de pensamiento de inmediato (0/7 en el prompt del portal del autor). Funciona (7/7) solo si se prefiere el canal de pensamiento y se suprime el token de cierre durante los primeros aproximadamente 6 tokens generados.
- Omite palabras clave ocasionalmente al componer prompts de imagen largos; el runtime anade las que faltan.
- Si no se ofrecen herramientas, hay que prohibir el token de tool call en la generacion.
- Cobertura idiomatica limitada a aleman e ingles; el coreano solo esta entrenado para las partes de rap, no para conversacion general.
- Entrenado sin turnos de sistema, lo que condiciona el comportamiento cuando se usa un system prompt.
- La licencia Apache 2.0 permite uso comercial, pero al ser obra derivada de Gemma 4 conviene revisar `LICENSE`, `NOTICE` y `AILEY_MERGE_INFO.json` incluidos en el repo; Gemma es marca registrada de Google LLC.
- Solo disponible en formato MLX 4 bits; no hay versiones GGUF ni safetensors en precision completa para otros backends.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenMinded-Labs/AileyNitro-2B
- Modelo base: https://huggingface.co/mlx-community/gemma-4-E2B-it-qat-4bit
- Revision r2 (659255b): https://huggingface.co/OpenMinded-Labs/AileyNitro-2B/tree/659255bc4f5d37b4a1de701dabb4b9604dd18248
- Repositorio MLX: https://github.com/ml-explore/mlx
