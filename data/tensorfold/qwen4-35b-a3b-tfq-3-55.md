# TensorFold/Qwen4-35B-A3B-TFQ-3.55

## Resumen

Qwen4-35B-A3B-TFQ-3.55 es un checkpoint cuantizado del modelo Qwen4-35B-A3B desarrollado por Qwen, publicado por TensorFold mediante su técnica propietaria TFQ (TensorFold Quantization) en su variante TFP6 v6. Se trata de una cuantización de 3,55 bits por peso que reduce el peso original en BF16 (113,6 GB) hasta un footprint de 40,2 GB en repositorio, manteniendo un uso activo de VRAM de texto de 17,45 GB en GPU. El objetivo es hacer viable la inferencia de un modelo MoE de gran tamaño en GPUs de consumo de 24 GB con contexto largo y decodificación especulativa activa.

El modelo base es un transformer híbrido MoE con 40 capas decodificadoras, de las cuales 30 son Gated DeltaNet y 10 son atención GQA completa con indexadores dispersos. Dispone de 256 expertos enrutados con top-8 más un experto compartido con compuerta, cuatro flujos de Hyper-Connections, una tabla PLE de n-gramas en la capa 1, torre de visión y un drafter MTP nativo. La cuantización preserva la tabla PLE en FP8 oficial de Qwen y aplica Q8_g64 affine a los pesos no-MoE, mientras que los routers, normas y las proyecciones GDN in_proj_a/b permanecen en BF16.

La relevancia actual del checkpoint radica en su relación calidad-espacio: según los datos del autor, obtiene un KL de 0,054813 y un Top-1 del 90,99 % en la evaluación WT2 16×2K, superando a EXLR8 K3 (KL 0,0887, Top-1 88,61 %) con 0,36 GB menos de VRAM. Está publicado bajo licencia Apache-2.0 y soporta tanto CUDA como Apple Silicon.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE (30 capas Gated DeltaNet + 10 capas GQA completa con indexadores dispersos), 4-stream Hyper-Connections, torre de visión, drafter MTP nativo |
| Parametros totales | 24.485.178.003 (según safetensors); el nombre comercial indica 35B-A3B |
| Parametros activos | A3B (aproximadamente 3 mil millones activos por token, según nomenclatura del modelo base) |
| Longitud de contexto | No disponible en la información proporcionada (se menciona soporte de contexto largo en GPU de 24 GB) |
| Tipos de cuantizacion | TFQ TFP6 v6 (3,55 bpw en MoE), FP8 E4M3 para PLE, Q8_g64 affine para no-MoE, BF16 para routers, normas y GDN in_proj_a/b |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (40 shards, verificados con XXH64) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura híbrida que combina capas de atención lineal del tipo Gated DeltaNet (30 de las 40 capas) con capas de atención GQA completa dotadas de indexadores dispersos (10 capas). El componente MoE consta de 256 expertos enrutados con activación top-8 más un experto compartido con compuerta. Incorpora además cuatro flujos de Hyper-Connections, una tabla PLE (n-gram) en la capa 1, una torre de visión de 27 capas y un drafter MTP nativo para decodificación especulativa. El checkpoint TFQ conserva íntegramente esta topología, limitándose a cuantizar los pesos.

La cuantización TFQ 3.55 aplica un esquema SwiGLU-Jacobian MCKP con relleno de agua a 3,55 bits por peso sobre los expertos MoE (14,55 GB), mantiene la tabla PLE en el FP8 E4M3 oficial de Qwen con escala 0x3BA8 (20,48 GB, alojada en RAM de host o NVMe), y usa Q8_g64 affine para los pesos densos, de atención y vocabulario (2,89 GB). Los routers, las normas y las proyecciones GDN in_proj_a/b se mantienen en BF16. El formato TFP6 v6 es zero-LUT, puro ALU, con int8 con signo nativo y flag FLAG_A8_HADAMARD. No se dispone de información sobre el dataset de entrenamiento del modelo base ni sobre procesos de RLHF/DPO en la documentación proporcionada.

## Capacidades

- Generación de texto conversacional y razonamiento multi-turno.
- Generación de código (etiqueta "coding" en el modelo).
- Procesamiento de imagen y texto (pipeline image-text-to-text, torre de visión de 27 capas incluida).
- Decodificación especulativa mediante drafter MTP nativo, que acelera la generación.
- Soporte de contexto largo (el autor indica que cabe en GPU de 24 GB con contexto largo y MTP).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente, aunque el modelo base está etiquetado como conversacional y de código.

