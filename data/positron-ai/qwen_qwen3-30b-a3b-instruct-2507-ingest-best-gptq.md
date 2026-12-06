# positron-ai/Qwen_Qwen3-30B-A3B-Instruct-2507-ingest-best-gptq

## Resumen

Este repositorio contiene una compilacion cuantizada de Qwen3-30B-A3B-Instruct-2507, un modelo de lenguaje de tipo Mixture of Experts (MoE) desarrollado originalmente por Alibaba Qwen. La version aqui descrita ha sido producida por Positron AI mediante cuantizacion GPTQ de 4 bits, con el objetivo de reducir el espacio en disco (17,5 GB frente a los aproximadamente 61 GB en BF16 del modelo original) y hacer viable su despliegue en GPUs de menor capacidad. El modelo base es la revision instruct de julio de 2025, sin modo de razonamiento explicito, optimizada para conversacion y generacion directa.

El modelo original emplea una arquitectura transformer MoE con 30.532.122.624 parametros totales, de los cuales solo una fraccion se activa por token (la designacion A3B indica aproximadamente 3 mil millones de parametros activos). Esta caracteristica lo situa en un punto interesante: mantiene la calidad de un modelo de 30B mientras su coste computacional por token se aproxima al de un modelo de 3B, lo que se traduce en mayor throughput y menor latencia en inferencia.

La relevancia de esta build concreta reside en su formato: GPTQ 4-bit con group size 64, cuantizacion simetrica, sin desc_act y con un conjunto de calibracion mixto de 256 muestras de 2048 tokens. Es una opcion practica para quienes necesitan ejecutar Qwen3-30B-A3B en entornos con VRAM limitada, aunque el autor no publica metricas de degradacion (KL-divergence, perplejidad), por lo que la evaluacion de calidad queda del lado del usuario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (qwen3_moe) |
| Parametros totales | 30.532.122.624 |
| Parametros activos | Aproximadamente 3 mil millones (designacion A3B); valor exacto por token no disponible |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Qwen3-30B-A3B-Instruct-2507 soporta contexto largo, pero la cifra no se confirma en esta ficha) |
| Tipos de cuantizacion | GPTQ 4-bit (pesos 4 bits, activaciones sin cuantizar, group size 64, simetrica, desc_act false, damp 0.05) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (cuantizados GPTQ), compatible con transformers |
| Parametros del modelo base | 30.532.122.624 totales, MoE |
| Herramientas de cuantizacion | GPTQModel 5.8.0, transformers 4.57.6, torch 2.9.1, CUDA 12.8 |
| Calibracion | Conjunto mixto, 256 muestras, longitud de secuencia 2048 |
| Tamano del repositorio | 17,5 GB |
| Fecha de publicacion | 2026-08-25 |

## Arquitectura y entrenamiento

El modelo base Qwen3-30B-A3B-Instruct-2507 es un transformer con capas de mezcla de expertos: cada bloque feed-forward contiene multiples expertos y un router que selecciona un subconjunto por token, de modo que solo unos 3 mil millones de parametros participan en el calculo de cada token. Esta dispersion reduce el coste de inferencia frente a un denso de 30B, a costa de requerir mantener todos los pesos en memoria. La revision 2507 es una version instruct sin modo de pensamiento, afinada para respuestas directas y uso conversacional.

Sobre el entrenamiento del modelo original no se aportan en esta ficha detalles de numero de tokens, composicion del dataset ni etapas de RLHF o DPO, por lo que esos datos deben consultarse en la model card de Qwen. Respecto a esta build, la innovacion tecnica es la cuantizacion GPTQ: pesos a 4 bits con agrupacion de 64 elementos, cuantizacion simetrica y sin reordenacion de activaciones (desc_act false), calibrada con 256 muestras de 2048 tokens de dominios mixtos. El autor declara explicitamente que no publica metricas de calidad ni de divergencia respecto al modelo original.

## Capacidades

