# Slavik2009/duetto-coder-qwen36-reap

## Resumen

Duetto Coder es una version podada y cuantizada del modelo MoE Qwen/Qwen3.6-35B-A3B, publicada por el usuario Slavik2009 como parte del proyecto Duetto Code Engine. Se ha eliminado el 25 % de los expertos de cada capa MoE mediante el criterio REAP (Lasby et al., 2025) y el resultado se ha cuantizado a Q4_K_M en formato GGUF para su uso con llama.cpp. El objetivo declarado es disponer de un modelo de programacion que quepa integramente en una RTX 3090 Ti (24 GB) con margen de memoria para el contexto.

La poda reduce el peso de 20,5 GB a 16,0 GB (26.602.304.128 parametros segun los metadatos del Hub). El autor reporta una diferencia de -0,14 puntos porcentuales en una bateria de 717 tareas de codigo frente al Q4_K_M sin podar, con un intervalo de confianza del 95 % de [-1,81; +1,39], aceptado bajo una regla de no inferioridad pre-registrada de -3 pp. Es relevante ahora porque demuestra que la poda estructurada de expertos en modelos MoE de ~35B puede reducir el peso un 22 % sin perdida medible apreciable en tareas de programacion, aunque con caveats importantes (solo texto, evaluacion limitada a codigo, coincidencia con datos de entrenamiento potencial en LiveCodeBench v6).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) derivada de Qwen3.6-35B-A3B, con 25 % de expertos podados por capa |
| Parametros totales | 26.602.304.128 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la model card (el ejemplo de ejecucion usa `-c 16384`) |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | en, ru (etiquetas del Hub); la model card no detalla cobertura |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (15.991.912.736 bytes, 16,0 GB) |

## Arquitectura y entrenamiento

El modelo base es Qwen/Qwen3.6-35B-A3B, una arquitectura MoE de aproximadamente 35B parametros totales y 3B activos (segun la nomenclatura del modelo base). Sobre ese modelo se aplico un pipeline de poda estructurada en tres pasos documentados por el autor: (1) calibracion con 800 ejemplos (seed 42) compuestos por 45 % codigo, 35 % tareas de nivel repositorio (SWE) y 20 % llamadas a herramientas, con 64 ejemplos reservados; (2) puntuacion de expertos mediante REAP, donde la importancia de cada experto se calcula como peso del router multiplicado por la norma de salida del experto, promediado sobre la calibracion; (3) eliminacion del 25 % de expertos menos importantes en cada capa, recorte del router a los expertos restantes y cuantizacion Q4_K_M.

No se ha realizado entrenamiento adicional ni fine-tuning: es una derivada por poda y cuantizacion. El autor reporta que la perplejidad aumenta un 2,3 % respecto al original (PPL(Q)/PPL(base) = 1,0228 ± 0,0037) y que la coincidencia del token mas probable es del 94,0 %. La divergencia KL media frente al original es de 0,130 (99 % KL de 3,31) con calibracion reservada, frente a 0,322 de una poda aleatoria del 25 % y 0,121 de una seleccion por frecuencia (que el autor no evaluo en tests, por lo que no se demuestra superioridad de REAP).

## Capacidades

- Generacion de texto y codigo en modo conversacional.
- Razonamiento sobre tareas de programacion (HumanEval, MBPP, LiveCodeBench v6).
- Soporte de tool calling / function calling: evaluado en 58 tareas con 89,66 % de acierto, identico al modelo sin podar.
- Capacidades multilingues limitadas a en y ru segun las etiquetas del Hub.
- Modo de razonamiento: la evaluacion se realizo sin modo de pensamiento ("без режима размышлений"); no se documenta si el modelo conserva las etiquetas think del base.
- Solo texto: el modelo base es multimodal (image-text-to-text), pero esta derivada no incluye proyector visual.

## Casos de uso

- Autocompletado y generacion de codigo en local: el modelo cabe en una RTX 3090 Ti con 17,2 GiB de pico de memoria, lo que permite ejecutar un asistente de programacion en una estacion de trabajo sin GPU de datacenter.
- Integracion en pipelines de CI/CD mediante `llama-server` expuesto en localhost: el servidor GGUF permite servir el modelo con API compatible con endpoints y usarlo para revision de codigo o generacion de tests.
- Agentes de programacion con tool calling: el modelo mantiene el 89,66 % de acierto en llamadas a herramientas del base, por lo que es apto para agentes que invocan funciones en tareas de codigo.
- Asistencia en tareas de nivel repositorio (SWE): la calibracion incluyo un 35 % de ejemplos SWE, lo que orienta la poda hacia este tipo de tareas.
- Despliegue con contexto extendido en una sola GPU: el ejemplo de ejecucion usa `-c 16384`, adecuado para analisis de archivos y diffs de tamano medio.
- Prototipado de aplicaciones de codigo en entornos con restricciones de memoria: la reduccion de 20,5 GB a 16,0 GB facilita el despliegue en GPUs consumer de 24 GB.
- Uso en entornos con requisitos de licencia permisiva: Apache-2.0 permite uso comercial y modificaciones, siempre que se respete la atribucion al proyecto Qwen.

## Benchmarks y rendimiento

Evaluacion del autor sobre 717 tareas de codigo, una generacion codiciosa, sin modo de razonamiento, bootstrap emparejado (10.000, seed 42). Comparativa entre el Q4_K_M original (`ggml-org/Qwen3.6-35B-A3B-GGUF`, revision `52f9f9b8052fb9c8b69bba4a95eda0f319ac3d2a`) y la version podada:

