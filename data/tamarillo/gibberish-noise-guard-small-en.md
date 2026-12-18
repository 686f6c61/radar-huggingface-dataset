# Tamarillo/gibberish-noise-guard-small-en

## Resumen

Tamarillo/gibberish-noise-guard-small-en es un clasificador de texto en inglés desarrollado por Tamarillo, orientado a la detección de texto sin sentido (gibberish), ruido, spam y sufijos adversarios del tipo GCG. Está construido sobre el backbone ModernBERT `jhu-clsp/ettin-encoder-68m` (68,4 millones de parámetros totales, 42,6 millones en el cuerpo del encoder) y se distribuye bajo licencia Apache 2.0, con pesos en safetensors y ONNX.

El modelo resuelve un problema concreto en pipelines de LLM en producción: los filtros de gibberish existentes, como el clasificador DistilBERT usado por defecto en `protectai/llm-guard`, producen falsos positivos muy altos sobre código, JSON y matemáticas (el autor reporta un 72,0 % de FPR en esa categoría). Este modelo se presenta como un reemplazo directo («drop-in») de ese clasificador, manteniendo un tamaño equivalente (68,4M frente a 67,0M) pero ampliando la ventana de entrenamiento a 2.048 tokens (con RoPE nativo de 8.192) y reduciendo el FPR en código/JSON al 0,0 % en el umbral 0,50.

Su relevancia actual radica en que cubre tres frentes a la vez: validación de entradas en aplicaciones con LLM, defensa frente a ataques de sufijos adversarios GCG y observabilidad de agentes. El modelo forma parte de una familia de tres variantes (tiny-en, small-en y small multilingüe) y se integra con herramientas como llm-guard, LiteLLM, Open WebUI y un SDK Python ONNX propio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer, base `jhu-clsp/ettin-encoder-68m`) |
| Parametros totales | 68.409.348 (68,4M); cuerpo del encoder: 42,6M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens de entrenamiento; RoPE nativo hasta 8.192 tokens |
| Tipos de cuantizacion | FP32 (261,4 MB) y FP16 (130,9 MB) en ONNX; cuantizaciones adicionales no disponibles |
| Idiomas soportados | Inglés y código |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PyTorch) y ONNX; compatible con transformers.js |

## Arquitectura y entrenamiento

El modelo es un encoder ModernBERT de 68,4 millones de parámetros (42,6M en el cuerpo) derivado de `jhu-clsp/ettin-encoder-68m`, afinado para clasificación de secuencias con 4 clases: `0: clean`, `1: mild gibberish`, `2: noise` y `3: word salad`. La cabeza de clasificación emite logits sobre esas cuatro etiquetas y el riesgo de gibberish se calcula como `1 - P(clean)`. El entrenamiento cubre hasta 2.048 tokens, aunque la arquitectura soporta RoPE nativo hasta 8.192 tokens.

Los datasets declarados en la model card son `lmarena-ai/arena-human-preference-140k`, `MatanBT/gcg-evaluated-data`, `google-research-datasets/mbpp`, `qwedsacf/competition_math` y `FiscalNote/billsum`. La inclusión de datos de GCG y de código/matemáticas explica el diseño orientado a reducir falsos positivos en tool calls y a detectar sufijos adversarios. El autor menciona el uso de label smoothing y probabilidades softmax calibradas en 4 clases. No se detalla el número total de tokens de entrenamiento ni si hubo etapas de RLHF o DPO (en un clasificador no es lo habitual).

## Capacidades

- Clasificación de texto en 4 clases: limpio, gibberish leve, ruido y word salad.
- Detección de ruido de teclado, spam y texto corrupto o generado de forma incoherente.
- Detección de sufijos adversarios GCG (el autor reporta ROC-AUC 1,0000 y TPR@1%FPR de 1,000 sobre sufijos GCG reales).
- Seguridad para código, matemáticas y JSON: FPR del 0,0 % (0 de 600) en el conjunto de código/JSON a umbral 0,50.
- Integración directa como scanner de entrada y salida en `protectai/llm-guard` (mapeo de etiquetas 1:1 con el clasificador por defecto).
- Compatible con `transformers.js` para ejecución en navegador (WASM) y con ONNX Runtime en CPU/edge.
- Capacidad multilingüe: no disponible en esta variante (solo inglés y código; la variante `small` con mmBERT cubre 15+ idiomas).
- No es un modelo generativo: no soporta tool calling, agentes ni razonamiento multi-paso por sí mismo; actúa como guardrail en pipelines de agentes.

## Casos de uso

- Validación de entradas en aplicaciones con LLM: colocado como scanner de entrada en llm-guard o LiteLLM, filtra prompts corruptos, spam o intentos de inyección con ruido antes de llegar al modelo generativo, con umbral recomendado de 0,50.
- Protección de pipelines de código y tool calls: al tener 0,0 % de FPR en código/JSON, puede aplicarse a peticiones que contienen fragmentos de código, SQL o JSON sin bloquear llamadas legítimas a herramientas.
- Defensa frente a ataques GCG: detecta sufijos adversarios optimizados para manipular modelos, útil en capas de seguridad de entrada en APIs expuestas.
- Observabilidad de agentes: integrado en el SDK `tamarillo-guardrails` (ONNX) y en integraciones NeMo/MCP, permite monitorizar la calidad de las entradas y salidas de agentes en producción.
- Filtrado de salidas de modelos: como scanner de salida en llm-guard, descarta respuestas degeneradas o repetitivas antes de mostrarlas al usuario final.
- Ejecución en navegador o edge: mediante ONNX/transformers.js, permite validar texto en el cliente (formularios, chats web) sin enviar datos a un servidor, con 25,62 ms por inferencia en CPU a 64 tokens.
- Moderación de formularios y comentarios: clasifica entradas de usuarios para detectar spam o texto basura en foros y sistemas de atención al cliente.

