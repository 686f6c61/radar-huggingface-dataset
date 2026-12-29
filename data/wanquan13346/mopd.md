# wanquan13346/mopd

## Resumen

`wanquan13346/mopd` es un repositorio de checkpoints de destilacion en politica (*on-policy distillation*) en multiples etapas sobre el modelo base Qwen2.5-3B-Instruct. Lo publica el usuario `wanquan13346` en Hugging Face y esta orientado al entrenamiento de agentes de busqueda (*search-agent*), segun las etiquetas de la model card. No se trata de un modelo nuevo entrenado desde cero, sino de instantaneas intermedias de un proceso de destilacion de trazas de razonamiento y busqueda.

El modelo base, Qwen2.5-3B-Instruct, es un transformer decoder-only de 3.000 millones de parametros con 32.000 tokens de contexto (datos del propio Qwen2.5, no del repositorio). El repositorio ocupa 20,4 GB en total y contiene checkpoints en `safetensors` en `bfloat16` de 6,79 GB cada uno, lo que indica que almacena varias ejecuciones o pasos.

Su relevancia es limitada: no hay descargas ni likes, la model card no documenta resultados de evaluacion y el pipeline no esta declarado. Resulta util unicamente como material de investigacion para estudiar destilacion en politica multi-etapa, no como modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-3B-Instruct) |
| Parametros totales | no disponible en la model card; ~3.000 millones apuntados por el modelo base |
| Parametros activos | no es MoE; no aplica |
| Longitud de contexto | no disponible en la model card; el modelo base Qwen2.5-3B-Instruct soporta hasta 32.768 tokens |
| Tipos de cuantizacion | no disponible (checkpoints publicados en `bfloat16`); el modelo base admite GGUF/AWQ/GPTQ en repositorios de terceros |
| Idiomas soportados | no disponibles en la model card; el modelo base Qwen2.5 cubre mas de 29 idiomas, incluido espanol |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (`bfloat16`) |
| Tamano del repositorio | 20,4 GB |
| Metodo de entrenamiento | destilacion en politica multi-etapa (on-policy, multi-stage process distillation) con FSDP y posterior merge de shards |
| Checkpoints incluidos | `half_trained/official_sdar_ablation_v21_t1_only_a100/hf_step30`, `.../hf_step60`, `half_trained/official_v91_stage_hindsight_a100/hf_step60` (feedback verificado, 6,79 GB cada uno) |

## Arquitectura y entrenamiento

La arquitectura es la del modelo base Qwen2.5-3B-Instruct: transformer decoder-only con atencion por query/key/value agrupada, RoPE y activaciones SwiGLU, de 3.000 millones de parametros en `bfloat16`. El repositorio no anade cambios estructurales; solo contiene pesos afinados mediante destilacion.

El entrenamiento se describe en la model card como **multi-stage on-policy process distillation** con el objetivo de construir un *search-agent*. Los pasos disponibles incluyen `hf_step30` y `hf_step60` de la ejecucion `official_sdar_ablation_v21_t1_only_a100`, y `hf_step60` de `official_v91_stage_hindsight_a100`, lo que sugiere una ablacion sobre SDAR (search-driven agent reasoning, presumiblemente) con etapas de *hindsight* en la version v91. Todos los checkpoints se obtuvieron descomponiendo el ajuste con FSDP y posteriormente fusionando los shards en un unico `safetensors` con verificacion byte a byte. No se informa del numero de tokens de entrenamiento, de la composicion del dataset, ni del uso de RLHF o DPO, solo de la etiqueta `on-policy-distillation`.

## Capacidades

- Generacion de texto y razonamiento multi-paso, heredados del modelo base Qwen2.5-3B-Instruct.
- Orientacion declarada a *search-agent*: uso de herramientas de busqueda y ciclos de razonamiento con llamadas a herramientas en contexto.
- Soporte de *function calling* / *tool calling* heredado del modelo base.
- Capacidad multilingue limitada a la del modelo base (Qwen2.5 cubre mas de 29 idiomas).
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito ni etiquetas think en la model card.
- Ventana de contexto: la del modelo base segun la documentacion de Qwen2.5 (32.768 tokens); no se ha modificado en este repositorio.

