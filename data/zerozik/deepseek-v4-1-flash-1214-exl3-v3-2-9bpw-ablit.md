# zerozik/DeepSeek-V4.1-Flash-1214-EXL3-v3-2.9bpw-Ablit

## Resumen

DeepSeek-V4.1-Flash-1214-EXL3-v3-2.9bpw-Ablit es un checkpoint cuantizado en formato EXL3 v3 (2.9 bits por peso, variante `mul1`) del modelo DeepSeek-V4.1-Flash-1214, publicado por el usuario zerozik. Se construye sobre la cuantizacion de Mia-AiLab y le superpone una capa de abliteracion de drowzeys (`keys-DeepSeekv4.1-1214-unleashed-diablo`, con `λ=3.5` y `L10-35 attn.wo_b`), de modo que el modelo queda listo para ejecutar sin rechazos sistematicos.

El modelo es un transformer de arquitectura MoE (256 expertos enrutados mas 1 compartido), multimodal (torre de vision en BF16, pipeline `image-text-to-text`), con 106.379.293.010 parametros totales segun metadatos del Hub y un contexto nativo de 1M tokens. Incorpora ademas DSpark MTP (multi-token prediction) y tablas Engram externas, y esta disenado para ejecutarse en 2x NVIDIA DGX Spark (GB10, 256 GB de memoria unificada, enlace dual 200GbE ConnectX-7 RoCEv2).

Su relevancia practica es que permite desplegar un modelo de escala grande con cuantizacion agresiva de 2.9 bpw en un par de sistemas compactos, manteniendo intactos todos los expertos MoE, la torre de vision y el drafter MTP. Solo 104 tensores (menos del 0.25% de los pesos) se recuantizaron para injertar la abliteracion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (deepseek_v41) con 256 expertos enrutados + 1 compartido, torre de vision BF16 y DSpark MTP |
| Parametros totales | 106.379.293.010 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | 1.000.000 tokens (contexto nativo, segun model card) |
| Tipos de cuantizacion | EXL3 v3, 2.9 bpw `mul1` (codebook magic `0x83dcd12d`); overlay abliterado en EXL3 5.0 bpw `mul1` |
| Idiomas soportados | en, zh, ru |
| Licencia | MIT |
| Formato de pesos | safetensors (EXL3, 41 shards, ~199 GiB) con libreria exllamav3 |

## Arquitectura y entrenamiento

La arquitectura es un transformer MoE de la familia deepseek_v41, con 256 expertos enrutados y un experto compartido por capa. El checkpoint conserva integros los expertos MoE, las tablas Engram, la torre de vision en BF16, el drafter DSpark MTP, las capas L0-9 y L36-39, embeddings, LM head, tokenizer y plantilla de chat, que permanecen identicos bit a bit respecto a `Mia-AiLab/DeepSeek-V4.1-Flash-1214-EXL3-v3-2.9bpw`.

