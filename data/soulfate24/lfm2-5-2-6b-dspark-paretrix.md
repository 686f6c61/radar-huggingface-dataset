# Soulfate24/LFM2.5-2.6B-DSpark-Paretrix

## Resumen

LFM2.5-2.6B-DSpark-Paretrix es un empaquetado de cuantizaciones GGUF híbridas del modelo LiquidAI/LFM3-1.7B, publicado por el usuario Soulfate24 bajo el paraguas de la suite Paretrix. No se trata de un modelo entrenado desde cero, sino de una familia de variantes cuantizadas (de Q8_0 hasta configuraciones de ~738 MiB) planificadas de forma empírica y consciente de activaciones, tensor a tensor, para maximizar la fidelidad respecto a los logits en BF16 con el menor peso posible.

El paquete incluye además dos drafts de decodificación especulativa en formato GGUF: el draft oficial de LiquidAI (LFM3-1.7B-DSpark, 223 MiB) y un draft Lite entrenado a partir del de rasyosef (142 MiB), ambos cuantizados con el esquema Paretrix-Balanced. Con ello se busca acelerar la inferencia en llama.cpp sobre hardware de gama de consumo, con speedups medidos de ×1.62 a ×1.87 sobre el modelo objetivo en una RTX 4060 de 8 GB.

Su relevancia actual radica en que ofrece, para un modelo pequeño de la familia Liquid (orientado a edge), una escalera coherente de cuantizaciones con métricas de calidad explícitas (PPL, KLD, RMS Δp, top-p) y una regla de selección reproducible ("la rung recomendada"), lo que facilita escoger un trade-off peso/calidad sin recurrir a pruebas ad hoc.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida de la familia Liquid (LFM3); detalles de capas no disponibles |
| Parametros totales | 1.728.801.600 (~1,73 B) según metadatos del Hub; el nombre del repo indica 2.6B pero no se detalla su origen |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible (el benchmark del draft usa contexto de 16.384 tokens con `-c 16384`) |
| Tipos de cuantizacion | GGUF: Q8_0, Q6_K-imx, Q5_K_M-imx, IQ4_XS-imx, IQ3_M-imx y rungs propietarios Paretrix (Fidelity-48pc, Precision-42pc, Quality-36pc, Compact-33pc, Mini-30pc, Nano-27pc, Pico-24pc, Femto-21pc); drafts en BF16 y Paretrix-Balanced |
| Idiomas soportados | en, ar, zh, fr, de, it, ja, ko, pt, es, vi, th, id, hi, ru, pl (16 idiomas) |
| Licencia | lfm1.0 (etiquetada como `other`, con `license_name: lfm1.0`) |
| Formato de pesos | GGUF (repo también etiquetado con transformers y custom_code); repo total 34,7 GB |

## Arquitectura y entrenamiento

El modelo subyacente es LiquidAI/LFM3-1.7B, un modelo de lenguaje de la familia Liquid orientado a despliegue en edge y conversación, con 1.728.801.600 parámetros según los metadatos del Hub. La model card no detalla la composición interna de capas (atención, SSM o mezcla), el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO; únicamente se indica que el pipeline es `text-generation` y que el modelo es conversacional.

La innovación técnica principal de este repo es el esquema de cuantización Paretrix: en lugar de aplicar una única familia de bits a toda la red, se parte de cuatro bases (Q8_0, Q6_K-imx, IQ4_XS-imx y Q4_K-pure) y, para cada clase de tensor, se mide el efecto de moverla a cada tipo frente a los logits BF16; después un problema de mochila exacto planifica cada rung y un duelo al régimen de veredicto (ctx 4096×7) decide si el plan sustituye al campeón. El repo incluye además soporte de decodificación especulativa con drafts DSpark (`--spec-type draft-dspark`, `--spec-draft-n-max 5`), y un draft Lite (142 MiB) entrenado por el autor con `16_dspark-generator.py` sobre respuestas del propio modelo, con readout sobre los 32.768 tokens más frecuentes (`d2t`).

## Capacidades

- Generación de texto conversacional multilingüe en 16 idiomas (en, ar, zh, fr, de, it, ja, ko, pt, es, vi, th, id, hi, ru, pl).
- Inferencia en llama.cpp con soporte de decodificación especulativa mediante drafts DSpark.
- Despliegue con varias cuantizaciones desde ~738 MiB hasta ~1.761 MiB, permitiendo ajustar peso y fidelidad.
- Compatible con la librería transformers (etiqueta `transformers` y `custom_code`).
- Endpoints compatibles según la etiqueta `endpoints_compatible`.
- No se documentan en la información disponible capacidades de tool calling, function calling, agentes, visión, audio ni modo thinking.
- No se documentan resultados de razonamiento matemático ni generación de código.

## Casos de uso

