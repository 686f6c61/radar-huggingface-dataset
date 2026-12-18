# sh0wie/NemoChonk-Nano-95B-A7B-Preview-Q6-MXFP4-MTP-MLX

## Resumen

NemoChonk-Nano-95B-A7B-Preview-Q6-MXFP4-MTP-MLX es una build pre-cuantizada en formato MLX del modelo mistralai/NemoChonk-Nano-95B-A7B-Preview, publicada por el usuario sh0wie para su ejecución en Apple Silicon mediante `mlx-lm` y `oMLX`. El modelo base es un transformer de tipo Mixture-of-Experts (MoE) de 95,2B parámetros totales con 6,7B activos, 512 expertos enrutados y 10 activos por token, e incorpora pesos nativos de Multi-Token Prediction (MTP) para decodificación especulativa.

La particularidad de esta build es que cuantiza únicamente el tronco denso a 6 bits afines (`group_size=64`), manteniendo intactos al 100% los expertos MoE en MXFP4 nativo, los routers en precisión completa y la capa MTP. Según el autor, esto reduce el ancho de banda activo de decodificación a 4,51 GB/token (un 53% menos que la versión BF16) y permite alcanzar entre 76,8 y 79,0 tok/s de mediana en decodificación de un solo flujo sobre un Apple M4 Max de 128 GB.

Es relevante porque demuestra una estrategia de cuantización selectiva específica para MoE: en este modelo, los 512 expertos enrutados representan el 90% del tamaño del archivo pero solo el 17% del ancho de banda activo por token, mientras que el tronco denso (10% del archivo) consume el 80% de los bytes leídos en cada paso de decodificación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con capas recurrentes GDP y atención DSA; incluye capa nativa MTP |
| Parametros totales | 95,2B |
| Parametros activos | 6,7B (512 expertos enrutados, 10 activos por token) |
| Longitud de contexto | No disponible (la model card menciona un `lm_head` de 262k, sin confirmar longitud de contexto) |
| Tipos de cuantizacion | Tronco denso: 6-bit affine (`group_size=64`); expertos MoE: MXFP4 nativo (`group_size=32, bits=4`); routers y normas sin cuantizar |
| Idiomas soportados | en, fr, de, es, pt, it, ja, ko, ru, zh |
| Licencia | Mistral 5 Ecosystem Open-Weight License |
| Formato de pesos | safetensors (MLX), 11 shards, 50,12 GiB en disco |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de 95,2B parámetros totales y 6,7B activos. Según la model card, la arquitectura combina 31 capas recurrentes GDP, 9 capas de atención DSA, expertos compartidos, 4 capas FFN densas y un `lm_head` de 262k entradas. Los 512 expertos enrutados se activan en grupos de 10 por token y ya vienen en MXFP4 nativo desde el modelo original. La build incluye además los pesos nativos de MTP con profundidad 3 (`mtp.*`), que permiten decodificación especulativa tanto en MLX como en `llama.cpp`.

Esta build concreta no ha sido reentrenada: es una cuantización selectiva del modelo base. El autor justifica la estrategia porque el tronco denso representa solo el 10% del tamaño en disco pero consume el 80% de los bytes activos leídos en cada paso de decodificación, de modo que cuantizarlo a 6 bits reduce el ancho de banda sin doble-cuantizar los expertos MoE. La model card no proporciona datos sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO en el modelo original.

## Capacidades

- Generación de texto en diez idiomas (en, fr, de, es, pt, it, ja, ko, ru, zh).
- Razonamiento con modo thinking: la model card menciona etiquetas think que el modelo puede consumir dentro del presupuesto de tokens.
- Soporte de tool calling / function calling (la model card indica "text and tool-calling weights only").
- Decodificación especulativa mediante MTP nativo con profundidad 3.
- No incluye codificador de visión: los pesos de visión se han omitido en esta build.
- No se mencionan capacidades de audio.

## Casos de uso

- Inferencia local en Apple Silicon: el modelo está pensado para ejecutarse con `mlx-lm` u `oMLX` en Macs con 64 GB o más de memoria unificada, aprovechando la cuantización selectiva para reducir el ancho de banda activo a 4,51 GB/token.
- Asistentes de programación en local: la model card reporta pruebas con sondas de código deterministas (`temperature=0`, `reasoning_effort=low`) y una "coding canary" que pasa 4 de 5 casos, lo que lo hace adecuado para tareas de generación de código de un solo flujo en estación de trabajo.
- Agentes con tool calling: al soportar function calling y decodificación especulativa MTP, puede integrarse en flujos de agente de varios pasos en local, aunque la model card advierte que en turnos acotados el modelo puede consumir el presupuesto completo dentro de las etiquetas think.
- Procesamiento multilingüe en local: cubre diez idiomas, útil para traducción, resumen o atención al cliente en entornos sin conexión a la nube.
- Evaluación e investigación de cuantización MoE: sirve como referencia reproducible para estudiar el impacto de cuantizar solo el tronco denso frente a cuantizar todo el modelo, con comparativas publicadas para Q8, Q6 y Q4.
- Despliegue en Mac de sobremesa o portátil de gama alta: con 50,13 GiB de pesos activos en RAM y un pico medido de 53,3 a 54,1 GiB, encaja en equipos de 64 GB (ajustado) y de 96/128 GB.

## Benchmarks y rendimiento