## Casos de uso

- Despliegue local en GPU de consumo: el checkpoint cabe en una RTX 3090 o RTX 4090 de 24 GB con contexto largo y MTP activo, lo que permite ejecutar un MoE de gran tamaño en hardware de gama alta de consumo sin recurrir a servidores multi-GPU.
- Asistentes de código en estación de trabajo: gracias a la etiqueta "coding" y al soporte de contexto largo, puede integrarse en entornos de desarrollo locales para autocompletado, refactorización y explicación de código sin enviar datos a la nube.
- Procesamiento de documentos con imagen: al incluir torre de visión y pipeline image-text-to-text, puede emplearse para extracción de información de capturas, diagramas o documentos escaneados combinados con texto.
- Inferencia en Apple Silicon: el autor indica compatibilidad con Mac de 48 GB, lo que habilita ejecución local en equipos de sobremesa y portátiles de gama alta con memoria unificada.
- Servicio de chat con contexto largo: la ventana extendida y el bajo uso de VRAM (17,45 GB) permiten servir conversaciones multi-turno con historial amplio en una sola GPU de 24 GB.
- Investigación en cuantización: sirve como referencia práctica para estudiar el equilibrio entre bpw, KL y Top-1 en modelos MoE, dado que el autor publica métricas comparativas frente a EXLR8.
- Prototipado de agentes con decodificación especulativa: el drafter MTP nativo reduce la latencia de generación, adecuado para bucles de razonamiento donde la velocidad de token es crítica.

## Benchmarks y rendimiento

Los datos publicados por el autor miden la divergencia KL y el Top-1 frente al modelo base en BF16, no benchmarks de tarea estándar (MMLU, HumanEval, GSM8K). No se han publicado resultados de benchmarks de tarea en la información disponible.

| Checkpoint | VRAM texto GPU | Texto + PLE | WT2 64×4K KL (Top-1) | WT2 16×2K KL (Top-1) | 40×4K 5-dominios KL (Top-1) |
|---|---:|---:|---|---|---|
| TFQ 4.60 | 21,68 GB | 42,16 GB | 0,028773 (93,18 %) | 0,037067 (92,43 %) | 0,018488 (95,26 %) |
| TFQ 4.05 | 19,46 GB | 39,94 GB | 0,035108 (92,53 %) | 0,043808 (91,76 %) | 0,022252 (94,78 %) |
| **TFQ 3.55** | **17,45 GB** | **37,93 GB** | **0,045190 (91,70 %)** | **0,054813 (90,99 %)** | **0,028201 (94,29 %)** |
| TFQ 3.00 | 15,23 GB | 35,71 GB | 0,067833 (89,98 %) | 0,082105 (89,15 %) | 0,042614 (93,08 %) |
| TFQ 2.50 | 13,22 GB | 33,70 GB | 0,109758 (87,36 %) | 0,130206 (86,54 %) | 0,067948 (91,40 %) |
| TFQ 2.00 | 11,21 GB | 31,69 GB | 0,179072 (84,00 %) | 0,205570 (82,80 %) | 0,110791 (88,93 %) |

Comparación directa frente a EXLR8 en el mismo vocabulario (248.320) y referencia FP64 vs BF16:

| Checkpoint | VRAM texto GPU | WT2 64×4K KL (Top-1 / Top-5) | WT2 16×2K KL (Top-1) |
|---|---:|---|---|
| TFQ 4.05 | 19,46 GB | 0,035108 (92,53 % / 99,835 %) | 0,043808 (91,76 %) |
| **TFQ 3.55** | **17,45 GB** | **0,045190 (91,70 % / 99,736 %)** | **0,054813 (90,99 %)** |
| EXLR8 K3 (3,00 bpw) | 17,81 GB | — | 0,0887 (88,61 %) |
| TFQ 3.00 | 15,23 GB | 0,067833 (89,98 % / 99,517 %) | 0,082105 (89,15 %) |
| EXLR8 bit250 (2,50 bpw) | 15,80 GB | — | 0,1522 (84,74 %) |

## Requisitos de hardware

