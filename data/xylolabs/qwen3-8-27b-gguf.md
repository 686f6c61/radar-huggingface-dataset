# Xylolabs/Qwen3.8-27B-GGUF

## Resumen

Xylolabs/Qwen3.8-27B-GGUF es una coleccion de cuantizaciones GGUF del modelo Qwen/Qwen3.8-27B, publicada por Xylolabs para su uso con llama.cpp (version b12343 o posterior) sobre CUDA, Metal o CPU. El modelo base tiene aproximadamente 26.900 millones de parametros y la variante cuantizada conserva la naturaleza multimodal del original, con pipeline image-text-to-text. El repositorio incluye desde cuantizaciones de alta precision (Q8_0, ~29 GB) hasta opciones muy agresivas (IQ1_S, ~6,2 GB), cubriendo tanto entornos de servidor como equipos con memoria limitada.

La publicacion es relevante porque ofrece datos verificables de degradacion de calidad por cuantizacion (KL frente a WikiText-2 y conjuntos held-out y de chat), asi como soporte de decodificacion especulativa mediante la cabeza MTP (multi-token prediction) incluida en los ficheros de Q2_K a Q8_0, que acelera la generacion en hasta 1,66x segun las mediciones del autor en una NVIDIA H200. Todo el proyecto se distribuye bajo licencia Apache 2.0.

La ficha se centra en la informacion efectivamente publicada sobre la cuantizacion y el modelo base; los datos no reflejados en la documentacion se marcan explicitamente como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) del modelo base Qwen/Qwen3.8-27B; no se detalla la arquitectura interna en la documentacion de la cuantizacion |
| Parametros totales | 26.895.998.464 (~26,9B) segun metadatos del Hub |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la model card; los ejemplos CLI usan -c 8192 |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_XS-imat, Q3_K_M, IQ3_M, IQ3_S, Q2_K, IQ2_S, IQ2_XS, IQ2_XXS, IQ1_M, IQ1_S |
| Idiomas soportados | Ingles (en) y coreano (ko), segun metadatos; no se listan mas idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

La informacion disponible corresponde a una cuantizacion sobre Qwen/Qwen3.8-27B. El modelo base es un transformer multimodal con pipeline image-text-to-text y ~26,9B parametros; no se publican detalles de composicion del dataset de entrenamiento, numero de tokens, tecnicas de alineamiento (RLHF/DPO) ni innovaciones del modelo original en la model card de esta cuantizacion.

En el frente de optimizacion de inferencia, los ficheros de Q2_K a Q8_0 incluyen la cabeza MTP (multi-token prediction), desactivada por defecto y activable en llama.cpp b13589 o posterior con los flags `--spec-type draft-mtp --spec-draft-n-max 3`. El autor reporta que Q4_K_M alcanza 90 tok/s en una NVIDIA H200 con decodificacion estandar y 1,66x mas rapido con MTP; advierte que la salida greedy puede diferir de la decodificacion plana porque los logits del modelo objetivo cambian con el tamano de batch.

Tambien se documenta el proceso de cuantizacion mediante tabla de KL frente a WikiText-2 (y conjuntos held-out y de chat), con advertencia explicita de que las cuantizaciones por debajo de 4,5 bpw (Q4_K_S, IQ4_XS-imat, Q3 e inferiores) estan pensadas para entornos con poca memoria.

## Capacidades

- Generacion de texto conversacional multi-turno (etiqueta "conversational" en el Hub).
- Entrada de imagenes en modo servidor (`llama-server` acepta image input; los ejemplos locales para `llama-cli` recomiendan `--no-mmproj`).
- Razonamiento opcional: el autor indica desactivar el modo de pensamiento con `--chat-template-kwargs '{"enable_thinking":false}'`.
- Decodificacion especulativa con MTP en los ficheros Q2_K a Q8_0 (b13589+).
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Multilingue limitado a ingles y coreano segun los metadatos.
- No se documentan en la model card capacidades de tool calling, agentes, audio o vision extendida.

