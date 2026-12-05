# wayne-SFT/Llama-3.2-3B-Instruct-SFT-WebShop

## Resumen

Llama-3.2-3B-Instruct-SFT-WebShop es un checkpoint de ajuste fino supervisado (SFT) desarrollado por el usuario wayne-SFT sobre el modelo base meta-llama/Llama-3.2-3B-Instruct. No se trata de un modelo final orientado a producción, sino de un punto de partida deliberadamente temprano para experimentos de aprendizaje por refuerzo (RL) en el entorno agéntico WebShop, un benchmark de compra navegada en el que un agente debe buscar, comparar y adquirir productos a través de instrucciones en lenguaje natural.

El checkpoint se obtuvo tras solo 25 pasos de optimizador de un calendario previsto de 300 pasos (0,17 épocas sobre 9614 filas), con parada temprana intencionada. El objetivo era obtener una política con una tasa de éxito de validación situada en una banda predefinida del 20-30%, en lugar de partir de una política saturada. La tasa de éxito de validación de este checkpoint es del 27,17% (media de las semillas de muestreo 0, 1 y 2).

Con 3.212.749.824 parámetros y un contexto de entrenamiento de 2432 tokens, el modelo hereda la arquitectura y las capacidades del Llama 3.2 de 3B, pero su uso previsto es exclusivamente como inicialización de experimentos de RL multi-turno en WebShop. No debe evaluarse como un agente de compras afinado ni como un asistente generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Llama-3.2-3B-Instruct) |
| Parametros totales | 3.212.749.824 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2432 tokens (longitud máxima de secuencia en el entrenamiento SFT); contexto nativo del modelo base no disponible en la información proporcionada |
| Tipos de cuantizacion | no disponible (pesos publicados en F32) |
| Idiomas soportados | no disponible |
| Licencia | Llama 3.2 Community License |
| Formato de pesos | safetensors (255 tensores, F32, tal como los guardó el entrenador) |

## Arquitectura y entrenamiento

El modelo parte de meta-llama/Llama-3.2-3B-Instruct (revisión 0cb88a4f764b7a12671c53f0838cd831a0843b95), un transformer decoder-only de 3B parámetros. Sobre él se aplicó ajuste fino supervisado de parámetros completos (clonación de comportamiento) sobre pares (prompt, respuesta) del conjunto ws_sft_div233, con 9614 filas de entrenamiento de WebShop. El entrenamiento se realizó con verl fsdp_sft_trainer (commit 20bd331, fsdp2) en una sola GPU, con microbatch de 4 y batch global de 64 filas por paso.

El calendario previsto era de 2 épocas × 150 pasos = 300 pasos de optimizador, con AdamW (lr pico 1e-05, betas [0,9, 0,95], weight decay 0,01, gradient clipping 1) y programación coseno con warm-up lineal del 10% (30 pasos). Este checkpoint corresponde al paso 25 de 300; la ejecución guardó cada 5 pasos y se detuvo tras el paso 50 mediante salida temprana del entrenador, sin acortar la programación de learning rate, de modo que todas las actualizaciones hasta el paso 25 son las de la ejecución completa. La plantilla de chat fija la fecha en 26 Jul 2024 (en lugar de strftime_now). No se aplicaron RLHF ni DPO.

La selección del paso siguió una regla fijada antes de ver resultados: en el primer checkpoint cuya tasa alcanzase el 25%, tomar ese checkpoint o el anterior, el que estuviera en la banda 20-30% y más cerca del 25%, y confirmarlo con las semillas 1 y 2. Las tasas por paso con semilla 0 fueron: 0,10% (paso 5), 1,00% (10), 6,60% (15), 18,00% (20), 26,50% (25, este checkpoint), 24,40% (30), 40,40% (35) y 49,70% (40).

## Capacidades

