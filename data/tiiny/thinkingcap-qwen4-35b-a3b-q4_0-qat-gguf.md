# Tiiny/ThinkingCap-Qwen4-35B-A3B-Q4_0-QAT-GGUF

## Resumen

ThinkingCap-Qwen4-35B-A3B-Q4_0-QAT-GGUF es una distribucion en formato GGUF de un modelo Qwen4-35B-A3B (arquitectura MoE de Qwen) a la que se ha aplicado un ajuste de razonamiento conciso de BottleCap AI (ThinkingCap) y una cuantizacion consciente del entrenamiento (QAT) a Q4_0 puro, llevada a cabo por el usuario Tiiny. El modelo combina la eficiencia de tokens del ajuste ThinkingCap con una cuantizacion Q4_0 que conserva casi por completo la precision del modelo en BF16, reduciendo el peso a 39,43 GiB en un unico archivo.

El problema que resuelve es doble: por un lado, la cuantizacion Q4_0 tradicional (PTQ) degrada la precision y provoca un aumento notable de tokens generados en modelos con razonamiento; por otro, los modelos de razonamiento suelen ser verbosos. Este release demuestra que el QAT a Q4_0 puro mantiene la precision de BF16 (deltas de 0,00 pp en GPQA-Diamond y AIME 2024) y elimina entre el 65% y el 92% del exceso de tokens que introduce la cuantizacion posterior al entrenamiento.

Es relevante ahora porque permite ejecutar un modelo MoE de 55.518 millones de parametros totales (35B activos segun el nombre) con vision multimodal en hardware de consumo, con un consumo de VRAM activa de aproximadamente 19 GiB gracias a la carga perezosa de la tabla PLE de 20B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (qwen4_moe) con atencion lineal SSM, atencion completa, expertos enrutados y compartidos, hyper-connections y tabla PLE (per-layer embeddings) de n-gramas |
| Parametros totales | 55.518.065.792 (55,5B) |
| Parametros activos | 35B-A3B segun el nombre del modelo (no se detalla el desglose exacto) |
| Longitud de contexto | No disponible en la informacion proporcionada (el ejemplo de uso emplea `-c 32768`) |
| Tipos de cuantizacion | Q4_0 puro en tensores lineales, atencion, expertos MoE y `lm_head`; Q8_0 en embeddings y tabla PLE; BF16 en hyper-connections e indexadores QSA; F32 en routers MoE, conv1d SSM y layer norms |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo principal de 39,43 GiB, 6,10 BPW; proyector multimodal mmproj Q8_0 de 586 MiB) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con mezcla de atencion lineal (SSM con `ssm_conv1d`, `ssm_a`, `ssm_beta_alpha`, `attn_qkv_gate`, `ssm_out`) y atencion completa (`attn_q/k/v/output`), expertos MoE enrutados y compartidos (`ffn_gate/up/down_exps`, `ffn_gate/up/down_shexp`), hyper-connections (`hc_*`, `output_hc_*`), indexadores QSA y una tabla PLE de n-gramas de 20B parametros (`per_layer_token_embd.weight`). El pipeline es image-text-to-text, con un proyector multimodal separado.

Sobre esta base, BottleCap AI aplica el ajuste ThinkingCap para razonamiento conciso y Tiiny realiza un QAT a Q4_0 puro con `llama.cpp` (opcion `--pure` con overrides alineados con QAT), sin fallback a Q6_K ni Q8_0 en ninguna capa lineal, de atencion, de expertos MoE o en `lm_head`. El resultado son 882 tensores: 371 en Q4_0, 4 en Q8_0, 183 en BF16 y 324 en F32. La tabla PLE de 20B se carga de forma perezosa desde disco (`--lazy-mode auto`), de modo que no consume VRAM activa.

## Capacidades

- Generacion de texto y razonamiento con modo de esfuerzo configurable (`high`, `xhigh`), con etiquetas think para el razonamiento interno.
- Razonamiento matematico avanzado (AIME 2024 y 2025) y cientifico (GPQA-Diamond).
- Conocimiento general y profesional (MMLU-Pro).
- Generacion de codigo (evaluado en tokens de validacion de razonamiento y codigo).
- Vision multimodal (pipeline image-text-to-text) mediante el proyector `mmproj` en Q8_0.
- Conversacion multi-turno (tag `conversational`) con plantilla Jinja (`--jinja`).
- Eficiencia de tokens: el ajuste ThinkingCap reduce la verbosidad del razonamiento.
- No se documenta soporte explicito de tool calling ni de agentes multi-paso en la informacion disponible.

