# precisit/Dory2.0-4B-MLX-Mixed-8.76bpw

## Resumen
Dory2.0-4B-MLX-Mixed-8.76bpw es una cuantización mixta en formato MLX del modelo NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16, desarrollada por Precisit con su cadena de herramientas `smt` (algoritmo SegKGB v2.5, `k = 4` loop-aware) y destinada a la librería `mlx-vlm` (>= 0.8.6). El modelo base es un transformer híbrido "looped" de 4B parámetros con 14 capas de entrada, 24 capas recurrentes compartidas ejecutadas entre 1 y 4 veces por token y 14 capas de salida, características que permiten escalar la precisión de razonamiento en inferencia sin añadir parámetros.

Esta variante de 8,76 bpw efectivos ocupa un payload de 4,20 GiB (55% del tamaño BF16 de 7,67 GiB) y se posiciona como la opción "casi sin pérdida" de la familia MLX de Precisit: frente al BF16 presenta una KLD media de 0,00141 y un 97,97% de acuerdo top-1 en ventanas de 16K tokens con `k = 4`. Está pensada para cadenas de razonamiento largas en Apple Silicon de 16 GB o más, donde el error de cuantización se compone recursivamente a lo largo de los bucles.

La relevancia actual radica en su enfoque de cuantización consciente de los bucles: en lugar de aplicar bits uniformes, protege las 205 proyecciones sensibles de control y gating en BF16 y asigna rungs intermedios de 5 y 6 bits al núcleo recurrente visitado cuatro veces por token.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido looped (14 capas de entrada -> 24 capas recurrentes compartidas ejecutadas k = 1..4 veces -> 14 capas de salida); Householder-3 Gated DeltaProduct, NoPE GQA y MLP `relu²` |
| Parametros totales | 4.116.202.816 (según el autor, sobre los tensores cuantizables) |
| Parametros activos | No es MoE; el coste varía con el número de bucles `k` (1 a 4), no con parámetros activos |
| Longitud de contexto | No disponible (las evaluaciones de fidelidad se realizan a 16K tokens) |
| Tipos de cuantizacion | Mixta MLX: `6@64` (1 módulo), `8@32` (64), `8@64` (111), BF16 (87); 8,76 bpw efectivos; histograma sobre 263 módulos candidatos |
| Idiomas soportados | Inglés (`en`) |
| Licencia | OpenMDW 1.1 (`openmdw-1.1`, etiquetada como `other` en Hugging Face) |
| Formato de pesos | Safetensors (formato nativo MLX), payload exacto de 4.509.682.304 bytes (4,200 GiB) |

## Arquitectura y entrenamiento
El modelo base es el NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16 (revisión fijada `d6a003a0790b0bf3b9b03a3b3f9e452b4b50d5be`), un transformer híbrido con arquitectura "looped": un bloque de 24 capas recurrentes compartidas se ejecuta entre 1 y 4 veces por token (`k = 1..4`), flanqueado por 14 capas de entrada y 14 de salida. Combina atención NoPE con GQA, un mixer Householder-3 Gated DeltaProduct y un MLP con activación `relu²`. La ejecución repetida de las mismas capas permite ajustar el esfuerzo de cómputo en inferencia sin aumentar el número de parámetros.

Sobre esa base, Precisit aplica su cuantización SegKGB v2.5 (`k = 4` loop-aware): calibra los 263 módulos cuantizables (incluidos `embed_tokens`, `lm_head`, `mixer.z_proj` y `loop_conditioning.{down_proj,up_proj}`) con repetición exacta de prefijos multi-bucle, y asigna bits mediante programación dinámica GCD y búsqueda minimax en tres ejes, con ratio competitivo minimax de 1,0050 en el peor eje (`en`: 1,0050, `code`: 1,0008, `math`: 1,0011). Los 205 módulos sensibles de control/gating (`mixer.{a_proj,b_proj}`, `loop_conditioning.{adapter_gate,beta_head,gamma_head,gate_head}`, `loop_conditioner`, `loop_seam`, `state_update.proj`) y 306 tensores estructurales permanecen en BF16. El BPW efectivo por bloque es 8,67 en entrada, 8,89 en el núcleo recurrente (visitado 4x) y 8,71 en salida. No se dispone de información sobre datos de entrenamiento (tokens, composición, RLHF/DPO) ni sobre el procedimiento de entrenamiento del modelo base.

