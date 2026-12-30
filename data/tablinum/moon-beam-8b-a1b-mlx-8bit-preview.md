# tablinum/Moon-Beam-8B-A1B-MLX-8bit-Preview

## Resumen

Moon-Beam 1 · 8B-A1B · MLX 8-bit es la distribucion cuantizada en 8 bits para MLX (Apple Silicon) del modelo base tablinum/Moon-Beam-8B-A1B, desarrollado por el usuario tablinum. Se trata de un modelo de mezcla de expertos (MoE) de 8B parametros totales y aproximadamente 1B activos por token, con una ventana de contexto de 131.072 tokens y entrenado especificamente para responder a partir de pasajes recuperados de una biblioteca consultable (denominada "engram").

Su relevancia radica en el enfoque: el modelo no depende solo de su conocimiento parametrico, sino que esta optimizado para trabajar junto a un motor de recuperacion (terrabeam) que inyecta pasajes en cada peticion. Con la biblioteca abierta respondio 601 de 1.000 preguntas de SimpleQA, frente a 30 con la biblioteca cerrada. Esta build MLX 8-bit ocupa 8,87 GB de pesos y conserva una fidelidad al modelo original en BF16 del 99,20% en la prediccion del siguiente token sobre chat, codigo y matematicas, y del 97,40% sobre WikiText.

Es un modelo en fase de vista previa ("Preview"), con una version posterior 1.5 ya anunciada por el autor, y esta orientado a Macs con Apple Silicon y flujos de trabajo con MLX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrida basada en "bailing_hybrid" (tag del repositorio), con bloques de atencion y modulo de "engram" para recuperacion |
| Parametros totales | 8B (segun el propio nombre del modelo; el recuento de parametros del repo figura sin verificar) |
| Parametros activos | ~1B por token |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | 8 bits (MLX). Existen tambien MLX mixed-bit, GGUF Q8_0, Q6_K y Q4_K_M en otros repositorios del autor |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors para MLX; libreria mlx-lm; tamano del repo 8,9 GB (pesos de 8,87 GB) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de mezcla de expertos del tipo "bailing_hybrid", con 8B parametros totales y aproximadamente 1B activos por token, lo que permite una inferencia mas economica en memoria activa que un modelo denso de tamano comparable. El autor menciona un modulo llamado "engram" integrado en el diseno, orientado a que el modelo consuma y razone sobre pasajes recuperados de una biblioteca externa, y una ventana de contexto de 131.072 tokens para acomodar textos largos junto con esos pasajes.

El entrenamiento esta orientado a la respuesta "grounded" en documentos recuperados: el modelo aprende a apoyarse en una biblioteca consultable inyectada en la peticion, con numeros que muestran la diferencia entre operar con y sin la biblioteca (601/1.000 frente a 30/1.000 en SimpleQA; 86,5% frente a 12,1% en EngramBench; 28,0% frente a 10,5% en AA-Omniscience). No se ha publicado en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo fases de RLHF, DPO o razonamiento con penalizacion de longitud. El modelo cuenta con un modo de razonamiento ("thinking") activado por defecto, que puede desactivarse mediante argumentos de plantilla de chat.

## Capacidades

- Generacion de texto conversacional con razonamiento activado por defecto (modo thinking) y desactivable por peticion.
- Respuesta basada en pasajes recuperados (RAG) gracias a la biblioteca "engram" y al proxy terrabeam que inyecta contexto en cada peticion.
- Llamada a herramientas y function calling, necesario para que el proxy consulte la biblioteca como herramienta.
- Soporte de razonamiento multi-paso y comprobacion propia (el autor menciona capacidades de "swarm" y "self-check" en la version 1.5, no en esta 1.0).
- Capacidades aritmeticas basicas y calculos (el ejemplo de la model card es 17 * 23).
- Razonamiento sobre tablas y estructuras de datos propias de la biblioteca (EngramBench).
- Gestion de contexto de larga duracion de hasta 131.072 tokens.
- Multilingue: solo ingles.

## Casos de uso

- Asistente de busqueda y respuesta factual: desplegando terrabeam delante del servidor MLX, el modelo responde a preguntas factuales a partir de pasajes recuperados, con la mejora medida de 30 a 601 aciertos sobre 1.000 preguntas de SimpleQA. Adecuado porque fue entrenado para ese escenario.
- Chat de atencion al cliente con base documental: el modelo puede gestionar conversaciones multi-turno con contexto largo (hasta 131.072 tokens) y anclar las respuestas en la documentacion corporativa inyectada por el proxy.
- Analisis de documentos extensos en local: en un Mac con Apple Silicon, cargando manuales, informes o expedientes largos que caben en la ventana de contexto, para extraer datos concretos sin enviar contenido a terceros.
- Automatizacion con tool calling: integrar el modelo en un pipeline que consulte APIs o la propia biblioteca mediante function calling, aprovechando el modo thinking para planificar la llamada.
- Asistencia aritmetica y calculos auxiliares: util como modelo de chat para resolver operaciones simples y comprobaciones numericas en entornos de desarrollo.
- Prototipado de aplicaciones RAG en portatiles Mac: investigar y validar flujos de recuperacion con la libreria mlx-lm y el servidor compatible con OpenAI en localhost, sin necesidad de GPU dedicada.
- Educacion y tutelaje sobre temarios: usar la biblioteca como repositorio de material de estudio y que el modelo responda citando los pasajes recuperados.

