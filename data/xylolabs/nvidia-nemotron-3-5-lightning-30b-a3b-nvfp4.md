# Xylolabs/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-NVFP4

## Resumen

Xylolabs/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-NVFP4 es una cuantizacion mixta NVFP4 y FP8 del modelo nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16, publicada por Xylolabs en formato safetensors compatible con ModelOpt. El modelo base es un transformer hibrido de tipo nemotron_h que combina 46 capas Mamba-2 con 6 capas de atencion y 23 routers MoE, con 30B parametros totales y 3B activos (de ahi la nomenclatura A3B). La cuantizacion reduce el peso de 65,827 GB en BF16 a 21,546 GB repartidos en 5 shards, lo que facilita el despliegue en GPU con memoria limitada.

La relevancia de esta ficha radica en que demuestra una cuantizacion de precision mixta con perdida de calidad muy contenida: el KL medio frente a la referencia BF16 es de 0,027956, ligeramente por debajo del Q4_K_M de llama.cpp (0,027493 en sentido inverso, es decir, comparable), con un Top-1 del 93,03 %. Todas las proyecciones de expertos MoE enrutados (5.888), las 46 proyecciones de expertos compartidos y el lm_head usan W4A16_NVFP4 (E2M1 FP4 con escalas de grupo de 16 en E4M3), mientras que las 46 capas Mamba-2 in_proj/out_proj usan FP8 con escalas de activacion calibradas. Las 6 capas de atencion, los 23 routers MoE, los embeddings, las normas y los 270 tensores MTP se mantienen bit-exactos respecto a los pesos originales.

