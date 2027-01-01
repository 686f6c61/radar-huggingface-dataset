# srevilla55/nemotron-3.5-bolt-e4b-educode-lora

## Resumen

EduCode-IA es un adaptador LoRA sobre el modelo base NVIDIA Nemotron 3.5 Bolt E4B, publicado por el usuario srevilla55. Su objetivo es convertir al modelo base en un tutor más preciso para un curso de Java de primer año impartido en español, concretamente la asignatura Programación I de la Universidad Politécnica de Madrid, donde el adaptador está en producción desde el 31 de diciembre de 2026. El desarrollo forma parte de un trabajo de fin de grado.

El adaptador se entrenó mediante LoRA de rango 16 y posterior optimización directa de preferencias (DPO) sobre pares de respuestas buenas y malas, utilizando únicamente datos sintéticos generados por modelos (Gemma 4 31B y el propio modelo base) y evaluados por Claude Sonnet 5.6. No se emplearon conversaciones reales de estudiantes y el conjunto de datos de entrenamiento no es público.

La relevancia del proyecto reside en su enfoque acotado y verificable: mejoras medidas sobre un dominio cerrado (tutoría de Java en español) con un adaptador de apenas 70 MB en GGUF de 16 bits, desplegable con llama.cpp sobre el GGUF cuantizado en 4 bits del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer; el adaptador hereda la arquitectura del modelo base NVIDIA-Nemotron-3.5-Bolt-E4B-BF16 |
| Parametros totales | No disponible para el adaptador (rango 16); el modelo base es del tamano E4B segun su denominacion |
| Parametros activos | No disponible |
| Longitud de contexto | Hasta 16.384 tokens en la configuracion de servicio documentada (heredada del modelo base) |
| Tipos de cuantizacion | Adaptador en 16 bits (GGUF, 70 MB) y 32 bits (safetensors para PEFT, 140 MB); el modelo base se sirve en Q4_K_M |
| Idiomas soportados | Espanol (es) e ingles (en) |
| Licencia | openmdw-1.1 |
| Formato de pesos | `adapter.gguf` (llama.cpp, 16 bits) y `adapter_model.safetensors` + `adapter_config.json` (PEFT, 32 bits) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 entrenado durante dos epocas sobre 1.588 respuestas con puntuacion maxima (26 escritas por Gemma 4 31B y el resto por el propio modelo base) junto con su razonamiento. Las preguntas fueron inventadas por Gemma 4 31B actuando como estudiante, y cada prompt se construyo como lo hace el tutor real: incluyendo fragmentos de los apuntes del curso y, cuando habia codigo, la salida del compilador de Java. Claude Sonnet 5.6 puntuo las respuestas de 0 a 8.

Tras la fase LoRA se aplico optimizacion directa de preferencias (DPO) con 708 pares de respuesta buena y mala a la misma pregunta, con beta 0,1. La version publicada corresponde al paso 30 de 89. El adaptador se entreno sobre la revision `45cdd367821cb229f1484dfa665954f738f710dc` del modelo base y se sirve sobre el GGUF de 4 bits de NVIDIA en la revision `f42033d1f1cbbb6c01610ee05d33644e7a611f49`. El razonamiento del modelo debe permanecer activado, ya que el adaptador solo se entreno y evaluo con el activo; las etiquetas think se devuelven en el campo `reasoning_content` y consumen `max_tokens`.

## Capacidades

- Generacion de texto en espanol e ingles orientada a tutoria academica de programacion en Java.
- Razonamiento explicito mediante etiquetas think, separado de la respuesta final en `reasoning_content`.
- Respuestas con pistas antes que soluciones completas, segun las reglas del tutor.
- Uso de fragmentos de apuntes del curso y salida del compilador de Java como contexto en el prompt.
- Compatibilidad con llama.cpp mediante adaptador GGUF y con PEFT mediante safetensors.
- Compatibilidad con el formato de chat OpenAI (`/v1/chat/completions`) en el servidor de llama.cpp con `--jinja`.
- Capacidad multilingue limitada a espanol e ingles.
- No se documentan capacidades de vision, audio, tool calling ni uso como agente multi-paso.

## Casos de uso

