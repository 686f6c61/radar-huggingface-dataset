# ZoomieProject/Qwen3.5-9B-Zoomie-NVFP4

## Resumen

Qwen3.5-9B-Zoomie-NVFP4 es un paquete de pesos cuantizados del modelo Qwen/Qwen3.5-9B (9 mil millones de parametros, licencia Apache-2.0), publicado por ZoomieProject. No es un modelo nuevo: es una conversion del checkpoint original en BF16 al recetario de cuantizacion NVFP4 definido por el autor, empaquetada en un formato propietario llamado `model.zoomie` que solo puede cargar un binario de servicio Zoomie compilado especificamente para ese paquete. El repositorio ocupa 8,3 GB y el pack en si pesa 7,72 GiB.

La relevancia de esta publicacion es acotada y muy tecnica: sirve como ejemplo de cuantizacion mixta agresiva (FP4 en la mayoria de las capas MLP, FP8 en atencion, proyecciones GDN, embeddings y KV cache, con la torre de vision en BF16) y viene acompanada de un protocolo de verificacion reproducible contra dos referencias servidas con vLLM. Es util para quien quiera evaluar la perdida de fidelidad de NVFP4 frente a BF16 en un transformer hibrido con atencion y capas GDN, no para quien busque un modelo listo para usar con las herramientas habituales.

