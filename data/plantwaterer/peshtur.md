# plantwaterer/peshtur

## Resumen

`peshtur` es un modelo de decision visual de 4.539 millones de parametros desarrollado por el usuario `plantwaterer` y publicado en Hugging Face en noviembre de 2026. Se trata de un ajuste fino (LoRA fusionado) del modelo multimodal Qwen3.5-4B de Alibaba, orientado especificamente a responder preguntas de opcion multiple sobre imagenes. A diferencia de un modelo generativo convencional, `peshtur` no decodifica tokens: emite una distribucion de probabilidad calibrada sobre un maximo de 26 opciones (codigos A..Z) en una sola pasada hacia delante.

El modelo forma parte de un sistema de dos componentes. En cada peticion, un motor OCR externo (PP-OCRv5 en su variante mobile, de PaddlePaddle) lee el texto de las imagenes y lo inyecta en el prompt como estado adicional antes de la inferencia. Las cifras de precision y latencia publicadas incluyen ese OCR en vivo. El resultado es un motor de decision multimodal pensado para tareas de evaluacion con imagen y opciones discretas, no para generacion abierta.

La relevancia actual reside en su enfoque: sustituye la generacion autoregresiva por una cabeza de lectura lineal de 26 vias entrenada por destilacion de tres modelos profesores, lo que reduce latencia y elimina el riesgo de respuestas fuera de formato. La licencia Apache-2.0 y su tamano contenido (9,08 GB en bf16) lo hacen desplegable en GPUs de 16 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido (Qwen3.5): 8 capas de atencion completa no causal + 24 capas recurrentes Gated DeltaNet, con encoder de vision |
| Parametros totales | 4.539.265.536 (4,54 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el prompt incluye imagenes y opciones; sin cifra publicada) |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16; sin GGUF ni cuantizaciones oficiales) |
| Idiomas soportados | no disponible (OCR de reconocimiento en ingles; el modelo base Qwen3.5 es multilingue, pero no se documenta) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (bf16, 2 shards, 9,08 GB) + `readout.safetensors` (fp32, 26x2560) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B (revision `851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a`) y conserva su `config.json`, tokenizer, processor y plantilla de chat. La arquitectura es hibrida: 8 capas de atencion completa que operan de forma bidireccional (`is_causal=False`, via PyTorch SDPA) sobre el prompt, y 24 capas recurrentes Gated DeltaNet que permanecen causales. El embedding de parches de vision (Conv3d) se linealiza a un producto matricial equivalente. Sobre el modelo se anade una cabeza de lectura lineal fp32 de 26 vias (`readout.safetensors`: peso `[26, 2560]` y sesgo `[26]`) inicializada desde las filas A..Z del `lm_head` del modelo base.

El ajuste fino empleo LoRA de rango 16 (alpha 32) sobre las 248 matrices lineales del modelo de lenguaje, con el encoder de vision y el merger congelados. El conjunto de entrenamiento consta de 323.264 preguntas de opcion multiple con vision, con el texto OCR de PP-OCRv5 ya inyectado en el prompt `d3`; una epoca, 5.051 pasos de optimizador, batch efectivo 64, LR coseno de 5e-5 para LoRA y 3e-4 para la cabeza, weight decay 0,02. Las etiquetas objetivo se obtuvieron por destilacion de tres profesores: entropia cruzada de etiquetas suaves contra `0.5 * one_hot(gold) + 0.5 * mean(p_WeMM, p_peshashaga, p_vxg2)` con suavizado de etiquetas de 0,05. El modo de razonamiento (`enable_thinking`) esta desactivado.

## Capacidades

- Respuesta a preguntas de opcion multiple sobre imagenes: devuelve una distribucion de probabilidad calibrada sobre entre 2 y 26 opciones en una sola pasada, sin decodificacion de tokens.
- Integracion de OCR: el motor lee el texto de las imagenes (hasta 60 lineas o 1.200 caracteres por imagen) y lo incorpora al estado del prompt.
- Entrada multimodal: soporta una o varias imagenes por peticion, redimensionadas a entre 589.824 y 1.638.400 pixeles manteniendo la relacion de aspecto.
- Formato de salida restringido: solo codigos A..Z, lo que elimina respuestas mal formadas en tareas de seleccion.
- Razonamiento implicito sobre estado, pregunta y opciones segun el formato de prompt `d3`.
- No soporta generacion de texto libre, tool calling, function calling ni razonamiento multi-paso agentico segun la informacion disponible.
- Capacidades multilingues: no documentadas; el reconocimiento OCR incluido es en ingles.

## Casos de uso