- **Tutoria de practicas de Java de primer curso:** el modelo responde a dudas sobre bucles, condiciones y errores de compilacion dando pistas en lugar de la solucion, gracias al adaptador y al contexto de apuntes en el prompt. Es adecuado porque el entrenamiento replico exactamente ese flujo de prompt.
- **Integracion en un asistente de la asignatura:** desplegado con llama.cpp como servidor compatible con OpenAI, puede atender la asignatura Programacion I de la UPM con un unico adaptador y unos 6 GiB de VRAM para ocho conversaciones simultaneas de 16.384 tokens.
- **Depuracion asistida con salida del compilador:** al incorporar el mensaje de error de `javac` en el prompt, el adaptador aprovecha esa senal para localizar el fallo y explicar la causa sin entregar codigo corregido.
- **Generacion de material docente en espanol:** redaccion de pistas y explicaciones para ejercicios nuevos usando los apuntes del curso como fuente de contexto, aprovechando el rendimiento medido en preguntas sobre los apuntes (de 6,03 a 6,39 sobre 8).
- **Evaluacion comparativa de respuestas de tutores:** el pipeline de evaluacion con puntuacion de 0 a 8 y deteccion de errores criticos puede reutilizarse para comparar variantes del adaptador o el modelo base frente a soluciones hosted como gpt-oss-120b.
- **Despliegue en portatil sin GPU:** el adaptador funciona en llama.cpp sobre CPU (3 a 5 tokens por segundo en tres nucleos), adecuado para pruebas offline o aulas con portatiles sin tarjeta grafica, con la caveat de latencia de minutos por respuesta.
- **Adaptacion a otros dominios academicos por transferencia:** el procedimiento documentado (preguntas sinteticas, evaluacion por juez, LoRA + DPO con pares de preferencia) sirve como plantilla para crear tutores de otras asignaturas con un coste bajo en peso de adaptador.

## Benchmarks y rendimiento

Evaluacion documentada por el autor. Cada pregunta se respondio tres veces dentro del tutor completo y se puntuo de 0 a 8 (correccion, adecuacion al curso, pistas antes de soluciones y claridad). Un error critico es una afirmacion falsa sobre Java, una solucion completa no solicitada, una respuesta fuera del curso o una respuesta en el idioma equivocado.

| Conjunto de preguntas | Modelo base | Con adaptador | Diferencia, intervalo 95% | Errores criticos (base / adaptador) | gpt-oss-120b |
|---|---|---|---|---|---|
| 60 en espanol, escritas para el proyecto | 6,87 | 7,06 | +0,19 [+0,06, +0,32] | 23 y 13 de 180 | 5,79 |
| 139 sinteticas, 27 en ingles | 6,23 | 6,57 | +0,34 [+0,22, +0,46] | 97 y 63 de 417 | 5,48 |
| 39 sinteticas, sobre los apuntes | 6,03 | 6,39 | +0,37 [+0,12, +0,61] | 31 y 29 de 117 | 5,27 |
| 22 en ingles, escritas para el proyecto | 6,91 | 7,24 | +0,33 [+0,05, +0,62] | 15 y 8 de 66 | 5,97 |

Advertencias del propio autor: todas las puntuaciones de la tabla provienen de un unico juez, el mismo que eligio las respuestas de entrenamiento. Un segundo juez, `gpt-6.2-sol` de OpenAI, fue mas estricto: en las 60 preguntas en espanol conto 34 errores criticos en el modelo base y 26 en el adaptador, con una ganancia de +0,14 [0,00, +0,28] que no se puede distinguir de cero; en las 139 preguntas sinteticas la ganancia es clara (+0,31 [+0,12, +0,50]) pero se concentra en preguntas que piden un fragmento del curso. Ninguna puntuacion ha sido revisada por personas. No hay datos de MMLU, HumanEval ni GSM8K en la informacion disponible.

## Requisitos de hardware

