# Tamarillo/factcheck-gate-guard-base

## Resumen

Tamarillo/factcheck-gate-guard-base es un modelo de clasificación de texto de 307,5 millones de parámetros desarrollado por Tamarillo, pensado como una "puerta" de enrutamiento previa al fact-checking. Su tarea es binaria: decidir si un prompt entrante requiere verificación factual (`FACT_CHECK_NEEDED`) o si puede saltarse ese paso por tratarse de matemáticas puras, código o contenido creativo (`NO_FACT_CHECK_NEEDED`). Se presenta como sustituto directo de clasificadores previos como `vllm-sr/mmbert32k-factcheck-classifier-merged` y `vllm-sr/halugate-sentinel`, con el objetivo de ahorrar el coste de recuperación y verificación en pipelines de agentes.

El modelo se construye sobre el backbone `jhu-clsp/mmBERT-base` y se distribuye con licencia Apache-2.0, sin necesidad de `trust_remote_code` ni de PEFT. Soporta 14 idiomas (en, es, fr, de, pt, it, ja, zh, ru, ko, ar, pl, nl, tr) y una longitud de contexto de 2.048 tokens. La versión v2 que nos ocupa es la "flagship" de una familia de tres tamaños (tiny-en de 32M, small de 140,6M y base de 307,5M).

