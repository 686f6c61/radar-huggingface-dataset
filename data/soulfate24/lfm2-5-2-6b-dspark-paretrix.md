# Soulfate24/LFM2.5-2.6B-DSpark-Paretrix

## Resumen

LFM2.5-2.6B-DSpark-Paretrix es un paquete de cuantizaciones GGUF del modelo LiquidAI/LFM3-1.7B, publicado por el usuario Soulfate24 bajo el paraguas de su suite de cuantización Paretrix. No se trata de un modelo entrenado desde cero, sino de una familia de variantes cuantizadas de forma heterogénea (cada clase de tensores recibe un tipo de cuantización distinto según su coste medido en perplejidad y divergencia KL respecto a los logits BF16) junto con un borrador de decodificación especulativa DSpark en versión Lite.

El modelo base, LFM3-1.7B, es un modelo Liquid de 1.728.801.600 parámetros orientado a dispositivos edge y conversación, con soporte para 16 idiomas y licencia lfm1.0. El paquete añade una escalera de 13 niveles de cuantización (desde Q8_0 de 1761 MiB hasta Femto-21pc de 738 MiB) y un borrador DSpark de 142 MiB que acelera la generación en llama.cpp mediante decodificación especulativa.

Su relevancia actual radica en que ofrece una alternativa medida y documentada al escalado uniforme de bits: en lugar de aplicar un único formato a toda la red, Paretrix planifica cada nivel mediante un problema de mochila exacto sobre mediciones de sensibilidad por clase de tensor, permitiendo reducir el tamaño del modelo manteniendo la fidelidad de logits con métricas publicadas (PPL, KLD, RMS Δp, top-p).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Liquid (modelo base LiquidAI/LFM3-1.7B); arquitectura exacta no disponible |
| Parametros totales | 1.728.801.600 (metadatos del Hub) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada; el borrador DSpark se evalua con prefijo de 16.000 tokens y `-c 16384` |
| Tipos de cuantizacion | GGUF heterogeneo: Q8_0, Fidelity-48pc, Precision-42pc, Q6_K-imx, Quality-36pc, Q5_K_M-imx, Compact-33pc, Mini-30pc, IQ4_XS-imx, Nano-27pc, Pico-24pc, IQ3_M-imx, Femto-21pc; borrador DSpark en Paretrix-Balanced |
| Idiomas soportados | ar, zh, en, fr, de, hi, id, it, ja, ko, pl, pt, ru, es, th, vi (16 idiomas) |
| Licencia | lfm1.0 (etiquetada como "other" en el Hub) |
| Formato de pesos | GGUF (cuantizaciones) y transformers (custom_code); safetensors no mencionado |

## Arquitectura y entrenamiento

El modelo base es LiquidAI/LFM3-1.7B, un modelo de la familia Liquid orientado a edge y conversación. La model card no detalla la arquitectura interna (transformer, SSM o híbrida), ni el número de tokens de entrenamiento, ni si hubo RLHF o DPO; esos datos figuran como no disponibles en la información proporcionada.

La aportación técnica del paquete es el método Paretrix: alrededor de cuatro bases (Q8_0, Q6_K-imx, IQ4_XS-imx y Q4_K-pure), cada clase de tensor se mueve individualmente a cada tipo de cuantización y se mide contra los logits BF16; después, un problema de mochila exacto planifica cada nivel ("rung") a partir de esas celdas, y un duelo en el régimen de veredicto (contexto 4096×8 según la insignia de la suite) decide si el plan sustituye al campeón. El resultado es una escalera de niveles donde cada uno se elige para no ser dominado en su peso por las opciones medidas.

El segundo componente es el borrador DSpark Lite (`dspark-lite32K-Paretrix-Balanced.gguf`), entrenado por `16_dspark-generator.py` a partir del borrador DSpark de rasyosef para LFM3-1.7B (Apache-2.0), sobre las propias respuestas del modelo a prompts de texto, con una tabla de lectura sobre los 32.768 tokens que más escribe (`d2t`). Se usa con decodificación especulativa en llama.cpp (`--spec-type draft-dspark --spec-draft-n-max 5`).

