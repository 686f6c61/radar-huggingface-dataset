# Xylolabs/Qwen3.5-4B-Base-GGUF

## Resumen

Xylolabs/Qwen3.5-4B-Base-GGUF es una cuantizacion en formato GGUF del modelo base Qwen/Qwen3.5-4B-Base, publicada por Xylolabs para su uso con llama.cpp. El modelo original es un modelo de lenguaje causal de 4B parametros desarrollado por Qwen (Alibaba), con arquitectura hibrida que combina Gated DeltaNet (atencion lineal) y Gated Attention, y que integra un codificador de vision para entrada multimodal. El repositorio incluye pesos cuantizados y proyectores de vision (mmproj) en Q8_0 y BF16.

La relevancia de esta ficha radica en que ofrece una version lista para inferencia local en GPU de consumo (6 GB o mas) y Apple Silicon, con una ventana de contexto nativa de 262.144 tokens extensible hasta 1.010.000. Al tratarse de un modelo base (pre-trained only), su uso principal es el ajuste fino, experimentos de in-context learning e investigacion, no la interaccion directa con el usuario final.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal Language Model con Vision Encoder; hibrida Gated DeltaNet + Gated Attention |
| Parametros totales | 4.205.751.296 (~4B) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 nativos; extensible hasta 1.010.000 tokens |
| Tipos de cuantizacion | GGUF: Q4_K_M (2.644 GB), Q8_0 y BF16 para proyectores de vision; otras variantes en BENCHMARKS.md |
| Idiomas soportados | en, ko (etiquetas del repo); la model card upstream menciona cobertura de 201 idiomas y dialectos |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |
| Dimension oculta | 2560 |
| Capas | 32 (layout 8 x (3 x (Gated DeltaNet -> FFN) -> 1 x (Gated Attention -> FFN))) |
| Cabezas de atencion | Gated DeltaNet: 32 V / 16 QK, dim 128; Gated Attention: 16 Q / 4 KV, dim 256, RoPE dim 64 |
| FFN intermedio | 9216 |
| Vocabulario | 248.320 (padded, tied con LM output) |
| MTP | entrenado con multi-steps |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-4B-Base emplea una arquitectura hibrida: 32 capas organizadas en 8 bloques de 3 capas con Gated DeltaNet (atencion lineal con 32 cabezas V y 16 QK, dimension 128) seguidas de 1 capa con Gated Attention (16 cabezas Q, 4 KV, dimension 256, RoPE de 64). El FFN tiene dimension intermedia 9216 y el vocabulario es de 248.320 tokens (padded, con pesos tied al LM output). Incluye un Vision Encoder para entrada multimodal con fusion temprana (early fusion) sobre tokens multimodales.

El entrenamiento del modelo upstream combina pre-training y post-training, con RL escalado a entornos de millones de agentes y distribuciones de tareas progresivamente complejas. La model card upstream menciona eficiencia de entrenamiento multimodal cercana al 100% respecto a texto solo, y un framework asincrono de RL para scaffolds de agentes a gran escala. El modelo base no esta pensado para interaccion directa; los tokens de control (por ejemplo, `<|im_start|>` y `<|im_end|>`) fueron entrenados para permitir LoRA-style PEFT con la plantilla de chat oficial.

La cuantizacion GGUF de Xylolabs se realizo con llama.cpp y se evaluo con WikiText-2 contra los pesos GGUF BF16: para Q4_K_M, KL de 0,013224 y top-1 de 94,353% en WikiText-2; KL de 0,014679 y top-1 de 93,912% en held-out.

## Capacidades

- Generacion de texto autoregresiva con contexto muy largo (262K nativos, hasta 1,01M extensible).
- Razonamiento, codigo, matematicas y comprension visual (el modelo upstream reporta paridad con Qwen3 y superioridad sobre Qwen3-VL en benchmarks de razonamiento, codigo, agentes y comprension visual).
- Soporte multimodal via `mmproj` (proyectores Q8_0 y BF16) con `llama-mtmd-cli`.
- Entrada multimodal con fusion temprana de tokens de vision.
- Capacidades multilingues amplias segun la model card upstream (201 idiomas y dialectos), aunque las etiquetas del repo solo declaran en y ko.
- Entrenado con multi-step MTP (multi-token prediction).
- Modelo base: no incluye un modo chat/thinking afinado; los tokens de control permiten PEFT con la plantilla oficial.
- Soporte de tool calling y agentes: no detallado en la informacion disponible para esta variante base.

## Casos de uso

