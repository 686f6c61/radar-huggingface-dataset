# Xylolabs/Qwen2.5-14B-Instruct-1M-Tensix-BFP8

## Resumen

Qwen2.5-14B-Instruct-1M-Tensix-BFP8 es una cuantizacion del modelo Qwen2.5-14B-Instruct-1M de Alibaba Qwen, adaptada por Xylolabs para su ejecucion sobre aceleradores NPU de Tenstorrent (arquitectura Tensix). El modelo base es un transformer decoder-only de 14.770.033.664 parametros con una ventana de contexto extendida hasta 1 millon de tokens, disenado para tareas de generacion de texto, razonamiento e instrucciones de largo alcance. Esta version concreta aplica cuantizacion en bloque de punto flotante (block floating point, BFP) con formato bfloat8_b en las capas de atencion y MLP, manteniendo el resto de pesos en bf16.

La relevancia de esta ficha radica en que no se trata de un modelo nuevo, sino de un artefacto de despliegue orientado a hardware especifico. Xylolabs publica dos variantes en el mismo repositorio: BFP8 (17,154 GB empaquetados, KL medio de 0,00197 frente a BF16) y BFP4 (13,756 GB, KL medio de 0,07850). La variante BFP8 es la que corresponde a este ID y ofrece una degradacion de calidad muy contenida respecto al modelo original en bf16, lo que la hace atractiva para inferencia en produccion sobre Tenstorrent.

El modelo conserva la licencia Apache 2.0 del modelo base y esta pensado para entornos que ya dispongan de toolchain tt-metal, ttnn o tt-forge. No obstante, la model card solo declara soporte de idioma ingles, y el repositorio incluye scripts de empaquetado y verificacion especificos para Tensix (`pack_tensix.py`, `verify_grid.py`), lo que limita su uso fuera de ese ecosistema.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5), cuantizado en block floating point para Tensix |
| Parametros totales | 14.770.033.664 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | hasta 1.000.000 tokens (heredada del modelo base Qwen2.5-14B-Instruct-1M) |
| Tipos de cuantizacion | bfloat8_b (BFP8) en atencion y MLP; bf16 en el resto. Variante BFP4 disponible en el mismo repo: bfloat4_b en MLP gate/up, bfloat8_b en atencion y MLP down |
| Idiomas soportados | en (segun model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con metadatos `quant4.json` e index de shards), mas scripts de empaquetado para ttnn |
| Tamano del repo | 56,0 GB |
| Tamano empaquetado BFP8 | 17,154 GB |
| Tamano empaquetado BFP4 | 13,756 GB |
| KL medio a BF16 (BFP8) | 0,00197 |
| KL medio a BF16 (BFP4) | 0,07850 |
| Libreria declarada | transformers |
| Hardware objetivo | Tenstorrent Tensix (tt-metal, ttnn, tt-forge) |

## Arquitectura y entrenamiento

El modelo base Qwen2.5-14B-Instruct-1M es un transformer decoder-only denso de aproximadamente 14,77 mil millones de parametros, entrenado por el equipo Qwen y documentado en el informe tecnico arXiv:2501.15383. La variante 1M extiende la ventana de contexto hasta 1 millon de tokens mediante tecnicas de escalado de contexto (la model card cita el blog "Qwen2.5-1M: Deploy Your Own Qwen with Context Length up to 1M Tokens"). El modelo original incorpora ajuste por instrucciones, aunque la model card de esta cuantizacion no detalla la composicion exacta del dataset de entrenamiento ni si se aplico RLHF o DPO; esos datos deben consultarse en la documentacion del modelo base.

