# sepsy070716/Qwen3.6-35B-A3B-AMQ6.1-VLM-PD2.1

## Resumen

Qwen3.6-35B-A3B-AMQ6.1-VLM-PD2.1 es una cuantización multimodal de Qwen/Qwen3.6-35B-A3B publicada por el usuario sepsy070716, orientada exclusivamente a Apple Silicon mediante MLX y kernels Metal propios. El paquete integra la torre de visión completa de 27 capas de Qwen3-VL con M-RoPE intercalado y un pipeline de decodificación especulativa denominado AMQ-PD 2.1 que combina MTP adaptativo (`k=1↔2`) con DFlash2 y PLD. El modelo base es un MoE de la familia Qwen3.6 con arquitectura `qwen3_5_moe`; el repositorio declara el modelo como "35B-A3B", pero la model card no desglosa número exacto de parámetros totales ni activos.

La contribución principal es de ingeniería de inferencia: la cuantización AMQ 6.1 emplea RHT-256 con Lloyd-Max simétrico y Ridge-GPTQ vectorizado, manteniendo las mismas ponderaciones que AMQ 6.0 y sin expertos en 2 bits. Sobre un Mac con M4 y 32 GB de memoria unificada, la model card reporta un peso de 18,36 GB para el VLM (18,83 GB con el cabezal MTP de 4 bits) y una mejora geomean de 1,907× frente a AMQ 6.0 + PD 2.0 en tareas de decodificación.

Es relevante ahora porque demuestra que un VLM MoE de gran tamaño puede ejecutarse íntegramente en memoria unificada de 32 GB con picos de 21,61 GiB, con velocidad de decodificación de 30-60 tok/s y paridad de visión (`min_cos=0.997273`) superior al suelo BF16 frente a FP32 del ViT original de 27 capas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (`qwen3_5_moe`) con torre de visión Qwen3-VL de 27 capas; kernel Metal AMQ 6.1 |
| Parametros totales | No disponible en detalle; el identificador indica 35B (recuento sin verificar) |
| Parametros activos | No disponible en detalle; el identificador indica A3B (recuento sin verificar) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | AMQ 6.1 (RHT-256 Lloyd-Max simetrico LM3/LM4/LM5 + Ridge-GPTQ vectorizado); vision en 8-bit g64 Clipped-LSQ + BF16; MTP en 4 bits |
| Idiomas soportados | No disponible (la model card menciona pruebas en coreano, ingles y codigo) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX); tamano del repo 18,8 GB |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre el entrenamiento del modelo base Qwen3.6-35B-A3B en la informacion proporcionada (número de tokens, composición del dataset, RLHF/DPO). Sí se documenta en detalle la arquitectura de cuantización e inferencia:

- **AMQ 6.1**: kernels Metal `reg4+reg4` de registros escalares para el MoE (eliminan el spilling de arrays dinámicos de Metal con `rlen ∈ {1,2,3,4}` en tiempo de compilación) y `L1_bf16` denso por lotes con caché de `RotatedSymLUTLinear` de un solo slot RHT-256. Actualiza en sitio 251/251 capas `RotatedSymLUTLinear` y 40/40 `ZipfSymLUTSwitchMLP` sin recuantizar pesos, con conmutador en caliente `set_amq61_enabled`.
- **Torre de visión**: 27 capas Qwen3-VL con 81 lineales de bloque (`qkv`, `proj`, `fc1`) en 8-bit g64 Clipped-LSQ y 252 tensores (`patch_embed`, `pos_embed`, `merger`, `linear_fc2`, normas y sesgos) en BF16. Incorpora M-RoPE intercalado autocontenido con `mrope_section=[11,11,10]`.
- **AMQ-PD 2.1**: enrutador automático de decodificación especulativa que combina MTP adaptativo (profundidad `k=1↔2`), DFlash2 por lotes en 8 bits y PLD con `ngram=6`, seleccionando estrategia por tarea (coreano, código, JSON).
- **Cuantizacion**: RHT-256 Lloyd-Max simetrico con ganancia de `+0,4375 bpw` frente a afin g=64, sin expertos en 2 bits.

## Capacidades

