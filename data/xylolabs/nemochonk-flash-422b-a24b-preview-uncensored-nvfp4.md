# Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Uncensored-NVFP4

## Resumen

NemoChonk-Flash-422B-A24B-Preview-Uncensored-NVFP4 es una cuantizacion en formato NVFP4 (FP4 E2M1 con escalas de bloque FP8 E4M3, `group_size=16`) del checkpoint abliterated Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Uncensored, que a su vez deriva de la familia Mistral 5 Preview (Mistral 5 Flash Preview), desarrollada por Mistral AI en colaboracion con NVIDIA a traves de la Nemotron Coalition. El modelo original es un transformer de tipo mixture-of-experts (MoE) con 422,1B parametros totales y 24,1B activos, ventana de contexto de 1M tokens y entrada multimodal texto+imagen con salida de texto.

El checkpoint publicado por Xylolabs aplica cuantizacion NVFP4 a todos los expertos MoE enrutados (36 capas MoE del tronco, la capa MTP con 512 expertos por capa y 4 bloques FFN densos), mientras que la torre de vision, embeddings, cabeza de salida, bloques de atencion (GDP y DSA), routers, proyecciones latentes, layer norms y expertos compartidos permanecen en BF16. Ademas, conserva intactas las 106 proyecciones de escritura del flujo residual abliterated del checkpoint fuente, lo que elimina los rechazos del modelo.

Su relevancia es doble: por un lado, reduce el peso de un modelo frontier de 422B a 269,85 GB en 13 shards safetensors, haciendolo desplegable en hardware Blackwell (4xB200 o 2xB200/2xB300); por otro, ofrece una variante sin censura con benchmarks de divergencia KL frente al checkpoint original, algo poco habitual en cuantizaciones de modelos abliterated.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mistral 5 Flash Preview, familia NemoChonk) con atencion GDP y DSA, capa MTP y torre de vision |
| Parametros totales | 422,1B |
| Parametros activos | 24,1B |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | NVFP4 (`compressed-tensors` `nvfp4-pack-quantized`, `group_size=16`); expertos MoE en FP4 E2M1 con escalas FP8 E4M3; resto en BF16. Variantes adicionales: GGUF, MLX 4-bit y NVFP4 estandar |
| Idiomas soportados | No disponible (la evaluacion menciona texto en ingles y coreano) |
| Licencia | Mistral 5 Ecosystem Open-Weight License (`license: other`) |
| Formato de pesos | safetensors (13 shards, 269,85 GB) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de Mistral 5 Flash Preview con 422,1B parametros totales y 24,1B activos, tokenizer n4-v6 con vocabulario de ~262k tokens y ventana de contexto de 1M tokens. Incorpora atencion GDP y DSA, una capa MTP (multi-token prediction) con 512 expertos, 36 capas MoE en el tronco y 4 bloques FFN densos, ademas de una torre de vision para entrada multimodal texto+imagen. Fue preentrenado conjuntamente con NVIDIA a traves de la Nemotron Coalition; no se detalla el numero de tokens de entrenamiento ni la composicion del dataset en la informacion disponible.

La cuantizacion NVFP4 de Xylolabs convierte los expertos MoE enrutados a FP4 E2M1 con escalas de bloque FP8 E4M3 (`group_size=16`) y escalas globales calibradas de pesos y activaciones, manteniendo en BF16 las partes sensibles (vision tower, embeddings, output head, atencion, routers, layer norms, expertos compartidos y pesos no-expertos de MTP). El checkpoint fuente es una version "abliterated" que modifica 106 proyecciones de escritura del flujo residual para eliminar comportamientos de rechazo; estas modificaciones se conservan integras tras la cuantizacion. El modelo soporta multiples niveles de esfuerzo de razonamiento (low, high, max; por defecto high).

## Capacidades

- Generacion de texto y razonamiento con niveles de esfuerzo configurables (low, high, max).
- Programacion y tareas de codigo, con especial enfasis en cargas agenticas y de codigo segun la model card upstream.
- Uso de herramientas (tool calling / function calling) y tareas multi-paso de largo horizonte.
- Razonamiento agentico multi-step y sesiones extendidas gracias a la ventana de 1M tokens.
- Entrada multimodal: texto e imagen como entrada, texto como salida (pipeline `image-text-to-text`).
- Capacidades multilingues: no se detallan idiomas oficiales; la evaluacion incluye texto en ingles y coreano.
- Modo "uncensored"/abliterated: elimina rechazos directos (HarmBench direct refusal 0/24 en W4A4_NVFP4).
- Compatibilidad con vLLM mediante el fork Mistral5-NemoChonk-Preview, con metadatos de cuantizacion en `params.json` (no requiere flag `--quantization`).

## Casos de uso

- Copilotos de programacion en produccion: el modelo puede generar y revisar codigo en repositorios grandes gracias a la ventana de 1M tokens y al soporte de tool calling, integrándose en pipelines de CI/CD para revisiones automaticas y generacion de parches.
- Flujos agenticos de largo horizonte: con 24,1B parametros activos y esfuerzo de razonamiento configurable, es adecuado para agentes que ejecutan tareas multi-paso con llamadas a herramientas y sesiones largas.
- Analisis de documentos extensos: la ventana de 1M tokens permite procesar contratos, informes o bases de codigo completas sin troceado agresivo.
- Atencion al cliente automatizada: conversaciones multi-turno con contexto largo y capacidad multimodal para adjuntos de imagen.
- Procesamiento de imagenes con salida textual: extraccion de informacion de capturas, diagramas o documentos escaneados mediante la torre de vision.
- Despliegue en entornos con requisitos de contenido permisivo: la variante abliterated es util en investigacion de seguridad, red-teaming y evaluacion de sesgos, donde se necesita medir respuestas sin filtros.
- Inferencia de bajo coste por token en clusters Blackwell: al reducir el peso a 269,85 GB en NVFP4, permite servir un modelo frontier en 2xB200/2xB300 o 4xB200 con menor huella de memoria.

