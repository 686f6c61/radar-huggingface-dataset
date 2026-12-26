# Tamarillo/gibberish-noise-guard-tiny-en

## Resumen

Tamarillo/gibberish-noise-guard-tiny-en es un clasificador de texto en inglés de 32,0 millones de parámetros (32.032.516 según los metadatos del Hub) especializado en detectar texto corrupto o malicioso: pulsaciones aleatorias de teclado, errores de OCR, «ensalada de palabras» y sufijos adversarios de tipo GCG empleados en ataques de jailbreak. Está desarrollado por Tamarillo y se construye sobre el encoder jhu-clsp/ettin-encoder-32m, una arquitectura ModernBERT de pequeño tamaño.

El modelo resuelve un problema concreto de las tuberías de LLM en producción: filtrar entradas que degradan la calidad de las respuestas o que intentan eludir salvaguardas. Su diseño prioriza la precisión sobre datos estructurados legítimos (código, SQL, JSON, matemáticas), con una tasa declarada de 0,0 % de falsos positivos en ese tipo de contenido, y ofrece latencia de 9,15 ms en CPU para secuencias de 64 tokens.

Su relevancia actual radica en la distribución ligera (61,3 MB en FP16 y 67,2 MB en INT8 ONNX), lo que permite ejecutarlo tanto en servidores sin GPU como íntegramente en el navegador mediante WASM con Transformers.js, y en la compatibilidad directa con protectai/llm-guard como escáner de entrada y salida.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ModernBERT encoder (base: jhu-clsp/ettin-encoder-32m) |
| Parámetros totales | 32.032.516 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens (según los ejemplos de tokenización de la model card) |
| Tipos de cuantización | FP32, FP16 y INT8 ONNX |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, ONNX (model.onnx, model_fp16.onnx, model_quantized.onnx) |

## Arquitectura y entrenamiento

El modelo es un encoder ModernBERT de 32 millones de parámetros derivado de jhu-clsp/ettin-encoder-32m, adaptado a clasificación de secuencias con cuatro etiquetas: «clean», «mild gibberish», «noise» y «word salad». La cabeza de clasificación devuelve logits sobre esas cuatro clases, y la puntuación de riesgo se calcula como 1 − P(clean). Los ejemplos de la model card indican una ventana de 2048 tokens y el uso de attention de tipo eager en el ejemplo de PyTorch.

Los conjuntos de datos declarados en la model card son lmarena-ai/arena-human-preference-140k, MatanBT/gcg-evaluated-data, google-research-datasets/mbpp, qwedsacf/competition_math y FiscalNote/billsum. Esta combinación sugiere que el entrenamiento mezcla texto conversacional limpio con datos adversarios (GCG) y con contenido estructurado o técnico (código de MBPP, problemas de matemáticas de Competition Math y resúmenes legislativos de BillSum) para enseñar al clasificador a no marcar como basura código, SQL, JSON o expresiones matemáticas legítimas. No se especifican en la información disponible el número total de tokens de entrenamiento, la composición exacta de la mezcla ni si se emplearon técnicas de RLHF o DPO.

Como innovaciones destacables, la model card cita el entrenamiento con datos de evaluación GCG para detectar sufijos adversariales, la compilación a ONNX (FP16, INT8 y FP32) con paridad del 100 % respecto al modelo original, y la ejecución en el navegador vía Transformers.js en WASM.

## Capacidades

- Clasificación de texto en cuatro etiquetas: limpio, gibberish leve, ruido y ensalada de palabras.
- Puntuación de riesgo continua (1 − P(clean)) apta para umbrales configurables.
- Detección de ruido de teclado, errores de OCR y texto sin coherencia semántica.
- Detección de sufijos adversarios GCG asociados a ataques de jailbreak.
- Baja tasa de falsos positivos en código, SQL, JSON y expresiones matemáticas (0,0 % declarado en la model card).
- Integración como escáner de entrada y de salida en protectai/llm-guard.
- Ejecución en CPU, GPU o navegador (WASM) mediante ONNX y Transformers.js.
- Soporte de procesamiento por lotes y truncado a 2048 tokens.
- No dispone de capacidades generativas, de razonamiento multi-paso ni de visión: es un clasificador, no un LLM.

## Casos de uso

