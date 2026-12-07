# Nicolassuez/Qwen4-35B-A3B-W4A16

## Resumen

Qwen4-35B-A3B-W4A16 es una cuantizacion de solo pesos (weight-only) en 4 bits del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario Nicolassuez. El objetivo es claro y muy concreto: meter un modelo MoE multimodal de gran tamano en una unica GPU Hopper (H100) sirviendolo con SGLang, reduciendo el coste de VRAM sin reentrenar ni destilar nada. La receta es selectiva: los expertos enrutados van en INT4, la tabla de embeddings n-gram va en FP8 tal cual la publica Qwen, y el resto de pesos permanece en BF16.

El modelo base es un transformer MoE con atencion dispersa, capas Gated DeltaNet (SSM hibrido), expertos compartidos, hiper-conexiones y una torre de vision, ademas de una capa MTP (multi-token prediction) para decodificacion especulativa. La nomenclatura "35B-A3B" indica 35 mil millones de parametros con aproximadamente 3 mil millones activos por token, aunque el checkpoint real en safetensors declara 56.823.261.843 parametros totales, un desajuste que conviene tener presente.

La relevancia es practica: demuestra que se puede desplegar un MoE multimodal de esta escala en una sola tarjeta de 80 GB con un throughput medido de 248-268 tokens por segundo en decodificacion de un solo stream, manteniendo una calidad del 70,5 % en una bateria de 444 items de matematicas, logica y MMLU-Pro. Es, por tanto, una ficha orientada a quien necesita inferencia economica y no puede permitirse un cluster multi-GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido con atencion dispersa, capas Gated DeltaNet (SSM), expertos compartidos, hiper-conexiones, torre de vision y capa MTP |
| Parametros totales | 56.823.261.843 (segun safetensors); la nomenclatura del modelo base indica 35B |
| Parametros activos | Aproximadamente 3B (denominacion A3B del modelo base) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | W4A16 (expertos enrutados INT4, grupo 32, simetrico, escalas bf16); tabla n-gram en FP8 E4M3; resto en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors con compressed-tensors `pack-quantized`; compatible con transformers y SGLang |

## Arquitectura y entrenamiento

El modelo base combina atencion dispersa con un indexador (QSA), capas Gated DeltaNet de tipo SSM, expertos compartidos y enrutadores, hiper-conexiones, proyecciones PLE y una torre de vision, lo que lo convierte en un modelo hibrido multimodal image-text-to-text. Incluye ademas una capa MTP pensada para decodificacion especulativa. Esta cuantizacion no altera ninguno de esos componentes: los 3,3 B de parametros correspondientes a Gated DeltaNet, atencion dispersa e indexador, expertos compartidos, enrutadores, hiper-conexiones, proyecciones PLE, torre de vision, embeddings, lm_head y pesos no experto de la capa MTP se mantienen en BF16, igual que hace la release FP8 oficial de Qwen.

El metodo de cuantizacion es data-free round-to-nearest. Para cada grupo de 32 pesos la escala se calcula como `absmax * r / 7`, con `r` buscado sobre 11 ratios entre 1,0 y 0,75, conservando la escala redondeada a bf16 con menor error cuadratico. No se usa calibracion ni fine-tuning. Los expertos fusionados del release BF16 (`experts.gate_up_proj` [256, 1024, 2048]) se reescriben por experto, y el split (filas de gate primero) se valido contra los pesos FP8 por experto de Qwen de la capa 0 con un coseno de 0,9996 en el emparejamiento correcto y aproximadamente 0 en el intercambiado. El RMSE relativo de los expertos INT4 frente a BF16 es de 0,090 de media y 0,126 maximo sobre 31.488 matrices. La tabla n-gram (128 shards, 20,5 B de parametros) se copia byte a byte del release FP8 y se declara con `text_config.ple_embedding_dtype: float8_e4m3fn`.

## Capacidades