## Casos de uso

- **Investigacion de destilacion en politica**: analizar la evolucion de los pesos entre `hf_step30` y `hf_step60` para estudiar como afecta la destilacion multi-etapa a la calidad de las trazas del agente de busqueda.
- **Reproduccion de ablaciones SDAR**: los checkpoints de `official_sdar_ablation_v21_t1_only_a100` permiten comparar configuraciones de destilacion y validar resultados de un articulo o tesis en curso.
- **Evaluacion de agentes de busqueda en entornos controlados**: usar los checkpoints para medir tasa de exito de llamadas a herramientas de busqueda y coherencia de razonamiento en un benchmark interno.
- **Punto de partida para afinado posterior**: al estar basados en Qwen2.5-3B-Instruct y con licencia Apache 2.0, se pueden reentrenar con LoRA o QLoRA sobre tareas concretas de recuperacion documental.
- **Comparacion de estados de entrenamiento**: la existencia de pasos intermedios (step30 y step60) permite diagnosticar perdida de capacidad conversacional durante la destilacion y fijar el mejor checkpoint.
- **Prototipos de agentes RAG ligeros**: desplegar en hardware modesto (menos de 8 GB en cuantizacion) un agente de busqueda interna con la ventana de contexto de 32k del modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- En `bfloat16` (formato publicado): ~6,8 GB para los pesos mas cache KV; VRAM total estimada de 10-12 GB con contexto moderado (8k-16k tokens).
- En cuantizacion de 4 bits (GGUF Q4_K_M, disponible en el modelo base): ~2,2 GB de pesos; cabe comodamente en GPUs consumer de 6 GB o mas (RTX 3060, RTX 4060, RTX 4090).
- En 8 bits: ~3,8 GB de pesos; recomendable en GPUs de 8 GB o superiores.
- GPU recomendadas para entrenamiento y evaluacion completa: A100 40/80 GB, H100 80 GB (los nombres de ejecucion contienen `a100`, lo que indica que se entrenaron en A100 con FSDP).
- Despliegue: los checkpoints estan en `safetensors` y son compatibles con vLLM, TGI y transformers; para `llama.cpp` o Ollama habria que convertir los pesos a GGUF.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `wanquan13346/mopd` | ~3.000 M (heredado) | 32.768 tokens (heredado) | Apache 2.0 | Repositorio Hugging Face, 0 descargas | Checkpoints intermedios, sin benchmarks |
| Qwen/Qwen2.5-3B-Instruct | 3.000 M | 32.768 tokens | Apache 2.0 | Publico y estable | Base, ampliamente evaluado y cuantizado |
| Qwen2.5-Coder-3B-Instruct | 3.000 M | 32.768 tokens | Apache 2.0 | Publico | Especializado en codigo |
| Meta-Llama-3.2-3B-Instruct | 3.200 M | 128.000 tokens | Llama 3.2 Community | Publico | Contexto mayor, licencia restringida |

## Limitaciones y advertencias

- No hay resultados de evaluacion ni descargas: no existe evidencia de que los checkpoints sean superiores o incluso comparables al modelo base.
- Al ser un modelo de destilacion en politica con solo 30-60 pasos, puede haber perdido capacidad generalista del Qwen2.5-3B-Instruct original.
- La model card no especifica el dataset de entrenamiento, lo que impide evaluar sesgos o contaminacion por sobreajuste a tareas del benchmark de SDAR.
- Riesgo de alucinacion propio de un modelo de 3B, especialmente cuando se invoca a busqueda sin verificacion de resultados.
- Uso comercial permitido por Apache 2.0, pero sin garantias de calidad para aplicaciones en produccion.
- Idiomas y contexto no estan documentados en la model card; hay que asumir los del modelo base hasta validacion propia.
- No hay archivo de configuracion de pipeline ni plantilla de chat publicada en la informacion disponible; el formato de conversacion puede requerir adaptacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wanquan13346/mopd
- Modelo base Qwen2.5-3B-Instruct: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Repositorio oficial de Qwen2.5: https://github.com/QwenLM/Qwen2.5
