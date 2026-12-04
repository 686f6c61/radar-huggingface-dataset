# twanghcmut/bridgequant-libero-76m-v2

## Resumen

bridgequant-libero-76m-v2 es un modelo de visión-lenguaje-acción (VLA) orientado a robótica, desarrollado por el usuario twanghcmut (VLAOpt). Se trata de la versión 2 de un modelo de 76M de parámetros (TinyVL) que parte de un preentrenamiento en LIBERO-90 y se afina posteriormente sobre las cuatro suites de LIBERO. El modelo resuelve el problema de mapear observaciones visuales e instrucciones en lenguaje natural a secuencias de acciones motoras de un brazo robótico, dentro del ecosistema de benchmark LIBERO.

La relevancia del modelo radica en su tamaño reducido (65,6M de parámetros reales según safetensors) combinado con resultados competitivos en LIBERO-500, donde alcanza una media de 98,13 frente a los 97,15 del modelo de 76M entrenado desde cero. Incorpora innovaciones como un esquema de filas puente ligadas a pasos de chunk con solapamiento, un término de lenguaje en las consultas de grounding y una pérdida auxiliar `future_summary`. El modelo está pensado para investigación en manipulación robótica y evaluación de políticas VLA, no para despliegue comercial general.

Se distribuye bajo licencia "other" (no estándar), con pesos en formato safetensors y un bundle de configuración específico del loader de BridgeQuant. No se dispone de información sobre idiomas soportados ni de resultados en benchmarks de lenguaje general, ya que su ámbito es exclusivamente robótico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) BridgeQuant, TinyVL, con encoder de texto BERT-mini congelado |
| Parametros totales | 65.616.043 (según safetensors); denominado "76M" por el autor |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | safetensors (+ norm_stats.json, bridgequant_vla.yaml, config.json, metadata.json, train_config.yaml) |

## Arquitectura y entrenamiento

El modelo es un VLA de la familia BridgeQuant (BridgeQuantAsyncVLA), con un backbone visual-lenguaje TinyVL de aproximadamente 76M de parámetros nominales y un encoder de texto BERT-mini congelado cargado desde el Hub. La política se entrena con `init_empty_trainable=True` y los pesos entrenables se cargan mediante `load_trainable_weights`. La evaluación se realiza con `scripts/eval_libero.py` usando `--n-action-steps 16` (K = 16) y un paso de flow.

El entrenamiento parte del checkpoint preentrenado en LIBERO-90 (`twanghcmut/bridgequant-pretrain-76m-libero90`) y se afina durante 80.000 pasos sobre las cuatro suites de LIBERO (Long, Spatial, Goal, Object). Respecto al modelo de 76M entrenado desde cero, introduce varios cambios no separados entre sí: el preentrenamiento en LIBERO-90, filas puente ligadas a pasos de chunk con solapamiento de un grupo vecino (`expert.step_row_groups: 4`, `step_row_shared: 16`, `step_row_overlap: 1`), un término de lenguaje pequeño en las consultas de grounding y la pérdida auxiliar `future_summary`. El autor advierte que LIBERO-90 es dato in-domain, por lo que la mejora no constituye evidencia de generalización.

## Capacidades

- Generación de acciones motoras a partir de observaciones visuales e instrucciones en lenguaje natural (visión-lenguaje-acción).
- Manipulación robótica en las cuatro suites de LIBERO: Long, Spatial, Goal y Object.
- Evaluación de políticas con horizonte de acción de 16 pasos (K = 16) y un paso de flow.
- Grounding de lenguaje mediante un término específico en las consultas.
- Pérdida auxiliar `future_summary` para representación de estado futuro.
- No se documentan capacidades de tool calling, agentes multi-paso, generación de texto general, código, matemáticas, audio ni modo thinking.

## Casos de uso

