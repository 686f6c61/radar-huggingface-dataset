# TensorFold/Qwen4-35B-A3B-TFQ-Micro-2.00bpw

## Resumen

Qwen4-35B-A3B-TFQ-Micro-2.00bpw es una cuantizacion extrema del modelo multimodal Qwen4-35B-A3B de Alibaba Qwen, publicada por TensorFold bajo su formato propietario TFQ (TensorFold Quantization) en su variante TFP6 v6. Se trata de un checkpoint comprimido a 2,00 bits por peso que reduce el footprint del modelo original en BF16 (113,6 GB) hasta unos 11,21 GB de VRAM activa en GPU para los pesos de texto, lo que permite ejecutar un modelo de mezcla de expertos de 24.485 millones de parametros reales en tarjetas graficas de consumo de 12 a 16 GB.

La relevancia de esta ficha reside en que demuestra la viabilidad de servir modelos MoE multimodales con vision y decodificacion especulativa (MTP) en hardware modesto, a cambio de una degradacion medible en fidelidad respecto al modelo base. El autor publica metricas de divergencia KL y Top-1 frente al BF16 de referencia, lo que permite cuantificar el coste de comprimir a 2,00 bpw frente a alternativas como EXLR8 o las propias variantes TFQ de mayor precision (2,50, 3,00, 3,55, 4,05 y 4,60 bpw).