| Conjunto | Tareas | Original | Podada | Diferencia (pp) | IC 95 % | Victorias / derrotas |
|---|---:|---:|---:|---:|---|---|
| HumanEval | 164 | 93,29 % | 90,85 % | -2,44 | [-5,49; 0,00] | 1 / 5 |
| MBPP | 378 | 77,25 % | 78,31 % | +1,06 | [-1,06; +3,17] | 10 / 6 |
| LiveCodeBench v6 | 175 | 37,71 % | 37,14 % | -0,57 | [-4,57; +3,43] | 6 / 7 |
| Total (sin herramientas) | 717 | 71,27 % (511) | 71,13 % (510) | -0,14 | [-1,81; +1,39] | 17 / 18 |
| Llamada a herramientas | 58 | 89,66 % | 89,66 % | 0,00 | [-6,90; +6,90] | 2 / 2 |

Metricas de fidelidad al modelo original (calibracion reservada):

| Variante | KL media | 99 % KL |
|---|---:|---:|
| Seleccion por frecuencia -25 % | 0,121 | 2,78 |
| REAP -25 % (esta version) | 0,130 | 3,31 |
| REAP -37,5 % | 0,183 | 4,68 |
| REAP -50 % | 0,243 | 5,77 |
| Poda aleatoria -25 % | 0,322 | 6,13 |

Rendimiento medido por el autor con llama.cpp b13375 en RTX 3090 Ti (`llama-bench`, 3 repeticiones): lectura de prompt ~6.400 tok/s (512 y 2048), generacion 169 tok/s (128 tokens, un flujo), pico de memoria 17,2 GiB. El autor indica que el contexto largo y las peticiones en paralelo estan pendientes de medir.

## Requisitos de hardware

- VRAM estimada: 17,2 GiB de pico en RTX 3090 Ti con Q4_K_M y contexto de 16K segun el autor.
- GPU recomendadas: RTX 3090 Ti (24 GB) es el objetivo declarado; cualquier GPU con >= 24 GB (RTX 4090, A10, L4) deberia caber. No se han publicado medidas en A100, H100 ni GPUs consumer de 16 GB.
- Cabe en GPU consumer: si, en RTX 3090, 3090 Ti y 4090 (24 GB). En GPUs de 16 GB no hay datos; el peso del archivo es de 16,0 GB, por lo que previsiblemente no cabria con contexto.
- Opciones de despliegue: llama.cpp (`llama-server`, `llama-bench`), y por extension cualquier runtime compatible con GGUF (Ollama, LM Studio, llama-cpp-python). No hay datos de vLLM ni TGI para esta derivada.
- Latencia y throughput: 169 tok/s de generacion y ~6.400 tok/s de lectura de prompt en RTX 3090 Ti con llama.cpp b13375.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en codigo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Duetto Coder (esta ficha) | 26,6B (metadatos Hub) | no disponible (ejemplo con 16K) | 71,13 % en 717 tareas (autor) | Apache-2.0 | GGUF en HF, repo privado segun el autor |
| Qwen3.6-35B-A3B (base) | ~35B totales, ~3B activos | no disponible | 71,27 % en las mismas 717 tareas | Apache-2.0 | GGUF en `ggml-org/Qwen3.6-35B-A3B-GGUF` |
| Qwen3.6-35B-A3B Q4_K_M (base cuantizado) | 20,5 GB de pesos | no disponible | 71,27 % en las mismas 717 tareas | Apache-2.0 | GGUF en HF |

No se dispone de datos en la informacion proporcionada para comparar con otros modelos MoE podados o de tamano similar fuera de la familia Qwen3.6.

## Limitaciones y advertencias

- Ausencia de diferencia significativa no equivale a igualdad demostrada: en HumanEval la caida es de -2,44 pp con 5 derrotas y 1 victoria, en el limite del criterio.
- En LiveCodeBench v6 aproximadamente la mitad de las respuestas se truncaron en el limite de 4096 tokens, por lo que la puntuacion esta subestimada en ambos modelos.
- La seleccion por frecuencia obtuvo menor KL que REAP, pero no se evaluo en tests: la superioridad de REAP no esta demostrada.
- Las tareas de LiveCodeBench v6 son de 2025 y el modelo base es de 2026, por lo que pudo haberlas visto durante el entrenamiento (riesgo de contaminacion).
- Solo texto: se ha eliminado el proyector visual del modelo base multimodal, por lo que no admite imagenes.
- La calibracion se hizo sobre codigo, SWE y llamadas a herramientas: el rendimiento fuera de programacion no se ha evaluado.
- El repositorio es privado segun la model card; las descargas y likes en el Hub son 0 en el momento de la consulta.
- No se han medido contexto largo ni peticiones concurrentes; los datos de velocidad son preliminares.
- Al ser una derivada modificada (expertos eliminados, router recortado, cuantizacion), la atribucion a Qwen team / Alibaba es obligatoria bajo Apache-2.0.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Slavik2009/duetto-coder-qwen36-reap
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- GGUF de referencia del base: https://huggingface.co/ggml-org/Qwen3.6-35B-A3B-GGUF
- Paper REAP (Lasby et al., 2025): https://arxiv.org/abs/2510.13999
