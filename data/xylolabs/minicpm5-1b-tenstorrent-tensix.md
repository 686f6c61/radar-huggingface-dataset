# Xylolabs/MiniCPM5-1B-Tenstorrent-Tensix

## Resumen
MiniCPM5-1B-Tenstorrent-Tensix es una exportación cuantizada y empaquetada en bloques (tile-packed) de openbmb/MiniCPM5-1B, preparada por Xylolabs para ejecutarse en NPUs Tenstorrent Tensix (por ejemplo, Blackhole). El modelo base es un transformer denso de 1.000 millones de parámetros pensado para despliegue local y en dispositivos con recursos limitados, con modo de razonamiento híbrido activable mediante plantilla de chat con etiquetas think.

Esta ficha cubre la variante para Tenstorrent, que incluye formatos de cuantización bfloat8_b (BFP8) y bfloat4_b (BFP4) en atención y MLP, mientras que embeddings, LM head y normalizaciones permanecen en BF16. El repositorio ocupa 1,9 GB y ofrece dos carpetas, bfp8 (1,524 GB empaquetado) y bfp4 (1,185 GB empaquetado), con el runtime tensix-runner para inferencia.

Es relevante porque permite llevar un modelo 1B con razonamiento y uso de herramientas a aceleradores Tenstorrent, con licencia Apache 2.0 y una degradación de precisión medida frente a BF16 (KL medio de 0,0015 en BFP8 y 0,1048 en BFP4).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base MiniCPM5-1B) |
| Parámetros totales | 1.000 millones (clase 1B; cifra exacta no disponible) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | BFP8 (bfloat8_b) y BFP4 (bfloat4_b) en bloques; embeddings, LM head y normas en BF16 |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetado en tiles para Tenstorrent Tensix |

## Arquitectura y entrenamiento
La arquitectura subyacente es un transformer denso de 1B parámetros de la serie MiniCPM5 de OpenBMB, diseñado para despliegue en el dispositivo (on-device) y escenarios con recursos restringidos. El modelo base se publica en tres variantes: Base (solo preentrenamiento), SFT (antes de RL/OPD) y la versión final BF16, entrenada con RL y OPD (on-policy distillation).

La contribución de esta ficha es la cuantización de precisión en bloque para Tensix: atención y MLP en bfloat8_b o bfloat4_b, con embeddings, LM head y normalizaciones en BF16. Los pesos se empaquetan en tiles adaptados al formato interno de la NPU. No se detalla el número de tokens de entrenamiento ni la composición del dataset en la información disponible (UltraData se menciona como recurso de datos en el repositorio base).

## Capacidades
- Generación de texto en inglés y chino.
- Razonamiento híbrido: modo directo (rápido) o razonamiento deliberado activable con la plantilla de chat con etiquetas think y el parámetro enable_thinking.
- Generación de código y razonamiento complejo, según las comparativas publicadas por el autor.
- Uso de herramientas (agentic tool use), destacado como punto fuerte en el modelo base.
- Fine-tuning y despliegue con cocinas de ejecución proporcionadas en el repositorio del modelo base.
- No incluye visión ni audio (pipeline de text-generation).

## Casos de uso
- Asistente local embebido: ejecutar un modelo 1B sobre una NPU Tenstorrent Blackhole para asistentes de conversación privados, aprovechando el reparto de pesos cuantizados y la ventaja energética (~0,184 J/tok en BFP4).
- Automatización de agentes en hardware de bajo consumo: usar el modo de uso de herramientas en flujos multi-paso dentro de dispositivos Edge o boxes locales.
- Generación de código asistida en entornos locales: integrar el modelo en editores o CLIs sobre tensix-runner para sugerencias y explicaciones sin conexión a la nube.
- Servicio de inferencia multi-usuario en placas Tenstorrent: aprovechar la tasa de prellenado elevada del BFP8 (pp512 ~17.134 tok/s) para procesar prompts largos en lote.
- Aplicación orientada a eficiencia energética: caso BFP4 con menor potencia (~56,8 W) y menor energía por token en entornos embebidos.
- Investigación en cuantización hardware-aware: comparar las pérdidas de BFP8 (KL 0,0015, top-1 97,8 %) frente a BFP4 (KL 0,1048, top-1 84,3 %) en benchmarks reproducibles.

## Benchmarks y rendimiento

Resultados medidos en un chip Tenstorrent Blackhole p300c (TT-QuietBox 2, 180 W TDP, batch 1, decodificación simple, kernels trazados, tensix-runner del 15-12-2026, ttnn 0.83.0). Coincidencia greedy frente a transformers: bfp8 32/32 y bfp4 31+1/32.