- Generacion de texto y razonamiento con modo thinking (la model card menciona modos de pensamiento on/off y un parser de razonamiento `qwen4`).
- Procesamiento multimodal image-text-to-text gracias a la torre de vision conservada en BF16.
- Tool calling y function calling, con parser dedicado `qwen4` en SGLang.
- Razonamiento matematico y logico, evaluado en la bateria de 24 items verificables de matematicas y logica.
- Decodificacion especulativa mediante la capa MTP propia o mediante un modelo draft externo DFlash2.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado explicitamente en la model card, aunque el soporte de tool calling y el modo thinking lo habilitan de forma indirecta.

## Casos de uso

- Despliegue en una sola H100: el caso de uso central de esta build. Con 25,2 GB de pesos en GPU y la tabla n-gram en RAM de host (unos 21 GB en pinned memory), se puede servir el modelo en una unica tarjeta de 80 GB con SGLang y `--ple-offload-embedding`, evitando el coste de un despliegue multi-GPU.
- Asistente multimodal con imagenes: al conservar la torre de vision en BF16, el modelo puede procesar entradas image-text-to-text para tareas de descripcion, extraccion de informacion o respuesta a preguntas sobre documentos e imagenes.
- Generacion de codigo con tool calling: el parser `qwen4` de SGLang permite integrar el modelo en pipelines que invocan funciones externas, ideal para asistentes de desarrollo que consultan APIs o ejecutan herramientas.
- Razonamiento matematico en produccion: el modo thinking y los resultados medidos en items verificables de matematicas y logica lo hacen adecuado para tareas de resolucion de problemas donde se prioriza precision sobre latencia, activando thinking solo cuando sea necesario.
- Atencion al cliente automatizada: con soporte de conversaciones multi-turno y tool calling, se puede usar para gestionar dialogos que requieran consultar sistemas internos, aunque la longitud de contexto no esta documentada y debe validarse antes de produccion.
- Inferencia de alto throughput en servidor: los 248-268 tok/s medidos en un solo stream con DFlash2 y la posibilidad de aumentar el batch (`--max-running-requests`) lo hacen viable para servir a varios usuarios concurrentes en una sola GPU.
- Experimentacion e investigacion: al ser una cuantizacion data-free reproducible en menos de dos minutos sobre 14 workers de CPU y sin GPU, sirve como base para estudiar el impacto de la cuantizacion selectiva en MoE multimodales.

## Benchmarks y rendimiento

Los datos publicados son de rendimiento de inferencia y de calidad agregada, no de benchmarks academicos estandar.

| Metrica | Valor |
|---|---|
| Throughput, DFlash2 block 8, GDN bf16 + triton, thinking off | 268,3 tok/s |
| Throughput, DFlash2 block 8, GDN bf16 + triton, thinking on | 248,0 tok/s |
| Throughput, DFlash2 block 8, GDN float32 + FlashInfer, thinking off / on | 255,5 / 238,7 tok/s |
| Throughput, MTP 3 pasos, GDN float32 + FlashInfer, thinking off / on | 212,6 / 211,2 tok/s |
| Calidad, thinking off, muestreo del generation config | 70,5 % de 444 items (24 de matematicas y logica, 420 de MMLU-Pro) |
| RMSE relativo de expertos INT4 vs BF16 | Media 0,090; maximo 0,126 (31.488 matrices) |
| Memoria en GPU (variante INT4-dense, pools limitados) | 30,4 GiB; esta build aproximadamente 1,9 GiB mas de pesos BF16 |