Los datos disponibles son mediciones del autor sobre Apple M4 Max (128 GB, 546 GB/s) con `mtp=3` y sondas de código deterministas, no benchmarks estándar como MMLU o HumanEval.

| Metrica | Esta build (Q6 MLX) | BF16 stock (MLX) |
|---|---:|---:|
| Pesos en disco (11 shards) | 50,12 GiB | 59,0 GiB |
| Pesos activos en RAM | 50,13 GiB | 55,68 GiB |
| Pico de memoria MLX (`mtp=3`) | 53,3 a 54,1 GiB | 58,79 GiB |
| Bytes activos leídos por token | 4,51 GB/tok (-53%) | 9,61 GB/tok |
| Decodificación mediana (un flujo) | 76,8 a 79,0 tok/s (en caliente) | 49,27 tok/s |
| Decodificación pico (un flujo) | 85,44 tok/s | 56,07 tok/s |
| Coding canary | 4/5 (pasa `utf8`) | 4/5 |

Comparativa de cuantizaciones del tronco publicada por el autor (M4 Max, `mtp=3`):

| Cuantización del tronco | RAM activa | Mediana | Pico |
|---|---:|---:|---:|
| bf16 stock | 55,68 GiB | 49,27 tok/s | 56,07 tok/s |
| Q8 MLX | 51,25 GiB | 68,27 tok/s | 77,14 tok/s |
| Q6 MLX | 50,13 GiB | 76,8 a 79,0 tok/s | 85,44 tok/s |
| Q4 MLX | 48,96 GiB | 81,44 tok/s | 96,23 tok/s |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- RAM/VRAM estimada: 50,13 GiB de pesos activos y pico medido de 53,3 a 54,1 GiB en MLX con `mtp=3`.
- Hardware objetivo: Apple Silicon con memoria unificada; el autor lo sitúa como punto de equilibrio de alta precisión para equipos de 64 GB (ajustado) y de 96/128 GB.
- Medición de referencia: Apple M4 Max de 128 GB con 546 GB/s de ancho de memoria.
- No cabe en GPUs consumer de 24 GB ni en configuraciones estándar de CUDA; para CUDA o `llama.cpp` el autor remite a builds GGUF compañeras de la misma colección.
- Despliegue: `mlx-lm` con soporte `nemochonk` o `oMLX` con parches de `nemochonk` y MTP nativo. La carga se realiza con `mlx_lm.utils.load_model` y la metadata de cuantización mixta está declarada en `config.json`.
- Rendimiento: 76,8 a 79,0 tok/s de mediana y hasta 85,44 tok/s de pico en un solo flujo; el autor menciona que las builds GGUF permiten servir de 4 a 8 carriles concurrentes hasta 100,4 tok/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-Q6-MXFP4-MTP-MLX (esta build) | 95,2B totales / 6,7B activos | No disponible | Mistral 5 Ecosystem Open-Weight License | Hugging Face, formato MLX |
| NemoChonk-Nano-95B-A7B-Preview-Q8-MXFP4-MTP-MLX | 95,2B / 6,7B | No disponible | Mistral 5 Ecosystem Open-Weight License | Hugging Face, formato MLX |
| NemoChonk-Nano-95B-A7B-Preview-Q4-MXFP4-MTP-MLX | 95,2B / 6,7B | No disponible | Mistral 5 Ecosystem Open-Weight License | Hugging Face, formato MLX |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (base, BF16) | 95,2B / 6,7B | No disponible | Mistral 5 Ecosystem Open-Weight License | Hugging Face, safetensors |

Las tres builds cuantizadas comparten arquitectura, licencia y base; difieren en precisión del tronco y en rendimiento medido (Q4 es la más rápida con 81,44 tok/s de mediana, Q6 ofrece mejor equilibrio y Q8 es la más conservadora). No se dispone de datos para comparar con modelos de otros fabricantes.

## Limitaciones y advertencias

- Las mediciones de velocidad proceden de una única máquina (Apple M4 Max, 128 GB) y de sondas de código deterministas, por lo que no son extrapolables a otros equipos.
- Solo incluye pesos de texto y tool calling; los pesos del codificador de visión se han omitido.
- En turnos de código acotados (`max_tokens=1536` o `2048`), el modelo puede consumir todo el presupuesto dentro de las etiquetas think; el autor recomienda reservar aproximadamente la mitad de `max_tokens` para la implementación.
- La licencia Mistral 5 Ecosystem Open-Weight License impone condiciones de uso comercial que deben revisarse en el `LICENSE.md` antes de desplegar en producción.
- No se han publicado datos sobre sesgos, tasas de alucinación ni evaluación estándar de calidad.
- La longitud de contexto no está documentada en la información disponible.
- Requiere versiones de `mlx-lm` u `oMLX` con soporte `nemochonk` y MTP; sin esos parches la carga no funciona.
- El recuento de parámetros indicado por la plataforma es "sin verificar"; no debe usarse para inferir tamaño de pesos ni VRAM.

## Enlaces

- Hugging Face: https://huggingface.co/sh0wie/NemoChonk-Nano-95B-A7B-Preview-Q6-MXFP4-MTP-MLX
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Build Q8 MLX: https://huggingface.co/sh0wie/NemoChonk-Nano-95B-A7B-Preview-Q8-MXFP4-MTP-MLX
- Build Q4 MLX: https://huggingface.co/sh0wie/NemoChonk-Nano-95B-A7B-Preview-Q4-MXFP4-MTP-MLX
