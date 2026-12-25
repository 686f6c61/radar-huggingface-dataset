# youshinh/syki-lite

## Resumen

syki-lite es una familia de modelos destilados en japonés e inglés publicada por youshinh (distribución en GGUF cuantizado, `quantized_by: youshinh`), pensada para el asistente offline [syki](https://github.com/youshinh/syki) bajo licencia Apache 2.0. Se construye mediante destilación desde `third-intelligence/edama-petit-0.1-31b-a3b-gguf` (Apache 2.0) sobre los modelos base `Qwen/Qwen3.5-4B` y `Qwen/Qwen3.5-2B`, con entrenamiento de adaptadores descrito en la model card como "lora-muon".

El objetivo declarado es obtener un asistente ligero y rápido que pueda ejecutarse en CPU, con fidelidad estricta a instrucciones en japonés, reescritura, resumen y estructuración en Markdown, y con ausencia de filtración de chino simplificado y de bucles repetitivos. La familia incluye variantes 4B (v8.2, v8, v7 y v5 heredada) y 2B (v8-mini y v7-mini); el repositorio publica pesos completos con 1.881.825.088 parámetros según los metadatos del Hub para la variante 2B.

Su relevancia actual radica en que combina un rendimiento medido en decenas de tokens por segundo sobre Vulkan o CPU con ventanas de contexto configurables de 2048 a 4096 tokens, y en que la model card reporta `M-IFEval-Ja` de 62,73% para v8.2 frente a 42,24% de v7, además de eliminar los bucles observados en el modelo base `Qwen3.5-2B`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (fine-tune destilado de Qwen3.5-4B / Qwen3.5-2B); no se especifica el detalle interno de la arquitectura base en la informacion disponible |
| Parametros totales | 1.881.825.088 (metadatos del Hub para la variante 2B); no disponible para las variantes 4B |
| Parametros activos | no disponible |
| Longitud de contexto | Configurable en servidor; ejemplos de la model card con 2048 y 4096 tokens (valor maximo nativo no disponible) |
| Tipos de cuantizacion | GGUF Q4_K_M (unica cuantizacion publicada) |
| Idiomas soportados | Japones y ingles (`ja`, `en` en la model card; el campo `language` del Hub solo declara `ja`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (library_name: gguf), consumible por llama.cpp / llama-server |

## Arquitectura y entrenamiento

syki-lite no es un modelo entrenado desde cero, sino un fine-tune destilado: se parte de `Qwen/Qwen3.5-4B` y `Qwen/Qwen3.5-2B` (ambos Apache 2.0) y se destila el comportamiento de `third-intelligence/edama-petit-0.1-31b-a3b-gguf`, un modelo japonés de 31B con activación de 3B por token. La model card etiqueta el método como "distillation" y "lora-muon", lo que indica adaptadores LoRA optimizados con Muon, aunque no se detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO.

La principal innovación declarada es el control de adherencia a instrucciones en japonés y la supresión de artefactos degenerados. La model card indica que v8.2 eleva `M-IFEval-Ja` (161 prompts, verificador de especificación en japonés v2) de 42,24% a 62,73% (+20,50 puntos, `p_holm < 0,0001`) manteniendo `eval_60` en 95,0% y `JMMLU` en 67,26% (frente a 70,24% de v7, no significativo, `p_holm = 0,53`), con cero filtración de chino simplificado y cero bucles. La model card recomienda además desactivar el modo de razonamiento de Qwen3.5 en servidores llama.cpp para evitar que las etiquetas think se filtren en la salida.

## Capacidades

- Generacion de texto conversacional en japones e ingles con fidelidad estricta a instrucciones.
- Reescritura y resumen de textos, con control de formato y longitud.
- Estructuracion en Markdown (la variante 2B v8-mini obtiene 13/13 en `markdown_struct`).
- Redaccion de notas tecnicas y documentacion.
- Razonamiento y conocimiento general de dominio japones medido con `JMMLU` y `M-IFEval-Ja`.
- Servido con API compatible con OpenAI a traves de `llama-server`, con `chat_template_kwargs: {"enable_thinking": false}`.
- Ejecucion local y offline, incluida CPU sin GPU.
- No hay evidencia en la informacion disponible de soporte de tool calling, function calling, agentes multi-paso, vision, audio ni modo think habilitado (va desactivado por recomendacion del autor).

## Casos de uso

- Atencion al cliente en japones: conversaciones multi-turno con contexto de 2048-4096 tokens y temperatura 0,0 para respuestas deterministas en consultas repetitivas.
- Reescritura y pulido de documentacion tecnica: convertirlo en el paso de formateo de un pipeline que recibe borradores y devuelve Markdown limpio con listas y encabezados, aprovechando el 13/13 en `markdown_struct` de la variante 2B.
- Resumen de notas y actas en entornos ofimaticos: integracion en el asistente de escritorio syki para resumir articulos o reuniones sin salida a red, con el 4B v8.2 como predeterminado.
- Asistente local en portatiles sin GPU: la variante 2B v7-mini corre en CPU con `-ngl 0 -t 4` a 207,2 tok/s sobre Vulkan, apropiada para equipos con poca RAM.
- Clasificacion y formateo de tickets: usar el modelo como paso previo a un sistema de tickets para normalizar entradas en japones y extraer puntos clave en listas.
- Generacion de notas de version y changelogs: a partir de diffs o listas de cambios, pedir al modelo que produzca un changelog en Markdown en japones o ingles.
- Procesado por lotes offline en investigacion: ejecucion local con `llama-server` en contenedores sin acceso a Internet, cumpliendo requisitos de privacidad de datos.

## Benchmarks y rendimiento

Evaluados con `llama-server b12818` (Vulkan), `Q4_K_M`, `temperature=0.0` y modo think desactivado, segun la model card.

Clase 4B:

| Modelo | Tamano | Velocidad | `eval_60` | `M-IFEval-Ja` | `JMMLU` (168) | `cn / loop` |
|---|---:|---:|---:|---:|---:|---:|
| syki-lite-v8.2 (4B) | 2,55 GiB | 98,8 tok/s | 57/60 (95,0%) | 62,73% (`v2`, 161) | 67,26% | 0 / 0 |
| syki-lite-v8 (4B) | 2,55 GiB | 96,6 tok/s | 56/60 (93,3%) | 60,87% (`v2`, 161) | 68,45% | 0 / 0 |
| syki-lite-v7 (4B) | 2,55 GiB | 106,2 tok/s | 57/60 (95,0%) | 42,24% (`v2`, 161) | 70,24% | 0 / 0 |
| syki-lite-v5 (heredado, base Qwen3) | 2,33 GiB | 137,3 tok/s | 53/60 (88,3%) | 44,0% (141) | 60,1% | 0 / 1 |
| Qwen3.5-4B (base) | 2,55 GiB | 111,7 tok/s | 53/60 (88,3%) | 39,7% (141) | 69,0% | 0 / 0 |
| Qwen3-4B-Instruct-2507 | 2,33 GiB | 142,9 tok/s | 50/60 (83,3%) | no disponible | no disponible | no disponible |

Clase 2B (datos parciales de la model card):

| Modelo | Tamano | Velocidad | `eval_60` | `JMMLU` | Extras |
|---|---:|---:|---:|---:|---|
| syki-lite-v8-mini (2B) | 1,20 GiB | 179,8 tok/s | 90,0% | 48,21% | `markdown_struct` 13/13 |
| syki-lite-v7-mini (2B) | 1,20 GiB | 207,2 tok/s | 85,0% | no disponible | Recomendado para CPU/RAM baja |

La model card indica ademas que el 4B supera a `gemma-4-E2B-it`, `gemma-3-4b-it` y `Qwen3-4B-Instruct-2507` por entre 7 y 16 items en `eval_60`, y que el 2B v8-mini elimina los bucles observados en `Qwen3.5-2B`. No se publican resultados de MMLU, HumanEval ni GSM8K.

## Requisitos de hardware

- VRAM/RAM para 4B: 2,55 GiB de pesos Q4_K_M; con contexto de 4096 conviene reservar entre 3,5 y 4,5 GiB totales (estimacion).
- VRAM/RAM para 2B: 1,20 GiB de pesos Q4_K_M; ejecutable en CPU con `-ngl 0 -t 4` y contexto de 2048.
- Consumo de GPU: el autor proporciona cifras sobre Vulkan; no recomienda modelos concretos. Inferencia con `-ngl 99` en GPU consumer de 8 GB es viable por tamano de pesos; el rendimiento en RTX 4090, A100 o H100 no esta publicado.
- Cabe en GPU consumer: si, en cualquier GPU con 4 GB o mas para 4B y 2 GB o mas para 2B (estimacion basada en el tamano del archivo).
- Despliegue: `llama-server` (llama.cpp) o la aplicacion de escritorio syki (Windows x64). No hay referencias a vLLM, TGI u Ollama en la informacion disponible.
- Rendimiento medido: 98,8 tok/s (4B v8.2 Q4_K_M, Vulkan), 179,8 tok/s (2B v8-mini), 207,2 tok/s (2B v7-mini). No se publica TTFT ni latencia p95.

## Comparativa con modelos similares

| Criterio | syki-lite-v8.2 (4B) | Qwen3.5-4B | Qwen3-4B-Instruct-2507 | syki-lite-v8-mini (2B) |
|---|---|---|---|---|
| Parametros | base 4B | 4B | 4B | base 2B (1.881.825.088 en metadatos del Hub) |
| Contexto | 2048-4096 configurable en ejemplos | no disponible | no disponible | 2048 en configuracion CPU de ejemplo |
| `eval_60` | 57/60 | 53/60 | 50/60 | 90,0% |
| `M-IFEval-Ja` | 62,73% | 39,7% | no disponible | no disponible |
| `JMMLU` | 67,26% | 69,0% | no disponible | 48,21% |
| Licencia | Apache 2.0 | Apache 2.0 | no disponible en la informacion | Apache 2.0 |
| Disponibilidad | GGUF Q4_K_M en este repo | modelo base | modelo base | GGUF Q4_K_M en este repo |

La model card menciona otros peers (`gemma-4-E2B-it`, `gemma-3-4b-it`, `LFM3-1.7B`) pero solo reporta el delta en `eval_60` y el bloqueo de `LFM3-1.7B` por licencia no Apache 2.0.

## Limitaciones y advertencias

- El campo `language` del Hub solo declara `ja`; el ingles consta en la model card pero no esta garantizado en todos los prompts.
- Riesgo de filtración de etiquetas think si se deja activado el modo razonamiento de Qwen3.5; el autor exige `enable_thinking: false` en llama-server.
- Ventana de contexto efectiva limitada por configuracion (2048-4096 tokens en los ejemplos); no se documenta el maximo nativo.
- Solo se publica cuantizacion Q4_K_M; no hay versiones FP16/BF16 ni otras cuantizaciones para comparar perdida de calidad.
- No hay evidencia de alineamiento adicional tipo RLHF/DPO, por lo que el riesgo de alucinacion en conocimiento factual no esta mitigado de forma explicita.
- No consta soporte de tool calling ni de agentes multi-paso, lo que excluye su uso directo en orquestacion automatizada compleja.
- El benchmark `eval_60` es propio del autor (60 items) y no un estandar externo; conviene replicarlo antes de adoptarlo en produccion.
- La variante v5 heredada registra un bucle (`loop = 1`) y debe evitarse salvo por compatibilidad.
- El repositorio ocupa 17,3 GB, muy superior al tamano de un unico GGUF Q4_K_M, por la coexistencia de multiples variantes; el usuario debe descargar solo el archivo necesario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/youshinh/syki-lite
- README en japones: https://huggingface.co/youshinh/syki-lite/blob/main/README.ja.md
- Repositorio syki en GitHub: https://github.com/youshinh/syki
- Releases de syki: https://github.com/youshinh/syki/releases/latest
- Registro de entrenamiento y auditoria (Zenn, JA): https://zenn.dev/youshin/scraps/c299d951d87931
- Video de presentacion (JA): https://youtu.be/Oflt-sd5Lps
- Product Film (EN): https://youtu.be/EKQ3n2gvK8s
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B y https://huggingface.co/Qwen/Qwen3.5-2B
- Modelo destilado origen: https://huggingface.co/third-intelligence/edama-petit-0.1-31b-a3b-gguf
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