## Casos de uso

- Despliegue local de razonamiento cientifico: el modelo alcanza el 83,46% en GPQA-Diamond con QAT Q4_0, identico a BF16, por lo que es adecuado para asistencia en investigacion en una sola GPU de consumo con 19 GiB de VRAM activa.
- Resolucion de problemas matematicos en produccion: mantiene el 90,83% en AIME 2024 con QAT Q4_0 y reduce un 69% el exceso de tokens frente a PTQ, lo que abarata la inferencia en pipelines de evaluacion automatica.
- Asistente de codigo con contexto largo: el ejemplo de uso emplea 32.768 tokens de contexto; la combinacion de atencion lineal SSM y atencion completa permite manejar repositorios extensos en `llama-server`.
- Analisis de imagenes y documentos: el proyector multimodal Q8_0 (586 MiB) habilita entrada de imagen en un servidor `llama-server` con `--mmproj`, util para extraccion de informacion de capturas o diagramas.
- Servicio de chat multi-turno autohospedado: el tag `conversational` y la plantilla Jinja permiten servir el modelo via `llama-server -hf` directamente desde Hugging Face sin descarga manual.
- Evaluacion comparativa de cuantizaciones: los datos de KL y acuerdo top-1 (91,72% frente a BF16) lo convierten en referencia para validar tecnicas QAT frente a PTQ en modelos MoE.
- Razonamiento con presupuesto de tokens controlado: el modo de esfuerzo (`high`/`xhigh`) permite ajustar el coste de inferencia segun la tarea, con 970 tokens de media en MMLU-Pro en modo `high`.

## Benchmarks y rendimiento

Evaluacion con muestreo identico (`temperature=1.0`, `top_p=0.95`, `top_k=20`, 0-shot) y Q4_0 puro estricto en los 391 tensores lineales/MoE/`lm_head`:

| Benchmark | Esfuerzo / Semillas | BF16 Acc (Tokens) | PTQ Q4_0 Acc (Tokens) | QAT Q4_0 Acc (Tokens) | Delta vs BF16 | Exceso PTQ eliminado |
|---|---|---|---:|---:|---:|---:|---:|
| MMLU-Pro (1.400 Qs) | xhigh (1 semilla) | 84,43% (991) | 82,64% (1.300, +31,2%) | 83,86% (1.034, +4,3%) | -0,57 pp | 86,1% (-266 tok) |
| MMLU-Pro (1.400 Qs) | high (1 semilla) | 83,79% (911) | 82,00% (1.161, +27,5%) | 82,36% (970, +6,5%) | -1,43 pp | 76,2% (-191 tok) |
| GPQA-Diamond (198 Qs) | xhigh (4 semillas, 792) | 83,46% ± 1,33 (4.380) | 84,34% ± 1,43 (6.635, +51,5%) | 83,46% ± 1,45 (5.162, +17,8%) | 0,00 pp | 65,3% (-1.473 tok) |
| AIME 2024 (30 Qs) | xhigh (4 semillas, 120) | 90,83% ± 4,19 (5.953) | 90,83% ± 3,19 (7.172, +20,5%) | 90,83% ± 3,19 (6.331, +6,3%) | 0,00 pp | 69,0% (-841 tok) |
| AIME 2025 (30 Qs) | xhigh (4 semillas, 120) | 89,17% ± 1,67 (8.151) | 84,17% ± 1,67 (10.099, +23,9%) | 82,50% ± 7,88 (8.296, +1,8%) | -6,67 pp | 92,6% (-1.804 tok) |

Alineacion con BF16 en vocabulario completo (248K), medida sobre 15.361 tokens de validacion de razonamiento y codigo:

| Modelo en Q4_0 puro | KL directa (BF16 ‖ Q4_0) | KL inversa (Q4_0 ‖ BF16) | Acuerdo top-1 | PPL (BF16 = 2,2527) |
|---|---:|---:|---:|---:|
| ThinkingCap PTQ Q4_0 | 0,0797 | 0,0836 | 89,23% | 2,3270 (+0,0743) |
| ThinkingCap-Qwen4-35B-A3B-Q4_0-QAT | 0,0518 (-35,0%) | 0,0492 (-41,1%) | 91,72% (+2,49 pp) | 2,2702 (+0,0175) |

## Requisitos de hardware