## Casos de uso

- Despliegue de asistente multimodal en servidor local: con `llama-server` y el flag de imagen, el modelo atiende consultas sobre imagenes en un entorno on-prem con CUDA o Metal.
- Ejecucion en CPU o portatiles con una cuantizacion IQ2_S (8,4 GB) o IQ1_M (6,7 GB): el autor documenta 33/33 + 7/7 respuestas correctas para IQ2_S, por lo que es viable para prototipos en maquinas sin GPU dedicada.
- Chat conversacional en produccion con Q5_K_M (19,9 GB): ofrece KL bajo en WikiText-2 (0,0031) y cabe en GPUs de 24 GB.
- Aceleracion de generacion en inferencia de servidor: activando MTP en H200 con Q4_K_M se alcanza 1,66x de throughput, adecuado para endpoints con SLA de latencia ajustado.
- Evaluacion y comparativa de cuantizaciones: la tabla de KL y los tests de respuestas permiten elegir el punto de equilibrio calidad/tamano antes de pasar a produccion.
- Integracion en pipelines de fuerte compresion para entornos edge: las variantes Q3_K_M (13,1 GB) o IQ3_M (12,6 GB) mantienen un KL de 0,024-0,028 en WikiText-2, util cuando la VRAM esta restringida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks tipo MMLU, HumanEval o GSM8K en la informacion disponible. El autor si publica una tabla de calidad de cuantizacion (KL frente a WikiText-2, held-out y chat) y un recuento de respuestas correctas:

| Cuantizacion | Tamano (GB) | WikiText-2 KL | Held-out KL | Chat KL | Respuestas correctas |
|---|---:|---:|---:|---:|---|
| Q8_0 | 29,047 | 0,000867 | 0,001067 | 0,002304 | — |
| Q6_K | 24,168 | 0,001277 | 0,002040 | 0,002421 | 7/7 |
| Q5_K_M | 19,869 | 0,003144 | 0,006067 | 0,006818 | — |
| Q4_K_M | 16,564 | 0,007451 | 0,018714 | 0,014151 | 33/33 + 7/7 |
| Q4_K_S | 15,342 | 0,011513 | 0,027577 | 0,017392 | — |
| IQ4_XS-imat | 15,309 | 0,017617 | 0,032699 | 0,032862 | — |
| Q3_K_M | 13,142 | 0,024496 | 0,061258 | 0,035113 | — |
| IQ3_M | 12,595 | 0,027598 | 0,066934 | 0,039330 | — |
| IQ3_S | 12,041 | 0,034623 | 0,080145 | 0,049603 | — |
| Q2_K | 9,949 | 0,083321 | 0,182746 | 0,106677 | — |
| IQ2_S | 8,423 | 0,149495 | 0,265675 | 0,219568 | 33/33 + 7/7 |
| IQ2_XS | 7,626 | 0,208699 | 0,356363 | 0,341042 | 31/33 + 7/7 |
| IQ2_XXS | 7,206 | 0,252642 | 0,422744 | 0,416447 | 29/33 + 6/7 |
| IQ1_M | 6,729 | 0,347792 | 0,524734 | 0,459252 | 31/33 + 7/7 |
| IQ1_S | 6,192 | 0,507723 | 0,706863 | 0,752243 | 22/33 + 5/7 |

Notas del autor: las cuantizaciones por debajo de 4,5 bpw se destinan a equipos con memoria limitada; en las filas marcadas con † la calibracion solapa con el test de chat, por lo que la comparativa fiable es WikiText-2 y held-out. El referente BF16 obtiene 33/33 + 7/7 respuestas correctas. Rendimiento en H200 con Q4_K_M: 90 tok/s (decodificacion plana) y 1,66x con MTP.

## Requisitos de hardware

