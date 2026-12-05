# Xylolabs/Qwen2.5-14B-Instruct-Tensix-BFP8

## Resumen

Qwen2.5-14B-Instruct-Tensix-BFP8 es una version cuantizada del modelo Qwen2.5-14B-Instruct de Alibaba Qwen, redistribuida por Xylolabs para su ejecucion en aceleradores NPU Tenstorrent Tensix. El modelo base es un transformer denso de 14.770.033.664 parametros (14,77 mil millones) entrenado originalmente por el equipo Qwen y publicado bajo licencia Apache 2.0. Esta variante aplica cuantizacion de bloque en coma flotante (block floating point, BFP) en formatos bfloat8_b y bfloat4_b, que son los formatos nativos de las matrices Tensix de Tenstorrent.

La relevancia de esta ficha radica en que no se trata de un modelo nuevo, sino de un artefacto de despliegue: los pesos estan empaquetados para que tt-metal y tt-transformers puedan cargarlos directamente en hardware Tenstorrent (por ejemplo, tarjetas Grayskull, Wormhole o Blackhole) sin conversion adicional. El repositorio incluye dos carpetas, `bfp8/` y `bfp4/`, con distintos compromisos entre tamano y fidelidad numerica respecto a BF16, ademas de scripts de empaquetado y verificacion (`pack_tensix.py`, `verify_grid.py`).

El modelo conserva las capacidades del Qwen2.5-14B-Instruct original (generacion de texto, razonamiento, codigo, matematicas, tool calling y contexto largo de 32.768 tokens nativos, extensible a 131.072), pero con una degradacion controlada medida en divergencia KL frente a BF16. Es relevante ahora porque permite desplegar un modelo de 14B en hardware no-GPU con un coste de memoria reducido (13,7-17,2 GB empaquetados frente a 29,5 GB en BF16) y con metricas de fidelidad publicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso decoder-only (Qwen2.5), con RoPE y atencion causal estandar |
| Parametros totales | 14.770.033.664 (14,77 mil millones) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens nativos en el modelo base; extensible a 131.072 con YaRN (segun Qwen2.5); no confirmado en esta variante cuantizada |
| Tipos de cuantizacion | Block floating point: bfloat8_b (BFP8) y bfloat4_b (BFP4); mezcla con bf16 en capas no cuantizadas |
| Idiomas soportados | La model card declara `en`; el modelo base Qwen2.5 soporta multilingue (chino, ingles, espanol, frances, portugues, aleman, italiano, ruso, japones, coreano, vietnamita, arabe, etc.), aunque esta variante solo declara ingles |
| Licencia | Apache 2.0 (heredada del modelo base) |
| Formato de pesos | safetensors (empaquetados para tt-metal/ttnn), con metadatos `quant4.json` y `model.safetensors.index.json` |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen2.5-14B-Instruct: un transformer decoder-only denso con atencion causal, normalizacion RMSNorm, activacion SwiGLU en las capas MLP, embeddings atados (tied embeddings) y RoPE para codificacion posicional. El modelo base fue entrenado por el equipo Qwen con un corpus multilingue de aproximadamente 18 billones de tokens (segun el informe tecnico de Qwen2.5), seguido de fases de ajuste supervisado (SFT) y optimizacion por preferencias humanas (RLHF/DPO) para obtener la version Instruct. No se dispone de detalles adicionales sobre la composicion exacta del dataset en la informacion proporcionada.

La innovacion de esta variante no esta en el entrenamiento sino en la cuantizacion post-entrenamiento: Xylolabs aplica un esquema de block floating point (BFP) que agrupa valores en bloques con un exponente compartido, lo que encaja con la unidad de computo Tensix de Tenstorrent. La carpeta `bfp8/` cuantiza atencion y MLP a bfloat8_b manteniendo el resto en bf16, con una divergencia KL media de 0,00248 frente a BF16 sobre 16.104 posiciones de texto en ingles y coreano. La carpeta `bfp4/` es mas agresiva: cuantiza gate y up del MLP a bfloat4_b, atencion y down del MLP a bfloat8_b, con KL media de 0,10044. El repositorio incluye scripts para empaquetar matrices en formato Tensix y verificar el round-trip numerico contra torch.

