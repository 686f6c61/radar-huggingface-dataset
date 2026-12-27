# Tamarillo/prompt-complexity-router-small

## Resumen

Tamarillo/prompt-complexity-router-small es un clasificador de texto basado en `jhu-clsp/mmBERT-small`, desarrollado por Tamarillo, que estima la complejidad de un prompt para enrutarlo dinámicamente hacia un modelo de lenguaje mas barato o mas capaz. El modelo clasifica cada entrada en tres niveles (`STRONG_MODEL_NEEDED`, intermedio y facil), de modo que tareas sencillas se envian a modelos economicos (por ejemplo, `gpt-4o-mini`) y las tareas de razonamiento o codigo se derivan a modelos frontier (por ejemplo, `o3-mini`), reduciendo asi el coste de inferencia en produccion.

Tiene 140.642.691 parametros en pesos completos, una longitud de contexto de 2.048 tokens (con ventana RoPE de 8K), soporte para 16 idiomas (en, zh, es, fr, de, ru, pl, ja, ko, pt, it, ar, tr, nl, th, hi) y licencia Apache-2.0. Su relevancia actual radica en la combinacion de latencia baja en CPU (27,3 ms a 64 tokens con el ONNX Gather-INT8 de 255,9 MB), la compatibilidad directa con `lm-sys/RouteLLM` (`BERTRouter`) y la disponibilidad en formatos ONNX, safetensors y ejecucion en navegador via `@huggingface/transformers`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder basado en `jhu-clsp/mmBERT-small` (tipo ModernBERT), clasificacion de secuencia |
| Parametros totales | 140.642.691 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens (ventana RoPE de 8K) |
| Tipos de cuantizacion | Gather-INT8 ONNX (`onnx/model_quantized.onnx`, 255,9 MB); pesos safetensors en precision original |
| Idiomas soportados | 16: en, zh, es, fr, de, ru, pl, ja, ko, pt, it, ar, tr, nl, th, hi |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo deriva del backbone `jhu-clsp/mmBERT-small`, un encoder de tipo ModernBERT y multilingue. Sobre ese backbone se ha configurado una cabeza de clasificacion de secuencia (`AutoModelForSequenceClassification`) con tres clases, cuya salida softmax permite calcular la probabilidad de `STRONG_MODEL_NEEDED` y una puntuacion de complejidad `S = P(STRONG) + 0,5 * P(intermedia)`. El despliegue principal es via ONNX cuantizado en INT8, orientado a CPU y edge.

El entrenamiento se ha realizado mediante destilacion (tag `distillation`) sobre un conjunto heterogeneo de datasets: `Tamarillo/prompt-routing-complexity-2026`, `lmarena-ai/arena-human-preference-140k` y `55k`, `routellm/gpt4_judge_battles`, `withmartian/routerbench`, ademas de datasets de dominio como `qwedsacf/competition_math`, `google-research-datasets/mbpp` y `FiscalNote/billsum`. No se dispone de detalles sobre el numero de tokens de entrenamiento, la composicion exacta del dataset ni el uso de tecnicas de RLHF o DPO.

## Capacidades

- Clasificacion de complejidad de prompts en tres niveles (fuerte, intermedio y facil).
- Puntuacion continua de complejidad (`S`) para calibrar umbrales de enrutado.
- Enrutado directo a modelos por tier mediante `router.route_model(prompt, easy=..., medium=..., hard=...)`.
- Integracion de una linea con `lm-sys/RouteLLM` (`BERTRouter`).
- Multilingue en 16 idiomas, incluidos espanol, chino, japones, coreano, arabe, turco, hindi y tailandes.
- Ejecucion en CPU, edge y navegador (ONNX Runtime, `@huggingface/transformers` / Transformers.js).
- Orientado a observabilidad de agentes y optimizacion de coste (tags `agent-observability` y `cost-optimization`).
- No es un modelo generativo: no produce texto, solo etiquetas y probabilidades de clase.

## Casos de uso

