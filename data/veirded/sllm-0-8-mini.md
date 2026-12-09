# Veirded/SLLM-0.8-Mini

## Resumen

SLLM 0.8 Mini es un modelo de lenguaje de escala minima desarrollado por Veirded, con 2.500.416 parametros (aproximadamente 2,5 millones). Se presenta como el miembro mas pequeno de la familia SLLM 0.8, que incluye tambien SLLM 0.8 Small con unos 5 millones de parametros. Su proposito declarado es explorar cuanto puede aprender un modelo de este tamano en areas como aritmetica, conocimiento general, conversacion, identidad, nociones basicas de medicina, ciencia y honestidad.

Tecnicamente se trata de un transformer denso de 4 capas, anchura oculta de 192, 6 cabezas de atencion de 32 dimensiones cada una y anchura de feed-forward de 960. La longitud de contexto es de solo 205 tokens y el vocabulario de 2.048 tokens, lo que lo situa en la categoria de modelos experimentales para investigacion sobre entrenamiento a muy baja escala, no como un asistente de proposito general.

Es relevante ahora como referencia reproducible para estudiar el comportamiento de modelos sub-10M en tareas acotadas, y por su licencia MIT, que permite reutilizacion y experimentacion sin restricciones. No obstante, sus capacidades reales son muy limitadas y sus propios benchmarks internos reflejan un rendimiento global del 34%.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (4 capas, hidden 192, 6 cabezas de atencion de 32 dim., FFN 960) |
| Parametros totales | 2.500.416 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 205 tokens |
| Tipos de cuantizacion | No disponible (evaluado en FP32; no se documentan GGUF ni otras cuantizaciones) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (repositorio PyTorch) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer densa de 4 capas con anchura oculta de 192, 6 cabezas de atencion de 32 dimensiones y una capa feed-forward de anchura 960. El vocabulario es de 2.048 tokens y la ventana de contexto de 205 tokens. No se documentan innovaciones como atencion lineal, decodificacion especulativa ni arquitecturas hibridas; se trata de un transformer convencional a muy pequeña escala.

El entrenamiento se realizo sobre un dataset local de 360.847 ejemplos y 14.159.921 tokens (tokenizados para Mini), que cubre aritmetica, preguntas y respuestas generales, honestidad, conversaciones, identidad, nociones basicas de medicina y ciencia. No se especifica si hubo RLHF, DPO u otras fases de alineamiento, ni la composicion exacta por dominio. La evaluacion se realizo en precision FP32 con decodificacion greedy.

## Capacidades

- Generacion de texto en ingles a nivel basico, orientada a respuestas cortas.
- Aritmetica elemental y respuestas a preguntas generales dentro del dominio de entrenamiento.
- Conversacion simple e identidad (el modelo responde a preguntas sobre si mismo segun su entrenamiento).
- Nociones basicas de medicina y ciencia, con calidad limitada.
- Comportamiento orientado a la honestidad (declarar incertidumbre), aunque con resultados modestos en el benchmark.
- No dispone de tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multimodales (vision, audio) ni modo de razonamiento explicito.
- Multilingue: solo ingles.

## Casos de uso

- Investigacion sobre entrenamiento a muy baja escala: utilizar el modelo como banco de pruebas reproducible para estudiar curvas de aprendizaje, tokenizacion y composicion de datasets en regimen sub-10M, gracias a que el autor documenta el numero de ejemplos y tokens.
- Inferencia local en CPU sin GPU: el modelo cabe holgadamente en memoria y puede ejecutarse offline en cualquier portatil, lo que lo hace util para demos educativas de despliegue de LLM.
- Ensenanza de fundamentos de transformers: inspeccionar sus 4 capas y 2.048 tokens de vocabulario facilita explicar atencion, embeddings y generacion autoregresiva en clase.
- Pruebas de pipelines de evaluacion: su tamano permite iterar rapidamente sobre harnesses de benchmark (como el SLLM-Bench-002 del autor) sin coste de computo.
- Experimentos de alineamiento y honestidad a pequeña escala: el dataset incluye ejemplos de honestidad, lo que permite estudiar como se comporta un modelo minimo ante preguntas fuera de su conocimiento.
- Prototipado de interfaces de chat con contexto independiente: el script `chat.py` del autor demuestra un bucle de conversacion sin memoria entre turnos, util como esqueleto para aplicaciones de demostracion.
- Baseline en comparativas de modelos pequeños: sirve como referencia inferior en estudios que comparen tecnicas de destilacion o preentrenamiento a distintas escalas.

## Benchmarks y rendimiento

Resultados en SLLM-Bench-002 (100 preguntas, 8 materias, correccion manual, decodificacion greedy, hasta 96 tokens nuevos, contexto nuevo por pregunta):

| Materia | Puntuacion |
|---|---:|
| Matematicas | 43,8% |
| Conocimiento general | 58,3% |
| Honestidad | 33,3% |
| Conversacion e identidad | 46,9% |
| Nociones basicas de medicina | 10% |
| Ciencia | 35% |
| Fisica | 33,3% |
| Razonamiento de sentido comun | 0% |
| **Global** | **34%** |

No se han publicado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB en FP32 (2,5M parametros); practicamente despreciable.
- GPU recomendadas: no requiere GPU; cualquier CPU moderna es suficiente. Funciona en A100, H100 o RTX 4090 sin aprovechar su capacidad.
- Cabe en cualquier GPU consumer, incluida una GTX 1050 o una iGPU; tambien en Raspberry Pi y entornos embebidos.
- Opciones de despliegue: el autor proporciona un script `chat.py` con `huggingface_hub` y dependencias propias; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; al ser un modelo de 4 capas y contexto de 205 tokens, la latencia en CPU es muy baja, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| SLLM 0.8 Mini (Veirded) | 2,5M | 205 tokens | MIT | Hugging Face |
| SLLM 0.8 Small (Veirded) | ~5M | No disponible | No disponible | Hugging Face |
| TinyStories-1M (Microsoft, referencia) | ~1M | No disponible | MIT | Hugging Face |
| GPT-2 small (OpenAI, referencia) | 124M | 1.024 tokens | MIT | Hugging Face |

No se dispone de datos de rendimiento comparables entre estos modelos en la informacion proporcionada; la comparativa se limita a parametros, contexto y licencia.

## Limitaciones y advertencias

- Conocimiento y aritmetica muy limitados; el propio autor advierte que las respuestas pueden ser incorrectas, repetitivas o incoherentes.
- Riesgo elevado de alucinacion, especialmente en medicina, ciencia y sentido comun (0% en razonamiento de sentido comun).
- Contexto de solo 205 tokens, insuficiente para conversaciones multi-turno o documentos.
- Solo ingles; sin capacidades multilingues.
- Sin herramientas integradas de navegacion ni tool calling; el historial de conversacion depende de la aplicacion de inferencia.
- Benchmark interno (SLLM-Bench-002) de solo 100 preguntas y correccion manual, por lo que sus cifras no son directamente comparables con benchmarks estandar.
- Licencia MIT permite uso comercial, pero el modelo no es apto para produccion real en tareas de usuario final.
- No se documentan sesgos especificos ni evaluaciones de seguridad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Veirded/SLLM-0.8-Mini
- Modelo hermano SLLM 0.8 Small: https://huggingface.co/Veirded/SLLM-0.8-Small
- Perfil del autor: https://huggingface.co/Veirded
- Python 3.13 (requisito del autor): https://www.python.org/downloads/
