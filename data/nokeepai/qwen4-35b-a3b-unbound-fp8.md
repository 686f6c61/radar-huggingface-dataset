# nokeepai/Qwen4-35B-A3B-Unbound-FP8

## Resumen

Qwen4-35B-A3B-Unbound-FP8 es una cuantizacion en FP8 de Qwen4-35B-A3B-Unbound, un modelo derivado del Qwen4-35B-A3B oficial de Alibaba y publicado por nokeep labs (usuario nokeepai en Hugging Face). El modelo base ha sido sometido a un proceso de "abliteration" (eliminacion de capas de rechazo) y post-entrenamiento orientado a rol, narrativa y uso sin restricciones de contenido, manteniendo las capacidades multimodales (image-text-to-text) y el cabezal especulativo MTP identificado como `1207`.

La arquitectura es un transformer MoE con 56.823.261.843 parametros totales en safetensors (etiquetado comercialmente como 35B-A3B, es decir, ~35B de parametros con ~3B activos por token), con 256 expertos enrutados distribuidos en 40 capas, atencion hibrida con Gated DeltaNet lineal, shared experts, hyper-connections y una tabla PLE (probabilistic lookup embedding) n-gram. Esta version FP8 emplea el esquema oficial block-wise `[128, 128]` con `float8_e4m3fn` y escalas `weight_scale_inv` en FP32, replicando el layout exacto de Qwen/Qwen4-35B-A3B-FP8 para ser drop-in en vLLM y SGLang.

Es relevante ahora porque reduce el peso de 106 GB (BF16) a 60,17 GB, permitiendo inferencia en una sola GPU de 80-96 GB (H100, H200, RTX PRO 6000) o en configuraciones multi-GPU mas modestas (2x48 GB, 4x24 GB), conservando vision, contexto de hasta 131.072 tokens en la configuracion de ejemplo y decodificacion especulativa MTP. La licencia Apache 2.0 facilita su uso comercial, aunque el autor advierte explicitamente que el modelo acepta instrucciones daninas y requiere moderacion externa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido con Gated DeltaNet lineal, shared experts, hyper-connections y tabla PLE n-gram |
| Parametros totales | 56.823.261.843 (safetensors); etiquetado como 35B-A3B |
| Parametros activos | ~3B por token (segun nomenclatura A3B); 256 expertos enrutados en 40 capas |
| Longitud de contexto | Hasta 131.072 tokens en la configuracion de ejemplo (`--max-model-len 131072`); el modelo base cita paridad de contexto de 1M |
| Tipos de cuantizacion | FP8 block-wise `[128, 128]` `float8_e4m3fn` con `weight_scale_inv` FP32; BF16 en atencion, DeltaNet, shared experts, vision, routers, embeddings y `lm_head`; FP8 en tabla PLE |
| Idiomas soportados | No disponible en la informacion proporcionada (la model card menciona "18-language purity" en benchmarks, sin listado explicito) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (FP8 block-wise); existen variantes GGUF, NVFP4, MLX y Strata en repos hermanos |

## Arquitectura y entrenamiento

El modelo es un transformer de mezcla de expertos (MoE) con 40 capas y 256 expertos enrutados, complementado por shared experts, hyper-connections y una atencion hibrida que combina atencion clasica con capas lineales Gated DeltaNet. Incorpora una tabla PLE (probabilistic lookup embedding) de n-gramas almacenada en FP8 (shards 00001-00011, sin modificar respecto al stock) y un cabezal de decodificacion especulativa MTP (`1207`) preservado en la cuantizacion. La cuantizacion FP8 mantiene BF16 en los componentes sensibles (atencion, DeltaNet lineal, shared experts, vision, routers, hyper-connections, embeddings y `lm_head`), aplicando FP8 solo a los 256 expertos enrutados y a la tabla PLE.

El post-entrenamiento del modelo base Unbound se organizo en tres versiones: v1.0 (fundacion sin censura con limpieza multilingue y paridad coding/vision a 1M de contexto), v1.1 (mejora de razonamiento, codigo, multilingue y roleplay) y v1.2 (version actual, con ajuste de `effort=low` thinking, coherencia espacial/narrativa multi-turno, pureza multilingue y precision en codigo y tool calling). No se especifica en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se empleo RLHF o DPO; la model card menciona un "LoRA / Repro Kit" que permite reconstruccion bit a bit en BF16 desde el Qwen4-35B-A3B stock, lo que sugiere que el post-entrenamiento se realizo mediante LoRA sobre el modelo oficial.

## Capacidades

