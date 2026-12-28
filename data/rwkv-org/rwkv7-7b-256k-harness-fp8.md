# rwkv-org/RWKV7-7B-256k-harness-FP8

## Resumen

RWKV7-7B-256k-harness-FP8 es un modelo de lenguaje causal de 7.200 millones de parametros desarrollado por rwkv-org, basado en la arquitectura lineal de tipo RNN RWKV-7 (`RWKV7ForCausalLM`). Deriva de `rwkv7-g1n-7.2b` y esta especializado en conversacion, razonamiento, generacion de codigo y uso de herramientas (tool calling) en entornos agénticos de varios turnos. Su rasgo diferencial es que almacena de forma nativa los pesos de las proyecciones lineales en FP8 por bloques de 128x128 (formato E4M3), lo que reduce el peso del repositorio a unos 8,0 GB (~7,4 GiB) frente a los ~13 GB que ocuparia en BF16.

El modelo soporta una ventana de contexto de 262.144 tokens (256k) manteniendo un estado RNN de tamano constante por secuencia, es decir, memoria O(1) independiente de la longitud del contexto, sin cache KV. Ademas incorpora un control de esfuerzo de razonamiento en cuatro niveles (`off`, `low`, `medium`, `high`) mediante su plantilla de chat, compatible con arneses agénticos OpenAI-compatibles como `pi` y `dsh`. Publicado el 28 de diciembre de 2026 bajo licencia Apache 2.0, esta pensado para despliegues de inferencia de contexto largo con huella de memoria predecible y para pipelines de agentes que necesitan llamadas a funciones fiables en multiples turnos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RWKV-7 lineal de tipo RNN (`RWKV7ForCausalLM`, implementacion `rwkv7_hf`); 32 capas, `d_model`=4096, 64 cabezas de 64 dimensiones, `intermediate_size`=16384 |
| Parametros totales | 7.199.141.888 (~7,2B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 262.144 tokens (256k), `max_position_embeddings`=262144 |
| Tipos de cuantizacion | FP8 E4M3 por bloques de 128x128 nativo en las 192 proyecciones lineales de los bloques; embeddings, normas, `lm_head` y `w/a/v/g_lora` en BF16 |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (compatible con la libreria `transformers`, requiere `trust_remote_code`) |

## Arquitectura y entrenamiento

La arquitectura es RWKV-7, un modelo recurrente lineal que sustituye la atencion clasica por una recurrencia con estado fijo por secuencia. Esto elimina la cache KV y hace que la memoria durante la inferencia sea constante en `O(1)` respecto a la longitud de la secuencia, lo que facilita el procesamiento de contextos de hasta 256.000 tokens sin crecimiento de memoria por token. El checkpoint cuenta con 32 capas, dimension de modelo de 4096 y capa de expansion de la FFN de 16384.

Tecnicamente, lo mas destacable es la cuantizacion FP8 nativa con granulado por bloques de 128x128: las proyecciones `r/k/v/o_proj` y `ffn.key/value` de los 192 bloques lineales estan almacenadas directamente en FP8 E4M3, mientras que los elementos sensibles (embeddings, capas de normalizacion, `lm_head` y los parametros LoRA `w/a/v/g_lora`) se mantienen en `bfloat16`. El `quantization_config` viene embebido en `config.json` y el modelo se ejecuta sin banderas adicionales de cuantizacion en `sgl-rwkv`. No se dispone en la informacion proporcionada de detalles sobre el corpus de entrenamiento, el numero de tokens, la composicion del dataset ni si se aplico RLHF o DPO.

## Capacidades

- Generacion de texto conversacional multi-turno con hasta 262.144 tokens de contexto.
- Razonamiento controlable en cuatro niveles (`off`, `low`, `medium`, `high`) mediante la plantilla de chat y etiquetas think.
- Generacion de codigo (HumanEval `pass@1` de 86,59% en nivel `medium`).
- Razonamiento matematico (GSM8K 87,72% en `low`; MATH-500 78,07% en `medium`).
- Tool calling / function calling nativo, con soporte de `<tool_call>` y `<tool_response>` en la plantilla de chat.
- Comportamiento agéntico multi-turno con preservacion del razonamiento entre turnos y fusion automatica de mensajes `user` consecutivos.
- Compatibilidad directa con arneses agénticos OpenAI-compatibles (`dsh`, `pi`) y con parsers de razonamiento/tool calling tipo Qwen.
- Capacidades multilingues limitadas a ingles y chino.

## Casos de uso

- Asistentes de programacion en produccion: el modelo puede leer ficheros, generar pruebas y aplicar correcciones sobre repositorios reales; en tareas de harness como `t1_read_bug` y `t3_edit_fix` alcanza el 100% en `pi` y hasta el 93,8% en `dsh`, lo que lo hace apto para integrarse en flujos de CI/CD asistidos.
- Agentes de automatizacion de tareas de software: con tool calling nativo y conservacion de razonamiento entre turnos, puede encadenar llamadas a herramientas de lectura, edicion y ejecucion con un presupuesto de herramienta de 8k tokens.
- Analisis de documentos largos: la ventana de 256k con memoria O(1) permite procesar manuales, bases de codigo o contratos completos sin cache KV ni escalado de memoria por token.
- Atencion al cliente automatizada: conversaciones multi-turno con contexto largo y niveles de esfuerzo de razonamiento ajustables segun la latencia aceptable (`off` o `low` para respuestas rapidas).
- Razonamiento matematico asistido: resolucion de problemas tipo olimpiada o ingenieria con nivel `medium`/`high` y hasta 16k tokens de presupuesto para matematicas.
- Despliegue en GPU de gama media: al ocupar ~7,4 GiB en FP8, cabe en tarjetas consumer o de centros de datos modestos, permitiendo servir inferencia local con contexto extendido que en un modelo de atencion equivalente exigiria mucha mas memoria.
- Evaluacion de agentes y arneses: el modelo esta preparado para servir como base de pruebas en entornos `pi` y `dsh`, con parametros de muestreo recomendados (`temperature`=0.6, `top_p`=0.90 para codigo interactivo).

## Benchmarks y rendimiento

Evaluados en FP8 nativo con `sgl-rwkv`, `temperature`=0.8, `top_p`=0.95. Los conjuntos estaticos reportan `avg@3` (media ± desviacion); los arneses agénticos reportan `avg@32` sobre 256 ejecuciones (8 tareas x 32).

| Benchmark | 7B-256k-FP8 (`low`) | 7B-256k-FP8 (`medium`) | 3B-160k (`low / med`) |
|---|---:|---:|---:|
| GSM8K | 87,72% ± 0,46% | 86,13% ± 0,15% | 76,27% / 78,06% |
| MATH-500 | 77,80% ± 2,25% | 78,07% ± 1,29% | 62,20% / 63,20% |
| HumanEval (`pass@1`) | 72,97% ± 1,27% | 86,59% ± 3,17% | 55,89% / 64,02% |
| BFCL-13 (estatico) | 76,13% ± 0,50% | 75,99% ± 0,25% | 70,92% / 69,72% |
| BFCL Agentic (memoria) | 32,04% (149/465) | — | 20,43% |
| BFCL Multi-Turn | 18,62% (149/800) | — | 6,75% |
| `pi` + `dsh` global (`avg@32`) | 87,50% (224/256) | 89,06% (228/256) | 84,77% / 84,38% |
| ├ `pi` (4 tareas) | 89,06% | 89,06% | 91,41% / 91,41% |
| └ `dsh` (4 tareas) | 85,94% | 89,06% | 78,12% / 77,34% |

Desglose por tarea de los arneses agénticos (`pi` + `dsh`, `avg@32`):

| Harness | Tarea | 7B-256k-FP8 (`low`) | 7B-256k-FP8 (`medium`) |
|---|---|---:|---:|
| `pi` | `t1_read_bug` | 96,9% (31/32) | 100,0% (32/32) |
| `pi` | `t2_write_test` | 62,5% (20/32) | 56,2% (18/32) |
| `pi` | `t3_edit_fix` | 96,9% (31/32) | 100,0% (32/32) |
| `pi` | `t4_no_tool` | 100,0% (32/32) | 100,0% (32/32) |
| `dsh` | `t1_read_bug` | 93,8% (30/32) | 93,8% (30/32) |
| `dsh` | `t2_write_test` | 90,6% (29/32) | 84,4% (27/32) |
| `dsh` | `t3_edit_fix` | 59,4% (19/32) | 78,1% (25/32) |
| `dsh` | `t4_no_tool` | 100,0% (32/32) | 100,0% (32/32) |

Desglose de BFCL con estado (`low`):

- BFCL Agentic (32,04%): `memory_kv` 23,23% (36/155), `memory_vector` 40,65% (63/155), `memory_rec_sum` 32,26% (50/155).
- BFCL Multi-Turn (18,62%): `base` 27,00% (54/200), `miss_func` 10,00% (20/200), `miss_param` 19,00% (38/200), `long_context` 18,50% (37/200).

## Requisitos de hardware

- VRAM estimada en FP8 nativo: aproximadamente 7,4 GiB para los pesos, mas estado recurrente y activaciones; el repositorio completo ocupa 8,0 GB.
- GPU recomendadas: Hopper, Ada o Blackwell, segun la documentacion de `sgl-rwkv` (H100, A100/L40S en Ada/Ampere segun soporte FP8 de `sgl-rwkv`, RTX 4090 en el caso de Ada).
- Cabida en GPU de consumo: si, en tarjetas de 16 GB o superiores (por ejemplo RTX 4090 de 24 GB) con margen para el estado y las activaciones; en tarjetas de 12 GB el margen es muy ajustado.
- Despliegue: `sgl-rwkv` (servidor compatible con la API de OpenAI) es la opcion recomendada y ejecuta el FP8 nativo sin banderas adicionales. La model card no detalla soporte de llama.cpp, Ollama o TGI para este checkpoint.
- Latencia y throughput: no se proporcionan cifras concretas; la arquitectura promete inferencia rapida en contexto largo gracias a la ausencia de cache KV y a pesos FP8. Las banderas sugeridas de despliegue incluyen `--chunked-prefill-size 8192`, `--cuda-graph-max-bs-decode 64` y `--mamba-full-memory-ratio 4.0`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento clave | Licencia |
|---|---:|---:|---|---|
| RWKV7-7B-256k-harness-FP8 | 7,2B | 256k | GSM8K 87,72%, MATH-500 78,07%, HumanEval 86,59%, BFCL-13 76,13% | Apache 2.0 |
| RWKV7-3B-160k (referencia del autor) | ~3B | 160k | GSM8K 78,06%, MATH-500 63,20%, HumanEval 64,02%, BFCL-13 70,92% | No disponible en la informacion |
| Modelos de atencion de ~7B (p. ej. Qwen2.5-7B, Llama 3.1 8B, Mistral 7B) | 7-8B | 32k-128k | No se han publicado cifras comparables en la informacion proporcionada | Diversas |

La comparativa con modelos de atencion de tamano similar se limita a las caracteristicas estructurales disponibles: RWKV7-7B-256k-harness-FP8 ofrece 256k de contexto con memoria O(1) y FP8 nativo, mientras que los modelos de atencion tipicos de 7-8B dependen de cache KV creciente con el contexto y no disponen de cubos de cuantizacion nativos por bloques en este formato. No hay datos de benchmarks comparativos directos en la informacion proporcionada.

## Limitaciones y advertencias

- Idiomas: solo ingles y chino; no se garantiza rendimiento en castellano ni en otros idiomas.
- Razonamiento agéntico sensible a la tarea: aunque `t1_read_bug` y `t4_no_tool` llegan al 100%, `t2_write_test` cae a 56,2-62,5% en `pi` y a 84,4-90,6% en `dsh`, y `t3_edit_fix` en `dsh` cae al 59,4% con nivel `low`. El BFCL Multi-Turn global es de solo 18,62% y el BFCL Agentic de 32,04%, lo que indica margen de mejora en tareas de multiples llamadas y memoria persistente.
- Riesgo de alucinacion: los modelos de 7B con tool calling son propensos a inventar nombres de funciones o parametros; el desglose `miss_func` (10,00%) y `miss_param` (19,00%) de BFCL confirma esa debilidad.
- Restricciones de licencia: Apache 2.0 permite uso comercial sin royalties, siempre que se cumplan las obligaciones de atribucion y aviso de cambios.
- Requiere `trust_remote_code` en `transformers`, lo que implica ejecutar codigo del repositorio: conviene auditar la implementacion antes de desplegar.
- El FP8 nativo esta pensado para GPUs Hopper/Ada/Blackwell; en hardware sin soporte o con soporte parcial de FP8 puede ser necesario convertir el modelo, y no se describe un procedimiento de conversion en la model card.
- La preservacion del razonamiento entre turnos y los parsers de tool calling dependen de arneses concretos y de la plantilla de chat; configuraciones personalizadas pueden romper el comportamiento esperado.
- El checkpoint tiene 0 descargas y 0 likes en el momento de la consulta; hay poca evidencia externa de produccion al margen de la evaluacion del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rwkv-org/RWKV7-7B-256k-harness-FP8
- Repositorio de inferencia `sgl-rwkv`: https://github.com/Joluck/sgl-rwkv
- No se han proporcionado otros enlaces (papers, blogs, demos) en la informacion disponible.