## Benchmarks y rendimiento

| Metrica | gibberish-noise-guard-small-en | Referencia: madhurjindal (DistilBERT) |
|---|---|---|
| NLie2 mild gibberish (AUC / TPR@5%FPR) | 0,741 / 0,343 | No disponible en la informacion |
| Zero-shot RU (AUC) | 0,903 | No disponible en la informacion |
| Public OOD 3-Suite Mean ROC-AUC | 0,881 | 0,850 |
| Code/JSON FPR@0,5 | 0,0 % (0/600) | 72,0 % |
| Multi Clean FPR@0,5 | 21,5 % | No disponible en la informacion |
| GCG adversarial suffixes (ROC-AUC / TPR@1%FPR / F1) | 1,0000 / 1,000 / 0,986 (FPR 0,0 %) | No disponible en la informacion |
| Latencia CPU ONNX @ 64 tokens | 25,62 ms | No disponible en la informacion |
| Tamano ONNX FP32 / FP16 | 261,4 MB / 130,9 MB | No disponible en la informacion |

Dentro de la propia familia, la variante `small` multilingüe (mmBERT, 140,6M) obtiene 0,898 de media OOD-3 y 2,7 % de FPR multi-clean, mientras que `tiny-en` (32,0M) obtiene 0,862 y 9,5 % respectivamente.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en FP32 (261,4 MB de pesos ONNX) y aproximadamente 131 MB en FP16; el modelo cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU; funciona en CPU con 25,62 ms por inferencia a 64 tokens. Cualquier GPU consumer (RTX 3060 o superior) acelera la inferencia, aunque el cuello de botella es mínimo.
- Cabe en GPU consumer: sí, en todas, incluidas integradas.
- Opciones de despliegue: transformers (PyTorch), ONNX Runtime (CPU/edge), `transformers.js` (navegador/WASM), llm-guard, LiteLLM, Open WebUI, NeMo/MCP a través del SDK `tamarillo-guardrails`, y endpoints compatibles con text-embeddings-inference.
- Latencia y throughput: 25,62 ms en CPU ONNX a 64 tokens (dato del autor). Throughput en GPU no disponible.
- Notas de compatibilidad: requiere `transformers>=4.48,<5` para ModernBERT/Ettin; en PyTorch 2.4.x con CUDA y lotes con padding de más de 512 tokens, usar `attn_implementation="eager"`.

## Comparativa con modelos similares

| Modelo | Backbone | Parametros | Contexto | Idiomas | Licencia | OOD-3 Mean | Code/JSON FPR@0,5 |
|---|---|---|---|---|---|---|---|
| gibberish-noise-guard-small-en | ettin-encoder-68m | 68,4M | 2.048 (RoPE 8.192) | EN + código | Apache 2.0 | 0,881 | 0,0 % |
| gibberish-noise-guard-tiny-en | ettin-encoder-32m | 32,0M | No disponible | EN + código | Apache 2.0 | 0,862 | 0,0 % |
| gibberish-noise-guard-small | mmBERT-small | 140,6M | No disponible | 15+ idiomas | Apache 2.0 | 0,898 | 0,0 % |
| madhurjindal/autonlp-Gibberish-Detector-492513457 | DistilBERT | 67,0M | No disponible | EN | No disponible | 0,850 | 72,0 % |
| wajidlinux99/gibberish-text-detector | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Solo cubre inglés y código; para aplicaciones multilingües hay que usar la variante `small` con mmBERT.
- El FPR en textos limpios variados («Multi Clean») es del 21,5 % a umbral 0,50, notablemente superior al 9,5 % de `tiny-en` y al 2,7 % de la variante multilingüe; conviene calibrar el umbral según el dominio.
- El rendimiento en gibberish leve (NLie2) es moderado: AUC 0,741 y TPR@5%FPR de 0,343, por lo que puede dejar pasar ruido sutil.
- Si se usa con llm-guard, el umbral por defecto de 0,97 reduce drásticamente la detección; el autor recomienda 0,50. Mantener el valor heredado de 0,97 anula buena parte de la ventaja del modelo.
- Posible riesgo de alucinación: no aplica como modelo generativo, pero sí puede clasificar erróneamente entradas legítimas atípicas (jerga técnica, texto muy corto o símbolos).
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución; no se han documentado restricciones adicionales.
- Dependencia de versiones: ModernBERT requiere `transformers>=4.48,<5`; entornos con `optimum` antiguo pueden fallar al cargar los grafos ONNX.
- El modelo tiene 100 descargas y 0 likes en el momento de la consulta, por lo que la validación comunitaria es escasa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tamarillo/gibberish-noise-guard-small-en
- Demo en navegador (Space): https://huggingface.co/spaces/Tamarillo/gibberish-noise-guard-demo
- Agent Guardrails Suite (10 modelos): https://huggingface.co/spaces/Tamarillo/agent-guardrails-suite
- SDK Python ONNX e integraciones NeMo/MCP: https://github.com/duoi-bt/tamarillo-guardrails
- Repositorio llm-guard (scanner Gibberish): https://github.com/protectai/llm-guard
- Modelo base: https://huggingface.co/jhu-clsp/ettin-encoder-68m
