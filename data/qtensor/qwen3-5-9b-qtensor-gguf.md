# Qtensor/Qwen3.5-9B-qtensor-GGUF

## Resumen

Qwen3.5-9B-qtensor-GGUF es una coleccion de builds GGUF cuantizados en post-entrenamiento (PTQ) del modelo multimodal Qwen/Qwen3.5-9B, publicada por el usuario Qtensor. El modelo base, desarrollado por Alibaba Qwen, tiene 8.953.803.264 parametros y una arquitectura hibrida que combina 8 capas de atencion completa con 24 capas Gated DeltaNet (proporcion 3:1), lo que reduce drasticamente el coste de memoria del estado KV en contextos largos.

El valor diferencial de esta publicacion no es el modelo en si, sino el metodo de cuantizacion: Role-Constrained Fisher-MILP con error cuadratico ponderado por activaciones normalizado por tensor (E_norm) y umbrales arquitectonicos por rol. El autor distribuye tres builds (4.44 GiB, 3.73 GiB y 3.58 GiB) junto con un proyector de vision Q8_0 de 595 MiB, pensados para ejecutar un modelo de 9B multimodal en GPUs de 4 y 6 GB de VRAM.

Es relevante ahora porque demuestra que un modelo de casi 9.000 millones de parametros con vision puede servirse en portatiles con GPU de 6 GB manteniendo 8K de contexto y tool calling, algo impracticable con cuantizaciones genericas de 4 bits sin recetas por capa auditables. Cada build incluye su manifiesto `.milp-allocation.txt` con la receta exacta por tensor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido: 8 capas de atencion completa + 24 capas Gated DeltaNet (32 capas totales) |
| Parametros totales | 8.953.803.264 (8,95B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 8K verificado en 6 GB con KV `q8_0`; 16K en 6 GB con vision; no disponible el maximo nativo del modelo base |
| Tipos de cuantizacion | IQ4_XS (4.26 BPW), IQ3_S (3.58 BPW), IQ3_XS (3.43 BPW); proyector de vision Q8_0 y F16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), con proyector mmproj separado |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-9B emplea un diseno hibrido en el que solo 8 de las 32 capas usan atencion completa, con un coste de KV de 32 KiB/token en F16 y aproximadamente 17 KiB/token en `q8_0`. Las otras 24 capas son Gated DeltaNet, un mecanismo de estado recurrente con coste O(1) y un estado fijo de 50,25 MiB. Esta asimetria es la que permite contextos de 8K o 16K en GPUs de 6 GB. Los pesos de embedding (`token_embd.weight`, 371-515 MiB) permanecen sin atar y, con `-ngl 99`, llama.cpp los mantiene en RAM del host (`CPU_Mapped`), liberando VRAM adicional.

La cuantizacion es puramente post-entrenamiento: el autor declara cero entrenamiento por gradiente, cero fine-tuning con KL y cero factorizacion de pesos. El metodo, Role-Constrained Fisher-MILP, asigna precision por tensor resolviendo un problema MILP con un error cuadratico ponderado por activaciones normalizado (`E_norm`) y restricciones de precision minima por rol arquitectonico, adaptadas al layout 3:1 de Gated DeltaNet. Los pesos MTP (multi-token prediction) se excluyen con `--no-mtp`. No hay informacion sobre el dataset de entrenamiento del modelo base, el numero de tokens ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno, con modo thinking activable mediante plantilla Jinja (`enable_thinking`).
- Procesamiento de imagen y texto (pipeline `image-text-to-text`) mediante el proyector `mmproj`, con paridad 5/5 frente a F16 en la comprobacion sintetica de vision y OCR del autor.
- Tool calling y function calling, siempre que se pase `--jinja` a `llama-server` para renderizar correctamente las plantillas.
- Razonamiento multi-paso y uso en agentes, con recomendacion explicita de `presence_penalty=1.5` en modo thinking para evitar bucles de deliberacion en cadenas Gated DeltaNet.
- Capacidades multilingues: no disponible (el campo de idiomas del Hub esta vacio).
- Modo rapido sin thinking mediante `chat_template_kwargs: {"enable_thinking": false}` en llamadas compatibles con OpenAI.
- Servicio multi-slot (`-np > 1`) con `--ctx-checkpoints 4` para acotar los checkpoints de estado recurrente (aproximadamente 50 MiB cada uno).