- Enrutado de peticiones en una API de LLM: antes de llamar al modelo generativo, el router clasifica el prompt y selecciona un modelo barato para consultas sencillas y uno frontier para razonamiento complejo, reduciendo coste por token.
- Reduccion de coste en produccion con umbrales calibrados: usando `calculate_strong_win_rate` y `calibration.json` (referencia ~0,29 para presupuesto del 50 % al modelo fuerte), se ajusta un punto de operacion que mantiene la calidad con un menor gasto.
- Atencion al cliente automatizada: las consultas cortas y directas se derivan a modelos economicos, mientras las peticiones tecnicas o ambiguas van a modelos mas capaces, manteniendo conversaciones multi-turno con contexto definido por el enrutador.
- Pipelines de agentes y observabilidad: instrumentar cada paso de un agente con el router para etiquetar la dificultad del prompt y monitorizar la distribucion de complejidad a lo largo del tiempo.
- Despliegue en edge o navegador: con `onnx/model_quantized.onnx` de 255,9 MB y 27,3 ms en CPU a 64 tokens, el modelo se ejecuta en entornos sin GPU para filtrar peticiones antes de llamar a la nube.
- Clasificacion de prompts de codigo y matematicas: entrenado con `mbpp`, `competition_math` y `billsum`, se usa para enrutar tareas algorítmicas o de resumen legal hacia modelos con mayor capacidad.
- Modo caido o control de calidad: bloqueo o escalado automatico de prompts marcados como `STRONG_MODEL_NEEDED` antes de enviar la peticion, evitando respuestas de baja calidad de modelos pequenos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia en pesos completos: aproximadamente 0,56 GB solo de pesos (140,6 M parametros en FP16/BF16) mas activaciones; no disponible dato exacto de VRAM medida.
- Despliegue cuantizado ONNX Gather-INT8: 255,9 MB, apto para CPU y equipos sin GPU.
- GPU recomendadas: no disponible dato especifico; el modelo esta optimizado para CPU y entornos limitados.
- Cabe en GPU consumer de forma holgada (cualquier GPU con >= 1-2 GB de VRAM puede ejecutar pesos completos; con ONNX INT8 puede incluso prescindir de GPU).
- Opciones de despliegue: `transformers` (PyTorch), `onnxruntime`, `tamarillo-guardrails[onnx]`, `lm-sys/RouteLLM` (`BERTRouter`), `@huggingface/transformers` (Transformers.js), Hugging Face Spaces WASM y Text Embeddings Inference.
- Latencia: 27,3 ms en CPU a 64 tokens con ONNX Gather-INT8 (dato oficial del autor). Throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enrutado LLM | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tamarillo/prompt-complexity-router-small | 140,6 M | 2.048 (RoPE 8K) | Si (RouteLLM drop-in) | Apache-2.0 | Hugging Face + PyPI + ONNX + WASM |
| `jhu-clsp/mmBERT-small` (modelo base) | ~140 M | Segun config ModernBERT | No (evaluado como encoder multilingue) | Apache-2.0 (según autor del base) | Hugging Face |
| Clasificadores de enrutado RouteLLM (BERTRouter con checkpoints propios) | Variable | Variable | Si | Segun checkpoint | `lm-sys/RouteLLM` |

No se dispone de datos de benchmarks comparativos ni de otros enrutadores especificos con el mismo proposito en la informacion disponible.

## Limitaciones y advertencias

- Es un clasificador, no un generador: no debe usarse para generar texto ni como evaluador de calidad de respuestas.
- La etiqueta de complejidad es una estimacion; los umbrales (como 0,29) deben calibrarse con datos propios del dominio antes de usarse en produccion.
- Ventana de contexto de 2.048 tokens: los prompts mas largos deben truncarse, lo que puede distorsionar la clasificacion.
- Riesgo de alucinacion de clasificacion: prompts ambiguos o fuera de dominio pueden recibir una etiqueta poco fiable.
- Idiomas: el entrenamiento cubre 16 idiomas, pero no se aportan metricas por idioma; el rendimiento en idiomas distintos del ingles no esta documentado publicamente.
- Sesgos: no se documentan analisis de sesgo del dataset ni de la calibracion por idioma o dominio.
- Licencia Apache-2.0: permite uso comercial con atribucion y avisos, sin restricciones adicionales documentadas.
- En produccion, conviene combinar el enrutado con un mecanismo de fallback (por ejemplo, reenviar al modelo fuerte en caso de baja confianza) y monitorizar la deriva del distribucion de completitud.

## Enlaces

- Hugging Face: https://huggingface.co/Tamarillo/prompt-complexity-router-small
- Demo en Space (WASM): https://huggingface.co/spaces/Tamarillo/prompt-complexity-router-demo
- Paquete PyPI: https://pypi.org/project/tamarillo-guardrails/
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Dataset: https://huggingface.co/datasets/Tamarillo/prompt-routing-complexity-2026
