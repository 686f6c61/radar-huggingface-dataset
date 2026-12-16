# Xylolabs/Qwen2.5-0.5B-Instruct-Tenstorrent-Tensix

## Resumen

Xylolabs/Qwen2.5-0.5B-Instruct-Tenstorrent-Tensix es una distribucion cuantizada del modelo Qwen2.5-0.5B-Instruct de Alibaba, empaquetada especificamente para aceleradores Tenstorrent Tensix (Blackhole y Wormhole). El modelo resuelve el problema de ejecutar un LLM de instrucciones de 0,5 mil millones de parametros sobre NPUs de Tenstorrent, usando formatos de bloque en coma flotante (block-floating-point) y tiles Tensix empaquetados con una precision por carpeta. Lo desarrolla Xylolabs, un proyecto comunitario independiente no afiliado a Tenstorrent Inc.

La relevancia de esta ficha radica en que permite desplegar un modelo conversacional pequeno en hardware de bajo consumo (49,6 W medidos en una placa Blackhole p300c con limite de 180 W), con dos variantes de cuantizacion: BFP4 (atencion en `bfloat8_b`, MLP en `bfloat4_b`) y BFP8 (atencion y MLP en `bfloat8_b`). El repo ocupa 1,1 GB e incluye los pesos en formato `safetensors` adaptados a `tt-metal`/`ttnn`.

El modelo base Qwen2.5-0.5B-Instruct es un transformer denso de 0,5B parametros con contexto de 32.768 tokens y licencia Apache 2.0, orientado a generacion de texto e instrucciones en un entorno de recursos muy limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2.5), cuantizado en tiles Tensix |
| Parametros totales | 0,5 mil millones (modelo base Qwen2.5-0.5B-Instruct) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (el base Qwen2.5-0.5B-Instruct soporta 32.768 tokens) |
| Tipos de cuantizacion | BFP4 (`bfloat4_b` en MLP, `bfloat8_b` en atencion), BFP8 (`bfloat8_b` en atencion y MLP); embeddings, norms y head en `bf16` |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `safetensors` empaquetados como tiles Tensix (`bfp4-packed/`, `bfp8-packed/`) |

## Arquitectura y entrenamiento

La arquitectura subyacente es el transformer denso de Qwen2.5-0.5B-Instruct, con atencion multi-cabeza estandar y capas MLP densas. Xylolabs no reentrena el modelo: aplica cuantizacion post-entrenamiento en formato block-floating-point (BFP) y reorganiza los pesos en tiles Tensix para su ejecucion en `tt-metal`/`ttnn`. La cuantizacion BFP4 usa `bfloat8_b` en las capas de atencion y `bfloat4_b` en las MLP, manteniendo embeddings, capas de normalizacion y cabeza de salida en `bf16`; la variante BFP8 usa `bfloat8_b` tanto en atencion como en MLP.

La evaluacion reportada por el autor cubre 8.188 posiciones de WikiText-2 test y Wikipedia en coreano con plantilla de chat. La variante BFP4 obtiene una KL media frente a BF16 de 0,11262 y un Top-1 de 80,83%; la BFP8 obtiene KL media de 0,00270 y Top-1 de 96,97%. En coincidencia greedy-32 frente a transformers, BFP4 acierta 32/32 y BFP8 acierta 31+1/32, con PCC por capa >= 0,999908. No se detalla en la informacion disponible si hubo RLHF, DPO u otras fases de alineamiento en el modelo base.

## Capacidades

- Generacion de texto e instrucciones en un modelo de 0,5B parametros.
- Razonamiento basico y respuesta a preguntas, heredado de Qwen2.5-0.5B-Instruct.
- Generacion de codigo y matematicas basicas (capacidades del modelo base, no verificadas en la informacion proporcionada para esta cuantizacion).
- Ejecucion sobre NPUs Tenstorrent Tensix (Blackhole y Wormhole) mediante `tt-metal`/`ttnn`.
- Decodificacion trazada (plain traced decode) con MTP desactivado segun la configuracion reportada.
- Soporte de chat mediante plantilla de chat (la evaluacion KL usa plantilla de chat).
- No se documentan en la informacion disponible capacidades de vision, audio, tool calling ni modo thinking.

## Casos de uso

- Inferencia en hardware Tenstorrent de bajo consumo: el modelo puede ejecutarse en una placa Blackhole p300c con 49,6 W medidos y 0,223 J/token en BFP4, adecuado para entornos con restricciones termicas o de energia.
- Asistente conversacional embebido: con 0,5B parametros y plantilla de chat, sirve para respuestas cortas de preguntas y respuestas en dispositivos perifericos.
- Clasificacion y extraccion de texto: el modelo puede usarse para tareas de etiquetado o extraccion estructurada en pipelines donde no se requiere razonamiento profundo.
- Prototipado de despliegues en NPU: permite validar integraciones `tt-metal`/`ttnn` y kernels Tensix antes de escalar a modelos mayores.
- Generacion de texto en lote con alta eficiencia energetica: la variante BFP4 alcanza 9.772,15 tok/s en prefill pp512 y 222,43 tok/s sostenidos en decode tg, util para procesamiento masivo de prompts cortos.
- Evaluacion comparativa de cuantizacion BFP4 frente a BFP8: el repo permite medir el compromiso entre fidelidad (KL 0,11262 vs 0,00270) y tamano (0,780 GB vs 0,936 GB empaquetados).
- Educacion e investigacion en cuantizacion block-floating-point: sirve como caso de estudio reproducible de cuantizacion post-entrenamiento sobre aceleradores especificos.