## Capacidades

- Generación de texto conversacional en 16 idiomas (en, ar, zh, fr, de, it, ja, ko, pt, es, vi, th, id, hi, ru, pl).
- Cuantización GGUF compatible con llama.cpp y con `endpoints_compatible` en el Hub.
- Decodificación especulativa mediante borrador DSpark Lite de 142 MiB, con lecturas medidas de hasta ×1.81 de aceleración según configuración de KV.
- Integración con transformers mediante `custom_code` (requiere código personalizado del modelo base).
- Soporte de tool calling, function calling, agentes, razonamiento o visión: no disponible en la información proporcionada.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Despliegue en dispositivos edge con presupuesto de memoria ajustado: los niveles Nano-27pc (927 MiB) y Compact-33pc (1115 MiB) permiten ejecutar el modelo en GPUs de 2-4 GB o en CPU con llama.cpp, manteniendo KLD de 0,1075 y 0,0465 respectivamente.
- Aceleración de inferencia en producción con llama.cpp: el borrador DSpark Lite de 142 MiB permite decodificación especulativa con `--spec-type draft-dspark`, alcanzando 231,7 t/s (×1,70) con KV q8_0 frente a 136,0 t/s del objetivo solo en una RTX 4060 de 8 GB.
- Evaluación comparativa de cuantizaciones: la escalera de 13 niveles con métricas PPL, KLD, RMS Δp y top-p sirve para estudiar el compromiso tamaño-fidelidad en modelos Liquid de 1,7B antes de elegir un nivel para producción.
- Chat conversacional multilingüe en local: el modelo base cubre 16 idiomas y el paquete mantiene el pipeline de text-generation, adecuado para asistentes en escritorio o portátil con GPU consumer.
- Investigación en cuantización heterogénea: los scripts y metodología de Paretrix (planificación por mochila exacta sobre mediciones por clase de tensor) son reutilizables para otros modelos de la misma familia.
- Servido mediante endpoints compatibles: la etiqueta `endpoints_compatible` del Hub indica que puede desplegarse en infraestructuras de inferencia gestionadas que consuman GGUF, sin necesidad de reentrenamiento.

## Benchmarks y rendimiento

Métricas de la escalera de cuantización (PPL, ΔPPL, KLD, RMS Δp y top-p):

| Modelo | MiB | PPL | ΔPPL | KLD | RMS Δp | top-p |
|---|---:|---:|---:|---:|---:|---:|
| Q8_0 (stock) | 1761 | 21,4793 | +0,0329 | 0,0037 | 1,19% | 97,3% |
| Fidelity-48pc | 1591 | 21,5766 | +0,1302 | 0,0061 | 1,65% | 96,4% |
| Precision-42pc | 1395 | 21,3425 | −0,1038 | 0,0102 | 2,15% | 95,0% |
| Q6_K-imx (stock) | 1362 | 21,1512 | −0,2952 | 0,0124 | 2,41% | 94,9% |
| Quality-36pc (recomendado) | 1209 | 21,1617 | −0,2847 | 0,0261 | 3,48% | 92,4% |
| Q5_K_M-imx (stock) | 1200 | 20,6560 | −0,7904 | 0,0395 | 4,24% | 90,8% |
| Compact-33pc | 1115 | 21,2737 | −0,1727 | 0,0465 | 4,54% | 89,9% |
| Mini-30pc | 1020 | 21,9163 | +0,4699 | 0,0781 | 5,75% | 86,8% |
| IQ4_XS-imx (stock) | 957 | 22,6938 | +1,2475 | 0,1512 | 8,37% | 81,5% |
| Nano-27pc | 927 | 21,1201 | −0,3262 | 0,1075 | 6,97% | 84,1% |
| Pico-24pc | 832 | 24,0923 | +2,6459 | 0,2013 | 9,79% | 78,7% |
| IQ3_M-imx (stock) | 829 | 21,1740 | −0,2723 | 0,2820 | 11,40% | 75,6% |
| Femto-21pc | 738 | 24,5435 | +3,0972 | 0,3199 | 12,28% | 73,0% |

