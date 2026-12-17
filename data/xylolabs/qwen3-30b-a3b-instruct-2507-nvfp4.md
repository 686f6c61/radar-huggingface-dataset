# Xylolabs/Qwen3-30B-A3B-Instruct-2507-NVFP4

## Resumen

Xylolabs/Qwen3-30B-A3B-Instruct-2507-NVFP4 es una cuantizacion weight-only en formato NVFP4 (`W4A16_NVFP4`) del modelo Qwen3-30B-A3B-Instruct-2507, desarrollado por Qwen (Alibaba) y cuantizado por Xylolabs mediante NVIDIA ModelOpt. El modelo base es un transformer MoE con 30.000 millones de parametros totales y 3.000 millones activos por token, disenado para generacion de texto conversacional.

La cuantizacion reduce el peso de 61,067 GB en BF16 a 18,094 GB repartidos en 4 shards, manteniendo en BF16 bit-exacto los embeddings, las normalizaciones, los 48 routers MoE y la `lm_head`. Las 18.624 proyecciones de atencion y de expertos MoE en las 48 capas se cuantizan a E2M1 FP4 con escalas de grupo de 16 en E4M3.

Su relevancia radica en que permite servir un MoE de 30B en GPUs NVIDIA Hopper y Blackwell con vLLM y cuantizacion ModelOpt, con una perdida de calidad medida inferior a la de una cuantizacion GGUF Q4_K_M de tamano similar (KL medio 0,018872 frente a 0,023670).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen3_moe) |
| Parametros totales | 30B (segun nombre del modelo base; recuento sin verificar) |
| Parametros activos | 3B (segun nombre del modelo base; recuento sin verificar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 weight-only (`W4A16_NVFP4`), E2M1 FP4 con escalas E4M3 de grupo 16; embeddings, normas, routers y `lm_head` en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato NVIDIA ModelOpt, 4 shards, 18,094 GB) |

## Arquitectura y entrenamiento

El modelo base Qwen3-30B-A3B-Instruct-2507 es un transformer de mezcla de expertos (MoE) con 48 capas, 30.000 millones de parametros totales y 3.000 millones activos por token. La cuantizacion de Xylolabs actua sobre las 18.624 proyecciones de atencion y de expertos MoE de las 48 capas, convirtiendolas a E2M1 FP4 con escalas E4M3 de grupo 16. Los embeddings, las normalizaciones, los 48 routers MoE y la cabeza de salida `lm_head` se conservan en BF16 sin perdida.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base. La cuantizacion se realizo con NVIDIA ModelOpt y se evaluo frente a una referencia BF16 en PyTorch sobre una GPU NVIDIA H200.

## Capacidades

- Generacion de texto conversacional en formato instruct.
- Razonamiento y resolucion de tareas multi-paso (capacidad heredada del modelo base; no se detalla en la informacion disponible).
- Soporte de cuantizacion NVFP4 nativa para inferencia en GPUs NVIDIA Hopper y Blackwell mediante vLLM con `--quantization modelopt`.
- Compatibilidad con la libreria `transformers` y con endpoints compatibles (`endpoints_compatible`).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling, function calling, vision o audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Servicio de chat conversacional en produccion: el modelo puede desplegarse con `vllm serve Xylolabs/Qwen3-30B-A3B-Instruct-2507-NVFP4 --quantization modelopt` en GPUs Hopper o Blackwell, ocupando 18,094 GB de pesos frente a los 61,067 GB en BF16, lo que reduce el numero de GPUs necesarias.
- Inferencia de bajo coste en clústeres con H200 o B200: al ser un MoE con 3B de parametros activos, el coste por token es menor que el de un modelo denso de 30B, y la cuantizacion NVFP4 reduce ademas el ancho de banda de memoria requerido.
- Evaluacion comparativa de tecnicas de cuantizacion: el repositorio publica metricas KL por split (WikiText-2, chat y texto held-out) y un fichero `accuracy-by-size.csv`, util para comparar NVFP4 frente a GGUF Q4_K_M en tareas de investigacion.
- Despliegue en pipelines de generacion de texto con requisitos de licencia permisiva: la licencia Apache 2.0 permite uso comercial sin restricciones adicionales mas alla de las del modelo base.
- Sustitucion de checkpoints BF16 en infraestructuras existentes de vLLM: al mantener routers, normas y `lm_head` en BF16 bit-exacto, la integracion con el stack de vLLM es directa mediante el flag de cuantizacion ModelOpt.
- Prototipado de asistentes conversacionales en entornos con VRAM limitada: los 18,094 GB de pesos permiten ajustar el modelo en configuraciones de GPU unica de gama alta Hopper o Blackwell, aunque no en GPUs de consumo.