- Generacion de texto multimodal (`image-text-to-text`) con entrada de imagen y texto intercalados.
- Razonamiento y matematicas: la model card reporta `GSM8K n=100` con 60/100 aciertos (frente a 56/100 de un 4-bit estandar).
- Generacion de codigo y JSON estructurado: tareas `coding_lru_py` y `json_schema` con decodificacion DFlash2.
- Soporte multilingue destacado en coreano (guardia CJK, pruebas 24/24 y tareas de 5K tokens).
- Comprension visual: OCR de facturas, graficos de barras, rejillas de color y deteccion de bordes/gradientes documentados con paridad numerica.
- Enrutamiento de herramientas: la model card reporta 100,0% (texto) y 98,3% (voz) en la etapa 3 de Moa.
- No se documenta en la model card el soporte de etiquetas think, audio ni function calling generico fuera del enrutado de herramientas evaluado.

## Casos de uso

- **Procesamiento de facturas y documentos en macOS local**: el modelo incluye OCR de imagenes con resultados 4/4 en `ocr_invoice` y 32,45 tok/s de decodificacion; encaja en una app de escritorio con privacidad total en Apple Silicon.
- **Analisis de graficos y paneles**: `bar_chart` reporta 8/8 aciertos con TTFT de 3,31 s; util para extraer datos de capturas de dashboards sin salida a la nube.
- **Automatizacion de atencion al cliente en coreano**: los benchmarks de `5k_korean_letter` y `5k_korean_explain` (29,68 y 38,13 tok/s) con guardia CJK muestran viabilidad para chats largos en ese idioma.
- **Generacion de codigo asistida en IDE para Apple Silicon**: `coding_lru_py` a 48,39 tok/s con DFlash2 y precisión reportada del 72,1% permiten un copiloto local.
- **Salida de JSON validado por esquema**: `json_schema` a 60,38 tok/s (2,36× sobre la versión anterior) facilita integraciones con herramientas y APIs.
- **Razonamiento matematico de refuerzo en pipelines educativos**: con 60/100 en GSM8K a `max=256`, es adecuado para ejercicios guiados con verificacion posterior.
- **Evaluacion de calidad de imagen y rejillas de color**: `color_grid` (0,999371) y `gradient_edges` (0,998757) permiten automatizar controles visuales en pipelines de QA.

## Benchmarks y rendimiento

Datos reportados en la model card sobre Apple Silicon M4 con 32 GB de memoria unificada:

### Microbenchmarks de kernels

| Kernel / Shape | AMQ 6.0 | AMQ 6.1 | Mejora |
|---|---:|---:|---:|
| `lm_head_LM5 M=1` (322 MB) | 4,637 ms | 3,123 ms | 1,48× (103,0 GB/s) |
| `lm_head_LM5 M=2` | — | — | 2,58× (89,5 GB/s) |
| `lm_head_LM5 M=7 / M=8` | — | — | 3,69× / 4,12× |
| `L20_LM4_LM3 M=8` (24L MoE) | 1,018 ms | 0,656 ms | 1,55× |
| `L19_LM5_LM4 M=8` (16L MoE) | 1,439 ms | 1,003 ms | 1,44× |
| `M=512` Prefill (`L20 / L19`) | — | — | 1,59× / 1,58× |

### Rendimiento extremo a extremo (pico 21,61 GiB)

| Tarea | 6.0 + PD 2.0 | 6.1 + PD 2.1 | 6.1 M=1 | Mejora decodificacion | Prefill 5K |
|---|---:|---:|---:|---:|---:|
| `json_schema` | 25,61 tok/s | 60,38 tok/s | 30,38 | 2,36× | — |
| `coding_lru_py` | 18,21 tok/s | 48,39 tok/s | 30,69 | 2,66× | — |
| `korean_tech` | 27,29 tok/s | 46,08 tok/s | 32,13 | 1,69× | — |
| `5k_korean_letter` | 21,45 tok/s | 29,68 tok/s | 28,76 | 1,38× | 81,1 → 121,5 (1,50×) |
| `5k_korean_explain` | 24,38 tok/s | 38,13 tok/s | 26,79 | 1,56× | 74,2 → 133,8 (1,80×) |
| `5k_code_gen` | 17,22 tok/s | 36,20 tok/s | 29,80 | 2,10× | 101,9 → 100,6 (0,99×) |
| Geomean | — | — | — | 1,907× | 1,387× |

### Fidelidad y calidad

