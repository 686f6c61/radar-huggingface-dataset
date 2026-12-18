# StarpowerTechnology/wvy-skater-v1

## Resumen

WVY Skater v1 es un modelo de generación de texto de dominio muy restringido desarrollado por Starpower Technology (Starpower / Space) y publicado en Hugging Face. Con tan solo 736.704 parámetros, el modelo está entrenado desde cero (sin pesos preentrenados importados) para conversar sobre skateboarding y generar archivos HTML completos con JavaScript que renderizan una escena 3D procedural de un personaje realizando trucos de skate mediante Three.js.

El modelo emplea una arquitectura híbrida personalizada: un codificador de prompt basado en atención que condiciona un decodificador autorregresivo de tipo feed-forward, con tokenizador BPE a nivel de byte y un vocabulario de 1.800 tokens de salida. No es un transformer decoder-only estándar, lo que implica que no puede cargarse con librerías genéricas como Transformers, llama.cpp o Ollama; requiere el cargador propio incluido en el repositorio o un adaptador compatible con la API de OpenAI.

Su relevancia es fundamentalmente experimental y artística: demuestra que un modelo de menos de un millón de parámetros, entrenado con un corpus curado de código de animación y ejemplos conversacionales, puede emitir arte ejecutable (HTML/JS) token a token. Es una prueba de concepto de "arte procedural generativo" más que un modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida personalizada: codificador de prompt con atención + decodificador autorregresivo feed-forward |
| Parametros totales | 736.704 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 40 tokens de salida previos; el prompt admite hasta 24 palabras reconocidas |
| Tipos de cuantizacion | No disponible (checkpoint publicado en FP32) |
| Idiomas soportados | Inglés (en) |
| Licencia | No disponible |
| Formato de pesos | Safetensors (FP32, ~3 MB) |

## Arquitectura y entrenamiento

La arquitectura es un diseño propio distinto de un transformer decoder-only convencional. El codificador de prompt utiliza embeddings de 24 dimensiones con posiciones aprendidas, una única cabeza de atención y una expansión feed-forward a 48 dimensiones; produce una representación de prompt de 128 dimensiones que condiciona un decodificador con anchuras ocultas de 256 y 160. El tokenizador es BPE a nivel de byte con 1.800 tokens de salida, y el modelo incorpora cinco embeddings de estilo aprendidos (estilos 0 a 4, con 2 por defecto) que introducen variación en las respuestas.

El entrenamiento parte de inicialización aleatoria, sin pesos preentrenados de ningún modelo de lenguaje en el linaje auditado. El corpus inicial contenía WVY-One.html y nueve demostraciones cortas de trucos; el preentrenamiento enseñó continuación de siguiente token sobre el código fuente, el entrenamiento de instrucciones emparejó peticiones de trucos con archivos HTML completos y el entrenamiento conversacional añadió saludos, explicaciones de trucos, marcas, skaters, equipo, historia e identidad del modelo. El corpus preparado para la versión v11 contiene 11.030 pares y grupos conversacionales (el dato queda truncado en la model card). No se menciona RLHF, DPO ni decodificación especulativa; el cargador de Python realiza generación greedy directa, mientras que el chat de navegador añade reintentos basados en confianza.

## Capacidades

