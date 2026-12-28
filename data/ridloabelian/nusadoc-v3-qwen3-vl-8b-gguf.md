# ridloabelian/nusadoc-v3-qwen3-vl-8b-gguf

## Resumen

NusaDoc v3.0 Multimodal GGUF es una distribucion cuantizada en formato GGUF del modelo multimodal NusaDoc v3.0, construido por Ridlo Abelian a partir de `Qwen/Qwen3-VL-8B-Instruct` y de su adaptador LoRA `nusadoc-v3-qwen3-vl-8b-lora`. El objetivo es extraer informacion estructurada (JSON) de documentos indonesios escaneados, con enfasis en OCR y campos de formularios, incluyendo escritura manuscrita. El repositorio contiene dos artefactos: los pesos del modelo de lenguaje en cuantizacion `Q4_K_M` (4,68 GB) y el proyector de vision `mmproj` en F16 (1105,3 MB), exportados con `llama.cpp` release `b13097`.

La relevancia de esta publicacion es doble: por un lado, ofrece un pipeline multimodal ejecutable en local mediante Ollama o `llama-mtmd-cli` sin necesidad de GPU de gran memoria; por otro, el autor reporta una mejora muy marcada en un conjunto de evaluacion no visto de 432 ejemplos repartidos en 12 generos documentales, pasando de 3,01 % a 95,14 % de exactitud de registro completo y de 70,91 % a 99,52 % de exactitud de campo. El modelo base tiene 8.190.735.360 parametros y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en detalle; modelo base Qwen3-VL-8B-Instruct (vision-lenguaje) con adaptador LoRA NusaDoc v3, exportado a GGUF |
| Parametros totales | 8.190.735.360 |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | `Q4_K_M` para el modelo de lenguaje; `F16` para el proyector de vision (`mmproj`) |
| Idiomas soportados | No disponible (etiquetado como `indonesian` en los tags; sin lista formal de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`nusadoc-v3-qwen3-vl-8b-Q4_K_M.gguf` y `mmproj-nusadoc-v3-qwen3-vl-8b-f16.gguf`) |

## Arquitectura y entrenamiento

La ficha del repositorio no documenta la arquitectura interna ni el proceso de entrenamiento. Lo que se deduce de los metadatos es que se trata de un modelo multimodal de tipo vision-lenguaje derivado de `Qwen/Qwen3-VL-8B-Instruct`, sobre el que se ha aplicado un adaptador LoRA denominado `nusadoc-v3-qwen3-vl-8b-lora`, y que el resultado se ha convertido a GGUF con `llama.cpp` release `b13097`. La exportacion separa el modelo de lenguaje en cuantizacion `Q4_K_M` (4,68 GB) y el proyector de vision en `mmproj` F16 (1105,3 MB), lo que es el esquema habitual para inferencia multimodal en `llama.cpp` y Ollama.

No se dispone de datos sobre numero de tokens de entrenamiento, composicion del dataset, uso de RLHF o DPO, ni sobre innovaciones tecnicas especificas. El repositorio forma parte, segun el autor, del conjunto NusaStack v2.4 y de NusaBench 1.0, descritos en un informe tecnico en arXiv (2612.31735), pero el contenido de dichos datos no esta detallado en la informacion disponible.

## Capacidades

- Generacion de texto a partir de imagenes de documentos (`image-text-to-text`).
- Extraccion de informacion estructurada a JSON a partir de documentos escaneados.
- OCR sobre documentos indonesios, con cobertura declarada de formularios con escritura manuscrita.
- Procesamiento de 12 generos documentales distintos segun el conjunto de evaluacion del autor.
- Ejecucion local multimodal mediante Ollama (`Modelfile`) y `llama-mtmd-cli` de `llama.cpp`.
- Compatibilidad con endpoints declarada en los metadatos del repositorio.
- Capacidades conversacionales heredadas del modelo base (etiqueta `conversational`).
- Tool calling, function calling, modo de razonamiento y agentes: no disponibles en la documentacion proporcionada.

## Casos de uso

- Digitalizacion de formularios administrativos indonesios: el modelo recibe la imagen del formulario y devuelve un objeto JSON con los campos extraidos; el autor demuestra este flujo con `--image ./dokumen.png` y una instruccion explicita de extraccion a un unico objeto JSON.
- Procesamiento de documentos manuscritos: el conjunto de evaluacion incluye la categoria `formulir_tulisan_tangan` (formulario con escritura manuscrita), donde el autor reporta 100 % de exactitud de campo y de registro completo en la prueba en vivo.
- Integracion en flujos de ingesta con Ollama: mediante `Modelfile` se puede crear un modelo `nusadoc-v3` y llamarlo con la instruccion `ollama run nusadoc-v3 "Ekstrak dokumen ini ke JSON" --image ./dokumen.png`, lo que encaja en pipelines de digitalizacion de archivo.
- Extraccion por lotes con `llama.cpp` en CPU o GPU consumer: al usar cuantizacion `Q4_K_M` para el modelo de lenguaje y `mmproj` F16 para la vision, el conjunto pesa aproximadamente 5,8 GB de artefactos, lo que permite ejecutarlo en estaciones de trabajo sin aceleradores dedicados grandes.
- Sistemas de gestion documental con salida JSON validable: la metrica principal del conjunto de evaluacion es `json_valid` junto con exactitud de campo y de registro, lo que sugiere su uso como etapa de extraccion previa a un validador de esquema en aplicaciones de back office.
- Pruebas de regresion en produccion: el repositorio incluye `gguf_smoke_test.json` con una prueba en vivo sobre un ejemplo concreto, utilizable como referencia para fijar la version de `llama.cpp` (`b13097`) y los checksums SHA-256 antes de desplegar.
- Evaluacion comparativa de OCR sobre documentos locales: el autor publica una base de 432 ejemplos no vistos en 12 generos, util para reproducir la comparacion entre el modelo base y la version afinada.

