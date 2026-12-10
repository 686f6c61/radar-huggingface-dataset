# Xananthium/Qwen3.6-35B-A3B-Hauhau-Aggressive-W8A8-Vision

## Resumen

Xananthium/Qwen3.6-35B-A3B-Hauhau-Aggressive-W8A8-Vision es un checkpoint cuantizado en INT8 (esquema W8A8) publicado por el usuario Xananthium el 6 de octubre de 2026. Se construye sobre el fine-tune comunitario HauhauCS/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive, que a su vez deriva del modelo base Qwen/Qwen3.6-35B-A3B. El modelo conserva la arquitectura MoE de Qwen3.6 con 35.951.822.704 parametros totales (activos no disponibles en la informacion) y una ventana de contexto que el autor configura en 200.000 tokens en su receta de despliegue.

El objetivo del checkpoint no es presentar un modelo nuevo, sino ofrecer una vista nativa INT8 lista para servir con vLLM 0.31.0 mediante un loader propio que adapta el layout de los tensores a los kernels oficiales. Incluye pesos de vision y de MTP (multi-token prediction), y el autor documenta que las proyecciones pequenas, routers, embeddings, cabeza de salida y modulos SSM se mantienen en mayor precision.

Su relevancia es acotada: se trata de un artefacto de evaluacion local (15 descargas, 0 likes en el momento de la consulta) orientado a comparar variantes de cuantizacion sobre dos RTX 3090. La model card remite a un informe externo con pruebas sinteticas de conocimiento y razonamiento en ciberseguridad, no a benchmarks publicos estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (tag `qwen3_5_moe`), con modulos SSM y vision; detalles completos no disponibles |
| Parametros totales | 35.951.822.704 |
| Parametros activos | no disponible |
| Longitud de contexto | 200.000 tokens en la configuracion de vLLM del autor; maximo nativo no disponible |
| Tipos de cuantizacion | INT8 W8A8 (activaciones INT8 dinamicas por token) y vista W8A16 (activaciones BF16); pesos INT8 con escalas por canal |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors con `compressed-tensors`; loader propio para vLLM |

## Arquitectura y entrenamiento

El checkpoint hereda la arquitectura del modelo base Qwen3.6-35B-A3B: un transformer con mezcla de expertos (MoE) que, segun los tags y la model card, incorpora tambien modulos SSM y un codificador de vision, ademas de cabezas MTP para decodificacion especulativa. Los pesos de lenguaje del fine-tune Hauhau se reconstruyeron a partir de un GGUF Q8_K_P antes de exportarse a INT8, mientras que vision y MTP se tomaron del Qwen oficial. Los embeddings, la cabeza de salida, los routers y las proyecciones pequenas o SSM designadas conservan mayor precision.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el fine-tune original. El autor tampoco documenta el proceso de alineacion del modelo base. La innovacion tecnica destacable es el loader `qwen_w8a8_view`, que reordena los tensores INT8 firmados con escalas por canal para que encajen en los kernels nativos de vLLM sin alterar sus valores. La decodificacion especulativa via MTP esta soportada por los pesos, pero el autor indica que no se activo en sus pruebas.

## Capacidades

- Generacion de texto y razonamiento en modo thinking, con parser de razonamiento `qwen3` en vLLM.
- Generacion de codigo, con parser de tool calling `qwen3_coder` y soporte de `--enable-auto-tool-choice`.
- Procesamiento de vision: el checkpoint incluye y conserva los pesos del codificador visual, aunque el autor remite a sus resultados de integracion para validar su comportamiento.
- Tool calling y function calling integrados en el servidor vLLM.
- Razonamiento multi-paso y recuperacion tras fallos de herramientas, evaluados en el informe del autor.
- Contexto largo de hasta 200.000 tokens con cache KV cuantizada en `turboquant_4bit_nc`.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Pesos MTP presentes para decodificacion especulativa, aunque desactivados en la configuracion de referencia.

## Casos de uso