- VRAM aproximada segun tamano de fichero: Q8_0 ~29,0 GB; Q6_K ~24,2 GB; Q5_K_M ~19,9 GB; Q4_K_M ~16,6 GB; Q4_K_S ~15,3 GB; IQ4_XS-imat ~15,3 GB; Q3_K_M ~13,1 GB; IQ3_M ~12,6 GB; IQ3_S ~12,0 GB; Q2_K ~9,9 GB; IQ2_S ~8,4 GB; IQ2_XS ~7,6 GB; IQ2_XXS ~7,2 GB; IQ1_M ~6,7 GB; IQ1_S ~6,2 GB. Adicionalmente hay que sumar el overhead del KV cache segun contexto.
- GPUs recomendadas: el autor solo aporta mediciones explicitas en NVIDIA H200 (Q4_K_M, 90 tok/s). Para GPUs de consumo: Q5_K_M (~20 GB) y Q4_K_M (~16,6 GB) entran en RTX 4090 (24 GB); Q3_K_M y IQ3_M (~12-13 GB) caben en GPUs de 16 GB; IQ2_S o IQ1_M caben en GPUs de 8-12 GB.
- Tambien funciona en CPU y Metal segun la documentacion.
- Despliegue: llama.cpp (llama-cli, llama-server) b12343 o posterior; MTP requiere b13589+. No se citan otras opciones (vLLM, Ollama, TGI) en la model card.
- Latencia y throughput: 90 tok/s con Q4_K_M en H200 en decodificacion plana; 1,66x con MTP. No hay mas cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion disponible | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.8-27B-GGUF | ~26,9B | no disponible | 15 variantes GGUF | Apache 2.0 | Punto de partida de esta ficha; incluye MTP y tabla de KL |
| Qwen/Qwen3.8-27B | ~26,9B | no disponible | Pesos originales | Apache 2.0 (segun modelo base) | Referencia BF16 (33/33 + 7/7 respuestas) |
| Xylolabs/Qwen3.8-27B-GGUF cuantizaciones IQ2/IQ1 | ~26,9B | no disponible | IQ2_S a IQ1_S | Apache 2.0 | Mismo modelo, orientado a entornos con poca memoria |
| Otros modelos Qwen3.8-27B GGUF de terceros | ~26,9B | no disponible | no disponible | no disponible | No se han detallado en la informacion disponible |

No se dispone de comparativas con modelos de la misma categoria (p. ej. Llama-3.x 27B/32B o Mistral 30B) en la documentacion; los datos equivalentes habria que buscarlos fuera de esta fuente.

## Limitaciones y advertencias

- Idiomas: solo se declaran ingles y coreano; el castellano no aparece en la lista y su calidad no esta avalada.
- Riesgo de alucinacion: no se documenta, pero las cuantizaciones por debajo de 4,5 bpw muestran un aumento notable de KL (0,08-0,75 en WikiText-2/chat) y perdida de respuestas correctas (hasta 22/33 en IQ1_S).
- MTP puede alterar la salida greedy: el autor advierte que los logits del objetivo cambian con el tamano de batch, por lo que la salida con MTP activado no es identica a decodificacion plana.
- Advertencia del autor sobre calibracion: en las cuantizaciones marcadas con † la calibracion solapa con el test de chat, por lo que las cifras de Chat KL no son comparables directamente.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar terminos del modelo base Qwen original por si hay condiciones adicionales no reflejadas en esta card.
- La model card no documenta longitud de contexto maxima, tool calling ni soporte de agentes, por lo que su uso en produccion dependera de verificarlos con el modelo base.
- El repositorio ocupa 205,9 GB; descargar la coleccion completa puede no ser viable para todos los entornos, recomendandose seleccionar cuantizacion via etiqueta (`-hf ...:Q5_K_M`).

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.8-27B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/qwen3.8-27b-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Documentacion de benchmarks del autor: BENCHMARKS.md dentro del repositorio