El modelo esta pensado para inferencia de texto en GPUs NVIDIA Blackwell o Hopper mediante vLLM con el backend de cuantizacion modelopt. Su licencia es OpenMDW-1.1, heredada del modelo base de NVIDIA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido nemotron_h (46 capas Mamba-2 + 6 capas de atencion, con MoE) |
| Parametros totales | 30B (segun nomenclatura del modelo base) |
| Parametros activos | 3B (MoE, nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (W4A16, E2M1 con escalas E4M3 de grupo 16) + FP8 (W8A8/W8A16) en capas Mamba-2; resto bit-exacto en BF16 |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW-1.1 (license: other) |
| Formato de pesos | safetensors (ModelOpt, 5 shards, 21,546 GB) |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura hibrida nemotron_h que alterna capas Mamba-2 (state space models) con capas de atencion clasica, e incorpora un diseno Mixture-of-Experts con 23 routers y expertos enrutados y compartidos. En concreto, la cuantizacion afecta a 5.888 proyecciones de expertos MoE enrutados, 46 proyecciones de expertos compartidos y el lm_head (todos en W4A16_NVFP4), asi como a 46 capas Mamba-2 in_proj/out_proj (en FP8 con escalas de activacion calibradas). Las 6 capas de atencion, los 23 routers MoE, los embeddings, las normas y 270 tensores MTP (multi-token prediction) permanecen en precision original bit-exacta.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base, ya que la model card de esta cuantizacion no los detalla. La innovacion tecnica destacable de esta publicacion es la propia receta de cuantizacion mixta: combinar NVFP4 para las proyecciones de mayor coste (expertos MoE y lm_head) con FP8 calibrado para las capas Mamba-2, preservando integridad bit-exacta en los componentes sensibles (atencion, routers, normas y MTP).

## Capacidades

- Generacion de texto conversacional (pipeline text-generation, etiqueta conversational).
- Razonamiento y respuesta multi-turno, segun el diseno del modelo base Nemotron.
- Soporte de prediccion multi-token (MTP) mediante 270 tensores preservados en el checkpoint.
- Capacidad de procesamiento de contexto largo derivada de la combinacion de Mamba-2 y atencion (longitud exacta no disponible).
- No se documentan en la informacion disponible capacidades de vision, audio, tool calling ni modo de razonamiento explicito (etiquetas think).

## Casos de uso

- Servicio de generacion de texto en produccion con vLLM: el checkpoint se sirve directamente con `vllm serve ... --quantization modelopt` en GPUs Blackwell o Hopper, lo que permite desplegar un modelo de 30B en un unico acelerador con 21,5 GB de pesos.
- Asistentes conversacionales multi-turno: la naturaleza MoE con 3B parametros activos reduce el coste computacional por token frente a un modelo denso de 30B, adecuado para chat interactivo con baja latencia.
- Procesamiento de documentos largos: la arquitectura hibrida Mamba-2 + atencion esta disenada para manejar secuencias extensas con coste subcuadratico en la mayoria de capas.
- Evaluacion comparativa de recetas de cuantizacion: el checkpoint incluye metricas KL por split (WikiText-2, chat, texto reservado) que permiten reproducir y comparar frente a Q4_K_M de llama.cpp.
- Inferencia en entornos con VRAM restringida: al ocupar 21,5 GB en lugar de 65,8 GB en BF16, cabe en GPUs de 24-48 GB donde el modelo original no cabria.
- Fine-tuning ligero o adaptacion con LoRA sobre el modelo cuantizado: los tensores criticos (atencion, routers, normas) estan bit-exactos, lo que facilita adaptar el modelo sin degradar componentes sensibles.

## Benchmarks y rendimiento

Metricas de fidelidad de la cuantizacion frente a la referencia BF16 en NVIDIA H200 (PyTorch BF16), segun la model card:

| Cuantizacion | Precision | Tamano (GB) | Wiki KL | Chat KL | Held KL | Mean KL | Top-1 | 33+7 |
|---|---|---:|---:|---:|---:|---:|---:|---|
| Xylolabs NVFP4 | W4A16+W8A8 | 21,546 | 0,031067 | 0,023407 | 0,029395 | 0,027956 | 93,03 % | 30/33 + 7/7 |
| Xylolabs NVFP4 | W4A16+W8A16 | 21,546 | 0,027920 | 0,020941 | 0,025566 | 0,024809 | 93,39 % | no disponible |
| Stock llama.cpp Q4_K_M | GGUF | 25,431 | 0,026610 | 0,026080 | 0,029790 | 0,027493 | 93,31 % | 31/33 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible; las metricas anteriores miden divergencia KL respecto al modelo BF16, no calidad absoluta en tareas.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos ocupan 21,546 GB; con overhead de KV cache y activaciones se recomienda al menos 24-32 GB de VRAM para contexto moderado.
- GPU recomendadas: NVIDIA Blackwell (serie B200/GB200) o Hopper (H100/H200) para el backend modelopt de vLLM; la model card indica explicitamente "Serve with vLLM on NVIDIA Blackwell or Hopper GPUs".
- Cabe en GPU consumer: no confirmado en la informacion disponible; el soporte NVFP4 depende de arquitectura Blackwell, por lo que GPUs consumer Ada (RTX 4090) no estan soportadas de forma nativa para este formato.
- Opciones de despliegue: vLLM con `--quantization modelopt`. No se documenta soporte para llama.cpp, Ollama ni TGI con este checkpoint NVFP4.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Tamano | Licencia |
|---|---|---|---|---|---|
| Xylolabs Nemotron-3.5-Lightning-30B-A3B-NVFP4 | 30B totales / 3B activos | no disponible | NVFP4 + FP8 (ModelOpt, safetensors) | 21,546 GB | OpenMDW-1.1 |
| nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16 | 30B totales / 3B activos | no disponible | BF16 (safetensors) | 65,827 GB | OpenMDW-1.1 |
| Nemotron-3.5-Lightning-30B-A3B en GGUF Q4_K_M (llama.cpp) | 30B totales / 3B activos | no disponible | GGUF Q4_K_M | 25,431 GB | OpenMDW-1.1 |

La comparativa se limita a variantes del mismo modelo base, ya que no se dispone de datos de modelos de terceros con arquitectura o tamano equivalentes en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion introduce divergencia respecto al BF16: KL medio de 0,027956 y Top-1 del 93,03 %, por lo que no es equivalente bit a bit al modelo original.
- El formato NVFP4 requiere GPUs NVIDIA Blackwell o Hopper y el backend modelopt de vLLM; no es portable a llama.cpp, Ollama ni GPUs sin soporte FP4.
- No se documentan sesgos conocidos, riesgos de alucinacion ni limitaciones de idioma en la informacion disponible; al ser una cuantizacion, hereda los del modelo base Nemotron.
- La licencia OpenMDW-1.1 impone condiciones de uso comercial que deben revisarse en el archivo LICENSE antes de desplegar en produccion.
- El recuento de parametros (30B/3B) proviene de la nomenclatura del modelo base y no esta verificado en esta ficha; no debe inferirse VRAM a partir de el sin considerar el tamano real del repo (21,6 GB).
- No se documentan capacidades de tool calling, agentes, vision ni modo de razonamiento; no asumirlas en produccion sin validacion.
- El modelo tiene un numero bajo de descargas (75) y 0 likes en el momento de la consulta, lo que sugiere poca validacion comunitaria del checkpoint.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-NVFP4
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16
- Repositorio de herramientas Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados (referenciados en la model card): BENCHMARKS.md y accuracy-by-size.csv en el repo del modelo
- Licencia: LICENSE, NOTICE y MANIFEST en el repo del modelo
