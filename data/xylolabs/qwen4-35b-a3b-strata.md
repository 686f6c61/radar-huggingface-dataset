# Xylolabs/Qwen4-35B-A3B-Strata

## Resumen
Qwen4-35B-A3B-Strata es una version cuantizada del modelo Qwen/Qwen4-35B-A3B publicada por Xylolabs dentro de su formato propietario Strata, pensado para ejecutar modelos grandes en memoria limitada. Se distribuye como pesos cuantizados en tres niveles (Compact, Balanced y Ultra) junto con un vision tower en BF16 y ficheros separados de MTP y PLE. El modelo base es multimodal (image-text-to-text) y emplea una arquitectura hibrida de atencion lineal y atencion dispersa con contexto nativo de 1.000.000 de tokens, segun la documentacion del Qwen4 original.

La relevancia de esta ficha radica en que permite ejecutar un modelo de 35.000 millones de parametros con activacion dispersa (A3B, cerca de 3.000 millones activos) en una GPU de 24 GB con el nivel Balanced (22,63 GB) o en 12-16 GB con Compact (11,49 GB), manteniendo una calidad KL media frente a BF16 de 0,042947 en Balanced y 0,032505 en Ultra. Los pesos se distribuyen bajo licencia Apache 2.0 y el repo ocupa 96,7 GB.

Los metadatos del Hub reportan 20.480.395.008 parametros en pesos completos, una cifra inferior al nombre comercial de 35B-A3B, lo que apunta a que el conteo total o el footprint puede variar segun el formato; no hay desglose publico adicional en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida de atencion lineal y atencion dispersa (familia Qwen4), con n-gram embeddings; vision tower en BF16 |
| Parametros totales | 35B nominal (A3B); 20.480.395.008 segun metadatos Hub |
| Parametros activos | ~3B (indicado por la nomenclatura A3B; no disponible cifra exacta) |
| Longitud de contexto | 1.000.000 de tokens nativos (segun model card del modelo base) |
| Tipos de cuantizacion | Strata: Compact (11,49 GB, <4,5 bpw), Balanced (22,63 GB), Ultra (28,08 GB); PLE en Q8_0 y Q4; KV en fp16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Strata (propietario, motor Strata v0.2.44), GGUF para PLE, tokenizer en repositorio auxiliar |

## Arquitectura y entrenamiento
El modelo base Qwen4-35B-A3B se apoya en la arquitectura Qwen4, que combina atencion lineal con atencion dispersa para reducir la huella de la cache KV y acelerar la inferencia en secuencias largas, habilitando el contexto nativo de 1.000.000 de tokens. La nomenclatura A3B indica un modelo Moore (esparso por expertos) con cerca de 3.000 millones de parametros activos de un total nominal de 35.000 millones. Ademas, segun la model card, Qwen4 incorpora n-gram embeddings que mejoran la calidad sin anadir coste computacional ni memoria de acelerador.

Esta publicacion no entrena un modelo nuevo: aplica una cuantizacion calibr过ada en formato Strata sobre Qwen/Qwen4-35B-A3B (revision `e45bb9529f`), manteniendo el vision tower en BF16 y separando un fichero PLE y un drafter MTP. El motor Strata (v0.2.44) permite activar decodificacion especulativa con `--mtp` y `--spec 1`, que propone un token por delante y logra aproximadamente 1,7 tokens por ronda con respuestas identicas a la decodificacion simple en 16 prompts de prueba. Los detalles sobre datos de preentrenamiento, RLHF/DPO y composicion del dataset no se indican en la informacion disponible.

## Capacidades
- Generacion de texto y razonamiento multilingue no confirmado por la informacion disponible.
- Entrada image-text-to-text: el pipeline del Hub es `image-text-to-text`, con vision tower BF16.
- Agentes de horizonte largo: el modelo base se presenta como orientado a tareas agenticas sostenidas y productividad.
- Generacion de codigo, con prestaciones destacadas del Qwen4 base en frontend, modelado 3D y desarrollo de videojuegos.
- Decodificacion especulativa opcional mediante fichero MTP separado.
- Tool calling nativo a traves de la API oficial Qwen Cloud (el modelo servido como `qwen4-35b-a3b`); el soporte en local depende del motor de inferencia y no se detalla en la informacion disponible.
- Modo thinking: no disponible, no se menciona en la model card proporcionada.
- Soporte de audio: no disponible.

## Casos de uso
- Agentes de largo plazo en entornos de desarrollo: gracias al contexto nativo de 1M tokens del modelo base y a la decodificacion especulativa opcional, se puede encadenar un plan de varios pasos sobre un repositorio sin recontextualizar.
- Asistente de burocracia documental con imagenes: el pipeline image-text-to-text permite introducir capturas o PDF escaneados y extraer datos estructurados en una sola llamada.
- Analisis de codigo en CI/CD: el nivel Balanced (22,63 GB) cabe en una GPU de 24 GB y puede ejecutarse como paso de revision automatica con una perdida KL media de 0,0429 frente a BF16.
- Despliegue en estacion de trabajo con 12-16 GB: el nivel Compact (11,49 GB) permite ejecutar un modelo de 35B-A3B en consumer GPU para prototipado y asistentes locales con calidad suficiente (top-1 75,97% en WikiText-2 frente a BF16).
- Generacion de codigo frontend asistida: el Qwen4 base se destaca en entregables visuales y frontend, por lo que el nivel Balanced o Ultra cubre sesiones de programacion con archivos largos.
- Motor de busqueda semantica y preguntas sobre corpus extensos: con 1M de contexto se puede inyectar documentacion entera sin fragmentacion, reduciendo la perdida de informacion de los trozos.
- Inferencia offline en un servidor con 32 GB+: el nivel Ultra (28,08 GB) aporta KL media 0,0325 y top-1 93,70% en chat, adecuado para entornos de produccion con GPUs de 40-80 GB.

