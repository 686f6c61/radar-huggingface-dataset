# primitive-ai/Muse-Glimmer-1.5-30B-mixed-NVFP4A16-FP8

## Resumen

Muse-Glimmer-1.5-30B-mixed-NVFP4A16-FP8 es una version cuantizada en precision mixta del modelo multimodal Muse-Glimmer-1.5-30B de meta-models, publicada por primitive-ai. El checkpoint combina pesos NVFP4 de solo peso (W4A16) en las MLP de texto, FP8 por canal en la atencion de texto, MXFP8 mas NVFP4 en el codificador de vision y embeddings, `lm_head` y normas en BF16. El resultado ocupa 23,21 GB, un 2,57x menos que el BF16 de referencia (59,55 GB), y esta pensado para cargar directamente en vLLM 0.33.0 sin parches.

El modelo base es un transformer multimodal de 30B de parametros con pipeline image-text-to-text, orientado a conversacion, razonamiento y comprension de imagenes. Esta cuantizacion busca un punto intermedio entre los checkpoints de 4 bits (21,27 GB) y FP8 completo (~35 GB), reduciendo la deriva frente a BF16 respecto a NVFP4A16 puro (+21,45 e-3 frente a +22,89 e-3 de NLL) con una velocidad de decodificacion por lotes superior (669,34 tok/s a concurrencia 32).

Su relevancia practica es doble: por un lado, permite servir un modelo de 30B multimodal en una unica GPU Blackwell de 96 GB con margen sobrado; por otro, resuelve un problema de compatibilidad del release oficial NVFP4 de meta-models, cuyos embeddings y `lm_head` empaquetados en 4 bits requieren una PR en borrador de vLLM para cargarse. Esta version mantiene esos componentes en BF16 y elimina tensores obsoletos sin indexar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (texto + vision), tipo `muse_glimmer` |
| Parametros totales | 30B (segun nombre del modelo base; recuento sin verificar) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 16.384 tokens en la configuracion de servicio recomendada (`--max-model-len 16384`) |
| Tipos de cuantizacion | NVFP4A16 (W4A16, grupo 16), FP8 por canal/por token, MXFP8 (bloque 32), BF16 para `embed_tokens`, `lm_head`, normas y adaptador de vision |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (17 shards, 2.514 tensores, 23.209.207.544 bytes) |

Desglose de cuantizacion por componente:

| Componente | Modulos | Formato | Grupo / bloque |
|---|---|---|---|
| MLP de texto (`gate_proj`, `up_proj`, `down_proj`) | 156 | W4A16_NVFP4 | 16 |
| Atencion de texto (`q_proj`, `k_proj`, `v_proj`, `gate_proj`, `o_proj`) | 260 | FP8_PER_CHANNEL_PER_TOKEN | por canal / por token |
| Vision `mlp.fc1` | 50 | W4A16_NVFP4 | 16 |
| Vision `attn.*` y `mlp.fc2` | 250 | MXFP8 | 32 |
| `embed_tokens`, `lm_head`, normas, adaptador/proyeccion de vision | sin cuantizar | BF16 | n/a |

## Arquitectura y entrenamiento

La ficha del autor describe el modelo como un transformer multimodal de la familia `muse_glimmer`, con torre de texto y torre de vision mas un adaptador de proyeccion hacia el espacio de texto. No se detalla el numero de capas, dimensiones ocultas ni mecanismos de atencion (lineal, decodificacion especulativa, etc.). El checkpoint no entrena un modelo nuevo: es una cuantizacion post-entrenamiento generada con ModelOpt, con auditoria estatica de 0 errores y 260 escalas FP8 finitas y positivas.

Los pesos NVFP4 de las MLP de texto reutilizan los pesos QAT NVFP4 del release `meta-models/Muse-Glimmer-1.5-30B-NVFP4`, pero eliminando la cuantizacion de activaciones (de ahi el sufijo A16). La atencion de texto, `embed_tokens` y `lm_head` provienen del modelo base `meta-models/Muse-Glimmer-1.5-30B`. El error relativo medio de los pesos FP8 en los 260 modulos de atencion es del 2,64 % (maximo 2,65 %). No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y conversacion multi-turno en formato instruct.
- Comprension de imagenes (pipeline image-text-to-text); el modo texto solo es posible desactivando imagen y video con `--limit-mm-per-prompt '{"image":0,"video":0}'`.
- Razonamiento con niveles configurables (`reasoning_effort` bajo y alto, segun la metodologia de evaluacion del autor).
- Conocimiento factual evaluado en 60 items sobre 9 benchmarks (PQE-60).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Modo thinking: no disponible explicitamente; la evaluacion menciona `reasoning_effort`, no etiquetas think.