## Capacidades
- Generación de texto y conversación en inglés (pipeline `text-generation`, `conversational`).
- Razonamiento con esfuerzo elástico: el número de bucles `k = 1..4` permite escalar entre razonamiento rápido y razonamiento largo sin cambiar de modelo.
- Razonamiento largo encadenado, escenario para el que se diseñó esta cuantización (drift por token compuesto a lo largo de bucles).
- Rendimiento en código y matemáticas verificado frente al BF16 en by-domain (98,68% top-1 en `code`, 96,80% en `sv`, 98,34% en `en`, 98,07% en `recent2026`).
- Etiquetas `mlx-vlm`, lo que sugiere compatibilidad con la infraestructura multimodal de `mlx-vlm`, aunque no se detallan capacidades de visión específicas.
- No se menciona soporte de tool calling, function calling, agentes o capacidades de audio en la información disponible.

## Casos de uso
- Razonamiento en cadena de larga duración en Apple Silicon: con `k = 4`, el modelo ejecuta 4 veces el núcleo recurrente por token; la cuantización loop-aware evita el drift acumulado y lo hace adecuado para problemas matemáticos o lógicos extensos en Macs de 16 GB o más.
- Asistente local de código en macOS: el 98,68% de acuerdo top-1 respecto a BF16 en el dominio de código permite autocompletado y refactorización en local con `mlx-vlm`, sin GPU dedicada.
- Prototipado de modelos en investigación: la familia de cuantizaciones de 4,70 a 8,76 bpw ofrece un punto de partida controlado para experimentar con relación calidad/tamaño en hardware de consumidor.
- Evaluación de despliegue en producción en equipos Apple: el modelo ocupa 4,20 GiB de payload y pico de 5,52 GiB de RAM a `k = 4`, por lo que cabe holgadamente en un MacBook con 16 GB de memoria unificada.
- Procesamiento de documentos con contexto de hasta 16K tokens: la fidelidad medida a 16.352 tokens permite resúmenes y análisis de documentos largos sin degradación notable respecto al BF16.
- Inferencia con presupuesto variable de latencia: el despliegue puede servir peticiones rápidas con `k = 1` (1.004 tok/s de prefill en el ejemplo uniforme 4-bit de la comparativa) y peticiones complejas con `k = 4` (25,5 tok/s de decode en esta variante) sobre el mismo modelo.
- Comparativa de cuantizaciones para ingeniería: el repo documenta métricas de KLD, P99 y top-1 por tier, útil para elegir la variante adecuada a un límite de memoria dado.

## Benchmarks y rendimiento

Datos de fidelidad frente a BF16 en 16K tokens y `k = 4` (4 dominios, 16.352 tokens), medidos en Apple M5 Pro 64 GB:

| Modelo | Payload | BPW ef. | KLD media (16K) | P99 KLD | Top-1 | Prefill/Decode 1K (k=4) | RAM pico |
|---|---:|---:|---:|---:|---:|---:|---:|
| BF16 (referencia) | 7,67 GiB | 16,00 | 0,00000 | 0,0000 | 100,00% | 961 / 15,7 tok/s | 8,76 GiB |
| Uniform 4-bit (nativ-community) | 2,71 GiB | 5,65 | 0,08349 | 0,6866 | 85,55% | 1004 / 36,3 tok/s | 4,08 GiB |
| NVFP4 (NVIDIA) | 3,26 GiB | 6,80 | 0,03534 | 0,3741 | 91,26% | no nativo en mlx-vlm | no disponible |
| Mixed 4,70 bpw | 2,25 GiB | 4,70 | 0,11036 | 0,9710 | 84,02% | 978 / 40,6 tok/s | 3,67 GiB |
| Mixed 5,65 bpw | 2,71 GiB | 5,65 | 0,03730 | 0,4011 | 90,87% | 975 / 35,2 tok/s | 4,09 GiB |
| Mixed 6,80 bpw | 3,26 GiB | 6,80 | 0,00758 | 0,0764 | 95,65% | 1000 / 30,8 tok/s | 4,64 GiB |
| **Mixed 8,76 bpw (este repo)** | **4,20 GiB** | **8,76** | **0,00141** | **0,0107** | **97,97%** | **1037 / 25,5 tok/s** | **5,52 GiB** |