## Benchmarks y rendimiento

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2, p300c con limite de 180 W, batch 1, plain traced decode con MTP desactivado, `tensix-runner` b4c11bd, `tensix-kernels` 02d7470, TT-NN 0.83.0):

| Carpeta | Chips | Prefill pp512 (tok/s) | Decode tg128 (tok/s) | Decode d4096 (tok/s) | Sostenido tg (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 9.772,15 | 178,47 | 151,67 | 222,43 | 49,6 | 0,223 |
| `bfp8-packed/` | 1 | 7.660,67 | 187,72 | 159,98 | 189,00 | 49,4 | 0,265 |

Metricas de fidelidad frente a BF16 (8.188 posiciones, WikiText-2 test y Wikipedia en coreano con plantilla de chat):

| Carpeta | Tamano empaquetado (GB) | KL media a BF16 | Top-1 | Coincidencia greedy-32 | PCC por capa |
|---|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 0,780 | 0,11262 | 80,83% | 32/32 | >= 0,999908 |
| `bfp8-packed/` | 0,936 | 0,00270 | 96,97% | 31+1/32 | >= 0,999908 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/espacio de pesos: 0,780 GB empaquetados para BFP4 y 0,936 GB para BFP8; el repo completo ocupa 1,1 GB.
- Hardware objetivo: NPUs Tenstorrent Tensix, Blackhole y Wormhole. No se indica soporte para GPU NVIDIA, AMD ni CPU en la informacion disponible.
- Configuracion medida: 1 chip Blackhole p300c con limite de placa de 180 W, consumo real de 49,4-49,6 W.
- No cabe en GPU consumer en el sentido habitual: el formato es especifico de tiles Tensix (`tt-metal`/`ttnn`), no GGUF ni safetensors estandar de transformers.
- Despliegue: `tensix-runner` con `tensix-kernels` sobre TT-NN 0.83.0. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: prefill pp512 de 9.772,15 tok/s (BFP4) y 7.660,67 tok/s (BFP8); decode tg128 de 178,47 y 187,72 tok/s; decode d4096 de 151,67 y 159,98 tok/s; sostenido de 222,43 y 189,00 tok/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato/hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen2.5-0.5B-Instruct-Tenstorrent-Tensix (BFP4/BFP8) | 0,5B | No disponible (base 32.768) | Tiles Tensix para Tenstorrent | Apache 2.0 | Hugging Face, 0 descargas, 0 likes |
| Qwen/Qwen2.5-0.5B-Instruct | 0,5B | 32.768 tokens | Safetensors estandar, GPU/CPU | Apache 2.0 | Hugging Face, ampliamente usado |
| Qwen2.5-1.5B-Instruct | 1,5B | 32.768 tokens | Safetensors estandar, GPU/CPU | Apache 2.0 | Hugging Face |
| Llama 3.2 1B Instruct | 1,2B | 128.000 tokens | Safetensors/GGUF, GPU/CPU | Llama 3.2 Community License | Hugging Face |

La ventaja diferencial de esta variante es la ejecucion nativa en NPUs Tenstorrent con consumo medido de 49,6 W y formatos BFP4/BFP8; su desventaja es la ausencia de soporte para ecosistemas GPU/CPU habituales y la falta de benchmarks estandar publicados.

## Limitaciones y advertencias

- Modelo de 0,5B parametros: capacidad de razonamiento, codigo y matematicas limitada en comparacion con modelos de mayor tamano; riesgo elevado de alucinacion en tareas complejas.
- La cuantizacion BFP4 degrada la fidelidad de forma notable (KL media 0,11262 y Top-1 80,83% frente a 0,00270 y 96,97% en BFP8); para tareas sensibles a la precision conviene BFP8.
- Formato especifico de Tenstorrent Tensix: no es directamente ejecutable en GPU NVIDIA/AMD ni en CPU con llama.cpp, Ollama o vLLM.
- No se documentan sesgos conocidos ni composicion del dataset de entrenamiento del modelo base en la informacion disponible.
- Idiomas soportados no disponibles en la ficha; la evaluacion KL incluye coreano y WikiText-2 en ingles, pero no se garantiza cobertura multilingue.
- Licencia Apache 2.0 permite uso comercial, pero el proyecto es comunitario independiente y no esta afiliado ni respaldado por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- Las modificaciones respecto al modelo base se documentan en `NOTICE`, con copyright de Jiyong Youn (hletrd) y Xylolabs Inc.
- El modelo tiene 0 descargas y 0 likes en Hugging Face en el momento de la consulta; no hay evidencia de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-0.5B-Instruct-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
