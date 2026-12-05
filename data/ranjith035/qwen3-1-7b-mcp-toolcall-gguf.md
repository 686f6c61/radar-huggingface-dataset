# ranjith035/qwen3-1.7b-mcp-toolcall-gguf

## Resumen

Qwen3-1.7B-MCP-ToolCall-GGUF es un ajuste fino (fine-tuning) del modelo Qwen3-1.7B de Alibaba, publicado por el desarrollador independiente ranjith035. El modelo está especializado en la generación de llamadas a herramientas (tool calling) en JSON estricto, esquemas de servidores MCP (Model Context Protocol) y acciones de navegador estilo Playwright. Su propósito es convertir un modelo de propósito general de 1.700 millones de parámetros en un agente fiable para automatización de herramientas, con especial énfasis en la validez sintáctica de la salida.

El modelo se distribuye únicamente en formato GGUF con cuantización Q8_0 (aproximadamente 1,9 GB), pensado para ejecutarse en portátiles con GPU de gama de entrada. Según la model card, alcanza entre 60 y 90 tokens por segundo en una NVIDIA GTX 1650 Max-Q con 4 GB de VRAM mediante el servidor LaptopLLM, construido sobre llama.cpp. El repositorio ocupa 1,8 GB y acumula 220 descargas desde su publicación.

La relevancia del modelo radica en su enfoque práctico: demuestra que un modelo pequeño, ajustado específicamente para tool calling y cuantizado a 8 bits, puede alcanzar el 100 % de validez JSON y el 99,33 % de validez estricta de esquema en el conjunto de evaluación del autor, superando a su modelo base. Está licenciado bajo Apache-2.0, lo que permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-1.7B) |
| Parametros totales | 1.720.574.976 (1,72 mil millones) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 4.096 tokens en la configuracion de evaluacion (`-c 4096`); contexto nativo de Qwen3-1.7B no confirmado en la informacion disponible |
| Tipos de cuantizacion | Q8_0 (unica cuantizacion publicada, ~1,9 GB) |
| Idiomas soportados | No disponible (la model card no detalla idiomas; hereda los del modelo base Qwen3-1.7B) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-1.7B, un transformer decoder-only denso de 1,72 mil millones de parametros desarrollado por Alibaba. Sobre esta base, el autor aplico un ajuste fino supervisado orientado a tres tareas concretas: generacion de llamadas a herramientas en JSON estricto, cumplimiento de esquemas de servidores MCP y emision de acciones de navegador compatibles con Playwright. El conjunto de datos utilizado es `ranjith035/mcp-browser-toolcall-dataset`, publicado por el mismo autor, aunque la model card no especifica el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO.

La innovacion principal no reside en la arquitectura, sino en el proceso de especializacion y en la infraestructura de despliegue. El autor reporta mejoras medibles frente al modelo base en todas las metricas de validez de esquema, precision de nombre de herramienta y capacidad de abtencion (rechazo correcto cuando no procede invocar una herramienta). Ademas, el ajuste reduce la latencia extremo a extremo de 6.928 ms a 2.761 ms, un factor de 2,5x, probablemente porque el modelo genera salidas mas cortas y directas al haber sido entrenado para producir JSON compacto y valido.

## Capacidades

- Generacion de llamadas a herramientas (tool calling) en JSON estricto, con validez del 100 % en el conjunto de evaluacion del autor.
- Cumplimiento de esquemas estrictos de servidores MCP, con un 99,33 % de validez estricta de esquema.
- Emision de acciones de navegador estilo Playwright (navegacion, clics, rellenado de formularios).
- Precision del 99,33 % en la seleccion del nombre correcto de herramienta entre las disponibles.
- Capacidad de abtencion: el modelo reconoce cuando no debe invocar ninguna herramienta (95,24 % de acierto).
- Razonamiento multi-paso orientado a agentes, heredado del modelo base Qwen3.
- Generacion de texto conversacional (pipeline etiquetado como conversational).
- Capacidades multilingues: no detalladas en la informacion disponible; dependen del modelo base.
- Modo thinking: la model card no menciona el uso de etiquetas think en este ajuste.

## Casos de uso

- Agentes de automatizacion de navegador: el modelo puede generar secuencias de acciones Playwright (abrir URL, hacer clic en selectores, rellenar campos) para tareas de scraping o testing end-to-end, gracias a su entrenamiento especifico en este dominio.
- Integracion con servidores MCP: sirve como cerebro de un agente que debe elegir y parametrizar herramientas expuestas por servidores MCP, con la garantia de que la salida cumple el esquema declarado en el 99,33 % de los casos.
- Asistentes locales en portatiles sin GPU dedicada de gama alta: con 2,3 GB de VRAM en pico y cuantizacion Q8_0, puede ejecutarse en equipos con GTX 1650 o equivalentes, habilitando agentes de IA totalmente locales y privados.
- Automatizacion de pruebas de interfaz web: el modelo puede generar scripts de Playwright a partir de descripciones en lenguaje natural, reduciendo el trabajo manual en pipelines de CI/CD.
- Enrutamiento de herramientas en pipelines de datos: dado un conjunto de funciones disponibles (APIs, consultas SQL, comandos), el modelo selecciona la adecuada y genera los argumentos en JSON valido, lo que simplifica la integracion con orquestadores.
- Prototipado rapido de agentes en entornos con recursos limitados: al correr a 51 tok/s de generacion en una GTX 1650, permite iterar sobre disenos de agentes sin necesidad de infraestructura cloud.
- Atencion al cliente con invocacion de funciones: el modelo puede gestionar conversaciones multi-turno y decidir cuando consultar un backend (por ejemplo, estado de un pedido) mediante tool calling, con bajo coste de inferencia.

