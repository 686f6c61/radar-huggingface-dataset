# Shockem/Signal-3.8-27B-NVFP4

## Resumen

Signal-3.8-27B-NVFP4 es una cuantizacion NVFP4 (W4A16) del modelo agentionai/Signal-3.8-27B, un fine-tune "de directness" obtenido por auto-destilacion de Qwen/Qwen3.8-27B en el que solo difiere el tensor `lm_head.weight` del checkpoint original. El modelo base produce aproximadamente un 57 % menos de tokens de respuesta y un 52 % menos de tokens de razonamiento con calidad equivalente, lo que reduce de forma directa el coste y la latencia de inferencia en cargas agenticas. La cuantizacion la publica Shockem usando NVIDIA TensorRT Model Optimizer 0.45.0 y esta pensada para GPUs NVIDIA Blackwell (RTX 50-series, DGX Spark, B100/B200).

La relevancia de esta variante es doble: por un lado reduce el peso del repositorio a 24,0 GB (frente al checkpoint BF16 de origen), y por otro mantiene el comportamiento "terse" del fine-tune, de modo que el ahorro de tokens se suma al ahorro de memoria y al acelerado de decodificacion NVFP4 en Blackwell. El checkpoint conserva la cabeza MTP de Qwen3.8 para decodificacion especulativa y anade una cabeza draft opcional con vocabulario truncado que eleva la aceptacion del draft en torno a un 20 %.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only de la familia Qwen3.8 (etiqueta `qwen3_5`), con cabeza MTP para decodificacion especulativa y torre de vision heredada del modelo base |
| Parametros totales | No disponible de forma verificada; el identificador del modelo indica 27B |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | 65 536 tokens en el ejemplo de despliegue vLLM; el autor reporta pruebas con 200k de contexto y KV en FP8 |
| Tipos de cuantizacion | NVFP4 W4A16 (pesos NVFP4 con escalas por bloque, activaciones BF16); embeddings, torre de vision y capas MTP en BF16; opcionalmente el stack draft MTP en FP8 e4m3 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`model_mtp.safetensors` para la cabeza MTP; `mtp.draft_lm_head` en BF16 con mapeo en `mtp_draft_vocab_ids.pt`) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del checkpoint agentionai/Signal-3.8-27B, que a su vez es un self-distill de Qwen/Qwen3.8-27B orientado a "directness": el autor del fine-tune reporta que solo cambia `lm_head.weight` respecto al modelo original y que el resultado son respuestas mas cortas (alrededor de un 57 % menos de tokens de respuesta y un 52 % menos de tokens de razonamiento) con calidad equivalente. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO.

La cuantizacion se realizo con NVIDIA TensorRT Model Optimizer 0.45.0 en esquema NVFP4 W4A16: pesos NVFP4 con escalas por bloque y activaciones en BF16, afectando a unos 400 tensores lineales, mientras que embeddings, torre de vision y capas MTP se mantienen en BF16. La similitud coseno de los pesos desquantizados frente al origen BF16 es de 0,9955. El checkpoint incluye la cabeza MTP de Qwen3.8 y una cabeza draft opcional con vocabulario truncado a 40 960 ids en BF16, que segun el autor eleva la aceptacion del draft en torno a un 20 % a igual calidad; su uso requiere un parche de vLLM para `qwen3_5_mtp` de syv-ai.

## Capacidades

- Generacion de texto y razonamiento con modo "thinking" activado por defecto (se desactiva con `"chat_template_kwargs": {"enable_thinking": false}`).
- Capacidades de vision heredadas del modelo base, con opcion `--language-model-only` para servir solo texto.
- Codigo y tareas estructuradas: el autor reporta suites de instrucciones, razonamiento, salida estructurada, coding y compactacion.
- Decodificacion especulativa mediante cabeza MTP y cabeza draft con vocabulario truncado.
- Razonamiento multi-paso y uso en arneses agenticos (el autor lo evalua en un harness agentico propio).
- Soporte multilingue: no disponible.
- Tool calling / function calling: no se documenta de forma explicita en la informacion disponible.

## Casos de uso

- Agentes autonomos con muchas llamadas: el ahorro de aproximadamente un 57 % en tokens de respuesta y un 52 % en tokens de razonamiento reduce el coste por tarea y el tiempo total de solucion; el autor reporta tiempos de pared cercanos a la mitad que con Qwen3.8-27B stock.
- Despliegue en GPUs Blackwell de consumo: el esquema NVFP4 W4A16 permite servir el modelo en tarjetas RTX 50-series; el autor lo ejecuta con vLLM en 2x RTX 5060 Ti de 16 GB con TP=2, contexto de 200k y KV en FP8.
- Generacion de codigo en pipelines de CI/CD: las suites de coding del harness reportan 139/140 pruebas superadas en el nivel hard (9 de 10 ejecuciones al 94,8 %), lo que lo hace apto para tareas de generacion y correccion de codigo con verificacion automatica.
- Compactacion de contexto en agentes: la suite de compactacion del harness evalua el modelo para resumir y comprimir historiales largos, aprovechando la ventana de contexto extendida.
- Asistentes con salida estructurada: la suite "structured" del arnes agentico del autor sugiere uso en extraccion de datos y generacion de JSON/formatos estrictos.
- Razonamiento con presupuesto de tokens ajustado: al emitir menos tokens de pensamiento con calidad equivalente, encaja en escenarios con limites estrictos de latencia o coste por consulta.
- Procesamiento multimodal texto-imagen: la torre de vision se mantiene en BF16, por lo que puede usarse para tareas de comprension de imagen junto con texto.

## Benchmarks y rendimiento

