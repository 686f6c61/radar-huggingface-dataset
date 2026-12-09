# Soulfate24/LFM2.5-2.6B-DSpark-Paretrix

## Resumen

LFM2.5-2.6B-DSpark-Paretrix es una distribución de cuantizaciones GGUF del modelo LiquidAI/LFM3-1.7B, publicada por el usuario Soulfate24 bajo el paraguas de su suite de cuantización Paretrix. No se trata de un modelo entrenado desde cero, sino de un conjunto de pesos cuantizados de forma no uniforme (hibrida) que busca el mejor compromiso entre tamaño en disco, perplejidad y divergencia KL respecto a los logits en BF16 del modelo original. El modelo base es un transformer hibrido de la familia Liquid Foundation Models (LFM3), orientado a despliegue en el borde (edge) y conversación.

El interés de esta ficha no reside en una arquitectura nueva, sino en la metodología de cuantización: Paretrix mueve cada clase de tensor de forma individual a distintos tipos de cuantización, mide el efecto contra los logits de referencia y resuelve un problema de mochila (knapsack) para planificar cada "peldaño" (rung) de la escalera de cuantizaciones. Adicionalmente incluye un draft de decodificación especulativa (DSpark Lite) entrenado sobre las propias respuestas del modelo, que acelera la inferencia en llama.cpp.

El paquete ofrece trece variantes que van desde Q8_0 (1761 MiB) hasta Femto-21pc (738 MiB), con métricas de PPL, KLD, RMS Δp y top-p publicadas para cada una. Es relevante para quienes necesitan ejecutar un modelo de ~1.700 millones de parámetros en hardware de consumo (por ejemplo, una RTX 4060 de 8 GB) manteniendo una fidelidad medible frente al original. La licencia es lfm1.0 (licencia propia de Liquid AI, marcada como "other" en Hugging Face), lo que condiciona el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido de la familia Liquid (LFM3), con soporte de decodificacion especulativa DSpark |
| Parametros totales | 1.728.801.600 (segun safetensors) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada; el draft DSpark se entrena sobre 32.768 tokens |
| Tipos de cuantizacion | Q8_0, Q6_K-imx, Q5_K_M-imx, IQ4_XS-imx, IQ3_M-imx (stock) y variantes Paretrix: Fidelity-48pc, Precision-42pc, Quality-36pc, Compact-33pc, Mini-30pc, Nano-27pc, Pico-24pc, Femto-21pc |
| Idiomas soportados | en, ar, zh, fr, de, it, ja, ko, pt, es, vi, th, id, hi, ru, pl (16 idiomas) |
| Licencia | lfm1.0 (marcada como "other" en Hugging Face) |
| Formato de pesos | safetensors (repo original) y GGUF (cuantizaciones Paretrix y draft) |

## Arquitectura y entrenamiento

El modelo base LiquidAI/LFM3-1.7B es un transformer hibrido de la familia Liquid Foundation Models, disenado para despliegue en el borde y uso conversacional. Esta distribucion no reentrena el modelo: aplica cuantizacion post-entrenamiento con la suite Paretrix. La metodologia parte de cuatro bases (Q8_0, Q6_K-imx, IQ4_XS-imx y Q4_K-pure); para cada clase de tensor se prueba cada tipo de cuantizacion de forma aislada y se mide la divergencia frente a los logits en BF16. Con esas celdas de medicion se resuelve un knapsack exacto que planifica cada peldaño, y un duelo en el regimen de veredicto (contexto 4096 × 8) decide si el plan sustituye al campeon vigente. Los resultados de un modelo de la familia se heredan para el siguiente.

