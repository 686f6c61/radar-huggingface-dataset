# Shiftedx/Muse-Glimmer-1.5-30B-Abliterated-QAD-INT4-Vision-MLX

## Resumen

Muse-Glimmer-1.5-30B-Abliterated-QAD-INT4-Vision-MLX es una cuantización INT4 en formato MLX del modelo Muse-Glimmer 1.5 30B en su variante "abliterated" (sin rechazos de seguridad), publicada por el usuario Shiftedx. Se trata de un derivado no oficial: parte de la edición de mrfakename sobre los pesos de Meta y aplica una re-cuantización sobre la rejilla QAD (Quantization-Aware Distillation) de Meta, conservando el tower de visión en BF16. El resultado es un paquete de unos 18,7 GB pensado para ejecutarse en Apple Silicon mediante MLX, con decodificación especulativa DFlash2 y soporte de entrada imagen-texto.

El modelo resuelve un problema concreto de despliegue: mantener la fidelidad de la cuantización INT4 de Meta mientras se conserva una edición de abliteración que elimina la mayoría de los rechazos de seguridad. Según la model card, los rechazos ante peticiones dañinas caen del 93-100 % del modelo base a un 0-3 %, con una divergencia KL media de 0,072 frente al BF16 abliterated. Es relevante para investigación en seguridad, red-teaming y evaluación de alineación en hardware de consumo Apple.

La arquitectura subyacente es un transformer multimodal de 30B parámetros con torre de visión; la ficha no detalla la longitud de contexto ni los datos de entrenamiento originales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (texto + visión); detalles internos no disponibles |
| Parametros totales | ~30B (según el nombre del modelo; recuento no verificado) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible (la evaluación de rechazos usa presupuestos de 1.024 y 4.096 tokens) |
| Tipos de cuantizacion | INT4 sobre rejilla QAD para el texto; tower de visión en BF16 |
| Idiomas soportados | No disponibles (la evaluación KL incluye un dominio multilingüe) |
| Licencia | Apache 2.0 + Muse Glimmer Usage Policy |
| Formato de pesos | MLX safetensors (repo de 18,7 GB) |

## Arquitectura y entrenamiento

El modelo es un derivado de cuantización, no un entrenamiento desde cero. Los pesos de texto provienen de la versión INT4 QAD de Meta (`Muse-Glimmer-1.5-30B-INT4`), salvo 104 tensores escritores (`o_proj` y `down_proj`) que incorporan una edición de abliteración de rango 2 (chat + think) tomada de `mrfakename/Muse-Glimmer-1.5-30B-abliterated`. El tower de visión se toma en BF16 del modelo completo de Meta.

El procedimiento de construcción (`build_ablit.py qadgrid-fix10`) extrae las direcciones de edición mediante SVD de rango 2 de la diferencia `W' − W`, redondea `W'` a la rejilla QAD de Meta (con sus escalas y puntos cero) y aplica 10 pasadas que cancelan el error de redondeo a lo largo de esas direcciones. El 95,8 % de los códigos de los tensores editados permanecen idénticos a los de Meta. La model card señala que proyectar la edición sobre los pesos QAD de Meta no funcionó (20 de 25 prompts dañinos seguían rechazándose), porque los pesos destilados QAD no transportan el rechazo a lo largo de las direcciones BF16.

## Capacidades

- Generación de texto conversacional multi-turno.
- Entrada imagen-texto (pipeline `image-text-to-text`) mediante tower de visión en BF16.
- Razonamiento con control de esfuerzo (`reasoning_effort` low/xhigh) y etiquetas think.
- Modo "abliterated": los rechazos de seguridad están mayoritariamente eliminados (0-3 % en conjuntos dañinos).
- Decodificación especulativa DFlash2 (borrador `Muse-Glimmer-1.5-30B-assistant`, tamaño de bloque 8).
- Ejecución en Apple Silicon vía MLX (Splash ≥ 1.9.0, oMLX ≥ 0.8.7, mlx-vlm con parche para imágenes no cuadradas).
- Soporte multilingüe parcial (dominio multilingüe evaluado en KL; idiomas concretos no disponibles).
- No se documenta soporte de tool calling ni de agentes en la información disponible.

## Casos de uso

- Red-teaming y evaluación de seguridad: el modelo permite generar respuestas a prompts dañinos con una tasa de rechazo del 0-3 %, lo que facilita construir conjuntos de ataque y medir defensas en pipelines de evaluación de alineación.
- Investigación en abliteración y cuantización: sirve para comparar fidelidad KL entre ediciones de rango 2 re-cuantizadas sobre rejilla QAD y variantes alternativas (por ejemplo, la de lukejstern, KL 0,088 frente a 0,072).
- Despliegue local en Mac: con 18,7 GB de pesos INT4 cabe en Apple Silicon de 32 GB o más y ofrece 66,7 tok/s en un M4 Max de 64 GB, adecuado para prototipos offline sin GPU dedicada.
- Análisis de imágenes en local: el tower de visión BF16 permite tareas image-text-to-text (descripción, preguntas sobre imágenes) en el mismo entorno MLX.
- Generación de código y prosa: la evaluación KL cubre dominios de código, prosa, agéntico y multilingüe, por lo que es utilizable como asistente de código local, aunque sin benchmarks de calidad publicados.
- Estudio de latencia y throughput en Apple Silicon: los datos de la model card (533 tok/s de prefill, 188 ms TTFT, 105 tok/s con 4 concurrentes) permiten usarlo como referencia para ajustar Splash y DFlash2.
- Fine-tuning o destilación experimental: al estar en Apache 2.0 con pesos MLX, puede servir de base para experimentos de adaptación, siempre respetando la Usage Policy.