## Benchmarks y rendimiento

| Benchmark | Resultado con biblioteca | Resultado sin biblioteca |
|---|---|---|
| SimpleQA (1.000 preguntas) | 601/1.000 | 30/1.000 |
| EngramBench (503 preguntas sobre tablas de la biblioteca) | 86,5% | 12,1% |
| AA-Omniscience (200 preguntas dificiles) | 28,0% | 10,5% |

| Fidelidad frente al modelo BF16 (siguiente token) | Chat, codigo y matematicas | WikiText |
|---|---|---|
| MLX 8-bit (esta build) | 99,20% | 97,40% |
| GGUF Q8_0 | 99,18% | 97,20% |
| GGUF Q6_K | 98,92% | 96,74% |
| GGUF Q4_K_M | 97,65% | 92,74% |
| MLX mixed-bit | 96,75% | 90,92% |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- Pesos en 8 bits de 8,87 GB; se requiere un Mac con Apple Silicon y, como minimo, memoria unificada suficiente para pesos mas cache KV del contexto (con 131.072 tokens el consumo de cache puede ser considerable; no se da cifra exacta en la informacion disponible).
- Apto para equipos consumer Apple Silicon (Mac con 16 GB o mas de memoria unificada recomendable para contexto moderado; 32 GB o mas para contexto largo).
- No esta pensado para GPUs NVIDIA o AMD: la build es exclusiva de MLX, por lo que en esa plataforma habria que usar las builds GGUF del autor.
- Despliegue: mlx-lm (`mlx_lm.generate`, `mlx_lm.server`), con servidor compatible con OpenAI en localhost; la biblioteca se sirve mediante el proxy terrabeam, que descarga por defecto una biblioteca de 6,6 GB.
- El modelo usa codigo personalizado (`custom_code`) y requiere mlx-lm >= 0.32.
- Latencia y throughput: no disponibles en la informacion proporcionada. El autor advierte de que hay que mantener los ajustes de muestreo (temp 1.0, top-p 0.95, top-k 20, max-tokens 32768) porque la decodificacion voraz puede provocar bucles de repeticion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Plataforma / formato | Notas |
|---|---|---|---|---|---|
| Moon-Beam 1 8B-A1B MLX 8-bit (este) | 8B totales / ~1B activos | 131.072 | MIT | MLX, Apple Silicon | Optimizado para RAG con biblioteca engram |
| Moon-Beam 1 8B-A1B GGUF | 8B totales / ~1B activos | 131.072 | MIT | GGUF (llama.cpp) | Misma base, con cuantizaciones Q8_0, Q6_K, Q4_K_M |
| Moon-Beam 1.5 8B-A1B Preview | 8B totales / ~1B activos | 131.072 | MIT (segun el repositorio base) | MLX / GGUF | Version posterior con thinking un 31% mas corto y mejoras en swarm y self-check |

No se dispone de datos de benchmarks de modelos alternativos de terceros en la informacion proporcionada para una comparacion numerica.

## Limitaciones y advertencias

- Solo soporta ingles; no hay capacidades multilingues documentadas.
- Es una build en fase de vista previa ("Preview") y el autor ya anuncia una version 1.5 con mejoras; conviene evaluar si conviene migrar.
- El rendimiento factual depende en gran medida de la biblioteca: sin ella, SimpleQA cae a 30/1.000, por lo que no debe desplegarse como modelo de conocimiento cerrado sin recuperacion.
- Riesgo de bucles de repeticion si se usa decodificacion voraz; el autor recomienda fijar temp 1.0, top-p 0.95, top-k 20 y max-tokens 32768.
- El modo thinking esta activado por defecto y consume tokens adicionales; desactivarlo requiere ajustes especificos de plantilla (`enable_thinking: false`).
- Requiere codigo personalizado (`custom_code`) y la libreria mlx-lm, con la restriccion de plataforma Apple Silicon para esta build.
- El recuento de parametros del repositorio figura sin verificar; el tamano de 8B y ~1B activos procede del nombre y de la model card.
- El uso de la biblioteca por defecto implica descargar 6,6 GB adicionales y, si se busca Wikipedia, 33,6 GB mas.
- Licencia MIT: permite uso comercial, pero se recomienda revisar las condiciones de las dependencias (mlx-lm, terrabeam) antes de produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tablinum/Moon-Beam-8B-A1B-MLX-8bit-Preview
- Modelo base (pesos completos): https://huggingface.co/tablinum/Moon-Beam-8B-A1B
- Build GGUF: https://huggingface.co/tablinum/Moon-Beam-8B-A1B-GGUF
- Resultados graduados (stats): https://huggingface.co/tablinum/Moon-Beam-8B-A1B-GGUF/tree/main/stats
- Version 1.5 (Preview): https://huggingface.co/tablinum/Moon-Beam-1.5-8B-A1B-MLX-8bit
- Formatos disponibles de 1.5: https://huggingface.co/tablinum/Moon-Beam-1.5-8B-A1B#available-formats
- Biblioteca de datos: https://huggingface.co/datasets/tablinum/tablinum-3
- Script de evaluacion: https://huggingface.co/datasets/tablinum/tablinum-3/blob/main/code/engram_eval.py
- Repositorio terrabeam: https://github.com/chadstthomas-svg/terrabeam
- Release de terrabeam 0.7.5: https://github.com/chadstthomas-svg/terrabeam/releases/tag/v0.7.5