Rendimiento del borrador DSpark (objetivo Quality-36pc, RTX 4060 8 GB, prefijo de 16.000 tokens, `-c 16384`, `--spec-draft-n-max 5`, build 13145):

| Borrador | Modulo | KV q8_0 | KV q5_1 |
|---|---:|---:|---:|
| rasyosef/LFM3-1.7B-DSpark | 216 MiB | 206,4 t/s · ×1,64 | 187,3 t/s · ×1,81 |
| dspark-lite32K (Paretrix-Balanced) | 142 MiB | 231,7 t/s · ×1,70 | 175,7 t/s · ×1,58 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 738 MiB (Femto-21pc) y 1761 MiB (Q8_0) de pesos, más el borrador DSpark (142-216 MiB) y la caché KV según contexto y tipo de KV.
- GPU recomendadas: el autor midió con una RTX 4060 de 8 GB; los niveles Compact-33pc, Mini-30pc y Nano-27pc caben en GPUs consumer de 4-6 GB; Q8_0 y Fidelity-48pc encajan en 8 GB con contexto moderado.
- Cabe en GPU consumer: sí, en RTX 3060, RTX 4060, RTX 4070 y similares con 6-8 GB de VRAM.
- Opciones de despliegue: llama.cpp (con soporte de decodificación especulativa draft-dspark), llama-server, y endpoints compatibles del Hub; transformers con `custom_code` para el modelo base.
- Latencia y throughput: en RTX 4060 8 GB, el objetivo Quality-36pc solo alcanza 125,7-136,0 t/s según la barrida; con borrador DSpark Lite llega a 231,7 t/s (×1,70) con KV q8_0.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| LFM2.5-2.6B-DSpark-Paretrix | 1,728 M (base) | No disponible | GGUF + transformers | lfm1.0 | Escalera de 13 niveles + borrador DSpark Lite |
| LiquidAI/LFM3-1.7B (base) | 1,728 M | No disponible | transformers | lfm1.0 | Modelo original sin cuantizar |
| rasyosef/LFM3-1.7B-DSpark | 1,728 M (base) | No disponible | GGUF | Apache-2.0 (borrador) | Borrador DSpark de 216 MiB, ×1,81 con KV q5_1 |

La comparativa con modelos de otros autores no está disponible en la información proporcionada.

## Limitaciones y advertencias

- La licencia lfm1.0 ("other" en el Hub) puede imponer restricciones para uso comercial; es necesario revisar el archivo LICENSE antes de desplegar en producción.
- Los niveles de cuantización más agresivos (Pico-24pc, Femto-21pc) degradan la fidelidad de forma notable: KLD de 0,2013 y 0,3199, y ΔPPL de +2,65 y +3,10 respectivamente.
- La arquitectura exacta del modelo base y el contexto máximo no se detallan en la información disponible, lo que dificulta planificar despliegues con ventanas largas.
- El borrador DSpark Lite se entrenó sobre respuestas del propio modelo a prompts de texto; su rendimiento en otros dominios (código, matemáticas) no está medido en la información disponible.
- Las mediciones de velocidad provienen de una única barrida por celda en una RTX 4060 8 GB; el propio autor indica que la diferencia entre borradores en KV q8_0 está dentro de la dispersión de una barrida.
- El repositorio ocupa 34,5 GB, por lo que descargar todos los niveles requiere espacio considerable en disco.
- Riesgo de alucinación y sesgos conocidos: no disponible en la información proporcionada.
- El paquete requiere código personalizado (`custom_code`) en transformers para el modelo base, lo que puede complicar la integración en pipelines estándar.

## Enlaces

- Hugging Face: https://huggingface.co/Soulfate24/LFM2.5-2.6B-DSpark-Paretrix
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Suite de cuantización Paretrix: https://huggingface.co/Soulfate24/Paretrix_Quantization_Suite
- Borrador DSpark original de rasyosef: https://huggingface.co/rasyosef/LFM3-1.7B-DSpark
- llama.cpp: https://github.com/ggml-org/llama.cpp
