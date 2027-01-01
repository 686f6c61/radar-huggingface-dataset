# Yanyun233/Qwen4-35B-A3B-Pi-Agent-v5-Mixed-GGUF

## Resumen
Qwen4-35B-A3B Pi-Agent v5 es una cuantizacion mixta en formato GGUF del modelo MoE Qwen4-35B-A3B de Qwen, fusionado por el autor (Yanyun233) con los LoRA de agente y adaptadores Swift (`jamesarslan/Qwen4-35B-A3B-Pi-Agent-LoRA`, `AtomicChat/Qwen4-35B-A3B-Pi-LoRA` y `ukisai/Swift-Qwen4-35B-A3B`) en precision FP32 antes de cuantizar. El objetivo del proyecto es ofrecer un agente multimodal (imagen y texto en la entrada) con function calling y vision, empaquetado para llama.cpp y Strata Engine, con cuantizaciones mixtas calibradas por imatrix.

Se distribuye en tres variantes de cuantizacion: Standard (`IQ4_XS`, `Q4_K_M`, `Q6_K`), Uncensored (`Q4_K_M`, `Q4_K_L`) y la revision v5.1-Standard orientada a codigo y agentes. La nomenclatura 35B-A3B corresponde a un MoE de ~35 mil millones de parametros totales con 3 mil millones activos, aunque el conteo no esta verificado por Hugging Face (`Alcance del recuento de parametros sin verificar`). El repo pesa 662 GB por incluir todas las variantes y los archivos compartidos (`PLE-Q4`, `PLE-Q8_0`, `MTP`, `DFlash2` y `mmproj` BF16), no por el tamano real de cada peso.

