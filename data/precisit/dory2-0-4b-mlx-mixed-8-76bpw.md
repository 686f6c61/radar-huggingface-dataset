# precisit/Dory2.0-4B-MLX-Mixed-8.76bpw

## Resumen

Dory2.0-4B-MLX-Mixed-8.76bpw es una cuantización de precisión mixta en formato MLX del modelo NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16, desarrollada por el usuario precisit mediante su pipeline SegKGB v2.5. El modelo base es una arquitectura híbrida con bucles recurrentes ("looped transformer") de 4B parámetros de NVIDIA que ejecuta 24 capas recurrentes compartidas entre 1 y 4 veces por token, combinando Householder-3 Gated DeltaProduct, NoPE GQA y MLP con activación relu². Esta versión concreta cuantiza los pesos a una media efectiva de 8,76 bits por parámetro (payload de 4,20 GiB), priorizando las capas recurrentes que se visitan 4 veces en cada token para minimizar la deriva acumulada.

La relevancia de esta ficha radica en que demuestra una estrategia de cuantización consciente de los bucles: los módulos sensibles de control y las proyecciones recurrentes se mantienen en precisión alta (o directamente en BF16), mientras que las capas de una sola pasada se comprimen más agresivamente. Según los datos del autor, el resultado es prácticamente indistinguible del BF16 de referencia, con una KLD media de 0,00141 y un 97,97% de acuerdo en top-1 en una ventana de 16K tokens, ocupando el 55% del tamaño en disco del original. Está pensada para ejecutarse en Mac con Apple Silicon de 16 GB o más.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Looped transformer híbrido (14 capas de entrada, 24 capas recurrentes compartidas ejecutadas k=1..4 veces, 14 capas de salida) |
| Parámetros totales | 4.116.202.816 (~4B); el conteo no está verificado por el autor de esta ficha |
| Parámetros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible explícitamente (el autor evalúa fidelidad con ventana de 16K tokens) |
| Tipos de cuantización | Precisión mixta: 6 bits con grupo 64, 8 bits con grupo 32, 8 bits con grupo 64 y BF16 (peso efectivo 8,76 bpw) |
| Idiomas soportados | Inglés (en); evaluación adicional en código, matemáticas y sueco (sv) |
| Licencia | openmdw-1.1 |
| Formato de pesos | safetensors para MLX (payload de 4.509.682.304 bytes / 4,200 GiB) |

## Arquitectura y entrenamiento

El modelo base Dory2.0-4B de NVIDIA emplea un diseño "looped" donde un tronco recurrente compartido de 24 capas se ejecuta entre 1 y 4 veces por token, flanqueado por 14 capas de entrada y 14 de salida. Integra bloques Householder-3 Gated DeltaProduct, atención GQA sin RoPE (NoPE) y MLP con activación relu². Este diseño permite escalar la capacidad de razonamiento en tiempo de inferencia incrementando el número de bucles (k) sin añadir parámetros, a costa de mayor latencia.

La cuantización SegKGB v2.5 es específica para este modelo: calibra los 263 módulos cuantizables a k=4 con repetición exacta de prefijos multi-bucle, y mantiene intactos en BF16 205 proyecciones sensibles de control y gating (a_proj, b_proj, loop_conditioning, loop_seam, state_update.proj) y 306 tensores estructurales (conv1d.weight, RMSNorms, sesgos y vectores 1D). La asignación de bits se realiza mediante programación dinámica GCD exacta y búsqueda minimax en tres ejes. No se documenta información sobre el dataset de entrenamiento del modelo base ni sobre RLHF/DPO en la información disponible.

## Capacidades

- Generación de texto en inglés con razonamiento de cadena larga.
- Razonamiento elástico: el número de bucles k (1 a 4) escala la profundidad efectiva de cálculo.
- Generación de código y razonamiento matemático (dominios evaluados por el autor).
- Soporte multilingüe limitado (sueco evaluado en los tests de fidelidad; idioma declarado: inglés).
- Etiquetas think y modo de razonamiento extendido (no documentado explícitamente, pero coherente con el perfil "long-reasoning").
- Integración con mlx-vlm >= 0.8.6 (tag mlx-vlm) y con la librería MLX en Apple Silicon.
- Comprensión de contexto largo (evaluado a 16K tokens en métricas de fidelidad).