Resultados publicados por el autor en su arnes agentico propio (10 ejecuciones por suite, vLLM v0.28, TP=2 en 2x RTX 5060 Ti 16 GB, contexto 200k, KV en FP8, MTP 3):

| Suite | Puntuacion media (10 ejecuciones) | Rango | Pruebas superadas |
|---|---|---|---|
| easy | 94,5 % | 94,5-94,5 % | 40/40 |
| medium | 94,1 % | 94,1-94,1 % | 90/90 |
| hard | 93,6 % | 83,2-94,8 % | 139/140* |

\* 9 de 10 ejecuciones hard obtuvieron 94,8 %; la unica ejecucion con 83,2 % fallo un test de codegen LRU conocido por ser inestable (error de sintaxis) que pasa al repetirse.

Rendimiento de decodificacion medido en 2x RTX 5060 Ti (vLLM 0.28.0, TP=2, contexto 200k, KV FP8, MTP 3, batch 1):

| Stack draft | Tokens/s de pared | Aceptacion | VRAM/GPU |
|---|---|---|---|
| BF16 stock | 59,4 | 0,333 | ~15 408 MiB |
| FP8 (layer + fc + head) | 63,3 (+6,6 %) | 0,328 | ~15 180 MiB |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Repositorio de pesos: 24,0 GB en safetensors (NVFP4 W4A16).
- VRAM estimada para inferencia: alrededor de 15,4 GB por GPU en configuracion TP=2 con 2x RTX 5060 Ti 16 GB, contexto 200k y KV en FP8 (dato medido por el autor); con la variante FP8 del stack draft baja a unos 15,2 GB por GPU.
- GPU recomendadas: NVIDIA Blackwell (RTX 50-series, DGX Spark, B100/B200) por el soporte nativo de NVFP4; el autor lo ejecuta en 2x RTX 5060 Ti 16 GB.
- Cabe en GPU de consumo: si, en tarjetas Blackwell de 16 GB o mas, tipicamente en configuracion tensor-parallel de 2 GPUs.
- Opciones de despliegue: vLLM con `--quantization modelopt --dtype bfloat16 --reasoning-parser qwen3 --max-model-len 65536 --trust-remote-code`. No se documenta soporte para llama.cpp, Ollama ni TGI en la informacion disponible.
- Throughput: aproximadamente 59,4 tokens/s con stack draft BF16 y 63,3 tokens/s con stack draft FP8 en el entorno medido (2x RTX 5060 Ti, batch 1, MTP 3).
- Nota de compatibilidad: el uso de la cabeza draft truncada requiere un parche de vLLM (`qwen3_5_mtp` de syv-ai) y el checkpoint FP8 del stack draft requiere el archivo de modelo parcheado; vLLM stock lo cargaria mal en silencio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Shockem/Signal-3.8-27B-NVFP4 | 27B (segun identificador, no verificado) | 65 536 en config de ejemplo; 200k probado | NVFP4 W4A16 | Apache-2.0 | Hugging Face |
| agentionai/Signal-3.8-27B | 27B | No disponible | BF16 (checkpoint de origen) | No disponible | Hugging Face |
| Qwen/Qwen3.8-27B | 27B | No disponible | BF16 | No disponible | Hugging Face |

El modelo cuantizado destaca frente a su base BF16 por un tamano de pesos aproximadamente 4 veces menor y decodificacion acelerada en Blackwell, manteniendo el comportamiento terse del fine-tune Signal. Frente a Qwen3.8-27B stock, segun el autor, reduce los tokens de respuesta y razonamiento en torno a un 57 % y un 52 % respectivamente, con tiempos de solucion cercanos a la mitad. No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Muestreo obligatorio: el autor recomienda temperature 0.6, top_p 0.95, top_k 20 y min_p 0.05; usar greedy (temperature 0) puede provocar bucles de generacion, y el `generation_config.json` original con temperature 1.0 degeneraba en prompts abiertos.
- Incompatibilidad vLLM: vLLM v0.28 rechaza `min_p` cuando la decodificacion especulativa (MTP) esta activada; hay que quitar `min_p` o servir sin MTP.
- Requiere GPU Blackwell para aprovechar NVFP4; en otras arquitecturas el rendimiento y la compatibilidad no estan documentados.
- La cabeza draft truncada y el stack draft FP8 requieren parches de vLLM fuera del repositorio oficial; sin ellos, vLLM stock puede cargar mal el checkpoint FP8 en silencio.
- La cuantizacion introduce una perdida de fidelidad frente al origen BF16 (similitud coseno de pesos desquantizados 0,9955); el impacto real en tareas fuera de las suites evaluadas no esta documentado.
- No hay informacion sobre idiomas soportados, sesgos conocidos ni evaluaciones de alucinacion.
- La licencia Apache-2.0 se aplica a este repositorio, pero la licencia del modelo base agentionai/Signal-3.8-27B y de Qwen3.8-27B no esta indicada en la informacion disponible; conviene verificar antes de uso comercial.
- El alcance del recuento de parametros no esta verificado; no debe inferirse el tamano de los pesos ni la VRAM a partir del identificador "27B".

## Enlaces

- Hugging Face: https://huggingface.co/Shockem/Signal-3.8-27B-NVFP4
- Modelo base: https://huggingface.co/agentionai/Signal-3.8-27B
- Modelo base original de Qwen: https://huggingface.co/Qwen/Qwen3.8-27B
- NVIDIA TensorRT Model Optimizer: https://github.com/NVIDIA/Model-Optimizer
- Parche qwen3_5_mtp de syv-ai: https://github.com/syv-ai
- Gist del stack draft FP8 MTP: https://gist.github.com/jaderinoo/0d1c0487073cef9d30ef4fd03499fa54
- Perfil del autor en Hugging Face: https://huggingface.co/Shockem
