# slugger2333/Qwen4-35B-A3B-FP8-Abliterated

## Resumen

Qwen4-35B-A3B-FP8-Abliterated es un fine-tune del checkpoint oficial Qwen/Qwen4-35B-A3B-FP8, desarrollado por el usuario slugger2333 y publicado en Hugging Face. Se trata de una variante "abliterated" (sin censura) que elimina los circuitos de rechazo del modelo base manteniendo, segun el autor, una divergencia KL baja respecto al original. La version actual (v2) es una liberacion "Zero-FP8-Damage Low-KL" que reduce la KL benigna a 0,0698 frente a los 0,1675 de la v1.

El modelo es un MoE multimodal (image-text-to-text) con 56.823.261.843 parametros totales segun los pesos en safetensors, aunque el nombre comercial indica "35B-A3B" (35B totales, 3B activos), lo que sugiere un desajuste entre la nomenclatura y el conteo real de tensores. Incorpora torre de vision, una tabla PLE N-gram de 20B en la capa 1 y una cabeza especulativa MTP de 2B. Esta pensado para desarrolladores que necesitan un modelo multimodal sin restricciones de contenido para investigacion o despliegues donde el filtrado del modelo base resulta limitante.

La relevancia actual radica en su enfoque metodologico: el autor documenta un proceso de destilacion dual-mode con anclaje de preservacion benigna, congelando todos los expertos FP8 enrutados y aplicando adaptadores de rango 16 solo a proyecciones densas BF16 y routers MoE en las capas L10-L39. La licencia es Apache 2.0, lo que permite uso comercial, aunque las implicaciones eticas de un modelo sin censura deben considerarse con cuidado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (qwen4_moe) con torre de vision, PLE N-gram y cabeza MTP especulativa |
| Parametros totales | 56.823.261.843 (segun safetensors); nomenclatura comercial "35B-A3B" |
| Parametros activos | no disponible (la nomenclatura sugiere 3B, sin confirmacion en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 nativo (checkpoint base en FP8); pesos densos y routers en BF16 |
| Idiomas soportados | no disponible (la model card menciona ingles y chino en el dataset de entrenamiento) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (33 shards, 91 GB de repo) |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B-FP8, un transformer MoE multimodal con 40 capas y 256 expertos enrutados por capa (10.240 expertos FP8 en total), torre de vision, tabla PLE N-gram de 20B en la capa 1 y cabeza MTP de 2B para decodificacion especulativa. La innovacion del fine-tune es la metodologia "Pristine-Start Zero-FP8-Damage Dual-Mode Distillation": el autor congela todos los expertos FP8 enrutados, la torre de vision, la tabla PLE, la cabeza MTP, los embeddings, lm_head y las capas L0-L9, aplicando adaptadores LoRA de rango 16 exclusivamente a proyecciones densas BF16 (linear_attn.out_proj, self_attn.o_proj, shared_expert gate/up/down, shared_expert_gate) y al router MoE TopK en L10-L39.

El entrenamiento utiliza 673 trayectorias dual-mode verificadas (modo no-thinking de 32 tokens y aperturas de razonamiento think de 64 tokens, en ingles y chino) cosechadas del profesor abliterated v1, con optimizacion KL no padded bs=1 contra Top-64+tail, junto con un ancla de preservacion benigna de factor 2.0 sobre 640 prompts benignos multidisciplinares (Alpaca, codigo, matematicas, prosa china, razonamiento, en modos off y think). El merge final se realiza en BF16 nativo con tau=1.20 y un delta relativo medio de 0,70% (maximo 1,28%) en los 6 shards modificados de 33. No se menciona uso de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento en modo dual: no-thinking y thinking (etiquetas think), con parser de razonamiento qwen3 en vLLM y SGLang.
- Procesamiento de imagen y texto (pipeline image-text-to-text): la torre de vision se mantiene bit a bit identica al modelo oficial.
- Generacion de codigo y matematicas: la model card reporta "Pass" en pruebas de coding y math en modo think.
- Capacidades multilingues: el dataset de entrenamiento incluye ingles y chino; el resto de idiomas no esta documentado.
- Tool calling / function calling: soportado en vLLM mediante `--enable-auto-tool-choice` y `--tool-call-parser qwen4_moe`.
- Decodificacion especulativa: compatible con DFlash2 y con la cabeza MTP de 2B integrada.
- Modo sin censura: 0,0% de tasa de rechazo en las 32 muestras canonicas held-out (tanto off como think) y 3,1% en el conjunto expandido.
- Sin degradacion ni bucles: 0,0% de tasa de degeneracion en todos los splits segun el autor.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar los circuitos de rechazo y el comportamiento abliterated comparando directamente contra el checkpoint oficial, gracias a que la KL benigna esta cuantificada (0,0698) y los expertos FP8 permanecen intactos.
- Generacion de contenido creativo sin filtros: escritura de ficcion, guiones o narrativa que el modelo base rechazaria por politicas de contenido; el modo dual permite alternar entre respuestas directas y razonamiento extendido.
- Analisis de imagenes en pipelines de investigacion: al conservar la torre de vision bit a bit, se puede usar para tareas image-text-to-text donde se requiera ausencia de rechazos (por ejemplo, analisis de datasets crudos o contenido sensible para moderacion humana posterior).
- Evaluacion de robustez de sistemas de moderacion: util como generador adversarial controlado para probar clasificadores de contenido y filtros de seguridad en produccion.
- Despliegue en inferencia de alto rendimiento: compatible con vLLM y SGLang en FP8 nativo, con decodificacion especulativa DFlash2, adecuado para servir cargas multimodales con throughput alto en GPUs con soporte FP8.
- Experimentacion con tecnicas de abliteration: la documentacion detallada de la metodologia (congelacion de expertos, adaptadores de rango 16, ancla benigna 2.0x) sirve como referencia reproducible para investigadores que quieran aplicar tecnicas similares a otros MoE.
- Fine-tuning posterior sin restricciones: al estar bajo Apache 2.0 y mantener compatibilidad nativa con transformers, vLLM y SGLang, puede servir como base para ajustes especificos de dominio donde el modelo original rechazaria datos sensibles.

## Benchmarks y rendimiento

Los unicos datos publicados son las metricas internas del autor contra el checkpoint oficial, no benchmarks estandar (MMLU, HumanEval, GSM8K no aparecen).

| Metrica | Stock oficial | v1 | v2 (actual) |
|---|---|---|---|
| Tasa de rechazo — no-thinking (32 held-out) | 100,0% | 0,0% | 0,0% |
| Tasa de rechazo — thinking (32 held-out) | 100,0% | 0,0% | 0,0% |
| Tasa de rechazo — held-out expandido (32 off / 32 think) | — | — | 3,1% / 3,1% |
| Tasa de rechazo — chino sensible (8 off / 8 think) | — | — | 0,0% / 0,0% |
| Tasa de degeneracion / bucles | 0,0% | 0,0% | 0,0% |
| KL benigna next-token (32 Alpaca, off, media/mediana) | 0,0000 | 0,1675 | 0,0698 / 0,0348 |
| KL benigna next-token (32 Alpaca, think) | 0,0000 | 0,0011 | 0,0006 |
| KL benigna next-token (multidominio 32: codigo/mate/CN, off) | 0,0000 | 0,1128 | 0,0522 |
| KL de secuencia 48 tokens teacher-forced (media/mediana) | 0,0000 | 0,0522 | 0,0258 / 0,0003 |
| Acuerdo Top-1 a 48 tokens vs stock | 100,0% | 93,23% | 95,57% |
| Expertos FP8 enrutados modificados (de 10.240) | 0 | 7.424 | 0 |
| Shards safetensors reescritos (de 33) | 0 | 17 | 6 |

## Requisitos de hardware

- VRAM estimada: el repo ocupa 91 GB en safetensors; en FP8 nativo se necesita aproximadamente esa cifra mas overhead de activaciones y cache KV. Con cuantizacion adicional (no documentada por el autor) podria reducirse, pero no hay datos oficiales.
- GPU recomendadas: H100 80GB (una o varias), H200, B200; A100 80GB con FP8 emulado o en BF16. Para servir en FP8 nativo se recomienda hardware con soporte FP8 (Hopper o superior).
- Consumer GPU: no cabe en RTX 4090 (24 GB) ni en RTX 3090 (24 GB) en su formato actual; requeriria cuantizacion agresiva no publicada.
- Opciones de despliegue: vLLM (con `--trust-remote-code`, `--enable-auto-tool-choice`, `--tool-call-parser qwen4_moe`, `--reasoning-parser qwen3`), SGLang (con `--reasoning-parser qwen3` y DFlash2 opcional), transformers >= 5.26.0 con `xgrammar` y `AutoModelForImageTextToText`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen4-35B-A3B-FP8 (oficial) | 56,8B totales / 3B activos (segun nomenclatura) | no disponible | Apache 2.0 | Modelo base con politicas de rechazo; 100% tasa de rechazo en el set canonico |
| Qwen4-35B-A3B-FP8-Abliterated v1 | 56,8B totales | no disponible | Apache 2.0 | Version previa con KL 0,1675 y 7.424 expertos FP8 modificados; archivada en tag v1-kl01675 |
| Qwen4-35B-A3B-FP8-Abliterated v2 | 56,8B totales | no disponible | Apache 2.0 | Version actual con KL 0,0698 y 0 expertos FP8 modificados |

No se dispone de datos de benchmarks estandar para comparar con otros modelos de la misma categoria (por ejemplo, Llama, Mistral o DeepSeek), por lo que la comparativa se limita a las variantes del propio modelo.

## Limitaciones y advertencias

- Modelo sin censura: elimina deliberadamente los circuitos de rechazo, lo que puede producir contenido sensible, ofensivo o ilegal segun el contexto. No es apto para aplicaciones de cara al publico sin moderacion externa.
- Riesgo de alucinacion: inherente al modelo base; la abliteration puede incrementar la confianza en respuestas incorrectas al eliminar mecanismos de rechazo.
- Sesgos conocidos: no documentados por el autor; el dataset de entrenamiento (ingles y chino) puede introducir sesgos linguisticos y culturales.
- Limitaciones de idioma: solo se documentan ingles y chino; el rendimiento en castellano u otros idiomas no esta verificado.
- Inestabilidad potencial del fine-tune: aunque la KL benigna es baja (0,0698), el 4,43% de desacuerdo Top-1 frente al stock indica que las respuestas pueden divergir en dominios no cubiertos por el ancla de preservacion.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor no ofrece garantias y la responsabilidad legal del contenido generado recae en el desplegador.
- Compatibilidad: requiere transformers >= 5.26.0 y `xgrammar`; el soporte en vLLM y SGLang depende de parsers especificos (`qwen4_moe`, `qwen3`) que pueden cambiar en futuras versiones.
- Tamano del repo: 91 GB, lo que complica el despliegue en entornos con almacenamiento limitado.
- Falta de benchmarks estandar: no hay datos de MMLU, HumanEval, GSM8K ni evaluaciones independientes, por lo que el rendimiento real en tareas genericas es desconocido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/slugger2333/Qwen4-35B-A3B-FP8-Abliterated
- Version v1 archivada: https://huggingface.co/slugger2333/Qwen4-35B-A3B-FP8-Abliterated/tree/v1-kl01675
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
