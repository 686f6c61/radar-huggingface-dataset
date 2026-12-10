# SadikNawazAI/sadik-ai-ollama-qwen2.5-0.5b

## Resumen

SADIK AI Ollama Pack - Qwen2.5 0.5B Instruct es un repositorio de redistribucion que empaqueta el modelo Qwen2.5-0.5B-Instruct de Alibaba Cloud en formato GGUF con cuantizacion Q4_K_M, junto con un Modelfile para Ollama. El autor, Sadik Nawaz, descarga el blob GGUF que el proyecto Ollama distribuye para la etiqueta `qwen2.5:0.5b`, verifica su SHA-256 y lo republica sin modificaciones, anadiendo unicamente el Modelfile, la licencia, un aviso de atribucion y un fichero de checksums. No se ha realizado entrenamiento, fine-tuning, poda, fusion ni recuantizacion.

El modelo subyacente es Qwen2.5-0.5B-Instruct, un transformer denso de la familia Qwen2 con 494.032.768 parametros, tamano de hidden y embedding de 896 y una ventana de contexto de 32.768 tokens. Incorpora soporte de tool calling a traves de su plantilla de chat ChatML, lo que lo convierte en una opcion compacta para experimentos de agentes sencillos y despliegues en hardware muy limitado.

Su relevancia practica radica en el tamano: el fichero GGUF Q4_K_M ocupa 397.807.936 bytes (aproximadamente 379,4 MiB), lo que permite ejecutarlo en CPU sin GPU, en equipos de gama baja o en entornos embebidos. Es un modelo de texto unicamente, con licencia Apache 2.0, orientado a generacion conversacional y tareas basicas de razonamiento y matematicas simples.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2 (transformer denso, decoder-only) |
| Parametros totales | 494.032.768 (494,03M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | Q4_K_M (unica incluida en el repo) |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF v3 (fichero `qwen2.5-0.5b-Q4_K_M.gguf`) |
| Tamano de hidden / embedding | 896 |
| Tamano del fichero | 397.807.936 bytes (379,4 MiB) |
| Modalidades | solo texto |
| Etiqueta de origen en Ollama | `qwen2.5:0.5b` |
| SHA-256 del GGUF | `c5396e06af294bd101b30dce59131a76d2b773e76950acc870eda801d3ab0515` |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only de la familia Qwen2, con 494 millones de parametros y dimension oculta de 896. La informacion disponible no detalla el numero de capas, cabezas de atencion ni la composicion exacta del dataset de entrenamiento del modelo original. El repositorio no aporta datos sobre el proceso de preentrenamiento, el volumen de tokens utilizados ni las tecnicas de alineacion aplicadas por Alibaba Cloud (RLHF, DPO u otras); esa informacion corresponderia a la model card original de Qwen/Qwen2.5-0.5B-Instruct, que no se incluye en la informacion proporcionada.

La innovacion tecnica de este repositorio no reside en el modelo, sino en el empaquetado: se preserva la plantilla de chat oficial con soporte de herramientas (ChatML con `<|im_start|>` y `<|im_end|>`, y un bloque de tools dentro del mensaje de sistema) y se anade un Modelfile con un system prompt que atribuye explicitamente los pesos base a Alibaba Cloud y aclara que Sadik Nawaz solo empaqueto el modelo. El GGUF es identico byte a byte al que sirve Ollama, lo que garantiza reproducibilidad mediante el checksum SHA-256 publicado.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles y chino.
- Razonamiento basico y aritmetica simple (en la prueba del autor respondio correctamente a 17 + 25 con el resultado 42).
- Soporte de tool calling / function calling mediante la plantilla ChatML oficial de Qwen2.5, con bloque de herramientas en el mensaje de sistema.
- Base para experimentos de agentes simples, aunque con fiabilidad limitada por el tamano del modelo.
- Instrucciones y respuestas guiadas por prompt de sistema.
- No dispone de vision, audio ni otras modalidades; es exclusivamente de texto.
- No se documenta un modo de razonamiento extendido (thinking mode) en la informacion disponible.

## Casos de uso

- Prototipado rapido de asistentes conversacionales en local: el modelo se ejecuta en CPU sin GPU, lo que permite validar flujos de chat multi-turno en portatiles o equipos de gama baja antes de escalar a modelos mayores.
- Pruebas de integracion con Ollama y llama.cpp: sirve como modelo de referencia para verificar pipelines de despliegue, plantillas de chat y compatibilidad de herramientas antes de mover cargas a modelos mas grandes.
- Experimentos de tool calling en entornos controlados: gracias a la plantilla con soporte de herramientas, se pueden disenar agentes que invoquen funciones simples, validando siempre cada llamada antes de ejecutarla.
- Clasificacion y extraccion de texto ligera: tareas de etiquetado, resumen corto o extraccion de campos en ingles o chino donde el coste computacional es critico y no se requiere alta precision.
- Educacion y demostraciones: entorno de bajo coste para ensenar conceptos de cuantizacion GGUF, plantillas ChatML y despliegue local de LLM.
- Generacion de texto en dispositivos con recursos muy limitados: con unos 380 MiB en disco y un consumo de memoria moderado, encaja en entornos embebidos o contenedores pequenos para respuestas cortas.
- Pruebas de regresion de infraestructura: el checksum SHA-256 publicado permite verificar la integridad del binario en pipelines de CI y comprobar que el artefacto desplegado es el esperado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que las pruebas realizadas son comprobaciones de sanidad y no puntuaciones de benchmark: una unica respuesta correcta a una suma no mide la calidad del modelo.

| Prueba de sanidad | Resultado |
|---|---|
| `ollama create` con el Modelfile (Ollama 0.40.21) | correcto |
| `ollama pull hf.co/...` y llamada directa a la API | respondio `42` |
| Prompt `What is 17 + 25? Reply with the number only.` | `42` en 1,81 s incluyendo carga del modelo |
| Carga con llama.cpp build `b1-756aea7` en CPU | generacion de texto correcta |
| Arquitectura y metadatos reportados | `qwen2`, `494.03M`, `Q4_K_M` |

Entorno de prueba: Windows 10 Pro, Intel Core i5-6500T, sin GPU.

## Requisitos de hardware

- VRAM estimada para inferencia: no requiere GPU; en CPU el fichero Q4_K_M ocupa unos 380 MiB en disco y el consumo de memoria en ejecucion es del orden de varios cientos de MiB, creciendo con la longitud de contexto.
- GPU recomendadas: no disponibles; cualquier GPU consumer moderna puede alojarlo, pero no se documentan pruebas en GPU.
- Cabe en cualquier GPU consumer (incluidas integradas) y en CPU sin aceleracion.
- Opciones de despliegue: Ollama (directo desde el Hub o con el Modelfile empaquetado), llama.cpp y LM Studio (este ultimo no fue probado por el autor, aunque el fichero es GGUF v3 estandar).
- Latencia: en la prueba del autor, respuesta completa en 1,81 s incluyendo carga del modelo en un Intel Core i5-6500T sin GPU.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato / disponibilidad |
|---|---|---|---|---|---|
| SADIK AI Ollama Pack Qwen2.5 0.5B (este repo) | 494,03M | 32.768 | en, zh | Apache 2.0 | GGUF Q4_K_M + Modelfile en Hugging Face |
| Qwen/Qwen2.5-0.5B-Instruct (original) | 494,03M | 32.768 | en, zh | Apache 2.0 | safetensors y otros formatos en Hugging Face |
| qwen2.5:0.5b en Ollama | 494,03M | 32.768 | en, zh | Apache 2.0 | GGUF servido por la libreria de Ollama |

El contenido de pesos es identico en los tres casos; las diferencias se limitan al empaquetado, el system prompt y la distribucion. No se dispone de datos de benchmarks para comparar el rendimiento frente a otros modelos de tamano similar.

## Limitaciones y advertencias

- Con 494M parametros, las llamadas a herramientas son poco fiables; el propio autor recomienda validar cada llamada antes de ejecutarla.
- La cuantizacion Q4_K_M sacrifica algo de precision a cambio de tamano reducido.
- El contexto de 32k lo soporta la arquitectura, pero el uso de memoria crece con la longitud del contexto.
- Riesgo de sesgos y contenido incorrecto: Qwen puede generar respuestas sesgadas o erroneas; es necesario anadir capas propias de seguridad y validacion.
- Idiomas limitados a ingles y chino; no se documenta soporte de castellano.
- Solo texto: no hay vision ni audio.
- Licencia Apache 2.0, que permite uso comercial, pero la atribucion y el copyright de los pesos base siguen siendo de Alibaba Cloud.
- Este repositorio es un reempaquetado independiente y no esta afiliado ni respaldado por Alibaba Cloud ni por Ollama.
- No se han publicado benchmarks; no debe asumirse calidad a partir de las pruebas de sanidad del autor.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/SadikNawazAI/sadik-ai-ollama-qwen2.5-0.5b
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Pagina de la libreria de Ollama para qwen2.5: https://ollama.com/library/qwen2.5
- Demo / showcase: https://huggingface.co/spaces/SadikNawazAI/sadik-ai
- Coleccion de modelos SADIK AI: https://huggingface.co/collections/SadikNawazAI/sadik-ai-portable-local-models-6b1a5e75bf53a610288ea1ad