El paquete incluye ademas un draft de decodificacion especulativa llamado DSpark Lite (`dspark-lite32K-Paretrix-Balanced.gguf`, 142 MiB), entrenado por el script `16_dspark-generator.py` de la suite Paretrix a partir del draft DSpark de rasyosef para LFM3-1.7B (Apache-2.0). Se entreno sobre las propias respuestas del modelo a prompts de texto, con una lectura sobre los 32.768 tokens que escribe con mas frecuencia (d2t). Las mediciones se realizaron con llama.cpp build 13024 (b13024 fusionado con PR #31372), prefijo de 16.000 tokens (`-c 16384`), plantilla de chat en cada sonda, `--spec-draft-n-max 5` y una RTX 4060 de 8 GB.

## Capacidades

- Generacion de texto conversacional en 16 idiomas, incluidos espanol, ingles, arabe, chino, frances, aleman, italiano, japones, coreano, portugues, vietnamita, tailandes, indonesio, hindi, ruso y polaco.
- Razonamiento y respuesta multi-turno gracias a la ventana de contexto del modelo base (no especificada en la informacion disponible).
- Decodificacion especulativa mediante el draft DSpark Lite, con aceleraciones medidas de hasta ×2,02 sobre la variante Precision-42pc.
- Compatibilidad con llama.cpp y con el ecosistema GGUF (etiqueta `endpoints_compatible`).
- Soporte de cuantizacion hibrida por clases de tensor, lo que permite elegir el peldaño adecuado segun el presupuesto de memoria.
- Capacidades de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue en GPU de consumo: la variante Precision-42pc (1395 MiB) o Quality-36pc (1209 MiB) caben holgadamente en una RTX 4060 de 8 GB junto con el draft DSpark Lite de 142 MiB, permitiendo servir un chatbot local con contexto de 16.000 tokens.
- Asistente conversacional multilingue: con soporte para 16 idiomas, el modelo puede atender a usuarios en espanol, ingles, arabe o japones desde una unica instancia, eligiendo el peldaño Nano-27pc (927 MiB) para entornos con memoria muy limitada.
- Aceleracion de inferencia en produccion: el draft DSpark Lite reduce la latencia de generacion (hasta ×2,02 con KV q5_1) integrándose en llama-server mediante los flags `--spec-type draft-dspark` y `--spec-draft-n-max 5`.
- Prototipado rapido en portatiles: la variante Femto-21pc (738 MiB) permite ejecutar el modelo en CPU o en GPUs integradas, util para pruebas de concepto y demos sin infraestructura dedicada.
- Evaluacion de tecnicas de cuantizacion: investigadores pueden comparar los trece peldaños con sus metricas publicadas (PPL, KLD, RMS Δp, top-p) para estudiar el compromiso fidelidad/tamano en modelos de borde.
- Servicio de atencion al cliente ligero: desplegando la variante Fidelity-48pc (1591 MiB, KLD 0,0061) se obtiene una fidelidad cercana a Q8_0 con un 10 % menos de peso, adecuada para respuestas automatizadas donde la calidad es prioritaria.
- Generacion de texto en dispositivos con restricciones de almacenamiento: la variante Pico-24pc (832 MiB) o Femto-21pc (738 MiB) permiten empaquetar el modelo en imagenes de contenedor pequenas o en dispositivos embebidos.

## Benchmarks y rendimiento

Metricas de cuantizacion publicadas en la model card (PPL y KLD frente a logits BF16, regimen de veredicto contexto 4096 × 8):

| Modelo | MiB | PPL | ΔPPL | KLD | RMS Δp | top-p |
|---|---:|---:|---:|---:|---:|---:|
| Q8_0 (stock) | 1761 | 21,4793 | +0,0329 | 0,0037 | 1,19 % | 97,3 % |
| Fidelity-48pc | 1591 | 21,5766 | +0,1302 | 0,0061 | 1,65 % | 96,4 % |
| Precision-42pc | 1395 | 21,3425 | −0,1038 | 0,0102 | 2,15 % | 95,0 % |
| Q6_K-imx (stock) | 1362 | 21,1512 | −0,2952 | 0,0124 | 2,41 % | 94,9 % |
| Quality-36pc | 1209 | 21,1617 | −0,2847 | 0,0261 | 3,48 % | 92,4 % |
| Q5_K_M-imx (stock) | 1200 | 20,6560 | −0,7904 | 0,0395 | 4,24 % | 90,8 % |
| Compact-33pc | 1115 | 21,2737 | −0,1727 | 0,0465 | 4,54 % | 89,9 % |
| Mini-30pc | 1020 | 21,9163 | +0,4699 | 0,0781 | 5,75 % | 86,8 % |
| IQ4_XS-imx (stock) | 957 | 22,6938 | +1,2475 | 0,1512 | 8,37 % | 81,5 % |
| Nano-27pc | 927 | 21,1201 | −0,3262 | 0,1075 | 6,97 % | 84,1 % |
| Pico-24pc | 832 | 24,0923 | +2,6459 | 0,2013 | 9,79 % | 78,7 % |
| IQ3_M-imx (stock) | 829 | 21,1740 | −0,2723 | 0,2820 | 11,40 % | 75,6 % |
| Femto-21pc | 738 | 24,5435 | +3,0972 | 0,3199 | 12,28 % | 73,0 % |

Rendimiento del draft DSpark Lite (medido contra Precision-42pc, draft cuantizado Paretrix-Balanced, KV q8_0, build 13024, prefijo de 16.000 tokens, RTX 4060 8 GB):

| Objetivo | Draft | Modulo | KV q8_0 | KV q5_1 |
|---|---|---:|---:|---:|
| LFM3-1.7B Precision-42pc | draft-lite32K | 142 MiB | 204,6 t/s · ×1,69 | 211,5 t/s · ×2,02 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 738 MiB (Femto-21pc) y 1761 MiB (Q8_0) para los pesos, mas el espacio de KV cache. Con contexto de 16.000 tokens y KV q8_0, el consumo total en una RTX 4060 de 8 GB es viable segun las mediciones publicadas.
- GPU recomendadas: RTX 4060 8 GB (configuracion medida por el autor), RTX 3060 12 GB, RTX 4070, RTX 4090, A100 y H100 para despliegues de mayor concurrencia.
- Cabe en GPU de consumo: si, todas las variantes caben en GPUs con 4 GB o mas; las variantes Compact-33pc, Mini-30pc, Nano-27pc, Pico-24pc y Femto-21pc pueden ejecutarse incluso en CPU o GPUs integradas.
- Opciones de despliegue: llama.cpp (llama-server, build 13024 o superior con PR #31372 para `--spec-type draft-dspark`), Ollama (para variantes GGUF estandar), y transformers para los pesos safetensors originales. vLLM y TGI no estan confirmados para este formato.
- Latencia y throughput: 204,6 t/s con KV q8_0 y 211,5 t/s con KV q5_1 usando el draft DSpark Lite contra Precision-42pc en una RTX 4060 de 8 GB (medias de dos barridos).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM2.5-2.6B-DSpark-Paretrix (esta ficha) | 1.728.801.600 | no disponible | safetensors, GGUF | lfm1.0 | Hugging Face |
| LiquidAI/LFM3-1.7B (base) | ~1.700 M | no disponible | safetensors | lfm1.0 | Hugging Face |
| Q8_0 / Q6_K-imx / IQ4_XS-imx (stock) | ~1.700 M | no disponible | GGUF | lfm1.0 | Incluidos en el repo |
| Draft DSpark de rasyosef para LFM3-1.7B | no disponible (draft) | 32.768 tokens de entrenamiento | GGUF | Apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks estandar para comparar el rendimiento cualitativo con alternativas de la misma categoria; la comparacion se limita a tamano, formato, licencia y metricas de cuantizacion.

## Limitaciones y advertencias

- La licencia lfm1.0 (marcada como "other") impone restricciones propias de Liquid AI; es necesario revisar el archivo LICENSE antes de cualquier uso comercial.
- Las metricas de PPL y KLD se midieron en un regimen concreto (contexto 4096 × 8) y pueden no extrapolarse a otros contextos o dominios.
- Las variantes de menor tamano (Pico-24pc, Femto-21pc) presentan un aumento significativo de PPL (+2,65 y +3,10 respectivamente) y KLD elevado (0,2013 y 0,3199), con degradacion esperable en calidad.
- El draft DSpark Lite se entreno sobre las respuestas del propio modelo a prompts de texto; su rendimiento fuera de ese dominio no esta validado.
- No se han publicado evaluaciones de sesgo, alucinacion ni seguridad en la informacion disponible.
- El modelo base esta orientado a conversacion y despliegue en el borde; no hay evidencia publicada de capacidades de tool calling, agentes o vision.
- El repositorio ocupa 34,5 GB, por lo que la descarga completa de todos los peldaños requiere espacio de almacenamiento considerable.
- El rendimiento del draft se midio en una unica GPU (RTX 4060 8 GB); en otros hardware las aceleraciones pueden diferir.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Soulfate24/LFM2.5-2.6B-DSpark-Paretrix
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Suite de cuantizacion Paretrix: https://huggingface.co/Soulfate24/Paretrix_Quantization_Suite
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Script del draft DSpark: https://huggingface.co/Soulfate24/Paretrix_Quantization_Suite (referencia `16_dspark-generator.py`)
- Draft DSpark original de rasyosef: no disponible como URL directa en la informacion proporcionada
