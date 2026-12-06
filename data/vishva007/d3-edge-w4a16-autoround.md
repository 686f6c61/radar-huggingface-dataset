# Vishva007/d3-edge-W4A16-AutoRound

## Resumen

d3-edge-W4A16-AutoRound es una version cuantizada a 4 bits (W4A16) del modelo multimodal d3-edge, desarrollado por vLLM Semantic Router como parte de Decision 3.0. No es un modelo generativo al uso: se trata de un "decision model" de 393 millones de parametros (0,59B segun la model card) que evalua entradas multimodales (texto, JSON, imagenes y fragmentos de video) contra preguntas de decision y devuelve probabilidades directamente en un unico paso hacia delante, sin generar tokens. Resuelve el problema del enrutamiento semantico y la clasificacion zero-shot en pipelines de agentes y sistemas RAG.

La cuantizacion la ha realizado el usuario Vishva007 (repositorio publicado bajo el espacio OpenTensorLab) usando Intel AutoRound con una configuracion orientada a produccion: W4A16, grupo de tamano 32, simetrica, 1200 iteraciones y 512 muestras de calibracion. Un detalle tecnico relevante es que el encoder de vision se mantiene sin cuantizar (FP16/BF16) para preservar la fidelidad en tareas de grounding visual y video.

Es relevante ahora porque reduce la huella de pesos del backbone de lenguaje entre 3 y 3,5 veces respecto a BF16, lo que permite desplegar un modelo de decision multimodal en aceleradores de baja memoria, GPUs de estacion de trabajo o hardware embebido, manteniendo supuestamente cero degradacion en benchmarks de QA visual segun el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con encoder de vision (no cuantizado) y backbone de lenguaje con atencion lineal; libreria qwen3_5 |
| Parametros totales | 393.535.680 (0,59B segun model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (la calibracion uso seqlen 4096) |
| Tipos de cuantizacion | W4A16 (pesos 4 bits, activaciones 16 bits), grupo 32, simetrica; encoder de vision en FP16/BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (custom_code, requiere trust_remote_code) |

## Arquitectura y entrenamiento

El modelo base d3-edge se describe como un modelo de decision multimodal de 0,59B construido sobre la arquitectura qwen3_5, con un encoder de vision que procesa imagenes y video ademas de texto y JSON. Su particularidad es que no genera tokens: recibe un "state" (la entrada a evaluar) y un conjunto de "questions" tipadas (choice, noul —equivalente a yes/no—, score) y emite probabilidades por respuesta en una sola pasada. La model card menciona soporte de atencion lineal y una dependencia opcional de flash-linear-attention para acelerar ese componente.

Sobre el entrenamiento del modelo base no se proporciona informacion en la documentacion disponible (numero de tokens, composicion del dataset, uso de RLHF/DPO). Lo que si se detalla es el proceso de cuantizacion post-entrenamiento con AutoRound: calibracion con 512 muestras, batch 4, secuencia 4096, 1200 iteraciones y torch.compile activado; se excluye explicitamente el modulo no textual de la cuantizacion para evitar deriva visual.

## Capacidades

- Clasificacion zero-shot multimodal: evalua texto, JSON, imagenes y clips de video contra preguntas de decision definidas por el usuario.
- Tipos de pregunta soportados: choice (seleccion entre criterios), noul (si/no) y score (puntuacion ordinal sobre una escala de criterios).
- Salida de probabilidades directas en un unico forward pass, sin decodificacion autoregresiva de tokens.
- Procesamiento de imagenes en multiples formatos de entrada: rutas locales, URLs, objetos PIL y cadenas base64.
- Procesamiento de video para tareas de grounding visual.
- API de decision `system_one(state, questions, images=...)` que devuelve un diccionario de respuestas.
- Integracion con vLLM Semantic Router para enrutamiento de peticiones.
- Capacidades multilingues: no disponible.
- Tool calling y razonamiento multi-paso: no disponible (el modelo no genera texto ni ejecuta agentes; su funcion es clasificar y enrutar).

## Casos de uso

- Enrutamiento de tickets de soporte: clasificar una consulta entrante en equipos (devoluciones, facturacion, tecnico) combinando preguntas de tipo choice y yes/no en una sola llamada, con probabilidades calibradas para umbrales de derivacion.
- Triaje de urgencia: usar preguntas de tipo score para asignar niveles de prioridad (rutina, pronto, hoy) sobre el texto de la incidencia, alimentando colas de atencion con orden de prioridad.
- Verificacion documental con vision: comprobar si una imagen adjunta (recibo, albaran, captura) contiene la informacion declarada por el usuario mediante preguntas yes/no, manteniendo el encoder visual sin cuantizar para no perder detalle.
- Routing semantico en pipelines de agentes LLM: decidir que modelo o herramienta debe atender cada peticion antes de invocar un LLM grande, reduciendo coste y latencia al resolver la decision con un modelo de 0,4B.
- Moderacion y clasificacion de contenido: evaluar politicas de aceptacion sobre texto e imagenes con preguntas de criterios multiples, devolviendo probabilidad por categoria.
- Grounding de video en revision de incidencias: analizar clips cortos para determinar si muestran un defecto o evento concreto, util en soporte postventa o control de calidad.
- Despliegue en edge: ejecutar el clasificador en GPUs de baja VRAM o dispositivos embebidos gracias a la reduccion de pesos 3-3,5x frente a BF16.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numericos en la informacion disponible. La model card afirma cero degradacion en CV-Bench y Perception Test respecto al modelo base gracias al encoder de vision sin cuantizar, pero no aporta cifras.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 0,9 GB; con pesos W4A16 el backbone de lenguaje se reduce aproximadamente 3-3,5x respecto a BF16, por lo que la inferencia completa (incluido encoder visual en FP16/BF16) deberia caber holgadamente en GPUs de 8 GB o menos.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060/4060 en adelante) es suficiente; tambien aceleradores edge de baja memoria y GPUs de estacion de trabajo (A100/H100 no son necesarias).
- Cabe en GPU consumer: si, con margen amplio.
- Opciones de despliegue: transformers con `trust_remote_code=True` y `device_map="auto"`; dependencias torch, torchvision, pillow, opencv-python-headless, safetensors, accelerate y auto-round; flash-linear-attention opcional para acelerar la atencion lineal. No se documenta soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| d3-edge-W4A16-AutoRound (este) | 0,39B | no disponible | Decision multimodal cuantizado 4 bits | Apache 2.0 | Hugging Face |
| vllm-sr/d3-edge (base) | 0,59B | no disponible | Decision multimodal BF16 | Apache 2.0 | Hugging Face |
| Clasificadores zero-shot tipo CLIP/BGE | variable | variable | Clasificacion texto/imagen | variable | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto libre ni admite conversacion; solo responde a preguntas de decision predefinidas.
- Requiere `trust_remote_code=True` y codigo custom (qwen3_5), lo que implica revisar el codigo remoto antes de usarlo en produccion.
- La model card exige transformers 5.17.0; versiones distintas pueden no cargar el modelo correctamente.
- No hay informacion sobre sesgos del modelo base ni sobre la composicion de sus datos de entrenamiento.
- Riesgo de alucinacion: aunque emite probabilidades, la fiabilidad de esas probabilidades como calibracion no esta documentada; conviene validar umbrales con datos propios.
- Idiomas soportados no disponibles: no se puede asumir buen rendimiento en castellano sin evaluacion previa.
- La cuantizacion W4A16 puede introducir degradacion no medida en tareas de texto; solo se afirma preservacion en vision.
- El README incluye enlaces de afiliado a RunPod y promociones; no son parte tecnica del modelo.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y el codigo custom deben verificarse por separado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Vishva007/d3-edge-W4A16-AutoRound
- Modelo base: https://huggingface.co/vllm-sr/d3-edge
- Intel AutoRound (repositorio): https://github.com/intel/auto-round
- RunPod (enlace promocional incluido en la model card): https://runpod.io?ref=iabrlp7z
- Papers, blogs o demos adicionales: no disponibles