- Evaluacion comparativa de cuantizaciones: el checkpoint sirve para medir la perdida de calidad de un esquema W8A8 frente a BF16 o GGUF Q8 en un MoE de 36.000 millones de parametros, usando el harness publicado por el autor.
- Despliegue local en dos RTX 3090: la receta con `--tensor-parallel-size 2` y cache KV de 4 bits esta pensada para servir el modelo en hardware de consumo con 48 GB de VRAM agregada.
- Asistencia en tareas de ciberseguridad defensiva: el informe del autor evalua conocimiento y razonamiento en ciberseguridad, recuperacion tras herramientas fallidas y consistencia, lo que permite usarlo como banco de pruebas en ese dominio.
- Agentes con tool calling: la integracion con el parser `qwen3_coder` y la eleccion automatica de herramientas permiten construir agentes que invocan APIs o ejecutan comandos en pipelines controlados.
- Analisis de documentos largos: con 200.000 tokens de contexto y cache KV cuantizada, es viable procesar expedientes, logs o bases de codigo extensas en una sola pasada.
- Prototipado de pipelines multimodales: al conservar los pesos de vision, puede emplearse para experimentar con entrada de imagenes y texto en entornos de investigacion, previa validacion de la integracion visual.
- Inferencia con decodificacion especulativa: los pesos MTP permiten activar speculative decoding en despliegues propios para reducir latencia, aunque el autor no reporta metricas de esa configuracion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor incluye pruebas sinteticas propias en `results/precision-comparison.json` y `results/full-round-evaluation.json`, pero advierte explicitamente de que no son puntuaciones de benchmarks de ciberseguridad publicados y de que los artefactos no probados carecen de puntuacion medida. No se reproducen cifras porque no se detallan en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 38,4 GB en safetensors; en inferencia hay que sumar cache KV. Con `turboquant_4bit_nc` y 200.000 tokens de contexto el consumo crece de forma significativa y no esta cuantificado en la informacion.
- Configuracion de referencia del autor: 2 x RTX 3090 (24 GB cada una, 48 GB agregados) con tensor parallelism de 2.
- GPU profesionales: el modelo cabe en una A100 80 GB o H100 80 GB; no se documentan pruebas en esas tarjetas.
- GPU de consumo: no cabe en una unica RTX 4090 de 24 GB en INT8 con contexto largo; requiere al menos dos GPU o reducir contexto y cuantizar mas agresivamente.
- Despliegue: exclusivamente vLLM 0.31.0 con el loader incluido (`--load-format qwen_w8a8_view`). La carga con Transformers generico no esta soportada para esta vista. No se mencionan soporte en llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xananthium/Qwen3.6-35B-A3B-Hauhau-Aggressive-W8A8-Vision | 35,95 B (MoE) | 200.000 configurados | INT8 W8A8 / W8A16 | apache-2.0 | Hugging Face, 15 descargas |
| HauhauCS/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive | 35,95 B (MoE) | no disponible | BF16 original | no disponible | Hugging Face (modelo base) |
| Qwen/Qwen3.6-35B-A3B | 35,95 B (MoE) | no disponible | BF16 original | no disponible | Hugging Face (modelo original) |
| Nemotron Heretic W8A8 | no disponible | no disponible | INT8 W8A8 | no disponible | seleccionado por el autor para despliegue |

La comparativa se limita a la cadena de derivacion del propio checkpoint y a la alternativa elegida en el informe del autor; no se dispone de datos de rendimiento comparables entre ellos.

## Limitaciones y advertencias

- Modelo derivado de un fine-tune "uncensored": puede generar contenido sin los filtros habituales del modelo base, lo que exige controles adicionales en produccion.
- Riesgo de alucinacion no evaluado con benchmarks estandar; las pruebas del autor son sinteticas y de alcance limitado.
- Idiomas soportados no documentados; no se garantiza un comportamiento multilingue uniforme.
- La carga requiere el loader propietario y vLLM 0.31.0; no funciona con Transformers generico ni con otros runners sin conversion previa.
- La integracion de vision debe validarse: el autor remite a resultados especificos y no garantiza paridad con el modelo oficial.
- La decodificacion especulativa MTP no fue activada en las pruebas de referencia; su rendimiento real es desconocido.
- El autor advierte de que las pruebas no son benchmarks de ciberseguridad publicados y de que no se ejecutaron flujos de Kali.
- Trazabilidad de pesos: el lenguaje se reconstruyo desde GGUF Q8_K_P, lo que introduce una fuente intermedia distinta del BF16 original.
- Licencia apache-2.0 declarada, pero el autor indica que se aplican las licencias upstream; conviene verificar las condiciones del modelo base y del fine-tune antes de uso comercial.
- Adopcion muy baja (15 descargas, 0 likes), sin validacion independiente de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Xananthium/Qwen3.6-35B-A3B-Hauhau-Aggressive-W8A8-Vision
- Modelo base del checkpoint: https://huggingface.co/HauhauCS/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive
- Modelo original: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Repositorio de evaluacion: https://github.com/Xananthium/inference-model-evaluation
- Espejo del informe en Hugging Face: https://huggingface.co/datasets/Xananthium/RTX3090-MoE-Cybersecurity-Evaluation
