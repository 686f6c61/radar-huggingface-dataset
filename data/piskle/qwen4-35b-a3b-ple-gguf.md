# piskle/Qwen4-35B-A3B-PLE-GGUF

## Resumen

Qwen4-35B-A3B-PLE-GGUF es una coleccion de cuantizaciones GGUF de la tabla de embeddings por capa (per-layer embedding, PLE) del modelo Qwen4-35B-A3B de Alibaba, publicada por el usuario piskle. El modelo base es un Mixture of Experts de 35.000 millones de parametros totales con 3.000 millones activos, y su tabla PLE concentra aproximadamente 20.480 millones de parametros (segun los metadatos del Hub) que el modelo emplea para retener calidad sin incrementar el coste computacional por token.

La aportacion de este repositorio es separar esa tabla PLE del resto del modelo y ofrecerla en todos los niveles de cuantizacion posibles (desde Q1_0 a 1,125 BPW hasta BF16 a 16 BPW), porque la estructura de la tabla es especialmente sensible a la cuantizacion y los cuantizadores habituales I-quant y K-quant no funcionan bien con ella. Se integra en llama.cpp mediante el flag `--ple`, lo que permite a sistemas con VRAM o RAM limitada ejecutar el modelo con un coste de memoria controlado.

El repositorio tiene 1.290 descargas, ocupa 136 GB y se publica bajo licencia Apache 2.0, con soporte declarado de ingles y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE) con tabla de embeddings por capa (PLE) |
| Parametros totales | 35.000 millones (modelo base); 20.480.458.752 parametros en los pesos completos segun metadatos del Hub |
| Parametros activos | 3.000 millones (denominacion A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q1_0 (1,125 BPW), Q2_0 (2,25 BPW), MXFP4 (4,25 BPW), Q4_0 (4,5 BPW), Q4_1 (~5 BPW), Q5_0 (5,5 BPW), Q5_1 (~6,2 BPW), Q8_0 (8,5 BPW), BF16 (16 BPW) |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo principal del modelo + archivo engram/PLE separado) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un Mixture of Experts de 35.000 millones de parametros totales con 3.000 millones activos por token. Su elemento diferenciador es una tabla de embeddings por capa (PLE) de aproximadamente 20.000 millones de parametros que, segun la model card, ayuda al modelo a mantener la calidad sin consumir tanto computo. Esa tabla se distribuye por capas y su estructura interna la hace estricta frente a la cuantizacion, motivo por el cual no circulan cuantizaciones I-quant o K-quant del modelo en Hugging Face.

Este repositorio no reentrena el modelo: extrae la tabla PLE y la cuantiza de forma independiente con el formato GGUF, de modo que el archivo principal del modelo y el archivo engram se cargan por separado en llama.cpp. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO, por lo que esos datos no estan disponibles. El repositorio incluye un script `set_split.py` para dividir el archivo engram en fragmentos cuando llama.cpp falla al cargarlo con `--ple`.

## Capacidades