- **MSE en holdout no visto vs AMQ 5.1 con los mismos bytes**: `L19 o_proj` 0,267×; `L20 out_proj` 0,229×; `lm_head` 0,263×; `L20 switch_mlp` 0,495×; `L19 switch_mlp` 0,457×.
- **Moa 4-Stage (pesos AMQ 6.0)**: coreano 24/24; estabilidad 5K 9/9 (100%); enrutado de herramientas 100,0% texto / 98,3% voz; GSM8K n=100 (max=256) 60/100 (4-bit estandar 56/100); exactitud DFlash2 JSON 78,6%, LRU 72,1%, codigo 5K 58,6%.
- **Paridad de vision (BF16 vs 8-bit g64 Clipped-LSQ, 0,633 GB)**: `min_cos=0,997273`, `max_rel_l2=0,074160`, superando el suelo BF16 frente a FP32 sin cuantizar (0,996625 / 0,082128). Por tarea: `ocr_invoice` 0,997854; `bar_chart` 0,997273; `color_grid` 0,999371; `gradient_edges` 0,998757.
- **Unidad y paridad de texto**: M-RoPE vs `nn.RoPE` con `offset_0: 2,74e-06` y `offset_123: 2,015e-05`. AMQ 6.0 con visión vs sin visión: `top1_eq=True`, `max_abs_diff=0.0`. AMQ 6.1: `top1_eq=True`, `max_abs_diff=0.5625`.

## Requisitos de hardware

- **VRAM / memoria unificada**: repositorio de 18,8 GB; pesos VLM de 18,36 GB y 18,83 GB con MTP de 4 bits (475,9 MB). Picos medidos: 21,61 GiB en cargas de texto con PD 2.1; 20,70 GiB con imagen (activo 17,10 GiB).
- **GPU recomendadas**: exclusivamente Apple Silicon con Metal y soporte MLX. Los resultados estan medidos en M4 con 32 GB de memoria unificada.
- **Consumer GPU**: no es compatible con NVIDIA/AMD por diseno (kernels Metal y libreria `mlx`). En Apple Silicon encaja en equipos de 32 GB; no se documenta comportamiento con 24 GB o menos.
- **Opciones de despliegue**: MLX, con conmutador en caliente `set_amq61_enabled` y decodificacion especulativa via AMQ-PD 2.1. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- **Latencia y throughput**: TTFT de 3,31-3,44 s en tareas de imagen; decodificacion de 29,68 a 60,38 tok/s en texto; `lm_head_LM5 M=1` a 103,0 GB/s. Prefill 5K entre 100,6 y 133,8 tok/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.6-35B-A3B-AMQ6.1-VLM-PD2.1 | 35B (sin verificar), MoE A3B | no disponible | 29,68-60,38 tok/s en Mac M4 32 GB | apache-2.0 | Hugging Face (MLX) |
| Qwen/Qwen3.6-35B-A3B (base) | 35B (sin verificar), MoE A3B | no disponible | no disponible | no disponible | Hugging Face |
| AMQ 6.0 (misma familia, version previa) | misma arquitectura | no disponible | 17,22-27,29 tok/s en las mismas tareas | apache-2.0 | no disponible |
| AMQ 5.1 (referencia historica) | misma arquitectura | no disponible | MSE de referencia 1,0× en holdout | no disponible | no disponible |

## Limitaciones y advertencias

- **Exclusividad de plataforma**: los kernels Metal y la libreria MLX impiden usar este paquete en GPUs NVIDIA u otros aceleradores; requiere Apple Silicon.
- **Recuento de parametros no verificado**: el propio aviso de la plataforma indica que no se infiera tamano de pesos ni VRAM del recuento. No se confirma el numero real de parametros totales ni activos.
- **Contexto no documentado**: la model card no declara la longitud maxima de contexto; los benchmarks llegan a 5K tokens, pero no se puede asumir un limite mayor.
- **Idiomas no declarados**: la metadata indica idiomas no disponibles. Aunque las pruebas se centren en coreano, no hay garantia de cobertura multilingue general.
- **Riesgo de alucinacion**: no se documenta filtrado de alucinaciones; los resultados de DFlash2 (58,6%-78,6% de exactitud en decodificacion especulativa) implican invalidacion de candidatos en una fraccion no trivial de tokens.
- **Dependencia de versiones**: los rendimientos reportados dependen de kernels especificos y de la rama MLX/Metal; cambios de driver o de version de MLX pueden alterar los tiempos.
- **Uso comercial**: licencia Apache 2.0 favorable, pero conviene revisar la licencia del modelo base Qwen/Qwen3.6-35B-A3B y las condiciones del autor de la cuantizacion.
- **Madurez**: 62 descargas y 1 me gusta a la fecha; el paquete tiene validacion exhaustiva del autor pero comunidad limitada.

## Enlaces

- Hugging Face: https://huggingface.co/sepsy070716/Qwen3.6-35B-A3B-AMQ6.1-VLM-PD2.1
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- No se han proporcionado otros enlaces (papers, blogs, repositorios o demos) en la informacion disponible.
