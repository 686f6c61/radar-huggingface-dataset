# samadpls/onepass-qwen3-0.6b-lora

## Resumen

onepass-qwen3-0.6b-lora es un adaptador LoRA en formato PEFT sobre el modelo base Qwen/Qwen3-0.6B, desarrollado por samadpls. No es un modelo generativo al uso: se trata de un modelo de decisión tipado que recibe un texto de estado y una o varias preguntas con opciones cerradas (sí/no, elegir una opción, seleccionar un nivel en una escala) y devuelve, en un único forward pass, una distribución de probabilidad sobre cada respuesta posible. La innovación central es que no genera texto libre, sino que lee las puntuaciones de los tokens correspondientes a las letras de las opciones, de modo que la salida no puede estar malformada.

El modelo está calibrado: se entrenó contra la proporción de anotadores humanos que eligieron cada respuesta, no contra una única etiqueta dura, lo que produce probabilidades mejor ajustadas que el modelo base. Entrena solo 20M de parámetros mediante LoRA sobre los 0.6B del modelo base, con rango 32 y alpha 64 aplicados a los módulos de atención y MLP de los 28 bloques del transformer.

Es relevante para pipelines de clasificación y enrutamiento donde se necesita una decisión estructurada, calibrada y barata en cómputo, sin riesgo de salidas inválidas. El adaptador ocupa 81 MB en fp32 y se distribuye con licencia Apache-2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) con adaptador LoRA (PEFT) |
| Parámetros totales | 0.6B (modelo base); 20M entrenados con LoRA |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (el autor publica una variante GGUF del modelo completo en otro repositorio) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT); GGUF disponible en el repositorio del modelo completo |
| Rango / alpha LoRA | 32 / 64, sin dropout |
| Módulos objetivo | q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj, down_proj (28 bloques) |
| Tamaño del adaptador | 81 MB (fp32) |
| Temperatura de calibración | 1.0 |
| Datos de entrenamiento | 68.061 textos con 138.928 preguntas de 19 datasets abiertos |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-0.6B, un transformer decoder-only. La capa LoRA se inserta en las proyecciones de atención (q, k, v, o) y en las proyecciones MLP (gate, up, down) de los 28 bloques, con rango 32 y alpha 64 y sin dropout, sumando 20M de parámetros entrenables sobre los 0.6B del modelo base.

El entrenamiento utiliza 68.061 textos con 138.928 preguntas procedentes de 19 datasets abiertos, entre ellos google/boolq, nyu-mll/multi_nli, alisawuffles/WANLI, google/civil_comments, google-research-datasets/paws, tals/vitaminc, PolyAI/banking77, clinc/clinc_oos, fancyzhx/dbpedia_14, google-research-datasets/go_emotions, nvidia/HelpSteer2 y brighter-dataset/BRIGHTER-emotion-intensities, además de conjuntos sintéticos de decisiones tipadas. La innovación técnica clave es el mecanismo de slots: el prompt presenta el estado y cada pregunta con sus opciones etiquetadas como letras (A, B, C...) seguidas de `Answer:`; las puntuaciones del modelo para esas letras en esa posición se convierten en probabilidades. Un placeholder fijo tras cada slot impide que una respuesta contamine la siguiente pregunta, de modo que todas las preguntas se resuelven simultáneamente en un solo paso. La calibración se realiza contra la distribución de anotaciones humanas (proporción de anotadores por opción), no contra etiquetas únicas, con temperatura de calibración 1.0.

## Capacidades

- Clasificación de texto con opciones cerradas: preguntas de sí/no, elección única entre varias opciones y selección de nivel en una escala.
- Salida de distribuciones de probabilidad calibradas por pregunta, todas resueltas en un único forward pass.
- Soporte de múltiples preguntas simultáneas sobre el mismo texto de estado, sin que las respuestas se filtren entre sí gracias al placeholder fijo.
- Decisiones tipadas sobre trazas de agentes, atención al cliente, facturas e incidentes de seguridad (categorías evaluadas en el benchmark).
- Capacidades multilingües: limitadas al inglés según la model card.
- No soporta tool calling ni function calling en el sentido habitual: no genera texto ni llamadas estructuradas, solo puntuaciones sobre opciones predefinidas.
- No dispone de modo thinking, visión ni audio.
- No es un modelo de razonamiento multi-step generativo; su "razonamiento" se limita a la lectura de puntuaciones en un solo paso.

