# tattrongvu/Jeffan-27B-1211-NVFP4

## Resumen

Jeffan-27B-1211-NVFP4 es una versión cuantizada a NVFP4 del modelo Jeffan-27B-1211, desarrollado por el usuario tattrongvu sobre Qwen/Qwen3.8-27B. No es un modelo generativo al uso: es un modelo de clasificación de texto orientado a la toma de decisiones estructurada, que recibe un estado y un conjunto de preguntas de opción múltiple y devuelve, en un único forward pass, una probabilidad para cada opción. El modelo no genera texto; lee las respuestas directamente de los logits de `lm_head`.

La relevancia de esta variante concreta es la eficiencia: la cuantización NVFP4 W4A4 reduce los pesos de 50,1 GiB a 17,8 GiB y multiplica por 3,1 el throughput en una única GPU RTX PRO 6000 Blackwell, con una pérdida de solo 0,35 puntos en el índice público Jev Decision Index 0.3 respecto al modelo base. Aunque el nombre comercial indica "27B", los safetensors reales suman 14.732.516.864 parámetros (unos 14,7 mil millones), dato que conviene tener en cuenta frente a la nomenclatura del repositorio.

La arquitectura subyacente es un transformer híbrido con capas de atención completa y capas Gated DeltaNet (atención lineal), heredada de Qwen3.8. La cuantización afecta a las 400 proyecciones del decoder, manteniendo en BF16 el `lm_head`, los embeddings, las proyecciones `in_proj_a/b`, la `conv1d` y las normas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido (atención completa + Gated DeltaNet), derivado de Qwen3.8 |
| Parametros totales | 14.732.516.864 (según safetensors) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | NVFP4 W4A4 (valores FP4 E2M1 en bloques de 16, escalas de bloque FP8 E4M3, escala global FP32 por tensor); pesos base en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato NVFP4 de ModelOpt), para vLLM |

## Arquitectura y entrenamiento

El modelo base Jeffan-27B-1211 se construye sobre Qwen/Qwen3.8-27B y conserva su arquitectura híbrida: capas de atención completa que, con el override `is_causal: false`, leen el prompt en ambas direcciones, y capas Gated DeltaNet con proyecciones `in_proj_qkv`, `in_proj_z`, `out_proj`, `in_proj_a/b` y `conv1d`. El readout de decisiones se obtiene de los logits de `lm_head`, que se mantiene en BF16 precisamente por ser la fuente de las probabilidades.

La cuantización se realizó con NVIDIA Model Optimizer 0.48.0 aplicando NVFP4 a las 400 proyecciones del decoder (atención `q/k/v/o_proj`, Gated DeltaNet y MLP `gate/up/down_proj`), con escalas de peso Local-Hessian por bloque, calibración por capas y batch size 1 sobre 512 prompts de decisión en el layout propio del modelo. No se dispone de información sobre el volumen de tokens de entrenamiento del modelo base, la composición del dataset ni si hubo fases de RLHF o DPO.

## Capacidades

- Toma de decisiones estructurada: recibe un estado y preguntas de opción múltiple (hasta 255 opciones codificadas como `A`, `B`, …) y devuelve una probabilidad por opción en un solo forward pass.
- Clasificación de texto con probabilidades calibradas, sin generación de tokens.
- Soporte de tres tipos de pregunta en el endpoint `/v1/systemone`: `choice`, `noul` y `score`.
- Compatibilidad con la OpenAI Decisions API mediante `/v1/decisions` y `client.decisions.create`.
- Inferencia exclusiva en vLLM mediante el plugin `jeffan_vdec`, que implementa la estrategia de lectura del modelo base.
- Capacidades multilingües: no disponible.
- No soporta tool calling generativo, agentes multi-paso ni modos de razonamiento extendido, al no ser un modelo generativo.

## Casos de uso

- Enrutamiento de decisiones en pipelines de producción: dado un estado del sistema y un conjunto de acciones posibles, el modelo devuelve la probabilidad de cada una en una sola pasada, lo que permite umbrales de confianza y lógica de fallback.
- Clasificación de tickets o incidencias con etiquetas múltiples: se formula cada categoría como una opción y se leen las probabilidades directamente de los logits, sin necesidad de parsear texto generado.
- Evaluación automática de respuestas de opción múltiple: útil para construir arneses de evaluación tipo benchmark (el propio autor lo usa con el Jev Decision Index 0.3 sobre 140.178 peticiones).
- Sistemas de recomendación con opciones discretas: selección entre candidatos predefinidos (productos, rutas, configuraciones) con una puntuación probabilística por candidato.
- Despliegue de alta concurrencia en una sola GPU: con 12,38 peticiones/s de pico y 47 ms de latencia mediana en una RTX PRO 6000 Blackwell, es adecuado para servicios con muchas decisiones cortas por segundo.
- Moderación o filtrado por categorías: clasificación de contenido en un conjunto cerrado de etiquetas con salida probabilística, aprovechando el menor consumo de VRAM (17,8 GiB de pesos) frente al modelo BF16.
- Investigación en calibración de modelos de decisión: la variante NVFP4 permite reproducir el índice público con 2,4 veces menos horas de GPU que la versión BF16.

## Benchmarks y rendimiento

Resultados del Jev Decision Index 0.3 (suite pública completa, 140.178 peticiones puntuadas):

