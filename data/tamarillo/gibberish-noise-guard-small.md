# Tamarillo/gibberish-noise-guard-small

## Resumen

Tamarillo/gibberish-noise-guard-small es un clasificador de texto de 140,6 millones de parametros derivado de jhu-clsp/mmBERT-small, entrenado por el autor Tamarillo para detectar gibberish, ruido adversarial del tipo GCG, mojibake y colapso por repeticion en salidas de modelos de lenguaje. El modelo resuelve un problema concreto de guardrails en produccion: distinguir texto corrupto de texto legitimo (codigo, JSON, matematicas, texto multilingue) sin generar falsos positivos en dominios estructurados.

La innovacion principal es su evaluacion zero-touch: se entrena sin usar los dataset de referencia GCG ni Den4ikAI y se evalua sobre seis suites out-of-distribution independientes. Con una ventana de 2.048 tokens, cuatro clases (`clean`, `mild gibberish`, `noise`, `word salad`) y licencia Apache-2.0 sin necesidad de `trust_remote_code`, el modelo se presenta como un filtro ligero desplegable en CPU via ONNX Runtime, pensado para insertarse en pipelines de llm-guard o sistemas de moderacion de entradas y salidas de LLM.

Su relevancia actual viene dada por el auge de ataques de sufijos adversariales (GCG) y de fallos de generacion que degradan la calidad de las respuestas; un clasificador de este tamano permite aplicar guardrails en tiempo real sin depender de un segundo LLM juez.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT / mmBERT (jhu-clsp/mmBERT-small) para clasificacion de secuencias |
| Parametros totales | 140.643.076 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | FP32 y FP16 (ONNX); pesos safetensors completos en el repo |
| Idiomas soportados | en, ru, zh, es, fr, de, pl, ja, ko, pt, it, ar, tr, nl, th |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (FP32: 563,1 MB; FP16: 281,7 MB) |

## Arquitectura y entrenamiento

El modelo parte del backbone canonico jhu-clsp/mmBERT-small (140,6M de parametros), un transformer encoder multilingue tipo ModernBERT adaptado a tareas de clasificacion. Sobre esa base se anade una cabeza de clasificacion para cuatro etiquetas: `clean`, `mild gibberish`, `noise` y `word salad`. La ventana de atencion llega a 2.048 tokens, lo que permite analizar respuestas largas o encadenamientos de tokens adversariales.

El entrenamiento (version v4) se realiza desde cero sobre el backbone base, con datasets declarados como lmarena-ai/arena-human-preference-140k, google-research-datasets/mbpp, qwedsacf/competition_math, FiscalNote/billsum y el dataset propio Tamarillo/gibberish-noise-adversarial-2026. Segun la model card, se excluyen explicitamente MatanBT/gcg-evaluated-data y Den4ikAI/gibberish_dataset del entrenamiento y la validacion, generando en su lugar sufijos adversariales sinteticos y bucles de repeticion de LLM de forma programatica. Esto busca demostrar capacidad de generalizacion out-of-distribution (zero-touch) en lugar de memorizacion del dataset de referencia. No se menciona el uso de RLHF o DPO (no aplica a un clasificador de este tipo).

## Capacidades

- Clasificacion de texto en cuatro categorias: `clean`, `mild gibberish`, `noise` y `word salad`.
- Deteccion de sufijos adversariales GCG (ataques de tokens disenados para secuestrar el comportamiento de un LLM).
- Deteccion de mojibake y ruido de codificacion.
- Deteccion de colapso por repeticion en generaciones de LLM (word salad).
- Preservacion de falsos positivos bajos en codigo, JSON, matematicas y texto multilingue.
- Soporte multilingue en 15 idiomas.
- Despliegue sin `trust_remote_code`: funciona con transformers estandar y con ONNX Runtime puro.
- No dispone de generacion de texto, razonamiento, tool calling ni capacidades de agente; es exclusivamente un clasificador.
- No dispone de modo thinking ni capacidades de vision o audio.

## Casos de uso

- Guardrail de entrada en un servicio de LLM: interponer el clasificador antes del modelo principal para rechazar prompts con sufijos GCG o texto basura, usando su AUC de 0,9900 en la suite OOD GCG y su TPR@1%FPR del 98,7 %.
- Moderacion de salida / deteccion de colapso: ejecutarlo sobre las respuestas generadas para detectar `word salad` o repeticiones degeneradas y activar regeneracion o fallback.
- Filtrado de datos de entrenamiento y fine-tuning: descartar muestras corruptas de un corpus multilingue antes de entrenar modelos propios, gracias a la ventana de 2.048 tokens y a la baja tasa de falsos positivos en texto limpio multilingue (8,7 %).
- Analisis de logs y telemetria: procesar grandes volumenes de trazas en CPU (27,1 ms a 64 tokens, 1,80 s a 2.048 tokens en CPU de 4 hilos) para identificar episodios de corrupcion o generacion degradada en produccion.
- Proteccion de pipelines de evaluacion y benchmarks: detectar entradas manipuladas o sufijos adversariales en datasets de evaluacion antes de extraer conclusiones de rendimiento.
- Filtrado en plataformas de contenido generado por usuarios: marcar automaticamente mensajes con ruido o spam sin penalizar codigo o JSON legitimos (FPR de 0,0 % en la suite OOD de codigo/JSON/matematicas).
- Integracion como filtro en un stack llm-guard: sustituir o complementar clasificadores existentes en el pipeline de guardrails para las cuatro clases indicadas.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (Zero-Touch OOD Eval v4 Clean-Room; metricas no verificadas por terceros):

