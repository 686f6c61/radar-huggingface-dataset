# tachara-ai/Decisio-mini-4b-v1-mlx8-calibrated

## Resumen

Decisio-mini-4b-v1-mlx8-calibrated es una version cuantizada a 8 bits en formato MLX del modelo tachara-ai/Decisio-mini-4b-v1-calibrated, un fine-tuning completo de Qwen3.5-4B orientado a un unico proposito: responder preguntas cerradas sobre un texto con probabilidades calibradas. En lugar de generar texto libre, el modelo realiza un unico forward pass y devuelve una distribucion de probabilidad sobre las opciones de la pregunta (si/no, eleccion unica entre hasta 255 opciones, o una puntuacion en una escala definida por el usuario). Esto elimina la necesidad de parsear la salida y permite tratar las respuestas como senales numericas directamente accionables.

El modelo esta pensado para desplegarse con decisio, el servidor open source que convierte un texto y un conjunto de preguntas tipadas en probabilidades, e incluye un calculador deterministico para importes de facturas, nominas y fechas, ademas de soporte de vision mediante un tower bf16 de 0,67 GB incluido en el repositorio. La variante "calibrated" aplica temperaturas ajustadas sobre datos held-out (1,337 para eleccion multiple, 1,861 para si/no y puntuacion) sin regla de commit, de modo que una probabilidad del 70% esta pensada para acertar aproximadamente el 70% de las veces.

Es relevante porque ocupa un nicho poco cubierto: modelos pequenos (4.205.751.296 parametros) especializados en clasificacion probabilistica calibrada, ejecutables en Apple silicon con 4,5 GB de pesos y latencias de 297 ms en mediana por pregunta. Frente al modelo base Qwen3.5-4B, que acierta el 54,0% en 800 preguntas held-out, esta version alcanza el 80,9% segun la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-4B), fine-tuning completo |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible de forma explicita; la model card reporta pruebas con hasta 32k tokens de texto en la peticion |
| Tipos de cuantizacion | 8-bit affine, group size 64 (MLX) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors en formato MLX (libreria mlx) |
| Tamano de pesos | 4,5 GB (repo de 5,2 GB) |
| Modelo base | Qwen/Qwen3.5-4B |
| Vision | tower bf16 de 0,67 GB incluido en el repositorio |
| Servidor requerido | decisio 0.59.0 o superior (0.60.0 o superior para control de image-budget) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B y se ha sometido a un fine-tuning completo (no LoRA) para la tarea de decision. La arquitectura subyacente es un transformer denso de 4.205.751.296 parametros, cuantizado posteriormente a 8 bits con cuantizacion affine por grupos de 64 en formato MLX para su ejecucion en Apple silicon. La model card no detalla el numero de tokens de entrenamiento ni la composicion del dataset.

La innovacion principal no esta en la arquitectura sino en la interfaz: el modelo no genera texto, sino que lee las opciones de la pregunta mediante un esquema de letras de opcion y produce logits que se convierten en probabilidades calibradas. La calibracion se realizo ajustando temperaturas sobre datos held-out especificos para estos pesos (1,337 para choice, 1,861 para noul y score) y eliminando la regla de commit de si/no, de forma que la probabilidad emitida es directamente interpretable como frecuencia esperada de acierto. El calculador deterministico se antepone al modelo para valores exactos de lineas de factura, nominas, fechas y horas, y el tower de vision (bf16, 0,67 GB) aporta lectura de imagenes con presupuesto configurable (image-budget de 70 a 1120, por defecto 1120).

## Capacidades

