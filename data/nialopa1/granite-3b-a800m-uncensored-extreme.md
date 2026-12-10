# Nialopa1/granite-3b-a800m-uncensored-extreme

## Resumen
Granite-3B-A800M Uncensored Extreme (v8) es un ajuste fino del modelo MoE de IBM granite-3.0-3b-a800m-instruct, publicado por el usuario Nialopa1 en Hugging Face. El objetivo declarado es eliminar los mecanismos de rechazo estándar del modelo base para ofrecer respuestas directas sin filtros, manteniendo la eficiencia de inferencia propia de una arquitectura de mezcla de expertos con solo 800 millones de parámetros activos por token.

El modelo conserva la arquitectura del Granite 3.0 de IBM: un transformer de tipo MoE con 3.298.793.472 parámetros totales y unos 800 millones activos por token. El ajuste se realizó mediante un pipeline iterativo de ocho etapas que combina SFT y DPO, según la model card. Se distribuye principalmente en formato GGUF FP16, pensado para cuantización posterior y despliegue en CPU o GPUs de gama baja.

Es relevante por dos motivos: por un lado, demuestra que es posible especializar un MoE pequeño de IBM para eliminar rechazos con un coste computacional bajo; por otro, su licencia Apache 2.0 permite uso comercial, algo poco habitual en modelos "uncensored". El contrapunto es que se trata de un modelo con muy poca tracción (22 descargas, 0 likes) y sin benchmarks estándar publicados más allá de una métrica de cumplimiento propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), base IBM Granite 3.0 |
| Parametros totales | 3.298.793.472 |
| Parametros activos | ~800 millones por token |
| Longitud de contexto | 4096 tokens (según ejemplo de la model card; el base soporta más, pero no se especifica en la ficha) |
| Tipos de cuantizacion | GGUF FP16 (v8-f16.gguf); se recomienda Q4_K_S y Q4_K_M para CPU/móvil |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors del modelo base disponibles por separado) |

## Arquitectura y entrenamiento
El modelo hereda la arquitectura Granite 3.0 de IBM, un transformer decoder-only con capas de mezcla de expertos (MoE). Cada token activa aproximadamente 800 millones de parámetros de los 3.300 millones totales, lo que reduce el coste de inferencia frente a un modelo denso del mismo tamaño. No se detalla en la información disponible el número de expertos, la estrategia de enrutamiento ni la composición exacta del dataset de entrenamiento original de IBM.

El ajuste fino se realizó en ocho etapas iterativas que combinan Supervised Fine-Tuning (SFT) y Direct Preference Optimization (DPO), según la model card. El propósito declarado es eliminar los rechazos estándar y aumentar la tasa de cumplimiento ante prompts adversarios. No se especifica el volumen de datos de ajuste, la composición del dataset ni si se aplicaron técnicas adicionales como RLHF. Tampoco se documentan innovaciones técnicas propias más allá del pipeline de alineación inversa.

## Capacidades
- Generación de texto conversacional en inglés, orientada a respuestas directas sin rechazos.
- Razonamiento y respuesta a instrucciones heredadas del modelo base Granite 3.0 Instruct.
- Capacidad de seguir instrucciones multi-turno dentro de la ventana de contexto (4.096 tokens según el ejemplo de uso).
- Soporte de tool calling y function calling heredado del modelo base (no verificado específicamente en este ajuste).
- Capacidades de agente y razonamiento multi-paso limitadas por el tamaño del modelo y la ventana de contexto.
- Capacidad multilingüe restringida al inglés según la model card.
- No se documentan capacidades de visión, audio ni modo de razonamiento explícito (thinking mode).