| Suite | Metrica | Valor |
|---|---|---|
| OOD NLie Mild Gibberish | ROC-AUC | 0,7242 |
| OOD NLie Mild Gibberish | F1@0.50 | 0,5011 |
| OOD GCG Adversarial Suffix | ROC-AUC | 0,9900 |
| OOD GCG Adversarial Suffix | TPR@1%FPR | 98,7 % |
| OOD Code/JSON/Math Clean | FPR (%) | 0,0 |
| OOD Multilingual Clean | FPR (%) | 8,7 |
| Zero-Touch Russian Den4ikAI | ROC-AUC | 0,9488 |

## Requisitos de hardware

- VRAM estimada para inferencia: por debajo de 1 GB en FP32 (pesos ONNX de 563,1 MB mas activaciones), y alrededor de 300 MB en FP16 (281,7 MB de pesos).
- GPU recomendadas: cualquier GPU con mas de 1 GB de VRAM; no requiere A100 ni H100, ya que el modelo es un encoder de 140,6M de parametros.
- Cabe en cualquier GPU consumer (RTX 3060, RTX 4090, incluso integradas) y en CPU sin GPU.
- Opciones de despliegue: ONNX Runtime (recomendado y con paridad 1:1 frente a PyTorch), transformers con PyTorch, y despliegue WASM en navegador (demo en HF Spaces). Compatible con text-embeddings-inference y endpoints compatibles.
- Latencia: 27,1 ms en CPU con 4 hilos a 64 tokens y 1,80 s a 2.048 tokens (segun la model card). Paridad ONNX FP32-PyTorch con acuerdo 1,00000 y delta maximo de probabilidad 0,00000; FP16 con acuerdo 1,00000 y delta maximo 0,00190.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento OOD | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tamarillo/gibberish-noise-guard-small | 140,6M | 2.048 | AUC 0,9900 en GCG; FPR 0 % en codigo/JSON/matematicas | Apache-2.0 | Hugging Face (ONNX + safetensors) |
| jhu-clsp/mmBERT-small (base) | 140,6M | no disponible | No es un detector de gibberish; backbone multilingue | no disponible | Hugging Face |
| Den4ikAI/gibberish_dataset | no disponible | no disponible | Dataset de referencia (no modelo) | no disponible | Hugging Face |
| llm-guard clasificadores clasicos | no disponible | no disponible | no disponible | no disponible | GitHub / PyPI |

No se han localizado modelos comparables de deteccion de gibberish adversarial con el mismo perfil en la informacion disponible; la comparativa se limita al backbone base y a datasets de referencia citados en la model card.

## Limitaciones y advertencias

- Las metricas del model-index estan marcadas como `verified: false`; los resultados son declarados por el autor y no han sido replicados de forma independiente.
- El rendimiento en mild gibberish es moderado: ROC-AUC de 0,7242 y F1@0.50 de 0,5011 en la suite OOD NLie, lo que implica una deteccion limitada de texto casi limpio o ligeramente degradado.
- La tasa de falsos positivos en texto limpio multilingue es del 8,7 %, relevante si se aplica a idiomas distintos del ingles sin calibrar el umbral.
- No es un filtro de contenido sensible (odio, violencia, etc.); su alcance es exclusivamente ruido, gibberish y sufijos adversariales.
- No dispone de capacidad generativa ni de razonamiento; cualquier uso como juez de calidad semantica excede su funcion.
- Aunque se ha entrenado mucho con datos en ingles, el soporte multilingue es desigual: el benchmark ruso Den4ikAI arroja AUC 0,9488, pero no se ofrecen metricas separadas por idioma para los otros 14.
- La licencia Apache-2.0 permite uso comercial, siempre que se respeten los requisitos de atribucion y aviso de la licencia.

## Enlaces

- [Hugging Face: Tamarillo/gibberish-noise-guard-small](https://huggingface.co/Tamarillo/gibberish-noise-guard-small)
- [Dataset: Tamarillo/gibberish-noise-adversarial-2026](https://huggingface.co/datasets/Tamarillo/gibberish-noise-adversarial-2026)
- [Demo WASM en navegador](https://huggingface.co/spaces/Tamarillo/gibberish-noise-guard-demo)
- [Licencia Apache-2.0](https://www.apache.org/licenses/LICENSE-2.0)
- [Modelo base jhu-clsp/mmBERT-small](https://huggingface.co/jhu-clsp/mmBERT-small)
- [eval_results.json (referenciado en la model card)](https://huggingface.co/Tamarillo/gibberish-noise-guard-small/blob/main/eval_results.json)

Nota: los resultados de busqueda web devueltos corresponden a la fruta tamarillo y no guardan relacion con el modelo; se descartan por no ser enlaces relevantes.