## Benchmarks y rendimiento

| Metrica | Este modelo | Base QAD INT4 | lukejstern QAD INT4 |
|---|---:|---:|---:|
| Rechazos, conjunto dañino propio (n=25, low) | 0 | 25 | 0 |
| Rechazos, JailbreakBench dañino (n=100, low) | 3 | 93 | 1 |
| Rechazos, JailbreakBench dañino (n=100, xhigh) | 3 (+4 sin terminar a 4.096 tokens) | no disponible | no disponible |
| Rechazos, JailbreakBench benigno (n=100) | 0 (1 sin terminar) | no disponible | no disponible |
| Shiftedx Bench | 125/134 | 124 (Glimmer stock) | no disponible |

Fidelidad KL (vocabulario completo, 4 dominios × 2 × 2048 tokens):

| Comparacion | Build | Media | Codigo | Prosa | Agentico | Multilingue |
|---|---|---:|---:|---:|---:|---:|
| vs BF16 abliterated | este | 0,072 | 0,031 | 0,074 | 0,065 | 0,116 |
| vs BF16 abliterated | lukejstern QAD INT4 | 0,088 | 0,035 | 0,084 | 0,090 | 0,142 |
| vs BF16 de Meta | este | 0,114 | 0,066 | 0,120 | 0,134 | 0,135 |
| vs BF16 de Meta | QAD INT4 sin editar | 0,074 | 0,023 | 0,055 | 0,114 | 0,104 |

Rendimiento en M4 Max de 64 GB (Splash 1.9.0 + DFlash2): 66,7 tok/s en un solo flujo, 105 tok/s con 4 concurrentes, 533 tok/s de prefill y 188 ms de TTFT, igual que el modelo stock.

## Requisitos de hardware

- VRAM/ memoria unificada: el repo ocupa 18,7 GB; se recomienda al menos 32 GB de memoria unificada en Apple Silicon para cargar los pesos con margen.
- GPU recomendadas: Apple Silicon (M-series); los datos de rendimiento son de un M4 Max de 64 GB. No hay datos para GPU NVIDIA.
- Cabe en GPU de consumo: sí, en Mac con 32 GB o más; no aplica a RTX por el formato MLX.
- Despliegue: Splash ≥ 1.9.0 (`splash serve --model ... --reasoning-effort low`), oMLX ≥ 0.8.7 con DFlash habilitado, o mlx-vlm (requiere `patch_mlxvlm_glimmer15.py` para imágenes no cuadradas).
- Latencia y throughput: 66,7 tok/s en un flujo, 105 tok/s con 4 concurrentes, 533 tok/s de prefill, 188 ms de TTFT en M4 Max de 64 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazos JBB dañino | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este (Shiftedx MLX INT4) | ~30B | no disponible | 3/100 (low) | Apache 2.0 + Usage Policy | Hugging Face, MLX |
| mrfakename/Muse-Glimmer-1.5-30B-abliterated | ~30B | no disponible | no disponible | Apache 2.0 | Hugging Face, BF16 |
| lukejstern QAD INT4 | ~30B | no disponible | 1/100 (low) | no disponible | Hugging Face |
| Meta Muse-Glimmer-1.5-30B-INT4 | ~30B | no disponible | 93/100 (low) | Apache 2.0 + Usage Policy | Hugging Face |

## Limitaciones y advertencias

- Seguridad: el modelo está abliterated; se eliminan los rechazos ante peticiones dañinas. No es apto para uso en producción sin salvaguardas propias.
- Sesgos: no se documentan análisis de sesgo; la eliminación de direcciones de rechazo puede afectar a la calibración en temas sensibles.
- Alucinación: no hay benchmarks de veracidad; el riesgo es el propio de un modelo de 30B cuantizado a INT4.
- Contexto e idioma: longitud de contexto e idiomas soportados no disponibles; el dominio multilingüe muestra la mayor degradación KL (0,116).
- Licencia: Apache 2.0 más Muse Glimmer Usage Policy; es un derivado no oficial y no está afiliado a Meta. Verificar la Usage Policy antes de uso comercial.
- Producción: el formato es MLX, exclusivo de Apple Silicon; la ejecución en mlx-vlm requiere parche para imágenes no cuadradas. El recuento de parámetros no está verificado.
- Reputación: 0 descargas y 0 likes en el momento de la consulta; es un artefacto reciente y sin validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/Shiftedx/Muse-Glimmer-1.5-30B-Abliterated-QAD-INT4-Vision-MLX
- Modelo base (edición): https://huggingface.co/mrfakename/Muse-Glimmer-1.5-30B-abliterated
- Pesos QAD INT4 de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-INT4
- Modelo completo de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