## Casos de uso

- Razonamiento de cadena larga en local: el modelo ejecuta hasta 4 bucles recurrentes por token, lo que permite resolver problemas de múltiples pasos sin aumentar el número de parámetros; adecuado para agentes y resolución de problemas complejos en Mac de 16 GB.
- Generación de código asistida en entornos Apple: la integración nativa con mlx-vlm y MLX permite usarlo en editores locales y servidores de desarrollo en Apple Silicon sin depender de la nube.
- Análisis de documentos largos (hasta 16K tokens): la fidelidad medida a 16K y su baja KLD lo hacen viable para resumir, extraer y razonar sobre textos extensos.
- Prototipado de investigación en bajo consumo: para experimentar con arquitecturas looped y cuantización adaptativa, esta versión 8,76 bpw preserva casi el 98% del comportamiento BF16.
- Chat multi-turno conversacional en inglés: pipeline text-generation y conversacional; útil para asistentes en local con baja huella de memoria (5,52 GiB de pico a k=4).
- Evaluación comparativa de técnicas de cuantización: sirve como referencia de alta fidelidad frente a versiones de 4,70 bpw, 5,65 bpw y 6,80 bpw de la misma colección.
- Despliegue en flujos de razonamiento matemático y código donde la deriva por token en cadenas largas era un riesgo con cuantizaciones uniformes de 4 bits.

## Benchmarks y rendimiento

Fidelidad frente a BF16 en ventana de 16K tokens, 4 dominios, k=4, Apple M5 Pro 64 GB:

| Modelo | Payload | BPW efectivo | KLD medio ↓ | P99 KLD ↓ | Top-1 ↑ | Prefill / Decode (k=4) | RAM pico (k=4) |
|---|---|---|---|---|---|---|---|
| Dory2.0-4B-BF16 (referencia) | 7,67 GiB | 16,00 | 0,00000 | 0,0000 | 100,00% | 961 / 15,7 tok/s | 8,76 GiB |
| Cuantización uniforme 4-bit | 2,71 GiB | 5,65 | 0,08349 | 0,6866 | 85,55% | 1004 / 36,3 tok/s | 4,08 GiB |
| NVFP4 (searched-3p5gb) | 3,26 GiB | 6,80 | 0,03534 | 0,3741 | 91,26% | no nativo en mlx-vlm | no disponible |
| Mixed-4.70bpw | 2,25 GiB | 4,70 | 0,11036 | 0,9710 | 84,02% | 978 / 40,6 tok/s | 3,67 GiB |
| Mixed-5.65bpw | 2,71 GiB | 5,65 | 0,03730 | 0,4011 | 90,87% | 975 / 35,2 tok/s | 4,09 GiB |
| Mixed-6.80bpw | 3,26 GiB | 6,80 | 0,00758 | 0,0764 | 95,65% | 1000 / 30,8 tok/s | 4,64 GiB |
| **Mixed-8.76bpw (este)** | **4,20 GiB** | **8,76** | **0,00141** | **0,0107** | **97,97%** | **1037 / 25,5 tok/s** | **5,52 GiB** |

Desglose por dominio de la versión 8,76 bpw: inglés KLD 0,00122 (top-1 98,34%), código 0,00089 (98,68%), recent2026 0,00132 (98,07%), sueco 0,00221 (96,80%). P50 KLD 0,00072, P99.9 0,0368, PPL 10,5307. Identidad de tokenizer: 20/20 (100%) en round-trip. Ratio competitivo minimax exact-DP: 1,0050 (en 1,0050, code 1,0008, math 1,0011).

## Requisitos de hardware

