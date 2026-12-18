# staccs/ds41-sidecars

## Resumen

`staccs/ds41-sidecars` es un repositorio de ficheros auxiliares (sidecars) para el runtime `ds4` / `ds4-server`, asociado a compilaciones cuantizadas con lecore del modelo DeepSeek-V4.1-Flash-1017 de DeepSeek. No se trata de un modelo independiente: los pesos principales residen en GGUF VQ de 99-107 GB y solo el runtime `ds4` puede cargarlos. El repositorio agrupa tres ficheros de tamano reducido que el runtime necesita junto al GGUF principal.

Los tres ficheros son: una torre de vision en GGUF (0,90 GiB, arquitectura ViT con 32 bloques, anchura 1024, patch 14, downsample 3, hasta 1024 tokens de imagen), un drafter especulativo DSpark (5,05 MiB, 3 torres de borrador con 128 expertos, top-3, bloque 5, capas objetivo 37/38/39) y un esqueleto denso en layout GGUF de llama.cpp (605,8 MiB, 922 tensores, sin los expertos enrutados). Su relevancia es practica: documenta como el runtime `ds4` carga vision y decodificacion especulativa sobre un MoE cuantizado de gran tamano.

El modelo base es DeepSeek-V4.1-Flash-1017, un MoE de DeepSeek con tablas Engram n-gram (dos shards safetensors de 101,5 GB cada uno, ~203 GB en total) que no se incluyen en los GGUF principales. El repositorio tiene licencia MIT y 359 descargas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sidecars para DeepSeek-V4.1 (MoE); vision tower ViT (32 bloques, anchura 1024, patch 14, downsample 3) |
| Parametros totales | No disponible para el modelo base; sidecars: vision ~0,90 GiB, drafter 5,05 MiB, esqueleto 605,8 MiB |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | VQ (vector quantization) lecore; VQ 8x1024 codewords en el drafter; builds vq11cal y vq10sh12 en los GGUF principales |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (sidecars); safetensors (tablas Engram del modelo base) |

## Arquitectura y entrenamiento

El modelo base DeepSeek-V4.1-Flash-1017 es un transformer MoE con expertos enrutados y un modulo Engram de tablas n-gram. Los sidecars de este repositorio no son pesos de un modelo entrenado de forma independiente, sino componentes derivados del modelo base y de compilaciones abliterated: la torre de vision se emite desde el modelo sin cuantizar y es compartida por todas las builds V4.1-Flash; el drafter DSpark usa los pesos de las torres de borrador de la build abliterated pqhaz con cuantizacion VQ de 8x1024 codewords; el esqueleto llama-layout contiene todos los tensores no-expertos (atención q_a/q_b/kv/output_a/output_b, FFN de experto compartido, indexer, MTP main_proj, embeddings y cabeza de salida) con metadatos `deepseek41.*`, pero excluye los expertos enrutados.

La innovacion tecnica destacable es la decodificacion especulativa DSpark: 3 torres de borrador con 128 expertos cada una, top-3, bloque de 5 y capa de confianza, con capas objetivo 37/38/39. En la build pqhaz sobre Radeon 8060S con 128 GB unificados se midieron 1,0-3,3 tokens aceptados por bloque de verificacion de 5 tokens segun la mezcla de prompts; si se activa cualquier penalizacion de repeticion, el runtime desactiva el drafter y se obtiene decodificacion plana. La torre de vision se carga de forma aditiva (~1 GiB) sin afectar al camino de texto.

## Capacidades

- Generacion de texto del modelo base (los sidecars no generan texto por si mismos).
- Vision por imagen: la torre ViT procesa hasta 1024 tokens de imagen por imagen, con patch 14 y downsample 3.
- Decodificacion especulativa mediante el drafter DSpark (hasta 3,3 tokens aceptados por bloque de 5 en las mediciones citadas).
- Carga de tablas Engram n-gram externas desde disco por token, sin copiarlas a memoria de GPU.
- Compatibilidad con builds abliterated (pqhaz, dealignai, mrfakename, rumplestilzken).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingues en la informacion disponible.

## Casos de uso

- Despliegue de inferencia multimodal local: colocar el vision GGUF junto al GGUF principal y arrancar `ds4-server --vision-gguf`, obteniendo entrada de imagenes con un coste adicional de ~1 GiB sobre el camino de texto.
- Aceleracion de generacion con decodificacion especulativa: el drafter se detecta automaticamente en el directorio del modelo y aporta hasta 3,3 tokens aceptados por bloque de verificacion en prompts sin penalizacion de repeticion.
- Inspeccion y validacion de metadatos: el esqueleto llama-layout permite examinar los 922 tensores no-expertos y los metadatos `deepseek41.*` sin cargar los 103 GB de expertos enrutados.
- Integracion en pipelines de cuantizacion: los sidecars sirven como referencia para validar builds lecore vq11cal y vq10sh12 con metricas de PPL en WikiText-2 (2k) y top-1 frente al modelo fuente.
- Evaluacion de calidad de builds abliterated: la tabla de builds del repositorio permite comparar PPL (2,78-2,82 frente a 3,615 del base) y top-1 (80,2-80,5% frente a 74,5%) entre variantes.
- Montaje de entornos con tablas Engram: descargar los dos shards safetensors de 101,5 GB y pasarlos con `--engram-dir` para habilitar las tablas n-gram mapeadas desde disco.