- El adaptador por si solo ocupa 70 MB en GGUF de 16 bits y 140 MB en safetensors de 32 bits; la mayor parte del consumo lo determina el modelo base.
- El autor documenta 5.956 MiB de VRAM como maximo con ocho conversaciones simultaneas de 16.384 tokens, usando el GGUF Q4_K_M del modelo base con el adaptador y `per_layer_token_embd` en CPU.
- Despliegue con GPU: el ejemplo oficial usa la imagen `ghcr.io/ggml-org/llama.cpp:server-cuda-b12921` con `--n-gpu-layers 99` y flash attention activado.
- Despliegue en CPU: sin `--gpus all` y con la imagen `server-b12921`; en tres nucleos de portatil el rendimiento medido es de 3 a 5 tokens por segundo.
- El adaptador degrada la generacion aproximadamente un 24 % respecto al modelo base sin adaptador.
- Opciones de despliegue: llama.cpp (servidor uy `--lora`, con `--parallel 1 --ctx-size 16384 --jinja --reasoning on`) y PEFT sobre el modelo base en BF16. No se documentan configuraciones para vLLM, TGI ni Ollama.
- GPU concretas recomendadas: no disponible. Por el consumo de VRAM documentado, cualquier GPU con al menos 6 GiB disponibles en la configuracion descrita seria suficiente para el banco de pruebas, aunque el autor no indica modelos de GPU.

## Comparativa con modelos similares

| Modelo | Paametros | Contexto | Resultado en tutor (0-8, 60 preguntas es) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nemotron 3.5 Bolt E4B + este LoRA | Base E4B (no disponible en detalle) + LoRA rango 16 (70 MB GGUF) | 16.384 tokens en servicio | 7,06 | openmdw-1.1 | Open source en Hugging Face, requiere el GGUF Q4_K_M de NVIDIA |
| Nemotron 3.5 Bolt E4B (base) | E4B | no disponible | 6,87 | openmdw-1.1 (heredada) | Open source en Hugging Face |
| gpt-oss-120b (servicio hosted) | 120B | no disponible | 5,79 | no disponible | Hosted, con razonamiento en esfuerzo bajo y prompt ajustado para responder en espanol |

No se dispone de comparacion con otros tutores especificos de Java ni con adaptadores equivalentes en la informacion proporcionada.

## Limitaciones y advertencias

- Los numeros de mejoria provienen de un unico juez que tambien selecciono los datos de entrenamiento; el segundo juez no confirma la mejoria en las 60 preguntas en espanol y ninguna puntuacion ha sido validada por humanos.
- Todas las preguntas de evaluacion fueron inventadas por modelos y siguen las reglas del tutor; no hay datos con estudiantes reales.
- El adaptador solo se entreno y evaluo con el razonamiento activado (etiquetas think); desactivarlo puede degradar el comportamiento de forma no medida.
- El entrenamiento no utilizo conversaciones reales y el dataset no es publico porque contiene extractos de material del curso; no se puede auditar su composicion.
- El conjunto de validacion sintetico muestra que la ganancia se concentra en preguntas que piden un fragmento del curso, segun el segundo juez.
- El rendimiento en CPU es bajo (3 a 5 tokens por segundo en tres nucleos), impracticable para atencion interactiva en produccion sin GPU.
- El adaptador anade un 24 % de latencia frente al modelo base.
- Los datos de 60 preguntas y 180 respuestas son muestras pequenas; los intervalos de confianza de algunas comparaciones son amplios.
- No hay informacion sobre sesgos; dado que el modelo base es de NVIDIA, se recomienda revisar la licencia openmdw-1.1 y los terminos del modelo base antes de uso comercial, ya que no se detallan restricciones especificas del adaptador.
- El repositorio no presenta descargas ni likes y fue creado el 1 de enero de 2027; no hay evidencia de uso comunitario.
- Riesgo de alucinacion: aunque el adaptador reduce los errores criticos (de 23 a 13 de 180 en el conjunto en espanol), persiste un numero no despreciable de ellos.
- No hay soporte documentado de tool calling, agentes ni vision; limitarse a generacion de texto.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/srevilla55/nemotron-3.5-bolt-e4b-educode-lora
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16
- Modelo base cuantizado en 4 bits (GGUF): https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-4GB
- Repositorio de llama.cpp: https://github.com/ggml-org/llama.cpp
- No se han encontrado papers, blogs ni demos adicionales en la informacion proporcionada.
