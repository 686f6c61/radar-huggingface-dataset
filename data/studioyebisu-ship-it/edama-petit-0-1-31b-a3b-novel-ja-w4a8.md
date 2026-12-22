# StudioYebisu-ship-it/edama-petit-0.1-31b-a3b-novel-ja-w4a8

## Resumen

`edama-petit-0.1-31b-a3b-novel-ja-w4a8` es una version cuantizada en formato W4A8 (pesos INT4 por grupos de 64 en los expertos enrutados, activaciones de 8 bits) del modelo japones especializado en novela `edama-petit-0.1-31b-a3b-novel-ja`, publicado por StudioYebisu-ship-it. El modelo base deriva de `third-intelligence/edama-petit-0.1-31b-a3b` y esta afinado con un adaptador LoRA propio para escritura creativa en japones.

La relevancia principal es practica: el autor publica una receta de inferencia que cabe en el limite duro de 15,0 GiB de VRAM de una GPU T4 gratuita de Google Colab, combinando 12 de las 23 capas MoE en GPU con 11 capas fijadas en CPU, y con doble backend (FP8 E4M3 escalado en Ada/Hopper/Blackwell `sm_89+`, y fallback INT8 dinamico por token en T4 `sm_75` y CPU). El repositorio incluye ademas el adaptador LoRA independiente (`r=64, alpha=128`, 93 modulos), un kit de inferencia y entrenamiento (`edama_ft`) y un notebook de Colab autocontenido.