- VRAM activa estimada: aproximadamente 19 GiB con `llama.cpp` en modo `--lazy-mode auto`, porque la tabla PLE de 20B (`per_layer_token_embd.weight`) se carga de forma perezosa desde disco y no ocupa VRAM.
- Tamano en disco: 39,43 GiB para el GGUF principal mas 586 MiB para el proyector multimodal Q8_0.
- GPU recomendadas: tarjetas con 24 GiB o mas (RTX 4090, RTX 3090, A6000) para carga completa; A100/H100 para mayor throughput y contexto. Con 19 GiB activos cabe en una RTX 4090 de 24 GiB, aunque con margen ajustado para el contexto KV.
- Opciones de despliegue: `llama.cpp` (`llama-server`) con soporte `qwen4_moe`/`qwen4exp` (PR #33626 o posterior). No se documentan otras opciones (vLLM, TGI, Ollama) en la informacion disponible.
- Parametros de inferencia recomendados: `-ngl 999 -c 32768 --jinja --temp 1.0 --top-p 0.95 --top-k 20`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento clave | Licencia | Formato |
|---|---|---|---|---|---|
| ThinkingCap-Qwen4-35B-A3B-Q4_0-QAT-GGUF | 55,5B totales (35B-A3B) | No disponible (ejemplo a 32.768) | MMLU-Pro 83,86%, GPQA-D 83,46%, AIME 2024 90,83% en Q4_0 | Apache 2.0 | GGUF Q4_0 puro |
| ThinkingCap-Qwen4-35B-A3B (BF16) | 55,5B totales (35B-A3B) | No disponible | MMLU-Pro 84,43%, GPQA-D 83,46%, AIME 2024 90,83% en BF16 | Apache 2.0 | BF16 |
| ThinkingCap-Qwen4-35B-A3B PTQ Q4_0 | 55,5B totales (35B-A3B) | No disponible | MMLU-Pro 82,64%, GPQA-D 84,34%, AIME 2024 90,83% en PTQ | Apache 2.0 | GGUF Q4_0 |
| Qwen/Qwen4-35B-A3B (base) | 55,5B totales (35B-A3B) | No disponible | No disponible | Apache 2.0 | No disponible |

La comparativa se limita a las variantes del mismo linaje, ya que no se proporcionan datos de modelos externos comparables.

## Limitaciones y advertencias

- La evaluacion de AIME 2025 muestra una caida de 6,67 pp frente a BF16 (82,50% frente a 89,17%) con alta varianza (± 7,88) sobre solo 30 preguntas y 4 semillas; el resultado debe interpretarse con cautela.
- Los benchmarks se han medido con 0-shot y una sola semilla en MMLU-Pro, lo que reduce la significancia estadistica de esas cifras.
- Riesgo de alucinacion no cuantificado en la informacion proporcionada; como todo modelo de razonamiento, puede generar cadenas de pensamiento plausibles pero incorrectas.
- Idiomas soportados no documentados; no se garantiza un rendimiento multilingue fuera del ingles.
- La longitud de contexto maxima no se especifica; el ejemplo usa 32.768 tokens, pero no confirma el limite del modelo.
- Requiere una version reciente de `llama.cpp` con soporte `qwen4_moe`/`qwen4exp` (PR #33626+); versiones anteriores no cargaran el modelo.
- La carga perezosa de la tabla PLE depende de `--lazy-mode auto`; desactivarla incrementaria el consumo de VRAM en varios gigabytes.
- Licencia Apache 2.0 heredada de Qwen4-35B-A3B y ThinkingCap-Qwen4-35B-A3B; se permite uso comercial, pero conviene revisar las condiciones de los modelos base.
- El proyector multimodal es un archivo separado (`mmproj` Q8_0) que debe cargarse explicitamente con `--mmproj`.

## Enlaces

- Hugging Face: https://huggingface.co/Tiiny/ThinkingCap-Qwen4-35B-A3B-Q4_0-QAT-GGUF
- Modelo QAT BF16: https://huggingface.co/Tiiny/ThinkingCap-Qwen4-35B-A3B-Q4_0-QAT
- Modelo ThinkingCap base: https://huggingface.co/bottlecapai/ThinkingCap-Qwen4-35B-A3B
- Qwen4-35B-A3B Q4_0 QAT GGUF: https://huggingface.co/Tiiny/Qwen4-35B-A3B-Q4_0-QAT-GGUF
- Modelo base Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- PR de soporte qwen4_moe en llama.cpp: https://github.com/ggml-org/llama.cpp/pull/33626
