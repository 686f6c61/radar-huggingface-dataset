# PeterPetir/Qwen4-35B-A3B-DeepSeek-Distill-DPO-LoRA

## Resumen
Qwen4-35B-A3B-DeepSeek-Distill-DPO-LoRA es un adaptador LoRA de 4,1 MB publicado por PeterPetir sobre el modelo base Qwen/Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) de unos 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token. El adaptador se ha entrenado mediante destilacion de conocimiento basada en respuesta a partir de 1.408 filas doradas generadas con deepseek-v4.1-flash, combinada con QLoRA de 4 bits y optimizacion de preferencias directa (DPO).

El objetivo del proyecto es ajustar el comportamiento de razonamiento del modelo base en dos direcciones: reducir la verbosidad y las fugas de formato en la salida (etiquetas think, LaTeX, bucles) y acelerar la finalizacion de las respuestas sin degradar la precision. Segun el autor, el adaptador mantiene un 10/10 de aciertos en una bateria de 10 preguntas mientras reduce el total de tokens generados un 38,5 % y el tiempo de respuesta en un factor de 1,6.

Es relevante ahora porque demuestra un flujo de ajuste completo y reproducible (destilacion, QLoRA seguro para MoE y DPO) ejecutable en una A100 de 40 GB, con el notebook y los scripts de evaluacion publicados en GitHub. El adaptador conserva la licencia Apache 2.0 del modelo base y se distribuye tambien como GGUF Q4_K_M independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE); adaptador LoRA sobre el modelo base |
| Parametros totales | ~35.000 millones en el modelo base; adaptador LoRA de 4,1 MB |
| Parametros activos | ~3.000 millones por token (modelo base) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | QLoRA 4 bits NF4 con doble cuantizacion para entrenamiento; GGUF Q4_K_M disponible en el repositorio derivado |
| Idiomas soportados | indonesio (id) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); GGUF Q4_K_M en el repositorio derivado |

## Arquitectura y entrenamiento
El adaptador se aplica sobre Qwen/Qwen4-35B-A3B, un modelo MoE de aproximadamente 35.000 millones de parametros totales y unos 3.000 millones activos por token. El ajuste se realizo con QLoRA de 4 bits en formato NF4 con doble cuantizacion, disenado para ser seguro con la estructura MoE del modelo base. El entrenamiento se ejecuto en una Google Colab con NVIDIA A100 de 40 GB.

El procedimiento combina dos fases: por un lado, destilacion de conocimiento basada en respuesta sobre 1.408 filas doradas producidas por deepseek-v4.1-flash; por otro, optimizacion de preferencias directa (DPO) para ajustar las preferencias de salida hacia respuestas mas concisas y con un formato consistente. El autor indica que no se aplico ningun tipo de ablacion ni eliminacion de censura (sin NKC), por lo que el adaptador parte del modelo estandar y no de una variante uncensored o abliterated. El resultado declarado es la eliminacion de fugas de etiquetas think, fragmentos LaTeX y bucles, con una estructura estable de "Langkah -> Jawaban" (paso -> respuesta) en el idioma de los datos, y un 0 % de degradacion de aciertos frente al modelo base.

## Capacidades
- Generacion de texto y razonamiento paso a paso con un formato de salida mas controlado que el modelo base.
- Reduccion de verbosidad: 696 tokens totales frente a 1.131 del modelo base en la bateria de 10 preguntas.
- Eliminacion de fugas de formato: el autor reporta 0 fugas de etiquetas think, LaTeX o bucles.
- Soporte multilingue limitado a indonesio e ingles, segun los metadatos de la model card.
- Compatible con el flujo estandar de transformers y PEFT: carga con AutoModelForImageTextToText y PeftModel, con cuantizacion en 4 bits mediante BitsAndBytesConfig.
- No se documenta soporte de tool calling, function calling, modo agente, vision, audio ni modo thinking explicito.
- No se documenta interaccion con xgrammar u otras librerias de decodificacion restringida mas alla de la instalacion sugerida en el ejemplo de uso.

## Casos de uso
- Depuracion de modelos de razonamiento: el adaptador sirve como caso de estudio reproducible para probar si el DPO reduce fugas de formato (etiquetas think, LaTeX, bucles) sin perder exactitud, comparando el modelo base con y sin el adaptador sobre la misma bateria de preguntas.
- Despliegue en entornos con presupuesto de tokens: al reducir el total de tokens de respuesta un 38,5 % en la evaluacion del autor, el adaptador es adecuado para aplicaciones donde el coste por token generado o la latencia importan, como asistentes conversacionales de bajo trafico.
- Servicios en indonesio e ingles: el perfil de idiomas (id, en) lo hace util para aplicaciones de atencion al cliente o generacion de contenido dirigidas a estos mercados.
- Evaluacion de tecnica de ajuste para MoE: el repositorio GitHub del autor incluye el notebook de entrenamiento y los scripts de evaluacion, por lo que puede reutilizarse para validar QLoRA seguro para MoE y DPO en modelos de la misma familia.
- Despliegue cuantizado con llama.cpp u Ollama: el autor publica una version GGUF Q4_K_M de 33,59 GiB, adecuada para inferencia local en equipos con suficiente VRAM o RAM.
- Generacion de respuestas con formato predecible: la estructura consistente (paso -> respuesta) que reporta el autor puede aprovecharse en pipelines que parsean la salida del modelo para extraer la respuesta final tras la justificacion.
- Prototipado en Colab con GPU de 24 GB: el ejemplo de carga usa L4 de 24 GB o A100 y un adaptador de solo 4,1 MB, lo que permite experimentar con el modelo sin descargar pesos adicionales del adaptador.