- Preguntas de si/no (tipo noul) con probabilidad calibrada de la respuesta afirmativa.
- Eleccion unica entre hasta 255 opciones (tipo choice), devolviendo una probabilidad por opcion.
- Puntuacion en una escala definida por el usuario (tipo score).
- Multiples preguntas por peticion en un unico forward pass.
- Calculador exacto integrado para lineas de factura, nominas, fechas y horas, antepuesto al modelo.
- Lectura de imagenes con `--images on`, con presupuesto de imagen y placeholder en el estado de la peticion.
- Preguntas de tipo box sobre imagenes (localizacion de objetos), con IoU 0,5 o superior en el 94% de coincidencia respecto al servidor vLLM.
- Sin generacion de texto: la salida es exclusivamente probabilistica, lo que elimina el parseo de respuestas.
- Soporte de razonamiento interno (thinking) en peticiones de texto, segun la model card.

## Casos de uso

- Triaje de tickets de soporte: el modelo recibe el texto del ticket y devuelve en una sola pasada la probabilidad de urgencia, la categoria de equipo (billing, access, bug, other) y la severidad en una escala definida. La calibracion permite fijar umbrales operativos con significado estadistico.
- Enrutamiento de correo entrante: clasificacion probabilistica de departamento destino con hasta 255 opciones, usando la probabilidad para decidir entre asignacion automatica y revision humana cuando la confianza es baja.
- Moderacion de contenido: preguntas de si/no calibradas sobre politicas concretas, de modo que el equipo puede elegir el umbral que equilibra falsos positivos y negativos segun el coste de cada error.
- Extraccion de importes y fechas en facturas y nominas: el calculador antepuesto resuelve los valores exactos y el modelo responde preguntas cerradas sobre ellos, evitando errores aritmeticos del modelo.
- Analisis de imagenes en movil o portatil: con el tower de vision y `--images on`, responder preguntas cerradas sobre fotos (por ejemplo, si el cielo esta despejado) con presupuesto de imagen ajustable para controlar latencia y memoria.
- Deteccion de objetos con preguntas box: localizar un objeto descrito en lenguaje natural en una imagen, con un coste aproximado de 7 s por pregunta en M5 Pro.
- Investigacion en calibracion: servir como banco de pruebas para estudiar la fiabilidad de probabilidades en modelos pequenos, ya que la model card reporta comparaciones directas entre bf16 y 8-bit MLX sobre 2.389 preguntas held-out.

## Benchmarks y rendimiento

Resultados reportados en la model card (comparacion 8-bit MLX frente a bf16 en servidor vLLM, con calculador activo, sobre 2.389 preguntas held-out, Apple M5 Pro de 64 GB):

| Metrica | Valor |
|---|---|
| Misma respuesta top que el modelo bf16 | 98,8% de las preguntas |
| Diferencia de accuracy frente a bf16 | +0,08 puntos (intervalo 90%: [-0,21, +0,38]) |
| Accuracy del modelo calibrado (bf16, 800 preguntas held-out) | 80,9% |
| Accuracy del modelo base Qwen3.5-4B (800 preguntas held-out) | 54,0% |
| Memoria de pesos | 4,5 GB |
| Pico de memoria MLX con ~8k tokens | 6,4 GB |
| Pico de memoria MLX con ~16k tokens | 7,3 GB |
| Pico de memoria MLX con ~32k tokens | 9,5 GB |
| Pico del servidor completo (2.389 preguntas) | 14,1 GB |
| Latencia mediana por pregunta | 297 ms |
| Latencia percentil 95 | 883 ms |
| Precision en 257 preguntas de imagen | 90% |
| Coincidencia de respuesta top en imagenes por image-budget | 96% a 99,6% |
| Tiempo por imagen nueva (budget 70 / 1120) | 0,2 s / 0,7 s (mediana) |
| Tiempo por imagen repetida | ~0,1 s |
| Tiempo por pregunta box | ~7 s |
| Acuerdo de cajas con servidor vLLM a IoU >= 0,5 | 94% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada: 4,5 GB de pesos; picos de 6,4 GB con ~8k tokens, 7,3 GB con ~16k y 9,5 GB con ~32k; servidor completo con cache por defecto de 2 GB en torno a 14,1 GB.
- Plataforma: exclusivamente Apple silicon (formato MLX). No ejecutable en GPU NVIDIA ni AMD con esta build.
- Equipo de referencia: Apple M5 Pro con 64 GB de memoria unificada.
- Cabe en Mac con 16 GB de memoria unificada para peticiones cortas; se recomienda 24 GB o mas para contextos largos y vision.
- Despliegue: `pip install "decisio[mlx]"` y `python -m decisio.serve.vllm_engine --backend mlx --base tachara-ai/Decisio-mini-4b-v1-mlx8-calibrated`. Para vision, `pip install "decisio[mlx-images]"` y anadir `--images on`.
- mlx-lm por si solo carga los pesos pero no aplica el layout de prompt, la lectura de letras de opcion, las temperaturas ni el calculador de decisio.
- Latencia: 297 ms en mediana y 883 ms en p95 por pregunta, una peticion a la vez. Para imagenes, 0,2 a 0,7 s segun presupuesto, y ~7 s por pregunta box.
- Opciones de despliegue alternativas (vLLM, llama.cpp, Ollama, TGI): no disponibles para este formato MLX; el modelo bf16 equivalente esta pensado para vLLM.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Decisio-mini-4b-v1-mlx8-calibrated | 4.205.751.296 | no disponible (probado hasta 32k) | Clasificacion probabilistica calibrada, MLX 8-bit | apache-2.0 | Hugging Face, solo Apple silicon |
| Decisio-mini-4b-v1-calibrated (bf16) | 4.205.751.296 | no disponible | Misma tarea, pesos bf16 para vLLM | apache-2.0 | Hugging Face, GPU |
| Qwen3.5-4B (base) | ~4B | no disponible | Modelo generalista de texto | no disponible en la informacion | Hugging Face |
| Gemma 4 12B | ~12B | no disponible | Modelo generalista con vision | no disponible en la informacion | Referenciado en la model card para comparar preguntas box |