- Validación de entradas en aplicaciones de chat: el clasificador filtra mensajes con ruido de teclado o ensalada de palabras antes de enviarlos al LLM, con una ventana de 2048 tokens suficiente para prompts de longitud media.
- Protección frente a jailbreaks GCG: al estar entrenado con datos de MatanBT/gcg-evaluated-data, detecta sufijos adversariales típicos de ataques de optimización de gradiente y permite descartar o sanitizar esas peticiones.
- Monitorización de calidad en tuberías de agentes: se puede aplicar sobre las trazas de entrada y salida para marcar respuestas corruptas o prompts degenerados, útil en observabilidad de agentes.
- Filtrado de datos de entrenamiento y evaluación: clasificar grandes volúmenes de texto antes de incorporarlos a conjuntos de datos elimina muestras ruidosas a bajo coste en CPU.
- Detección de spam y contenido basura en formularios públicos: el modelo distingue texto legítimo de ruido en menos de 10 ms por lote de 64 tokens en CPU, lo que permite filtrar en tiempo real sin GPU.
- Despliegue en el navegador: mediante Transformers.js y ONNX en WASM (67,2 MB en INT8 o 61,3 MB en FP16), la validación puede ejecutarse en el cliente sin enviar datos al servidor.
- Integración como guardrail en pasarelas de LLM: al ser compatible con llm-guard y con endpoints de text-embeddings-inference, encaja como etapa previa en proxies como LiteLLM u Open WebUI.
- Verificación de salidas de OCR: el modelo está orientado explícitamente a detectar texto garbled procedente de OCR, por lo que puede validar transcripciones antes de almacenarlas o procesarlas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente declara métricas operativas: latencia de 9,15 ms en CPU para 64 tokens en FP32, una tasa de falsos positivos del 0,0 % en código, SQL, JSON y matemáticas, y una velocidad entre 2,0 y 2,35 veces superior a un DistilBERT de madhurjindal.

## Requisitos de hardware

- Inferencia en CPU: viable, con 9,15 ms por secuencia de 64 tokens en FP32; no requiere GPU.
- VRAM estimada: no disponible de forma explícita; por tamaño (32 M de parámetros), el modelo ocupa aproximadamente 122,4 MB en FP32, 61,3 MB en FP16 y 67,2 MB en INT8, cantidades que caben holgadamente en cualquier GPU de consumo.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM es suficiente; no se especifican modelos concretos en la información disponible.
- Cabe en GPU de consumo: sí, en cualquier tarjeta moderna (RTX 3060, RTX 4090, etc.), aunque el caso de uso principal es CPU y navegador.
- Opciones de despliegue: ONNX Runtime (CPUExecutionProvider), PyTorch con transformers (>=4.48,<5), Transformers.js en navegador vía WASM, protectai/llm-guard y endpoints compatibles con text-embeddings-inference.
- Throughput y latencia: 9,15 ms por 64 tokens en CPU FP32; no se publican cifras de throughput en GPU ni en lotes mayores.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Tamarillo/gibberish-noise-guard-tiny-en | 32,0 M | 2048 | Apache-2.0 | Hugging Face, PyPI (tamarillo-guardrails), ONNX, WASM | 9,15 ms CPU @ 64 tok; 0,0 % FP en código/SQL/JSON/math |
| Clasificador DistilBERT de madhurjindal (referencia citada) | no disponible | no disponible | no disponible | no disponible | Según la model card, entre 2,0 y 2,35 veces más lento que este modelo |
| protectai/llm-guard (scanner Gibberish por defecto) | no disponible | no disponible | no disponible | PyPI | Sustituible por este modelo con umbral 0,50 en lugar de 0,97 |

No se dispone de datos suficientes en la información proporcionada para comparar con otros detectores de gibberish de la misma categoría (por ejemplo, detectores basados en modelos de lenguaje o en heurísticas de perplejidad).

## Limitaciones y advertencias

- Solo admite inglés: el modelo está etiquetado como «en» y no se garantiza su comportamiento con otros idiomas, incluido el castellano.
- Ventana limitada a 2048 tokens: textos más largos se truncan, por lo que el ruido situado al final de un prompt largo podría no detectarse.
- Riesgo de falsos positivos en textos especializados: la model card declara 0,0 % en código, SQL, JSON y matemáticas, pero no se aportan métricas para otros dominios técnicos (jerga, identificadores aleatorios, logs).
- El umbral recomendado para llm-guard es 0,50 y no el 0,97 heredado; usar el umbral antiguo reduciría drásticamente la detección.
- Riesgo de falsos negativos en gibberish plausible: un atacante puede generar texto malicioso gramaticalmente correcto que el clasificador no marque como ruido.
- Sesgos: no se documentan análisis de sesgo en la información disponible.
- Licencia Apache-2.0: permite uso comercial con atribución y sin restricciones relevantes, pero no se ofrece garantía ni soporte del autor.
- Es un clasificador, no un generador: no debe usarse para tareas de razonamiento, generación ni comprensión profunda.
- El repositorio ocupa 0,4 GB y las descargas registradas son 139 con 0 «likes», lo que indica un proyecto reciente (creado en noviembre de 2026) con validación comunitaria escasa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tamarillo/gibberish-noise-guard-tiny-en
- Demo en navegador (WASM): https://huggingface.co/spaces/Tamarillo/gibberish-noise-guard-demo
- Paquete PyPI: https://pypi.org/project/tamarillo-guardrails/
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Modelo base: https://huggingface.co/jhu-clsp/ettin-encoder-32m
- Dataset GCG: https://huggingface.co/datasets/MatanBT/gcg-evaluated-data
- Dataset Arena Human Preference: https://huggingface.co/datasets/lmarena-ai/arena-human-preference-140k
- Dataset MBPP: https://huggingface.co/datasets/google-research-datasets/mbpp
- Dataset Competition Math: https://huggingface.co/datasets/qwedsacf/competition_math
- Dataset BillSum: https://huggingface.co/datasets/FiscalNote/billsum
