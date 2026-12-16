# Xylolabs/Qwen3.5-27B-NVFP4

## Resumen

Xylolabs/Qwen3.5-27B-NVFP4 es una cuantizacion en NVFP4 (FP4 E2M1 con grupos de 16 y esquema W4A16) del modelo multimodal Qwen/Qwen3.5-27B, publicada por Xylolabs. El checkpoint resultante ocupa 20,559 GB repartidos en 5 shards y se distribuye en formato safetensors compatible con `transformers`, con pipeline `image-text-to-text`.

La cuantizacion se aplico con OBS/GPTQ sobre las 64 capas del decodificador de texto, dejando en BF16/FP32 los embeddings, `lm_head`, las normas de atencion lineal, `A_log`, el modulo de vision (`model.visual.*`) y los pesos MTP nativos. El objetivo es reducir el peso del modelo para inferencia en GPUs con soporte de FP4 (familia Hopper/Blackwell) manteniendo una divergencia baja frente al BF16 original.

Es relevante porque permite desplegar un modelo de 27B con capacidades de vision y texto en un unico nodo de GPU con requisitos de memoria muy inferiores a los del BF16, con una licencia Apache-2.0 heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (decodificador de texto de 64 capas + modulo de vision `model.visual`, con atencion lineal y MTP nativo) |
| Parametros totales | No disponible (el recuento de parametros del repo no esta verificado) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | NVFP4 (ModelOpt, group-16 FP4 E2M1, W4A16); embeddings, `lm_head`, normas de atencion lineal, `A_log`, vision y MTP en BF16/FP32 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (5 shards, 20,559 GB) |

## Arquitectura y entrenamiento

El modelo base es Qwen/Qwen3.5-27B (revision `81a287ca484a5e71148f5beb7f367bb5286d70f9`), un transformer multimodal con decodificador de texto de 64 capas, atencion lineal, un codificador de vision y pesos MTP (multi-token prediction) nativos. Esta ficha corresponde a una cuantizacion del checkpoint, no a un entrenamiento nuevo: no se ha realizado ajuste fino ni RLHF/DPO adicional.

La cuantizacion NVFP4 se aplico con OBS/GPTQ (ModelOpt) sobre todas las capas del decodificador de texto, usando grupos de 16 elementos en formato FP4 E2M1 con activaciones en 16 bits (W4A16). Las capas mas sensibles —embeddings, `lm_head`, normas de atencion lineal, `A_log`, el modulo de vision y los pesos MTP— se mantienen en BF16/FP32 para preservar la precision. El resultado son 5 shards que suman 20,559 GB.

## Capacidades

- Generacion de texto e inferencia conversacional (pipeline `image-text-to-text`).
- Procesamiento de imagenes y texto combinados (entrada image-text-to-text).
- Razonamiento y respuesta a instrucciones heredados del modelo base Qwen3.5-27B.
- Pesos MTP nativos conservados en BF16/FP32, lo que permite tecnicas de decodificacion especulativa basadas en MTP.
- Compatibilidad con `transformers` (libreria declarada) y con endpoints compatibles segun los tags del repo.
- Capacidades de tool calling, agentes, multilingues o thinking mode: no disponibles en la informacion proporcionada.

## Casos de uso

- Inferencia multimodal en un unico nodo de GPU: al ocupar 20,559 GB en NVFP4, el modelo cabe en GPUs con soporte FP4 y permite servir tareas de imagen+texto sin replicar el checkpoint BF16 completo.
- Asistente conversacional con imagenes: el pipeline `image-text-to-text` permite construir chats que reciben capturas, diagramas o documentos escaneados y devuelven respuestas en texto.
- Analisis de documentos y capturas en back-office: extraccion de informacion de facturas, formularios o pantallazos usando el modulo de vision en BF16 y el decodificador cuantizado.
- Generacion de codigo asistida por contexto visual: el modelo puede recibir capturas de errores o diagramas de arquitectura y producir codigo o explicaciones tecnicas.
- Decodificacion especulativa con MTP: los pesos MTP conservados en BF16/FP32 permiten acelerar la generacion en despliegues que soporten multi-token prediction.
- Evaluacion de cuantizaciones en pipelines de investigacion: el repo incluye `BENCHMARKS.md` y `accuracy-by-size.csv`, utiles para comparar NVFP4 frente a BF16 y frente a `Q4_K_M` de llama.cpp en tareas de divergencia KL y top-1.
- Despliegue en entornos con restricciones de memoria: la reduccion a ~20,6 GB facilita servir el modelo en GPUs de 24-48 GB con soporte FP4, donde el BF16 no cabria.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card, medidos en NVIDIA H200 con PyTorch y `transformers 5.27.0` en modo W4A16 frente a BF16:

| Metrica | WikiText-2 | Chat | Held-out |
|---|---:|---:|---:|
| KL divergence | 0,019129 | 0,013103 | 0,022427 |
| Top-1 agreement | 94,94% | 95,97% | 94,67% |

- Answer check completo `33 + 7` frente a BF16: 39/40.
- Comparativa con el baseline `Q4_K_M` de llama.cpp: 1,04x (segun el autor).
- Tamano del checkpoint NVFP4: 20,559 GB.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 20,6 GB solo para pesos en NVFP4; hay que sumar cache KV, activaciones y overhead del runtime (no cuantificado en la informacion disponible).
- GPUs recomendadas: NVIDIA H200 (utilizada por el autor para medir la precision); en general, GPUs con soporte nativo de FP4 (familia Hopper/Blackwell).
- GPU de consumo: no disponible; el soporte de NVFP4 en GPUs consumer no esta confirmado en la informacion proporcionada.
- Opciones de despliegue: `transformers` (libreria declarada), endpoints compatibles segun tags; no se mencionan vLLM, llama.cpp, Ollama ni TGI para este checkpoint.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-27B-NVFP4 | No disponible (base 27B) | No disponible | NVFP4 W4A16, 20,559 GB | Apache-2.0 | Cuantizacion de Qwen3.5-27B con vision y MTP en BF16 |
| Qwen/Qwen3.5-27B (BF16) | No disponible (base 27B) | No disponible | BF16 | Apache-2.0 | Modelo base sin cuantizar; mayor huella de memoria |
| Baseline `Q4_K_M` de llama.cpp | No disponible | No disponible | Q4_K_M | No disponible | Referencia citada por el autor (1,04x frente a NVFP4) |

No se dispone de datos suficientes para comparar con otras alternativas de la misma categoria (mismo tamano o misma tarea multimodal) en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion NVFP4 introduce divergencia frente a BF16 (KL de hasta 0,0224 en held-out y top-1 de 94,67% en el peor conjunto medido); no es equivalente al modelo original.
- El answer check frente a BF16 es 39/40, por lo que existe al menos un caso de discrepancia documentado.
- Los pesos de vision, embeddings, `lm_head`, normas de atencion lineal, `A_log` y MTP permanecen en BF16/FP32, por lo que el ahorro de memoria es parcial.
- El soporte de NVFP4 depende del hardware y del runtime; en GPUs sin FP4 nativo el rendimiento puede degradarse o no ser compatible.
- No hay informacion sobre idiomas soportados, sesgos conocidos ni riesgo de alucinacion especifico de esta cuantizacion.
- La licencia Apache-2.0 se hereda del modelo base; no se anaden restricciones adicionales conocidas, pero conviene revisar `LICENSE` y `NOTICE` del repo.
- El recuento de parametros del repo no esta verificado; no debe inferirse el tamano de pesos ni la VRAM a partir de el.
- No se han publicado benchmarks estandar (MMLU, HumanEval, GSM8K) para este checkpoint.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-27B-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-27B
- Repositorio del autor (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks del autor: https://huggingface.co/Xylolabs/Qwen3.5-27B-NVFP4/blob/main/BENCHMARKS.md
- Datos de precision por tamano: https://huggingface.co/Xylolabs/Qwen3.5-27B-NVFP4/blob/main/accuracy-by-size.csv
- Grafica KL medio: https://huggingface.co/Xylolabs/Qwen3.5-27B-NVFP4/resolve/main/accuracy-mean-kl-dark.png
- Grafica top-1: https://huggingface.co/Xylolabs/Qwen3.5-27B-NVFP4/resolve/main/accuracy-top1-dark.png