Mediciones realizadas en una H100 PCIe de 80 GB, build `qwen4` de SGLang, TP1, un solo stream, 20 peticiones greedy de 400 tokens, medianas del 2026-12-04. No se han publicado resultados de benchmarks academicos estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 25,2 GB de pesos en GPU (18,6 GB de expertos INT4 + 6,7 GB de BF16). En la practica, con pools de SGLang limitados, la variante INT4-dense midio 30,4 GiB en la tarjeta.
- RAM de host: unos 21 GB para la tabla n-gram en pinned memory, mas aproximadamente 5 GB de memoria de proceso. Alternativa con `--ple-offload-backend file --ple-offload-dir <nvme>` para mapear la tabla desde almacenamiento.
- GPU recomendadas: H100 (PCIe u SXM) de 80 GB es el objetivo declarado. No se documenta soporte en otras GPU.
- GPU de consumo: no se indica compatibilidad con RTX 4090 ni similares; la model card esta centrada en Hopper y el build de SGLang `qwen4`.
- Opciones de despliegue: SGLang con el build `qwen4` (PR 55182, imagen `lmsysorg/sglang:qwen4`) es la via documentada. La libreria declarada es transformers, pero no se detalla un flujo de inferencia con transformers ni con llama.cpp, Ollama, vLLM o TGI.
- Latencia y throughput: 268,3 tok/s con thinking off y 248,0 tok/s con thinking on usando DFlash2 block 8 con estado GDN en bf16 y kernel de verificacion triton. Con MTP de 3 pasos baja a 212,6/211,2 tok/s. DFlash2 block 6 reduce el paso de draft-and-verify un 4 % con la misma aceptacion.
- Nota tecnica: con estado GDN en bf16 el paso de verificacion requiere `--linear-attn-verify-backend triton`, porque el kernel de verificacion de FlashInfer exige estado float32 (el doble de memoria y medido mas lento).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-W4A16 (esta build) | 56,8 B totales / ~3 B activos | No disponible | W4A16 + FP8 n-gram + BF16 | Apache 2.0 | Hugging Face, SGLang `qwen4` |
| Qwen/Qwen4-35B-A3B (BF16) | 35 B / ~3 B activos | No disponible | BF16 | Apache 2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B-FP8 | 35 B / ~3 B activos | No disponible | FP8 | Apache 2.0 | Hugging Face |
| RadixArk/Qwen4-35B-A3B-Dflash2 | No disponible | No disponible | No disponible (modelo draft) | No disponible | Hugging Face |

La comparativa se limita a las variantes del mismo modelo base, ya que la informacion proporcionada no incluye datos de modelos competidores de otros fabricantes. Frente al BF16, esta build reduce los pesos en GPU a 25,2 GB y mantiene la tabla n-gram fuera de la GPU; frente al FP8, anade la cuantizacion INT4 de expertos con un RMSE relativo controlado del 0,090 de media.

## Limitaciones y advertencias

- Desajuste de parametros: la nomenclatura indica 35B pero el checkpoint declara 56,8 B totales en safetensors; conviene verificar el conteo real antes de dimensionar hardware.
- Dependencia fuerte de SGLang: requiere el build `qwen4` (PR 55182) y flags especificos (`--ple-offload-embedding`, `--qsa-indexer-dtype`, backends de atencion lineal). No hay flujo documentado para vLLM, llama.cpp u Ollama.
- Cuantizacion sin calibracion: el metodo data-free round-to-nearest puede degradar mas que metodos con calibracion en tareas sensibles; la unica medida de calidad publicada es agregada (70,5 % en 444 items) y no cubre benchmarks academicos completos.
- La tabla n-gram no se puede cuantizar con GPTQ al ser un lookup; queda en FP8 y consume 20,5 GB de RAM de host, lo que exige planificar memoria del sistema.
- Longitud de contexto e idiomas soportados no estan documentados en la informacion disponible; no se debe asumir un contexto largo sin validarlo.
- Riesgo de alucinacion y sesgos: no se documentan evaluaciones de sesgo ni de robustez frente a alucinaciones en la model card.
- Licencia Apache 2.0 permite uso comercial, pero al ser una cuantizacion de terceros conviene revisar la licencia del modelo base y la de los pesos FP8 de origen antes de desplegar en produccion.
- Reproducibilidad: la build se genero desde releases publicos fijados (BF16 `849378c8`, FP8 `4d35041f`) con censo en `requant.json`, pero no se publican scripts de evaluacion independientes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nicolassuez/Qwen4-35B-A3B-W4A16
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Release FP8 de referencia: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Modelo draft DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Build de SGLang `qwen4`: imagen `lmsysorg/sglang:qwen4` (PR 55182, sin URL directa en la informacion proporcionada)
- Censo de la build: `requant.json` en el repositorio del modelo
