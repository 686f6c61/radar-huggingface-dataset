# Xylolabs/WeMM-Embedding-Omni-5B-GGUF

## Resumen

WeMM-Embedding-Omni-5B-GGUF es una version cuantizada en formato GGUF del modelo de embeddings multimodales tencent/WeMM-Embedding-Omni-5B, publicada por Xylolabs para su uso con llama.cpp. Convierte el modelo original (4.205.131.776 parametros segun los metadatos del Hub, etiquetado como "5B" en el nombre) en pesos consumibles por llama-server y el resto del ecosistema ggml, con soporte de recuperacion texto-texto y texto-imagen mediante un proyector multimodal (`mmproj`) separado.

El modelo incorpora decodificacion Matryoshka (MRL): la representacion puede truncarse a dimensiones de 64 hasta 4096 y renormalizarse en BF16, lo que permite equilibrar coste de almacenamiento y calidad de recuperacion sin reentrenar. Xylolabs acompanha las cuantizaciones con un script (`wemm_embed.py`) que lee el hidden state del token final `` (ID 248077), aplica el truncado de dimension y normaliza L2.

La relevancia practica es directa: el repositorio ocupa 24,2 GB en total y ofrece variantes desde Q3_K_M (2,26 GB) hasta Q8_0-XL (5,70 GB), lo que permite desplegar un modelo de embeddings multimodales de ~4,2 millares de millones de parametros en GPU de consumo o incluso en CPU, con perdida de calidad medida frente a BF16 (coseno de 0,99984 en Q8_0-XL a 256 dimensiones y nDCG@10 de 0,8190 en SciFact).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en la informacion proporcionada (modelo base de embeddings multimodales con decodificacion Matryoshka / MRL; pesos GGUF para llama.cpp) |
| Parametros totales | 4.205.131.776 (metadatos del Hub); etiquetado como "5B" en el nombre |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 8192 tokens en el ejemplo de llama-server (`-c 8192`); longitud maxima nativa no disponible |
| Tipos de cuantizacion | Q8_0-XL, Q4_K_M-XL, Q8_0, Q6_K, Q5_K_M, Q3_K_M; proyector multimodal en F16 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); proyector `WeMM-Embedding-Omni-5B-mmproj-F16.gguf` (0,67 GB) |

## Arquitectura y entrenamiento

No se dispone en la informacion proporcionada de detalles sobre la arquitectura interna del modelo base (tipo de backbone, uso de atencion, composicion del dataset de entrenamiento, numero de tokens vistos, ni si hubo etapas de RLHF/DPO). La model card de esta version cuantizada solo documenta el proceso de conversion a GGUF y el pipeline de inferencia sobre llama.cpp.

Los elementos tecnicos destacables que si constan son: (1) la decodificacion Matryoshka, que permite truncar el embedding a cualquier dimension entre 64 y 4096 y renormalizar en BF16 tras el truncado; (2) el uso de `--pooling last` en llama-server, leyendo el hidden state del token final `` (ID 248077); (3) la conservacion del proyector visual en F16, porque cuantizarlo a Q8_0 introduce deriva en las activaciones visuales por token y degrada la recuperacion cross-modal; y (4) el marcador `LLAMA_MEDIA_MARKER='<__media__>'` necesario al pasar imagenes al servidor.

## Capacidades

- Generacion de embeddings de texto (feature-extraction) con dimensiones configurables de 64 a 4096 mediante MRL.
- Embeddings de imagen y recuperacion cross-modal texto-imagen / imagen-texto (p. ej. la consulta "Which recording contains people talking?").
- Normalizacion L2 en BF16 para similitud coseno.
- Integracion con llama-server en modo `--embeddings` y con el ecosistema llama.cpp.
- Compatible con endpoints (`endpoints_compatible` en los tags).
- Soporte de audio: no incluido; la model card indica que el audio requiere el runtime upstream de WeMM-Embedding.
- No es un modelo generativo: no se documenta chat, tool calling, agentes ni razonamiento multi-paso.

## Casos de uso

- Busqueda semantica de documentos: indexar corpus y consultar en castellano o cualquier idioma con embeddings de 256 o 64 dimensiones, reduciendo el indice vectorial hasta 64 veces respecto a 4096 dimensiones con perdida minima (coseno 0,99985 en Q8_0-XL a 256 dimensiones).
- Recuperacion texto-imagen: usar `mmproj` F16 para embeber imagenes y ejecutar consultas en lenguaje natural sobre catalogos de fotos, capturas o archivos multimedia, con la ventaja de no requerir GPU de datacenter gracias a las variantes Q3_K_M/Q4_K_M.
- RAG sobre articulos cientificos: la tabla de rendimiento en SciFact (300 queries) muestra nDCG@10 de 0,8190 y Recall@10 de 0,9260 en Q8_0-XL, lo que respalda el uso en pipelines de recuperacion cientifica.
- Clasificacion y deduplicacion semantica: generar embeddings de 256 o 64 dimensiones para agrupar tickets, correos o noticias por similitud coseno, ejecutandose en CPU o GPU de consumo en produccion con llama-server.
- Motor de busqueda multimodal en aplicaciones locales: desplegar Q4_K_M-XL (4,52 GB) en un portatil con GPU de 8 GB para busqueda de imagenes por descripcion sin enviar datos a la nube.
- Evaluacion de similitud en pipelines de monitorizacion: comparar embeddings de nuevas versiones de contenido frente a una referencia BF16 con coseno esperado >0,99 en cuantizaciones Q5_K_M o superiores.

