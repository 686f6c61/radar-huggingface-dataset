# shima-ai/Tamaki-3B-INT4

## Resumen

Tamaki-3B-INT4 es la variante cuantizada a 4 bits del modelo de razonamiento Tamaki-3B v1.0, desarrollado por Shima AI a partir de Nanbeige/Nanbeige4.3-3B. Se distribuye como checkpoint NF4 de doble cuantización con computo en BF16 mediante bitsandbytes (3,43 GiB en disco y 3,47 GiB de VRAM), orientado a inferencia en GPU de consumo.

El modelo resuelve uno de los cuellos de botella del modelo base: la cache KV de 44 capas logicas en bucle. Tamaki reduce esa cache 4,4 veces (de 24,75 GiB a 5,68 GiB en q4_0 a 512K de contexto) combinando atencion de ventana deslizante (W=4096, S=256), comparticion de KV entre bucles y destilacion on-policy anti-colapso, seguida de LoRA-GRPO entrenado en una unica RTX 5060 Ti de 16 GB.

Su relevancia actual radica en que acerca capacidades de razonamiento y contexto largo (evaluado hasta 128K) a hardware asequible, a costa de un rendimiento inferior al del modelo base completo, lo que lo posiciona en la frontera Pareto de modelos de razonamiento compactos de 3 a 4B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atencion de ventana deslizante y comparticion de KV entre bucles (loop-KV sharing); configuracion `10G_loopshare_8KV` |
| Parametros totales | No disponible de forma verificada; el recuento de parametros es sin verificar y no debe inferirse el tamano de pesos a partir de el |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | Hasta 512K segun la cache KV disenada; evaluado en inferencia real hasta 128K (RULER) |
| Tipos de cuantizacion | INT4 / NF4 con doble cuantizacion y computo BF16 (bitsandbytes) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria transformers, `trust_remote_code=True`) |

## Arquitectura y entrenamiento

El modelo parte de Nanbeige4.3-3B, un transformer de 44 capas logicas en bucle. Sobre esa base, Tamaki v1.0 aplica una cache KV híbrida con 10 slots globales unicos (`[1, 2, 6, 8, 9, 10, 11, 15, 38, 39]`), 23 slots de ventana deslizante (W=4096, S=256) y 11 slots compartidos entre bucles (`Loop 1 ← Loop 0`), lo que reduce el consumo de cache KV de 24,75 GiB a 5,68 GiB en q4_0 a 512K de contexto.

El entrenamiento se estructura en tres fases. Las etapas 1 y 2 realizan autodestilacion offline y online a partir de una cache de profesor Top-32, produciendo la iteracion S2v2 (50/50 de validez JSON/XML, RULER 91,7%). La etapa 3A v2 aplica destilacion on-policy con 15M de tokens totales y receta anti-colapso: Teacher Top-K Local Support Matching (K=64), hibrido rKL/fKL (`fkl_weight=0.20`), `trunc_weight=0.0`, `unclosed_weight=0.25`, enmascarado de colas de repeticion y Muon con momento cero. La fase 3B ejecuta BF16 LoRA-GRPO (rango 32, 47,9M de parametros entrenables, `G=8`, `B=4`, secuencia 8208, 144 pasos y 6,01M de tokens de rollout), con pico de 14,1/16,3 GiB de VRAM en una RTX 5060 Ti.

## Capacidades

- Generacion de texto conversacional con modo de razonamiento (thinking mode) y plantilla de chat aplicada con `apply_chat_template`.
- Razonamiento matematico y cientifico de multiples pasos, evaluado en GPQA-Diamond y AIME 2026.
- Contexto largo real: resultados RULER del 100,0% a 32K, 86,7% a 64K y 100,0% a 128K.
- Destilacion y datos fuente de la familiaridad con salidas estructuradas JSON/XML (50/50 en S2v2).
- Capacidades de codigo y uso de herramientas en roadmap (v1.1 plantea recompensas verificables de coding agentico y tool-use), no disponibles de forma consolidada en esta version.
- Multilingue limitado al ingles.

## Casos de uso