El modelo base Qwen3.5-9B es multimodal (conserva la torre de vision) y de arquitectura hibrida, aunque la model card no detalla la composicion exacta de capas. El paquete no incluye las capas MTP (multi-token prediction) y esta pensado para GPUs Blackwell (sm120f) y Hopper (sm90a).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con atencion y capas GDN (Gated DeltaNet), torre de vision incluida; detalles completos no disponibles |
| Parametros totales | 9B (heredados del modelo base Qwen3.5-9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (FP4 en pesos y activaciones, escala FP8 por cada 16 valores mas escala global) en MLP salvo las 8 ultimas capas; FP8 por canal en MLP de las 8 ultimas capas, atencion q/k/v/o, GDN in_proj_qkv/in_proj_z/out_proj y lm_head; embeddings FP8 por fila; KV cache FP8 con escalas estaticas por tensor calibradas; BF16 en el resto de lineales y en la torre de vision |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (igual que el modelo base) |
| Formato de pesos | `model.zoomie` (pack propietario de Zoomie, 7,72 GiB, SHA-256 `a85c0b4102399185b923969832de435d784a2df098cac33aba977d44226f63a6`); el repo tambien contiene safetensors y metadatos compressed-tensors |
| GPU soportadas | sm120f (RTX PRO 6000 Blackwell) y sm90a (H100, H200) |
| Memoria GPU estimada | ~11,7 GiB (7,72 GiB del pack + ~4 GiB de contexto CUDA, buffers y KV cache minima) |

## Arquitectura y entrenamiento

El paquete no entrena nada: es una cuantizacion post-entrenamiento del checkpoint Qwen/Qwen3.5-9B en BF16, fijado en el commit `c202236235762e1c871ad0ccb60c8ee5ba337b9a`. La receta (`recipe.toml`, ruta `tools/publish/recipes/qwen3_5/nvfp4`) se aplico con llmcompressor 0.15.0, compressed-tensors 0.20.1, transformers 5.20.2 y accelerate 1.16.0. La arquitectura subyacente combina capas de atencion con capas GDN, e incluye una torre de vision que se conserva intacta en BF16; las capas MTP del modelo original no se empaquetan.

La innovacion tecnica esta en la asignacion diferenciada de precision: las capas MLP mas sensibles (las 8 ultimas del decoder) se mantienen en FP8 en lugar de FP4, al igual que toda la atencion, las proyecciones GDN, el lm_head y los embeddings, mientras que el grueso de las MLP usa FP4 con escalas FP8 cada 16 valores. En sm90a (Hopper), al no haber aritmetica FP4 nativa, las capas NVFP4 se ejecutan con activaciones BF16 y pesos de 4 bits, del mismo modo que vLLM sirve NVFP4 en esa familia. El KV cache se calibra con escalas FP8 estaticas por tensor. El autor no documenta el dataset de calibracion ni el proceso de RLHF/DPO del modelo base en esta model card.

## Capacidades

- Generacion de texto y razonamiento: heredadas del modelo base Qwen3.5-9B, sin cambios funcionales por la cuantizacion.
- Procesamiento de imagenes: la torre de vision se conserva en BF16 y el autor evalua 5 prompts de imagen, por lo que el modelo mantiene capacidad multimodal.
- Salidas estructuradas: la model card reporta 4 de 4 pruebas superadas tanto en sm120f como en sm90a para esquema JSON, tool call obligatoria y gramaticas de guidance.
- Tool calling / function calling: validado mediante las pruebas de salidas estructuradas mencionadas.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.
- Agentes y razonamiento multi-paso: no documentado especificamente para este paquete.

## Casos de uso

- Verificacion de recetas de cuantizacion: el paquete incluye un protocolo de comprobacion reproducible (9 prompts de texto y 5 de imagen, evaluacion teacher-forced sobre la continuacion greedy de la referencia BF16) que permite validar si una receta NVFP4 concreta degrada la distribucion de salida antes de adoptarla en produccion.
- Despliegue en RTX PRO 6000 Blackwell con presupuesto de VRAM ajustado: con ~11,7 GiB de memoria GPU, el pack deja espacio para lotes mayores o contextos mas largos en una GPU de 96 GB, algo que el checkpoint BF16 no permite con la misma holgura.
- Servicio en H100/H200 con pesos de 4 bits: en sm90a el pack ocupa menos memoria que la version BF16 y el autor reporta top-1 del 97,83% (texto) y 97,27% (imagen) frente a la referencia de mismos pesos, lo que lo hace viable para inferencia por lotes en infraestructura Hopper existente.
- Pipelines con salidas estructuradas: las pruebas de esquema JSON, tool call obligatoria y gramaticas superadas al 100% lo respaldan para extraccion de datos, enrutamiento de llamadas a herramientas y generacion de JSON validado en backend.
- Evaluacion comparativa de precision FP4 frente a FP8: el autor publica resultados de GSM8K (1319 items) y MRCR (40 items) para BF16, FP8 y NVFP4, utiles para decidir que esquema usar segun la tolerancia a perdida de exactitud.
- Procesamiento de documentos con imagen: al conservar la torre de vision en BF16, puede emplearse en tareas de comprension de capturas o formularios, con la salvedad de que el binario de servicio debe compilarse para la familia de GPU objetivo.

## Benchmarks y rendimiento

Comprobacion de fidelidad de Zoomie v0.1.0 (commit `bd1f4e7d`, 2026-12-01), frente a la referencia de mismos pesos servida con vLLM 0.32.1rc1.dev438+g49d634bd6:

| Familia | GPU | Prompts | Top-1 mismos pesos | KL media mismos pesos | Top-1 BF16 | KL media BF16 | Resultado |
|---|---|---|---|---|---|---|---|
| sm120f | RTX PRO 6000 Blackwell SE, 188 SMs | texto | 97,53% | 0,0149 | 96,57% | 0,0249 | pass |
| sm120f | RTX PRO 6000 Blackwell SE, 188 SMs | imagen | 97,11% | 0,0153 | 95,62% | 0,0242 | pass |
| sm90a | H100 80GB HBM3, 132 SMs | texto | 97,83% | 0,0118 | 97,40% | 0,0149 | pass |
| sm90a | H100 80GB HBM3, 132 SMs | imagen | 97,27% | 0,0134 | 96,64% | 0,0163 | pass |

Brecha de cuantizacion (vLLM sirviendo este checkpoint frente a vLLM sirviendo el BF16 original): texto, top-1 96,31% y KL media 0,0259; imagen, top-1 95,31% y KL media 0,0247.

Evaluaciones de tarea (commit `16a059ca`, 2026-11-30, RTX PRO 6000 Blackwell SE, sm120f, frente a vLLM sirviendo el BF16 original; cada celda lista un valor por ejecucion):

| Eval | Metrica | Items | vLLM BF16 | Zoomie FP8 | Zoomie NVFP4 |
|---|---|---|---|---|---|
| GSM8K | accuracy | 1319 | 93,25%, 92,95% | 93,48%, 94,24% | 92,57%, 92,12% |
| MRCR | match_ratio | 40 | 85,63%, 85,63% | 85,66% | 85,66% |

El autor advierte que las 40 muestras de MRCR son insuficientes para resolver las diferencias que introduce la cuantizacion.

## Requisitos de hardware

- VRAM estimada: ~11,7 GiB en total (7,72 GiB del pack mas ~4 GiB para contexto CUDA, buffers de trabajo y KV cache minima). Es una estimacion del autor.
- GPUs soportadas: RTX PRO 6000 Blackwell (familia sm120f) y H100/H200 (familia sm90a). Un binario de servicio se compila para una sola familia y no acepta otros packs.
- GPUs consumer: no hay soporte documentado para RTX 4090 ni otras consumer; el binario esta restringido a sm120f y sm90a.
- Opciones de despliegue: exclusivamente el runtime Zoomie (binario construido con `zoomie build` a partir del pack). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI para este paquete; vLLM solo aparece como referencia de comparacion sirviendo el checkpoint original.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-9B-Zoomie-NVFP4 | 9B | no disponible | NVFP4/FP8 mixta, pack propietario | Apache-2.0 | Solo runtime Zoomie en sm120f y sm90a |
| Qwen/Qwen3.5-9B (BF16) | 9B | no disponible | BF16 | Apache-2.0 | vLLM y ecosistema estandar; mayor huella de memoria |
| Qwen3.5-9B en FP8 (referencia del autor) | 9B | no disponible | FP8 por canal, KV cache FP8 | Apache-2.0 | Servido con vLLM; GSM8K 93,48%-94,24% y MRCR 85,66% |

La comparativa se limita a las variantes del mismo modelo base porque la informacion proporcionada no incluye otros modelos de la misma categoria. El FP8 del autor iguala o supera ligeramente al BF16 en GSM8K, mientras que NVFP4 queda entre 0,7 y 1,1 puntos por debajo del BF16 en esa misma prueba.

## Limitaciones y advertencias

- Dependencia total del runtime Zoomie: el pack `model.zoomie` solo lo carga un binario compilado para el, y ese binario se compila para una unica familia de GPU. No hay ruta documentada a vLLM, llama.cpp, Ollama ni TGI.
- Cobertura de hardware muy restringida: solo sm120f (RTX PRO 6000 Blackwell) y sm90a (H100, H200). Sin soporte documentado en GPUs consumer ni en generaciones anteriores.
- Perdida de fidelidad medible: top-1 del 96,31% en texto y 95,31% en imagen frente al BF16 original, con KL media de 0,0259 y 0,0247 respectivamente. Aceptable para muchas tareas, pero no es una replicacion exacta.
- En sm90a no hay aritmetica FP4 nativa: las capas NVFP4 corren con activaciones BF16, por lo que el ahorro es de memoria, no de velocidad de computo.
- Capas MTP no empaquetadas: se pierde cualquier capacidad de decodificacion especulativa asociada a esas capas en el modelo original.
- Embeddings cuantizados a FP8: vLLM no puede ejecutar el embedding cuantizado de este checkpoint, lo que obliga a la referencia a usar pesos BF16 con valores dequantizados y complica la comparacion directa.
- MRCR con solo 40 muestras: el propio autor senala que es insuficiente para detectar diferencias atribuibles a la cuantizacion.
- Sesgos y alucinaciones: no documentados en la informacion proporcionada; se heredan los del modelo base Qwen3.5-9B, no descritos en esta model card.
- Idiomas soportados: no disponibles, lo que impide confirmar cobertura multilingue para produccion.
- Licencia Apache-2.0 permite uso comercial, pero la viabilidad practica queda condicionada por el runtime propietario y las familias de GPU soportadas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ZoomieProject/Qwen3.5-9B-Zoomie-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Model card del modelo base (commit fijado): https://huggingface.co/Qwen/Qwen3.5-9B/blob/c202236235762e1c871ad0ccb60c8ee5ba337b9a/README.md
- Repositorio Zoomie: https://github.com/dillon-blake/Zoomie
- Dataset de verificacion: https://huggingface.co/datasets/ZoomieProject/zoomie-check
- Informe sm120f (texto e imagen): https://huggingface.co/datasets/ZoomieProject/zoomie-check/blob/main/check/reports/Qwen3.5-9B/nvfp4/sm120f/bd1f4e7d98e0a92ed0ead8781bc77c2cc487fba1/report.md
- Informe sm90a (texto e imagen): https://huggingface.co/datasets/ZoomieProject/zoomie-check/blob/main/check/reports/Qwen3.5-9B/nvfp4/sm90a/bd1f4e7d98e0a92ed0ead8781bc77c2cc487fba1/report.md
- Evaluacion FP8: https://huggingface.co/datasets/ZoomieProject/zoomie-check/blob/main/check/evals/Qwen3.5-9B/16a059ca282637ec854aaec9dee43c14c67ba7af/report-fp8.md
- Evaluacion NVFP4: https://huggingface.co/datasets/ZoomieProject/zoomie-check/blob/main/check/evals/Qwen3.5-9B/16a059ca282637ec854aaec9dee43c14c67ba7af/report-nvfp4.md