## Casos de uso

- Asistente local en portatil con GPU de 6 GB: el build `QTensor-6G-IQ4_XS` ocupa 4.44 GiB y alcanza 5.42 GiB de pico con vision y KV `q8_0` a 8K, o 4.50 GiB con `--no-mmproj-offload`, lo que permite un asistente conversacional con imagen en equipos consumer sin GPU dedicada de gama alta.
- Analisis de documentos e imagenes en el borde: con `mmproj-Q8_0` (595 MiB) el modelo realiza OCR y descripcion de imagen en local, sin enviar datos a la nube, adecuado para entornos con requisitos de privacidad.
- Agentes con tool calling en pipelines internos: `llama-server` expone una API compatible con OpenAI en `/v1`, de modo que clientes como Open WebUI, LM Studio o frameworks de agentes pueden invocar funciones con `--jinja` activado.
- Prototipado rapido de aplicaciones multimodales: la disponibilidad de tres tiers (3.43, 3.58 y 4.26 BPW) permite ajustar el compromiso calidad/memoria sin cambiar de modelo, pasando de 78.18% a 82.74% en el conjunto held-out de 614 elementos.
- Inferencia de alta velocidad en entornos de un solo usuario: el build `IQ3_XS` alcanza 193.9 tok/s de decodificacion en una RTX 5080 con `-np 1`, util para generacion interactiva o relleno de codigo en local.
- Despliegue en servidores con multiples slots: con `-np > 1` y `--ctx-checkpoints 4` se pueden atender varias conversaciones concurrentes acotando el estado recurrente de las capas DeltaNet.
- Evaluacion y auditoria de tecnicas de cuantizacion: los manifiestos `.milp-allocation.txt` permiten reproducir y comparar recetas por capa frente a cuantizaciones estandar como `UD-IQ3_XXS` o `IQ3_XXS`.

## Benchmarks y rendimiento

Los datos publicados corresponden a evaluaciones locales del autor en una unica RTX 5080 (16 GB), con `-np 1` y decodificacion greedy serializada, sobre un conjunto held-out combinado de 614 elementos.

| Build | Tamano | BPW | Held-out combinado | Decodificacion (RTX 5080) |
|---|---|---|---|---|
| QTensor-6G-IQ4_XS | 4.44 GiB (4.77 GB) | 4.26 | 82.74% (508/614) | 166.7 tok/s |
| QTensor-4G-Plus-IQ3_S | 3.73 GiB (4.01 GB) | 3.58 | 79.15% (486/614) | 190.0 tok/s |
| QTensor-4G-IQ3_XS | 3.58 GiB (3.84 GB) | 3.43 | 78.18% (480/614) | 193.9 tok/s |