- Generación de texto conversacional multi-turno en el formato de interacción de WebShop (hasta 15 acciones por episodio).
- Ejecución de acciones agénticas estructuradas dentro del entorno WebShop (búsqueda, clic en resultados, selección de opciones de producto, compra).
- Clonación de comportamiento de trayectorias de SFT: reproduce el estilo de las respuestas del conjunto ws_sft_div233.
- Razonamiento de compra guiado por instrucciones en lenguaje natural (atributos de producto, comparación de opciones, precio).
- Herencia de las capacidades generales del Llama-3.2-3B-Instruct subyacente, aunque no han sido evaluadas ni preservadas de forma explícita en este checkpoint.
- Soporte de tool calling / function calling: no disponible de forma específica en la información proporcionada; el modelo está entrenado para el esquema de acciones de WebShop, no para un protocolo genérico de herramientas.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo thinking, visión o audio: no disponibles.

## Casos de uso

- Inicialización de experimentos de RL agéntico en WebShop: el checkpoint sirve como política de partida con tasa de éxito de validación del 27,17%, dentro de la banda 20-30% fijada por el estudio, para evitar arrancar desde una política saturada o desde cero.
- Reproducción de estudios de clonación de comportamiento: permite replicar el protocolo de SFT (25 pasos, batch 64, lr 1e-05) sobre ws_sft_div233 y comparar curvas de éxito por paso.
- Comparación controlada entre modelos base en entornos agénticos: al existir checkpoints equivalentes para Phi-4-mini-instruct (28,87%) y Llama-3.1-8B-Instruct (24,07%) en WebShop, facilita comparativas entre arquitecturas y tamaños bajo el mismo protocolo.
- Investigación sobre selección de checkpoints: el modelo documenta una regla de selección predefinida basada en la tasa de validación, útil para estudiar sesgos de selección y estabilidad entre semillas de muestreo.
- Estudio de generalización de políticas SFT tempranas: con solo 0,17 épocas, permite analizar qué capacidades agénticas se adquieren en las primeras actualizaciones y cuáles requieren más datos.
- Base para ablaciones de datos de SFT: al estar entrenado sobre el subconjunto ws_sft_div233, sirve como referencia para comparar con otros subconjuntos o composiciones del mismo entorno.

## Benchmarks y rendimiento

Los únicos datos publicados son la tasa de éxito en validación de WebShop (objetivos de desarrollo 500-1499, 1000 objetivos, episodios de hasta 15 acciones, muestreo vLLM con temperatura 0,4, top-p 1, sin top-k):

| Semilla de muestreo | Éxitos | Tasa de éxito |
|---|---:|---:|
| 0 | 265/1000 | 26,50% |
| 1 | 275/1000 | 27,50% |
| 2 | 275/1000 | 27,50% |
| Media | | 27,17% |

Comparativa dentro del mismo estudio (media de 3 semillas, validación):

| Entorno | Modelo | Pasos SFT | Épocas | Éxito validación |
|---|---|---:|---:|---:|
| WebShop | Llama-3.2-3B-Instruct (este) | 25 | 0,17 | 27,17% |
| WebShop | Phi-4-mini-instruct | 30 | 0,20 | 28,87% |
| WebShop | Llama-3.1-8B-Instruct | 23 | 0,15 | 24,07% |
| ALFWorld | Llama-3.2-3B-Instruct | 18 | 0,36 | 13,71% |
| ALFWorld | Phi-4-mini-instruct | 20 | 0,40 | 18,51% |
| ALFWorld | Llama-3.1-8B-Instruct | 15 | 0,30 | 21,19% |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos se publican en F32 (255 tensores), lo que supone aproximadamente 12,85 GB solo para los pesos; con overhead de activaciones y caché KV para secuencias de 2432 tokens conviene prever al menos 16 GB.
- En cuantización de 8 bits, el peso se reduce a unos 3,2 GB; en 4 bits, a unos 1,6 GB, aunque no se han publicado evaluaciones de este checkpoint en dichas cuantizaciones.
- GPU recomendadas: A100 o H100 para entrenamiento y evaluación a escala; una RTX 4090 (24 GB) es suficiente para inferencia en F32 o FP16.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090 (24 GB) y, con cuantización a 8 o 4 bits, en GPUs de 8-12 GB.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (tag endpoints_compatible), vLLM (usado en la evaluación del estudio con temperatura 0,4 y top-p 1). No se mencionan GGUF, llama.cpp ni Ollama.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Éxito WebShop (validación) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Llama-3.2-3B-Instruct-SFT-WebShop (este) | 3,21B | 2432 tokens (entrenamiento) | 27,17% | Llama 3.2 Community | Hugging Face, 143 descargas |
| Phi-4-mini-instruct-SFT-WebShop | no disponible | no disponible | 28,87% | no disponible | Hugging Face (wayne-SFT) |
| Llama-3.1-8B-Instruct-SFT-WebShop | no disponible | no disponible | 24,07% | no disponible | Hugging Face (wayne-SFT) |