## Casos de uso

- Servicio multimodal en produccion sobre GPU Blackwell: el checkpoint carga en vLLM 0.33.0 sin parches y ocupa 23,21 GB, por lo que se puede desplegar con `--max-num-seqs 32` y 16.384 tokens de contexto en una unica RTX PRO 6000 de 96 GB, dejando espacio para el KV cache.
- Analisis de documentos con imagenes: al soportar image-text-to-text y contexto de 16.384 tokens, es adecuado para extraer informacion de capturas, diagramas o formularios junto con texto largo en una misma peticion.
- Atencion al cliente automatizada: la ventana de 16.384 tokens permite conversaciones multi-turno con historial extenso, y el throughput de 669 tok/s a concurrencia 32 hace viable atender decenas de sesiones simultaneas por GPU.
- Razonamiento asistido con `reasoning_effort=high`: util en tareas de conocimiento y analisis donde se prioriza calidad sobre latencia, con hasta 8.192 tokens de salida segun la configuracion de evaluacion del autor.
- Evaluacion comparativa de cuantizaciones: el checkpoint sirve como referencia reproducible para medir deriva de NLL y acuerdo top-1 frente a BF16 y NVFP4A16 en trazas deterministas con `prompt_logprobs=1`.
- Despliegue en entornos con VRAM limitada: con 23,21 GB de pesos, cabe en GPUs de 32 GB o 48 GB para inferencia de baja concurrencia, aunque las cifras medidas corresponden a una GPU de 96 GB.
- Generacion de codigo y matematicas: no hay datos especificos de benchmarks en la informacion disponible, por lo que el uso debe validarse con evaluaciones propias antes de llevarlo a produccion.

## Benchmarks y rendimiento

Mediciones del autor en una RTX PRO 6000 Blackwell (96 GB) con vLLM 0.33.0, `max_model_len=16384`, `max_num_seqs=32` y modo solo texto:

| Modelo | Tamano | dNLL vs BF16 (e-3) | Top-1 vs BF16 | PQE-60 estricto (macro) | c1 tok/s (TPOT) | c32 tok/s (TPOT) |
|---|---|---|---|---|---|---|
| `meta-models/Muse-Glimmer-1.5-30B` (BF16) | 59,55 GB | 0 (ref, NLL 0,1630) | 100,00 % | 90,0 (91,1) | 23,99 (41,12 ms) | 448,31 (62,50 ms) |
| `primitive-ai/Muse-Glimmer-1.5-30B-NVFP4A16` | 21,27 GB | +22,89 (se 0,86) | 96,58 % | 91,7 (92,5) | 56,58 (17,01 ms) | 659,08 (37,96 ms) |
| `primitive-ai/Muse-Glimmer-1.5-30B-mixed-NVFP4A16-FP8` | 23,21 GB | +21,45 (se 0,89) | 96,33 % | 90,0 (91,1) | 53,20 (18,19 ms) | 669,34 (38,37 ms) |
| `meta-models/Muse-Glimmer-1.5-30B-NVFP4` (W4A4 MLPs, BF16 embed/head)* | 21,27 GB (17,40 GB orig.) | +33,40 (se 1,17) | 95,76 % | 91,7 (92,5) | 45,13 (21,88 ms) | 832,56 (33,97 ms) |

Notas del autor: las diferencias de 1,7 puntos en PQE-60 (1 de 60 items) estan dentro del ruido de una sola ejecucion. La deriva directa frente a Meta W4A4 es de -10,51 e-3 para NVFP4A16 (top-1 97,12 %) y -11,95 e-3 para mixed (top-1 95,98 %). Entre NVFP4A16 y mixed hay +1,44 e-3 (se 0,55 e-3, top-1 97,00 %). No existe checkpoint FP8 oficial en Hugging Face. La fila marcada con asterisco usa los pesos W4A4 de MLP y W4A16 de atencion de Meta con `embed_tokens` y `lm_head` en BF16, porque el release original de 17,40 GB no carga en vLLM 0.33.0.