Ablaciones citadas por el autor: el build IQ3_S reduce el KLD de generacion un 24.5% frente a Unsloth `UD-IQ3_XXS` (p = 0.009 frente al `IQ3_XXS` estandar) a igualdad de tamano. El proyector `mmproj-Q8_0` ahorra 280 MiB de VRAM frente a F16 con paridad 5/5 en la comprobacion de vision y OCR. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 3.75 GiB de pico a 4K y 3.87 GiB a 8K para el build IQ3_XS en modo solo texto; 4.50 GiB con vision descargada a CPU (`--no-mmproj-offload`) y 5.42 GiB con vision en GPU para el build IQ4_XS a 8K con KV `q8_0`.
- GPU objetivo: GPUs de 4 GB (solo texto, tier IQ3_XS) y de 6 GB en portatiles (tier IQ4_XS con vision). Verificado en RTX 5080 de 16 GB; no hay datos de rendimiento en A100, H100 ni RTX 4090.
- Cabe en GPU consumer: si, en GPUs de 4 GB y 6 GB con las configuraciones indicadas; el estado recurrente de las 24 capas DeltaNet ocupa 50.25 MiB fijos.
- Opciones de despliegue: `llama.cpp` (build con soporte `qwen35`/`qwen3vl`, verificado en b13171 con CUDA 13.5), `llama-server`, Ollama mediante tags cortos (`:IQ4_XS`, `:IQ3_S`, `:IQ3_XS`) o Modelfile local, y clientes compatibles con OpenAI como LM Studio, Open WebUI, Pi y OpenClaw.
- Throughput: 166.7 tok/s (IQ4_XS), 190.0 tok/s (IQ3_S) y 193.9 tok/s (IQ3_XS) en RTX 5080 con `-np 1`. Latencia de primer token no disponible.
- Flags recomendados: `-ngl 99 -fa on -ctk q8_0 -ctv q8_0 -c 8192 -np 1 --jinja`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-9B QTensor IQ4_XS | 8,95B | 8K verificado en 6 GB | 82.74% held-out (614) | Apache 2.0 | GGUF en HF, Ollama |
| Qwen3.5-9B QTensor IQ3_XS | 8,95B | 8K texto / 16K vision en 6 GB | 78.18% held-out (614) | Apache 2.0 | GGUF en HF, Ollama |
| Unsloth UD-IQ3_XXS (Qwen3.5-9B) | 8,95B | No disponible | KLD de generacion 24.5% peor que QTensor IQ3_S | Apache 2.0 | GGUF en HF |
| IQ3_XXS estandar (Qwen3.5-9B) | 8,95B | No disponible | Peor que QTensor IQ3_S (p = 0.009) | Apache 2.0 | GGUF en HF |

La comparativa se limita a variantes de cuantizacion del mismo modelo base, ya que la informacion disponible no incluye modelos de otros autores con arquitectura o tamano equivalente. No disponible la comparacion con alternativas como Llama, Gemma o Mistral de tamano similar.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; el autor no documenta evaluaciones de sesgo ni de seguridad.
- Riesgo de alucinacion: no cuantificado en la informacion proporcionada; el conjunto held-out de 614 elementos mide calidad de cuantizacion, no veracidad.
- Limitaciones de contexto: el contexto maximo nativo del modelo base no esta documentado; los valores de 8K y 16K son los verificados por el autor en configuraciones concretas de VRAM.
- Idiomas: el campo de idiomas del Hub esta vacio y la model card no detalla cobertura linguistica.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base Qwen/Qwen3.5-9B y de los pesos derivados.
- Dependencia de version: requiere un build de `llama.cpp` con soporte `qwen35`/`qwen3vl`; versiones anteriores no cargaran el modelo.
- Modo thinking: en cadenas Gated DeltaNet puede entrar en bucles de deliberacion con decodificacion greedy; el autor recomienda `presence_penalty=1.5` y temperatura 1.0.
- Multi-slot: con `-np > 1` el estado recurrente por slot crece aproximadamente 50 MiB; sin `--ctx-checkpoints` el consumo de VRAM puede dispararse.
- Pesos MTP excluidos: el modelo no incluye los pesos de multi-token prediction, por lo que no se puede usar decodificacion especulativa MTP nativa.
- Evaluaciones del autor: los benchmarks son locales, con un unico conjunto held-out de 614 elementos y una sola GPU; no equivalen a evaluaciones independientes ni a benchmarks academicos estandar.
- Vision: la paridad 5/5 del proyector Q8_0 se verifico en una comprobacion sintetica de vision y OCR del propio autor, no en un benchmark publico.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Qtensor/Qwen3.5-9B-qtensor-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Manifiesto de asignacion IQ4_XS: ./Qwen3.5-9B-QTensor-6G-IQ4_XS.milp-allocation.txt
- Manifiesto de asignacion IQ3_S: ./Qwen3.5-9B-QTensor-4G-Plus-IQ3_S.milp-allocation.txt
- Manifiesto de asignacion IQ3_XS: ./Qwen3.5-9B-QTensor-4G-IQ3_XS.milp-allocation.txt
