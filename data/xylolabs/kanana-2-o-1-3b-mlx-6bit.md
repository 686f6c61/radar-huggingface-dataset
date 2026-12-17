# Xylolabs/kanana-2-o-1.3b-MLX-6bit

## Resumen

`Xylolabs/kanana-2-o-1.3b-MLX-6bit` es una cuantizacion de 6 bits en formato MLX del modelo `kakaocorp/kanana-2-o-1.3b`, desarrollado por Kakao. El modelo original es un modelo omnimodal de aproximadamente 1,53B parametros que combina un LLM de 1,29B con encoders de vision (98,7M) y audio (122M), capaz de entender texto, imagen y audio y responder en texto. Esta version de Xylolabs es solo texto: omite los encoders de vision y audio y conserva unicamente el decodificador de lenguaje cuantizado.

El modelo base esta orientado a coreano e ingles, con capacidades de chat general, comprension de imagenes y documentos, reconocimiento de voz (incluida transcripcion multi-hablante), preguntas habladas y tool calling a partir de peticiones escritas o habladas. La cuantizacion MLX 6-bit reduce el peso a 1,27 GB, lo que permite ejecutarlo en cualquier Mac con Apple Silicon de 8 GB o mas con contexto de 32K o superior mediante `mlx-lm >= 0.31.3`.

Es relevante ahora porque ofrece una via de despliegue local muy ligera en hardware Apple para un modelo coreano-ingles con buen equilibrio entre tamano y fidelidad: segun la model card, mantiene un 96,49% de acuerdo top-1 con el modelo BF16 en WikiText-2 y un 97,61% en chat.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (decodificador de lenguaje del modelo omnimodal kanana-2-o-1.3b; en esta version solo texto, sin encoders de vision ni audio) |
| Parametros totales | 1,29B en el decodificador de lenguaje; ~1,53B en el modelo base completo (incluyendo encoders) |
| Parametros activos | no disponible |
| Longitud de contexto | 32K+ (segun la model card: "Fits any 8 GB+ Apple Silicon Mac with 32K+ context") |
| Tipos de cuantizacion | 6-bit (proyecciones del decodificador en 6-bit `g64`; `embed_tokens` y `lm_head` en 8-bit `g64`; normas en BF16) |
| Idiomas soportados | Coreano (ko) e ingles (en) |
| Licencia | Kanana Open License Agreement (`other`) |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo base `kanana-2-o-1.3b` es un modelo omnimodal construido sobre el LLM `kanana-2-1.3b-instruct` (1,29B parametros) al que se anaden un encoder de vision `kanana-2-vision-encoder-tiny` (98,7M) con un proyector MLP de fusion de parches 2x2 (6,8M) y un encoder de audio `kanana-2-audio-encoder-tiny` (122M) con un proyector 1-D C-Abstractor (11M), sumando ~1,53B parametros totales. Esta cuantizacion de Xylolabs descarta los encoders de vision y audio y conserva solo el decodificador de lenguaje, por lo que la arquitectura efectiva es un transformer autoregresivo de texto.

No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card del modelo base menciona un modelo draft `kanana-2-o-1.3b-dflash2` (~259M) para decodificacion especulativa, lo que indica que el ecosistema soporta decodificacion especulativa, aunque este checkpoint MLX 6-bit no la incluye. La cuantizacion aplica 6-bit `g64` a las proyecciones del decodificador, 8-bit `g64` a `embed_tokens` y `lm_head`, y mantiene las normas en BF16.

## Capacidades

- Generacion de texto y conversacion en coreano e ingles.
- Razonamiento y respuesta a preguntas generales.
- Tool calling / function calling mediante la interfaz estandar `tools` de OpenAI (en el modelo base, tanto desde peticiones escritas como habladas; en esta version solo texto, por lo que solo aplica a peticiones escritas).
- En el modelo base completo: comprension de imagenes y documentos, reconocimiento de voz (ASR), transcripcion multi-hablante (hasta 7 hablantes y 20 minutos con etiquetas de hablante y timestamps), STT en streaming y traduccion ko-en en streaming, y preguntas habladas. Estas capacidades de vision y audio NO estan disponibles en esta cuantizacion MLX 6-bit, que es solo texto.
- Capacidad multilingue limitada a coreano e ingles.

## Casos de uso

