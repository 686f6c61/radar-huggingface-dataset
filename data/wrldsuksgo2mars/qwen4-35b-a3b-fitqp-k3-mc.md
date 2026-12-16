# wrldsuksgo2mars/Qwen4-35B-A3B-FITQp-K3-MC

## Resumen

Qwen4-35B-A3B-FITQp-K3-MC es una cuantización de precisión mixta (formato FITQ, 3 bits en los expertos enrutados) del modelo Qwen4-35B-A3B, publicada por el usuario wrldsuksgo2mars. El modelo base es un transformer de tipo mixture-of-experts (MoE) de Qwen, con 35.000 millones de parámetros totales y 3.000 millones activos por token, según la nomenclatura del identificador. La cuantización emplea el formato FITQ (familia de códigos de Morrowmake/fitq) y un layout multi-core (MC) propio del motor cuteafd.

El paquete ofrece tres vistas que comparten los expertos enrutados (codificados en K3), los routers, los embeddings, la tabla PLE, la torre de visión, las normas y las hyper-connections, y difieren en el "core" (proyecciones de DeltaNet con compuerta, proyecciones de atención, experto compartido y cabeza de vocabulario): BF16 original, K8 o K6. El objetivo es reducir el peso en disco y memoria de un MoE grande manteniendo una fidelidad medible frente al modelo fuente, con un KL de decodificación de 0,031 nats y una coincidencia top-1 del 93,88 % en la vista K6.

Es relevante porque demuestra una metodología de cuantización calibrada con activaciones reales del propio modelo (1,89 millones de tokens de prompts agénticos y documentos largos) y publica métricas de fidelidad por matriz, lo que permite evaluar el compromiso entre tamaño y calidad antes de desplegar.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE con gated DeltaNet, atención, hyper-connections y torre de visión (según la model card); etiqueta `qwen4_moe` |
| Parámetros totales | 35B (según el identificador del modelo base; recuento sin verificar) |
| Parámetros activos | 3B (según el identificador A3B; recuento sin verificar) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | 3 bits en expertos enrutados (`fitq_q3k3`); core en BF16, K8 (`fitq_plain8`) o K6 (`fitq_q4k6`); escalas FP16 por fila; KV cache FP8 en las mediciones |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors con layout MC de cuteafd y formato FITQ 2 (marcador `fitq`) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un mixture-of-experts con 35.000 millones de parámetros totales y 3.000 millones activos. La model card de la cuantización menciona explícitamente componentes de gated DeltaNet, proyecciones de atención, experto compartido, una tabla PLE (per-layer embedding), torre de visión, normas y hyper-connections, además de una capa MTP (multi-token prediction). Los expertos enrutados se codifican con el conjunto de valores Q3 (`fitq_q3k3`) y el core con `fitq_q4k6` (K6) o `fitq_plain8` (K8).

La cuantización se realizó con un fork de GPTQModel (commit `da74eacc1c`) en una sola pasada de codificación, con rotación de entrada de 2.048 (128 en entradas que un layout de tensor-parallel divide, como la proyección down de cada experto). La calibración usó activaciones del propio modelo fuente: 1.426 prompts agénticos (1.135.459 tokens), 250 filas estándar (512.000 tokens) y 12 documentos largos procesados completos (251.341 tokens), en total 1.898.800 tokens del dataset `wrldsuksgo2mars/agentic-quant-panel-v3`. La búsqueda empleó semilla 787, sigma_reg 0,025 y beam de 2.048 para expertos y 1.024 para el core K6; los expertos con menos de 1.024 filas de calibración se rellenaron con rangos de router 9 a 16 y luego con filas identidad (189 matrices de experto usaron filas candidatas y 48 necesitaron filas identidad). El error NMSE en validación cruzada fue de 1,82e-02 en expertos (límite 0,02), 3,17e-04 en K6 (límite 0,001) y 7,58e-05 en K8 (límite 0,0001).

## Capacidades

- Generación de texto y razonamiento, heredadas del modelo base Qwen4-35B-A3B (no se detallan capacidades específicas en la model card).
- Soporte de visión: la model card indica que la torre de visión se conserva sin cuantizar y se comparte entre las tres vistas.
- Capacidad de predicción multi-token (capa MTP): los expertos de la capa MTP son BF16 en la vista `original` y K3 en las vistas compactas.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling y uso agéntico: no confirmado explícitamente, aunque la calibración se hizo con 1.426 prompts agénticos, lo que sugiere un diseño orientado a cargas agénticas.
- Modo de razonamiento extendido: no disponible.

## Casos de uso

