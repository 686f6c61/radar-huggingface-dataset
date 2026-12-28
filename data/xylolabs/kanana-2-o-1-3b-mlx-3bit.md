# Xylolabs/kanana-2-o-1.3b-MLX-3bit

## Resumen

`Xylolabs/kanana-2-o-1.3b-MLX-3bit` es una cuantizacion a 3 bits en formato MLX del modelo `kakaocorp/kanana-2-o-1.3b`, un modelo omnimodal compacto de Kakao que entiende texto, imagen y audio y responde en texto. El modelo base combina un LLM de 1,29B parametros (`kanana-2-1.3b-instruct`) con un codificador de vision tiny de 98,7M y un codificador de audio tiny de 122M, para un total de aproximadamente 1,53B parametros.

Esta variante de Xylolabs reduce el peso a 0,84 GB (frente a los 1,58 GB de la version de 8 bits) manteniendo `embed_tokens` y `lm_head` en 8 bits y las proyecciones del decodificador de texto en 3 bits con agrupacion `g64`. Esta pensada para ejecucion local en hardware Apple Silicon mediante `mlx-lm >= 0.31.3`.

Su relevancia Practica esta en que permite desplegar un modelo multimodal y multilingue (coreano e ingles) en portatiles y equipos de sobremesa con memoria unificada, a costa de una perdida de calidad medible en discrepancia KL y acuerdo top-1 frente a BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (LLM + codificador de vision + codificador de audio); el LLM base es `step3p5` segun las etiquetas del repo |
| Parametros totales | ~1,53B en el modelo base (~1,29B LLM, 98,7M vision, 6,8M proyector de vision, 122M audio, 11M proyector de audio) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | MLX 3 bits: proyecciones del decodificador de texto en 3 bits `g64`, `embed_tokens` y `lm_head` en 8 bits `g64`, normas en BF16. Existen variantes MLX de 4, 6 y 8 bits del mismo autor |
| Idiomas soportados | Coreano (ko) e ingles (en); las etiquetas del repo incluyen tambien arabe (ar) |
| Licencia | Kanana Open License Agreement (etiquetada como `other`, con `license_name: kanana-open-license`) |
| Formato de pesos | safetensors en formato MLX (`mlx`, `quantized`); repo de 0,8 GB |

## Arquitectura y entrenamiento

El modelo base es un sistema omnimodal que acopla tres componentes: el LLM `kanana-2-1.3b-instruct` (1,29B), el codificador de vision `kanana-2-vision-encoder-tiny` (98,7M) con un proyector `2x2 patch merger` basado en MLP (6,8M), y el codificador de audio `kanana-2-audio-encoder-tiny` (122M) con un proyector `1-D C-Abstractor` (11M). El resultado es un modelo de 1,53B parametros que procesa texto, imagenes y audio en una misma peticion y genera siempre texto. La etiqueta `step3p5` del repo apunta a una arquitectura de tipo transformer, aunque la model card no detalla el numero de capas, dimensiones o mecanismo de atencion.

Esta variante concreta no ha sido entrenada: es una cuantizacion post-entrenamiento generada por Xylolabs con su pipeline de GPTQ (`tensix-bfp-gptq`). El ajuste de cuantizacion asigna 3 bits a las proyecciones del decodificador de texto con grupos de 64 elementos (`g64`), mantiene en 8 bits `embed_tokens` y `lm_head` para proteger la calidad de la capa de entrada y de la cabeza de salida, y conserva las normas en BF16. La model card del cuantizador reporta datos de divergencia KL y acuerdo top-1 frente a BF16 en WikiText-2, chat y texto bilingue retenido, medidos con `mlx-lm 0.31.3`. No se proporcionan datos sobre volumen de tokens de entrenamiento, composicion del dataset ni uso de RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto conversacional en coreano e ingles.
- Comprension de imagen y de documentos (el modelo base es omnimodal).
- Reconocimiento de voz (STT) con soporte de streaming, emitiendo texto en bloques cortos de baja latencia.
- Traduccion de voz entre coreano e ingles durante la recepcion del audio.
- Reconocimiento de hablantes multiples (ASR multi-hablante): transcripcion de conversaciones de hasta 7 hablantes y hasta 20 minutos, con etiquetas de hablante y marcas de tiempo.
- Preguntas y respuestas habladas (spoken question answering).
- Tool calling desde peticiones escritas o habladas mediante la interfaz estandar `tools` de OpenAI.
- Procesamiento conjunto de modalidades en una misma peticion (por ejemplo, preguntar por voz sobre una imagen o instruir por texto sobre un clip de audio).
- En esta variante MLX 3 bits, el pipeline declarado es `text-generation`.