- Generacion de texto conversacional multi-turno, orientada a instrucciones.
- Razonamiento y resolucion de problemas de complejidad media sin cadena de pensamiento explicita (la variante 2507 es instruct pura).
- Generacion y explicacion de codigo, aunque sin datos de benchmarks que lo cuantifiquen en esta build.
- Matematicas y calculo paso a paso a nivel de modelo de 30B.
- Soporte multilingue heredado del modelo base; los idiomas concretos no se detallan en la informacion disponible.
- Compatibilidad con endpoints (tag endpoints_compatible), lo que facilita su integracion en servicios de inferencia tipo API.
- No se confirma en esta ficha soporte de tool calling, function calling, agentes multi-paso, vision ni audio; debe verificarse en la documentacion del modelo base.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede mantener conversaciones multi-turno con contexto amplio y respuestas directas, y su naturaleza MoE reduce el coste por token frente a un denso de 30B en despliegues con muchas peticiones concurrentes.
- Generacion de codigo en pipelines internos: util para autocompletado, explicacion de fragmentos y generacion de tests en herramientas de desarrollo, siempre que se valide la calidad de la version 4-bit en el dominio concreto.
- Asistentes de documentacion tecnica: redaccion y resumen de manuales, changelogs y guias a partir de contexto largo, aprovechando la ventana de contexto del modelo base.
- Procesamiento por lotes en GPU de gama alta para investigacion: clasificacion, extraccion y reescritura de grandes volumenes de texto con un solo modelo de 17,5 GB en disco.
- Despliegue en servidores con una sola GPU de 24 GB: la cuantizacion 4-bit permite cargar el modelo en tarjetas como RTX 4090 o L40S, algo inviable en BF16.
- Prototipado rapido de aplicaciones conversacionales: al ser compatible con transformers y con endpoints, se puede integrar en frameworks de servido sin conversiones adicionales.
- Evaluacion comparativa de cuantizaciones: util como referencia GPTQ frente a otras builds (AWQ, GGUF) del mismo modelo base para medir degradacion en tareas propias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se reportan metricas de rendimiento ni de calidad (ni KL-divergence, ni accuracy, ni perplejidad) y que las validaciones se gestionan internamente en Positron AI.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 17-19 GB solo para pesos en 4-bit, mas overhead de activaciones y cache KV; con contexto largo, el consumo puede superar los 24 GB.
- GPU recomendadas: A100 40/80 GB, H100, L40S 48 GB para produccion con contexto amplio; RTX 4090 24 GB o RTX 6000 Ada para uso individual con contexto moderado.
- Cabe en GPU de consumo: si, en RTX 4090 24 GB con contexto limitado y batch pequeno; en tarjetas de 16 GB no es viable sin offloading a CPU.
- Opciones de despliegue: transformers con kernels GPTQ, vLLM (soporte GPTQ), TGI y Text Generation WebUI; llama.cpp y Ollama no aplican directamente a este formato GPTQ, requeririan una build GGUF equivalente.
- Latencia y throughput: no disponibles; al ser MoE con unos 3B parametros activos, se espera un throughput por token notablemente superior al de un denso de 30B, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| positron-ai/Qwen_Qwen3-30B-A3B-Instruct-2507-ingest-best-gptq | 30,5B | ~3B | No disponible | Apache 2.0 | GPTQ 4-bit | Sin metricas publicadas |
| Qwen/Qwen3-30B-A3B-Instruct-2507 (original) | 30,5B | ~3B | No disponible | Apache 2.0 | BF16 safetensors | Referencia de calidad; ~61 GB en disco |
| Otras builds cuantizadas del mismo base (AWQ, GGUF) | 30,5B | ~3B | No disponible | Apache 2.0 | AWQ / GGUF | Alternativas de formato; comparar degradacion |
| Modelos densos de ~30B (familia Qwen3-32B) | ~32B | 32B | No disponible | Apache 2.0 | safetensors | Mayor coste por token, sin dispersion MoE |

## Limitaciones y advertencias

- No se publican metricas de degradacion por cuantizacion; la calidad real de esta build 4-bit frente al BF16 debe validarse en el caso de uso concreto.
- Riesgo de alucinacion inherente a los modelos de lenguaje, agravado en dominios especializados sin datos de evaluacion disponibles.
- Idiomas soportados no documentados en esta ficha; verificar en la model card del modelo base antes de desplegar en produccion multilingue.
- La licencia Apache 2.0 del modelo base se mantiene, pero el autor recuerda que las restricciones de uso originales siguen aplicandose; revisar el LICENSE del repositorio de Qwen.
- El formato GPTQ limita las opciones de despliegue: no es directamente compatible con llama.cpp u Ollama, que requieren GGUF.
- El consumo de VRAM con contexto largo puede exceder los 24 GB aunque los pesos ocupen unos 17,5 GB, por la cache KV y las activaciones.
- Modelo con 0 likes y 79 descargas en el momento de la consulta: comunidad de validacion muy reducida, sin retroalimentacion publica sobre su comportamiento.
- La fecha de creacion indicada (2026) debe tratarse con cautela; verificar la procedencia del artefacto antes de usarlo en entornos criticos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/positron-ai/Qwen_Qwen3-30B-A3B-Instruct-2507-ingest-best-gptq
- Modelo base: https://huggingface.co/Qwen/Qwen3-30B-A3B-Instruct-2507
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3-30B-A3B-Instruct-2507/blob/main/LICENSE
- GPTQModel (herramienta de cuantizacion): https://github.com/ModelCloud/GPTQModel