## Benchmarks y rendimiento

| Cuantizacion | Tamano (bytes) | Coseno 2560 | Coseno 256 | Coseno 64 | SciFact nDCG@10 | SciFact Recall@10 |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs Q8_0-XL | 5.704.395.232 | 0,99984 | 0,99985 | 0,99985 | 0,8190 | 0,9260 |
| Xylolabs Q4_K_M-XL | 4.515.445.952 | 0,99699 | 0,99768 | 0,99832 | 0,8164 | 0,9293 |
| Xylolabs Q8_0 | 4.481.739.232 | 0,99969 | 0,99974 | 0,99978 | 0,8191 | 0,9249 |
| Xylolabs Q6_K | 3.463.541.952 | 0,99918 | 0,99940 | 0,99955 | 0,8209 | 0,9327 |
| Xylolabs Q5_K_M | 3.074.473.152 | 0,99815 | 0,99864 | 0,99901 | 0,8184 | 0,9293 |
| Xylolabs Q3_K_M | 2.261.550.272 | 0,97806 | 0,98391 | 0,98894 | 0,8124 | 0,9249 |

Las metricas de coseno se calculan como similitud coseno media frente a BF16 sobre 2.170 textos en dimensiones 4096, 256 y 64, y SciFact sobre 300 consultas. La model card advierte que las cuantizaciones por debajo de 4,5 bpw (Q3_K_M) estan pensadas para entornos con memoria limitada.

## Requisitos de hardware

- VRAM estimada: ~5,7 GB para Q8_0-XL, ~4,5 GB para Q4_K_M-XL o Q8_0, ~3,5 GB para Q6_K, ~3,1 GB para Q5_K_M y ~2,3 GB para Q3_K_M; anadir 0,67 GB del proyector `mmproj` F16 si se procesan imagenes.
- GPU recomendadas: cualquier GPU con >= 6 GB de VRAM para Q4_K_M-XL o Q5_K_M; RTX 3060/4060 Ti de 8 GB cubren Q8_0-XL sin holgura; A100, H100 o RTX 4090 para maxima concurrencia.
- Cabe en GPU de consumo: si, desde una RTX 3050 de 8 GB o similar; tambien puede ejecutarse en CPU con llama.cpp en cuantizaciones Q3_K_M/Q4_K_M.
- Opciones de despliegue: llama.cpp (`llama-server --embeddings --pooling last -ngl 99 -c 8192`), ggml-org/llama.cpp, y en general cualquier runtime basado en GGUF; el autor no menciona vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| WeMM-Embedding-Omni-5B-GGUF (este) | ~4,2B | 8192 en ejemplo de uso | GGUF con MRL y proyector F16 | Apache-2.0 | Texto e imagen; audio via runtime upstream |
| tencent/WeMM-Embedding-Omni-5B (BF16) | ~4,2B | No disponible | Safetensors (original) | Apache-2.0 | Referencia de calidad; requiere el runtime WeMM para audio |
| Alternativas de embeddings multimodales GGUF de la misma categoria | no disponible | No disponible | No disponible | No disponible | No se han encontrado comparativas en la informacion proporcionada |

No se dispone de datos comparativos con modelos de la misma categoria (embeddings multimodales GGUF) en la informacion suministrada.

## Limitaciones y advertencias

- Sin soporte de audio en esta version: solo texto e imagen; el audio requiere el runtime upstream de WeMM-Embedding.
- Las cuantizaciones por debajo de 4,5 bpw (Q3_K_M) degradan la similitud coseno frente a BF16 hasta 0,978 en 2560 dimensiones, aunque SciFact nDCG@10 solo cae a 0,8124.
- El proyector visual debe mantenerse en F16; cuantizarlo a Q8_0 provoca deriva en activaciones visuales por token y perjudica la recuperacion cross-modal.
- La longitud de contexto nativa no esta documentada; la configuracion del ejemplo es 8192 tokens y valores superiores no han sido verificados en la informacion proporcionada.
- No se documentan sesgos conocidos, idiomas soportados ni riesgos de alucinacion; al tratarse de un modelo de embeddings, el riesgo principal es la recuperacion incorrecta por similitud semantica y no la generacion de texto.
- Requiere usar el script `wemm_embed.py` o replicar su logica (lectura del token 248077, truncado a la dimension objetivo y normalizacion L2 en BF16) para obtener embeddings comparables a los de BF16.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base y el runtime upstream pueden tener condiciones adicionales que conviene revisar.
- Los metadatos del Hub indican 4.205.131.776 parametros pese al nombre "5B"; conviene verificar el conteo exacto en los archivos GGUF antes de dimensionar despliegues.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/WeMM-Embedding-Omni-5B-GGUF
- Modelo base: https://huggingface.co/tencent/WeMM-Embedding-Omni-5B
- Guia del Model Zoo de Xylolabs: https://modelzoo.xylolabs.com/m/wemm-embedding-omni-5b-gguf/
- Repositorio de llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio de Xylolabs (referencia de assets): https://github.com/XylolabsInc/tensix-bfp-gptq
