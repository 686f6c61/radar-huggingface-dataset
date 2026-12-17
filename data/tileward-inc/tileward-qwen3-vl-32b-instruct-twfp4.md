# Tileward-Inc/Tileward-Qwen3-VL-32B-Instruct-TWFP4

## Resumen

Tileward-Qwen3-VL-32B-Instruct-TWFP4 es una cuantizacion de 4 bits del modelo multimodal Qwen3-VL-32B-Instruct de Qwen, publicada por Tileward-Inc bajo el formato propietario TWFP4. El modelo base es un transformer multimodal de 32.000 millones de parametros que procesa imagen y texto de forma conjunta (pipeline image-text-to-text) y que, segun el autor, se comprime hasta 19,96 GB en disco, un 70 % menos que los pesos originales en precision completa (66,71 GB) y un 8,7 % menos que la build NVFP4 de Red Hat.

La propuesta de valor es la reduccion de huella de memoria manteniendo la calidad: Tileward reporta 82,9 de precision en MMLU (5-shot) y 70,5 en MMStar, valores practicamente identicos a los de la build NVFP4 de referencia (82,5 y 70,7 respectivamente). El modelo esta pensado para despliegue en una unica GPU de gama profesional como la RTX PRO 6000, donde ocupa 19,08 GiB cargado y permite manejar contextos de hasta 199.840 tokens.

Un punto critico para evaluar este modelo es que los pesos no estan publicados en Hugging Face: la model card indica explicitamente que la disponibilidad es bajo peticion, mediante una reunion con un ingeniero de Tileward. Esto condiciona por completo su evaluacion practica y su uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), base Qwen3-VL-32B-Instruct |
| Parametros totales | 32.000 millones (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la ficha; el autor reporta una peticion de 199.840 tokens respondida con exito y una cache que alberga 514.992 tokens al 90 % de una RTX PRO 6000 |
| Tipos de cuantizacion | TWFP4 (formato propietario de 4 bits de Tileward); el modelo base admite otras cuantizaciones no detalladas aqui |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (los pesos no se publican en el repositorio; el modelo base usa safetensors) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del Qwen3-VL-32B-Instruct, un transformer multimodal de 32.000 millones de parametros que acepta imagenes y texto como entrada y genera texto como salida. La cuantizacion aplicada es TWFP4, un esquema de 4 bits desarrollado por Tileward que reduce el peso en disco a 19,96 GB (frente a 66,71 GB del original y 21,86 GB de la build NVFP4 de Red Hat). El autor no detalla la metodologia de cuantizacion (esquema de escalas, granularidad de grupo, calibracion) en la informacion disponible.

No se dispone de datos sobre el entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO) ni sobre el proceso de cuantizacion mas alla de los resultados comparativos publicados. Tileward reporta que la cuantizacion no introduce diferencias medibles frente a la build NVFP4 en MMLU, MMStar, generacion de hechos inventados y llamadas a herramientas, y que la concordancia de siguiente palabra con el modelo original es del 87,7 % (frente al 89,7 % de la build NVFP4).

## Capacidades

- Generacion de texto y razonamiento multimodal: procesa imagenes y texto de forma conjunta (pipeline image-text-to-text).
- Comprension visual: evaluado en MMStar con 1.500 preguntas sobre imagenes, con una precision de 70,5.
- Conocimiento general y razonamiento textual: evaluado en MMLU 5-shot con una precision de 82,9.
- Soporte de tool calling / function calling: el autor reporta 600 de 600 llamadas a herramientas correctas en su comparativa frente a la build NVFP4.
- Contexto largo: el autor reporta una peticion de 199.840 tokens respondida con exito.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo de razonamiento extendido (etiquetas think): no disponible en la informacion proporcionada.

## Casos de uso

- Atencion al cliente multimodal: el modelo puede gestionar conversaciones multi-turno con imagenes adjuntas (capturas de pantalla, fotos de productos, documentos escaneados) gracias a su pipeline image-text-to-text y a su capacidad de contexto largo, con hasta 199.840 tokens en una sola peticion segun el autor.
- Analisis de documentos e imagenes en produccion: extraccion de informacion de facturas, formularios o informes escaneados, combinando la comprension visual con generacion de texto estructurado y tool calling para volcar los resultados a sistemas internos.
- Agentes con llamadas a herramientas: el autor reporta 600 de 600 llamadas a herramientas correctas, lo que lo hace adecuado para pipelines de agentes que necesitan invocar APIs o funciones de forma fiable.
- Asistentes de codigo con soporte visual: analisis de diagramas de arquitectura, capturas de errores o documentacion tecnica en imagen para generar o corregir codigo, aprovechando las capacidades de razonamiento del modelo base.
- Despliegue en una unica GPU profesional: al ocupar 19,08 GiB cargado en una RTX PRO 6000, es viable servir el modelo en una sola tarjeta con una cache de 514.992 tokens al 90 % de la memoria, lo que reduce costes de infraestructura frente al modelo original.
- Evaluacion comparativa de cuantizaciones: util como referencia para equipos que comparan esquemas de cuantizacion de 4 bits (TWFP4 frente a NVFP4) en terminos de tamano, precision en MMLU/MMStar y tasa de alucinacion (5,8 % de hechos inventados frente a 5,6 % de NVFP4).

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados):