| Modelo | Índice público | Cambio | Raw | Knowledge | Language | Retrieval | Tools | Arts |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Jeffan-27B-1211, publicado (motor Decision Index) | 73,39 | — | 79,65 | 62,45 | 75,29 | 76,12 | 89,46 | 61,87 |
| Jeffan-27B-1211, vLLM (RTX PRO 6000) | 73,32 | −0,10% | 79,59 | 62,41 | 75,15 | 76,07 | 89,35 | 62,03 |
| Jeffan-27B-1211-NVFP4, vLLM (RTX PRO 6000) | 72,97 | −0,57% | 79,36 | 61,93 | 74,81 | 75,54 | 89,36 | 61,69 |

La cuantización sola cuesta 0,35 puntos de índice público (intervalo del 95%: −0,58 a −0,17, bootstrap pareado con 200 remuestreos). La pérdida se concentra en Retrieval (−0,53) y Knowledge (−0,48); Tools no cambia.

Rendimiento en una RTX PRO 6000 Blackwell (vLLM 0.33.0, `--max-cudagraph-capture-size 2048`, NVFP4 con `--gpu-memory-utilization 0.85`, 710 peticiones):

| Métrica | Jeffan-27B-1211 (BF16) | Jeffan-27B-1211-NVFP4 |
|---|---:|---:|
| Peticiones/s de pico | 3,95 | 12,38 |
| Latencia mediana (una petición) | 80 ms | 47 ms |
| Pesos en GPU | 50,1 GiB | 17,8 GiB |
| Espacio de KV-cache | 24,7 GiB | 51,6 GiB |

En la suite pública completa, el paquete NVFP4 necesitó 2,4 veces menos horas de GPU que BF16 con los mismos ajustes de servidor.

## Requisitos de hardware

- VRAM estimada: 17,8 GiB solo de pesos; con `--gpu-memory-utilization 0.85` en una GPU de 96 GB quedan 51,6 GiB para KV-cache.
- GPU recomendadas: NVIDIA Blackwell con tensor cores FP4 (RTX PRO 6000 Blackwell Server Edition, 96 GB, es la plataforma medida). Las GPU sin soporte FP4 nativo no pueden ejecutar esta cuantización.
- GPU de consumo: no disponible; el requisito de tensor cores FP4 de Blackwell limita el despliegue a esa generación.
- Despliegue: exclusivamente vLLM (0.33.0 o builds main recientes), con el plugin `inference/vllm_decisions/` en `PYTHONPATH` y `JEFFAN_VDEC=1`. Transformers no puede ejecutar el checkpoint.
- Overrides necesarios: `--hf-overrides '{"is_causal": false}'`; en Blackwell usar `--attention-backend FLASH_ATTN`. Prefix caching y chunked prefill deben estar desactivados.
- Latencia y throughput: 47 ms de latencia mediana con una petición a la vez y 12,38 peticiones/s de pico en la configuración medida.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Índice público (JDI 0.3) | Pesos en GPU | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| Jeffan-27B-1211-NVFP4 | 14,7 B | No disponible | 72,97 | 17,8 GiB | Apache 2.0 | Hugging Face |
| Jeffan-27B-1211 (BF16) | No disponible (base del anterior) | No disponible | 73,32 (en vLLM) | 50,1 GiB | Apache 2.0 | Hugging Face |
| Jeffan-9B-1211 | No disponible | No disponible | No disponible | No disponible | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.8-27B (modelo base original) | No disponible | No disponible | No disponible (no es un modelo de decisión) | No disponible | No disponible | Hugging Face |

No se dispone de resultados de benchmarks de modelos de decisión comparables de otros autores en la información proporcionada.

## Limitaciones y advertencias

- Solo funciona en vLLM con el plugin `jeffan_vdec`; el stock de vLLM devuelve HTTP 501 para esta arquitectura y transformers no carga el checkpoint.
- Requiere GPU NVIDIA Blackwell con tensor cores FP4; no es desplegable en generaciones anteriores.
- La cuantización NVFP4 introduce una degradación medible de 0,35 puntos de índice público, concentrada en Retrieval y Knowledge.
- El modelo no genera texto: no sirve para tareas generativas, tool calling ni razonamiento multi-paso; su salida es siempre un vector de probabilidades sobre opciones predefinidas.
- Prefix caching y chunked prefill están desactivados por el override `is_causal: false`, lo que limita la optimización de prompts largos y repetidos.
- El resultado del índice no es un resultado oficial de leaderboard; procede de la evaluación del propio autor.
- Idiomas soportados no documentados; no hay garantías de comportamiento multilingüe.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí existe riesgo de calibración deficiente en dominios alejados de los 512 prompts de calibración.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.8-27B del que deriva.
- El nombre "27B" del repositorio no coincide con los 14,7 mil millones de parámetros reales de los safetensors; dimensionar el hardware según el dato real.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tattrongvu/Jeffan-27B-1211-NVFP4
- Modelo base: https://huggingface.co/tattrongvu/Jeffan-27B-1211
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen3.8-27B
- Modelo relacionado Jeffan-9B-1211: https://huggingface.co/tattrongvu/Jeffan-9B-1211
- NVIDIA Model Optimizer: https://github.com/NVIDIA/Model-Optimizer