Licencia Apache 2.0 y soporte declarado de solo 中文 e ingles. La ficha es relevante para desarrolladores que despliegan agentes con tool calling en hardware consumer mediante llama.cpp, y para quien prioriza un modelo sin censura configurable frente a la version Standard.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) de tipo transformer, con modulos compartidos PLE y MTP/DFlash2; multimodal (vision) via `mmproj` BF16 |
| Parametros totales | ~35B (nomenclatura del nombre; conteo sin verificar por Hugging Face) |
| Parametros activos | ~3B (nomenclatura 35B-A3B; sin verificar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF mixta: `IQ4_XS`, `Q4_K_M`, `Q4_K_L`, `Q6_K`; Precision mixta mixta por tensor (imatrix) |
| Idiomas soportados | Chinese (`zh`), English (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp / Strata); tambien MLX 4-bit y NVFP4 (vistos en el ecosistema descrito por la model card) |

## Arquitectura y entrenamiento
El modelo base es `Qwen/Qwen4-35B-A3B`, un MoE con aproximadamente 35B de parametros totales y 3B activos por token. Sobre el se aplicaron dos LoRA de agentes y una variante Swift (`ukisai/Swift-Qwen4-35B-A3B`), fusionadas en FP32 antes de la cuantizacion. La model card menciona modulos `PLE` (embeddings de parametros compartidos, tal vez paralelos), `MTP` (multi-token prediction) y `DFlash2`, que se empaquetan como archivos GGUF separados y reutilizables entre variantes.

La cuantizacion usa imatrix de tipo mixto para preservar capas sensibles, con precisones distintas segun tensor. La revision v5.1-Standard aplica un upgrade focalizado de 84 tensores (`shared-expert`) sobre v5.0-Standard, dejando los restantes 797 tensores bit a bit identicos; la diferencia de peso es de +82,58 MiB. El proyecto tambien incluye un `mmproj` compartido de BF16 para capacidades de vision. No se detallan el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF/DPO en las etapas de alineamiento del base; los datos disponibles solo cubren el proceso de fusion y cuantizacion.

## Capacidades
- Generacion de texto en ingles y chino, con razonamiento de multiples pasos.
- Generacion de codigo y resolucion de problemas de programacion (LiveCodeBench, HumanEval+).
- Razonamiento matematico y QA de nivel avanzado (MATH, GPQA-Diamond, C-Eval).
- Function calling y tool calling (BFCL v3, incluyendo llamada paralela y paralela multiple).
- Capacidades de agente: multi-turno, iteraciones de 3 rondas, uso de `AGENTS.md`, adaptadores de harness (`harness-adapter`).
- Vision: pipeline `image-text-to-text` con soporte para imagenes y texto (via `mmproj` BF16).
- Modo thinking: la model card menciona `thinking=none` y `effort=high`, `xhigh` como parametros de esfuerzo de razonamiento; usa etiquetas think.
- Variantes `Uncensored`: comportamiento sin filtros de contenido, con ligera perdida en IFEval estricto.

## Casos de uso
- Atencion al cliente automatizada en chino e ingles: el modelo gestiona conversaciones multi-turno con function calling para consultar CRM, pedidos y tickets; su capacidad BFCL (90-91,5% segun cuantizacion) lo hace apto para encadenar herramientas y respuestas.
- Agente de codigo en CI/CD: con HumanEval+ del 88,4% y LiveCodeBench v6 del 53,14% (v5.0) y hasta 89/175 en v5.1, es util para tareas de reescritura, generacion de tests y correcciones automaticas en pull requests.
- Copiloto de repositorio con `AGENTS.md`: la variante v5.1 reporta `zhrag 24/24` y una reduccion del leakage en ingles de -70,1%, lo que permite usarlo como agente que lee convenciones del proyecto y ejecuta tareas multi-paso.
- Vision aplicada a documentos: el pipeline image-text-to-text y el `mmproj` BF16 permiten extraer informacion de capturas, diagramas o formularios para flujos de automatizacion.
- Razonamiento cientifico y herramientas de analisis: GPQA-Diamond 85,86% y C-Eval 94,23% sobre 52 asignaturas en chino son un caso real para asistentes de investigacion y educacion tecnica.
- Automatizacion de agentes en dispositivos de consumo: las cuantizaciones Q4_K_M/Q4_K_L (orientadas a Apple Silicon MLX 4-bit y GPUs con 16-24 GB) permiten ejecutar un MoE de 3B activos con llama.cpp local, con MTP reportando 114,84 tok/s en ROCm Q6_K.
- Asistentes sin restricciones editoriales ("uncensored") para entornos internos: las variantes `Uncensored` ofrecen salida menos filtrada con IFEval 80,96% en Q4_K_M, adecuadas cuando la politica de contenido la define el propio operador.

## Benchmarks y rendimiento

| Benchmark | Metrica | Variante / cuantizacion | Resultado |
|---|---|---|---|
| LiveCodeBench v6 (175, effort=high) | pass@1 | v5.0-Standard Q6_K | 53,14% |
| LiveCodeBench v6 (175, effort=high) | pass@1 | v5.0-Uncensored Q4_K_M | 50,86% |
| GPQA-Diamond (198, xhigh, seed=42) | accuracy | v5.0-Standard Q6_K | 85,86% |
| GPQA-Diamond (198, xhigh, seed=42) | accuracy | v5.0-Uncensored Q4_K_M | 85,35% |
| C-Eval (260, 52 asignaturas zh) | accuracy | v5.0-Standard Q4_K_M | 94,23% |
| MATH-200 | accuracy | v5.0-Standard Q4_K_M | 80,50% |
| BFCL v3 (400, parallel + parallel_multiple) | accuracy | v5.0-Uncensored Q4_K_L/Q6_K | 91,50% |
| BFCL v3 (400) | accuracy | v5.0-Standard IQ4_XS | 90,50% |
| IFEval (541, strict, thinking=none) | prompt strict | v5.0-Uncensored Q4_K_M | 80,96% |
| IFEval (541, strict, thinking=none) | prompt strict | v5.0-Standard Q6_K | 78,00% |
| HumanEval+ (164, EvalPlus) | pass@1 | v5.0-Standard Q6_K/Q4_K_L y Uncensored Q4_K_M/Q4_K_L | 88,40% |

Resultados adicionales de la revision v5.1-Standard (comparativa matched en ROCm Q6_K frente a v5.0-Standard, segun la model card): LiveCodeBench v6 81 → 89 (+8), HumanEval+ 143 → 148 (+5), BFCL v3 358 → 363 (+5), When2Call 268 → 271 (+3), Decision128 127 → 128 (+1), MMLU-Pro 224 → 228 (+4), MTP 114,84 tok/s. En v5.1-Standard Q4_K_M: HumanEval+ 147/164 (base 155), BFCL 361/400, When2Call 269/300, Pi real multi-turn repo coding 4/4 (frente a 3/4 en v5.0 Q4_K_M), `AGENTS.md zhrag 24/24`. Todos los resultados de la model-index estan marcados con `verified: false`.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma oficial en la informacion proporcionada. Como referencia, los archivos publicados de v5.1-Standard Q4_K_M pesan 19,64 GB y el `PLE-Q4` 11,52 GB extra, y la model card enlaza un `mmproj` BF16 adicional, por lo que el despliegue completo requiere mas VRAM que el solo archivo principal.
- GPU recomendadas: no disponible en la model card; el proyecto menciona ejecucion en NVIDIA Blackwell Basalt NVFP4, Apple Silicon MLX 4-bit y ROCm (los benchmarks v5.1 se matchearon en AMD ROCm Q6_K).
- Ejecucion en consumer GPU: viable en GPUs con >=24 GB (RTX 4090 / RTX 3090) para Q4_K_M si se dispone de suficiente VRAM combinada con el `PLE-Q4`; no disponible una lista oficial.
- Opciones de despliegue: llama.cpp, Strata Engine, MLX (`mlx-lm` / OXIL) y Basalt NVFP4. vLLM no se menciona en la informacion disponibles.
- Latencia y throughput: MTP reportado en ROCm Q6_K con 114,84 tok/s para v5.1-Standard. Otros valores no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Yanyun233/Qwen4-35B-A3B-Pi-Agent-v5-Mixed-GGUF | ~35B totales / ~3B activos (sin verificar) | no disponible | Apache 2.0 | GGUF en Hugging Face; tambien MLX 4-bit y NVFP4 |
| Qwen/Qwen4-35B-A3B (base) | ~35B totales / ~3B activos (sin verificar) | no disponible | no disponible en la informacion | Hugging Face |
| ukisai/Swift-Qwen4-35B-A3B | no disponible | no disponible | no disponible en la informacion | Hugging Face |
| jamesarslan/Qwen4-35B-A3B-Pi-Agent-LoRA | no disponible (LoRA sobre Qwen4) | no disponible | no disponible en la informacion | Hugging Face |

No hay datos comparativos de benchmarks de los modelos base o LoRA frente a este GGUF en la informacion proporcionada.

## Limitaciones y advertencias
- Sesgos: no hay informes formales; al estar entrenado mayoritariamente en chino e ingles, previsible sesgo cultural y linguistico en esas dos lenguas.
- Riesgo de alucinacion: no cuantificado, pero el modelo es multimodal con decodificacion generativa. En GPQA-Diamond se reportaron 4 respuestas truncadas a 81.920 tokens, lo que indica que puede agotar el presupuesto en razonamientos largos.
- Limitaciones de contexto e idioma: solo `zh` y `en` estan declarados; el contexto maximo no se indica. La comparativa v5.1 muestra cierto leakage en ingles (`pirag`) y 4 bucles multilingues en v5.0, reducidos a 0 en v5.1.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero las variantes `Uncensored` eximen al proyecto de responsabilidad editorial; el operador es responsable del cumplimiento normativo en la UE (AI Act, RGPD) si se despliega en produccion.
- Caveats tecnicos: los benchmarks estan marcados como `verified: false` en la model-index y los detalles por pregunta no se publican en GPQA. El repo de 662 GB incluye archivos compartidos y varias variantes; descargar solo el GGUF principal no es suficiente sin `PLE`, `mmproj` y, si se usa, `MTP`/`DFlash2`. El conteo de parametros/hermanos no esta verificado por Hugging Face. En v5.1-Standard, IFEval estricto baja respecto a v5.0 (78,00% frente a 80,59%), lo que puede afectar a generacion con restricciones de longitud.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Yanyun233/Qwen4-35B-A3B-Pi-Agent-v5-Mixed-GGUF
- Documento de revision v5.1: https://github.com/YanYunCY/qwen4-ultra-pi-agent/blob/main/docs/V51.md
- Checksums v5.1 (SHA256): dentro del repo, `SHA256SUMS-v5.1`
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Swift base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- LoRA de agente: https://huggingface.co/jamesarslan/Qwen4-35B-A3B-Pi-Agent-LoRA
- LoRA Pi: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Pi-LoRA
- Modulos PLE Strata: https://huggingface.co/strata-engine/Qwen4-35B-A3B-Strata
- Runtime NVFP4 (Basalt): https://huggingface.co/jesdga95/basalt