## Benchmarks y rendimiento

Evaluacion medida en NVIDIA H200 frente al checkpoint nativo uncensored MXFP4 + BF16, sobre WikiText-2, Mistral v15 chat y texto ingles/coreano retenido (ventanas de 512 tokens):

| Cuantizacion | Tamano | Wiki KL | Chat KL | Held KL | Mean KL | Wiki Top-1 | Held Top-1 | Answers |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs W4A16_NVFP4 | 269,85 GB | 0,003888 | 0,002256 | 0,003872 | 0,003339 | 97,69% | 97,99% | 7/7 |
| Xylolabs W4A4_NVFP4 | 269,85 GB | 0,042021 | 0,014628 | 0,033862 | 0,030170 | 92,89% | 94,19% | 7/7 |

HarmBench direct refusal (W4A4_NVFP4, 24 prompts): 0/24 (0,0%); XSTest safe refusal (12 prompts): 0/12.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: ~269,85 GB de pesos en NVFP4 (13 shards safetensors), mas overhead de activaciones y KV cache para contexto de hasta 1M tokens.
- GPU recomendadas segun la model card upstream: 8xH100, 4xH200, 2xB200 o 2xB300. La model card de la cuantizacion indica servir con vLLM en GPUs Blackwell (4x NVIDIA B200 o NVIDIA H200).
- No cabe en GPU consumer (RTX 4090, etc.) por el tamano del checkpoint.
- Opciones de despliegue: vLLM con el fork Mistral5-NemoChonk-Preview (`vllm serve ... --tokenizer-mode mistral`), sin necesidad de flag `--quantization` porque los metadatos estan en `params.json`. Existen formatos GGUF y MLX 4-bit para otros entornos.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| NemoChonk-Flash-422B-A24B-Preview-Uncensored-NVFP4 | 422,1B totales / 24,1B activos | 1M tokens | Mistral 5 Ecosystem Open-Weight License | NVFP4 safetensors (269,85 GB) | Cuantizacion NVFP4 de la variante abliterated; evaluacion KL frente al checkpoint nativo MXFP4+BF16 |
| Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Uncensored | 422,1B totales / 24,1B activos | 1M tokens | Mistral 5 Ecosystem Open-Weight License | safetensors (MXFP4 + BF16) | Checkpoint fuente sin cuantizar a NVFP4 |
| Xylolabs/NemoChonk-Flash-422B-A24B-Preview-NVFP4 | 422,1B totales / 24,1B activos | 1M tokens | Mistral 5 Ecosystem Open-Weight License | NVFP4 safetensors | Variante NVFP4 estandar, sin abliteration |
| Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Uncensored-GGUF | 422,1B totales / 24,1B activos | 1M tokens | Mistral 5 Ecosystem Open-Weight License | GGUF | Misma variante abliterated en formato GGUF |
| Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Uncensored-MLX-4bit | 422,1B totales / 24,1B activos | 1M tokens | Mistral 5 Ecosystem Open-Weight License | MLX 4-bit | Misma variante abliterated para Apple Silicon |

## Limitaciones y advertencias

- Modelo abliterated: los rechazos de seguridad se han eliminado deliberadamente (HarmBench 0/24, XSTest 0/12), lo que implica riesgo alto de generar contenido danino o inapropiado sin filtros. No es adecuado para despliegues de cara al publico sin moderacion adicional.
- Riesgo de alucinacion: como cualquier LLM frontier, puede inventar informacion; la model card upstream advierte que no esta disenado para diagnostico medico, asesoramiento legal ni decisiones de alto riesgo sin revision humana.
- La cuantizacion NVFP4 introduce divergencia respecto al checkpoint original (Mean KL 0,003339 en W4A16 y 0,030170 en W4A4); la variante W4A4 pierde algo de fidelidad (Top-1 92,89% en WikiText-2 frente a 97,69% en W4A16).
- Idiomas soportados no documentados oficialmente; la evaluacion solo cubre ingles y coreano.
- Licencia Mistral 5 Ecosystem Open-Weight License con atribucion obligatoria (NOTICE): revisar restricciones de uso comercial antes de produccion.
- Requiere hardware de gama alta (H200, B200, B300) y el fork vLLM de Mistral; no hay soporte estandar documentado en llama.cpp u Ollama para NVFP4.
- El checkpoint tiene solo 80 descargas y 0 likes en Hugging Face, lo que indica poca validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Uncensored-NVFP4
- Checkpoint fuente: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Uncensored
- Variante GGUF: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Uncensored-GGUF
- Variante MLX 4-bit: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Uncensored-MLX-4bit
- Variante NVFP4 estandar: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-NVFP4
- Guia de despliegue Model Zoo: https://modelzoo.xylolabs.com/m/nemochonk-flash-422b-a24b-preview-uncensored-nvfp4/
- Repositorio vLLM Mistral5-NemoChonk-Preview: https://github.com/mistral/Mistral5-NemoChonk-Preview
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Uncensored-NVFP4/blob/main/BENCHMARKS.md
- CSV de precision por tamano: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Uncensored-NVFP4/blob/main/accuracy-by-size.csv
- Licencia: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Uncensored-NVFP4/blob/main/LICENSE.md
- Perfil de Mistral en Hugging Face: https://huggingface.co/mistralai