## Casos de uso

- Enrutamiento de tickets de soporte: dado un mensaje de cliente, el modelo responde simultáneamente a preguntas como "¿procede reembolso?" (sí/no) y "¿qué equipo?" (billing, technical, etc.), devolviendo probabilidades calibradas que permiten umbralizar y escalar a un humano cuando la confianza es baja.
- Moderación de contenido: clasificar comentarios con preguntas de sí/no y escalas de intensidad (por ejemplo, emociones o toxicidad) usando los datasets de civil_comments, go_emotions y measuring-hate-speech sobre los que se entrenó.
- Clasificación de intenciones en asistentes conversacionales: elegir entre intenciones predefinidas (estilo banking77 o clinc_oos) en un único paso, con probabilidades que permiten decidir si derivar a un agente humano.
- Verificación de respuestas en pipelines RAG: responder a la pregunta "¿está la respuesta respaldada por el contexto?" (sí/no) para filtrar alucinaciones antes de mostrar la respuesta al usuario; el modelo fue evaluado en RAGTruth.
- Etiquetado de datos a escala: generar distribuciones de anotadores para conjuntos de entrenamiento o evaluación, aprovechando la calibración contra proporciones humanas en lugar de etiquetas duras.
- Análisis de trazas de agentes: decidir si una traza de agente cumple ciertos criterios tipados (categoría evaluada con precisión de 0.564 en el benchmark), útil en sistemas de observabilidad y control de calidad de agentes.
- Clasificación de facturas y documentos: preguntas cerradas sobre tipo de documento, validez o categoría (precisión de 0.614 en la categoría de facturas del benchmark).

## Benchmarks y rendimiento

Evaluado sobre el split de test de 400 casos (2.000 decisiones) de LocalLLaMA/typed-decisions, con las fórmulas del script de puntuación del propio benchmark. Accuracy: mayor es mejor; KL desde el gold, Brier y ECE: menor es mejor.

| Modelo | Accuracy | KL desde gold | Brier | ECE |
|---|---|---|---|---|
| Qwen3-0.6B sin fine-tuning | 0.311 | 0.888 | 0.428 | 0.306 |
| Frecuencias de etiquetas del split de train (ignora la entrada) | 0.481 | 0.327 | 0.181 | 0.036 |
| onepass 0.6B | 0.601 | 0.270 | 0.154 | 0.049 |

Desglose por tipo de pregunta y flujo de trabajo (onepass 0.6B):

| Categoría | Accuracy |
|---|---|
| Sí/no | 0.737 |
| Elegir una opción | 0.518 |
| Seleccionar nivel | 0.561 |
| Trazas de agentes | 0.564 |
| Atención al cliente | 0.630 |
| Facturas | 0.614 |
| Incidentes de seguridad | 0.596 |

Conjuntos humanos reservados (nunca vistos en entrenamiento):

| Conjunto | Siempre la respuesta más común | Accuracy antes → después |
|---|---|---|
| CondaQA (negación, sí/no) | 0.483 | 0.455 → 0.563 |
| Cosmos QA (sentido común, elegir una) | 0.260 | 0.282 → 0.373 |
| SummEval (calidad de resumen, nivel) | 0.651 | 0.504 → 0.265 |
| RAGTruth (¿respaldada la respuesta?, sí/no) | 0.768 | 0.704 → 0.752 |

El autor señala que la accuracy es mixta: empeora en SummEval y mejora poco en RAGTruth, aunque las probabilidades mejoran en los cuatro conjuntos (el KL desde el gold cae en todos).

## Requisitos de hardware