## Capacidades

- Generacion de texto y conversacion multi-turno con plantilla de chat (`apply_chat_template`).
- Razonamiento y matematicas de nivel medio-alto, heredado del Qwen2.5-14B-Instruct.
- Generacion de codigo en multiples lenguajes, con soporte para instrucciones complejas.
- Tool calling y function calling (el modelo base Qwen2.5-Instruct soporta formato JSON estructurado y llamadas a herramientas).
- Razonamiento multi-paso y uso como agente en pipelines.
- Capacidades multilingues del modelo base (aunque esta variante solo declara `en` en la model card).
- Contexto largo de 32.768 tokens nativos, util para documentos extensos y conversaciones largas.
- No incluye vision, audio ni modo thinking explicito (es un modelo Instruct estandar, no un modelo de razonamiento con etiquetas think).
- Ejecutable en hardware Tenstorrent Tensix mediante tt-metal v0.81.1 y tt-transformers con `--use_hf_rope`.

## Casos de uso

- Despliegue en aceleradores Tenstorrent: el caso principal. Cargar la carpeta `bfp8/` en una NPU Tensix mediante tt-metal y tt-transformers permite servir el modelo sin GPU, reduciendo el consumo energetico y el coste por token en entornos con hardware Tenstorrent disponible.
- Atencion al cliente automatizada: con 32.768 tokens de contexto nativo, el modelo puede gestionar conversaciones multi-turno largas y mantener el hilo de historiales extensos, adecuado para soporte tecnico o asistencia en dominios con documentacion larga.
- Generacion de codigo en produccion: el modelo base soporta tool calling y puede integrarse en pipelines de CI/CD para sugerir parches, generar tests o revisar diffs, siempre que el hardware de destino sea Tensix o se use la version BF16 en GPU.
- Procesamiento de documentos largos: resumen y extraccion de informacion de contratos, informes o articulos que quepan en la ventana de contexto, con la ventaja de memoria reducida de la cuantizacion BFP8.
- Evaluacion de fidelidad de cuantizacion: la carpeta `bfp4/` sirve como banco de pruebas para medir el impacto de la cuantizacion agresiva (KL 0,10044) frente a BFP8 (0,00248) en tareas reales, util para investigadores que estudien tecnicas de compresion.
- Asistente de razonamiento y matematicas en entornos con restricciones de memoria: al ocupar 17,2 GB en BFP8 (frente a 29,5 GB en BF16), cabe en aceleradores con DRAM limitada donde el modelo completo no entraria.
- Prototipado de agentes con tool calling: el modelo puede orquestar llamadas a APIs y encadenar pasos, aprovechando el formato de chat de Qwen2.5 y su soporte de JSON estructurado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible para esta variante cuantizada. La model card solo proporciona metricas de fidelidad de cuantizacion (divergencia KL frente a BF16):

| Formato | Tamano empaquetado (GB) | KL media a BF16 |
|---|---|---|
| `bfp4/` | 13,756 | 0,10044 |
| `bfp8/` | 17,154 | 0,00248 |
| BF16 (base) | 29,54 | 0 |
| Q4_K_M (llama.cpp) | 8,988 | 0,0923 |

La KL se midio sobre 16.104 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano). Como referencia, BFP8 se situa muy por debajo de Q4_K_M en divergencia (0,00248 frente a 0,0923), mientras que BFP4 queda en un orden similar a Q4_K_M (0,10044 frente a 0,0923) con mayor tamano empaquetado (13,756 GB frente a 8,988 GB).

## Requisitos de hardware