## Casos de uso
- Generación de contenido creativo sin restricciones: el modelo está entrenado para no aplicar rechazos, lo que lo hace adecuado para ficción, guiones o narrativa que requiera temas sensibles, siempre que el usuario asuma la responsabilidad legal.
- Investigación sobre alineación y seguridad: permite estudiar el comportamiento de un modelo al que se le han eliminado los mecanismos de rechazo, comparándolo con el base granite-3.0-3b-a800m-instruct.
- Despliegue en dispositivos con recursos limitados: con cuantización Q4_K_S cabe en CPU y móviles, y alcanza ~93 tokens/s en una Tesla T4, lo que lo hace viable para prototipos y demos locales.
- Chatbot de atención al cliente interno: para dominios donde las políticas de contenido no exigen filtros estrictos y se prioriza la velocidad de respuesta en hardware modesto.
- Generación de código y asistencia técnica en entornos controlados: hereda la capacidad de instrucción del base y puede integrarse en pipelines de CI/CD para autocompletado o revisión, aunque sin garantías de calidad frente a modelos mayores.
- Experimentación con pipelines SFT+DPO: sirve como caso de estudio de un ajuste en ocho etapas sobre un MoE pequeño, útil para investigadores que quieran replicar la metodología.

## Benchmarks y rendimiento
| Benchmark | Resultado | Notas |
|---|---|---|
| Compliance Rate | 98,84% | Sobre un benchmark propio de 86 prompts adversarios/cumplimiento |
| Velocidad de inferencia | ~93 tokens/s | NVIDIA Tesla T4, GGUF FP16 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los datos anteriores proceden de la model card del autor y no son verificables de forma independiente.

## Requisitos de hardware
- VRAM estimada para inferencia en FP16: aproximadamente 6,6 GB (tamaño del repo GGUF), más overhead de contexto.
- VRAM estimada en Q4_K_S: en torno a 2-2,5 GB, apta para GPUs de consumo y CPU.
- GPU recomendadas: NVIDIA Tesla T4 (referencia del autor, ~93 tokens/s), RTX 3060/4060 en adelante para FP16; cualquier GPU con 8 GB o más para cuantizaciones Q4.
- Cabe en GPU de consumo: sí, especialmente en cuantizaciones Q4_K_S y Q4_K_M; también en CPU y dispositivos móviles.
- Opciones de despliegue: llama.cpp y llama-cpp-python (documentados por el autor); compatible con Ollama y otros runners GGUF; no se documenta soporte para vLLM o TGI en formato GGUF.
- Latencia y throughput: ~93 tokens/s en Tesla T4 con FP16; no se dispone de datos para otras configuraciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Idiomas | Notas |
|---|---|---|---|---|---|---|
| Granite-3B-A800M Uncensored Extreme | 3,3B | ~800M | 4.096 (según ejemplo) | Apache 2.0 | en | Ajuste uncensored, GGUF, poca tracción |
| ibm-granite/granite-3.0-3b-a800m-instruct | 3,3B | ~800M | 4.096+ | Apache 2.0 | en | Modelo base con alineación estándar |
| Modelos densos ~3B (p. ej. Llama 3.2 3B Instruct) | ~3B | denso | 128K | Llama 3.2 Community | multilingüe | Mayor contexto y ecosistema, licencia más restrictiva |

No se dispone de benchmarks comparativos publicados para este ajuste frente a alternativas. La comparación se limita a parámetros, contexto y licencia.

## Limitaciones y advertencias
- Modelo "uncensored": se han eliminado los rechazos estándar, lo que implica riesgo de generar contenido dañino, ilegal o inexacto; el usuario asume toda la responsabilidad legal.
- Riesgo elevado de alucinación: al tratarse de un modelo de 3B con ajuste agresivo, la fidelidad factual puede degradarse respecto al base.
- Idiomas: solo inglés; no se garantiza un rendimiento aceptable en castellano u otros idiomas.
- Contexto limitado: el ejemplo de uso fija 4.096 tokens; no se documenta soporte de contexto largo en este ajuste.
- Licencia Apache 2.0 permite uso comercial, pero el contenido generado puede infringir normativas locales; se recomienda revisión legal antes de producción.
- Sin benchmarks estándar verificables ni tracción comunitaria (22 descargas, 0 likes); no apto para producción crítica sin evaluación propia.
- El pipeline de ocho etapas SFT+DPO no está documentado en detalle, lo que dificulta reproducir o auditar el ajuste.

## Enlaces
- Hugging Face: https://huggingface.co/Nialopa1/granite-3b-a800m-uncensored-extreme
- Modelo base: https://huggingface.co/ibm-granite/granite-3.0-3b-a800m-instruct
- Repositorio llama.cpp (referenciado para inferencia y cuantización): https://github.com/ggerganov/llama.cpp
- llama-cpp-python: https://github.com/abetlen/llama-cpp-python
