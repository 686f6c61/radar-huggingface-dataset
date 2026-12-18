# ryugyosoft/llm-jp-4.1-32b-a3b-thinking-onw

## Resumen

`ryugyosoft/llm-jp-4.1-32b-a3b-thinking-onw` es una conversión del modelo japonés `llm-jp/llm-jp-4.1-32b-a3b-thinking` (desarrollado por el LLM-jp del Instituto Nacional de Informática de Japón, NII) para el motor de inferencia **onw**, que permite ejecutar LLM exclusivamente sobre NPU de Intel. Se trata de un transformer MoE de 32.000 millones de parámetros totales con aproximadamente 3.000 millones activos por token (8 de 128 expertos), con modo de razonamiento y soporte de tool calling en formato harmony.

La relevancia de esta ficha radica en que demuestra la viabilidad de ejecutar un MoE de 32B en hardware consumer con NPU Intel (Core Ultra 9 285HX, NPU 3720) a 5,8 tok/s, con un consumo de memoria de unos 17 GB y un peso descargable de 16 GB. El modelo está orientado a japonés e inglés, con licencia Apache 2.0, y no ha sido reentrenado: los pesos son una recuantización y reconstrucción del modelo base en bf16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (familia `qwen3_moe`), 32 capas |
| Parametros totales | 32B (aproximado, según model card) |
| Parametros activos | ~3B (8 de 128 expertos por token) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Expertos INT4 canal a canal; atención INT4 con grupo 128; capa de salida INT8; versión alternativa INT8 para expertos y atención |
| Idiomas soportados | Japonés (ja), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Formato del motor onw (OpenVINO/NPU), no safetensors ni GGUF estándar |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de 32 capas con 128 expertos y 8 activos por token, entrenado por LLM-jp (NII) desde cero con foco en japonés. La conversión a onw reorganiza cada una de las 32 capas en un grafo estático con la secuencia "expertos de la capa anterior → atención de esta capa → router", de modo que los expertos no se compilan en el grafo sino que se cargan dinámicamente: en cada paso solo se envían a la NPU los 8 expertos seleccionados. Los expertos se cuantizan a INT4 canal a canal, la atención a INT4 con grupo de 128 y la capa de salida a INT8 en un segmento independiente.

No consta información sobre el número de tokens de entrenamiento, composición del dataset ni si hubo etapas de RLHF o DPO. El proceso de conversión no implica entrenamiento: los pesos son una recuantización y reconstrucción del modelo base en bf16. La model card reporta fidelidad frente al original en CPU con decodificación por teacher forcing: 270 de 300 tokens coinciden en respuestas en japonés de 300 tokens, con una diferencia media de logits de 1,6 en el top-5.

## Capacidades

- Generación de texto con modo de razonamiento: el modelo siempre razona antes de responder y expone el razonamiento en `reasoning_content` cuando el modo pensamiento está activado.
- Tool calling mediante la API compatible con OpenAI (`tools`), en el mismo formato harmony que `llm-jp-4.1-8b`.
- Capacidad de agente y razonamiento multi-paso derivada del modo pensamiento y del soporte de herramientas.
- Multilingüe limitado a japonés e inglés.
- No se declara soporte de visión, audio ni otras modalidades.

## Casos de uso

- Asistentes en japonés sobre PC con NPU Intel: el modelo puede atender conversaciones en japonés de forma local sin GPU dedicada, aprovechando la NPU 3720 de procesadores Core Ultra con 5,8 tok/s de generación.
- Agentes con tool calling en entornos ofimáticos: la API compatible con OpenAI en `http://localhost:8000/v1` permite conectarlo a frameworks de agentes que envíen herramientas mediante `tools`, con razonamiento previo a la acción.
- Automatización de tareas en portátiles con poca memoria: con caché de 8 GB y lectura de expertos desde SSD funciona en equipos Lunar Lake de 16 GB a 3,4 tok/s, útil para asistentes locales sin conexión.
- Procesamiento de documentos en japonés en entornos con requisitos de privacidad: al ejecutarse en local sobre NPU, los datos no salen del equipo, lo que encaja en flujos internos de empresas japonesas.
- Evaluación e investigación de cuantización MoE en NPU: el repositorio sirve como referencia reproducible para medir fidelidad (270/300 tokens, diferencia de logits 1,6) frente al modelo bf16 en CPU.
- Integración en pipelines de desarrollo con API local: al exponer un endpoint compatible con OpenAI, puede sustituir a un modelo remoto en pruebas de integración de agentes sin coste de API.
- Despliegue en escritorios con 32 GB o más: la variante INT8 de 30 GB ofrece mayor fidelidad para casos donde la precisión prima sobre el tamaño.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo aporta métricas de fidelidad y rendimiento de ejecución:

| Metrica | Valor |
|---|---|
| Tokens coincidentes vs. bf16 (300 tokens en japonés) | 270/300 |
| Diferencia media de logits top-5 | 1,6 |
| Velocidad de generación (NPU 3720, Core Ultra 9 285HX, 192 GB) | 5,8 tok/s |
| Procesamiento de prompt | 94 tokens en 6,5 s |
| Velocidad con caché 8 GB y expertos en SSD (Lunar Lake 16 GB) | 3,4 tok/s |
| Tiempo de compilación inicial para NPU | ~7 minutos |
| Memoria usada (todo en RAM) | ~17 GB |

## Requisitos de hardware

- VRAM/RAM estimada: ~17 GB con todos los pesos en memoria; 16 GB de descarga; funciona con caché de 8 GB leyendo expertos desde SSD.
- Hardware objetivo: NPU Intel 3720 (Core Ultra 9 285HX) y, según la model card, equipos Lunar Lake de 16 GB.
- No requiere GPU dedicada; el motor onw está diseñado para ejecutar solo sobre NPU Intel.
- No consta soporte en vLLM, llama.cpp, Ollama ni TGI: el formato de pesos es específico de onw y OpenVINO/NPU.
- Latencia y throughput: 5,8 tok/s en NPU 3720; 94 tokens de prompt en 6,5 s; 3,4 tok/s en modo SSD con caché de 8 GB.
- Primera carga: ~7 minutos de compilación para NPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| llm-jp-4.1-32b-a3b-thinking-onw | 32B totales / ~3B activos | no disponible | 5,8 tok/s en NPU 3720 | Apache 2.0 | Hugging Face (onw) |
| llm-jp-4.1-32b-a3b-thinking (base) | 32B totales / ~3B activos | no disponible | no disponible (bf16 en CPU) | Apache 2.0 | Hugging Face |
| llm-jp-4.1-32b-a3b-thinking-int8-onw | 32B totales / ~3B activos | no disponible | no disponible | Apache 2.0 | Hugging Face (30 GB) |
| llm-jp-4.1-8b | 8B | no disponible | no disponible | Apache 2.0 | Hugging Face |

La comparativa se limita a variantes del mismo modelo base, ya que la información disponible no incluye otros MoE japoneses comparables con datos de rendimiento.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la información disponible; al ser un modelo entrenado principalmente en japonés, el comportamiento en otros idiomas puede degradarse.
- Riesgo de alucinación: no se reportan evaluaciones de alucinación; el modo pensamiento puede mitigarlo parcialmente pero no lo elimina.
- Idioma: solo japonés e inglés; no hay soporte declarado para castellano.
- Contexto: la longitud máxima de contexto no está documentada, lo que impide planificar tareas de contexto largo.
- Licencia Apache 2.0: permite uso comercial con atribución, pero el modelo base y la conversión comparten licencia; conviene revisar los términos del motor onw por separado.
- Dependencia de hardware: requiere NPU Intel y el motor onw 1.2.0 o superior; no es portable a GPU NVIDIA/AMD ni a los runners estándar.
- `max_tokens` debe ser de al menos 300 porque el razonamiento consume parte del presupuesto de tokens.
- Fidelidad imperfecta: 270/300 tokens coinciden con el bf16, por lo que hay divergencias en respuestas largas.
- El repositorio solo contiene pesos; el motor onw se descarga aparte.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ryugyosoft/llm-jp-4.1-32b-a3b-thinking-onw
- Modelo base: https://huggingface.co/llm-jp/llm-jp-4.1-32b-a3b-thinking
- Motor onw: https://huggingface.co/ryugyosoft/onw
- Documentación técnica de onw: https://huggingface.co/ryugyosoft/onw/blob/main/TECHNICAL.md
- Variante INT8: https://huggingface.co/ryugyosoft/llm-jp-4.1-32b-a3b-thinking-int8-onw
- README en inglés: https://huggingface.co/ryugyosoft/llm-jp-4.1-32b-a3b-thinking-onw/blob/main/README_en.md