## Benchmarks y rendimiento

Resultados reportados por el autor en un conjunto de evaluacion retenido, medidos en una NVIDIA GeForce GTX 1650 Max-Q (4 GB VRAM) con LaptopLLM (llama.cpp CUDA b12843, `-ngl 99 -c 4096`). El modelo base se evaluo sobre 50 ejemplos; el ajustado, sobre 150.

| Metrica | Base Qwen3-1.7B (Q8_0) | Ajustado (Q8_0) | Delta |
|---|---|---|---|
| Validez JSON (%) | 90,0 | 100,0 | +10,0 |
| Validez estricta de esquema (%) | 88,0 | 99,33 | +11,33 |
| Precision de nombre de herramienta (%) | 88,0 | 99,33 | +11,33 |
| Precision de abtencion (%) | 83,33 | 95,24 | +11,91 |
| Latencia extremo a extremo media (ms) | 6.928,4 | 2.760,6 | 2,5x mas rapido |
| pp512 (tok/s) en GTX 1650 Max-Q | — | 378,69 ± 1,39 | — |
| tg128 (tok/s) en GTX 1650 Max-Q | — | 51,45 ± 5,17 | — |
| VRAM pico (`-c 4096 -ngl 99`) | — | 2.317 MiB (~2,26 GiB) | — |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,3 GB en pico con contexto de 4.096 tokens y todas las capas en GPU (`-ngl 99`).
- GPU recomendadas: NVIDIA GTX 1650 Max-Q (4 GB) es el hardware de referencia del autor; cualquier GPU con 4 GB o mas de VRAM deberia ser suficiente. GPUs de gama alta (RTX 4090, A100, H100) funcionaran sin problema pero estan sobredimensionadas para este modelo.
- Cabe en GPU de consumo: si, en tarjetas con 4 GB de VRAM o mas (GTX 1650, RTX 3050, RTX 4060, etc.).
- Opciones de despliegue: LaptopLLM (servidor basado en llama.cpp), llama.cpp (`llama-server`), y cualquier runtime compatible con GGUF como Ollama. El autor proporciona el comando `llama-server.exe -m qwen3-1.7b-mcp-q8_0.gguf -ngl 99 -c 4096 --port 8080`.
- Latencia y throughput: 51,45 tok/s de generacion (`tg128`) y 378,69 tok/s de prefill (`pp512`) en GTX 1650 Max-Q; latencia extremo a extremo media de 2.760,6 ms por llamada completa de herramienta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen3-1.7B-MCP-ToolCall (este) | 1,72 B | 4.096 (config. evaluada) | Tool calling JSON estricto, MCP, navegador | Apache-2.0 | GGUF Q8_0 |
| Qwen3-1.7B (base) | 1,72 B | No confirmado en la informacion disponible | Proposito general | Apache-2.0 | Safetensors, GGUF |
| Otros modelos especializados en tool calling de tamano similar | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparacion directa con alternativas especializadas en tool calling de tamano comparable no esta disponible en la informacion proporcionada. El unico punto de referencia documentado es el modelo base Qwen3-1.7B, frente al cual el ajuste mejora la validez JSON (+10 puntos), la validez de esquema (+11,33), la precision de herramienta (+11,33) y la latencia (2,5x menor).

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; al heredar el modelo base Qwen3-1.7B, puede reproducir sesgos presentes en sus datos de entrenamiento.
- Riesgo de alucinacion: aunque la validez JSON es del 100 % en el conjunto evaluado, un JSON sintacticamente valido puede contener argumentos incorrectos o inventados; la validez de esquema no garantiza la correccion semantica.
- Limitaciones de contexto: la evaluacion se realizo con 4.096 tokens de contexto; no se confirma el contexto nativo maximo del modelo base en la informacion disponible.
- Limitaciones de idioma: la model card no detalla los idiomas soportados; el ajuste se centro en tool calling y no se ha evaluado el rendimiento multilingue.
- Restricciones de licencia: Apache-2.0 permite uso comercial, modificacion y redistribucion, con la obligacion de mantener el aviso de licencia y la atribucion.
- Caveat para produccion: las metricas provienen de un unico conjunto de evaluacion retenido generado por el autor, con 150 ejemplos, y de un unico dispositivo (GTX 1650 Max-Q). No hay validacion independiente.
- Solo se publica la cuantizacion Q8_0; no hay variantes Q4_K_M u otras que reduzcan aun mas los requisitos de memoria.
- El modelo tiene 220 descargas y 0 likes, lo que indica una adopcion muy limitada y ausencia de validacion por parte de la comunidad.
- La fecha de creacion del repositorio (2026-12-04) es posterior a la fecha actual, lo que puede indicar un error en los metadatos de la plataforma.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ranjith035/qwen3-1.7b-mcp-toolcall-gguf
- Modelo base Qwen3-1.7B: https://huggingface.co/Qwen/Qwen3-1.7B
- Dataset de entrenamiento: https://huggingface.co/datasets/ranjith035/mcp-browser-toolcall-dataset
- Repositorio LaptopLLM: https://github.com/ranjith035/LaptopLLM