- Generación de texto conversacional en inglés sobre skateboarding: saludos, explicaciones de trucos, marcas, skaters, equipo e historia.
- Generación de código ejecutable: emite archivos HTML completos con JavaScript que renderizan una escena 3D procedural con Three.js.
- Generación de trucos de skate concretos bajo petición (por ejemplo, "do a hardflip"), con salida en bloque de código HTML cercado.
- Contexto conversacional limitado: admite hasta 24 palabras reconocidas en el prompt y 40 tokens previos de contexto de salida.
- Variación estilística mediante cinco embeddings de estilo seleccionables (rango 0 a 4).
- Servidor local compatible con la API de OpenAI (endpoint `/v1/chat/completions`, sin streaming) para integrarse en aplicaciones de chat.
- Inferencia autocontenida en navegador: el archivo `chat.html` incluye pesos y código de inferencia local, sin API remota.
- No soporta tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Demostración educativa de arquitecturas personalizadas: sirve para ilustrar cómo un modelo de menos de un millón de parámetros puede entrenarse desde cero y emitir arte ejecutable, útil en cursos o charlas sobre IA generativa aplicada al arte procedural.
- Generación de escenas 3D de skate en prototipos web: el modelo produce un HTML completo con Three.js que renderiza al personaje y el truco solicitado, aprovechable como punto de partida para demos interactivas o portfolios artísticos.
- Chat temático de skateboarding en una web local: mediante el servidor OpenAI-compatible incluido, puede conectarse a una interfaz de chat para responder preguntas sobre trucos, equipo e historia del skate, con la limitación de contexto de 24 palabras por prompt.
- Investigación sobre arte generativo ejecutable: el modelo permite estudiar cómo el entrenamiento sobre código de animación curado se traduce en salida HTML/JS válida, con los ejemplos y el white paper como referencia reproducible.
- Pruebas de integración con clientes OpenAI-compatibles: el adaptador local permite validar pipelines de chat que esperan un endpoint `/v1/chat/completions` sin streaming, usando un modelo de juguete de 3 MB.
- Experimentos de variación estilística: los cinco embeddings de estilo permiten comparar cómo cambia la salida generada (estructura del HTML, animación) según el estilo seleccionado, útil para estudiar control condicional en modelos pequeños.
- Benchmark de referencia para modelos de dominio restringido: al ser un modelo minúsculo entrenado desde cero, puede servir como línea base en comparaciones con modelos generalistas en tareas de generación de código HTML acotado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El campo `model-index` de la model card declara el modelo `wvy-skater-v1` con una lista de resultados vacía (`"results": []`), por lo que no existen métricas cuantitativas oficiales (MMLU, HumanEval, GSM8K ni similares) que reportar.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 10 MB en FP32 (checkpoint de ~3 MB más buffers de activación); cabe holgadamente en cualquier GPU consumer, iGPU o incluso CPU.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU, en GPUs integradas y en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) sin restricciones de memoria.
- Cabe en consumer GPU: sí, en todas; el cuello de botella no es la memoria sino la lógica de inferencia personalizada.
- Opciones de despliegue: cargador PyTorch propio (`model.py`), inferencia autocontenida en navegador (`chat.html`) y servidor local OpenAI-compatible (`uvicorn serve:app --host 127.0.0.1 --port 8000`). No es compatible con vLLM, llama.cpp, Ollama ni TGI, porque la arquitectura es personalizada y esos motores no soportan estos pesos.
- Latencia y throughput estimados: no disponibles. El cargador de Python realiza generación greedy directa; la model card recomienda un margen de salida de unos 7.079 tokens para generar el HTML completo, ya que límites pequeños truncan el archivo.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (modelos minúsculos entrenados desde cero para generar arte procedural ejecutable en HTML/JS). Los modelos generalistas de generación de código (por ejemplo, familias de modelos de código de cientos de millones a miles de millones de parámetros) no son directamente comparables en tamaño, arquitectura ni propósito.

## Limitaciones y advertencias

- Dominio extremadamente restringido: solo cubre skateboarding y generación de escenas HTML/JS de ese tema; fuera de ese ámbito las respuestas serán pobres o incoherentes.
- Contexto muy limitado: 40 tokens de salida previos y hasta 24 palabras reconocidas en el prompt; no admite conversaciones largas ni documentos extensos.
- Arquitectura personalizada: no es compatible con Transformers, Ollama, llama.cpp ni TGI; cualquier aplicación debe usar el cargador incluido o un adaptador propio.
- Licencia no disponible: no se especifica licencia en el repositorio, por lo que el uso comercial queda sin marco legal claro y debe consultarse con el autor antes de cualquier despliegue productivo.
- Riesgo de alucinación en el código generado: el HTML/JS emitido puede contener errores o requerir ajustes; la model card indica que el arte visual y buena parte de la estructura del programa provienen de las escenas de entrenamiento, no de una comprensión general.
- Dependencia externa en tiempo de ejecución: el HTML generado necesita WebGL y acceso a red para cargar Three.js, lo que limita su uso en entornos offline.
- Solo inglés: el modelo está etiquetado únicamente para inglés y no se ha validado su comportamiento en castellano ni en otros idiomas.
- Corpus de entrenamiento pequeño (11.030 pares y grupos conversacionales en v11) y sin datos publicados sobre sesgos; la generalización más allá de los trucos y conceptos vistos en entrenamiento es incierta.
- El servidor OpenAI-compatible no soporta streaming y usa solo la última pregunta del usuario más un contexto limitado de preguntas previas; el soporte de vista previa HTML depende del renderizador de artefactos de la aplicación cliente.
- El modelo se distribuye como checkpoint interno WVY v11 renombrado; no hay garantía de mantenimiento ni de versiones futuras compatibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/StarpowerTechnology/wvy-skater-v1
- Demo de hardflip (vídeo): https://huggingface.co/StarpowerTechnology/wvy-skater-v1/resolve/main/media/hardflip-demo.mp4
- HTML de ejemplo generado (hardflip): https://huggingface.co/StarpowerTechnology/wvy-skater-v1/resolve/main/examples/hardflip.html
- White paper: https://huggingface.co/StarpowerTechnology/wvy-skater-v1/resolve/main/WVY-White-Paper.pdf
- Chat autocontenido en navegador: https://huggingface.co/StarpowerTechnology/wvy-skater-v1/resolve/main/chat.html