- Evaluacion visual automatizada en benchmarks: el modelo responde preguntas de opcion multiple sobre imagenes con salida acotada a codigos, lo que facilita el calculo de metricas de exactitud y la calibracion de probabilidades.
- Moderacion de contenido con criterios discretos: dado un conjunto de categorias (A..Z), clasifica imagenes en una sola pasada con distribucion de probabilidad, util para umbrales de confianza.
- Control de calidad industrial: comparar imagenes de producto o piezas contra opciones de defecto predefinidas, aprovechando la lectura OCR de etiquetas y numeros de serie.
- Extraccion de decisiones en formularios y documentos escaneados: el OCR inyecta el texto y el modelo selecciona la opcion correcta entre alternativas, adecuado para triaje documental.
- Clasificacion de capturas de pantalla en soporte tecnico: identificar la categoria de error o pantalla entre opciones predefinidas a partir de la imagen y el texto visible.
- Evaluacion de imagenes medicas o tecnicas con opciones cerradas: seleccion entre diagnosticos o estados posibles cuando el conjunto de respuestas esta acotado y se requiere probabilidad calibrada.
- Anotacion asistida en pipelines de datos: generar etiquetas de opcion multiple sobre lotes de imagenes con un solo forward pass por elemento, reduciendo coste frente a modelos generativos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 12.531 MiB (13,1 GB) medidos en RTX PRO 6000 y 11.747 MiB (12,3 GB) en H200, incluyendo PaddleOCR cargado en la misma GPU.
- Pesos bf16: 9,08 GB en 2 shards; cabe en GPUs de 16 GB o superiores.
- GPUs probadas oficialmente: NVIDIA RTX PRO 6000 Blackwell y NVIDIA H200.
- Entorno: Linux x86_64, Python 3.12, `torch==2.14.1` (CUDA 13.0), `triton==3.8.0`, `transformers==5.12.1`, `flash-linear-attention==0.5.2`, `paddlepaddle-gpu==3.2.0` (CUDA 12.9), `paddleocr==3.7.0`, `paddlex==3.7.2`.
- Dependencias de sistema: `libgl1` y `libglib2.0-0` (OpenCV), `uv` y `curl`.
- Despliegue: motor propio `peshtur.py` (Decision Index), invocado via `uv run --frozen python -m decision_index vision pipeline`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo de salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| peshtur | 4,54 B | no disponible | Distribucion sobre 2-26 opciones (sin decodificacion) | Apache-2.0 | Hugging Face |
| Qwen3.5-4B (base) | 4 B aprox. | no disponible | Generacion de texto libre | Apache-2.0 | Hugging Face |
| Modelos VLM generativos de tamano similar | variable | variable | Texto generado | variable | Hugging Face |

La comparacion directa con alternativas de la misma categoria (motores de decision visual con salida de opcion multiple calibrada) no esta disponible en la informacion proporcionada. Frente a su modelo base, la diferencia clave es la cabeza de lectura de 26 vias y la atencion no causal sobre el prompt, que sustituyen la generacion autoregresiva.

## Limitaciones y advertencias

- El modelo solo responde con codigos A..Z; no genera texto libre ni explicaciones.
- Depende de un OCR externo (PP-OCRv5 mobile) que puede introducir errores en el texto inyectado; el propio autor advierte que el estado OCR "puede contener errores".
- El reconocimiento OCR incluido es en ingles, lo que limita el uso con imagenes en otros idiomas.
- El limite de 60 lineas o 1.200 caracteres por imagen puede truncar documentos densos.
- No se documentan sesgos conocidos ni tasas de alucinacion; al ser una tarea de seleccion cerrada, el riesgo de respuestas invalidas es bajo, pero la calibracion de probabilidades no esta verificada externamente.
- No hay cuantizaciones oficiales ni soporte documentado para motores de inferencia estandar (vLLM, llama.cpp, Ollama, TGI), lo que limita el despliegue fuera del motor propio.
- Requiere Linux x86_64 y un entorno Python muy especifico (versiones fijadas de torch, transformers y PaddlePaddle), lo que complica la reproducibilidad.
- El modelo base Qwen3.5-4B se referencia por revision fija; cambios en el modelo base no se reflejan.
- Uso comercial permitido por Apache-2.0, pero el OCR de PaddlePaddle se carga desde el Hub en revisiones fijadas y no se redistribuye; conviene verificar sus terminos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/plantwaterer/peshtur
- Modelo base Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B/tree/851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a
- Decision Index (motor de inferencia): https://github.com/apolinario/decision-index
- PP-OCRv5 (PaddleOCR): https://github.com/PaddlePaddle/PaddleOCR
- Detector OCR: https://huggingface.co/PaddlePaddle/PP-OCRv5_mobile_det
- Reconocimiento OCR en ingles: https://huggingface.co/PaddlePaddle/en_PP-OCRv5_mobile_rec