- Chat local en Mac con Apple Silicon: el modelo cabe en cualquier Mac de 8 GB o mas con contexto de 32K+, lo que permite ejecutar un asistente conversacional coreano-ingles completamente en local sin GPU dedicada, usando `mlx-lm`.
- Atencion al cliente en coreano e ingles: el modelo puede gestionar conversaciones multi-turno con contexto de 32K+ tokens, adecuado para historiales de cliente extensos y respuestas consistentes en ambos idiomas.
- Generacion de codigo y automatizacion con tool calling: al soportar la interfaz `tools` de OpenAI, puede integrarse en pipelines que requieran invocar funciones externas (consulta de APIs, bases de datos) desde peticiones en texto.
- Prototipado rapido de agentes en local: su tamano reducido (1,27 GB en 6-bit) permite iterar sobre flujos de agentes y multi-step reasoning en un portatil Apple antes de escalar a modelos mayores.
- Traduccion y asistencia bilingue ko-en: util para tareas de traduccion y redaccion entre coreano e ingles en entornos sin conexion.
- Educacion y experimentacion con cuantizacion: el checkpoint incluye datos de fidelidad frente a BF16 (KL y top-1), lo que lo convierte en un caso practico para estudiar el impacto de la cuantizacion 6-bit en un modelo compacto.
- Despliegue en entornos con restricciones de memoria: al ocupar 1,27 GB, es viable en dispositivos Apple Silicon con poca RAM donde modelos mayores no caben.

## Benchmarks y rendimiento

La model card proporciona metricas de fidelidad de la cuantizacion frente al modelo BF16 (medidas en `mlx-lm 0.31.3`), no benchmarks estandar de tareas:

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| MLX 8-bit | 1,58 GB | 0,001099 | 97,51% | 0,000655 | 98,43% | 0,000917 | 97,64% | 6/7 |
| **MLX 6-bit** | **1,27 GB** | **0,003622** | **96,49%** | **0,003245** | **97,61%** | **0,003524** | **96,69%** | **6/7** |
| MLX 4-bit | 0,98 GB | 0,033129 | 90,06% | 0,038114 | 90,79% | 0,036385 | 90,10% | 6/7 |
| MLX 3-bit | 0,84 GB | 0,152931 | 79,49% | 0,192692 | 80,83% | 0,160870 | 79,85% | 6/7 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: 1,27 GB de pesos en 6-bit; la model card indica que cabe en cualquier Mac con Apple Silicon de 8 GB o mas con contexto de 32K+.
- GPU recomendadas: hardware Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra); no es compatible con GPU NVIDIA/AMD al usar el backend MLX.
- Cabe en GPU consumer: si, en cualquier Mac con Apple Silicon de 8 GB o mas.
- Opciones de despliegue: `mlx-lm >= 0.31.3` (comando `mlx_lm.generate`); no se indica soporte para vLLM, llama.cpp, Ollama ni TGI (formato MLX, no GGUF).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs kanana-2-o-1.3b MLX 6-bit | 1,29B (decodificador) | 32K+ | 96,49% top-1 vs BF16 en WikiText-2 | Kanana Open License | Hugging Face (MLX) |
| kakaocorp/kanana-2-o-1.3b (base) | ~1,53B total | no disponible | BF16 de referencia | Kanana Open License | Hugging Face |
| Xylolabs kanana-2-o-1.3b MLX 8-bit | 1,29B (decodificador) | 32K+ | 97,51% top-1 vs BF16 en WikiText-2 | Kanana Open License | Hugging Face (MLX) |
| Xylolabs kanana-2-o-1.3b MLX 4-bit | 1,29B (decodificador) | 32K+ | 90,06% top-1 vs BF16 en WikiText-2 | Kanana Open License | Hugging Face (MLX) |

No se dispone de comparativas con modelos de otras familias en la informacion proporcionada.

## Limitaciones y advertencias

- Esta cuantizacion es solo texto: no incluye los encoders de vision ni de audio del modelo base, por lo que no puede procesar imagenes ni audio.
- Idiomas limitados a coreano e ingles; el rendimiento en otros idiomas no esta garantizado.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado evaluaciones especificas de factualidad.
- La licencia Kanana Open License Agreement (`other`) puede imponer restricciones para uso comercial; es necesario revisar `LICENSE` y `NOTICE` antes de desplegar en produccion.
- Requiere `mlx-lm >= 0.31.3` y hardware Apple Silicon; no es portable a otros backends sin reconversion.
- La cuantizacion 6-bit introduce una perdida de fidelidad medible frente a BF16 (KL de 0,003622 en WikiText-2, top-1 del 96,49%).
- El recuento de parametros del repositorio no esta verificado; no se debe inferir el tamano de pesos ni la VRAM a partir de el.
- No se dispone de datos sobre sesgos conocidos ni sobre latencia/throughput en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/kanana-2-o-1.3b-MLX-6bit
- Modelo base: https://huggingface.co/kakaocorp/kanana-2-o-1.3b
- Version MLX 8-bit: https://huggingface.co/Xylolabs/kanana-2-o-1.3b-MLX-8bit
- Version MLX 4-bit: https://huggingface.co/Xylolabs/kanana-2-o-1.3b-MLX-4bit
- Version MLX 3-bit: https://huggingface.co/Xylolabs/kanana-2-o-1.3b-MLX-3bit
- LLM base: https://huggingface.co/kakaocorp/kanana-2-1.3b-instruct
- Encoder de vision: https://huggingface.co/kakaocorp/kanana-2-vision-encoder-tiny
- Encoder de audio: https://huggingface.co/kakaocorp/kanana-2-audio-encoder-tiny
- Blog de Kakao: https://tech.kakao.com/posts/853
- Repositorio de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