El modelo base Qwen4-35B-A3B emplea 40 capas decodificadoras (30 Gated DeltaNet hibridas con atencion lineal y 10 de atencion GQA completa con indexadores dispersos), 256 expertos enrutados con top-8 mas un experto compartido con compuerta, Hyper-Connections de 4 flujos, una tabla PLE de n-gramas en la capa 1, torre de vision y un drafter MTP nativo. Esta variante TFQ 2.00 esta pensada para entornos con VRAM muy limitada donde prima la disponibilidad sobre la maxima calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido (30 capas Gated DeltaNet + 10 capas GQA con indexadores dispersos), 40 capas, 256 expertos top-8 + 1 experto compartido, Hyper-Connections de 4 flujos, torre de vision y drafter MTP |
| Parametros totales | 24.485.178.003 (segun safetensors); el nombre comercial indica 35B |
| Parametros activos | top-8 de 256 expertos + 1 compartido (numero exacto de parametros activos no disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | TFQ TFP6 v6 (zero-LUT int8 nativo con FLAG_A8_HADAMARD) a 2,00 bpw para MoE; FP8 E4M3 para PLE; Q8_g64 affine para pesos no-MoE; routers, norms y GDN in_proj_a/b en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (formato TFQ TFP6 v6) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B combina atencion hibrida: 30 de sus 40 capas usan Gated DeltaNet (una variante de atencion lineal con estado recurrente) y las 10 restantes emplean atencion GQA completa con indexadores dispersos para eficiencia en contexto largo. La capa MoE contiene 256 expertos enrutados con activacion top-8 mas un experto compartido con compuerta, y el modelo incorpora Hyper-Connections de 4 flujos, una tabla PLE de n-gramas en la capa 1, una torre de vision de 27 capas y un drafter MTP nativo para decodificacion especulativa. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base.

La cuantizacion TFQ 2.00 aplica un esquema de "water-filled SwiGLU-Jacobian MCKP" sobre los expertos MoE (8,31 GB), mantiene el PLE en FP8 oficial de Qwen (20,48 GB, alojado en RAM de host o NVMe sin ocupar VRAM discreta) y usa Q8_g64 affine para los pesos densos, de atencion y de vocabulario (2,89 GB). Los routers, las normalizaciones y las proyecciones GDN in_proj_a/b se mantienen en BF16. El resultado es una reduccion de 79,6 GB frente al BF16, con 11,21 GB de VRAM activa en GPU y 31,69 GB si se suma el PLE en host. El autor reporta 40 de 40 shards verificados con XXH64.

## Capacidades

- Generacion de texto conversacional y multimodal (pipeline image-text-to-text).
- Razonamiento y codigo, segun los tags del modelo base (coding, conversational).
- Procesamiento de imagenes mediante torre de vision de 27 capas.
- Decodificacion especulativa nativa mediante drafter MTP incluido en el repo (1,68 GB).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Modo thinking explicito: no disponible.

## Casos de uso

- Despliegue en estaciones de trabajo con GPU de 12 a 16 GB: el checkpoint cabe en VRAM activa de 11,21 GB, permitiendo servir un MoE multimodal en tarjetas como RTX 4070 Ti, RTX 4080 o equivalentes donde el BF16 (113,6 GB) seria inviable.
- Prototipado rapido de asistentes multimodales: la torre de vision incluida permite construir demos de image-text-to-text sin necesidad de infraestructura de datacenter, a costa de una fidelidad reducida frente al base.
- Investigacion sobre cuantizacion extrema: las metricas KL y Top-1 publicadas frente a BF16 y frente a EXLR8 permiten estudiar el trade-off entre tamano y calidad en modelos MoE hibridos.
- Evaluacion comparativa de formatos de cuantizacion: util para equipos que comparan TFQ frente a EXLR8 u otros esquemas bajo el mismo modelo base y vocabulario de 248.320 tokens.
- Ejecucion en Apple Silicon de 36 GB: el autor indica compatibilidad con Mac de 36 GB cuando se combina VRAM de GPU y PLE en memoria unificada.
- Generacion de codigo asistida en local: los tags coding y conversational del modelo base sugieren uso en asistentes de programacion, aunque la degradacion a 2,00 bpw puede afectar a tareas de razonamiento complejo.
- Fine-tuning o destilacion sobre el modelo cuantizado: no recomendado directamente por el formato TFQ; requeriria partir del base BF16.

## Benchmarks y rendimiento

Metricas de divergencia publicadas por el autor frente al BF16 de referencia (vocabulario 248.320, evaluacion FP64 vs BF16 gold). No son benchmarks de tareas estandar (MMLU, HumanEval, GSM8K), sino medidas de fidelidad de la cuantizacion:

| Metrica | TFQ 2.00 (este modelo) | TFQ 2.50 | TFQ 3.00 | EXLR8 bit250 (2,50 bpw) |
|---|---:|---:|---:|---:|
| VRAM texto GPU | 11,21 GB | 13,22 GB | 15,23 GB | 15,80 GB |
| Texto + PLE | 31,69 GB | 33,70 GB | 35,71 GB | 36,28 GB |
| WT2 64x4K KL | 0,179072 | 0,109758 | 0,067833 | no publicado |
| WT2 64x4K Top-1 | 84,00% | 87,36% | 89,98% | no publicado |
| WT2 16x2K KL | 0,205570 | 0,130206 | 0,082105 | 0,1522 |
| WT2 16x2K Top-1 | 82,80% | 86,54% | 89,15% | 84,74% |
| 40x4K 5-dominios KL | 0,110791 | 0,067948 | 0,042614 | no publicado |
| 40x4K 5-dominios Top-1 | 88,93% | 91,40% | 93,08% | no publicado |

Frente a EXLR8 K2 (13,79 GB), el autor reporta para TFQ 2.00 una KL un 12,9% inferior (0,205570 frente a 0,2359) y un Top-1 un 1,42% superior (82,80% frente a 81,38%) con 2,58 GB menos de VRAM. No se han publicado resultados de benchmarks de tareas estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM activa en GPU para pesos de texto: 11,21 GB (8,31 GB MoE TFP6 v6 + 2,89 GB Q8_g64 denso/atencion/vocab; routers, norms y GDN in_proj_a/b en BF16).
- VRAM total con PLE en host: 31,69 GB (20,48 GB de PLE FP8 en RAM o NVMe, fuera de VRAM discreta).
- Repo completo con MTP y vision: 33,97 GB (1,68 GB drafter MTP + 0,60 GB torre de vision de 27 capas).
- GPU objetivo: 12 a 16 GB (el autor indica encaje en este rango); Mac de 36 GB con memoria unificada.
- GPU recomendadas: RTX 4070 Ti / 4080 / 4090 (16-24 GB), A100 y H100 para despliegues con contexto largo y MTP activo; en 12 GB el margen es ajustado y puede requerir offload.
- Opciones de despliegue: el formato TFQ TFP6 v6 es propietario de TensorFold; requiere el runtime TensorFold/TFQ (repositorios enlazados por el autor). No se menciona compatibilidad con vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: no disponibles. El autor menciona soporte CUDA y Apple Silicon (tags apple-silicon, cuda) y decodificacion especulativa via MTP.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | VRAM texto GPU | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TensorFold/Qwen4-35B-A3B-TFQ-2.00 (este) | 24,49 B reales (35B nominal) | no disponible | 11,21 GB | Apache-2.0 | Hugging Face |
| TensorFold/Qwen4-35B-A3B-TFQ-2.50 | 24,49 B reales | no disponible | 13,22 GB | Apache-2.0 | Hugging Face |
| TensorFold/Qwen4-35B-A3B-TFQ-3.00 | 24,49 B reales | no disponible | 15,23 GB | Apache-2.0 | Hugging Face |
| EXLR8 K2 (2,50 bpw, publicado) | mismo base | no disponible | 13,79 GB | no disponible | benchmark publicado |
| Qwen/Qwen4-35B-A3B (BF16 base) | 35B nominal | no disponible | 113,6 GB | Apache-2.0 | Hugging Face |

La comparativa se limita a variantes del mismo modelo base y al esquema EXLR8 referenciado por el autor; no se dispone de datos de otros modelos de la misma categoria para comparar parametros, contexto o rendimiento de tareas.

## Limitaciones y advertencias

- Degradacion medible de calidad: a 2,00 bpw la KL frente a BF16 es de 0,179 (WT2 64x4K) y el Top-1 del 84,00%, el peor de la familia TFQ; no apto para tareas que requieran alta fidelidad al modelo original.
- Formato propietario: TFQ TFP6 v6 requiere el runtime TensorFold/TFQ; no es compatible con ecosistemas estandar como GGUF, vLLM o llama.cpp, lo que limita la portabilidad.
- PLE en host: 20,48 GB del PLE deben residir en RAM o NVMe, lo que introduce dependencia de ancho de banda de host y puede degradar la latencia frente a un despliegue totalmente en VRAM.
- Licencia Apache-2.0: permite uso comercial, pero el usuario debe verificar las condiciones del modelo base Qwen4-35B-A3B y del runtime TFQ por separado.
- Idiomas soportados no documentados: no se puede garantizar cobertura multilingue concreta sin consultar la model card del base.
- Contexto maximo no documentado: no disponible, lo que impide planificar despliegues de contexto largo con garantias.
- Riesgo de alucinacion: inherente al modelo base y potencialmente amplificado por la cuantizacion extrema; requiere validacion en produccion.
- Sesgos: no documentados en la informacion proporcionada; heredados del dataset de entrenamiento del base.
- El modelo se publica con `inference: false` en la model card, lo que sugiere que el autor no garantiza inferencia directa sin el runtime adecuado.

## Enlaces

- Hugging Face: https://huggingface.co/TensorFold/Qwen4-35B-A3B-TFQ-Micro-2.00bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante TFQ 4.60: https://huggingface.co/TensorFold/Qwen4-35B-A3B-TFQ-4.60
- Variante TFQ 4.05: https://huggingface.co/TensorFold/Qwen4-35B-A3B-TFQ-4.05
- Variante TFQ 3.55: https://huggingface.co/TensorFold/Qwen4-35B-A3B-TFQ-3.55
- Variante TFQ 3.00: https://huggingface.co/TensorFold/Qwen4-35B-A3B-TFQ-3.00
- Variante TFQ 2.50: https://huggingface.co/TensorFold/Qwen4-35B-A3B-TFQ-2.50
- Repositorio TensorFold: https://github.com/ashhart/TensorFold
- Repositorio TFQ: https://github.com/ashhart/TFQ
- Web de Qwen: https://qwenlm.github.io/
- Licencia: https://huggingface.co/TensorFold/Qwen4-35B-A3B-TFQ-Micro-2.00bpw/blob/main/LICENSE