Arquitectura hibrida Mamba/MoE etiquetada como `nemotron_h`, con 31B parametros totales y 3B activos (A3B), orientada a generacion de texto en japones e ingles con modo de razonamiento opcional mediante etiquetas think.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida Mamba + MoE (`nemotron_h`), transformer/Mamba con expertos enrutados |
| Parametros totales | 31B (31b-a3b segun nomenclatura del modelo) |
| Parametros activos | 3B (aproximado, segun nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W4A8: INT4 con grupos de 64 en expertos enrutados (up_packed/down_packed + escalas BF16); activaciones FP8 E4M3 escalado (`sm_89+`) o INT8 dinamico simetrico por token (T4/CPU); capas no experto en BF16 |
| Idiomas soportados | Japones (ja), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (4 shards, formato `edama_w4a8_g64_v1`, 447 claves, 17,978 GiB / 19.304.241.536 bytes) |

## Arquitectura y entrenamiento

El modelo es un hibrido Mamba/MoE (etiqueta `nemotron_h`), con 23 capas MoE segun los tests de memoria del autor. Los tensores de expertos enrutados (46 tensores, 29.374.808.064 pesos) se cuantizan a INT4 con signo y grupos de 64, con escalas en BF16 y una busqueda en rejilla de clipping ponderada por imatrix (aplicada a 46/46 tensores, con `mean_rel_l2_error = 0.1027` y `mean_rel_weighted_l2_error = 0.0714`). Las capas no expertas (atencion, SSM, experto compartido, embeddings y salida) permanecen en BF16 y ocupan 3,46 GiB residentes en GPU.

El ajuste al dominio de novela japonesa se realiza mediante un adaptador LoRA independiente (`r=64, alpha=128`, 93 modulos) incluido en `adapters/edama-novel-ja-lora/`, junto con un fichero `training_metrics.json`. No se dispone de datos sobre el numero de tokens de entrenamiento del modelo base, la composicion del dataset ni sobre si hubo RLHF o DPO. En los tests del autor se verifica entrenamiento adicional con LoRA de 2 pasos sobre el modelo cuantizado, con perdida decreciente de 2,2845 a 2,1270 en modo INT8 dinamico.

## Capacidades

- Generacion de texto en japones con estilo literario, orientada a novela y escritura creativa (descripciones de escena, psicologia de personajes, dialogos).
- Modo de razonamiento opcional (`enable_thinking=True`), con planificacion estructural previa al texto mediante etiquetas think.
- Generacion de texto en ingles (idioma declarado en la model card, sin evaluacion detallada publicada).
- Soporte de conversacion multi-turno mediante `chat_template.jinja` y turnos de sistema/usuario.
- Ajuste fino adicional mediante LoRA sobre el modelo cuantizado (kit `train_lora`).
- Inferencia con presupuesto de VRAM configurable (`vram_budget_gib`, `headroom_gib`) y offload parcial de capas MoE a CPU.
- Doble backend de computo: ruta FP8 E4M3 con Tensor Cores (`torch._scaled_mm`, `sm_89+`) y ruta INT8 dinamica por token compatible con T4 (`sm_75`) y CPU.
- Tool calling / function calling: no disponible.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Escritura asistida de novela japonesa en local: el modelo genera aperturas, escenas y dialogos con `temperature=0.7` y hasta 360 tokens nuevos en una T4 de Colab, gracias al presupuesto de 15 GiB y al offload de 11 capas MoE a CPU.
- Planificacion estructural de capitulos con modo think: activando `enable_thinking=True`, el modelo produce primero un esquema y despues el texto, con un tiempo medido de 248,4 s para composicion y cuerpo en T4.
- Prototipado gratuito en Google Colab: el notebook incluido permite cargar el modelo con `load_w4a8_edama_model` sin superar el limite de 15 GiB de las instancias gratuitas.
- Adaptacion de estilo por autor mediante LoRA: el kit `train_lora` permite entrenar adaptadores sobre el modelo cuantizado en 2 pasos de prueba, util para ajustar voz narrativa o genero con pocos datos.
- Generacion de relatos cortos en lote: la ruta INT8 dinamica en T4 ejecuta una generacion corta en 48,5 s con el adaptador LoRA activo, adecuado para pipelines de generacion por lotes.
- Despliegue en GPU de datacenter con FP8: en GPUs `sm_89+` (Ada, Hopper, Blackwell) la ruta FP8 escalada reduce el tiempo por generacion normal a 32,9 s, apto para servicios de generacion literaria interactiva.
- Integracion en pipelines de transformers: al usar `AutoTokenizer` y un cargador propio (`edama_ft.w4a8_moe`), el modelo se puede envolver en un servicio HTTP de generacion de texto en japones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los unicos datos de rendimiento son mediciones del autor en T4 con limite duro de 15,0 GiB:

| Modo de prueba | Backend | Capas MoE GPU/CPU | VRAM pico / reservada | Perdida LoRA 2 pasos | Tiempo |
|---|---|---|---|---|---|
| Escritura directa + think | `fp8_e4m3fn_scaled_mm` (`sm_89+`) | 12/23 GPU, 11 CPU fijada | 11,413 / 11,467 GiB | no aplica | 32,9 s (directa), 248,4 s (think) |
| Escritura directa + LoRA (`r=16`) | `dynamic_int8_per_token` (T4) | 12/23 GPU, 11 CPU fijada | 11,494 / 11,678 GiB | 2,2845 a 2,1270 | 48,5 s (relato corto) |

## Requisitos de hardware

- VRAM estimada: el peso cuantizado ocupa 17,978 GiB en disco; en ejecucion con offload parcial se midio un pico de 11,413 a 11,494 GiB y una reserva de 11,467 a 11,678 GiB en T4 con tope de 15,0 GiB.
- Capas no expertas en BF16: 3,46 GiB residentes en GPU.
- GPU recomendadas: Ada, Hopper o Blackwell (`sm_89+`) para la ruta FP8 E4M3 con Tensor Cores; T4 (`sm_75`) o CPU para la ruta INT8 dinamica por token.
- Cabe en GPU de consumo: no hay datos publicados sobre RTX 4090 u otras consumer; el requisito medido es de ~11,5 GiB de VRAM mas el offload de 11 capas MoE a CPU, por lo que encaja en GPUs de 12-16 GiB con RAM de sistema suficiente.
- Opciones de despliegue: transformers con el kit `edama_ft` (`load_w4a8_edama_model`, `infer`), Google Colab (notebook incluido), y una variante GGUF `Q8_0` en el repositorio hermano `edama-petit-0.1-31b-a3b-novel-ja-gguf` para llama.cpp/Ollama. No se menciona soporte de vLLM ni TGI.
- Latencia y throughput: 32,9 s para escritura directa y 248,4 s para modo think con FP8 en T4; 48,5 s para relato corto con INT8 y LoRA. No se publican tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| `edama-petit-0.1-31b-a3b-novel-ja-w4a8` (este) | 31B totales, ~3B activos | no disponible | Safetensors W4A8 (INT4/FP8/INT8) | Apache-2.0 | Especializado en novela japonesa, con kit y LoRA |
| `StudioYebisu-ship-it/edama-petit-0.1-31b-a3b-novel-ja` | 31B totales, ~3B activos | no disponible | Safetensors BF16 + LoRA | Apache-2.0 | Version completa sin cuantizar del mismo modelo |
| `StudioYebisu-ship-it/edama-petit-0.1-31b-a3b-novel-ja-gguf` | 31B totales, ~3B activos | no disponible | GGUF `Q8_0` | Apache-2.0 | Misma especializacion para llama.cpp/Ollama |
| `third-intelligence/edama-petit-0.1-31b-a3b` | 31B totales, ~3B activos | no disponible | no disponible | no disponible | Modelo base generalista sin ajuste de novela |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos; al ser un modelo afinado en novela japonesa, su comportamiento fuera de ese dominio no esta evaluado.
- Riesgo de alucinacion: no hay evaluaciones publicadas de factualidad; el modo think genera un esquema previo que puede contener afirmaciones no verificadas.
- Limitaciones de contexto e idioma: la longitud de contexto no esta documentada; el soporte multilingue se limita a japones e ingles, sin datos de calidad en ingles.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el modelo base `third-intelligence/edama-petit-0.1-31b-a3b` no tiene licencia declarada en la informacion disponible, por lo que conviene verificarla antes de produccion.
- Requiere codigo propio: la carga no usa `trust_remote_code` sino el kit `edama_ft` instalado con `pip install -e ./edama-novel-w4a8/kit`; no es un checkpoint estandar de transformers.
- La ruta FP8 solo funciona en `sm_89+`; en T4 y CPU se degrada a INT8 dinamico por token, con menor rendimiento.
- El offload de 11 capas MoE a CPU implica dependencia de la RAM del sistema y de la latencia de transferencia PCIe, no cuantificada.
- El repositorio tenia 0 descargas y 0 likes en el momento de la consulta, sin validacion externa de la comunidad.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/StudioYebisu-ship-it/edama-petit-0.1-31b-a3b-novel-ja-w4a8
- Modelo base novel JA (BF16 + LoRA): https://huggingface.co/StudioYebisu-ship-it/edama-petit-0.1-31b-a3b-novel-ja
- Variante GGUF Q8_0: https://huggingface.co/StudioYebisu-ship-it/edama-petit-0.1-31b-a3b-novel-ja-gguf
- Notebook de Colab: https://colab.research.google.com/huggingface/StudioYebisu-ship-it/edama-petit-0.1-31b-a3b-novel-ja-w4a8/blob/main/colab/edama_quantized_colab_ja.ipynb
- Repositorios hermanos de roleplay: https://huggingface.co/StudioYebisu-ship-it/edama-petit-0.1-31b-a3b-roleplay-character-lora-kit-ja, https://huggingface.co/StudioYebisu-ship-it/edama-petit-0.1-31b-a3b-roleplay-ja-gguf, https://huggingface.co/StudioYebisu-ship-it/edama-petit-0.1-31b-a3b-roleplay-ja-w4a8, https://huggingface.co/StudioYebisu-ship-it/edama-petit-0.1-31b-a3b-roleplay-ja-ternary
- Modelo base original: `third-intelligence/edama-petit-0.1-31b-a3b` (sin URL verificada en la informacion disponible)
