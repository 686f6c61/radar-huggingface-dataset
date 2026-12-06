# t-tech/T-Decision-1-4B-GGUF

## Resumen

T-Decision-1-4B-GGUF es la version cuantizada en formato GGUF del modelo T-Decision-1-4B, desarrollado por t-tech. Se trata de un modelo de decision disenado especificamente para tareas de clasificacion, seleccion de opciones, respuesta si/no con probabilidad y puntuacion de respuestas segun una rubrica, en ruso e ingles. A diferencia de los modelos generativos convencionales, su proposito es emitir decisiones estructuradas y tipadas a partir de un contexto y una o varias preguntas, lo que lo hace adecuado para enrutamiento, reranking y seleccion de herramientas.

El modelo pertenece a una familia de cinco tamanos que comparten el mismo formato de entrada y salida, y esta construido sobre una base arquitectonica denominada qwen3.5, con atencion bidireccional y capacidades multimodales (procesa texto e imagen para producir una salida tipada). Con aproximadamente 4.841 millones de parametros, se posiciona en el rango de modelos pequenos, lo que facilita su despliegue en infraestructura modesta.

Esta version GGUF esta pensada para su uso con llama.cpp y ecosistemas compatibles, con pesos cuantizados mediante imatrix. Su licencia Apache 2.0 y su enfoque en salidas estructuradas y calibradas lo convierten en una pieza util para pipelines de produccion que necesitan decisiones deterministas y evaluables, mas que generacion de texto libre.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atencion bidireccional, base qwen3.5, multimodal (texto e imagen) |
| Parametros totales | 4.841.450.496 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (cuantizacion con imatrix); niveles concretos no disponibles |
| Idiomas soportados | ruso (ru), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 19,3 GB); el modelo base en safetensors |

## Arquitectura y entrenamiento

La model card describe T-Decision-1 como una familia de modelos de decision construida sobre una base qwen3.5 con atencion bidireccional, lo que permite que el modelo considere el contexto completo (pregunta y opciones) de forma simetrica, en lugar de la generacion autoregresiva unidireccional tipica. El modelo es multimodal: acepta entradas de texto e imagen y produce una salida tipada (image-text-to-typed-output), orientada a clasificacion, reranking y seleccion de herramientas.

No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO. La model card menciona atributos de calibracion y salidas estructuradas, lo que sugiere un entrenamiento orientado a producir probabilidades bien calibradas para respuestas si/no y puntuaciones de rubrica. Esta version GGUF emplea cuantizacion con imatrix, una tecnica que ajusta la cuantizacion segun la importancia de los pesos.

## Capacidades

- Clasificacion y seleccion de opciones: dado un contexto y una o varias preguntas, el modelo elige una opcion entre las disponibles.
- Respuesta si/no con probabilidad calibrada.
- Puntuacion de respuestas segun una rubrica definida.
- Reranking de candidatos y evaluacion de relevancia en recuperacion.
- Enrutamiento y seleccion de herramientas (tool-selection) en pipelines de agentes.
- Salidas estructuradas y tipadas (structured-output), adecuadas para integracion programatica.
- Capacidades multimodales: procesamiento de imagen junto con texto.
- Soporte bilingue ruso e ingles.
- Compatibilidad con llama.cpp y endpoints compatibles.

## Casos de uso

- Enrutamiento de consultas en un asistente: el modelo recibe la consulta del usuario y un conjunto de rutas o intenciones posibles, y selecciona la mas adecuada, aprovechando su formato de decision tipada y su calibracion.
- Seleccion de herramientas en agentes: dado un contexto y un catalogo de funciones disponibles, el modelo elige que herramienta invocar, lo que encaja con su capacidad de tool-selection.
- Reranking en busqueda y RAG: tras una recuperacion inicial, el modelo puntua pares consulta-documento y reordena los candidatos por relevancia.
- Moderacion de contenido: clasificacion de textos en categorias de toxicidad, temas sensibles o inapropiados, con salida si/no y probabilidad.
- Analisis de sentimiento y postura: clasificacion de resenas, tuits y comentarios en categorias de sentimiento o stance, en ruso e ingles.
- Evaluacion automatica de respuestas: puntuacion de salidas de otros modelos segun una rubrica, util para control de calidad en pipelines de generacion.
- Clasificacion multimodal: uso de la entrada de imagen junto con texto para tareas de decision que requieren contexto visual.

## Benchmarks y rendimiento

La model card describe el T Decision Index, con 52 bancos de pruebas en ruso y 54 en ingles, organizados en ocho grupos (conocimiento y razonamiento, lenguaje y contexto, enrutamiento y clasificacion, recuperacion y relevancia, herramientas y acciones, afecto y postura, juicio y preferencias, y seguridad y politica), con puntuaciones en escala 0-100. Sin embargo, en la informacion proporcionada no se incluyen los resultados numericos de estos bancos para este modelo concreto.

No se han publicado resultados de benchmarks numericos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: con aproximadamente 4.841 millones de parametros, en cuantizacion de 4 bits el modelo ronda los 3-4 GB de pesos; en 8 bits, en torno a 5-6 GB. Los valores exactos dependen del nivel de cuantizacion GGUF elegido, no disponible en la informacion.
- GPU recomendadas: cabe en GPU de consumo como RTX 3060 (12 GB), RTX 4060 Ti (16 GB) o RTX 4090; para despliegue en servidor, A100 o H100 ofrecen margen amplio.
- Cabe en GPU de consumo: si, en la mayoria de tarjetas con 8 GB o mas, segun cuantizacion.
- Opciones de despliegue: llama.cpp y Ollama por el formato GGUF; tambien servidores compatibles con endpoints.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento numerico de este modelo ni de alternativas directamente comparables en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible. A modo orientativo de categoria:

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| T-Decision-1-4B-GGUF | ~4,84 B | no disponible | Apache 2.0 | Decision, clasificacion, reranking, multimodal |
| Alternativas generativas de ~4B | ~4 B | variable | variable | Generacion de texto general |
| Modelos de reranking especializados | variable | variable | variable | Reranking puro |

## Limitaciones y advertencias

- El modelo esta orientado a decisiones y clasificacion, no a generacion de texto libre extensa; su uso fuera de ese proposito puede dar resultados pobres.
- Solo soporta ruso e ingles; el rendimiento en otros idiomas no esta garantizado.
- La model card advierte que los usuarios son responsables del entrenamiento y supervision adicionales para asegurar que las respuestas cumplan estandares eticos y de seguridad aceptables.
- La responsabilidad de integrar el modelo en soluciones industriales o comerciales recae enteramente en quien lo despliega.
- Riesgo de alucinacion y de calibracion imperfecta en dominios alejados de los datos de entrenamiento; no se detallan sesgos conocidos en la informacion disponible.
- La longitud de contexto no esta documentada, lo que limita la planificacion de casos con contextos muy largos.
- Aunque la licencia es Apache 2.0 (permite uso comercial), conviene revisar las condiciones del modelo base y de los datasets empleados.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/t-tech/T-Decision-1-4B-GGUF
- Modelo base: https://huggingface.co/t-tech/T-Decision-1-4B
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
