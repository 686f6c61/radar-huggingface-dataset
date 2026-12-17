# Xylolabs/kanana-2-o-1.3b-MLX-4bit

## Resumen

kanana-2-o-1.3b-MLX-4bit es una cuantizacion en 4 bits para MLX del modelo omnimodal kanana-2-o-1.3b de Kakao, orientada a ejecucion local en Apple Silicon. La cuantizacion la publica Xylolabs y conserva unicamente el decodificador de texto del modelo original (0,98 GB), omitiendo los codificadores de vision y audio. Se distribuye como safetensors para `mlx-lm >= 0.31.3`.

El modelo base es un modelo omnimodal compacto de aproximadamente 1,53B parametros totales (1,29B de LLM, 98,7M de vision, 122M de audio y proyectores) especializado en coreano e ingles, capaz de comprender texto, imagen y audio y responder en texto, incluyendo reconocimiento de voz con multiples hablantes y tool calling. Esta variante cuantizada reduce el peso a menos de 1 GB para encajar en cualquier Mac con 8 GB o mas de memoria unificada con contextos de 32K o superiores.

Su relevancia practica es doble: por un lado, permite probar un modelo multilingue coreano-ingles de Kakao en portatiles Apple sin GPU dedicada; por otro, la model card documenta con detalle la perdida de fidelidad frente a BF16 (divergencia KL y acuerdo top-1), lo que facilita decidir entre las variantes de 3, 4, 6 y 8 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (LLM kanana-2-1.3b-instruct); en esta variante solo el decodificador de texto |
| Parametros totales | 1,29B en el LLM base; ~1,53B en el modelo omnimodal completo (no disponible el recuento exacto tras cuantizar) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada; la model card indica que cabe con contexto de 32K o mas en Mac de 8 GB+ |
| Tipos de cuantizacion | 4-bit (proyecciones del decodificador en 4-bit `g64`; `embed_tokens` y `lm_head` en 8-bit `g64`; normas en BF16) |
| Idiomas soportados | Coreano (ko) e ingles (en) |
| Licencia | Kanana Open License Agreement (`other`, `kanana-open-license`) |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo base kanana-2-o-1.3b es un modelo omnimodal construido sobre el LLM kanana-2-1.3b-instruct (1,29B parametros) al que se anaden un codificador de vision tiny (98,7M) con proyector MLP de fusion de parches 2x2 (6,8M) y un codificador de audio tiny (122M) con proyector 1-D C-Abstractor (11M). Esta variante MLX 4-bit elimina ambos codificadores y sus proyectores, de modo que solo queda el decodificador de texto cuantizado.

La cuantizacion aplica 4 bits con grupo de 64 (`g64`) a las proyecciones del decodificador, mantiene `embed_tokens` y `lm_head` en 8 bits `g64` y deja las capas de normalizacion en BF16, una mezcla pensada para limitar la degradacion en las capas mas sensibles. La model card incluye ablaciones de cuantizacion RTN y curvas de divergencia KL frente a tamano. No se proporcionan en la informacion disponible datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. El ecosistema del modelo base incluye un modelo borrador `dflash2` de ~259M parametros para decodificacion especulativa y un checkpoint `w4a16`.

## Capacidades

- Generacion de texto conversacional en coreano e ingles.
- Razonamiento y respuesta a preguntas generales (la model card cita una comprobacion de respuestas de 6/7 frente a BF16).
- Tool calling mediante la interfaz estandar `tools` de OpenAI en el modelo base (en esta variante de solo texto, a partir de peticiones escritas).
- En el modelo base completo (no en esta cuantizacion): comprension de imagen y documento, reconocimiento de voz con hasta 7 hablantes y 20 minutos, transcripcion y traduccion en streaming coreano-ingles, y preguntas habladas con respuesta en texto.
- Capacidades multilingues limitadas a coreano e ingles.
- No disponible: modo thinking explicito, soporte de audio o vision en esta variante.

## Casos de uso

