# nmaroulis/clef-2-nvfp4

## Resumen

Clef-2 NVFP4 es una conversión no oficial a precisión mixta del modelo Cloudflare/clef-2, realizada por el usuario nmaroulis. No es un modelo conversacional: se trata de un modelo de decisión que puntúa las opciones de preguntas tipadas en un único forward pass, devolviendo probabilidades o índices esperados en lugar de texto generado. Su backbone deriva de Qwen/Qwen4-35B-A3B, un transformer de tipo MoE según las etiquetas del repositorio.

La relevancia de esta ficha radica en que documenta un caso de despliegue cuantizado en una única GPU de consumo: el autor reporta ejecución en una RTX 5090 con SGLang, un consumo de unos 26 GiB de VRAM tras las pruebas y una tabla de n-gramas alojada en memoria de host. La conversión emplea ModelOpt NVFP4 con expertos empaquetados y un head conjunto SystemOne que requiere código personalizado.

El checkpoint ocupa 47,1 GB en el repositorio y el autor recomienda reservar unos 44 GiB para la descarga. Es una conversión experimental, no una release upstream de SGLang, y no hay comando verificado de vLLM para este checkpoint. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (etiqueta qwen4_moe), backbone derivado de Qwen/Qwen4-35B-A3B; head conjunto SystemOne para decisión |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 8192 tokens (según el endpoint reportado por el autor) |
| Tipos de cuantizacion | NVFP4 de precisión mixta (ModelOpt), con expertos empaquetados NVFP4 y componentes FP8; etiqueta 8-bit |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 47,1 GB), con código Python personalizado |

## Arquitectura y entrenamiento

El modelo es una conversión de cuantización, no un entrenamiento desde cero. El backbone procede de Qwen/Qwen4-35B-A3B, un transformer con mezcla de expertos según las etiquetas del repositorio (qwen4_moe). Sobre ese backbone se monta un head conjunto SystemOne que permite puntuar opciones de preguntas tipadas en un solo forward pass. El launcher verifica explícitamente 40 capas con 256 expertos NVFP4 empaquetados de ModelOpt en CUDA, lo que confirma la representación cargada, aunque el autor aclara que no se trata de una traza de perfilado a nivel de kernel.

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO, ya que la model card se centra en el proceso de conversión y despliegue. La innovación técnica destacable es el esquema de precisión mixta NVFP4 con expertos empaquetados y una tabla de n-gramas en memoria de host fijada (pinned), lo que permite mantener el consumo de VRAM contenido a costa de requerir al menos 20 GiB de RAM de host solo para esa tabla. El arranque en frío incluye compilación CUDA y autotuning de FlashInfer, que puede tardar varios minutos.

## Capacidades

- Puntuación de decisiones sobre preguntas tipadas: tipos choice (elección entre criterios), noul (probabilidad de verdadero) y score (índice esperado cero-based sobre una lista de criterios).
- Procesamiento multimodal: acepta texto, JSON e imágenes en el endpoint /v1/systemone.
- Respuesta en un único forward pass para todas las preguntas de una petición, sin generación de texto (usage.output_tokens es 0).
- Soporte de estado estructurado en JSON para condicionar las preguntas.
- No es un modelo de chat: no genera texto libre ni mantiene conversaciones multi-turno.
- Capacidades multilingües: no disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible como tal; el modelo está diseñado para clasificación y decisión, no para razonamiento extendido.

## Casos de uso

- Clasificación de documentos financieros: el modelo puede recibir un JSON con el estado de una factura (estado, total, moneda) y responder preguntas tipadas como el estado de pago o si el importe supera un umbral, devolviendo probabilidades calibradas en lugar de texto.
- Enrutamiento de tickets de soporte: con preguntas de tipo choice sobre criterios predefinidos, se puede asignar categoría o prioridad a un ticket en una sola pasada, lo que reduce la latencia frente a un modelo generativo.
- Verificación de contenido visual: dado un estado textual y una imagen, el modelo puede responder preguntas de elección forzada sobre el contenido dominante de la imagen, útil en pipelines de moderación o control de calidad.
- Extracción de rangos numéricos: con preguntas de tipo score sobre listas de rangos, se obtiene el índice esperado del rango que contiene un valor, adecuado para normalizar importes o métricas en sistemas de reporting.
- Decisión binaria con umbral de probabilidad: las preguntas de tipo noul devuelven la probabilidad de verdadero, lo que permite implementar reglas de negocio con umbral configurable en lugar de parsear texto generado.
- Despliegue en una única GPU de consumo: al caber en una RTX 5090 con unos 26 GiB de VRAM tras las pruebas, es viable para prototipos o servicios de baja concurrencia (el launcher limita la concurrencia a cuatro y el pool total a 16 384 tokens).
- Evaluación de opciones en sistemas de recomendación: la puntuación de criterios permite ordenar alternativas predefinidas sin generar explicaciones, lo que simplifica la integración en backends existentes.