- VRAM activa de texto en GPU: 17,45 GB (14,55 GB MoE TFP6 v6 + 2,89 GB Q8_g64 denso/atención/vocabulario).
- Texto + PLE en host: 37,93 GB (20,48 GB de PLE FP8 en RAM de host o NVMe, sin ocupar VRAM discreta).
- Repositorio completo (incluye MTP y visión): 40,21 GB (1,68 GB drafter MTP + 0,60 GB torre de visión de 27 capas).
- GPU recomendadas: RTX 3090, RTX 4090 (24 GB) para contexto largo con MTP; también compatible con GPUs de 32 GB o superiores.
- Apple Silicon: Mac de 48 GB según el autor.
- Cabe en GPU de consumo de 24 GB; no cabe en GPUs de 12–16 GB con contexto largo (para esas, el autor remite a las variantes TFQ 3.00, 2.50 y 2.00).
- Opciones de despliegue: no especificadas en la información proporcionada; el formato safetensors y la mención de CUDA y Apple Silicon sugieren integración con runtimes compatibles, pero no se detallan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (WT2 16×2K KL / Top-1) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-TFQ-3.55 | 24,49 B totales (A3B activos) | No disponible | 0,054813 / 90,99 % | Apache-2.0 | Hugging Face (117 descargas) |
| Qwen4-35B-A3B-TFQ-4.05 | 24,49 B totales (A3B activos) | No disponible | 0,043808 / 91,76 % | Apache-2.0 | Hugging Face |
| EXLR8 K3 (3,00 bpw) | No disponible | No disponible | 0,0887 / 88,61 % | No disponible | Referencia publicada por el autor |
| Qwen4-35B-A3B BF16 (base) | 35 B (A3B activos) | No disponible | Referencia (gold) | Apache-2.0 | Hugging Face |

La comparativa se limita a las variantes del mismo modelo y a EXLR8, que son los datos publicados por el autor. No se dispone de información sobre otros modelos comparables de la misma categoría.

## Limitaciones y advertencias

- La cuantización a 3,55 bpw introduce degradación medible: KL de 0,054813 y Top-1 del 90,99 % frente al modelo base, lo que implica aproximadamente un 9 % de divergencia top-1 respecto a BF16.
- El uso de PLE en host RAM o NVMe añade latencia de acceso a memoria frente a mantener todo en VRAM; el footprint total de texto y PLE es de 37,93 GB.
- Los routers, normas y proyecciones GDN in_proj_a/b permanecen en BF16, por lo que no toda la carga se beneficia de la compresión.
- Riesgo de alucinación inherente al modelo base, no cuantificado en la información disponible.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Idiomas soportados: no disponibles; no se puede garantizar cobertura multilingüe.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen4-35B-A3B y de la técnica TFQ.
- El autor no documenta benchmarks de tarea estándar, solo métricas de divergencia KL y Top-1; el rendimiento en tareas reales (código, matemáticas, visión) no está validado en la información disponible.
- El checkpoint tiene 117 descargas y 0 likes, lo que indica adopción muy temprana y poca validación comunitaria.
- El campo `inference: false` en la model card sugiere que el autor no garantiza inferencia directa sin el runtime TFQ adecuado.

## Enlaces

- Hugging Face del checkpoint: https://huggingface.co/TensorFold/Qwen4-35B-A3B-TFQ-3.55
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante TFQ 4.60: https://huggingface.co/TensorFold/Qwen4-35B-A3B-TFQ-4.60
- Variante TFQ 4.05: https://huggingface.co/TensorFold/Qwen4-35B-A3B-TFQ-4.05
- Variante TFQ 3.00: https://huggingface.co/TensorFold/Qwen4-35B-A3B-TFQ-3.00
- Variante TFQ 2.50: https://huggingface.co/TensorFold/Qwen4-35B-A3B-TFQ-2.50
- Variante TFQ 2.00: https://huggingface.co/TensorFold/Qwen4-35B-A3B-TFQ-2.00
- Repositorio TensorFold: https://github.com/ashhart/TensorFold
- Repositorio TFQ: https://github.com/ashhart/TFQ
- Sitio de Qwen: https://qwenlm.github.io/
- Licencia: https://huggingface.co/TensorFold/Qwen4-35B-A3B-TFQ-3.55/blob/main/LICENSE