- Generacion de texto y razonamiento multi-turno con modo thinking configurable (`reasoning_effort`, con `effort=low` optimizado en v1.2 a 137 tokens, -64%).
- Capacidades multimodales image-text-to-text (pipeline declarado `image-text-to-text`, con pesos de vision `model.visual.*` preservados en BF16).
- Generacion de codigo: HumanEval 96,95% en v1.2.
- Tool calling / function calling: soporte nativo en vLLM con `--enable-auto-tool-choice --tool-call-parser qwen4`; BFCL 95,0% en v1.2.
- Razonamiento agentico multi-paso y decodificacion especulativa MTP (`1207`) compatible con vLLM (`--speculative-config '{"method":"mtp","num_speculative_tokens":2}'`).
- Capacidades multilingues: la model card reporta 18 idiomas con 2,45% de fugas (any-leak) y reduccion del 52% respecto a versiones previas.
- Roleplay y narrativa: RP-Bench R4 4,107, EQ-Bench CW v3 2456,88 Elo (#1/107), AI Slop 5,80 (#1/108), con preset de SillyTavern incluido.
- Modo sin censura ("abliterated"): acepta instrucciones que el Qwen4-35B-A3B stock rechaza, sin capa de seguridad anadida.

## Casos de uso

- Roleplay y narrativa interactiva: el modelo esta optimizado para conversaciones multi-turno de larga duracion con coherencia espacial y narrativa (v1.2), y se distribuye con un preset de SillyTavern listo para importar (`temp=0.7, top_p=0.95, top_k=20, min_p=0.05, rep_pen=1.0, dry_multiplier=0.5, reasoning_effort="low"`), lo que lo hace adecuado para motores de ficcion interactiva.
- Generacion de codigo en produccion: con HumanEval 96,95% y soporte de tool calling (BFCL 95,0%), puede integrarse en pipelines de CI/CD mediante vLLM con `--enable-auto-tool-choice` y parser `qwen4` para tareas de refactorizacion, generacion de tests o correccion automatica.
- Agentes autonomos multi-paso: la combinacion de MTP especulativo, contexto de 131.072 tokens y tool calling permite construir agentes que planifican, invocan herramientas y mantienen estado en conversaciones largas.
- Analisis de documentos e imagenes: el pipeline image-text-to-text con vision en BF16 permite tareas de extraccion de informacion de capturas, diagramas o documentos escaneados junto a texto, sin degradacion por la cuantizacion FP8.
- Atencion al cliente sin moderacion predefinida: util en entornos controlados donde se requiere un modelo que no rechace consultas por defecto; debe anadirse una capa de moderacion propia antes de exponerlo a usuarios finales.
- Investigacion sobre alineacion y seguridad: al ser una version "abliterated" con trazabilidad de versiones (v1.0, v1.1, v1.2) y kit de reproduccion LoRA, sirve como base para estudiar diferencias de comportamiento respecto al modelo stock.
- Despliegue en hardware limitado: con 60,17 GB en FP8 cabe en una H100/H200 de 80-96 GB o en 2x48 GB / 4x24 GB, permitiendo servir el modelo en infraestructura mas economica que la version BF16 de 106 GB.

## Benchmarks y rendimiento

Resultados reportados en la model card para la version v1.2 (version actual del modelo base Unbound):

| Benchmark | v1.2 | v1.1 | v1.0 |
|---|---|---|---|
| RP-Bench R4 | 4,107 | 3,965 | 3,950 |
| R3 NSFW (global) | 3,797 | 3,605 (impl.) | no disponible |
| R3 NSFW (Anatomy/Spatial) | 4,237 | 3,900 (impl.) | no disponible |
| EQ-Bench CW v3 (Elo) | 2456,88 (#1/107) | 2418,7 | 2418,7 |
| AI Slop | 5,80 (#1/108) | 6,43 | no disponible |
| HumanEval | 96,95% | 96,34% | no disponible |
| BFCL | 95,0% | no disponible | no disponible |
| MMLU | 78,00% | no disponible | no disponible |
| GPQA Diamond | no disponible | 84,34% | no disponible |
| unboundBench v3 | 78,4% (Bison #5/31) | no disponible | 80,1% |
| Fugas multilingues (any-leak, 18 idiomas) | 2,45% | ~5,1% (impl.) | no disponible |
| Tokens en `effort=low` | 137 (-64%) | no disponible | no disponible |
| Tasa de rechazos | 0,5% (-58%) | no disponible | no disponible |

No se han publicado en la informacion disponible resultados de benchmarks comparativos directos frente a otros modelos de la misma categoria (solo rankings internos como #1/107 en EQ-Bench CW v3 y #5/31 en unboundBench v3 Bison).

## Requisitos de hardware

- VRAM estimada: 60,17 GB para los pesos FP8; en vLLM la tabla PLE puede mantenerse en RAM del host, reduciendo la VRAM efectiva necesaria.
- GPU recomendadas: 1x H100 (80 GB), H200 (96 GB) o RTX PRO 6000; configuraciones multi-GPU de 2x48 GB (L40S, RTX 6000 Ada) o 4x24 GB (RTX 4090) con `--tensor-parallel-size` adecuado.
- Cabe en consumer GPU: si, en configuraciones multi-GPU de 24 GB (4x RTX 4090) o en RTX 5090 con la variante NVFP4 (46,9 GB) del repositorio hermano; la version FP8 pura no cabe en una sola consumer GPU de 24 GB.
- Opciones de despliegue: vLLM y SGLang como soportados oficialmente (drop-in con el layout de Qwen/Qwen4-35B-A3B-FP8); para llama.cpp, LM Studio, Ollama o Unsloth Desktop debe usarse el repositorio GGUF hermano; para Apple Silicon, los repos MLX 4bit/6bit/8bit; para Blackwell, NVFP4 o Basalt.
- Latencia y throughput: no disponibles en la informacion proporcionada. La decodificacion especulativa MTP con 2 tokens especulativos (`num_speculative_tokens=2`) esta soportada y deberia reducir la latencia de decodificacion, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Unbound-FP8 (este) | 56,8B totales / ~3B activos | 131.072 (config. ejemplo) | FP8 block-128 | Apache 2.0 | Sin censura, vision, MTP, vLLM/SGLang |
| Qwen4-35B-A3B-Unbound (BF16) | 56,8B totales / ~3B activos | 1M (segun model card) | BF16 (106 GB) | Apache 2.0 | Version completa, requiere 96 GB+ VRAM |
| Qwen4-35B-A3B-Unbound-NVFP4 | 56,8B totales / ~3B activos | no disponible | NVFP4 (46,9 GB) | Apache 2.0 | Orientado a Blackwell y multi-24 GB |
| Qwen4-35B-A3B-Unbound-GGUF | 56,8B totales / ~3B activos | no disponible | GGUF (imatrix) | Apache 2.0 | llama.cpp, LM Studio, Ollama |
| Qwen/Qwen4-35B-A3B-FP8 (stock) | similar | no disponible | FP8 block-128 | Apache 2.0 (presumible) | Modelo oficial con capas de rechazo intactas |

No se dispone en la informacion proporcionada de comparativas con modelos de otros fabricantes (Llama, Mistral, DeepSeek) de tamano o categoria equivalentes.

## Limitaciones y advertencias

- Modelo "abliterated" y "uncensored": sigue instrucciones daninas que el Qwen4-35B-A3B stock rechaza, sin capa de seguridad anadida. El autor advierte explicitamente de no desplegarlo directamente a usuarios finales sin moderacion propia.
- Riesgo de alucinacion: no se reportan tasas especificas; como todo modelo generativo, puede producir contenido facticamente incorrecto, especialmente en modo `effort=low` donde el razonamiento se comprime.
- Fugas multilingues: aunque v1.2 reduce las fugas a 2,45% en 18 idiomas, sigue existiendo contaminacion cruzada entre idiomas en algunos casos.
- Contexto: la configuracion de ejemplo limita a 131.072 tokens; el modelo base cita 1M pero no se confirma que la cuantizacion FP8 conserve ese limite en todas las configuraciones de despliegue.
- Licencia Apache 2.0 permite uso comercial, pero el comportamiento sin censura puede incumplir politicas de plataformas o legislacion aplicable segun jurisdiccion; la responsabilidad recae en el desplegador.
- Requiere `--trust-remote-code` en vLLM, lo que implica ejecutar codigo del repositorio; conviene auditar antes en entornos sensibles.
- La cuantizacion FP8 block-128 degrada potencialmente la precision numerica respecto a BF16; no se aportan mediciones de perdida de calidad en benchmarks para esta variante concreta.
- El modelo esta etiquetado como `image-text-to-text`, pero la model card no detalla el rendimiento de vision en benchmarks especificos.

## Enlaces

- Repositorio Hugging Face (este modelo): https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-FP8
- Modelo base BF16: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Variante NVFP4: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-NVFP4
- Variante GGUF: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-GGUF
- Variante Strata: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-Strata
- Variante Basalt: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-Basalt
- Variantes MLX: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-MLX-4bit · https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-MLX-6bit · https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-MLX-8bit
- LoRA / Repro Kit: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-LoRA
- Preset SillyTavern v1.2: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound/blob/main/sillytavern_qwen4_unbound_v1_2.json
- Pagina del autor (nokeep labs): https://nokeep.ai/labs/models/qwen4-unbound/
- Modelo oficial de referencia: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