La model card unicamente aporta comparaciones directas frente al modelo base Qwen3.5-4B (80,9% frente a 54,0% en 800 preguntas held-out) y menciona que las preguntas box son mas debiles que las de Gemma 4 12B en escenas generadas. No se dispone de comparaciones con otros modelos especializados en clasificacion calibrada.

## Limitaciones y advertencias

- El modelo no genera texto: solo responde preguntas cerradas. No es adecuado para tareas generativas, resumen, traduccion o dialogo abierto.
- La calibracion esta ajustada a estos pesos concretos; usar otras temperaturas o mezclar pesos invalida la interpretacion probabilistica.
- El calculador, las tareas y el modo thinking no se ejecutan en peticiones con imagenes; la lectura de imagenes usa exclusivamente las capacidades del modelo base, ya que el fine-tuning fue sobre texto.
- Las preguntas box son mas debiles que las de Gemma 4 12B en escenas generadas, segun la propia model card.
- La build esta limitada a Apple silicon con MLX; no hay soporte para CUDA ni ROCm en este repositorio.
- Requiere decisio 0.59.0 o superior (0.60.0 o superior para controlar image-budget); mlx-lm por si solo no reproduce el comportamiento.
- Riesgo de alucinacion: aunque la salida es probabilistica, el modelo puede asignar alta confianza a opciones incorrectas en textos fuera de distribucion; la calibracion se midio en dominios held-out concretos, no en todos los dominios.
- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; al derivar de Qwen3.5-4B, hereda los sesgos del modelo base.
- Idiomas soportados: no disponibles en la model card; no se garantiza un rendimiento calibrado fuera del idioma o idiomas de entrenamiento.
- Licencia apache-2.0 permite uso comercial, pero el modelo base Qwen3.5-4B puede tener condiciones adicionales que conviene revisar.
- El rendimiento se midio con una peticion a la vez; el throughput en concurrencia no esta documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tachara-ai/Decisio-mini-4b-v1-mlx8-calibrated
- Version bf16 calibrada: https://huggingface.co/tachara-ai/Decisio-mini-4b-v1-calibrated
- Servidor decisio: https://github.com/aminry/decisio
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Documentacion de preguntas box: docs/box.md en el repositorio de decisio
