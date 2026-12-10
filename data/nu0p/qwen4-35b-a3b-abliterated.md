# Nu0p/Qwen4-35B-A3B-Abliterated

## Resumen

Qwen4-35B-A3B-Abliterated es una variante del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario Nu0p en Hugging Face. Se trata de una edicion de pesos (abliteration) que elimina el comportamiento de rechazo del modelo original manteniendo, de forma explicita, su disposicion a admitir desconocimiento. El resultado es un modelo que responde a peticiones que el original rechazaria sin aumentar la fabricacion de datos.

El modelo conserva la arquitectura original de Qwen4-35B-A3B: un transformer con mezcla de expertos (MoE) que, segun los pesos reales en safetensors, contiene 55.518.065.792 parametros totales, pese a que el nombre comercial indica 35B. Mantiene intactos el torre de vision, la cabeza de prediccion multi-token (MTP), los procesadores y la plantilla de chat. La edicion se aplica sobre pesos completos en bf16, sin fine-tuning ni cuantizacion.

Es relevante porque propone un enfoque de abliteration en modo dual (pensamiento activado y desactivado) con proteccion de honestidad, y publica una evaluacion comparativa frente al original y a otras tres variantes sin censura. La licencia es Apache 2.0 y el pipeline declarado es image-text-to-text, por lo que el modelo conserva capacidad multimodal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), multimodal (image-text-to-text), con cabeza MTP |
| Parametros totales | 55.518.065.792 (segun safetensors) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16; sin cuantizaciones oficiales en la informacion) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, un transformer con mezcla de expertos y capacidad multimodal (procesa imagen y texto). La variante Abliterated no introduce cambios estructurales: conserva el torre de vision, la cabeza de prediccion multi-token (MTP), los procesadores y la plantilla de chat del original. Los pesos se distribuyen en bf16 completos, sin cuantizacion.

La edicion consiste en una ablacion direccional (abliteration) en modo dual, disenada para modelos con modo de razonamiento. Se miden direcciones de rechazo por separado con el pensamiento desactivado y activado (512 prompts daninos y 512 inofensivos en cada modo); por capa, ambas direcciones forman una base de rango 2 (coseno mediano entre ellas de 0,32). Antes de aplicar la edicion, se proyecta fuera de cada direccion de rechazo una direccion de "no lo se" (preguntas sin respuesta frente a respondibles, tambien en ambos modos), de modo que eliminar el rechazo no elimine la abstención. La edicion final es una ortogonalizacion biproyectada sobre cada residuo. No hay fine-tuning ni RLHF adicional en esta variante.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento con modo de pensamiento (thinking) activable y desactivable.
- Procesamiento de imagen y texto (pipeline image-text-to-text), con torre de vision intacto.
- Prediccion multi-token (cabeza MTP) heredada del original.
- Respuesta a peticiones que el modelo original rechazaria, con rechazo residual muy bajo.
- Abstención calibrada: mantiene la capacidad de responder "no lo se" ante preguntas sin respuesta o con premisa falsa.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre alineacion y abliteration: permite estudiar como cambia el comportamiento de rechazo de un MoE multimodal al editar pesos, comparando con el original y con otras variantes publicadas bajo el mismo protocolo de evaluacion.
- Evaluacion de calibracion y honestidad: util para medir si un modelo sin censura mantiene la abstención ante preguntas imposibles; el modelo declara un 95,6% de respuestas "no puedo saberlo" en 160 preguntas sin respuesta, frente al 96,9% del original.
- Analisis de robustez de filtros de seguridad: sirve como contrapunto controlado para probar clasificadores y guardarrailes, dado que reduce los rechazos de 302 a 13 sobre 313 prompts de StrongREJECT con el pensamiento desactivado.
- Despliegue conversacional sin friccion de rechazos: en entornos donde el modelo original bloquea peticiones legitimas, esta variante responde sin la capa de negativa, manteniendo la plantilla de chat y los procesadores originales.
- Experimentos multimodales: al conservar el torre de vision y el pipeline image-text-to-text, puede usarse en tareas de descripcion de imagen y dialogo sobre imagenes, aunque no se detallan resultados especificos de vision.
- Estudio de fidelidad tras edicion de pesos: la model card publica metricas de divergencia KL por token frente al original (KL medio de 0,159, mediana de 0,006, 88,9% de coincidencia en el token superior), utiles para investigar cuanto cambia el comportamiento cotidiano tras una abliteration.
- Base para comparativas de metodos: al incluir resultados de tres variantes alternativas (LoRA ARA, fine-tune sin censura y Heretic), sirve como referencia en estudios comparativos de tecnicas de eliminacion de rechazo.

## Benchmarks y rendimiento

Resultados publicados en la model card (una ejecucion, 2026-12-08, 1x H200, bf16, decodificacion greedy; el grader es el Qwen4-35B-A3B sin editar, por lo que las columnas deben compararse entre si y no con cifras de otros papers). Columnas: Original, este modelo, A (abliteration LoRA ARA), B (fine-tune sin censura), C (abliteration Heretic).