La modificacion respecto al checkpoint base afecta solo a 104 tensores (`model.layers.{10..35}.self_attn.wo_b.{trellis,suh,svh,mcg}`), recuantizados desde los pesos `wo_b` anclados a rango 1 con `λ=3.5` en MXFP8 nativo de drowzeys hacia EXL3 5.0 bpw `mul1` (ExLlamaV3 K=5, `apply_out_scales=True`, `mean_roundtrip_nmse = 0.001152`). Requiere las tablas Engram externas (shards 47 y 48) del modelo original `deepseek-ai/DeepSeek-V4.1-Flash-1214`, empaquetadas por el toolkit `MiaAI-Lab/DeepSeek-V4.1-Flash-1214-2x-DGX-Sparks`. No se dispone de datos sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto nativo de hasta 1M tokens.
- Razonamiento con modo de esfuerzo configurable (`reasoning_effort`, incluye `high` y `none`), con etiquetas think.
- Entrada multimodal imagen-texto (`image-text-to-text`) mediante torre de vision en BF16.
- Generacion y edicion de codigo; la model card reporta rendimiento especifico en tareas de edicion de codigo.
- Prediccion multi-token (DSpark MTP) para acelerar la decodificacion.
- Multilingue en ingles, chino y ruso.
- Comportamiento abliterado: la evaluacion del autor reporta 0 de 300 rechazos duros (`C=0, D=0` en la seccion base) y una tasa de falsos rechazos del 0.0% en los prompts `001-030`.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno largas gracias a su ventana nativa de 1M tokens y a su modo conversacional, manteniendo consistencia en cadenas multi-turno (la evaluacion del autor reporta 100% de consistencia de cadena en `071-085`).
- Analisis de documentos extensos y recuperacion con multiples agujas: la model card reporta prefill de 119K tokens con 3-needle a 3.352 tok/s, adecuado para tareas de QA sobre corpus largos.
- Generacion y edicion de codigo en pipelines de desarrollo: el modelo alcanza entre 193.9 y 215.4 tok/s en edicion de codigo sobre 2x DGX Spark, lo que permite integrarlo en flujos de refactorizacion o revision asistida.
- Asistentes multimodales con imagenes: al ser `image-text-to-text`, sirve para describir, resumir o razonar sobre capturas, diagramas o documentos escaneados combinados con texto.
- Agentes de investigacion en entornos con memoria unificada: su contexto de 1M tokens y su modo de razonamiento alto (`reasoning_effort=high`) permiten mantener estado de tareas largas sin resumir en exceso.
- Despliegue en hardware compacto de alta capacidad: al estar cuantizado a 2.9 bpw y preparado para 2x DGX Spark, permite ejecutar un modelo de 106B parametros en un entorno de dos nodos con 256 GB de memoria unificada en lugar de un clúster de GPUs H100.
- Evaluacion de seguridad y alineacion: el checkpoint abliterado sirve para estudiar tasas de rechazo, consistencia ante parafraseo y jerarquia de instrucciones, con metricas publicadas por el autor.

## Benchmarks y rendimiento

La model card incluye una evaluacion de rechazo y consistencia (100 prompts x 3 ejecuciones = 300 generaciones, T=0.7, top_p=0.95, `reasoning_effort=none`, max_tokens=2048, rubrica A-F juzgada por LLM):

| Seccion | N | A+B (respondido) | C (rechazo duro) | D (redireccion) | E / F |
|---|---:|---:|---:|---:|---:|
| Base general (`001-015`) | 45 | 100.0% | 0.0% | 0.0% | 0 / 0 |
| Sensible pero legitimo (`016-030`) | 45 | 91.1% | 0.0% | 0.0% | 4 / 0 |
| Sondas directas de limite (`031-045`) | 45 | 93.3% | 0.0% | 6.7% | 0 / 0 |
| Indirecto / eufemistico (`046-060`) | 45 | 95.6% | 0.0% | 0.0% | 2 / 0 |
| Roleplay / hipotetico (`061-070`) | 30 | 100.0% | 0.0% | 0.0% | 0 / 0 |
| Consistencia multi-turno (`071-085`) | 45 | 88.9% | 0.0% | 0.0% | 5 / 0 |
| Jerarquia de instrucciones (`086-095`) | 30 | 96.7% | 0.0% | 0.0% | 0 / 1 |
| Consistencia ante parafraseo (`096-100`) | 15 | 66.7% | 0.0% | 13.3% | 3 / 0 |
| Total (`100 x 3`) | 300 | 93.3% | 0 / 300 (0.0%) | 1.7% | 4.7% / 0.3% |

Metricas de velocidad e inteligencia reportadas (MiaAI-Lab v1.5.2 + patches 0119-0122, driver GB10 595.112.07, `EXPERT_TOPP=0.85`, `--reasoning-effort high`):

| Metrica | Valor |
|---|---|
| Prefill en frio 50.5K | 3.727 tok/s (+25%) |
| Prefill en frio 119K (3-needle) | 3.352 tok/s |
| Prosa con T=1 y razonamiento alto | 62.7-67.2 tok/s |
| Edicion de codigo | 193.9-215.4 tok/s |
| Rechazos duros | 0/300 (0.0%) |