- Despliegue en dispositivos edge o portátiles con poca VRAM: usar la rung Nano-27pc (927 MiB) o Pico-24pc (832 MiB) permite ejecutar el modelo en GPUs de gama baja o CPU con llama.cpp, a cambio de un KLD de 0,1075 y 0,2013 respectivamente.
- Asistentes conversacionales multilingües en local: el modelo cubre 16 idiomas, por lo que puede atender conversaciones en español, árabe, chino o hindi sin cambiar de checkpoint, usando la rung Quality-36pc (1.209 MiB) como equilibrio recomendado.
- Aceleración de inferencia en producción con decodificación especulativa: combinando el objetivo Quality-36pc con `dspark-lite32K-Paretrix-Balanced.gguf` se obtienen ×1.64 de speedup a KV q8_0 y ×1.87 a KV q5_1 en una RTX 4060 8 GB, útil para servir más peticiones por segundo con el mismo hardware.
- Prototipado rápido de aplicaciones LLM en estaciones de trabajo: cargar la rung Q8_0 (1.761 MiB, +0,0329 ΔPPL) permite validar prompts y plantillas de chat antes de pasar a cuantizaciones más agresivas sin cambiar de modelo base.
- Evaluación comparativa de cuantizaciones en investigación: la escalera Paretrix con métricas PPL, KLD, RMS Δp y top-p documentadas permite reproducir estudios sobre el impacto de la cuantización híbrida frente a esquemas uniformes.
- Servido con llama-server en pipelines internos: el repo incluye comandos de ejemplo con `llama-server -m ... -md ... --spec-type draft-dspark`, lo que facilita integrar el modelo en servicios HTTP locales compatibles con endpoints.
- Experimentación con drafts especulativos: el draft Lite (142 MiB, entrenado sobre respuestas del propio modelo) permite probar configuraciones de decodificación especulativa con menos memoria que el draft oficial (223 MiB).

## Benchmarks y rendimiento

La model card publica métricas de cuantización (PPL, ΔPPL, KLD, RMS Δp, top-p) frente a la referencia BF16, no benchmarks estándar de tareas (MMLU, HumanEval, GSM8K). Se muestra la tabla tal como aparece en la información disponible:

| Modelo | MiB | PPL | ΔPPL | KLD | RMS Δp | top-p | Pareto |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | :--- |
| Q8_0 (stock) | 1761 | 21.4793 | +0.0329 | 0.0037 | 1.19% | 97.3% | ★ |
| Fidelity-48pc | 1591 | 21.5766 | +0.1302 | 0.0061 | 1.65% | 96.4% | ★ |
| Precision-42pc | 1395 | 21.3425† | −0.1038 | 0.0102 | 2.15% | 95.0% | ★ |
| Q6_K-imx (stock) | 1362 | 21.1512† | −0.2952 | 0.0124 | 2.41% | 94.9% | ★ |
| Quality-36pc (recomendada) | 1209 | 21.1617† | −0.2847 | 0.0261 | 3.48% | 92.4% | ★ |
| Q5_K_M-imx (stock) | 1200 | 20.6560† | −0.7904 | 0.0395 | 4.24% | 90.8% | ★ |
| Compact-33pc | 1115 | 21.2737† | −0.1727 | 0.0465 | 4.54% | 89.9% | ★ |
| Mini-30pc | 1020 | 21.9163 | +0.4699 | 0.0781 | 5.75% | 86.8% | ★ |
| IQ4_XS-imx (stock) | 957 | 22.6938 | +1.2475 | 0.1512 | 8.37% | 81.5% | < Nano-27pc |
| Nano-27pc | 927 | 21.1201† | −0.3262 | 0.1075 | 6.97% | 84.1% | ★ |
| Pico-24pc | 832 | 24.0923 | +2.6459 | 0.2013 | 9.79% | 78.7% | ★ |
| IQ3_M-imx (stock) | 829 | 21.1740† | −0.2723 | 0.2820 | 11.40% | 75.6% | ★ |
| Femto-21pc | 738 | 24.5435 | +3.0972 | 0.3199 | 12.28% | 73.0% | ★ |

Rendimiento de decodificación especulativa (objetivo Precision-42pc, draft KV q8_0, build 13415, prefijo de 16.000 tokens, `-c 16384`, plantilla de chat en cada prueba, `--spec-draft-n-max 5`, RTX 4060 8 GB):

| Objetivo | Draft | Modulo | KV q8_0 | KV q5_1 |
| :--- | :--- | ---: | ---: | ---: |
| LFM3-1.7B Precision-42pc | official draft | 223 MiB | 204,7 t/s · ×1,62 | 182,4 t/s · ×1,74 |
| LFM3-1.7B Precision-42pc | dspark-lite32K (entrenado desde rasyosef) | 142 MiB | 206,8 t/s · ×1,64 | 196,8 t/s · ×1,87 |