- Evaluación de investigación en manipulación robótica: sirve como política de referencia en LIBERO-500 para comparar variantes de preentrenamiento y esquemas de chunking, dado que el autor publica medias de tres extracciones (1969/1959/1960 de 2000).
- Estudio de preentrenamiento in-domain: permite analizar cuánto aporta el preentrenamiento en LIBERO-90 frente al entrenamiento desde cero (98,13 frente a 97,15 de media), aislando el efecto en cada suite.
- Benchmark de robustez ante perturbaciones: con 73,3 en LIBERO-Plus (frente a 71,7 del modelo desde cero) es útil para medir degradación bajo instancias perturbadas.
- Reproducción de experimentos: el repositorio incluye `train_config.yaml` y el comando de evaluación, lo que facilita replicar los resultados con el mismo YAML.
- Base para fine-tuning en nuevas tareas de manipulación: al ser un modelo pequeño (65,6M parámetros reales, repo de 0,3 GB) puede afinarse con recursos modestos sobre nuevos conjuntos de demostraciones.
- Integración en pipelines de investigación con el loader de BridgeQuant: mediante `BridgeQuantAsyncVLA.from_pretrained` y `load_trainable_weights` se puede incorporar la política en bucles de evaluación automatizados.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card (LIBERO-500, 50 episodios por tarea, K = 16, un paso de flow, media de tres extracciones):

| Suite | Este modelo (v2) | 76M desde cero |
|---|---|---|
| Long | 97,00 | 94,80 |
| Spatial | 97,53 | 98,00 |
| Goal | 98,00 | 96,20 |
| Object | 100,00 | 99,60 |
| Media | **98,13** | 97,15 |

| Benchmark | Este modelo | 76M desde cero |
|---|---|---|
| LIBERO-Plus (10029 instancias perturbadas) | 73,3 | 71,7 |

Las tres extracciones de LIBERO-500 dieron 1969 / 1959 / 1960 aciertos de 2000. No se han publicado resultados de benchmarks de lenguaje general (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 65,6M de parámetros en safetensors, los pesos ocupan aproximadamente 0,26 GB en fp32 (el repo completo es de 0,3 GB), por lo que la inferencia cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no especificadas por el autor; por tamaño, cualquier GPU con al menos unos pocos GB de VRAM es suficiente, incluidas RTX 3060, RTX 4090 y GPUs de datacenter (A100, H100) sin necesidad de ellas.
- Cabe en GPU consumer: sí, por el reducido número de parámetros.
- Opciones de despliegue: el loader propio de BridgeQuant (`BridgeQuantAsyncVLA.from_pretrained` + `load_trainable_weights`) y el script `scripts/eval_libero.py` del repositorio `VLAOpt/bridgequant-async`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | LIBERO-500 (media) | LIBERO-Plus | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| bridgequant-libero-76m-v2 | 65,6M (nominal 76M) | no disponible | 98,13 | 73,3 | other | Hugging Face |
| bridgequant-libero-76m (desde cero) | 76M | no disponible | 97,15 | 71,7 | no disponible | Hugging Face |
| bridgequant-pretrain-76m-libero90 | 76M | no disponible | no disponible (checkpoint de preentrenamiento) | no disponible | no disponible | Hugging Face |

No se dispone de datos de otros modelos VLA comparables en la información proporcionada.

## Limitaciones y advertencias

- El propio autor advierte que LIBERO-90 es dato in-domain, por lo que la mejora frente al modelo desde cero no es evidencia de generalización.
- Los cambios respecto al modelo desde cero no están separados entre sí, lo que impide atribuir la mejora a una innovación concreta.
- Ámbito restringido a manipulación robótica en LIBERO; no es un modelo de propósito general ni de conversación.
- No se documentan sesgos conocidos, pero al entrenarse sobre un benchmark concreto puede heredar sus sesgos de distribución de tareas y objetos.
- Riesgo de alucinación de acciones fuera de la distribución de entrenamiento; no hay datos sobre comportamiento fuera de LIBERO.
- Licencia "other" no estándar: es necesario revisar los términos exactos antes de cualquier uso comercial; no se especifican restricciones en la información disponible.
- No se documentan idiomas soportados ni longitud de contexto.
- El despliegue requiere el bundle y el loader específicos de BridgeQuant, lo que limita la portabilidad frente a formatos estándar.
- Modelo con 0 descargas y 0 likes en el momento de la consulta; madurez y soporte comunitario limitados.

## Enlaces

- Hugging Face: https://huggingface.co/twanghcmut/bridgequant-libero-76m-v2
- Modelo base (preentrenamiento LIBERO-90): https://huggingface.co/twanghcmut/bridgequant-pretrain-76m-libero90
- Código: https://github.com/VLAOpt/bridgequant-async