| Carpeta | Tamaño (GB, empaquetado) | KL medio a BF16 | Top-1 (%) | pp512 (tok/s) | tg128 d0 (tok/s) | tg128 d4096 (tok/s) | Potencia (W) | Energía (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| bfp8/ | 1,524 | 0,0015 | 97,8 | 17.134 | 253,79 | 210,17 | 60,0 | 0,216 |
| bfp4/ | 1,185 | 0,1048 | 84,3 | 16.377 | 280,16 | 228,56 | 56,8 | 0,184 |

No se han publicado en la información disponible resultados de benchmarks estándar (MMLU, HumanEval o GSM8K) para esta variante. El BFP4 decodifica aproximadamente un 10 % más rápido, pero con una pérdida de precisión notablemente mayor.

## Requisitos de hardware
- Despliegue previsto en NPUs Tenstorrent Tensix; benchmarks en un solo chip Blackhole p300c.
- No está diseñado para GPU convencionales (CUDA/ROCm) en este formato; el repositorio está empaquetado para tensix-runner.
- Pesos empaquetados: 1,524 GB en BFP8 y 1,185 GB en BFP4 (repo total 1,9 GB).
- Opciones de despliegue: tensix-runner (inferencia en Tensix); conversión a BF16 desconocida con python -m tensix_bfp.packed unpack desde tensix-bfp-gptq.
- Rendimiento y latencia de referencia: prellenado pp512 entre 16.377 y 17.134 tok/s; generación tg128 entre 210 y 280 tok/s según contexto y formato; potencia entre 56,8 y 60,0 W.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM5-1B-Tenstorrent-Tensix (esta ficha) | 1B denso | No disponible | Para y rápido tan alto; pérdida KL 0,0015 (BFP8) | Apache 2.0 | Hugging Face, peso Tenstorrent |
| MiniCPM5-1B (BF16, OpenBMB) | 1B denso | No disponible | Referencia de calidad; base para esta cuantización | Apache 2.0 | Hugging Face, ModelScope |
| MiniCPM5-1B-GGUF | 1B denso | No disponible | Pensado para llama.cpp/Ollama/LM Studio | Apache 2.0 | Hugging Face, ModelScope |
| MiniCPM5-1B-MLX | 1B denso | No disponible | Pensado para Apple Silicon | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias
- La cuantización BFP4 introduce una pérdida de precisión considerable (top-1 84,3 % y KL 0,1048 frente a BF16), lo que puede afectar a tareas sensibles a la exactitud, como código o razonamiento matemático.
- Solo se declaran soportados inglés y chino; el rendimiento en español no está documentado.
- La longitud de contexto no está especificada en la información disponible, lo que limita la planificación de aplicaciones de ventana larga.
- Los pesos están empaquetados en tiles para Tensix y dependen de tensix-runner; no son directamente compatibles con transformadores estándar ni con frameworks CUDA sin descomprimir.
- El proyecto es independiente y no está afiliado a Tenstorrent Inc.; las marcas mencionadas pertenecen a Tenstorrent.
- Al ser un modelo de 1B parámetros, existe riesgo de alucinación en conocimiento factual y tareas complejas de razonamiento.
- Licencia Apache 2.0 permite uso comercial, pero los autores no ofrecen garantías sobre exactitud ni idoneidad.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/Xylolabs/MiniCPM5-1B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-1B/tree/ac83f813ba7da263c51a9f3ec37c2072597e54af
- Guía de ejecución del Model Zoo: https://modelzoo.xylolabs.com/m/minicpm5-1b-tenstorrent-tensix/
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Herramienta de desempaquetado/cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks (BENCHMARKS.md): https://huggingface.co/Xylolabs/MiniCPM5-1B-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
- Tabla de precisión por tamaño (accuracy-by-size.csv): https://huggingface.co/Xylolabs/MiniCPM5-1B-Tenstorrent-Tensix/blob/main/accuracy-by-size.csv
- Informe técnico MiniCPM: https://arxiv.org/pdf/2506.07900
- Wiki de OpenBMB: https://openbmb.cn/docs/
- Repositorio OpenBMB MiniCPM: https://github.com/OpenBMB/MiniCPM
- UltraData: https://ultradata.openbmb.cn/
- Demo online: https://huggingface.co/spaces/openbmb/MiniCPM5-1B-Demo
- MiniCPM Desk Pet: https://github.com/OpenBMB/MiniCPM-Desk-Pet
- MiniCPM5-1B-SFT: https://huggingface.co/openbmb/MiniCPM5-1B-SFT
- MiniCPM5-1B-Base: https://huggingface.co/openbmb/MiniCPM5-1B-Base
- MiniCPM5-1B-GGUF: https://huggingface.co/openbmb/MiniCPM5-1B-GGUF
- MiniCPM5-1B-MLX: https://huggingface.co/openbmb/MiniCPM5-1B-MLX