## Requisitos de hardware

- VRAM estimada para inferencia: 23,21 GB de pesos; con contexto de 16.384 tokens y concurrencia 32 hay que sumar el KV cache, no cuantificado en la informacion disponible.
- GPU recomendadas: RTX PRO 6000 Blackwell (96 GB) es el entorno donde se midieron todas las cifras; el checkpoint esta etiquetado para Blackwell por el uso de NVFP4 y MXFP8.
- Cabe en GPU consumer: no hay confirmacion. Los 23,21 GB de pesos no caben en GPUs de 16 GB y en una de 24 GB quedarian sin margen para el KV cache; no se han publicado mediciones en consumer.
- Opciones de despliegue: vLLM 0.33.0 es el unico soportado explicitamente (`vllm serve primitive-ai/Muse-Glimmer-1.5-30B-mixed-NVFP4A16-FP8 --dtype bfloat16 --max-model-len 16384 --max-num-seqs 32`). No se mencionan llama.cpp, Ollama ni TGI; los formatos NVFP4 y MXFP8 no son compatibles con llama.cpp.
- Latencia y throughput medidos: 53,20 tok/s con TPOT de 18,19 ms a concurrencia 1; 669,34 tok/s con TPOT de 38,37 ms a concurrencia 32, frente a 23,99 y 448,31 tok/s del BF16 (1,49x de mejora a c32 y 2,22x a c1).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano en disco | Licencia | Rendimiento relativo | Disponibilidad |
|---|---|---|---|---|---|---|
| `meta-models/Muse-Glimmer-1.5-30B` (BF16) | 30B | no disponible | 59,55 GB | no disponible en esta ficha | Referencia (NLL 0,1630, PQE-60 90,0) | Hugging Face |
| `meta-models/Muse-Glimmer-1.5-30B-NVFP4` | 30B | no disponible | 17,40 GB (21,27 GB adaptado) | no disponible en esta ficha | dNLL +33,40 e-3, c32 832,56 tok/s | Requiere PR #75696 de vLLM en borrador |
| `primitive-ai/Muse-Glimmer-1.5-30B-NVFP4A16` | 30B | no disponible | 21,27 GB | Apache 2.0 | dNLL +22,89 e-3, c32 659,08 tok/s | Hugging Face |
| `primitive-ai/Muse-Glimmer-1.5-30B-mixed-NVFP4A16-FP8` | 30B | 16.384 en servicio | 23,21 GB | Apache 2.0 | dNLL +21,45 e-3, c32 669,34 tok/s | Hugging Face |

No se dispone de datos de modelos de otros fabricantes con los que comparar directamente.

## Limitaciones y advertencias

- Riesgo de alucinacion: no hay evaluacion de factualidad fuera de PQE-60; la deriva de NLL frente a BF16 (+21,45 e-3) implica perdida de calidad medible, aunque pequena.
- Sesgos conocidos: no disponibles.
- Idiomas: no se informa de los idiomas soportados; no asumir cobertura multilingue sin validar.
- Contexto: las mediciones se hicieron con 16.384 tokens; no se confirma una ventana mayor ni el comportamiento mas alla de ese limite.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo base de meta-models no declara licencia en la informacion disponible, por lo que conviene verificar los terminos del modelo original antes de produccion.
- Compatibilidad: requiere vLLM 0.33.0; no se mencionan otros motores. Los formatos NVFP4 y MXFP8 estan orientados a Blackwell.
- El recuento de parametros de Hugging Face no esta verificado; no inferir VRAM a partir de el.
- El checkpoint tiene 0 descargas y 0 likes, y no hay resultados de benchmarks independientes del autor.
- El modo multimodal requiere cargar el codificador de vision; desactivarlo con `--limit-mm-per-prompt` reduce el consumo, pero las cifras de rendimiento publicadas son de modo solo texto.

## Enlaces

- Hugging Face: https://huggingface.co/primitive-ai/Muse-Glimmer-1.5-30B-mixed-NVFP4A16-FP8
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Release NVFP4 de meta-models: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4
- Variante NVFP4A16 de primitive-ai: https://huggingface.co/primitive-ai/Muse-Glimmer-1.5-30B-NVFP4A16
- Web del autor: https://primitive.com
- PR de vLLM #75696 (en borrador, citada en la model card): no disponible como enlace directo en la informacion proporcionada.