- VRAM/RAM estimada para inferencia nativa MLX: payload de 4,20 GiB, con RAM pico medida de 5,52 GiB a k=4 (Apple M5 Pro, 64 GB).
- GPU recomendadas: Apple Silicon (M-series); entra en Mac de 16 GB o más según el autor.
- No está optimizado para GPU NVIDIA/AMD (es un formato MLX, librería mlx-vlm).
- Opciones de despliegue: MLX >= 0.33.0 con mlx-vlm >= 0.8.6; no es compatible con vLLM, llama.cpp, Ollama ni TGI en su formato actual.
- Latencia y throughput en Apple M5 Pro 64 GB (prompt de 1078 tokens, 128 tokens generados, temperatura 0,0, mediana de 3): prefill 1037 tokens/s y decode 25,5 tok/s con k=4. La comparativa muestra que el throughput decrece al aumentar los bpw (25,5 tok/s a 8,76 bpw frente a 40,6 tok/s a 4,70 bpw).
- Compatibilidad con k=1..4: la velocidad y la memoria pico escalan con el número de bucles; la tabla de elasticidad no está completa en la información disponible más allá del encabezado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Fidelidad (top-1 @16K k=4) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mixed-8.76bpw (este) | ~4B | 16K evaluado | 97,97% | openmdw-1.1 | Hugging Face MLX |
| Mixed-6.80bpw | ~4B | 16K evaluado | 95,65% | openmdw-1.1 | Hugging Face MLX |
| Mixed-5.65bpw | ~4B | 16K evaluado | 90,87% | openmdw-1.1 | Hugging Face MLX |
| BF16 de referencia | ~4B | no disponible | 100% (referencia) | openmdw-1.1 | Hugging Face BF16 |
| Cuantización uniforme 4-bit | ~4B | no disponible | 85,55% | no disponible | Hugging Face |

No se dispone de comparativas con modelos de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- Despliegue limitado a Apple Silicon y a la librería MLX; no hay soporte nativo en frameworks como vLLM, llama.cpp u Ollama.
- El throughput decrece apreciablemente al subir de cuantización (25,5 tok/s frente a 40,6 tok/s en la versión 4,70 bpw) y al aumentar k, que puede llegar a multiplicar por 4 el coste de las capas recurrentes.
- El idioma declarado es únicamente inglés; los resultados en sueco (96,80% top-1) son inferiores al inglés, y no hay datos sobre español.
- El conteo de parámetros (4.116.202.816) no está verificado por el autor de la ficha; no debe usarse para inferir VRAM sin medición real.
- Licencia openmdw-1.1 (otra licencia con condiciones); conviene revisar los términos de openmdw.ai antes de uso comercial.
- La cuantización introduce deriva acumulativa en cadenas de razonamiento largas; los datos del autor indican KLD de 0,00141, pero con un P99.9 de 0,0368 y PPL de 10,5307 conviene validar en el caso de uso concreto.
- Riesgo de alucinación no documentado explícitamente; se aplican las advertencias estándar de un modelo de 4B.
- El repo está orientado a mlx-vlm >= 0.8.6; versiones inferiores pueden no ser compatibles.

## Enlaces

- Hugging Face: https://huggingface.co/precisit/Dory2.0-4B-MLX-Mixed-8.76bpw
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16
- Colección Dory2.0-4B MLX (SegKGB): https://huggingface.co/collections/precisit/dory20-4b-mlx-segkgb-6b2f543170350b9df507ec9f
- Versión Mixed-4.70bpw: https://huggingface.co/precisit/Dory2.0-4B-MLX-Mixed-4.70bpw
- Versión Mixed-5.65bpw: https://huggingface.co/precisit/Dory2.0-4B-MLX-Mixed-5.65bpw
- Versión Mixed-6.80bpw: https://huggingface.co/precisit/Dory2.0-4B-MLX-Mixed-6.80bpw
- Librería mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- Herramienta smt (precisit/smt-poc): no disponible como enlace directo en la información proporcionada
