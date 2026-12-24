# steampunque/gemma-4-31B-it-MP-GGUF

## Resumen

`steampunque/gemma-4-31B-it-MP-GGUF` es una cuantizacion GGUF en precision mixta del modelo denso `google/gemma-4-31B-it` de Google. El autor, steampunque, aplica niveles de cuantizacion distintos por capa (quants K, sin IQ) para reducir el tamano del archivo sin degradar la perplejidad. El repo ocupa 37,3 GB e incluye tambien el proyector multimodal (`mmproj`) para entradas de imagen y texto.

El modelo base es un denso de 31B con capacidad de vision y modo de razonamiento (RL). La ficha etiqueta el cuant como 4-bit, siendo la variante principal del repo la Q4_E_H, que segun el autor es 1,1 GB mas pequena que Q4_K_M con mejor perplejidad (15,3 frente a 15,7 en su metrica modificada). La licencia declarada en el repo es Apache-2.0.

Es relevante ahora porque permite ejecutar un modelo multimodal de 31B en configuraciones multi-GPU de consumo (el autor prueba con 2x y 3x RTX 4070) usando el head MTP (multi-token prediction) integrado para decodificacion especulativa, que acelera la generacion de 23 a 60-100 tokens/s segun la configuracion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer dense con vision (no disponible el detalle exacto de la arquitectura base) |
| Parametros totales | 31B (segun nombre del modelo base; recuento no verificado) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | GGUF con quants K en precision mixta por capa: Q2_K a Q8_0, F16 y F32; variante principal Q4_E_H (4-bit mixto) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (con archivo `mmproj` para vision) |

## Arquitectura y entrenamiento

Modelo base denso de 31B desarrollado por Google, con capacidad de vision y razonamiento mediante RL. El cuant de steampunque utiliza una nomenclatura propietaria `QN_E_H` de precision mixta por capa, con parametros VOD (attention V, attention O, FFN D) que asignan distintos quants K a cada subcomponente de cada una de las 60 capas. La configuracion concreta reserva Q5_K para las capas iniciales y Q3_K/Q4_K en el cuerpo, terminando en Q5_K/Q6_K en las ultimas capas (56-59), con embeddings en Q5_K y output tensor en Q6_K.

El modelo incluye un mecanismo de razonamiento opcional: por defecto no genera bloque de pensamiento; para activarlo hay que introducir el token especial de think como primer token del prompt de sistema. Tambien soporta decodificacion especulativa mediante un head MTP (multi-token prediction) que comparte el KV cache con el modelo principal (capas 28 y 29 compartidas en el head), evitando el overhead de memoria de los draft models convencionales. Los assitentes MTP se distribuyen por separado con su propia cuantizacion Q4_E_H.

No se han publicado datos sobre tokens de entrenamiento, composicion del dataset ni detalles del entrenamiento RL en la informacion disponible.

## Capacidades

- Generacion de texto en modelo denso de 31B con calidad de razonamiento (RL)
- Procesamiento multimodal de imagenes y texto mediante el proyector `mmproj` disponible en el repo
- Modo de razonamiento (bloque de pensamiento) activable con el token especial think en el prompt de sistema
- Capacidad de codigo (evaluada por el autor con HumanEval)
- Decodificacion especulativa via head MTP integrado para acelerar la generacion
- Compatible con endpoints (tag `endpoints_compatible`)
- Multilingue: no disponible informacion concreta en la proporcionada

## Casos de uso

- Atencion al cliente multimodal: procesar imagenes enviadas por usuarios (capturas, documentos, fotos de producto) junto con texto, respondiendo de forma coherente. El modelo de 31B ofrece calidad suficiente para conversaciones complejas, y el cuant Q4_E_H permite desplegarlo en GPUs de consumo.
- Asistente de desarrollo local con razonamiento: usar el modo think para depuracion, analisis de codigo o explicacion de errores; activable con el token think en el prompt de sistema.
- Analisis de documentos con imagenes: extraccion de informacion de capturas, diagramas o tablas escaneadas mediante el proyector multimodal, con generacion de resumenes o transformacion a texto estructurado.
- Despliegue en infraestructura multi-GPU de consumo: el cuant es adecuado para setups con 2-3 GPUs de gama consumer (RTX 4070 o superiores) usando RPC, con generacion de 40-100 tps segun configuracion de especulacion.
- Inferencia de baja latencia en local: con head MTP y draft block size de 4 o 8, los benchmarks del autor muestran 60-100 tokens/s, adecuado para aplicaciones interactivas de chat en tiempo real.
- Evaluacion de agentes con razonamiento multi-paso: el modelo base RL permite cadenas de razonamiento extensas; util para prototipar agentes autonomos que requieran capacidades de planificacion.
- Comparativa de cuantizaciones en investigacion: el repo sirve como referencia para estudiar el impacto de cuantizacion por capa en modelos multimodales densos de 31B.

## Benchmarks y rendimiento

El autor publica datos de perplejidad modificada (PPL) y de throughput en un setup 9900K + 2x RTX 4070 y 9900K + 3x RTX 4070:

| Cuant | Tamano | PPL (modificada) | Comentario |
|---|---|---|---|
| Q4_K_M | 18,7e9 | 15,7 | Referencia |
| Q4_E_H | 17,6e9 | 15,3 | 1,1 GB mas pequeno; mejor PPL |

