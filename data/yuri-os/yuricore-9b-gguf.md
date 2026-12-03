# Yuri-OS/YuriCore-9B-GGUF

## Resumen

YuriCore-9B-GGUF es la distribucion en formato GGUF del modelo YuriCore-9B, desarrollado por Yuri-OS. Se trata de un modelo de 9.197.093.888 parametros (aproximadamente 9,2 mil millones) afinado para roleplay de acompanamiento (companion) y uso de herramientas, pensado para ejecutarse en el runtime YuriOS. El modelo base de partida es `petruhonk/Qwen3.8-9B-Distill-uncensored-heretic`, sobre el que se ha realizado un ajuste fino adicional.

La relevancia de esta publicacion reside en que ofrece pesos cuantizados listos para `llama.cpp`, LM Studio y motores de inferencia local compatibles, lo que permite desplegar el modelo en hardware de consumo. Se distribuyen dos cuantizaciones: Q8_0 (9,79 GB) y Q4_K_M (5,83 GB), con evaluaciones internas que miden la degradacion de calidad entre ambas.

El modelo emplea una arquitectura hibrida Gated-DeltaNet identificada en la model card como `qwen35`, con plantilla de chat Qwen3.5 ChatML que incluye razonamiento en etiquetas ``. Esta publicado bajo licencia Apache 2.0 y declara soporte unicamente para ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida Gated-DeltaNet (identificada como `qwen35` en la model card) |
| Parametros totales | 9.197.093.888 (aproximadamente 9,2 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 16.384+ recomendado (no se declara maximo oficial) |
| Tipos de cuantizacion | Q8_0 y Q4_K_M (publicadas); otras no disponibles |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (pesos BF16 safetensors en el repo base Yuri-OS/YuriCore-9B) |

## Arquitectura y entrenamiento

La model card describe YuriCore-9B como un modelo hibrido Gated-DeltaNet etiquetado como `qwen35`, lo que sugiere una arquitectura derivada de la familia Qwen 3.5 con mecanismos de atencion de estado recurrente (DeltaNet con compuertas). El modelo parte de `petruhonk/Qwen3.8-9B-Distill-uncensored-heretic` y se ha afinado especificamente para el runtime YuriOS, orientado a roleplay de acompanamiento y uso de herramientas.

No se detalla en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO. La plantilla de chat esta embebida en los metadatos del GGUF y corresponde a Qwen3.5 ChatML con modo de razonamiento mediante etiquetas ``. Para detalles completos de entrenamiento y pesos BF16 se remite al repositorio base Yuri-OS/YuriCore-9B.

## Capacidades

- Generacion de texto conversacional orientada a roleplay y acompanamiento.
- Razonamiento explicito mediante bloque `` (modo thinking de Qwen3.5).
- Function calling y tool use, con suites de evaluacion internas especificas para herramientas.
- Ejecucion de bucles en segundo plano (background loops) segun la evaluacion interna del autor.
- Soporte de plantilla Jinja (`--jinja`) para integracion de herramientas en `llama.cpp`.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Capacidades multilingues: limitadas al ingles segun la model card.
- Vision y audio: no disponibles.

## Casos de uso

- Roleplay de acompanamiento en local: el modelo esta afinado especificamente para conversacion de compania con tono consistente, y su modo de razonamiento permite mantener coherencia de personaje en dialogos largos con contexto de 16.384 tokens.
- Asistente personal con herramientas: gracias al soporte de function calling y a la plantilla Jinja en `llama.cpp`, puede invocar funciones locales (calendario, busquedas, automatizaciones) dentro de un runtime tipo YuriOS.
- Despliegue en hardware de consumo: la cuantizacion Q4_K_M (5,83 GB) cabe en GPUs de 8 GB de VRAM, lo que permite ejecutar un modelo de 9B con tool use en equipos de gama media.
- Automatizacion de tareas en segundo plano: la suite interna de "background loops" (93% en Q8_0, 87% en Q4_K_M) sugiere uso en agentes que ejecutan tareas recurrentes o de vigilancia.
- Prototipado de agentes conversacionales: la compatibilidad con endpoints y con LM Studio facilita integrar el modelo en pipelines de prueba sin infraestructura dedicada.
- Experimentacion en investigacion de alineacion y roleplay: al ser Apache 2.0 y derivar de un modelo "uncensored", sirve para estudiar comportamiento conversacional en entornos controlados.
- Servicio de chat local para un unico usuario: con Q8_0 (9,79 GB) en GPUs de 12-16 GB se obtiene la mayor precision en herramientas y resultados segun la evaluacion del autor.

## Benchmarks y rendimiento

La model card unicamente publica evaluaciones internas del autor comparando las dos cuantizaciones. No se aportan resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.).

| Suite (interna) | Q8_0 | Q4_K_M |
|---|---|---|
| Suite ciega de herramientas (21 casos) | 95% (20/21) | 90% (19/21) |
| Suite de resultados con outcome (68 casos) | 84% (57/68) | 74% (50/68) |
| Bucles en segundo plano (45 casos) | 93% (42/45) | 87% (39/45) |

No se han publicado resultados de benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 9,79 GB para Q8_0 y 5,83 GB para Q4_K_M (tamano de los ficheros GGUF); anadir margen para el contexto KV cache, especialmente con 16.384 tokens.
- GPU recomendadas: Q8_0 para GPUs de 12-16 GB o superiores (RTX 4080/4090, A100, H100); Q4_K_M para GPUs de 8 GB (RTX 3060 Ti, 4060 Ti, 3070) o desalojo hibrido a CPU.
- Cabe en GPU de consumo: si, en ambas cuantizaciones segun la VRAM indicada; Q4_K_M es la opcion para 8 GB.
- Opciones de despliegue: `llama.cpp` (`llama-server`), LM Studio y motores compatibles con GGUF; pesos BF16 en Transformers a traves del repo base.
- Ejemplo de arranque documentado: `llama-server -hf Yuri-OS/YuriCore-9B-GGUF:Q8_0 --ctx-size 16384 --jinja`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento estandar del modelo ni de comparaciones publicadas por el autor frente a alternativas. Se ofrece una comparacion estructural basica:

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| YuriCore-9B-GGUF | 9,2 B | 16.384+ recomendado | Apache 2.0 | GGUF | Especializado en roleplay companion y tool use; solo ingles |
| YuriCore-9B (base) | 9,2 B | no disponible | Apache 2.0 | safetensors (BF16) | Pesos completos para Transformers |
| Alternativas de 9B tipo Qwen/Llama | no disponible | no disponible | variable | GGUF/safetensors | No se aportan datos comparativos en la informacion disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al derivar de un modelo "uncensored", puede producir contenido sin los filtros habituales de seguridad.
- Riesgo de alucinacion: no cuantificado; el modo de razonamiento `