## Casos de uso

- Subtitulado en directo en dispositivos Apple: el modelo base emite texto en bloques cortos mientras llega el audio, lo que permite generar subtitulos con baja latencia en un MacBook sin depender de la nube.
- Interpretacion simultanea coreano-ingles en reuniones: aprovecha la traduccion de streaming del modelo base; la cuantizacion de 3 bits reduce el espacio en memoria, aunque debe asumirse menor fidelidad que en variantes de 4 bits o superiores.
- Transcripcion de reuniones con multiples hablantes: soporta hasta 7 hablantes con etiquetas y marcas de tiempo, util para generar actas en local con proteccion de datos.
- Asistentes de voz con tool calling: permite lanzar funciones desde peticiones habladas o escritas mediante el esquema `tools` de OpenAI, integrrable en agentes locales.
- Prototipado multimodal en investigacion: el tamano reducido (0,84 GB en disco) facilita ejecutar experimentos de texto, imagen y audio en un mismo portatil Apple Silicon.
- Aplicaciones de accesibilidad en coreano: dictado y descripcion de imagenes con un modelo que cabe en memoria unificada y no requiere conectividad.
- Evaluacion comparativa de cuantizacion: util para medir el impacto de 3 bits frente a BF16 y frente a las variantes de 4, 6 y 8 bits del mismo autor, con metricas KL y top-1 publicadas.

## Benchmarks y rendimiento

La model card del cuantizador publica metricas de fidelidad frente a BF16 en `mlx-lm 0.31.3`, no benchmarks de tareas (MMLU, HumanEval, GSM8K no aparecen). Se reproduce la tabla comparativa de variantes del mismo autor:

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Comprobacion de respuestas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| MLX 8-bit | 1,58 GB | 0,001099 | 97,51% | 0,000655 | 98,43% | 0,000917 | 97,64% | 6/7 |
| MLX 6-bit | 1,27 GB | 0,003622 | 96,49% | 0,003245 | 97,61% | 0,003524 | 96,69% | 6/7 |
| MLX 4-bit | 0,98 GB | 0,033129 | 90,06% | 0,038114 | 90,79% | 0,036385 | 90,10% | 6/7 |
| MLX 3-bit | 0,84 GB | 0,152931 | 79,49% | 0,192692 | 80,83% | 0,160870 | 79,85% | 6/7 |

Se puede observar que el salto de 4 a 3 bits dispara la divergencia KL de forma marcada (de ~0,033 a ~0,153 en WikiText-2) y reduce el acuerdo top-1 de ~90% a ~79%, mientras que la comprobacion cualitativa de respuestas se mantiene en 6/7 en todas las variantes. El modelo base incluye referencias a dos articulos arXiv (`2605.27984` y `2604.19782`), pero no se han detallado en la informacion disponible los resultados que contienen.

## Requisitos de hardware

- VRAM/memoria: el repo de la cuantizacion ocupa 0,8 GB, con un peso reportado de 0,84 GB para la variante MLX 3-bit. La memoria necesaria en ejecucion debe sumar el coste de las KV cache, que no ha sido publicado; el autor no ofrece cifras de VRAM.
- GPU recomendadas: no hay recomendaciones oficiales; el formato MLX solo se ejecuta en hardware Apple Silicon (series M1, M2, M3, M4), no en GPU NVIDIA.
- GPU de consumo: en el ecosistema consumer de Apple Silicon cabe holgadamente en los modelos con 8 GB de memoria unificada (por ejemplo, MacBook Air base), dado el tamano de los pesos.
- Despliegue: `mlx-lm >= 0.31.3` con los comandos de `mlx_lm.generate`. No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI, al estar en formato MLX y no en GGUF ni safetensors estandar de esas herramientas.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs kanana-2-o-1.3b MLX 3-bit | ~1,53B (base) | No disponible | MLX 3-bit, 0,84 GB | Kanana Open License | Hugging Face |
| Xylolabs kanana-2-o-1.3b MLX 4-bit | ~1,53B (base) | No disponible | MLX 4-bit, 0,98 GB | Kanana Open License | Hugging Face |
| Xylolabs kanana-2-o-1.3b MLX 8-bit | ~1,53B (base) | No disponible | MLX 8-bit, 1,58 GB | Kanana Open License | Hugging Face |
| kakaocorp/kanana-2-o-1.3b | ~1,53B | No disponible | Pesos completos (BF16) | Kanana Open License | Hugging Face |
| kakaocorp/kanana-2-o-1.3b-w4a16 | ~1,53B | No disponible | W4A16 (rama `w4a16`) | Kanana Open License | Hugging Face |

