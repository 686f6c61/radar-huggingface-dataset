# tahadhiab/README

## Resumen

`tahadhiab/README` no es un modelo de lenguaje, sino un repositorio de perfil de autor en Hugging Face publicado por Taha Mohammed Mohammed Saleh Dhiab (usuario `tahadhiab`). Su contenido es un README que actua como indice de portfolio: enlaza colecciones, modelos destacados y perfiles externos (GitHub, LinkedIn, Kaggle), y resume la actividad del autor en torno a LLMs ajustados con GRPO/RLVR y QLoRA, VLMs para documentos en arabe, evaluacion de agentes con MCP y vision en dispositivos edge.

El repositorio es relevante como punto de entrada al ecosistema de artefactos publicados por este autor, no como artefacto inferible. El propio README declara 5.945 descargas totales en Hugging Face a diciembre de 2026 y enumera cuatro modelos principales: `tahadhiab/aradegdoc-vlm-gguf` (VLM cuantizado sobre Qwen3.5-2B para extraccion JSON en arabe/ingles), `tahadhiab/ara-reason-qwen3-1.7b-grpo` (Qwen3-1.7B afinado con SFT y GRPO para razonamiento matematico en arabe), `tahadhiab/shelf-pulse-ai` (detector YOLO11 de lineales minoristas en NCNN FP16) y `tahadhiab/aravision-yolo11n-doc-seg-ncnn` (segmentacion de documentos con YOLO11n-seg en NCNN FP16).

El repositorio tiene licencia Apache 2.0, no declara idiomas ni pipeline, y no contiene pesos, configuracion ni codigo de inferencia. Cualquier evaluacion tecnica debe dirigirse a los modelos enlazados, no a este README.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (repositorio de perfil, no contiene modelo) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el README menciona Q4_K_M, Q8_0 y NCNN FP16 para otros repositorios, no para este) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible (el repositorio no aloja pesos) |

Metadatos adicionales del repositorio:

| Campo | Valor |
|---|---|
| ID en Hugging Face | `tahadhiab/README` |
| Autor | `tahadhiab` (Taha Mohammed Mohammed Saleh Dhiab) |
| Fecha de creacion | 2026-12-26 |
| Ultima actualizacion | 2026-12-26 |
| Descargas | 0 |
| Likes | 0 |
| Pipeline declarado | No disponible |
| Tags | `license:apache-2.0`, `region:us` |

## Arquitectura y entrenamiento

No aplica. El repositorio contiene unicamente un archivo README en Markdown con enlaces, tablas de colecciones y presentacion del autor. No hay codigo de entrenamiento, configuracion de arquitectura, tokenizador ni dataset asociado.

El README si documenta la metodologia declarada por el autor en sus modelos enlazados: ajuste fino con SFT y GRPO con compuerta por idioma (language-gated GRPO) sobre Qwen3-1.7B, cuantizacion GGUF de un VLM basado en Qwen3.5-2B y exportacion a NCNN FP16 de modelos YOLO11. Estos datos corresponden a los repositorios referenciados, no a `tahadhiab/README`.

## Capacidades

- El repositorio no ofrece capacidades de inferencia: no contiene modelo, pesos ni pipeline.
- Funciona como indice navegable de los modelos del autor, con tabla de modelos destacados y enlaces a colecciones.
- Agrupa los artefactos en dos colecciones: LLMs en arabe y VLMs de documentos (GRPO, GGUF, benchmarks, evaluacion MCP) y edge AI en dispositivo (NCNN/TFLite, conteo de inventario minorista, segmentacion de documentos).
- Expone datos de contacto y perfiles externos del autor (GitHub, LinkedIn, Kaggle, correo electronico).
- No soporta tool calling, agentes, vision, audio ni modos de razonamiento propios.

## Casos de uso

- Localizar los modelos publicados por el autor: la tabla de modelos destacados del README enlaza directamente a `aradegdoc-vlm-gguf`, `ara-reason-qwen3-1.7b-grpo`, `shelf-pulse-ai` y `aravision-yolo11n-doc-seg-ncnn`, lo que permite descubrirlos sin buscar en el indice global de Hugging Face.
- Evaluacion rapida de un candidato para extraccion JSON de documentos en arabe: el README indica que `aradegdoc-vlm-gguf` es un Qwen3.5-2B cuantizado en Q4_K_M y Q8_0 con `mmproj`, dato util para filtrar antes de descargar pesos.
- Seleccion de un modelo de razonamiento matematico en arabe: el README reporta 53,06 % de precision matematica con GRPO solo y 98,61 % de pureza en arabe con SFT+GRPO para `ara-reason-qwen3-1.7b-grpo`, con un GGUF de 1,11 GB, lo que orienta la eleccion para entornos con poca VRAM.
- Despliegue en edge de vision para retail: el enlace a `shelf-pulse-ai` (YOLO11 en NCNN FP16) sirve para identificar un detector de lineales minoristas ejecutable en dispositivo.
- Segmentacion de documentos en movil: `aravision-yolo11n-doc-seg-ncnn` declara 0,9901 de mAP50-M en test real y 0,9654 de IoU medio de cuadrilateros a 320x320, cifras que permiten decidir si encaja en un pipeline de captura documental.
- Seguimiento de actividad del autor: los enlaces a GitHub (`github.com/tahadeab-ai` y `github.com/tahadeab`), LinkedIn, Kaggle y correo permiten contactar o revisar codigo complementario de los modelos.
- Referencia para evaluacion de agentes con MCP: la coleccion principal menciona evaluacion MCP, util como punto de partida para quien busque metodologia de evaluacion de agentes del autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks del repositorio `tahadhiab/README` en la informacion disponible. Las cifras que aparecen en el README pertenecen a otros repositorios del autor y se recogen a continuacion como referencia contextual, no como rendimiento de este repositorio:

| Modelo referenciado | Metrica declarada | Valor |
|---|---|---|
| `ara-reason-qwen3-1.7b-grpo` | Precision matematica (GRPO-Only) | 53,06 % |
| `ara-reason-qwen3-1.7b-grpo` | Pureza en arabe (SFT+GRPO) | 98,61 % |
| `ara-reason-qwen3-1.7b-grpo` | Tamano del GGUF | 1,11 GB |
| `aravision-yolo11n-doc-seg-ncnn` | mAP50-M en test real | 0,9901 |
| `aravision-yolo11n-doc-seg-ncnn` | IoU medio de cuadrilateros | 0,9654 |

## Requisitos de hardware

- VRAM para inferencia: no aplica; el repositorio no contiene modelo ni pesos.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no aplica.
- Opciones de despliegue: no disponibles para este repositorio (no hay vLLM, llama.cpp, Ollama ni TGI asociados).
- Latencia y throughput: no disponibles.

Para los modelos enlazados, el README apunta a formatos ligeros (GGUF Q4_K_M y Q8_0, NCNN FP16) y tamanos pequenos (Qwen3-1.7B, Qwen3.5-2B, YOLO11n), lo que sugiere despliegue en GPU de consumo y en dispositivo, aunque sin cifras de VRAM, latencia ni throughput publicadas en la informacion disponible.

## Comparativa con modelos similares

No disponible. `tahadhiab/README` es un repositorio de perfil sin equivalente funcional como modelo; la comparacion solo tendria sentido frente a los modelos enlazados en el propio README, que se resumen a continuacion con los datos disponibles.

| Artefacto | Base | Formato | Licencia | Descargas reportadas |
|---|---|---|---|---|
| `tahadhiab/README` | Ninguna (README de perfil) | Markdown | Apache 2.0 | 0 |
| `tahadhiab/aradegdoc-vlm-gguf` | Qwen3.5-2B | GGUF (Q4_K_M, Q8_0) + mmproj | No disponible en la informacion | No disponible |
| `tahadhiab/ara-reason-qwen3-1.7b-grpo` | Qwen3-1.7B | GGUF (1,11 GB) | No disponible en la informacion | No disponible |
| `tahadhiab/shelf-pulse-ai` | YOLO11 | NCNN FP16 | No disponible en la informacion | No disponible |
| `tahadhiab/aravision-yolo11n-doc-seg-ncnn` | YOLO11n-seg | NCNN FP16 | No disponible en la informacion | No disponible |

## Limitaciones y advertencias

- No es un modelo: no se puede cargar con `transformers`, `llama.cpp`, `vLLM` ni ninguna libreria de inferencia. Cualquier intento de usarlo como tal fallara.
- Las cifras del README (descargas, metricas, resultados) son declaraciones del propio autor y no estan verificadas de forma independiente en la informacion disponible.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.
- La licencia Apache 2.0 se aplica al contenido del README; las licencias de los modelos enlazados no se detallan en la informacion disponible y deben comprobarse en cada repositorio antes de un uso comercial.
- El README incluye datos de contacto personal y enlaces a perfiles externos; se recomienda tratar esa informacion con cautela y no como aval tecnico.
- No hay informacion sobre sesgos, alucinacion, cobertura idiomatica ni restricciones de contexto porque el repositorio no describe un modelo.
- La ultima actualizacion es de 2026-12-26, apenas unas horas despues de la creacion (2026-12-26 12:09 UTC), por lo que el contenido puede cambiar sin aviso.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/tahadhiab/README
- Coleccion "Arabic LLMs & Document VLMs (GRPO, GGUF, Benchmarks)": https://huggingface.co/collections/tahadhiab/arabic-llms-and-document-vlms-grpo-gguf-benchmarks-6b2614b8a20210a27c5e6308
- Coleccion "On-Device Edge AI & Applied Systems": https://huggingface.co/collections/tahadhiab/on-device-edge-ai-and-applied-systems-6b261589cce66ea665ec38bf
- Modelo `tahadhiab/aradegdoc-vlm-gguf`: https://huggingface.co/tahadhiab/aradegdoc-vlm-gguf
- Modelo `tahadhiab/ara-reason-qwen3-1.7b-grpo`: https://huggingface.co/tahadhiab/ara-reason-qwen3-1.7b-grpo
- Modelo `tahadhiab/shelf-pulse-ai`: https://huggingface.co/tahadhiab/shelf-pulse-ai
- Modelo `tahadhiab/aravision-yolo11n-doc-seg-ncnn`: https://huggingface.co/tahadhiab/aravision-yolo11n-doc-seg-ncnn
- GitHub (AI Engineering Hub): https://github.com/tahadeab-ai
- GitHub (portfolio full-stack y legado): https://github.com/tahadeab
- LinkedIn: https://www.linkedin.com/in/taha-dhiab
- Kaggle: https://www.kaggle.com/tahadhiab