La innovacion tecnica de esta publicacion no esta en el entrenamiento, sino en la cuantizacion. Xylolabs aplica block floating point (BFP) sobre los pesos: en la variante BFP8, las capas de atencion y MLP se almacenan en bfloat8_b (bloques con exponente compartido y mantisa de 8 bits), mientras que el resto de tensores permanece en bf16. En BFP4, las proyecciones gate y up del MLP usan bfloat4_b y las proyecciones de atencion y down del MLP usan bfloat8_b. La evaluacion de la degradacion se realiza mediante divergencia KL sobre 16.184 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano), lo que proporciona una medida cuantitativa del impacto de la cuantizacion. El repositorio incluye utilidades (`pack_tensix.py`, `verify_grid.py`) para empaquetar las matrices en formato ttnn y verificar el round-trip de los valores empaquetados.

## Capacidades

- Generacion de texto e instrucciones en ingles, heredadas del modelo Qwen2.5-14B-Instruct-1M.
- Razonamiento de largo alcance gracias a la ventana de contexto de hasta 1 millon de tokens del modelo base.
- Generacion de codigo y matematicas (capacidades propias de la familia Qwen2.5-Instruct, no verificadas especificamente en esta cuantizacion).
- Soporte de tool calling y function calling heredado del modelo base (no documentado de forma explicita en la model card de la cuantizacion).
- Capacidades de agente y razonamiento multi-paso, sujetas a la calidad preservada tras la cuantizacion BFP8.
- Inferencia sobre NPU Tenstorrent Tensix mediante ttnn, con conversion directa de tensores a `ttnn.bfloat8_b` y layout TILE.
- Verificacion de integridad de pesos empaquetados mediante scripts incluidos.
- No se declaran capacidades de vision, audio ni modo thinking en la informacion disponible.

## Casos de uso

- Despliegue en infraestructura Tenstorrent: el caso de uso principal es ejecutar Qwen2.5-14B-Instruct-1M sobre NPU Tensix, aprovechando el empaquetado BFP8 para reducir huella de memoria a 17,154 GB frente a los ~29,5 GB en bf16, con una degradacion de KL de solo 0,00197.
- Procesamiento de documentos largos: con contexto de hasta 1M tokens, el modelo puede ingerir libros completos, expedientes o bases de codigo y responder preguntas sobre ellos en una sola pasada, siempre que el backend soporte la longitud efectiva de contexto.
- Generacion asistida de codigo en pipelines internos: integrable via transformers o ttnn en flujos de CI/CD para revision, autocompletado o generacion de tests, con la ventaja de ejecutarse en hardware de bajo consumo energetico como Tensix.
- Atencion al cliente multi-turno: la ventana de contexto extendida permite mantener historiales de conversacion muy largos sin truncamiento, util en soporte tecnico especializado.
- Analisis de repositorios y documentacion tecnica: resumen y extraccion de informacion de grandes volumenes de texto en ingles, idioma declarado por la model card.
- Investigacion en cuantizacion: el par BFP4/BFP8 con metricas KL publicadas sirve como referencia para estudiar el impacto de block floating point en modelos de 14B, comparando la relacion tamano-calidad entre ambas variantes.
- Prototipado en entornos con aceleradores Tenstorrent: los scripts `pack_tensix.py` y `verify_grid.py` permiten validar el pipeline de empaquetado antes de desplegar en produccion.

## Benchmarks y rendimiento

La model card solo publica metricas de divergencia KL respecto a BF16, no resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.). Se presentan los datos disponibles:

| Variante | Formatos | Tamano empaquetado (GB) | KL medio a BF16 |
|---|---|---|---|
| BFP8 | Atencion y MLP en bfloat8_b; resto bf16 | 17,154 | 0,00197 |
| BFP4 | MLP gate/up en bfloat4_b; atencion y MLP down en bfloat8_b; resto bf16 | 13,756 | 0,07850 |