No se han proporcionado modelos de terceros comparables en la informacion disponible.

## Limitaciones y advertencias

- La cuantizacion a 3 bits implica una degradacion notable frente a BF16: la divergencia KL en WikiText-2 sube a 0,153 y el acuerdo top-1 baja a ~79,5%, muy por debajo de las variantes de 4 bits o superiores. Para tareas sensibles a la precision conviene usar 4, 6 u 8 bits.
- Solo esta destinado a hardware Apple Silicon: el formato MLX no es portable a entornos CUDA ni a la mayoria de plataformas de inferencia en servidor.
- La model card del modelo base declara capacidades omnimodales (vision, audio, streaming STT), pero el pipeline declarado de esta cuantizacion es `text-generation`; no hay confirmacion en la informacion disponible de que los componentes de vision y audio esten incluidos o funcionales en estos pesos.
- Cobertura linguistica limitada a coreano e ingles (las etiquetas incluyen arabe, pero la model card del base solo menciona coreano e ingles); rendimiento en otros idiomas no garantizado.
- Sesgos: no hay informacion sobre sesgos conocidos; el modelo base remite a las guias de IA responsable de Kakao, sin detalle publico en esta model card.
- Riesgo de alucinacion: probable como en cualquier LLM de ~1,3B, y acentuado por el 3 bits; la comprobacion cualitativa 6/7 de las variantes sugiere que puede fallar respuestas factuales.
- Restricciones de licencia: la Kanana Open License Agreement obliga a cumplir las leyes aplicables y las guias de IA responsable de Kakao, y estas obligaciones se trasladan a terceros que redistribuyan los archivos. Conviene revisar `LICENSE` y `NOTICE` antes de uso comercial.
- Longitud de contexto no documentada; no asumir ventanas largas en produccion sin verificacion.
- Revision especifica del base usada: `5112669c1f03`; actualizaciones del modelo base pueden no estar reflejadas en esta cuantizacion.

## Enlaces

- Modelo cuantizado: https://huggingface.co/Xylolabs/kanana-2-o-1.3b-MLX-3bit
- Modelo base: https://huggingface.co/kakaocorp/kanana-2-o-1.3b
- Revision del base usada: https://huggingface.co/kakaocorp/kanana-2-o-1.3b/tree/5112669c1f031c13c2e648c23fdaaa6e33ad88e3
- Variantes del mismo autor: https://huggingface.co/Xylolabs/kanana-2-o-1.3b-MLX-4bit · https://huggingface.co/Xylolabs/kanana-2-o-1.3b-MLX-6bit · https://huggingface.co/Xylolabs/kanana-2-o-1.3b-MLX-8bit
- Guia de ejecucion: https://modelzoo.xylolabs.com/m/kanana-2-o-1.3b-mlx-3bit/
- `mlx-lm`: https://github.com/ml-explore/mlx-lm
- Pipeline de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog de Kakao: https://tech.kakao.com/posts/853
- LLM base: https://huggingface.co/kakaocorp/kanana-2-1.3b-instruct
- Codificador de vision: https://huggingface.co/kakaocorp/kanana-2-vision-encoder-tiny
- Codificador de audio: https://huggingface.co/kakaocorp/kanana-2-audio-encoder-tiny
- Articulos arXiv referenciados en las etiquetas: https://arxiv.org/abs/2605.27984 · https://arxiv.org/abs/2604.19782
- Guias de IA responsable de Kakao: https://www.kakaocorp.com/page/responsible/detail/guidelinesForResponsibleAI