## Benchmarks y rendimiento

El autor reporta resultados de rendimiento en caliente sobre una RTX 5090 con SGLang y el endpoint POST /v1/systemone. Cada fila corresponde a una ejecución separada de 100 peticiones cronometradas tras cinco calentamientos por cliente. La tabla de la model card está incompleta en la información proporcionada (solo se incluye la primera fila parcial), por lo que no se pueden reproducir todos los valores.

| Métrica | Valor reportado |
|---|---|
| Coincidencia con BF16 en respuesta top | 354/356 casos (99,44%) |
| Aciertos en tres tareas cortas de clasificación (RTX 5090) | 337/356 |
| Aciertos en tres tareas cortas de clasificación (BF16 en dos DGX Spark) | 335/356 |
| VRAM tras las pruebas | 26 638 MiB de 32 607 MiB |
| Contexto reportado por el endpoint | 8192 tokens |
| Concurrencia máxima del launcher | 4 |
| Pool total de tokens | 16 384 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: unos 26 GiB tras las pruebas en RTX 5090 (26 638 MiB de 32 607 MiB), no es un pico ni un mínimo garantizado.
- RAM de host: al menos 20 GiB solo para la tabla de n-gramas, más espacio para carga, servidor y sistema operativo.
- GPU recomendadas: RTX 5090 (probada por el autor). No se han verificado otras GPU en la información disponible.
- Cabe en GPU de consumo: sí, en RTX 5090 según el autor; no hay datos para otras GPU de consumo.
- Opciones de despliegue: SGLang con el launcher incluido (serve_clef2.py) y la imagen Docker lmsysorg/sglang con digest concreto. No hay comando verificado de vLLM para este checkpoint.
- Latencia y throughput: la model card incluye una tabla de rendimiento en caliente, pero solo se ha proporcionado la primera fila parcial; no se pueden citar cifras completas de latencia mediana, p95, peticiones por segundo ni tokens de entrada por segundo.
- Requisitos de sistema: Linux x86-64, NVIDIA Container Toolkit, driver compatible con CUDA 13, --trust-remote-code y HF_HUB_OFFLINE=1 en el launcher.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nmaroulis/clef-2-nvfp4 | no disponible | 8192 | Modelo de decisión cuantizado NVFP4 | Apache 2.0 | Hugging Face (experimental) |
| Cloudflare/clef-2 | no disponible | no disponible | Modelo de decisión (base) | no disponible | Hugging Face |
| Qwen/Qwen4-35B-A3B | no disponible (MoE, A3B) | no disponible | Modelo generativo MoE | no disponible | Hugging Face |

No se dispone de datos de benchmarks comparativos entre estos modelos en la información proporcionada. La comparativa se limita a la relación de derivación: clef-2-nvfp4 es una conversión cuantizada de Cloudflare/clef-2, cuyo backbone deriva de Qwen/Qwen4-35B-A3B.

## Limitaciones y advertencias

- Es una conversión experimental no oficial, no una release upstream de SGLang; el autor lo indica explícitamente.
- No es un modelo de chat: no genera texto libre y no debe usarse para conversación multi-turno.
- El endpoint /v1/systemone requiere código personalizado y un head conjunto SystemOne; un servidor de chat estándar no funciona.
- El contexto está limitado a 8192 tokens e incluye el esquema y los tokens de imagen; un estado largo puede truncarse.
- La tabla de n-gramas reside en memoria de host fijada y requiere al menos 20 GiB de RAM adicionales; el tamaño del checkpoint (47,1 GB) no equivale al requisito de VRAM.
- El arranque en frío incluye compilación CUDA y autotuning de FlashInfer, que puede tardar varios minutos.
- La concurrencia está limitada a cuatro y el pool total a 16 384 tokens en el launcher incluido.
- No hay comando verificado de vLLM para este checkpoint.
- Riesgo de alucinación: no aplica de la misma forma que en modelos generativos, pero las probabilidades devueltas pueden estar mal calibradas; el autor reporta una coincidencia del 99,44% con BF16 en la respuesta top, no una precisión absoluta.
- Sesgos conocidos: no disponible.
- Restricciones de licencia para uso comercial: licencia Apache 2.0, que permite uso comercial, pero el modelo base y el código personalizado deben revisarse por separado; el autor no ofrece garantías.
- Idiomas soportados: no disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nmaroulis/clef-2-nvfp4
- Modelo base: https://huggingface.co/Cloudflare/clef-2
- Backbone: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Perfil del autor: https://huggingface.co/nmaroulis
- Launcher incluido: serve_clef2.py dentro del repositorio del modelo
- Imagen SGLang referenciada: docker.io/lmsysorg/sglang con digest sha256:1a2931d9cb1e2815cc08b05b9c92a83a0e319ccf9519514dc31ccb2affc8165f
- Papers, blogs o demos adicionales: no disponible