Los tres checkpoints pertenecen al mismo estudio y comparten protocolo de evaluación (media de 3 semillas, validación WebShop 500-1499, 15 acciones máximo). Las diferencias de éxito entre ellos son moderadas y deben interpretarse con cautela dado el reducido número de pasos de SFT en cada caso.

## Limitaciones y advertencias

- No es un modelo afinado final: es un checkpoint intermedio de SFT detenido a propósito en el paso 25 de 300, con 0,17 épocas completadas; su rendimiento está limitado por diseño.
- Su uso previsto es exclusivamente como punto de partida de experimentos de RL en WebShop; no se ha validado como agente de compras en producción ni como asistente general.
- La tasa de éxito del 27,17% implica que aproximadamente 7 de cada 10 episodios de validación fracasan; no es adecuado para tareas reales de compra sin entrenamiento adicional.
- Riesgo de alucinación: no evaluado en la información disponible; al ser un modelo de 3B con SFT temprano, es esperable que genere acciones o atributos de producto inexistentes.
- Sesgos conocidos: no documentados en la información proporcionada; hereda los del modelo base Llama-3.2-3B-Instruct, no evaluados aquí.
- Limitaciones de contexto: la longitud máxima de secuencia durante el SFT fue de 2432 tokens, lo que restringe episodios con historiales largos.
- Limitaciones de idioma: no se especifican idiomas soportados; el entrenamiento se realizó sobre WebShop, predominantemente en inglés.
- Restricciones de licencia: Llama 3.2 Community License, con los términos del modelo base (LICENSE.txt y USE_POLICY de meta-llama/Llama-3.2-3B-Instruct); es necesario revisarlos antes de cualquier uso comercial.
- El proceso de selección del checkpoint usó la semilla 0, que también forma parte de la media reportada; las semillas 1 y 2 actúan como control no sesgado, pero el sesgo de selección sobre la semilla 0 no puede descartarse por completo.
- Los pesos en F32 sin conversión implican un repositorio de 14,4 GB y un consumo de memoria superior al de una versión en FP16 o BF16.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wayne-SFT/Llama-3.2-3B-Instruct-SFT-WebShop
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Licencia del modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct/blob/main/LICENSE.txt
- Checkpoint hermano ALFWorld (Llama-3.2-3B): https://huggingface.co/wayne-SFT/Llama-3.2-3B-Instruct-SFT-ALFWorld
- Checkpoint hermano ALFWorld (Phi-4-mini): https://huggingface.co/wayne-SFT/Phi-4-mini-instruct-SFT-ALFWorld
- Checkpoint hermano ALFWorld (Llama-3.1-8B): https://huggingface.co/wayne-SFT/Llama-3.1-8B-Instruct-SFT-ALFWorld
- Checkpoint hermano WebShop (Phi-4-mini): https://huggingface.co/wayne-SFT/Phi-4-mini-instruct-SFT-WebShop
- Checkpoint hermano WebShop (Llama-3.1-8B): https://huggingface.co/wayne-SFT/Llama-3.1-8B-Instruct-SFT-WebShop