## Benchmarks y rendimiento
El autor publica una comparativa head-to-head sobre 10 preguntas identicas (3 de ellas holdout), medida en NVIDIA A100-SXM4-40GB con Bfloat16, cuantizacion 4 bits NF4, max_new_tokens=180 y do_sample=False.

| Metrica | Modelo base Qwen4-35B-A3B | Modelo con adaptador | Cambio |
|---|---:|---:|---|
| Aciertos (10 preguntas, 3 holdout) | 10 / 10 | 10 / 10 | 0 % de degradacion |
| Tokens totales generados | 1.131 (2 preguntas truncadas a 180 tokens) | 696 (10/10 completadas) | -38,5 % |
| Tiempo en preguntas 2-10 (sin arranque en frio de la pregunta 1) | 333,1 s | 206,9 s | 1,6 x mas rapido |
| Fugas de etiquetas think / LaTeX / bucles | Frecuentes (respuestas verbosas con emojis) | 0 | Eliminadas |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: el autor indica que se necesita una GPU con al menos 24 GB de VRAM para inferencia en 4 bits del modelo base mas el adaptador.
- GPU recomendadas: Google Colab L4 (24 GB), RTX 3090 y RTX 4090 (24 GB), A100 (40 GB). El entrenamiento se realizo en una A100 de 40 GB.
- Cabe en GPU consumer: si, en tarjetas de 24 GB como RTX 3090 y RTX 4090 siempre que se use cuantizacion de 4 bits.
- Opciones de despliegue: transformers con PEFT y BitsAndBytesConfig (ejemplo oficial), y la version GGUF Q4_K_M de 33,59 GiB para llama.cpp u Ollama. El ejemplo instala transformers>=5.26.0, huggingface-hub>=1.32.0,<2.0, accelerate, peft, bitsandbytes y xgrammar.
- Latencia y throughput: el autor reporta 206,9 s para 9 preguntas (preguntas 2 a 10) con max_new_tokens=180 en A100-40GB con el adaptador, frente a 333,1 s con el modelo base.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (modelo base) | ~35B totales, ~3B activos | No disponible | 10/10 en la bateria del autor; 1.131 tokens y 333,1 s en 9 preguntas | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B + DeepSeek-Distill-DPO-LoRA (este modelo) | ~35B totales, ~3B activos + adaptador de 4,1 MB | No disponible | 10/10 en la bateria del autor; 696 tokens y 206,9 s en 9 preguntas | Apache 2.0 | Hugging Face (adaptador en safetensors y GGUF Q4_K_M) |
| Otros modelos comparables de la misma categoria | No disponible | No disponible | No disponible | No disponible | No disponible |

El unico comparable documentado en la informacion disponible es el modelo base Qwen/Qwen4-35B-A3B. No se proporcionan datos sobre otras alternativas de tamano o tarea equivalentes.

## Limitaciones y advertencias
- Sesgos conocidos: no se han documentado sesgos especificos en la model card; al derivar del modelo base estandar, hereda los sesgos de este.
- Riesgo de alucinacion: el adaptador no introduce mecanismos de verificacion factual; el DPO optimiza formato y concision, no veracidad.
- La evaluacion del autor se limita a 10 preguntas, 3 de ellas holdout, en indonesio e ingles, con max_new_tokens=180 y decodificacion determinista (do_sample=False). No hay datos sobre tareas largas, codigo, matematicas ni contextos extendidos.
- Cobertura de idiomas: solo indonesio e ingles; el comportamiento en castellano u otros idiomas no esta documentado.
- Licencia: Apache 2.0, permisiva para uso comercial, con las obligaciones habituales de atribucion y aviso de licencia; el adaptador hereda las condiciones del modelo base.
- Dependencias de version: el ejemplo de uso exige transformers>=5.26.0 y huggingface-hub>=1.32.0,<2.0, ademas de peft, bitsandbytes y accelerate; versiones anteriores pueden no cargar el adaptador.
- Requiere GPU de al menos 24 GB para inferencia en 4 bits, lo que puede ser una barrera para equipos consumer de gama baja.
- El tamano del repositorio aparece como 0,0 GB en Hugging Face, coherente con un adaptador LoRA de 4,1 MB; no contiene los pesos base.
- El modelo no es una variante uncensored ni abliterated; puede rechazar peticiones como lo haga el modelo base.

## Enlaces
- Repositorio del adaptador en Hugging Face: https://huggingface.co/PeterPetir/Qwen4-35B-A3B-DeepSeek-Distill-DPO-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo GGUF Q4_K_M independiente: https://huggingface.co/PeterPetir/Qwen4-35B-A3B-DeepSeek-v4.1-Flash-DPO-Q4KM-GGUF
- Repositorio GitHub con notebook y scripts de benchmark: https://github.com/peterpetir123/qwen4-35b-a3b-deepseek-distill-dpo
- Portfolio del autor: https://peterpetir123.github.io