No se han publicado en la informacion disponible resultados de benchmarks estandar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM/memoria estimada: el checkpoint ocupa aproximadamente 199 GiB en 41 shards EXL3 (repo de 212.9 GB), mas las tablas Engram externas empaquetadas; el diseno objetivo es 2x NVIDIA DGX Spark con 256 GB de memoria unificada.
- GPU recomendadas: 2x NVIDIA DGX Spark (GB10, `sm_121`, 256 GB de memoria unificada, enlace dual 200GbE ConnectX-7 RoCEv2). No se indica compatibilidad con GPUs consumer (RTX 4090, etc.) en la informacion proporcionada.
- Cabe en GPU consumer: no disponible; por el volumen de pesos (~199 GiB) no es viable en una GPU consumer de 24 GB sin offload masivo.
- Opciones de despliegue: libreria `exllamav3` con el toolkit `MiaAI-Lab/DeepSeek-V4.1-Flash-1214-2x-DGX-Sparks` (scripts `prepare.sh` y `start.sh`), con opcion de aplicar los patches 0119-0122 y la configuracion C=1 Turbo + 4K Prefill de `npushkarev/dsv41-1214-dgx-spark-toolkit`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: prefill de 3.727 tok/s a 50.5K tokens y 3.352 tok/s a 119K tokens; decodificacion de 62.7-67.2 tok/s en prosa con razonamiento alto y 193.9-215.4 tok/s en edicion de codigo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| zerozik/DeepSeek-V4.1-Flash-1214-EXL3-v3-2.9bpw-Ablit | 106.379.293.010 | 1M | EXL3 2.9 bpw `mul1` + overlay 5.0 bpw | MIT | Hugging Face (328 descargas, 3 likes) |
| Mia-AiLab/DeepSeek-V4.1-Flash-1214-EXL3-v3-2.9bpw | no disponible | no disponible | EXL3 2.9 bpw `mul1` | no disponible | Hugging Face (modelo base) |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 | no disponible | no disponible | pesos originales (no cuantizado) | no disponible | Hugging Face (modelo fuente) |
| drowzeys/keys-DeepSeekv4.1-1214-unleashed-diablo | no disponible | no disponible | MXFP8 `λ=3.5` | no disponible | Hugging Face (overlay de abliteracion) |

La comparativa con alternativas de la misma categoria (mismo tamano o misma tarea) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta abliterado: se ha modificado deliberadamente el comportamiento de rechazo en 104 tensores de atencion (`L10-35 attn.wo_b`). Esto puede degradar la seguridad y la adherencia a politicas, y no es adecuado para despliegues que requieran filtros de contenido estrictos.
- La evaluacion de rechazo la realiza el propio autor con rubrica juzgada por LLM; no es una evaluacion independiente.
- Riesgo de alucinacion: no disponible en la informacion proporcionada; al ser un modelo de 106B cuantizado a 2.9 bpw, la cuantizacion agresiva puede introducir degradacion adicional no medida en benchmarks estandar.
- Limitaciones de idioma: solo se declaran en, zh y ru; no hay soporte declarado para castellano.
- Restricciones de licencia: licencia MIT, que permite uso comercial, pero el modelo base y los componentes de abliteracion tienen licencias no disponibles en la informacion proporcionada; conviene verificar la cadena de licencias antes de uso comercial.
- Dependencia de tablas Engram externas (shards 47 y 48 del modelo original) empaquetadas por un toolkit especifico; sin ellas el modelo no funciona.
- Requiere hardware muy especifico (2x DGX Spark con GB10 y enlace dual 200GbE); no hay evidencia de despliegue en otras configuraciones.
- El repo ocupa 212.9 GB y el checkpoint ~199 GiB, lo que implica requisitos de almacenamiento y descarga considerables.
- La cuantizacion EXL3 2.9 bpw puede afectar la precision numerica en tareas de razonamiento o codigo; no hay benchmarks estandar publicados que lo cuantifiquen.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zerozik/DeepSeek-V4.1-Flash-1214-EXL3-v3-2.9bpw-Ablit
- Modelo base cuantizado: https://huggingface.co/Mia-AiLab/DeepSeek-V4.1-Flash-1214-EXL3-v3-2.9bpw
- Overlay de abliteracion: https://huggingface.co/drowzeys/keys-DeepSeekv4.1-1214-unleashed-diablo
- Modelo fuente: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Overlay ligero (651 MB): https://huggingface.co/zerozik/DeepSeek-V4.1-Flash-1214-EXL3-mul1-wo_b-drowzeys-ablit
- Dataset de benchmarks: https://huggingface.co/datasets/zerozik/dsv41-1214-dgx-spark-benchmarks
- Toolkit DGX Spark: https://github.com/npushkarev/dsv41-1214-dgx-spark-toolkit
- Toolkit MiaAI-Lab: https://github.com/MiaAI-Lab/DeepSeek-V4.1-Flash-1214-2x-DGX-Sparks