- Despliegue de un MoE de 35B en una sola GPU de gama alta: la vista `k6-compact` reduce el payload de pesos indexados a 34,77 GiB (frente a 38,22 GiB en `original`), lo que permite cargar el modelo en GPUs con 48 GB o más (por ejemplo, RTX PRO 6000, A6000, L40S) con margen para KV cache.
- Servicio de inferencia con vLLM o motor compatible con cuteafd: el layout MC y el formato FITQ 2 requieren un motor que los soporte; cuteafd es el runtime de referencia según la model card.
- Evaluación de cuantizaciones en pipelines de investigación: el paquete incluye `per-module-errors.csv` con el error de calibración de cada matriz y `meta.provenance` en cada `quantize_config*.json`, útil para auditorías de calidad.
- Cargas agénticas de contexto largo: la calibración incluyó 12 documentos largos procesados completos (251.341 tokens), lo que orienta el modelo a tareas de resumen y razonamiento sobre documentos extensos, siempre que la ventana de contexto del modelo base lo permita.
- Prototipado de asistentes multimodales: al conservar la torre de visión en BF16, el modelo puede usarse para tareas de imagen y texto sin recuantizar esa parte.
- Reproducción de la receta de cuantización: los registros de ejecución (SHA-256), la semilla y los parámetros de búsqueda permiten reproducir o adaptar el proceso a otros MoE.

## Benchmarks y rendimiento

La model card publica una evaluación de fidelidad (panel Standard-v2) frente al modelo fuente, medida en una RTX PRO 6000 sin drafter y con KV cache FP8, sobre 13.663 posiciones de decodificación y 12.981 de prefill:

| Core | Prefill | KL, decode | KL, prefill | Top-1 match, decode | Top-1 match, prefill |
|---|---|---|---|---|---|
| K6 | exact | 0,03109 | 0,03126 | 0,9388 | 0,9459 |
| K6 | int8 | 0,03142 | 0,03152 | 0,9389 | 0,9441 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el payload de pesos indexados es de 38,22 GiB (`original`), 35,22 GiB (`k8-compact`) y 34,77 GiB (`k6-compact`); el tamaño total del repositorio es de 45,0 GB. Hay que sumar KV cache y activaciones.
- GPU recomendadas: la model card reporta mediciones en una RTX PRO 6000 (96 GB). Por tamaño de pesos, encajan GPUs de 48 GB o más (A6000, L40S, RTX 6000 Ada) en las vistas compactas; en GPUs de 24 GB no cabe sin descarga parcial a CPU.
- Cabe en consumer GPU: no en las vistas publicadas; solo con offload a RAM del sistema o en GPUs de 48 GB o más.
- Opciones de despliegue: cuteafd (runtime de referencia, con selección de vista mediante `CORE_VIEW`); no se indica soporte de vLLM, llama.cpp, Ollama o TGI, y el formato FITQ 2 requiere un motor compatible.
- Latencia y throughput: no disponibles; la model card solo indica que las mediciones se hicieron sin drafter y con KV cache FP8.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-FITQp-K3-MC (este) | 35B totales / 3B activos | No disponible | safetensors, FITQ 2, 3 bits en expertos | Apache-2.0 | Hugging Face (0 descargas, 0 likes) |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | No disponible | safetensors BF16 | Apache-2.0 | Hugging Face (modelo base) |
| Alternativas de la misma categoría | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de rendimiento de tareas para comparar con otras cuantizaciones del mismo modelo base ni con modelos de tamaño similar.

## Limitaciones y advertencias

- El recuento de parámetros (35B/3B) proviene del identificador y está sin verificar; no debe usarse para estimar VRAM a partir de él.
- La cuantización es de 3 bits en los expertos enrutados; aunque el KL medido es bajo (0,031 nats), puede haber degradación en tareas sensibles a precisión numérica no cubiertas por el panel de fidelidad.
- Requiere un runtime específico (cuteafd) con soporte de FITQ formato 2 y del layout MC; no es directamente compatible con llama.cpp, Ollama o vLLM según la información disponible.
- El modelo tiene 0 descargas y 0 likes y fue creado el 15 de diciembre de 2026; es un artefacto reciente sin validación comunitaria.
- Los expertos con menos de 1.024 filas de calibración se rellenaron con filas identidad (48 matrices), lo que puede introducir sesgo en esos expertos.
- No se detallan sesgos conocidos, idiomas soportados ni riesgos de alucinación específicos; aplican los del modelo base Qwen4-35B-A3B.
- La licencia Apache-2.0 permite uso comercial, pero el código FITQ de Morrowmake/fitq tiene su propia licencia (Apache-2.0 para código, CC BY 4.0 para la especificación `FORMAT.md`), que debe respetarse si se reutiliza.

## Enlaces

- Hugging Face: https://huggingface.co/wrldsuksgo2mars/Qwen4-35B-A3B-FITQp-K3-MC
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Dataset de calibración: https://huggingface.co/datasets/wrldsuksgo2mars/agentic-quant-panel-v3
- Runtime cuteafd: https://github.com/tpurtell/cuteafd
- Familia FITQ: https://github.com/Morrowmake/fitq
- Licencia del checkpoint: https://huggingface.co/wrldsuksgo2mars/Qwen4-35B-A3B-FITQp-K3-MC/blob/main/LICENSE