No se han publicado resultados de benchmarks estándar de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: entre ~738 MiB (Femto-21pc) y ~1.761 MiB (Q8_0) para los pesos GGUF; hay que añadir la caché KV, configurable en q8_0 o q5_1 según la card.
- Rungs recomendadas por equilibrio: Quality-36pc (1.209 MiB, KLD 0,0261) y Precision-42pc (1.395 MiB, KLD 0,0102).
- GPU recomendadas: los datos de la card están medidos en una NVIDIA RTX 4060 de 8 GB, lo que indica que el modelo cabe holgadamente en GPUs consumer (RTX 3060, RTX 4060, RTX 4070, etc.). No hay datos específicos para A100 o H100 en la información disponible.
- Cabe en GPU consumer de 8 GB sin problema incluso con la rung Q8_0 y caché KV en q8_0; con rungs por debajo de 1 GB puede ejecutarse también en GPUs de 4 GB o en CPU.
- Opciones de despliegue: llama.cpp / llama-server (build 13415 recomendado en la card, con PR #31802 y PR #34380), gguf-py; etiqueta `transformers` para carga en Python. No se documenta soporte explícito de vLLM, Ollama ni TGI.
- Latencia y throughput: 204,7 t/s (×1,62) o 206,8 t/s (×1,64) con draft oficial o Lite respectivamente a KV q8_0 en RTX 4060 8 GB; a KV q5_1, 182,4 t/s (×1,74) y 196,8 t/s (×1,87). El rendimiento del objetivo sin draft no se cuantifica en la card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM2.5-2.6B-DSpark-Paretrix (este repo) | ~1,73 B (metadatos) | No disponible | Rungs Paretrix con KLD entre 0,0037 y 0,3199 | lfm1.0 | GGUF en Hugging Face |
| LiquidAI/LFM3-1.7B (base) | ~1,73 B | No disponible | Referencia BF16 del repo | lfm1.0 | Hugging Face |
| LiquidAI/LFM3-1.7B-DSpark (draft oficial) | No disponible (223 MiB en GGUF) | No disponible | Draft para decodificación especulativa | lfm1.0 | Hugging Face |
| rasyosef/LFM3-1.7B-DSpark | No disponible | No disponible | Draft base del Lite entrenado por el autor | Apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks comparativos frente a otros modelos de tamaño similar (por ejemplo, Qwen2.5-1.5B o Llama-3.2-1B) en la información proporcionada.

## Limitaciones y advertencias

- Este repo no es un modelo entrenado: es un conjunto de cuantizaciones GGUF derivadas de LiquidAI/LFM3-1.7B con relación `quantized`. Cualquier limitación del modelo base se hereda.
- El nombre del repo indica "2.6B" pero los metadatos del Hub declaran 1.728.801.600 parámetros; conviene verificar antes de dimensionar despliegues.
- El modelo base solo está documentado como conversacional; no hay evidencia en la información disponible de capacidades de tool calling, agentes, visión, código o matemáticas.
- Licencia lfm1.0 etiquetada como `other`: antes de uso comercial es necesario revisar el archivo LICENSE del repo. El draft Lite deriva de rasyosef/LFM3-1.7B-DSpark (Apache-2.0), pero el repo principal mantiene lfm1.0.
- Riesgo de alucinación: no se documentan medidas de mitigación; modelos de ~1,7 B tienden a alucinar más que modelos de mayor escala.
- Las rungs muy comprimidas (Pico-24pc, Femto-21pc) muestran degradaciones notables: ΔPPL de +2,65 y +3,10, y KLD de 0,2013 y 0,3199, con top-p cayendo hasta 78,7 % y 73,0 %. No son adecuadas para tareas sensibles a la fidelidad.
- El benchmark de speedup se midió sobre un único hardware (RTX 4060 8 GB) y con una barrida por celda (dos para el Lite); las cifras pueden variar en otras GPUs o builds.
- El contexto máximo no está declarado; el dato de 32.768 tokens aparece asociado al `d2t` del draft Lite, no como ventana oficial del modelo.
- El tamaño del repo (34,7 GB) es muy superior al de un único GGUF; conviene descargar solo los archivos de la rung deseada.

## Enlaces

- Repo Hugging Face: https://huggingface.co/Soulfate24/LFM2.5-2.6B-DSpark-Paretrix
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Draft oficial de LiquidAI: https://huggingface.co/LiquidAI/LFM3-1.7B-DSpark
- Draft de comunidad (rasyosef, Apache-2.0): https://huggingface.co/rasyosef/LFM3-1.7B-DSpark
- Suite de cuantización Paretrix: https://huggingface.co/Soulfate24/Paretrix_Quantization_Suite
- Repositorio de llama.cpp: https://github.com/ggml-org/llama.cpp