| Modelo | Tamano en disco | MMLU (5-shot) | MMStar |
|---|---|---|---|
| Qwen3-VL-32B-Instruct (original) | 66,71 GB | no disponible | no disponible |
| Red Hat NVFP4 | 21,86 GB | 82,5 | 70,7 |
| Tileward Qwen3-VL-32B TWFP4 | 19,96 GB | 82,9 | 70,5 |

Comparativa adicional frente a la build NVFP4 de Red Hat, en una sesion sobre una RTX PRO 6000:

| Metrica | Red Hat NVFP4 | TWFP4 |
|---|---|---|
| Hechos inventados al redactar un documento (menor es mejor) | 5,6 % | 5,8 % |
| Llamadas a herramientas correctas (de 600) | 600 | 600 |
| Peticion de 199.840 tokens | Respondida | Respondida |
| Concordancia de siguiente palabra con el original | 89,7 % | 87,7 % |
| Memoria cargada en la tarjeta | 20,84 GiB | 19,08 GiB |
| Tokens en cache al 90 % de la tarjeta | 500.688 | 514.992 |

## Requisitos de hardware

- VRAM estimada para inferencia: 19,08 GiB cargado en GPU segun el autor (19,96 GB de pesos en disco).
- GPU recomendadas: RTX PRO 6000 (escenario medido por el autor); no se detallan otras GPU en la informacion disponible.
- Cabe en GPU de consumo: no disponible; el autor solo reporta mediciones en una RTX PRO 6000, por lo que no se confirma su encaje en tarjetas consumer.
- Opciones de despliegue: no disponible; el autor no detalla motores de inferencia compatibles (vLLM, llama.cpp, Ollama, TGI u otros).
- Latencia y throughput estimados: no disponibles; el autor solo reporta que una peticion de 199.840 tokens fue respondida y el numero de tokens que alberga la cache (514.992 al 90 % de la tarjeta).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU (5-shot) | MMStar | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Tileward-Qwen3-VL-32B-Instruct-TWFP4 | 32.000 M (base) | 199.840 tokens reportados en prueba | 82,9 | 70,5 | Apache 2.0 | Bajo peticion (pesos no publicados) |
| Red Hat Qwen3-VL-32B-Instruct-NVFP4 | 32.000 M (base) | no disponible | 82,5 | 70,7 | Apache 2.0 (base) | Publicado en Hugging Face |
| Qwen/Qwen3-VL-32B-Instruct | 32.000 M | no disponible | no disponible | no disponible | Apache 2.0 | Publicado en Hugging Face |

## Limitaciones y advertencias

- Los pesos no estan publicados en Hugging Face: la model card indica que la disponibilidad es bajo peticion mediante una reunion con un ingeniero de Tileward. Esto impide su descarga directa, su evaluacion independiente y su uso inmediato en produccion.
- Los resultados de benchmarks (MMLU 82,9 y MMStar 70,5) estan declarados por el autor y marcados como no verificados en el model-index.
- Riesgo de alucinacion: el autor reporta un 5,8 % de hechos inventados al redactar un documento, ligeramente superior al 5,6 % de la build NVFP4 de Red Hat.
- Perdida de fidelidad frente al original: la concordancia de siguiente palabra con el modelo original es del 87,7 %, inferior al 89,7 % de la build NVFP4.
- Idiomas soportados no disponibles: no se puede confirmar el rendimiento multilingue del modelo cuantizado.
- Metodologia de cuantizacion TWFP4 no detallada: no se especifican escalas, granularidad de grupo ni proceso de calibracion, lo que dificulta reproducir o auditar la compresion.
- Restricciones de licencia: la licencia Apache 2.0 del modelo base permite uso comercial, pero la disponibilidad bajo peticion puede introducir condiciones contractuales adicionales no detalladas.
- No se dispone de datos sobre motores de inferencia compatibles ni sobre rendimiento en GPU de consumo, lo que limita la planificacion de despliegues fuera de una RTX PRO 6000.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tileward-Inc/Tileward-Qwen3-VL-32B-Instruct-TWFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-32B-Instruct
- Build NVFP4 de Red Hat: https://huggingface.co/RedHatAI/Qwen3-VL-32B-Instruct-NVFP4
- Investigacion de Tileward: https://tileward.com/research/a-smaller-vision-model/
- Biblioteca de modelos de Tileward: https://tileward.com/model-library/#model-qwen3vl32btwfp4
- Investigacion de Tileward (indice): https://tileward.com/research/
- Sitio de Tileward: https://tileward.com
- Reserva de reunion con ingeniero: https://calendar.app.google/hg2DzFTxKJgwFWm19