- Chat local en Mac: ejecutar un asistente conversacional coreano-ingles completamente offline en un Mac con 8 GB o mas de memoria unificada, usando `mlx_lm.generate` o `mlx_lm.server`, sin depender de APIs externas.
- Prototipado de aplicaciones MLX: validar pipelines de generacion de texto en Python con MLX antes de integrar el modelo omnimodal completo o una cuantizacion de mayor precision.
- Atencion al cliente en coreano: desplegar un asistente de primera linea para consultas frecuentes en coreano e ingles, con la ventaja de que el modelo cabe en hardware de portatil para entornos de desarrollo y demos.
- Evaluacion de degradacion por cuantizacion: usar las metricas publicadas (KL y top-1 sobre WikiText-2, chat y texto bilingue) para comparar 3, 4, 6 y 8 bits y elegir el punto de equilibrio entre 0,84 GB y 1,58 GB segun la tolerancia a perdida de calidad.
- Generacion de texto en pipelines de CI: integrar el modelo en pruebas automatizadas de generacion de texto en coreano con requisitos de memoria muy bajos, aprovechando el formato safetensors y la libreria `mlx-lm`.
- Tool calling en asistentes de escritorio: conectar el modelo a funciones locales mediante la interfaz `tools` de OpenAI para tareas como consultar datos o lanzar acciones desde una aplicacion de escritorio en macOS.
- Investigacion sobre cuantizacion mixta: reproducir el esquema 4-bit `g64` con embeddings y `lm_head` en 8 bits como referencia para experimentos de compresion de LLM pequenos.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad frente a BF16 medidas con `mlx-lm 0.31.3` sobre WikiText-2, chat y texto bilingue reservado:

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| MLX 8-bit | 1,58 GB | 0,001099 | 97,51% | 0,000655 | 98,43% | 0,000917 | 97,64% | 6/7 |
| MLX 6-bit | 1,27 GB | 0,003622 | 96,49% | 0,003245 | 97,61% | 0,003524 | 96,69% | 6/7 |
| MLX 4-bit | 0,98 GB | 0,033129 | 90,06% | 0,038114 | 90,79% | 0,036385 | 90,10% | 6/7 |
| MLX 3-bit | 0,84 GB | 0,152931 | 79,49% | 0,192692 | 80,83% | 0,160870 | 79,85% | 6/7 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el checkpoint pesa 0,98 GB en disco; la model card indica que cabe en cualquier Mac con Apple Silicon y 8 GB o mas de memoria unificada con contexto de 32K o superior.
- GPU recomendadas: cualquier chip Apple Silicon (serie M); no aplica a GPU NVIDIA o AMD porque el formato es MLX.
- Cabe en GPU de consumo: si, en Macs con 8 GB o mas de memoria unificada; no es ejecutable en GPUs de consumo no Apple con MLX.
- Opciones de despliegue: `mlx-lm >= 0.31.3` (`mlx_lm.generate`, `mlx_lm.server`); no disponible para vLLM, llama.cpp, Ollama o TGI en este formato.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs kanana-2-o-1.3b-MLX-4bit | 1,29B (solo texto) | no disponible (soporta 32K+ en 8 GB) | 90,06% top-1 en WikiText-2 frente a BF16 | Kanana Open License | Hugging Face, formato MLX |
| Xylolabs kanana-2-o-1.3b-MLX-8bit | 1,29B (solo texto) | no disponible | 97,51% top-1 en WikiText-2 | Kanana Open License | Hugging Face, formato MLX |
| kakaocorp kanana-2-o-1.3b (BF16) | ~1,53B (texto, vision y audio) | no disponible | referencia BF16 | Kanana Open License | Hugging Face, safetensors |
| kakaocorp kanana-2-o-1.3b-w4a16 | ~1,53B | no disponible | no disponible | Kanana Open License | Hugging Face, rama `w4a16` |

## Limitaciones y advertencias

- Esta variante omite los codificadores de vision y audio: no puede procesar imagenes ni audio aunque el modelo base si pueda.
- La cuantizacion a 4 bits reduce el acuerdo top-1 al ~90% frente a BF16, con una KL de 0,033-0,038; para tareas sensibles a la precision conviene valorar las variantes de 6 u 8 bits.
- Solo soporta coreano e ingles; no hay datos sobre otros idiomas.
- La licencia Kanana Open License Agreement (`other`) puede imponer restricciones al uso comercial; es necesario revisar `LICENSE` y `NOTICE` antes de desplegar en produccion.
- Riesgo de alucinacion propio de un modelo de 1,3B parametros; no se han publicado evaluaciones de seguridad o sesgo en la informacion disponible.
- El recuento de parametros de la etiqueta de Hugging Face no esta verificado y no debe usarse para inferir tamano de pesos ni VRAM.
- Depende de `mlx-lm >= 0.31.3` y de hardware Apple Silicon; no es portable a otros runtimes sin reconversion.
- El modelo base se publico el 2026/12/11 y esta cuantizacion el 2026/12/11, con solo 67 descargas: el ecosistema y la validacion comunitaria son todavia muy limitados.

## Enlaces

- Hugging Face (esta cuantizacion): https://huggingface.co/Xylolabs/kanana-2-o-1.3b-MLX-4bit
- Modelo base: https://huggingface.co/kakaocorp/kanana-2-o-1.3b
- Revision del modelo base citada: https://huggingface.co/kakaocorp/kanana-2-o-1.3b/tree/5112669c1f031c13c2e648c23fdaaa6e33ad88e3
- Rama cuantizada w4a16: https://huggingface.co/kakaocorp/kanana-2-o-1.3b/tree/w4a16
- Modelo borrador para decodificacion especulativa: https://huggingface.co/kakaocorp/kanana-2-o-1.3b/tree/dflash2
- LLM base: https://huggingface.co/kakaocorp/kanana-2-1.3b-instruct
- Codificador de vision: https://huggingface.co/kakaocorp/kanana-2-vision-encoder-tiny
- Codificador de audio: https://huggingface.co/kakaocorp/kanana-2-audio-encoder-tiny
- Blog de Kakao: https://tech.kakao.com/posts/853
- Variantes MLX de Xylolabs: https://huggingface.co/Xylolabs/kanana-2-o-1.3b-MLX-8bit , https://huggingface.co/Xylolabs/kanana-2-o-1.3b-MLX-6bit , https://huggingface.co/Xylolabs/kanana-2-o-1.3b-MLX-3bit
- Repositorio de herramientas de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Papers referenciados en las etiquetas (arXiv): 2605.27984 y 2604.19782
