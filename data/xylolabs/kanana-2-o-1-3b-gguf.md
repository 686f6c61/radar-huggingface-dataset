# Xylolabs/kanana-2-o-1.3b-GGUF

## Resumen

kanana-2-o-1.3b-GGUF es la version cuantizada en formato GGUF del modelo omnimodal kanana-2-o-1.3b de Kakao, publicada por Xylolabs para su uso con llama.cpp. El modelo original es un sistema multimodal de unos 1,53B parametros totales que entiende texto, imagen y audio, y responde siempre en texto; esta quantizacion conserva unicamente el modelo de lenguaje (1,29B) y descarta los codificadores de vision y audio, por lo que se trata de un modelo estrictamente de texto.

La relevancia de esta publicacion radica en que ofrece variantes cuantizadas calibradas con una matriz de importancia bilingue (coreano, ingles y codigo) para llama.cpp estandar, con tamanos que van de 1,55 GB (Q8_0) a 0,64 GB (IQ2_M), lo que permite ejecutar el modelo en GPU de consumo y en equipos con poca memoria. La model card incluye mediciones de divergencia KL y precision top-1 frente al BF16 de referencia en WikiText-2, chat y un conjunto held-out bilingue.

El modelo base esta orientado a coreano e ingles, con soporte de tool calling y una ventana de contexto que la model card ejemplifica en 32.768 tokens en los comandos de llama.cpp. La licencia es la Kanana Open License Agreement, heredada sin cambios del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo de lenguaje kanana-2-1.3b-instruct) |
| Parametros totales | 1.455.663.936 (1,46B) en los pesos del repo; el modelo original completo declara ~1,53B incluyendo codificadores de vision y audio |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (valor usado en los comandos de ejemplo de la model card) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS, Q3_K_M, IQ3_XS, IQ2_M |
| Idiomas soportados | Coreano (ko) e ingles (en) |
| Licencia | kanana-open-license (Kanana Open License Agreement) |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base kanana-2-o-1.3b es un modelo omnimodal compuesto por tres bloques: el LLM kanana-2-1.3b-instruct (1,29B parametros), un codificador de vision kanana-2-vision-encoder-tiny (98,7M) con un proyector MLP de fusion de parches 2x2 (6,8M), y un codificador de audio kanana-2-audio-encoder-tiny (122M) con un proyector 1-D C-Abstractor (11M). En esta version GGUF de Xylolabs los codificadores de vision y audio se han eliminado, de modo que solo queda el componente de lenguaje.

La cuantizacion se ha calibrado con una matriz de importancia (imatrix) bilingue en coreano, ingles y codigo, y requiere llama.cpp estandar en version b13072 o superior. La model card de Xylolabs no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo original; esa informacion no esta disponible en el material proporcionado.

## Capacidades

- Generacion de texto conversacional en coreano e ingles.
- Tool calling mediante la interfaz estandar `tools` de OpenAI, segun la model card del modelo base (en esta version GGUF solo aplica a peticiones de texto).
- Razonamiento multi-turno y conversaciones con contexto largo (hasta 32.768 tokens en los ejemplos).
- En el modelo original (no en esta quantizacion): comprension de imagen y documento, reconocimiento de voz con transcripcion multi-hablante (hasta 7 hablantes y 20 minutos), STT en streaming, traduccion coreano-ingles en streaming y spoken question answering.
- Soporte de plantilla de chat mediante `--jinja` en llama.cpp.

## Casos de uso

- Atencion al cliente en coreano e ingles: el modelo puede gestionar conversaciones multi-turno con hasta 32.768 tokens de contexto, suficiente para hilos largos con historial de tickets, y su tamano reducido permite desplegarlo en una sola GPU de consumo.
- Asistentes de codigo ligeros: al estar calibrado con una imatrix que incluye codigo, es adecuado para autocompletado y explicacion de fragmentos en entornos con recursos limitados, aunque no se han publicado benchmarks de codigo especificos.
- Tool calling en agentes sencillos: la interfaz `tools` compatible con OpenAI permite integrarlo en pipelines de function calling para consultas a APIs, extraccion estructurada o automatizacion de tareas.
- Despliegue en el borde (edge) y dispositivos con poca memoria: las variantes IQ3_XS (0,71 GB) e IQ2_M (0,64 GB) permiten ejecutar el modelo en equipos con menos de 1 GB de VRAM o en CPU, a costa de una perdida notable de precision (top-1 de 66-77% frente al BF16).
- Chat local en coreano: es una de las pocas opciones cuantizadas de 1,3B con soporte nativo de coreano, util para prototipos y demos en llama.cpp, Ollama o servidores llama-server.
- Evaluacion e investigacion de cuantizacion: la model card publica curvas de KL y top-1 por tamano, lo que lo convierte en un caso de estudio util para comparar estrategias de cuantizacion (Q_K frente a IQ_XS) en modelos multilingues pequenos.

