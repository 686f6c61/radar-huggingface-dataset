# ShayonSarker/SmolVLM-500M-Instruct-Q4_K_M-GGUF

## Resumen

SmolVLM-500M-Instruct-Q4_K_M-GGUF es una cuantizacion GGUF del modelo base HuggingFaceTB/SmolVLM-500M-Instruct, publicada por el usuario ShayonSarker. A diferencia de una conversion multimodal completa, este repositorio contiene unicamente la torre de texto del VLM original (291 tensores, arquitectura llama), de modo que el runtime rechaza cualquier entrada de imagen. El encoder de vision SigLIP y el proyector `mmproj` no estan incluidos: el intento de conversion multimodal fallo su puerta de validacion de vision (0/50 en ChartQA) y se documento por separado.

El modelo resuelve el problema de desplegar un modelo de lenguaje pequeno y conversacional en entornos con recursos muy limitados. Con aproximadamente 409 millones de parametros y un fichero Q4_K_M de unos 303 MB, cabe en practicamente cualquier dispositivo y funciona completamente offline. La cuantizacion se genero con llama.cpp y una matriz de importancia (imatrix) calibrada sobre 3000 lineas de wikitext-2, alcanzando 5,89 bits por peso y una degradacion de perplejidad del 1,85 % frente al F16 de referencia.

Es relevante ahora porque los modelos de menos de 1000 millones de parametros estan encontrando hueco en inferencia en el borde (edge), prototipado rapido y pipelines de CI donde el coste por token importa. No obstante, conviene subrayar que se trata de la torre de texto de un VLM de 500M: responde de forma muy telegrafica, repite la respuesta varias veces y no debe confundirse con un asistente conversacional ni con un modelo de vision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (torre de texto del VLM SmolVLM; arquitectura llama en GGUF) |
| Parametros totales | 409.252.800 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens (usado en la evaluacion; contexto nativo del base no disponible) |
| Tipos de cuantizacion | Q4_K_M (5,89 bits/peso por fallback parcial a q5_0/q8_0) y Q8_0 |
| Idiomas soportados | no disponible (calibracion en ingles con wikitext-2) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base SmolVLM-500M-Instruct es un VLM compuesto por un encoder de vision SigLIP y una torre de texto transformer de 960 dimensiones ocultas. Este repositorio GGUF conserva exclusivamente la torre de texto, con 291 tensores y arquitectura compatible con llama.cpp. No se incluye informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo original.

La innovacion tecnica destacable de esta publicacion es el proceso de cuantizacion: se empleo una imatrix generada sobre 3000 lineas de wikitext-2 (semilla 42, 625 chunks, 4 hilos) con llama.cpp `0.4.1-dev`. Como las capas de 960 dimensiones de SmolVLM no se dividen de forma exacta para Q4_K, llama.cpp aplico un fallback parcial a q5_0 y q8_0, resultando en 5,89 bits por peso efectivos. La validacion se limito a perplejidad sobre 128 lineas reservadas de wikitext con contexto de 2048; no se ejecutaron evaluaciones de tarea.

## Capacidades

- Generacion de texto y respuesta a preguntas factuales sencillas (capitales, simbolos quimicos, datos basicos).
- Formato conversacional de instrucciones heredado del modelo base (prompt tipo `Question: ...\nAnswer:`).
- Respuestas muy breves y directas, adecuadas para extraccion de datos puntuales.
- Capacidades multilingues: no disponibles de forma documentada; la calibracion se realizo en ingles.
- Tool calling / function calling: no disponible.
- Razonamiento multi-paso y uso como agente: no disponible.
- Vision: no incluida (el encoder SigLIP y el `mmproj` estan ausentes y el runtime rechaza imagenes).
- Modo thinking: no disponible.

## Casos de uso

- Clasificacion y extraccion de entidades en el borde: con 303 MB y ejecucion 100 % offline, puede desplegarse en dispositivos de bajos recursos para etiquetar textos cortos o extraer campos estructurados sin conexion.
- Prototipado rapido de pipelines de NLP: sirve como baseline ligero para validar una arquitectura de inferencia antes de escalar a modelos mayores, gracias a su compatibilidad con llama.cpp y Ollama.
- Respuestas factuales de un solo turno: adecuado para preguntas cerradas con respuesta corta (capitales, unidades, simbolos), donde la brevedad es una ventaja y no requiere conversacion.
- Pruebas de integracion en CI/CD: su tamano reducido permite incluirlo en tests automatizados que verifiquen el correcto funcionamiento de la cadena de inferencia (tokenizacion, plantillas, stop sequences) sin coste de GPU.
- Educacion y demostraciones: util para mostrar el funcionamiento interno de un modelo de lenguaje y de la cuantizacion GGUF en talleres o clases, con requisitos de hardware minimos.
- Filtrado previo en pipelines de recuperacion: puede actuar como primer clasificador barato para descartar consultas irrelevantes antes de invocar un modelo mayor, reduciendo coste por token.