- Generacion de texto en ingles y chino.
- Razonamiento y generacion de codigo heredados del modelo base Qwen4-35B-A3B (no se detallan en la model card).
- Ejecucion local en llama.cpp mediante `llama-cli` y `llama-server`, con carga separada de la tabla PLE por el flag `--ple`.
- Ajuste fino del equilibrio calidad/memoria eligiendo el nivel de cuantizacion de la tabla PLE de forma independiente al resto del modelo.
- Compatibilidad con el esquema de shards GGUF (`[modelo]-xxxxx-of-xxxxx.gguf`) para mitigar avisos de asignacion de memoria con `--load-mode=mlock`.
- No se documentan capacidades de vision, audio, tool calling ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Despliegue local en equipos con 24 GB de VRAM o RAM: usar Q4_0 (11,5 GB) o Q4_1 (12,8 GB) para la tabla PLE permite ejecutar el modelo base en una RTX 4090 o en un servidor con 24 GB de memoria unificada, manteniendo calidad indistinguible de MXFP4 segun el autor.
- Servidores de inferencia con 48 GB de memoria: Q5_1 (~6,2 BPW, 15,4 GB) es la opcion recomendada por el autor para este rango, equilibrando velocidad y calidad en despliegues con llama-server.
- Flujos que exigen calidad casi sin perdidas: Q8_0 (21,8 GB) es la opcion recomendada para la mayoria de casos de alta calidad, y BF16 (41,0 GB) cuando se requiere calidad lossless en pipelines de evaluacion o generacion de datos sinteticos.
- Investigacion sobre cuantizacion de tablas de embeddings: el repositorio ofrece todos los niveles de BPW de la misma tabla, lo que permite estudiar la curva calidad/tamano de una PLE de 20.000 millones de parametros de forma aislada.
- Entornos con memoria muy restringida: Q1_0 (2,88 GB) y Q2_0 (5,76 GB) permiten pruebas rapidas de integracion y validacion de pipelines, aunque el autor no los recomienda para produccion.
- Pipelines de CI/CD y pruebas automatizadas: cargar el modelo con una cuantizacion baja de la PLE reduce el tiempo de arranque y el consumo de memoria en runners sin GPU dedicada, manteniendo el mismo archivo principal del modelo.
- Ajuste de memoria en llama.cpp con `mlock`: renombrar el archivo engram al esquema de shards GGUF y colocarlo junto al modelo principal permite fijar la tabla en memoria en servidores con RAM suficiente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM para la tabla PLE segun cuantizacion: Q1_0 2,88 GB; Q2_0 5,76 GB; MXFP4 10,9 GB; Q4_0 11,5 GB; Q4_1 12,8 GB; Q5_0 14,1 GB; Q5_1 15,4 GB; Q8_0 21,8 GB; BF16 41,0 GB. A esta cifra hay que sumar el archivo principal del modelo base Qwen4-35B-A3B, cuyo tamano no se detalla en la informacion disponible.
- Sistemas de 24 GB o menos (VRAM o RAM): el autor recomienda Q4_0; encaja en RTX 4090, RTX 3090 o equipos Apple Silicon de 24 GB unificados, siempre que el modelo base quepa en el presupuesto restante.
- Sistemas de 48 GB o menos: el autor recomienda Q5_1; encaja en A6000, L40S o configuraciones de doble GPU consumer.
- Calidad maxima: Q8_0 (21,8 GB) para la mayoria de workflows; BF16 (41,0 GB) solo si se exige calidad lossless, lo que requiere GPU de 80 GB (A100/H100) o RAM abundante.
- Despliegue: llama.cpp (llama-cli, llama-server) con compilacion `-DGGML_NATIVE=ON` y carga de la PLE mediante `--ple`. No se documentan otros runtimes (vLLM, TGI, Ollama) en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| piskle/Qwen4-35B-A3B-PLE-GGUF | 35B totales / 3B activos (PLE de ~20B) | no disponible | Apache 2.0 | GGUF (modelo + engram) | Cuantizaciones de la tabla PLE de 1,125 a 16 BPW |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos | no disponible | no disponible en la informacion | no disponible | Modelo base original de Alibaba |
| Cuantizaciones I-quant / K-quant de Qwen4-35B-A3B | 35B totales / 3B activos | no disponible | no disponible | GGUF | La model card indica que no se suben a Hugging Face por la estricta tolerancia de la PLE a la cuantizacion |

No se dispone de datos de benchmarks ni de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La tabla PLE es estricta frente a la cuantizacion; cuantizaciones por debajo de Q4_0 (Q1_0, Q2_0) no se recomiendan y pueden degradar la calidad de forma apreciable.
- El modelo base solo declara soporte de ingles y chino; el rendimiento en castellano no esta documentado.
- No hay datos publicados de benchmarks, contexto maximo ni evaluaciones de sesgo o alucinacion en la informacion disponible.
- El repositorio ocupa 136 GB por incluir todos los niveles de cuantizacion; en la practica solo se descarga el archivo engram deseado junto al modelo base.
- La carga con `--ple` puede fallar o emitir avisos de memoria con `--load-mode=mlock`; la model card propone `set_split.py` y el renombrado a esquema de shards como mitigaciones, sin garantia de exito en el segundo caso.
- La licencia Apache 2.0 del repositorio cubre los archivos publicados, pero el modelo base Qwen4-35B-A3B tiene su propia licencia que debe verificarse antes de uso comercial.
- El repositorio tiene 0 likes y 1.290 descargas, por lo que la validacion comunitaria es limitada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/piskle/Qwen4-35B-A3B-PLE-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- llama.cpp: https://github.com/ggml-org/llama.cpp