## Benchmarks y rendimiento

La model card de Xylolabs publica mediciones de divergencia KL y precision top-1 frente a `kanana-2-o-1.3b-BF16.gguf` en WikiText-2 (80x512), Chat (33x512) y un conjunto held-out bilingue coreano/ingles/codigo (39x512):

| Quant | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Q8_0 | 1,55 GB | 0,001280 | 98,08% | 0,001007 | 98,24% | 0,001287 | 97,94% | 6/7 |
| Q6_K | 1,26 GB | 0,003979 | 96,28% | 0,003513 | 96,96% | 0,003609 | 96,67% | 6/7 |
| Q5_K_M | 1,08 GB | 0,009567 | 94,55% | 0,008914 | 95,56% | 0,009948 | 94,80% | 6/7 |
| Q4_K_M | 0,95 GB | 0,034470 | 89,98% | 0,033628 | 91,85% | 0,036189 | 90,50% | 6/7 |
| IQ4_XS | 0,84 GB | 0,036558 | 90,28% | 0,038066 | 91,31% | 0,040387 | 90,41% | 6/7 |
| Q3_K_M | 0,79 GB | 0,126906 | 82,75% | 0,127721 | 84,53% | 0,117037 | 83,89% | 6/7 |
| IQ3_XS | 0,71 GB | 0,198111 | 76,96% | 0,190549 | 81,44% | 0,205491 | 77,70% | 7/7 |
| IQ2_M | 0,64 GB | 0,453208 | 66,42% | 0,463775 | 69,72% | 0,485883 | 67,45% | 6/7 |

Las variantes por debajo de 4,5 bits por peso estan marcadas en la model card como destinadas a uso con memoria limitada. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 0,64 GB (IQ2_M) y 1,55 GB (Q8_0) solo para los pesos; hay que anadir la cache KV para el contexto elegido, que crece de forma proporcional a la longitud de contexto.
- GPU recomendadas: cualquier GPU con 2-4 GB de VRAM es suficiente para las variantes Q4_K_M o superiores con contexto moderado; para 32.768 tokens de contexto conviene una GPU con 8 GB o mas (RTX 3060, RTX 4060, RTX 4090) o descarga parcial de capas a CPU mediante `-ngl`.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna (GTX 1060 6 GB, RTX 2060, RTX 3050, etc.) e incluso en CPU.
- Opciones de despliegue: llama.cpp (llama-cli y llama-server, version b13072 o superior), y por compatibilidad GGUF, herramientas derivadas como Ollama o LM Studio; no se menciona soporte de vLLM o TGI para este repo.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| kanana-2-o-1.3b-GGUF (este) | 1,46B (solo LLM) | 32.768 | ko, en | kanana-open-license | GGUF |
| kanana-2-o-1.3b (original) | ~1,53B (con vision y audio) | no disponible | ko, en (+ multimodal) | kanana-open-license | safetensors y variante w4a16 |
| kanana-2-1.3b-instruct | 1,29B | no disponible | ko, en | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos frente a otros modelos de tamano similar en la informacion proporcionada.

## Limitaciones y advertencias

- Esta quantizacion es solo de texto: no incluye los codificadores de vision ni de audio del modelo original, por lo que no puede procesar imagenes ni audio.
- Las cuantizaciones por debajo de 4,5 bits por peso (IQ4_XS, Q3_K_M, IQ3_XS, IQ2_M) muestran una degradacion significativa de la precision top-1 (hasta 66,42% en IQ2_M en WikiText-2) y deben reservarse para entornos con memoria muy limitada.
- El soporte multilingue se limita a coreano e ingles; no hay datos sobre otros idiomas.
- Riesgo de alucinacion propio de un modelo de 1,3B: no se han publicado evaluaciones de factualidad ni de seguridad.
- La licencia Kanana Open License Agreement es una licencia "other" con terminos propios; es necesario revisar LICENSE y NOTICE antes de cualquier uso comercial.
- Requiere llama.cpp b13072 o superior; versiones anteriores pueden no cargar correctamente estos GGUF.
- No se han publicado datos de sesgos, toxicidad ni evaluaciones de robustez en la informacion disponible.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Xylolabs/kanana-2-o-1.3b-GGUF
- Modelo base: https://huggingface.co/kakaocorp/kanana-2-o-1.3b
- Modelo de lenguaje base: https://huggingface.co/kakaocorp/kanana-2-1.3b-instruct
- Codificador de vision: https://huggingface.co/kakaocorp/kanana-2-vision-encoder-tiny
- Codificador de audio: https://huggingface.co/kakaocorp/kanana-2-audio-encoder-tiny
- Blog de Kakao sobre kanana-2-o-1.3b: https://tech.kakao.com/posts/853
- Repositorio de Xylolabs (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- Papers referenciados en los tags del Hub: arXiv:2605.27984 y arXiv:2604.19782