La KL se calcula sobre 16.184 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano). No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia BFP8: ~17,2 GB de pesos empaquetados, mas overhead de activaciones y cache KV; con contexto de 1M tokens la cache KV crece de forma significativa y puede superar la capacidad de una sola GPU consumer.
- VRAM estimada para BFP4: ~13,8 GB de pesos empaquetados, mas overhead.
- GPU recomendadas para la variante transformers: A100 40/80 GB, H100, o GPUs consumer de 24 GB (RTX 3090/4090) para contextos moderados; para contexto completo de 1M se requiere hardware de mayor capacidad o tecnicas de atencion eficiente.
- Hardware objetivo principal: NPU Tenstorrent Tensix (tt-metal, ttnn, tt-forge). El modelo esta disenado para ejecutarse en esta plataforma, no en GPU convencionales como fin ultimo.
- Cabe en GPU consumer: la variante BFP8 (17,2 GB) entra en RTX 4090 (24 GB) para contextos cortos; BFP4 (13,8 GB) deja mas margen.
- Opciones de despliegue: transformers (con `device_map="auto"` y dtype bfloat16), ttnn para Tensix, scripts `pack_tensix.py` y `verify_grid.py`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / hardware | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen2.5-14B-Instruct-1M-Tensix-BFP8 (este) | 14,77B | 1M | Apache 2.0 | safetensors BFP8, Tensix | KL 0,00197 vs BF16 |
| Qwen/Qwen2.5-14B-Instruct-1M (base) | 14,77B | 1M | Apache 2.0 | safetensors bf16 | Referencia de calidad; ~29,5 GB en bf16 |
| Xylolabs BFP4 (misma familia) | 14,77B | 1M | Apache 2.0 | safetensors BFP4, Tensix | 13,756 GB, KL 0,07850 |
| Qwen2.5-14B-Instruct (sin 1M) | 14,77B | 32K (tipico) | Apache 2.0 | safetensors bf16 | Menor contexto, mismo tamano |

No se dispone de datos de benchmarks de tareas para comparar rendimiento funcional con alternativas; la comparacion se limita a tamano, contexto, licencia y metricas KL.

## Limitaciones y advertencias

- La model card solo declara soporte de idioma ingles; el modelo base Qwen2.5 es multilingue, pero esta cuantizacion no garantiza calidad fuera del ingles.
- La cuantizacion BFP8 introduce una degradacion medible (KL 0,00197) que, aunque baja, puede acumularse en tareas de razonamiento largo o generacion de codigo; conviene validar en el caso de uso concreto.
- La variante BFP4 tiene una KL de 0,07850, sustancialmente mayor; no es recomendable para tareas sensibles a la precision sin evaluacion previa.
- El modelo esta disenado para Tensix; su uso en GPU convencionales es posible via transformers pero no es el objetivo declarado y puede no aprovechar el formato BFP de forma nativa.
- La ventana de 1M tokens implica un coste de cache KV muy elevado; en la practica el contexto efectivo dependera del hardware y del backend.
- Riesgo de alucinacion inherente a los modelos de lenguaje de 14B, no mitigado por la cuantizacion.
- Sesgos heredados del modelo base Qwen2.5, no evaluados en esta publicacion.
- Licencia Apache 2.0 permite uso comercial, pero deben respetarse las condiciones del modelo base y los avisos del archivo NOTICE.
- El repositorio tiene un numero muy bajo de descargas (165) y cero likes en el momento de la consulta; no hay evidencia de validacion independiente de la calidad en produccion.
- La model card no documenta soporte de tool calling, agentes ni modo thinking para esta cuantizacion especifica.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-14B-Instruct-1M-Tensix-BFP8
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-14B-Instruct-1M
- Repositorio de codigo: https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog Qwen2.5-1M: https://qwenlm.github.io/blog/qwen2.5-1m/
- Informe tecnico Qwen2.5-1M (arXiv): https://arxiv.org/abs/2501.15383
- Documentacion Tenstorrent: https://docs.tenstorrent.com
- Benchmarks del autor: https://huggingface.co/Xylolabs/Qwen2.5-14B-Instruct-1M-Tensix-BFP8/blob/main/BENCHMARKS.md