Throughput con Q4_E_H en 9900K + 2x RTX 4070 (1 RPC, sin tower de vision):

| Prompt | QKV | NKV | Spec | ND | Draft acc. | Gen tps | PP tps (batch 128) |
|---|---|---|---|---|---|---|---|
| goldcoin | F16 | 42k | - | 0 | - | 23 | ~620 |
| goldcoin | F16 | 41k | MTP | 1 | 0,9 | 40 | - |
| goldcoin | F16 | - | MTP | 2 | 0,83 | 51 | - |
| goldcoin | F16 | - | MTP | 3 | 0,8 | 60 | - |
| goldcoin | F16 | - | MTP | 4 | 0,75 | 64 | - |
| goldcoin | F16 | - | MTP | 8 | 0,53 | 73 | - |
| humaneval | - | - | - | 8 | 0,8 | 100 | - |
| goldcoin | Q8_0 | 49k | - | 8 | 0,54 | 72 | - |
| humaneval | - | - | - | 8 | 0,75 | 93 | - |

El benchmark de 3x RTX 4070 (2 RPC) esta truncado en la model card; solo se dispone del encabezado. No se han publicado resultados de MMLU, HumanEval numerico u otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo completo ocupa 37,3 GB, pero el cuant Q4_E_H (17,6e9) mas el head MTP (~0,3B) y el KV cache (~41-49k entradas segun configuracion) requieren aproximadamente 11-13 GB por GPU en configuracion de 2x RTX 4070 (12 GB cada una), con offload a RPC en el segundo dispositivo. No opera en una sola consumer GPU de 8-12 GB por tamano de pesos mas contexto.
- GPU recomendadas: el autor valida en 9900K + 2x RTX 4070 y 3x RTX 4070. Para ejecucion mono-GPU, se requiere una GPU con 20-24 GB o mas (RTX 3090, RTX 4090, A100, H100).
- Cabe en consumer GPU: si en multi-GPU (2-3x RTX 4070); no en una sola RTX 4060/4070 de 8-12 GB por el tamano del cuant y el KV cache.
- Opciones de despliegue: llama.cpp (recomendado segun la model card, con soporte custom del head MTP), servidor llama.cpp para evaluacion de throughput; compatible con endpoints. No se menciona compatibilidad con vLLM, Ollama ni TGI en la informacion.
- Latencia y throughput estimados: 23 tps sin especulacion, 40-73 tps con MTP y ND de 1-8 en 2x RTX 4070; hasta 100 tps en HumanEval con ND=8. Prompt processing ~620 tps en batch 128.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| gemma-4-31B-it-MP-GGUF (este) | 31B (denso) | no disponible | Apache-2.0 | GGUF con mmproj | Hugging Face |
| Q4_K_M del mismo modelo | 31B | no disponible | Apache-2.0 | GGUF | Hugging Face |
| google/gemma-4-31B-it (original) | 31B | no disponible | no disponible en la informacion | safetensors | Hugging Face |

No se dispone de datos sobre rendimiento comparado con otros modelos de la misma categoria en la informacion proporcionada mas alla de la PPL interna del propio autor.

## Limitaciones y advertencias

- Los benchmarks publicados (PPL modificada, throughput goldcoin/humaneval) son mediciones del autor con prompts curados; no equivalen a evaluaciones estandarizadas y no se pueden comparar directamente con MMLU, GSM8K u otros.
- El recuento de parametros (31B) no esta verificado y proviene del nombre del modelo base.
- El contexto maximo no esta documentado en la informacion disponible; las pruebas del autor usan NKV de 41-49k, pero no implican que ese sea el limite nativo.
- La licencia Apache-2.0 declarada en este repo puede no reflejar los terminos del modelo base de Google; conviene verificar la licencia de `google/gemma-4-31B-it` antes de uso comercial.
- El uso del modo de razonamiento requiere el token especial think tokenizado correctamente; un fallo de tokenizacion produce bloque de pensamiento vacio.
- La decodificacion especulativa con MTP requiere que el head cargue completamente en un dispositivo (CUDA0) y que las capas compartidas del KV cache (28 y 29) esten en el mismo dispositivo; en configuraciones RPC multi-GPU hay que fijar esta asignacion explicitamente.
- El cuant no usa IQ quants (decision deliberada), pero los quants K mixtos por capa son menos estandarizados que Q4_K_M; distintas herramientas pueden no interpretar la nomenclatura `QN_E_H`.
- Riesgo de alucinacion no documentado en la informacion disponible; al ser un modelo RL con razonamiento, conviene verificar salidas en tareas criticas.
- Idiomas soportados no disponibles en la informacion.
- El benchmark de 3x RTX 4070 esta truncado en la model card; no se dispone de datos completos para esa configuracion.

## Enlaces

- Repositorio Hugging Face del cuant: https://huggingface.co/steampunque/gemma-4-31B-it-MP-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Dataset de prompts goldcoin: https://huggingface.co/datasets/steampunque/benchlm/blob/main/goldcoin.txt
- Dataset de prompts humaneval: https://huggingface.co/datasets/steampunque/benchlm/blob/main/humaneval.txt