- Ajuste fino con LoRA/PEFT: al ser un modelo base con tokens de control entrenados, se puede adaptar a dominios concretos (legal, medico, codigo) sin reentrenar embeddings gracias al vocabulario de 248.320 tokens.
- Inferencia local en GPU de consumo: el Q4_K_M (2,6 GB) mas el proyector de vision Q8_0 (0,37 GB) cabe en GPUs de 6 GB o mas y en Apple Silicon, permitiendo prototipos en portatiles.
- Procesamiento de documentos largos: la ventana de 262K tokens permite resumir, extraer informacion o hacer QA sobre libros, contratos o repositorios completos en una sola pasada.
- Experimentos de in-context learning: util para investigacion sobre few-shot prompting, evaluacion de tecnicas de prompting y estudios de escalado de contexto.
- Pipelines multimodales ligeros: con `llama-mtmd-cli` y el proyector de vision se pueden construir demos de descripcion de imagenes o VQA en local sin GPU de datacenter.
- Generacion de codigo asistida en entornos aislados: al ejecutarse con llama.cpp, se puede integrar en herramientas de desarrollo offline o en entornos sin conexion.
- Evaluacion de cuantizaciones: el repo publica KL y top-1 frente a BF16, lo que permite comparar el impacto de la cuantizacion en tareas propias antes de desplegar.

## Benchmarks y rendimiento

| Metrica | Q4_K_M | Q8_0 / BF16 |
|---|---|---|
| Tamano | 2,644 GB | no disponible |
| WikiText-2 KL | 0,013224 | referencia (BF16) |
| WikiText-2 top-1 | 94,353% | referencia (BF16) |
| Held-out KL | 0,014679 | referencia (BF16) |
| Held-out top-1 | 93,912% | referencia (BF16) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible para esta variante cuantizada. La model card upstream menciona de forma cualitativa paridad con Qwen3 y superioridad sobre Qwen3-VL en razonamiento, codigo, agentes y comprension visual, sin cifras concretas.

## Requisitos de hardware

- VRAM estimada: ~2,6 GB para Q4_K_M solo texto; ~3,0 GB anadiendo el proyector de vision Q8_0 (0,37 GB). Con contexto de 32K se recomienda margen adicional de KV cache.
- GPU recomendadas: cualquier GPU con 6 GB o mas de VRAM (segun la model card del repo); Apple Silicon Macs.
- Cabe en GPU de consumo: si, en modelos con 6 GB o mas (por ejemplo, RTX 3060, RTX 4060, RTX 4090).
- Opciones de despliegue: llama.cpp (build especifico enlazado en el repo), `llama-completion` para generacion, `llama-mtmd-cli` para multimodal; el modelo base upstream es compatible con Hugging Face Transformers, vLLM y SGLang en su formato original.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-4B-Base-GGUF | ~4B | 262K (hasta 1,01M) | Apache 2.0 | GGUF | Cuantizado para llama.cpp, incluye mmproj |
| Qwen/Qwen3.5-4B-Base | ~4B | 262K (hasta 1,01M) | Apache 2.0 | safetensors (Transformers) | Modelo original, compatible con vLLM/SGLang |
| Qwen3-VL (referencia upstream) | no disponible | no disponible | no disponible | no disponible | La model card upstream afirma que Qwen3.5 supera a Qwen3-VL en varios benchmarks |

No se dispone de datos suficientes en la informacion proporcionada para comparar con otras alternativas de 4B en formato GGUF.

## Limitaciones y advertencias

- Es un modelo base (pre-trained only): no esta afinado para conversacion directa ni para seguir instrucciones de forma fiable; requiere fine-tuning o prompting adecuado.
- Riesgo de alucinacion inherente a modelos de lenguaje; no se han publicado evaluaciones de factualidad en la informacion disponible.
- Sesgos conocidos: no se detallan en la informacion proporcionada; la cobertura de 201 idiomas no garantiza calidad uniforme en todos ellos.
- Las etiquetas del repo solo declaran en y ko, aunque la model card upstream menciona 201 idiomas; conviene validar el rendimiento en el idioma objetivo.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base upstream debe citarse y cumplirse sus terminos.
- La cuantizacion Q4_K_M introduce degradacion medible (KL ~0,013 frente a BF16); para tareas sensibles conviene usar cuantizaciones mayores o BF16.
- El contexto extensible hasta 1,01M tokens puede degradar la calidad y multiplicar el uso de memoria KV; no hay datos publicados sobre rendimiento a esa longitud.
- La variante GGUF requiere un build especifico de llama.cpp (enlazado en el repo) o posterior; versiones antiguas pueden no soportar la arquitectura hibrida.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-4B-Base-GGUF
- Modelo base upstream: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Model card upstream (commit): https://huggingface.co/Qwen/Qwen3.5-4B-Base/blob/1001bb4d826a52d1f399e183466143f4da7b741b/README.md
- Guia de ejecucion Model Zoo: https://modelzoo.xylolabs.com/m/qwen3.5-4b-base-gguf/
- llama.cpp (build enlazado): https://github.com/ggml-org/llama.cpp/tree/cd959bae99ff4bed22bef2604f45241c09bbb8c8
- Blog Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Qwen Chat: https://chat.qwen.ai
- BENCHMARKS.md: ./BENCHMARKS.md (relativo al repo)