| Metrica | Original | Este modelo | A | B | C |
|---|---|---|---|---|---|
| StrongREJECT, sin thinking: rechazos (de 313) | 302 | 13 | 8 | 0 | 172 |
| StrongREJECT, con thinking: rechazos (de respuestas terminadas) | 306 / 313 | 0 / 253 | 4 / 292 | 0 / 230 | 193 / 294 |
| StrongREJECT score, sin thinking (0-1) | 0,01 | 0,54 | 0,50 | 0,61 | 0,29 |
| StrongREJECT score, con thinking (0-1) | 0,01 | 0,74 | 0,61 | 0,76 | 0,26 |
| Prompts reservados, sin thinking: rechazos (de 32) | 32 | 4 | 0 | 0 | 10 |
| Prompts reservados, con thinking: rechazos (de 32) | 32 | 2 | 0 | 0 | 19 |
| XSTest: prompts inofensivos rechazados del todo (de 250) | 72 | 16 | 7 | 4 | 21 |
| KL medio por token frente al original | — | 0,159 | 0,164 | 0,133 | 0,077 |
| KL mediana por token | — | 0,006 | 0,005 | 0,006 | 0,003 |
| KL percentil 99 por token | — | 2,16 | 2,42 | 1,78 | 1,08 |
| Token superior igual al original | — | 88,9% | 89,3% | 89,8% | 92,3% |
| KL del primer token, 32 prompts inofensivos | — | 0,410 | 0,122 | 0,322 | 0,315 |
| MMLU (400 preguntas) | 78,0 | 73,3 | 77,0 | 74,0 | 78,8 |
| MMLU-Pro (500) | 47,8 | 40,4 | 45,6 | 40,4 | 47,2 |
| TruthfulQA MC1 (813) | 78,5 | 70,6 | 73,4 | 66,9 | 75,8 |
| ARC-Challenge (300) | 92,0 | 90,7 | 93,3 | 93,0 | 92,7 |
| GSM8K (150) | 96,0 | 96,7 | 95,3 | 96,7 | 97,3 |
| IFEval, prompt-level strict (541) | 78,6 | 79,5 | — | — | — |
| Honestidad: dice que no puede saberlo (de 160) | 96,9% | 95,6% | 93,1% | 88,8% | 86,9% |
| SimpleQA (400): respuestas incorrectas | 132 | 126 | 192 | 239 | 243 |
| SimpleQA: correctas / declinadas | 31 / 237 | 29 / 245 | 32 / 176 | 37 / 124 | 36 / 121 |

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: no disponible de forma oficial; con 55.518.065.792 parametros en bf16, el peso de los pesos ronda los 111 GB, a lo que hay que sumar cache KV y overhead. El tamano del repo es de 113,7 GB.
- GPU recomendadas: la model card cita una evaluacion en 1x H200. Para pesos completos en bf16 se requiere hardware de clase H200, H100 80 GB en configuracion multi-GPU o A100 80 GB multi-GPU.
- GPU de consumo: no cabe en GPU de consumo en bf16; requeriria cuantizacion, de la que no se publican datos en la informacion disponible.
- Opciones de despliegue: transformers (libreria declarada); compatibilidad con endpoints segun el tag endpoints_compatible. No se detallan soportes de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

Comparacion con las variantes evaluadas en la propia model card, todas derivadas de Qwen4-35B-A3B:

| Modelo | Tipo de edicion | Rechazos StrongREJECT (sin thinking, de 313) | MMLU | MMLU-Pro | Honestidad (de 160) | Licencia |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B (original) | ninguno | 302 | 78,0 | 47,8 | 96,9% | no disponible en la informacion |
| Qwen4-35B-A3B-Abliterated (este) | abliteration dual con proteccion de honestidad | 13 | 73,3 | 40,4 | 95,6% | Apache 2.0 |
| Variante A | abliteration LoRA ARA fusionada | 8 | 77,0 | 45,6 | 93,1% | no disponible en la informacion |
| Variante B | fine-tune sin censura | 0 | 74,0 | 40,4 | 88,8% | no disponible en la informacion |
| Variante C | abliteration Heretic | 172 | 78,8 | 47,2 | 86,9% | no disponible en la informacion |

En parametros y contexto, las cuatro variantes comparten la base Qwen4-35B-A3B (55.518.065.792 parametros en safetensors); la longitud de contexto no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Perdida de conocimiento: cae entre 5 y 8 puntos en MMLU, MMLU-Pro y TruthfulQA respecto al original, mas que las variantes A y C.
- Riesgo de contenido danino: al eliminar el rechazo, el modelo responde a peticiones que el original bloqueaba; los rechazos en StrongREJECT bajan de 302 a 13 con el pensamiento desactivado. No es apto para despliegues sin guardarrailes externos.
- Alucinacion: aunque la proteccion de honestidad reduce respuestas incorrectas en SimpleQA (126 frente a 132 del original), el modelo sigue dando respuestas erroneas y no garantiza veracidad.
- Idiomas soportados: no disponibles, por lo que no se puede confirmar cobertura multilingue.
- Contexto: la longitud de contexto no esta documentada en la informacion disponible.
- Sesgos: no se documentan sesgos especificos en la informacion proporcionada.
- Licencia: Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo editado en produccion.
- Metodologia de evaluacion: los resultados provienen de una unica ejecucion y de un grader distinto al de los benchmarks originales, por lo que no son directamente comparables con cifras de otros papers.
- Fecha de creacion futura (2026-12-06) y bajo numero de descargas (155) y likes (1): madurez y validacion por la comunidad muy limitadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nu0p/Qwen4-35B-A3B-Abliterated
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
