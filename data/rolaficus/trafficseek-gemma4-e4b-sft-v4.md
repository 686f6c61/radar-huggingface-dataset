# Rolaficus/trafficseek-gemma4-e4b-sft-v4

## Resumen

TrafficSeek Gemma-4-E4B (SFT v4) es un modelo de lenguaje y visión (VLM) especializado en la detección de infracciones de tráfico y en el razonamiento contrafactual sobre escenarios de colisión, desarrollado por Rolaficus (equipo liderado por AhmadSaeedZaidi) como participación en la competición White Circle Halo, en la pista `ft-gemma`. Se obtiene mediante ajuste supervisado (SFT) con LoRA en BF16 sobre el modelo base `google/gemma-4-E4B-it`, cuyos pesos se fusionan posteriormente en precisión BF16.

El modelo aborda un problema concreto: dada una secuencia visual de tráfico (bien sea un par contrafactual generado en el simulador BeamNG, bien un clip real de salpicadero de YouTube), debe determinar si se produce contacto o colisión, identificar el tipo de infracción y emitir una respuesta en formato JSON conforme a reglas. La innovación principal reside en el entrenamiento sobre pares contrafactuales verificados físicamente, lo que permite al modelo distinguir variaciones mínimas en la escena que cambian el resultado (contacto frente a casi-colisión).