- El adaptador LoRA ocupa 81 MB en fp32; hay que sumar el modelo base Qwen3-0.6B (aproximadamente 1,2 GB en fp16).
- VRAM estimada: alrededor de 1,5-2 GB en fp16 para el modelo completo más el adaptador, con margen para el contexto y el estado de activaciones.
- Cabe holgadamente en GPU de consumo: RTX 3060, RTX 4060, RTX 4090 y similares; también en CPU para inferencia de baja latencia dado el tamaño.
- GPU de datacenter (A100, H100) innecesarias para el tamaño del modelo, aunque permiten mayor throughput por batching.
- Opciones de despliegue: transformers + PEFT (vía `PeftModel.from_pretrained`), y variante GGUF del modelo completo para llama.cpp u Ollama.
- Latencia y throughput: no disponibles en la información proporcionada; al ser un único forward pass sin generación autoregresiva, la latencia por consulta es sustancialmente menor que la de un modelo generativo del mismo tamaño.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|
| onepass 0.6B (este adaptador) | 0.6B (20M LoRA) | No disponible | Decisión tipada calibrada, un solo paso | Apache-2.0 |
| onepass 1.7B (misma familia) | 1.7B (LoRA) | No disponible | Decisión tipada calibrada, un solo paso | Apache-2.0 |
| Qwen3-0.6B sin fine-tuning | 0.6B | No disponible | Generación de texto general | Apache-2.0 |

La comparación con clasificadores BERT pequeños o modelos de clasificación dedicados no está disponible en la información proporcionada. Frente al Qwen3-0.6B base, onepass mejora la accuracy de 0.311 a 0.601 y reduce el ECE de 0.306 a 0.049 en el benchmark typed-decisions.

## Limitaciones y advertencias

- Solo inglés: la model card declara únicamente el idioma inglés, sin garantías para castellano u otros idiomas.
- Accuracy mixta en conjuntos reservados: empeora en SummEval (0.504 → 0.265) y la mejora en RAGTruth es marginal (0.704 → 0.752); no debe asumirse una mejora universal.
- No es un modelo generativo: no produce texto libre, tool calling ni razonamiento multi-step; solo puntúa opciones predefinidas.
- La calibración es buena pero no perfecta: ECE de 0.049, superior al 0.036 de la línea base de frecuencias de etiquetas, aunque con mejor accuracy y Brier.
- Riesgo de sesgo heredado de los datasets de entrenamiento (civil_comments, hate_speech_offensive, measuring-hate-speech, HelpSteer2), que pueden reflejar sesgos sociales y anotaciones subjetivas.
- Riesgo de alucinación conceptual: al no generar texto, no alucina en el sentido habitual, pero puede asignar alta probabilidad a opciones incorrectas cuando el estado de entrada está fuera de distribución.
- Licencia Apache-2.0 permite uso comercial, pero conviene verificar las licencias de los datasets de entrenamiento si se redistribuye el modelo.
- El repositorio solo contiene el adaptador; para uso directo hay que combinar con Qwen3-0.6B y replicar el formato exacto de prompt y slots (temperatura 1.0), o usar el modelo completo y los GGUF publicados por el autor.
- Longitud de contexto no documentada: no se especifica el límite de tokens del prompt, lo que limita la planificación en producción.

## Enlaces

- Adaptador en Hugging Face: https://huggingface.co/samadpls/onepass-qwen3-0.6b-lora
- Modelo completo: https://huggingface.co/samadpls/onepass-decision-qwen3-0.6b
- Variante GGUF: https://huggingface.co/samadpls/onepass-decision-qwen3-0.6b-GGUF
- Variante 1.7B: https://huggingface.co/samadpls/onepass-decision-qwen3-1.7b-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Código en GitHub: https://github.com/samadpls/onepass-decision-model
- Paquete PyPI: https://pypi.org/project/onepassai/
- Benchmark: https://huggingface.co/datasets/LocalLLaMA/typed-decisions
- Web del autor: https://samadpls.com