## Benchmarks y rendimiento

Metricas de fidelidad frente a la referencia BF16 en PyTorch sobre NVIDIA H200, publicadas en la model card:

| Cuantizacion | Precision | Tamano (GB) | Wiki KL | Chat KL | Held KL | Mean KL | Top-1 | 33-item |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 | W4A16 | 18,094 | 0,018934 | 0,019676 | 0,018006 | 0,018872 | 94,54 % | 32/33 |
| Stock llama.cpp Q4_K_M | GGUF | 18,557 | 0,023820 | 0,024920 | 0,022270 | 0,023670 | 93,87 % | 32/33 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor remite a `BENCHMARKS.md` y `accuracy-by-size.csv` del repositorio para cifras completas y comparaciones externas.

## Requisitos de hardware

- VRAM estimada para inferencia: 18,094 GB solo de pesos; el total depende de la longitud de contexto y del tamano de lote, no disponible en la informacion proporcionada.
- GPUs recomendadas: NVIDIA Hopper (H100, H200) y Blackwell (B200), segun la model card, que indica servir con vLLM en estas arquitecturas.
- GPU de consumo: no se indica compatibilidad con GPUs de consumo; NVFP4 requiere soporte de hardware Hopper o Blackwell.
- Opciones de despliegue: vLLM con `--quantization modelopt` (recomendado por el autor); compatible con `transformers` y con endpoints compatibles. No se menciona soporte en llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (Mean KL vs BF16) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-30B-A3B-Instruct-2507-NVFP4 | 30B totales / 3B activos | no disponible | 0,018872 | Apache 2.0 | Hugging Face, 87 descargas |
| GGUF Q4_K_M de Qwen3-30B-A3B-Instruct-2507 (stock llama.cpp) | 30B totales / 3B activos | no disponible | 0,023670 | Apache 2.0 | Hugging Face (via llama.cpp) |
| Qwen/Qwen3-30B-A3B-Instruct-2507 (BF16) | 30B totales / 3B activos | no disponible | referencia (0) | Apache 2.0 | Hugging Face |

La comparativa se limita a las variantes del mismo modelo base presentes en la informacion proporcionada; no se dispone de datos de modelos de otros autores para comparar.

## Limitaciones y advertencias

- La cuantizacion introduce perdida de calidad medible: el KL medio frente a BF16 es 0,018872, con un Top-1 del 94,54 % y 32 de 33 items correctos en la evaluacion de 33 items.
- El modelo solo es compatible con GPUs NVIDIA Hopper y Blackwell; no se indica soporte para GPUs de consumo ni para aceleradores de otros fabricantes.
- El despliegue recomendado es vLLM con `--quantization modelopt`; no se documenta soporte en llama.cpp, Ollama, TGI ni otros motores.
- Los idiomas soportados no estan documentados en la informacion disponible.
- La longitud de contexto no esta documentada en la informacion disponible.
- El recuento de parametros (30B totales / 3B activos) proviene del nombre del modelo base y no ha sido verificado.
- Riesgo de alucinacion y sesgos: no documentados en la informacion proporcionada.
- Restricciones de licencia: Apache 2.0, permisiva para uso comercial, con las obligaciones de atribucion y aviso correspondientes; el modelo deriva de Qwen/Qwen3-30B-A3B-Instruct-2507 bajo la misma licencia.
- El repositorio tiene 87 descargas y 0 likes en el momento de la consulta, lo que indica un uso limitado y poca validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-30B-A3B-Instruct-2507-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3-30B-A3B-Instruct-2507
- Repositorio del autor (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- Ficheros de benchmarks referenciados en la model card: `BENCHMARKS.md` y `accuracy-by-size.csv` (en el repositorio de Hugging Face)