Es relevante ahora porque demuestra que un ajuste fino relativamente ligero sobre un VLM de tamaño contenido (la familia Gemma 4 E4B) puede mejorar de forma sustancial métricas de razonamiento contrafactual y de detección de infracciones, pasando de un F1 de contacto de 0,1194 en el modelo base a 0,6935 en este checkpoint, sin sacrificar capacidades generales (retención del 87,5 % frente al 85,0 % del base). El repositorio ocupa 15,9 GB y se distribuye bajo licencia Gemma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision-language model) derivado de google/gemma-4-E4B-it; detalles internos no disponibles |
| Parametros totales | no disponible (el recuento no esta verificado; no se debe inferir del tamano del repo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los pesos publicados son BF16 fusionados) |
| Idiomas soportados | no disponible |
| Licencia | gemma (Gemma License) |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-E4B-it`, un VLM de la familia Gemma 4, y se post-entrena mediante Supervised Fine-Tuning (SFT) con adaptadores LoRA en BF16 sobre la infraestructura Halo (`whitecircle/halo`). Tras el entrenamiento, los pesos LoRA se fusionan con los del modelo base en BF16, dando lugar al checkpoint publicado en safetensors. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron etapas de RLHF o DPO; la model card menciona una ablación comparativa con SMPO (una variante de optimización por preferencias), pero el checkpoint publicado es la versión SFT.

El dato diferenciador del entrenamiento es el corpus: pares contrafactuales de colisión y casi-colisión generados en el simulador BeamNG con verificación física, junto con clips reales de infracciones de tráfico extraídos de vídeos de salpicadero de YouTube. Esta combinación de datos sintéticos físicamente consistentes y datos reales busca que el modelo aprenda a razonar sobre relaciones causales en la escena (qué cambio produce el contacto) en lugar de limitarse a patrones superficiales. La evaluación se realizó con semilla fija (`seed=42`) sobre una NVIDIA H100, con conjuntos de 114 pares de BeamNG, 34 pares contrafactuales, 106 clips de YouTube, 200 preguntas de DrivingVQA y 80 de retención general.

## Capacidades

- Comprensión de imágenes y vídeo de escenas de tráfico: identificación de vehículos, trayectorias y puntos de contacto.
- Razonamiento contrafactual: comparación de pares de escenas casi idénticas para determinar si el resultado cambia (contacto frente a casi-colisión).
- Detección y clasificación de infracciones de tráfico en clips reales de salpicadero.
- Generación de respuestas estructuradas en JSON conformes a reglas (formato NFR-SAFE-1), con alta tasa de cumplimiento (97,17 % en la evaluación).
- Reducción de falsos positivos en la detección de infracciones (precisión de 0,7830 frente a 0,4811 del base).
- Respuesta a preguntas de conducción de dominio general (DrivingVQA), aunque con rendimiento moderado (54,0 %).
- Retención de capacidades generales del modelo base (87,5 % en el conjunto de retención).
- Soporte de tool calling, agentes, modo thinking o capacidades de audio: no disponible en la información proporcionada.

## Casos de uso

- Análisis forense de siniestros: dado un par de fotogramas o clips de una colisión, el modelo determina si hubo contacto y qué variable de la escena lo provocó, apoyándose en su entrenamiento sobre pares contrafactuales verificados.
- Revisión automática de grabaciones de salpicadero: procesamiento por lotes de clips de YouTube o de flotas para clasificar infracciones y emitir informes JSON conformes a reglas, aprovechando la alta tasa de cumplimiento de formato.
- Generación de datos de entrenamiento para sistemas de conducción autónoma: el modelo puede etiquetar escenarios de casi-colisión y contacto en simuladores como BeamNG, sirviendo como anotador automático de pares contrafactuales.
- Validación de simuladores físicos: comparar la predicción del modelo sobre contacto frente a casi-contacto con la verdad física del simulador permite detectar discrepancias en el motor de simulación.
- Asistencia a peritos de seguros: clasificación preliminar de clips de siniestros para priorizar la revisión humana, con umbral de confianza ajustable según la métrica de falsos positivos.
- Investigación en razonamiento contrafactual visual: el checkpoint sirve como referencia reproducible (semilla fija, conjunto de evaluación público) para estudiar cómo el ajuste fino afecta a la consistencia contrafactual en VLMs.
- Moderación de contenido vial en plataformas: detección de clips que muestran infracciones graves para su revisión o etiquetado, con la ventaja de un formato de salida estructurado y verificable.

## Benchmarks y rendimiento

Resultados verificados con `seed=42` sobre 1× NVIDIA H100, según la model card:

| Metrica | Base (gemma-4-E4B-it) | SFT v4 (este checkpoint) |
|---|---:|---:|
| BeamNG Contact F1 (n=114) | 0,1194 | 0,6935 |
| BeamNG Contact Accuracy (n=114) | 0,4825 | 0,6667 |
| BeamNG Counterfactual Pair Consistency (n=34) | 0,0294 | 0,4706 |
| YouTube NFR-SAFE-1 JSON/Rule Compliance (n=106) | 0,9528 | 0,9717 |
| YouTube Violation Macro-F1 (n=106) | 0,2383 | 0,4163 |
| YouTube False-Positive Accuracy (n=106) | 0,4811 | 0,7830 |
| DrivingVQA Out-of-Domain Accuracy (n=200) | 0,4650 | 0,5400 |
| General Capability Retention (n=80) | 0,8500 | 0,8750 |

La model card indica además que SFT v4 superó a la ablación SMPO v4 en BeamNG Contact F1 (0,6935 frente a 0,6875), BeamNG Accuracy (66,7 % frente a 64,9 %), consistencia contrafactual (47,1 % frente a 41,2 %) y DrivingVQA (54,0 % frente a 52,0 %). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma fiable; el recuento de parámetros no está verificado y no debe inferirse del tamaño del repositorio (15,9 GB en BF16). Como referencia, los pesos en BF16 ocupan aproximadamente 15,9 GB, por lo que la inferencia en BF16 requiere al menos esa cantidad más el overhead de activaciones y caché KV.
- GPU recomendadas: la evaluación se realizó en 1× NVIDIA H100. Para BF16 se recomienda A100 (80 GB) o H100; con cuantización a 8 bits o 4 bits podría intentarse en GPUs de 24 GB, aunque no hay datos publicados que lo confirmen.
- ¿Cabe en GPU de consumo? No confirmado. En BF16 no cabría en una RTX 4090 (24 GB) sin cuantización; con cuantización agresiva es plausible, pero no está verificado.
- Opciones de despliegue: no se especifican en la model card; al ser un modelo Gemma con pesos safetensors, es compatible con stacks habituales como vLLM, TGI o transformers, y potencialmente con llama.cpp/Ollama si se generan cuantizaciones GGUF, aunque no se han publicado.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TrafficSeek Gemma-4-E4B SFT v4 | no disponible | no disponible | BeamNG Contact F1 0,6935; YouTube Macro-F1 0,4163 | gemma | Hugging Face (0 descargas) |
| google/gemma-4-E4B-it (base) | no disponible | no disponible | BeamNG Contact F1 0,1194; YouTube Macro-F1 0,2383 | gemma | Hugging Face |
| Ablacion SMPO v4 (mismo equipo) | no disponible | no disponible | BeamNG Contact F1 0,6875; DrivingVQA 52,0 % | gemma | No publicada como checkpoint |

No se dispone de información sobre otros VLMs especializados en tráfico comparables (por ejemplo, variantes de LLaVA o Qwen-VL ajustadas a dominio vial) en la documentación proporcionada, por lo que la comparativa se limita al modelo base y a la ablación del mismo equipo.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al entrenarse con clips de YouTube y simulador, puede heredar sesgos de geografía, condiciones de iluminación y tipo de vía presentes en esos datos.
- Riesgo de alucinación: no cuantificado; la consistencia contrafactual alcanza 0,4706, lo que indica que en más de la mitad de los pares el modelo no distingue correctamente el cambio causal.
- Rendimiento moderado en dominio general: DrivingVQA se queda en 54,0 %, y la detección de infracciones en YouTube tiene un Macro-F1 de 0,4163, insuficiente para sustituir la revisión humana en producción.
- Limitaciones de contexto e idioma: no se especifican la ventana de contexto ni los idiomas soportados; la model card está en inglés y no documenta capacidades multilingües.
- Restricciones de licencia: se distribuye bajo la Gemma License, que impone condiciones de uso (incluidas cláusulas de uso aceptable y obligaciones de atribución); debe revisarse antes de un uso comercial.
- Caveat de producción: el modelo tiene 0 descargas y 0 likes, sin pipeline declarado ni cuantizaciones publicadas; su madurez y soporte comunitario son mínimos.
- El recuento de parámetros no está verificado y el tamaño del repositorio no debe usarse para inferir VRAM ni requisitos de despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Rolaficus/trafficseek-gemma4-e4b-sft-v4
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Write-up público: https://huggingface.co/spaces/Rolaficus/trafficseek-vlm-writeup
- Dataset de entrenamiento y evaluación: https://huggingface.co/datasets/Rolaficus/trafficseek-v4-halo
- Halo (infraestructura de entrenamiento): `whitecircle/halo` (referenciado en la model card; no se proporciona URL directa)
