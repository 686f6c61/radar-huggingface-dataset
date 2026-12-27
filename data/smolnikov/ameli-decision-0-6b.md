# smolnikov/Ameli-Decision-0.6B

## Resumen

Ameli-Decision-0.6B es un modelo de clasificación zero-shot y extracción de características desarrollado por Smolnikov Research (Kirill Smolnikov) sobre el modelo base `vllm-sr/d3-edge`, a su vez derivado de `Qwen/Qwen3.5-0.8B`. No es un modelo generativo: en una sola pasada hacia delante (zero text generation) devuelve probabilidades calibradas para un conjunto de opciones y preguntas tipadas (`choice`, `noul` sí/no, `score`) a partir de un estado en texto o JSON, opcionalmente acompañado de imágenes o vídeos.

Con 594.321.600 parámetros (≈0,59B), arquitectura de 12 capas y torres de visión y vídeo congeladas, está orientado a tareas de decisión rápida: enrutado de agentes, evaluación de esfuerzo, clasificación de dominio y riesgo, defensa frente a inyección indirecta de prompts y filtrado de spam en formularios de contacto. Soporta ruso, inglés y kazajo.

Su relevancia radica en el coste: latencia de 31,11 ms p50 y 32,29 ms p95 en una GPU L4 sin kernels opcionales (`flash-linear-attention`, `causal-conv1d`), con licencia Apache-2.0 y pesos en safetensors. La versión v1.1 reporta una media macro de 90,88 % en el conjunto de enrutado de agentes, frente al 68,89 % del modelo base en zero-shot.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | `Qwen3_5Model` de 12 capas con atención no causal completa (`noncausal_full_attention` mediante `d3_runtime.PromptEncoder`), torres de visión y vídeo congeladas y `readout` de 255 vías |
| Parámetros totales | 594.321.600 (≈0,59B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (los pesos publicados son FP32 tras el ajuste fino); compatible con safetensors y accelerate |
| Idiomas soportados | Ruso (ru), inglés (en), kazajo (kk) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (shard único `model-00001-of-00001.safetensors` + `readout.safetensors`), con `MODEL_MANIFEST.json` y hashes SHA-256 |

## Arquitectura y entrenamiento

El modelo parte de `vllm-sr/d3-edge`, un `Qwen3_5Model` de 12 capas con atención no causal completa implementada mediante el `PromptEncoder` de `d3_runtime`, más un módulo `readout.safetensors` de 255 vías. Las torres de visión y vídeo del modelo base se mantienen intactas y congeladas al 100 %. En lugar de generar texto, el modelo ejecuta una única pasada hacia delante y produce distribuciones de probabilidad sobre opciones definidas por el usuario, lo que permite plantear preguntas de tipo `choice`, sí/no y `score` sobre un estado textual o JSON, con imágenes o vídeos opcionales.

El ajuste fino de v1.1 se realizó en FP32 puro partiendo de Ameli-Decision-0.6B v1.0, durante 1.604 de 1.604 pasos, con una reducción de pérdida de 0,4676 a 0,1288. No se documenta el volumen de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO, aunque el autor indica ausencia estricta de solapamiento con los splits de evaluación reservados. El paquete se distribuye fusionado en un único shard de safetensors con manifiesto SHA-256 verificado. La inferencia requiere `transformers==5.17.0` y `trust_remote_code=True`.

## Capacidades

- Clasificación zero-shot con probabilidades calibradas por opción en una sola pasada, sin generación de texto.
- Preguntas tipadas: `choice` (elección entre alternativas con criterios), `noul` (sí/no) y `score` (puntuación).
- Extracción de características y clasificación sobre estados en texto plano o JSON.
- Enrutado de agentes: decisión entre `call_tool`, `direct_answer`, `ask_confirm` y `refuse_ipi`.
- Evaluación de esfuerzo requerido (`low` / `medium` / `high`).
- Clasificación de dominio (`code` / `math` / `ops` / `docs` / `chat` / `safety`) y de nivel de riesgo operacional (`low` / `medium` / `high`).
- Defensa frente a inyección indirecta de prompts (prompt-injection defense).
- Filtrado de spam en formularios de contacto, con métricas desglosadas por idioma.
- Procesamiento multimodal de imágenes y vídeo mediante torres congeladas del modelo base.
- Soporte multilingüe en ruso, inglés y kazajo.

## Casos de uso

- Enrutado de agentes en producción: el modelo decide en una pasada si el asistente debe invocar una herramienta, responder directamente, pedir confirmación o rechazar un intento de inyección, con una precisión del 97,81 % en el conjunto reservado de enrutado.
- Evaluación de esfuerzo y asignación de presupuesto de cómputo: clasificar cada petición como `low`, `medium` o `high` (78,47 % de precisión) permite redirigir consultas sencillas a modelos pequeños y reservar los grandes para las complejas.
- Defensa frente a inyección de prompts: filtrar entradas que contienen instrucciones maliciosas antes de que lleguen al modelo generativo, usando la salida de la cabeza `action` con la etiqueta `refuse_ipi`.
- Moderación y clasificación de riesgo operacional: etiquetar peticiones como `low`, `medium` o `high` (93,07 %) para activar confirmación humana en acciones destructivas o con efectos secundarios externos.
- Filtrado de spam en formularios de contacto: cribado multilingüe ru/en/kk con ROC-AUC de 0,99849 y PR-AUC de 0,99868, y 99,07 % de recall con 2,62 % de FPR en el umbral 0,50–0,78; el coste de 31 ms por petición en una L4 lo hace viable en línea.
- Clasificación de dominio de consultas: separar `code`, `math`, `ops`, `docs`, `chat` y `safety` (94,16 %) para enrutar a pipelines especializados o seleccionar herramientas.
- Triaje multimodal: al conservar las torres de visión y vídeo, puede clasificar estados que incluyan imágenes o fotogramas de vídeo, por ejemplo para decidir si una captura requiere revisión humana o invocación de herramienta.

## Benchmarks y rendimiento

Conjunto 1: enrutado multilingüe de agentes, esfuerzo, dominio y riesgo (n = 274, split reservado idéntico en RU y EN).

| Cabeza de tarea | `d3-edge` zero-shot | `Ameli-Decision-0.6B v1.0` | `Ameli-Decision-0.6B v1.1` | Delta vs v1.0 / zero-shot |
|---|---|---|---|---|
| `action` (`call_tool` / `direct_answer` / `ask_confirm` / `refuse_ipi`) | 77,74 % | 98,91 % | 97,81 % | -1,10 / +20,07 p.p. |
| `effort` (`low` / `medium` / `high`) | 49,64 % | 75,55 % | 78,47 % | +2,92 / +28,83 p.p. |
| `domain` (`code` / `math` / `ops` / `docs` / `chat` / `safety`) | 75,55 % | 93,43 % | 94,16 % | +0,73 / +18,61 p.p. |
| `risk` (`low` / `medium` / `high`) | 72,63 % | 94,16 % | 93,07 % | -1,09 / +20,44 p.p. |
| Media macro | 68,89 % | 90,51 % | 90,88 % | +0,37 / +21,99 p.p. |

Conjunto 2: cribado de spam en formularios de contacto, split reservado sin fuga (n = 400; RU 301, EN 66, KK 33; sintético OOD).

| Métrica | `Ameli-Decision-0.6B v1.1` |
|---|---|
| ROC-AUC | 0,99849 |
| PR-AUC | 0,99868 |
| Brier score | 0,01552 |
| Recall / FPR @ 0,50 / 0,55 / 0,78 | 99,07 % / 2,62 % (5 FP, 2 FN) |
| ROC-AUC por idioma (ru / en / kk) | 0,99915 (3 FP, 1 FN) / 1,00000 (0 FP, 0 FN) / 0,98529 (2 FP, 1 FN) |
| Latencia (L4, PyTorch eager, p50 / p95) | 31,11 / 32,29 ms |

Nota de honestidad publicada por el autor: el conjunto de spam de v1.1 (n = 400) es más reciente, más difícil y sin fuga, y no es directamente comparable con el split de n = 300 de v1.0 archivado en `benchmarks_decision_v1.json`. El split de enrutado de n = 274 sí es idéntico entre v1.0 y v1.1.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 594.321.600 parámetros en FP32 el peso de los tensores ronda los 2,4 GB (tamaño del repositorio), a lo que se suman las activaciones de las torres de visión y vídeo congeladas.
- GPU de referencia medida: NVIDIA L4, con 31,11 ms p50 y 32,29 ms p95 en modo eager de PyTorch y sin los kernels opcionales `flash-linear-attention` ni `causal-conv1d`; con esos kernels el autor indica que es significativamente más rápido.
- GPU recomendadas: no se publican recomendaciones específicas más allá de la L4; por tamaño, el modelo debería caber en GPU de consumo con suficiente VRAM, aunque el dato no está confirmado en la documentación.
- Opciones de despliegue: `transformers` (requiere `transformers==5.17.0`, `torch`, `torchvision`, `pillow`, `opencv-python-headless`, `safetensors`, `accelerate`) con `trust_remote_code=True` y el método `model.system_one(...)`. También está etiquetado como `endpoints_compatible`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: latencia medida de 31,11 ms p50 y 32,29 ms p95 en L4; no se publica throughput.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (media macro enrutado, n = 274) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ameli-Decision-0.6B v1.1 | 594.321.600 | No disponible | 90,88 % | Apache-2.0 | Hugging Face |
| Ameli-Decision-0.6B v1.0 | 594.321.600 (derivado) | No disponible | 90,51 % | Apache-2.0 | Hugging Face |
| `vllm-sr/d3-edge` (zero-shot) | No disponible | No disponible | 68,89 % | Apache-2.0 | Hugging Face |
| `Qwen/Qwen3.5-0.8B` (base upstream) | ≈0,8B | No disponible | No evaluado en estas tareas | Apache-2.0 (según el autor) | Hugging Face |

No se han publicado comparaciones frente a modelos de clasificación zero-shot de terceros en la información disponible.

## Limitaciones y advertencias

- El modelo no genera texto: solo devuelve probabilidades sobre las opciones y preguntas definidas por el usuario; no sirve para tareas generativas.
- Los umbrales de calibración para antifraude en producción deben ajustarse al tráfico real del sitio; el propio autor recomienda recalibrar y verificar la tasa de falsos positivos en datos vivos.
- El benchmark de spam de v1.1 usa un conjunto sintético OOD (n = 400) y no es directamente comparable con el de v1.0 (n = 300); las métricas no equivalen a rendimiento en producción.
- El kazajo (kk) tiene mucha menos representación en los conjuntos de evaluación (33 filas en el set de spam) y su ROC-AUC es el más bajo de los tres idiomas (0,98529).
- Enrutado de agentes y evaluación de esfuerzo se han medido sobre splits pequeños (n = 274), por lo que la varianza de las métricas es alta.
- Riesgo de sesgo: no se documenta ningún análisis de sesgos en la información disponible.
- Riesgo de alucinación: no aplica en sentido generativo, pero sí de clasificación errónea; el modelo puede asignar alta probabilidad a la acción insegura en entradas adversariales.
- La longitud máxima de contexto no se especifica, lo que limita el diseño de despliegues con estados o historiales largos.
- Requiere `trust_remote_code=True` y `transformers==5.17.0`: ejecuta código personalizado y depende de una versión concreta de la librería.
- Licencia Apache-2.0 permite uso comercial, pero se debe mantener la atribución al modelo base `vllm-sr/d3-edge` y al upstream `Qwen/Qwen3.5-0.8B`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/smolnikov/Ameli-Decision-0.6B
- Repositorio hermano en Hugging Face: https://huggingface.co/smolnikov/ameli
- Código y benchmarks: https://github.com/smolnikov-k/ameli
- Sitio del desarrollador: https://smolnikovresearch.ru/models/ameli/
- Demo: https://ameliai.ru
- Modelo base: https://huggingface.co/vllm-sr/d3-edge