- Analisis de documentos extensos en una sola pasada: el modelo mantiene 128K de contexto funcional (100% en RULER 128K) y reduce la cache KV 4,4 veces, lo que permite procesar novelas, informes o expedientes en una RTX 5060 Ti de 16 GB sin fragmentar la entrada.
- Agente de investigacion con multiples iteraciones: los slots de ventana deslizante y comparticion entre bucles mantienen el contexto de trabajo en conversaciones largas, adecuado para pipelines con encadenamiento de pasos y memoria de largo plazo.
- Generacion y validacion de salidas estructuradas JSON/XML: la muestra de destilacion reporta un 50/50 de validez en ambos formatos, util para extraccion de campos y respuestas de API.
- Asistente de resolucion de problemas matematicos y cientificos en local: el thinking mode con T=0.6, top_p=0.95 y top_k=20 obtiene 66,67% en AIME 2026 y 69,53% en GPQA-Diamond sobre respuestas completadas, util para tutorizacion offline sin nube.
- Prototipado en estaciones de trabajo con GPU de consumo: requiere solo 3,47 GiB de VRAM para los pesos cuantizados NF4 mas la cache KV, por lo que cabe en tarjetas de 8 GB junto con contexto medio.
- Evaluacion de tecnicas de compresion de cache KV en investigacion: la configuracion `10G_loopshare_8KV` con slots documentados sirve como referencia reproducible para estudiar comparticion de KV en modelos en bucle.
- Sumarizacion de trazas largas y logs: el preset de contexto largo y la cache reducida permiten procesar trazas de sistemas sin troceado agresivo.

## Benchmarks y rendimiento

Resultados reportados en la model card (modo thinking, T=0.6, top_p=0.95, top_k=20, con topes estrictos de finalizacion: GPQA-198 a 16K y AIME-30 a 48K):

| Modelo | Parametros | KV @ 512K (q4_0) | GPQA-Diamond | AIME 2026 | RULER (32K / 64K / 128K) |
|---|---:|---:|---:|---:|---:|
| Nanbeige4.3-3B (base) | 3B | 24,75 GiB (44G) | 89,40% | 95,08% | No disponible |
| Spark X2.6-4B | 4B | No disponible | 77,10% | 89,30% | No disponible |
| MiniCPM5-2B | 2B | No disponible | 70,20% | 86,50% | No disponible |
| Qwen3-4B-Thinking-2507 | 4B | No disponible | 65,80% | 81,30% (AIME25) | No disponible |
| LFM3-1.7B | 1,7B | No disponible | 63,37% | 68,33% | No disponible |
| Tamaki-3B v1.0 (raw, con topes) | 3B | 5,68 GiB (10G) | 57,07% (113/198 a 16K) | 33,33% (10/30 a 48K) | 100,0% / 86,7% / 100,0% (media 95,6%) |
| Tamaki-3B v1.0 (solo finalizadas) | 3B | 5,68 GiB (10G) | 69,53% (89/128; 35,4% truncados) | 66,67% (10/15; 50,0% truncados) | 100,0% / 86,7% / 100,0% (media 95,6%) |

Notas de los resultados: RULER se evaluo a longitudes tokenizadas reales de 32.768, 65.536 y 131.072 con 5 ensayos por tarea (43/45 = 95,6%); la version de 128K corrio en BF16 completo en una RTX 5060 Ti de 16 GB. En un seguimiento parcial de AIME a 128K sobre 7 items truncados, un item (indice 5) se resolvio en 4.001 tokens, mientras que ninguno de los 6 restantes por encima de 48K recupero la respuesta correcta.

Velocidad de decodificacion local reportada en la model card (RTX 5060 Ti 16 GB, BF16, 512 prompt + 256 generacion): B=1 con 26,8 tok/s y 8,37 GiB; B=4 con 93,7 tok/s y 10,08 GiB; B=8 con 163,6 tok/s y 12,39 GiB. Estas cifras corresponden al modelo en BF16, no a la variante INT4.

## Requisitos de hardware