Fidelidad desglosada por dominio en este tier: `en` KLD 0,00122 (98,34% top-1), `code` 0,00089 (98,68%), `recent2026` 0,00132 (98,07%), `sv` 0,00221 (96,80%). Percentiles adicionales: P50 0,00072, P99,9 0,0368, PPL 10,5307. La model card incluye una tabla de throughput elástico (`k = 1..4`) cuyo contenido está truncado en la información disponible (solo se ve el valor `243` de prefill para `k = 1`). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware
- Memoria: payload de 4,20 GiB y pico de RAM de 5,52 GiB con `k = 4`; cabe en Macs con 16 GB de memoria unificada o más (verificado en Apple M5 Pro 64 GB). El BF16 requiere 8,76 GiB de pico.
- Hardware objetivo: Apple Silicon con soporte MLX; no aplica a GPU NVIDIA/AMD.
- Despliegue: librería `mlx` (0.33.0 en las mediciones) y `mlx-vlm` >= 0.8.6. No está soportado de forma nativa en vLLM, llama.cpp, Ollama ni TGI.
- Rendimiento medido (M5 Pro 64 GB, 1K prompt, `k = 4`): 1037 tok/s de prefill y 25,5 tok/s de decode, frente a 961 / 15,7 tok/s del BF16.
- Nota: el recuento de parámetros no está verificado; no se infieren tamaños de VRAM a partir de él.

## Comparativa con modelos similares

| Modelo | Tamaño/payload | Contexto | Fidelidad vs BF16 (KLD 16K) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Este repo (Mixed 8,76 bpw) | 4,20 GiB | 16K en evaluación | 0,00141 | OpenMDW 1.1 | Hugging Face, MLX |
| Mixed 6,80 bpw (Precisit) | 3,26 GiB | 16K en evaluación | 0,00758 | OpenMDW 1.1 | Hugging Face, MLX |
| Uniform 4-bit (nativ-community) | 2,71 GiB | 16K en evaluación | 0,08349 | No disponible | Hugging Face, MLX |
| NVIDIA NVFP4 | 3,26 GiB | 16K en evaluación | 0,03534 | OpenMDW 1.1 | Hugging Face, NVIDIA (no nativo en mlx-vlm) |

Queda fuera de la información disponible la comparación con modelos de otros fabricantes del mismo tamaño o tarea.

## Limitaciones y advertencias
- Solo inglés: no hay soporte declarado para castellano ni otros idiomas.
- Riesgo de alucinación inherente a un modelo de 4B parámetros; esta cuantización no añade mitigación específica.
- En comparación con tiers más agresivos (6,80 bpw), el trade-off es memoria (4,64 vs 5,52 GiB de pico a `k = 4`) y velocidad de decode (30,8 vs 25,5 tok/s) frente a fidelidad (95,65% vs 97,97% top-1).
- Licencia OpenMDW 1.1: consultar los términos completos antes de uso comercial; la etiqueta en Hugging Face es `other`.
- Compatibilidad restringida a Apple Silicon con MLX; no existe versión nativa para servidores NVIDIA ni para los frameworks de inferencia dominantes.
- La ventana de contexto no se declara en la información disponible; las pruebas de fidelidad solo cubren 16.352 tokens.
- El recuento de parámetros indicado por el autor no está verificado.
- La evaluación de fidelidad se realizó únicamente con `k = 4` y un único conjunto de 16.352 tokens; no consta evaluación a otros `k` ni con otras distribuciones de datos.
- No hay información sobre tool calling, agentes ni función multimodal efectiva, a pesar de las etiquetas `mlx-vlm`.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/precisit/Dory2.0-4B-MLX-Mixed-8.76bpw
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16
- Colección Dory2.0-4B MLX (SegKGB): https://huggingface.co/collections/precisit/dory20-4b-mlx-segkgb-6b2f543170350b9df507ec9f
- Tiers de cuantización: https://huggingface.co/precisit/Dory2.0-4B-MLX-Mixed-4.70bpw , https://huggingface.co/precisit/Dory2.0-4B-MLX-Mixed-5.65bpw , https://huggingface.co/precisit/Dory2.0-4B-MLX-Mixed-6.80bpw
- Librería de inferencia mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