## Benchmarks y rendimiento
Los datos publicados comparan los tres niveles Strata frente al modelo en BF16, medidos en `strata-q4-lite` con KV en fp16 y PLE Q8_0:

| Nivel | Tamano | VRAM | KL media | WikiText-2 KL / top-1 | Chat KL / top-1 | Held-out KL / top-1 |
|---|---:|---:|---:|---|---|---|
| Compact | 11,49 GB | 12-16 GB | 0,337735 | 0,417236 / 75,97% | 0,238948 / 79,05% | 0,357021 / 72,57% |
| Balanced | 22,63 GB | 24 GB | 0,042947 | 0,052017 / 90,62% | 0,025514 / 92,81% | 0,051308 / 88,93% |
| Ultra | 28,08 GB | 32 GB+ | 0,032505 | 0,037684 / 91,87% | 0,018979 / 93,70% | 0,040851 / 90,22% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card remite a `BENCHMARKS.md` para los niveles PLE Q4 y la precision por tensor.

## Requisitos de hardware
- VRAM estimada: 12-16 GB para Compact, 24 GB para Balanced y 32 GB o mas para Ultra; a esto se suma el coste de la cache KV, que en atencion lineal y dispersa es segun la documentacion del Qwen4 "drasticamente menor" que en atencion estandar.
- GPU recomendadas: A100 40/80 GB, H100 80 GB, H200 y GPUs de datacenter equivalentes para Ultra en produccion; RTX 4090 24 GB para Balanced; RTX 3090 24 GB, 4080, 4070 Ti Super o GPUs con 16 GB para Compact.
- Cabe en consumer GPU: si, en Compact en tarjetas de 12-16 GB, y en Balanced en tarjetas de 24 GB como RTX 4090 o 3090.
- Opciones de despliegue: motor Strata v0.2.44 (scripts `strata launch`, flags `--family qwen4-35b-a3b`, `--ple q8`, `--mtp off`, `--vision off`); el modelo base Qwen4-35B-A3B es compatible con Transformers, vLLM, SGLang y TokenSpeed, pero esta cuantizacion Strata solo se ejecuta con el motor Strata segun la documentacion.
- Decodificacion especulativa: opcional con `--mtp Qwen4-35B-A3B-MTP.strata --mtp-vocab 0 --spec 1`; ofrece aproximadamente 1,7 tokens por ronda.
- Latencia y throughput: no disponibles cifras absolutas; el autor solo reporta la aceleracion relativa de la especulacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen4-35B-A3B-Strata | 35B-A3B (20,48B en metadatos) | 1.000.000 | Apache 2.0 | Strata + GGUF PLE | Hugging Face, motor Strata |
| Qwen/Qwen4-35B-A3B | 35B-A3B | 1.000.000 | Apache 2.0 (segun el repo cuantizado) | Transformers safetensors | Hugging Face, vLLM, SGLang, TokenSpeed, Qwen Cloud |
| Qwen4-Max (flagship Qwen4) | ultra-esparso, parametros no disponibles | no disponible | no disponible | no disponible | Qwen Cloud, blog qwen.ai |
| Qwen3.8-Flash-Next | no disponible | no disponible | no disponible | no disponible | Qwen Cloud |

Los datos de los competidores son incompletos en la informacion proporcionada; no se incluyen cifras de rendimiento comparativo.

## Limitaciones y advertencias
- Especializacion en formato propietario: la carga de esta cuantizacion requiere el motor Strata v0.2.44 y no es compatible directamente con vLLM, llama.cpp o Ollama, aunque el modelo base si lo sea.
- El nivel Compact, con menos de 4,5 bpw, degrada la calidad de forma sustancial (KL media 0,337735 y top-1 75,97% en WikiText-2); el autor lo recomienda solo para entornos con restricciones de memoria.
- Vision desactivada por defecto en el comando de ejemplo (`--vision off`); hay que activarla explicitamente y mantener el vision tower en BF16, lo que anade VRAM.
- La decodificacion especulativa esta desactivada por defecto; el beneficio medido (~1,7 tokens por ronda) se ha probado solo en 16 prompts.
- Numero de parametros inconsistente: los metadatos del Hub declaran 20.480.395.008 mientras que el nombre indica 35B; conviene verificar el conteo antes de dimensionar hardware.
- Sesgos, riesgo de alucinacion e idiomas concretos: no disponibles en la informacion proporcionada, aunque al ser una cuantizacion hereda los del modelo base.
- Licencia Apache 2.0, permisiva para uso comercial; conviene revisar las condiciones del motor Strata, que no se detallan en la informacion disponible.
- Fecha de creacion del repo 2026-12-05 y ultima actualizacion 2026-12-29; el modelo es muy reciente y con 0 likes, por lo que la validacion comunitaria es escasa.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen4-35B-A3B-Strata
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/qwen4-35b-a3b-strata/
- Motor Strata v0.2.44: https://github.com/Niko1221/Strata/releases/tag/v0.2.44
- Repositorio tensix-bfp-gptq (activos del autor): https://github.com/XylolabsInc/tensix-bfp-gptq
- Tokenizer auxiliar: https://huggingface.co/strata-engine/Qwen4-35B-A3B-Strata (revision `7075570aadec5c33168c9295521d032bc2b83c48`)
- Qwen Cloud, modelo `qwen4-35b-a3b`: https://www.qwencloud.com/models/qwen4-35b-a3b
- Blog Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Fichero de benchmarks citado: BENCHMARKS.md (en el repositorio del modelo)
