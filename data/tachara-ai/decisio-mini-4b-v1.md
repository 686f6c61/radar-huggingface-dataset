# tachara-ai/Decisio-mini-4b-v1

## Resumen

Decisio-mini-4b-v1 es un ajuste fino completo del modelo base Qwen3.5-4B (4.659.865.088 parametros) desarrollado por tachara-ai para funcionar como motor de decision dentro de [decisio](https://github.com/aminry/decisio), un servidor de codigo abierto que convierte un texto y un conjunto de preguntas tipadas (si/no, eleccion unica entre opciones, puntuacion en una escala) en probabilidades accionables. A diferencia de un modelo generativo convencional, no produce texto: en un unico forward pass devuelve una distribucion de probabilidad sobre cada opcion, lo que elimina la necesidad de parsear cadenas de salida y reduce la latencia.

El modelo se presenta como el miembro pequeno y rapido de la familia Decisio, pensado para ejecutarse en una sola GPU NVIDIA con margen de sobra. El ajuste se realizo integramente sobre texto, pero conserva el torre de vision del modelo base byte a byte, lo que le permite leer imagenes y responder preguntas de localizacion (Box) cuando se activa el modo de imagenes. Segun la model card, supera a su base en +26,9 puntos sobre 800 preguntas retenidas (80,9% frente a 54,0%) y en +14,3 puntos sobre 11.870 preguntas en cinco conjuntos (71,7% frente a 57,4%).

La relevancia actual del modelo radica en su enfoque: sustituye la generacion de texto por una lectura directa de probabilidades, lo que lo hace adecuado para pipelines de clasificacion, triaje y enrutamiento donde la interpretabilidad y la latencia importan mas que la fluidez del lenguaje. Se distribuye bajo licencia Apache 2.0 en formato safetensors bf16 (9,3 GB) y requiere decisio 0.57.0 o superior para aplicar correctamente su plantilla de prompt, reglas de lectura y calculadora.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-4B, ajuste fino completo) |
| Parametros totales | 4.659.865.088 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 (unico formato publicado en este repositorio) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16, 9,3 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B, un transformer denso de aproximadamente 4,66 mil millones de parametros, y se somete a un ajuste fino completo (no LoRA ni adaptadores) para la tarea de decision. La innovacion principal no reside en la arquitectura sino en el paradigma de salida: en lugar de generar tokens, el modelo lee las probabilidades asignadas a letras de opcion (A, B, C...) en una unica pasada hacia adelante, con temperaturas y reglas de commit definidas en el fichero `decision_config.json` del repositorio. Esto permite responder varias preguntas por peticion y devolver una distribucion completa sobre cada una.

El entrenamiento se realizo exclusivamente sobre texto, segun indica la model card, mientras que la torre de vision se mantiene identica a la del modelo base. El repositorio incluye una calculadora que antepone valores exactos para lineas de factura, nomina y fechas/horas, inyectados antes del modelo. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. Las cifras de evaluacion reportadas (80,9% en 800 preguntas retenidas, 71,7% en 11.870 preguntas de cinco conjuntos, 81,1% en una comprobacion fuera de distribucion de 1.178 preguntas) sugieren un ajuste orientado a generalizacion mas alla del conjunto de entrenamiento.

## Capacidades

- Respuesta a preguntas cerradas con probabilidad por opcion: si/no, eleccion unica entre hasta 255 opciones y puntuacion en una escala definida por el usuario.
- Multiples preguntas por peticion en un solo forward pass, sin generacion de texto que parsear.
- Calculadora integrada para valores exactos de facturas, nominas, fechas y horas, antepuesta al modelo.
- Lectura de imagenes con `--images on` (decisio 0.60.0 o superior): 90% en 257 preguntas de imagen frente al 88% del base.
- Preguntas Box ("donde esta la taza azul?"): devuelve una caja y una confianza; localiza el objeto con IoU >= 0,5 en el 87% de 151 fotos reales, equiparable a Gemma 4 12B en ese conjunto.
- Control del presupuesto de tokens por imagen mediante `--image-budget` (70, 140, 280, 560 o 1120; por defecto 1120).
- Integracion con vLLM en Linux sobre una GPU NVIDIA; endpoint `/v1/systemone` para peticiones estructuradas.
- No soporta generacion de texto libre, tool calling ni razonamiento multi-paso en el sentido convencional; su funcion es la clasificacion probabilistica.

## Casos de uso

- Triaje de tickets de soporte: el modelo recibe el texto del ticket y devuelve probabilidades para urgencia (si/no), categoria (eleccion entre billing, access, bug, other) y severidad (escala 0-3), como muestra el ejemplo de la model card con 0,903 de urgencia y 0,966 de confianza en "access".
- Enrutamiento de correo entrante: clasificacion en un unico forward pass entre departamentos o colas, con distribucion de probabilidad que permite umbrales de derivacion manual cuando la confianza es baja.
- Moderacion de contenido: preguntas si/no sobre toxicidad, spam o cumplimiento de politicas, con probabilidad calibrada para decidir entre accion automatica y revision humana.
- Analisis de documentos con imagenes: lectura de fotografias, graficos, capturas y documentos con `--images on` y presupuesto de tokens ajustable para equilibrar latencia y precision (indice 45,0 a 70 tokens frente a 67,7 a 1120 en el suite publico DecisionIndex).
- Localizacion de objetos en imagenes: preguntas Box para identificar la posicion de un objeto en una foto, util en inspeccion visual o catalogacion.
- Verificacion de facturas y nominas: la calculadora antepuesta permite responder preguntas sobre importes exactos, fechas y horas sin que el modelo tenga que aritmetica.
- Encuestas y formularios estructurados: conversion de respuestas abiertas en escalas o categorias con probabilidades por opcion, apto para investigacion de mercados o RRHH.
- Clasificacion de riesgo en tiempo real: con 63-80 ms por pregunta en una RTX PRO 6000, adecuado para pipelines de alta frecuencia donde la latencia de generacion de texto seria prohibitiva.