Su relevancia actual reside en que actúa como guardarraíl de bajo coste en arquitecturas de agentes y sistemas RAG: en lugar de lanzar siempre la recuperación documental o el verificador, un clasificador ligero filtra los prompts que no lo necesitan. El autor reporta un Macro-F1 medio OOD-2 de 0,9739 y una reducción de falsos positivos en prompts de código y matemáticas del 13× respecto a la versión v1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBertForSequenceClassification, backbone `jhu-clsp/mmBERT-base`) |
| Parametros totales | 307.531.778 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | FP32 y FP16 (ONNX); INT8 no incluido por deriva de paridad a 2.048 tokens |
| Idiomas soportados | en, es, fr, de, pt, it, ja, zh, ru, ko, ar, pl, nl, tr (14 idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (FP32 y FP16) |

## Arquitectura y entrenamiento

El modelo es un encoder ModernBERT para clasificación de secuencias, con dos etiquetas de salida (`0: NO_FACT_CHECK_NEEDED`, `1: FACT_CHECK_NEEDED`). Usa la clase estándar `ModernBertForSequenceClassification` de `transformers` (>= 4.48.0), por lo que no requiere código remoto ni adaptadores PEFT. La cabeza de clasificación se entrena sobre el backbone `jhu-clsp/mmBERT-base`, un encoder multilingüe de 307,5M de parámetros.

El entrenamiento combina varios corpus: el dataset propio `Tamarillo/factcheck-gate-boundary-2026` (30.006 ejemplos de entrenamiento y 4.868 de validación, con prompts de enrutamiento de permisos comerciales), `vllm-sr/fact-check-classification-dataset`, `OpenAssistant/oasst1`, `nvidia/HelpSteer2`, `microsoft/orca-math-word-problems-200k` e `ise-uiuc/Magicoder-OSS-Instruct-75K`. La composición busca separar consultas factuales de prompts de matemáticas, código y creatividad. El autor menciona una calibración de temperatura (valor 1,0206 en `calibration.json`) y reporta un ECE de validación de 0,0122. No se detallan el número total de tokens de entrenamiento ni si hubo RLHF o DPO, por lo que esos datos deben considerarse no disponibles.

Como innovación destacable, el modelo incluye versiones ONNX verificadas en paridad: `onnx/model.onnx` (FP32, 1173,7 MB, 53,58 ms en CPU a 64 tokens) y `onnx/model_fp16.onnx` (587,1 MB, con una diferencia máxima de probabilidad de 0,00002 en secuencias cortas y 0,00006 a 2.048 tokens). La versión INT8 se descartó deliberadamente tras observar una deriva de paridad de 0,093 a 2.048 tokens.

## Capacidades

- Clasificación binaria de prompts: decide si una consulta requiere fact-checking o no.
- Enrutamiento semántico multilingüe en 14 idiomas.
- Detección de consultas factuales de alta exigencia (recall duro del 99,42% según el autor).
- Filtrado de falsos positivos en prompts de matemáticas y código (tasa de falsos positivos del 0,83%).
- Integración como guardarraíl en agentes y pipelines multi-paso.
- Compatibilidad con `transformers`, ONNX Runtime y text-embeddings-inference.
- Soporte de calibración de temperatura para ajustar el umbral de decisión.
- No es un modelo generativo: no produce texto, solo etiquetas y probabilidades.

## Casos de uso

- Enrutamiento previo en pipelines RAG: antes de lanzar la recuperación documental, el gate clasifica el prompt y evita búsquedas innecesarias en consultas de código o matemáticas, reduciendo coste y latencia.
- Guardarraíl de agentes: en un agente multi-paso, el modelo decide en cada turno si conviene invocar el verificador de hechos, lo que limita llamadas a herramientas caras.
- Atención al cliente automatizada: filtra las consultas que contienen afirmaciones verificables (precios, fechas, políticas) frente a las puramente operativas, para derivar solo las primeras al módulo de verificación.
- Moderación de contenido generado: se coloca como prefiltro antes de un clasificador de alucinaciones, de modo que solo las respuestas con carga factual pasan al verificador semántico.
- Despliegue en el navegador o en el borde: la variante ONNX FP16 (587,1 MB) permite ejecutar el gate en CPU o en WebAssembly sin GPU, útil para asistentes locales.
- Investigación sobre enrutamiento semántico: sirve como línea base reproducible para comparar clasificadores de fact-checking en 14 idiomas con licencia permisiva.
- Procesamiento de documentación técnica multilingüe: clasifica consultas en inglés, español, francés, alemán, etc., para decidir si requieren consulta a una base de conocimiento.

## Benchmarks y rendimiento

Los datos provienen de la model card del autor y no han sido verificados de forma independiente.

| Metrica | factcheck-gate-guard-base (v2) | v1 base | vllm-sr/mmbert32k |
|---|---|---|---|
| OOD-2 Mean Macro-F1 | 0,9739 | 0,9429 | 0,8884 |
| OOD-2 Mean AUC | 0,9972 | no disponible | no disponible |
| Real Mixed OOD Macro-F1 | 0,9906 | 0,9157 | no disponible |
| Real Mixed OOD AUC | 0,9990 | no disponible | no disponible |
| Recall factual duro | 99,42% | no disponible | 93,17% |
| Tasa de falsos positivos en matemáticas/código | 0,83% | 10,83% | no disponible |
| Macro-F1 multilingüe (τ=0,50) | 0,9572 | 0,9701 | no disponible |
| AUC multilingüe | 0,9955 | no disponible | no disponible |
| Macro-F1 en Hybrid Boundary (n=60) | 1,0000 | no disponible | no disponible |
| Macro-F1 en 2K Multi-Turn sintético (n=300) | 1,0000 | no disponible | no disponible |
| ECE de validación | 0,0122 | no disponible | no disponible |
| Latencia CPU a 64 tokens | 53,6 ms (FP32) | no disponible | no disponible |

## Requisitos de hardware

- VRAM estimada: unos 0,6 GB en FP16 y 1,2 GB en FP32 para los pesos; el consumo real en GPU añade el overhead de activaciones, por lo que 2-3 GB son suficientes para lotes moderados.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; funciona bien en RTX 3060, RTX 4090, A10, L4, A100 y H100. Para lotes grandes conviene L4 o superior.
- Cabe en GPU de consumo: sí, en cualquier GPU moderna con 4 GB o más (RTX 3050 en adelante).
- Opciones de despliegue: `transformers` (pipeline de text-classification), ONNX Runtime (CPU, edge o GPU), text-embeddings-inference y endpoints compatibles.
- Latencia y throughput: 53,58 ms en CPU a 64 tokens con ONNX FP32; 7,6 ms en la variante tiny-en con INT8. No se publican cifras de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | OOD-2 Mean F1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Tamarillo/factcheck-gate-guard-base | 307,5M | 2.048 | 14 | 0,9739 | Apache-2.0 | Hugging Face |
| Tamarillo/factcheck-gate-guard-small | 140,6M | 2.048 | 14+ | 0,9668 | Apache-2.0 | Hugging Face |
| Tamarillo/factcheck-gate-guard-tiny-en | 32,0M | 2.048 | en | 0,9246 | Apache-2.0 | Hugging Face |
| vllm-sr/mmbert32k-factcheck-classifier-merged | 307,5M | no disponible | multilingüe | 0,8884 | no disponible | Hugging Face |

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto, solo una etiqueta binaria y una probabilidad; no sustituye a un verificador de hechos real.
- El umbral de decisión (0,50 por defecto) debe calibrarse según el caso; el autor recomienda aplicar la temperatura 1,0206 de `calibration.json`.
- La ventana de contexto está limitada a 2.048 tokens; prompts más largos se truncan y pueden perder la señal factual.
- El rendimiento multilingüe es inferior al de la versión v1 en F1 (0,9572 frente a 0,9701 a τ=0,50), aunque mejora en AUC.
- Los resultados de benchmarks proceden del autor y no se han verificado de forma independiente; los conjuntos de evaluación son parcialmente sintéticos o construidos por el propio autor.
- La cuantización INT8 no está incluida por deriva de paridad a 2.048 tokens; quien la necesite debe asumir pérdida de precisión.
- Riesgo de sesgo en la composición de los datasets de entrenamiento (oasst1, HelpSteer2, Orca-Math y Magicoder) que puede trasladarse a la frontera de decisión.
- Aunque la licencia es Apache-2.0, conviene revisar las licencias de los datasets base si se redistribuyen derivados.
- No se han publicado datos sobre sesgos demográficos ni evaluaciones de robustez frente a prompts adversarios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tamarillo/factcheck-gate-guard-base
- Dataset de entrenamiento: https://huggingface.co/datasets/Tamarillo/factcheck-gate-boundary-2026
- Demo interactivo en el navegador (WASM): https://huggingface.co/spaces/Tamarillo/factcheck-gate-guard-demo
- Variante small: https://huggingface.co/Tamarillo/factcheck-gate-guard-small
- Variante tiny-en: https://huggingface.co/Tamarillo/factcheck-gate-guard-tiny-en
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Modelo al que sustituye: https://huggingface.co/vllm-sr/mmbert32k-factcheck-classifier-merged
- Modelo al que sustituye (alternativo): https://huggingface.co/vllm-sr/halugate-sentinel
- Dataset vllm-sr: https://huggingface.co/datasets/vllm-sr/fact-check-classification-dataset
- Dataset OpenAssistant/oasst1: https://huggingface.co/datasets/OpenAssistant/oasst1
- Dataset nvidia/HelpSteer2: https://huggingface.co/datasets/nvidia/HelpSteer2
- Dataset microsoft/orca-math-word-problems-200k: https://huggingface.co/datasets/microsoft/orca-math-word-problems-200k
- Dataset ise-uiuc/Magicoder-OSS-Instruct-75K: https://huggingface.co/datasets/ise-uiuc/Magicoder-OSS-Instruct-75K