## Benchmarks y rendimiento

Los unicos datos publicados son de perplejidad sobre wikitext (128 lineas reservadas, contexto 2048):

| Modelo | Perplejidad | Tamano |
|---|---|---|
| F16 (referencia) | 13,5363 | 0,8 GB |
| Q8_0 | 13,5752 (+0,29 %) | 0,4 GB |
| Q4_K_M | 13,7871 (+1,85 %) | 0,3 GB |

La puerta de calidad exigia una degradacion inferior al 5 % y se cumplio. No se han publicado resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: unos 0,3 GB para Q4_K_M y 0,4 GB para Q8_0, mas el overhead del runtime (tipicamente menos de 1 GB en total).
- GPU recomendadas: cualquier GPU consumer con 2 GB o mas de VRAM; tambien funciona en CPU pura.
- Cabe en GPU consumer: si, en practicamente cualquier modelo (GTX 1050, RTX 3050, RTX 4090, etc.) e incluso en dispositivos integrados.
- Opciones de despliegue: llama.cpp (`llama-cli`), Ollama (mediante `Modelfile`), y cualquier runtime compatible con GGUF; el repo incluye los artefactos de reproduccion (`imatrix.dat`, `calib.txt`, `REPRO.json`, `SHA256.txt`).
- Latencia y throughput: no disponibles de forma medida; por tamano se espera inferencia en tiempo real en CPU moderna, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Formato |
|---|---|---|---|---|---|
| SmolVLM-500M-Instruct-Q4_K_M-GGUF (este) | 409 M (torre de texto) | 2048 (evaluado) | No | Apache-2.0 | GGUF |
| SmolVLM-500M-Instruct (base) | ~500 M (VLM completo) | no disponible | Si (SigLIP) | Apache-2.0 | safetensors |
| Qwen2.5-0.5B-Instruct | ~494 M | 32 768 | No | Apache-2.0 | safetensors, GGUF |
| SmolLM2-360M-Instruct | ~362 M | 8192 | No | Apache-2.0 | safetensors, GGUF |

Frente a alternativas de texto puro del mismo orden de magnitud (Qwen2.5-0.5B o SmolLM2-360M), este modelo parte de una torre de texto de un VLM y no ha sido evaluado en tareas de razonamiento o codigo, por lo que la comparacion de rendimiento no esta disponible.

## Limitaciones y advertencias

- Solo torre de texto: no incluye encoder de vision ni `mmproj`; cualquier entrada de imagen es rechazada por el runtime.
- Validacion unicamente por perplejidad: no se ejecutaron evaluaciones de tarea; conviene verificar en el caso de uso concreto antes de produccion.
- Calibracion en ingles (wikitext-2): el comportamiento en otros idiomas o dominios puede degradarse.
- Repeticion: el modelo tiende a repetir la misma respuesta hasta cuatro veces; se recomienda anadir stop sequences o usar la plantilla de instrucciones.
- Respuestas extremadamente telegraficas: no es un asistente conversacional y no mantiene dialogos multi-turno complejos.
- Posible alucinacion en preguntas fuera de su distribucion de entrenamiento, agravada por el tamano reducido.
- Licencia Apache-2.0: permite uso comercial, pero el autor no ofrece garantias y la calidad del VLM original no debe inferirse de este repositorio.
- El fallback de cuantizacion a q5_0/q8_0 en algunas capas esta documentado por el autor, pero implica un perfil de bits no uniforme.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/ShayonSarker/SmolVLM-500M-Instruct-Q4_K_M-GGUF
- GitHub (recetas de build y pipeline): https://github.com/Dadhichi-Sarker-Shayon/model-SmolVLM-500M-Instruct-gguf
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolVLM-500M-Instruct
- Intento fallido de conversion multimodal: https://huggingface.co/ShayonSarker/SmolVLM-500M-Instruct-MM-GGUF