- VRAM/DRAM estimada: 13,756 GB para `bfp4/` y 17,154 GB para `bfp8/` (tamanos empaquetados); en BF16 serian 29,54 GB.
- Hardware objetivo: NPUs Tenstorrent Tensix (Grayskull, Wormhole, Blackhole segun disponibilidad de tt-metal v0.81.1). No esta pensado para GPU convencional, aunque los pesos safetensors pueden cargarse en transformers con `dtype="bfloat16"` y `device_map="auto"` para inspeccion o ejecucion en GPU.
- GPU consumer: no es el objetivo; para GPU se recomienda usar el modelo base Qwen2.5-14B-Instruct en cuantizaciones GGUF/AWQ/GPTQ. En una RTX 4090 (24 GB) el BF16 no cabe completo; BFP8 empaquetado no es directamente compatible con CUDA sin conversion.
- Opciones de despliegue: tt-metal v0.81.1 + tt-transformers (comando de ejemplo en la model card con `pytest models/tt_transformers/demo/simple_text_demo.py`), transformers estandar para carga BF16, y scripts `pack_tensix.py` / `verify_grid.py` para empaquetado y verificacion.
- Latencia y throughput: no disponibles en la informacion proporcionada. La model card menciona un demo de rendimiento con `batch-1` pero no publica cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen2.5-14B-Instruct-Tensix-BFP8 (este) | 14,77B | 32.768 nativo | BFP8/BFP4 para Tensix | Apache 2.0 | Hugging Face, 168 descargas |
| Qwen/Qwen2.5-14B-Instruct (base) | 14,77B | 32.768 nativo (131.072 con YaRN) | BF16, GPTQ, AWQ, GGUF (comunidad) | Apache 2.0 | Hugging Face, muy popular |
| Qwen/Qwen2.5-14B-Instruct-GGUF (Q4_K_M) | 14,77B | 32.768 | Q4_K_M (8,988 GB, KL 0,0923) | Apache 2.0 | Hugging Face |
| Mistral-Nemo-Instruct-2407 | 12B | 128.000 | BF16, GGUF | Apache 2.0 | Hugging Face |

La comparativa directa mas justa es contra el modelo base en BF16 y contra la cuantizacion Q4_K_M de llama.cpp: este artefacto ofrece mejor fidelidad que Q4_K_M en BFP8 (KL 0,00248 frente a 0,0923) a costa de mayor tamano (17,2 GB frente a 9,0 GB), y esta atado al hardware Tensix. Frente a Mistral-Nemo, el contexto nativo es menor (32.768 frente a 128.000), aunque Qwen2.5 lo extiende con YaRN.

## Limitaciones y advertencias

- La cuantizacion BFP4 introduce una divergencia KL notable (0,10044) frente a BF16; para tareas sensibles a precision (matematicas, codigo critico) se recomienda BFP8 o BF16.
- El modelo esta empaquetado para Tensix; no es directamente compatible con CUDA, vLLM, llama.cpp u Ollama sin conversion. La carga en transformers funciona en BF16 pero pierde la ventaja de memoria.
- La model card declara solo ingles (`en`), aunque el modelo base es multilingue; el rendimiento en otros idiomas tras la cuantizacion no esta verificado.
- Riesgo de alucinacion inherente al modelo base Qwen2.5-14B-Instruct; la cuantizacion puede amplificarlo en BFP4.
- Sesgos conocidos del modelo base (sesgos de genero, culturales y de dominio) no documentados especificamente en esta variante.
- La licencia Apache 2.0 permite uso comercial, pero se debe conservar el aviso `NOTICE` con los cambios de Xylolabs.
- Dependencia de versiones concretas: tt-metal v0.81.1 y flag `--use_hf_rope`; versiones distintas pueden romper la carga.
- El repositorio tiene 56 GB en total (incluye ambas carpetas y BF16); descargar solo la carpeta deseada con `--include`.
- No hay benchmarks de tareas publicados para esta variante; la evaluacion debe hacerse por cuenta del usuario.
- Fecha de creacion del repositorio (2026-11-11) y actualizacion (2026-12-04) segun metadatos de Hugging Face.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-14B-Instruct-Tensix-BFP8
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-14B-Instruct
- Repositorio de codigo (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion Tenstorrent: https://docs.tenstorrent.com
- tt-metal (v0.81.1): https://github.com/tenstorrent/tt-metal
- Blog Qwen2.5: https://qwenlm.github.io/blog/qwen2.5/
- Paper Qwen2 (arXiv:2407.10671): https://arxiv.org/abs/2407.10671
- Assets de Xylolabs: https://raw.githubusercontent.com/XylolabsInc/tensix-bfp-gptq/main/assets/xylolabs-lockup.svg