## Benchmarks y rendimiento

| Conjunto | Decisio-mini-4b-v1 | Qwen3.5-4B (base) | Delta |
|---|---|---|---|
| 800 preguntas retenidas | 80,9% | 54,0% | +26,9 pts |
| 11.870 preguntas (5 conjuntos) | 71,7% | 57,4% | +14,3 pts |
| 1.178 preguntas fuera de distribucion | 81,1% | 71,6% | +9,5 pts |
| 257 preguntas de imagen | 90% | 88% | +2 pts |
| Box en 151 fotos reales (IoU >= 0,5) | 87% | no disponible | no disponible |
| Box en escenas generadas con distractores | 67% | 99% (Gemma 4 12B) | no disponible |

Indice en el suite publico DecisionIndex (vision, 200 filas): 45,0 a 70 tokens, 57,5 a 140, 62,3 a 280, 64,7 a 560 y 67,7 a 1120. Latencia: 63-80 ms por pregunta en una RTX PRO 6000. Las mediciones se recogen en `EVAL_CARD.md` de decisio, seccion 10.12.

## Requisitos de hardware

- VRAM estimada: el repositorio bf16 ocupa 9,3 GB; en inferencia con vLLM se necesita adicionalmente memoria para KV cache y overhead, por lo que se recomienda al menos 16-24 GB de VRAM para contexto moderado.
- GPU recomendadas: una NVIDIA con al menos 16 GB; la model card cita una RTX PRO 6000 para las mediciones de latencia. A100 y H100 son compatibles y sobradas.
- Cabe en GPU de consumo: si, en tarjetas con 16 GB o mas (RTX 4080/4090, RTX 5080/5090) siempre que se ajuste el contexto; en 12 GB no cabe en bf16 sin cuantizacion adicional, que no se publica en este repositorio.
- Despliegue: vLLM mediante `python -m decisio.serve.vllm_engine --base tachara-ai/Decisio-mini-4b-v1`; requiere decisio 0.57.0 o superior (0.60.0 para imagenes con presupuesto y Box). vLLM por si solo carga los pesos pero no aplica la plantilla de prompt, lectura de letras, temperaturas, regla de commit ni calculadora.
- Latencia: 63-80 ms por pregunta en una RTX PRO 6000 con presupuesto de imagen; throughput no disponible.
- Sistema operativo: Linux, Python 3.12, GPU NVIDIA.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Decisio-mini-4b-v1 | 4,66 B | no disponible | Clasificacion probabilistica (sin generacion) | Apache 2.0 | Hugging Face, requiere decisio |
| Qwen3.5-4B (base) | ~4 B | no disponible | Generacion de texto | no disponible en la informacion | Hugging Face |
| Gemma 4 12B | ~12 B | no disponible | Generacion multimodal | no disponible en la informacion | Hugging Face |

La comparacion directa con alternativas generativas no es del todo equivalente: Decisio-mini-4b-v1 no compite en generacion de texto sino en clasificacion probabilistica de preguntas cerradas, terreno donde supera a su base en +26,9 puntos. En tareas de localizacion visual (Box) iguala a Gemma 4 12B en fotos reales (87% frente a IoU >= 0,5) pero queda por debajo en escenas generadas con distractores (67% frente a 99%). No se dispone de datos de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo no genera texto: cualquier caso de uso que requiera respuestas redactadas, dialogo o razonamiento multi-paso queda fuera de su alcance.
- La confianza de las preguntas Box no esta calibrada hasta que se carga un mapa de calibracion.
- El rendimiento en escenas generadas con distractores es notablemente inferior al de Gemma 4 12B (67% frente a 99%), por lo que la localizacion visual en entornos sinteticos complejos no es fiable.
- El ajuste se realizo solo sobre texto; el rendimiento en imagenes depende de la torre de vision heredada del base y no de un entrenamiento especifico.
- Requiere decisio 0.57.0 o superior; versiones anteriores rechazan el repositorio. vLLM por si solo no aplica la configuracion correcta.
- Solo se publica bf16 (9,3 GB); no hay cuantizaciones GGUF ni versiones ligeras, lo que limita el despliegue en GPUs de menos de 16 GB.
- No se detalla la composicion del dataset de entrenamiento ni los idiomas soportados, por lo que el rendimiento multilingue es desconocido.
- Riesgo de alucinacion en las probabilidades: al no generar texto, el riesgo se traslada a una confianza mal calibrada en preguntas ambiguas o fuera de distribucion.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Licencia Apache 2.0 permite uso comercial, pero la dependencia del servidor decisio (tambien open source) debe verificarse en su propio repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tachara-ai/Decisio-mini-4b-v1
- Repositorio decisio: https://github.com/aminry/decisio
- Modelo base Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Documentacion de decisio (formato de peticiones y `EVAL_CARD.md`, seccion 10.12): no disponible como enlace directo en la informacion proporcionada