- Pesos de la variante INT4: 3,43 GiB en disco y 3,47 GiB de VRAM, segun la model card; la VRAM total sera pesos mas cache KV mas overhead del framework.
- Cache KV: 5,68 GiB en q4_0 a 512K de contexto con la configuracion `10G_loopshare_8KV`.
- GPU recomendadas: cualquier GPU con bitsandbytes y BF16; en inferencia BF16 la model card documenta una RTX 5060 Ti de 16 GB con un pico de 13,26 GiB para B=1 y 128K.
- Consumo en GPU de consumo: la variante INT4 cabe en tarjetas de 8 GB para contexto medio y en 16 GB con contexto largo; el entrenamiento LoRA-GRPO del modelo base se realizo con pico de 14,1/16,3 GiB en una RTX 5060 Ti.
- Opciones de despliegue: transformers con `bitsandbytes` y `accelerate` (quickstart oficial); las conversiones GGUF, Ollama y vLLM no se documentan en la informacion disponible.
- Rendimiento: 26,8 tok/s (B=1), 93,7 tok/s (B=4) y 163,6 tok/s (B=8) con BF16 en RTX 5060 Ti; no hay cifras de throughput específicas para INT4.

## Comparativa con modelos similares

| Aspecto | Tamaki-3B-INT4 | Nanbeige4.3-3B (base) | Qwen3-4B-Thinking-2507 | Spark X2.6-4B |
|---|---|---|---|---|
| Parametros | 3B | 3B | 4B | 4B |
| Contexto | Hasta 512K (RULER hasta 128K) | 44 capas logicas, contexto largo | No disponible | No disponible |
| Cache KV @ 512K | 5,68 GiB (10G) | 24,75 GiB (44G) | No disponible | No disponible |
| GPQA-Diamond | 57,07% (raw) / 69,53% (finalizadas) | 89,40% | 65,80% | 77,10% |
| AIME | 33,33% raw / 66,67% finalizadas (2026) | 95,08% | 81,30% (AIME25) | 89,30% |
| Cuantizacion | INT4 / NF4 disponible | No disponible | No disponible | No disponible |
| Licencia | Apache-2.0 | No disponible | No disponible | No disponible |

Tamaki prioriza la eficiencia de cache KV (4,4 veces menor que su modelo base) y el rendimiento en contexto largo, sacrificando puntuacion en GPQA y AIME frente al Nanbeige4.3-3B sin comprimir.

## Limitaciones y advertencias

- El autor indica explicitamente que no reclama paridad con el modelo base de 44 capas logicas; el rendimiento bruto en razonamiento es inferior.
- Truncamiento elevado con topes estrictos: 35,4% en GPQA-198 a 16K y 50,0% en AIME-30 a 48K, lo que hunde las puntuaciones "raw".
- Los benchmarks de la model card corresponden al modelo en BF16; no se documentan evaluaciones especificas de esta variante INT4, por lo que el impacto de la cuantizacion a 4 bits en calidad no esta cuantificado.
- Solo idioma ingles; no se reportan capacidades multilingues.
- Requiere `trust_remote_code=True` y `bitsandbytes`, con el riesgo de seguridad y portabilidad que implican las dependencias de codigo personalizado.
- Licencia Apache-2.0: permite uso comercial, pero conviene verificar la licencia del modelo base Nanbeige4.3-3B al redistribuir derivados.
- Riesgo de alucinacion no medido en la informacion disponible; los resultados de AIME con respuestas truncadas sugieren inconsistencias en cadenas de razonamiento largas.
- Comunidad y ecosistema muy reducidos: 11 descargas y 0 likes en el momento de la consulta, con fecha de creacion el 24 de diciembre de 2026.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shima-ai/Tamaki-3B-INT4
- Variante BF16: https://huggingface.co/shima-ai/Tamaki-3B
- Variante FP8: https://huggingface.co/shima-ai/Tamaki-3B-FP8
- Variante NVFP4: https://huggingface.co/shima-ai/Tamaki-3B-NVFP4
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Modelo de referencia: https://huggingface.co/Qwen/Qwen3-4B-Thinking-2507