## Benchmarks y rendimiento

| Build | Tamano | PPL (WikiText-2, 2k) | Top-1 vs fuente |
|---|---:|---:|---:|
| pqhaz abliterated, vq11cal | 106,8 GB | 2,78 | 80,4% |
| dealignai abliterated, vq11cal | 106,8 GB | 2,82 | 80,2% |
| mrfakename abliterated, vq11cal | 106,8 GB | 2,80 | 80,3% |
| rumplestilzken abliterated, vq11cal | 106,8 GB | 2,82 | 80,5% |
| base model, vq10sh12 | 99,1 GB | 3,615 | 74,5% |

Aceptacion DSpark medida en la build pqhaz (Radeon 8060S, 128 GB unificados): 1,0-3,3 tokens aceptados por bloque de verificacion de 5 tokens segun la mezcla de prompts.

## Requisitos de hardware

- VRAM: los sidecars suman ~1,5 GiB (0,90 GiB vision + 605,8 MiB esqueleto + 5,05 MiB drafter); el GGUF principal requiere 99,1-106,8 GB.
- Las tablas Engram (~203 GB) se mapean desde disco por token y no se copian a GPU.
- GPU recomendadas: no disponibles de forma explicita; las mediciones citadas se hicieron en Radeon 8060S con 128 GB de memoria unificada.
- No cabe en GPU de consumo convencional por el tamano del GGUF principal; el conjunto completo exige memoria unificada o multi-GPU de gran capacidad.
- Despliegue: runtime `ds4` / `ds4-server` (repositorio `staccs/ds4-winhip` con `run_ds41.ps1` y scripts de compilacion); no se mencionan vLLM, llama.cpp, Ollama ni TGI para estos sidecars.
- Latencia y throughput: no disponibles; solo la tasa de aceptacion del drafter.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| staccs/ds41-sidecars | Sidecars de ~1,5 GiB (base 99-107 GB) | No disponible | PPL 2,78-3,615 en builds del base | MIT | Hugging Face |
| deepseek-ai/DeepSeek-V4.1-Flash-1017 | No disponible | No disponible | No disponible | No disponible | Hugging Face |
| Builds abliterated staccs (pqhaz, dealignai, mrfakename, rumplestilzken) | 106,8 GB | No disponible | PPL 2,78-2,82; top-1 80,2-80,5% | MIT | Hugging Face |

No se dispone de informacion sobre otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Los sidecars no son un modelo independiente: sin el GGUF principal de 99-107 GB y el runtime `ds4` no son cargables ni utiles.
- El esqueleto llama-layout no contiene los expertos enrutados; no puede usarse como modelo completo.
- El drafter DSpark se desactiva si se configura cualquier penalizacion de repeticion, degradando a decodificacion plana.
- Las builds abliterated modifican el comportamiento del modelo base; el repositorio no documenta los sesgos o efectos concretos de esa modificacion.
- Las tablas Engram no estan incluidas y requieren ~203 GB adicionales en disco.
- No se documentan idiomas soportados ni evaluaciones de alucinacion.
- Licencia MIT heredada del modelo base; los pesos de vision y Engram son de DeepSeek y se redistribuyen sin cambios.
- La aceptacion del drafter se midio en un unico hardware (Radeon 8060S, 128 GB unificados) y puede variar en otras configuraciones.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/staccs/ds41-sidecars
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Build pqhaz abliterated vq11cal: https://huggingface.co/staccs/DeepSeek-V4.1-Flash-1017-abliterated-pqhaz-lecore-vq11cal-GGUF
- Build dealignai abliterated vq11cal: https://huggingface.co/staccs/DeepSeek-V4.1-Flash-1017-abliterated-dealignai-lecore-vq11cal-GGUF
- Build mrfakename abliterated vq11cal: https://huggingface.co/staccs/DeepSeek-V4.1-Flash-1017-abliterated-mrfakename-lecore-vq11cal-GGUF
- Build rumplestilzken abliterated vq11cal: https://huggingface.co/staccs/DeepSeek-V4.1-Flash-1017-abliterated-rumplestilzken-lecore-vq11cal-GGUF
- Build base vq10sh12: https://huggingface.co/staccs/DeepSeek-V4.1-Flash-1017-lecore-vq10sh12-GGUF
- Runtime ds4-winhip: https://huggingface.co/staccs/ds4-winhip
- Shard Engram 47: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017/resolve/main/model-00047-of-00048.safetensors
- Shard Engram 48: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017/resolve/main/model-00048-of-00048.safetensors
- Radio del autor (enlace promocional de la model card): https://fullstacc.fun