## Benchmarks y rendimiento

El autor reporta los siguientes resultados en un conjunto no visto de 432 ejemplos y 12 generos documentales, comparando el punto de partida con el modelo ajustado:

| Metrica | Valor previo | NusaDoc v3.0 |
|---|---|---|
| Overall Exact Record | 3,01 % | 95,14 % |
| Field Acc | 70,91 % | 99,52 % |

Prueba en vivo con `llama-mtmd-cli` sobre `test_clean__formulir_tulisan_tangan__0108`:

| Metrica | Valor |
|---|---|
| `json_valid` | 1,0 |
| `field_acc` | 100,00 % |
| `exact_record_ok` | 100,00 % |
| Tiempo | 139,12 s |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales en la informacion disponible.

## Requisitos de hardware

- Huella de los artefactos: 4,68 GB (`Q4_K_M` del modelo de lenguaje) + 1105,3 MB (`mmproj` F16), aproximadamente 5,8 GB en disco; el repositorio completo ocupa 6,2 GB.
- VRAM estimada para inferencia: no disponible de forma explicita; con la huella de pesos indicada, la carga en memoria ronda los 6 GB mas el estado de la cache de contexto y las imagenes de entrada.
- GPU recomendadas: no disponible en la documentacion del autor. Por el tamano de los pesos, encaja en GPUs consumer con 8 GB o mas de VRAM; con cuantizacion `Q4_K_M` tambien es viable en CPU via `llama.cpp` y Ollama.
- Opciones de despliegue documentadas: Ollama (`Modelfile` incluido) y `llama.cpp` (`llama-mtmd-cli` con `-m` y `--mmproj`). vLLM, TGI y otros servidores textuales no se mencionan y el repositorio es de tipo GGUF.
- Latencia y throughput: el unico dato disponible es la prueba en vivo con `llama-mtmd-cli`, con parametros `--temp 0.0 -n 512`, que tardo 139,12 s; no se especifica el hardware empleado, por lo que no es generalizable.
- Ajuste recomendado por el autor para extraccion determinista: `--temp 0.0` y hasta 512 tokens de salida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Resultado documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NusaDoc v3.0 (este repo, GGUF `Q4_K_M`) | 8.190.735.360 | No disponible | Exact record 95,14 %; field acc 99,52 % en NusaBench (n=432, 12 generos) | Apache 2.0 | Hugging Face, Ollama, `llama.cpp` |
| `Qwen/Qwen3-VL-8B-Instruct` (base) | No disponible en la informacion | No disponible | No disponible | No disponible en la informacion | Hugging Face |
| `ridloabelian/nusadoc-v3-qwen3-vl-8b-lora` (adaptador) | No disponible | No disponible | No disponible | No disponible en la informacion | Hugging Face |

No se dispone de otros modelos comparables con datos de rendimiento en la informacion proporcionada.

## Limitaciones y advertencias

- El informe de evaluacion procede del propio autor y se basa en un conjunto de 432 ejemplos; no se documenta si hay validacion independiente ni metricas fuera de ese dominio.
- El resultado del conjunto no visto compara el punto de partida (3,01 % exact record) con el modelo ajustado (95,14 %); la cifra de partida sugiere un modelo base practicamente incapaz de generar JSON valido en ese formato, por lo que la mejora es sobre todo de adherencia al esquema y no necesariamente de OCR bruto.
- La prueba en vivo es un unico ejemplo, con `field_acc` y `exact_record_ok` de 100 %, lo que no es representativo del conjunto completo.
- Los idiomas de salida y el soporte multilingue real no estan declarados en la model card, pese a la etiqueta `indonesian`; no hay garantia de comportamiento fuera del indonesio o del ingles heredado del modelo base.
- No se documentan sesgos conocidos, riesgos de alucinacion especificos ni tasas de error por genero documental en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero al derivar de `Qwen/Qwen3-VL-8B-Instruct` y de un LoRA del mismo autor conviene verificar las condiciones de los modelos base y del repositorio del adaptador antes de produccion.
- El repositorio registra 0 likes y 977 descargas, por lo que la validacion por parte de la comunidad es limitada.
- Los artefactos dependen de la version `b13097` de `llama.cpp`; cambios en el formato GGUF o en el soporte de `mmproj` pueden afectar la compatibilidad. Los checksums SHA-256 publicados permiten verificar la integridad de los ficheros descargados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ridloabelian/nusadoc-v3-qwen3-vl-8b-gguf
- Informe tecnico en arXiv: https://arxiv.org/abs/2612.31735
- DOI del informe: https://doi.org/10.48550/arXiv.2612.31735
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Adaptador LoRA: https://huggingface.co/ridloabelian/nusadoc-v3-qwen3-vl-8b-lora
- Perfil de Google Scholar del autor: https://scholar.google.com/citations?user=wuQPeqoAAAAJ
- Perfil ORCID del autor: https://orcid.org/0009-0004-6302-5608
