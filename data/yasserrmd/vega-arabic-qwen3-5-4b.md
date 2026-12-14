# yasserrmd/vega-arabic-qwen3.5-4b

## Resumen

Vega-arabic-qwen3.5-4b es un modelo de decisión tipada para árabe desarrollado por el usuario yasserrmd sobre la base del modelo Qwen3.5-4B de Alibaba. No es un modelo generativo: responde tres preguntas estructuradas sobre un tuit en árabe en una sola lectura, devolviendo sentimiento (positivo, negativo o neutro), probabilidad de sarcasmo (booleano) e identificación de dialecto (msa, egyptian, gulf o levantine). Cada respuesta viene acompañada de una probabilidad calibrada.

El modelo se construye mediante un ajuste fino con LoRA sobre el lector congelado Qwen3.5-4B, que se fusiona en un fichero `engine.safetensors` junto con su calibración en `vega_config.json`. El resultado es un snapshot autocontenido de 9,5 GB que incluye los pesos del backbone en el subdirectorio `backbone/`, lo que permite ejecución completamente offline o en entornos air-gapped sin descargas adicionales.

La relevancia de este modelo radica en su enfoque: en lugar de generar texto libre, aplica un motor físico de decisión (vega-U) que fuerza al lector a elegir entre opciones predefinidas y calibra las probabilidades de salida. Esto lo hace adecuado para pipelines de clasificación donde la interpretabilidad y la calibración importan más que la generación. Está entrenado y evaluado sobre el dataset ArSarcasm-v2 y otros conjuntos de prueba árabes, con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3.5-4B) con motor de decisión tipada vega-U |
| Parametros totales | 4B (modelo base Qwen3.5-4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Árabe (ar) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`engine.safetensors` + backbone en `backbone/`) |

## Arquitectura y entrenamiento

El modelo combina un lector transformer decoder-only (Qwen3.5-4B) congelado con un motor de decisión denominado vega-U, que actúa como capa de resolución física sobre las representaciones del lector. El ajuste fino se realiza mediante LoRA sobre el lector, y el adaptador resultante se fusiona en `engine.safetensors`. La calibración de las probabilidades de salida se almacena en `vega_config.json`. El modelo no genera texto: el motor vega-U selecciona la respuesta entre las opciones tipadas predefinidas (choice para sentimiento y dialecto, boolean para sarcasmo) y devuelve una probabilidad calibrada para cada una.

El entrenamiento se realizó sobre el dataset iabufarha/ArSarcasm-v2, que contiene tuits árabes anotados con sentimiento, sarcasmo y dialecto. Las preguntas utilizadas durante el entrenamiento están fijadas en `arabic_questions.json` y deben mantenerse exactamente iguales en inferencia, ya que el modelo fue ajustado sobre esa formulación concreta. El autor indica que el ajuste fino fusionado también se aplica a cualquier otra pregunta que se realice, aunque para tareas de decisión no relacionadas recomienda usar el motor vega-U estándar (nandakishorm/vega-U). No se especifican en la información disponible el número de tokens de entrenamiento, la composición detallada del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Clasificación de sentimiento en árabe con tres clases: positivo, negativo y neutro, con probabilidad calibrada.
- Detección de sarcasmo como probabilidad booleana calibrada.
- Identificación de dialecto árabe entre cuatro opciones: msa (árabe estándar moderno), egyptian, gulf y levantine.
- Decisión tipada: el modelo no genera texto libre, sino que elige entre opciones predefinidas y devuelve una probabilidad calibrada para cada respuesta.
- Ejecución offline y en entornos air-gapped gracias al snapshot autocontenido con backbone incluido.
- Procesamiento de una sola lectura por tuit para las tres preguntas simultáneamente.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generación de texto.

## Casos de uso

- Moderación de contenido en redes sociales: el modelo puede clasificar tuits árabes por sentimiento y detectar sarcasmo en una sola pasada, lo que permite priorizar revisiones humanas en función de la probabilidad calibrada de cada categoría.
- Análisis de opinión en mercados árabes: con la identificación de dialecto (gulf, egyptian, levantine, msa), las empresas pueden segmentar la percepción de marca por región lingüística y ajustar campañas según el dialecto predominante en las conversaciones.
- Monitorización de reputación en tiempo real: al devolver probabilidades calibradas, el modelo permite establecer umbrales de confianza para activar alertas automáticas cuando el sentimiento negativo o el sarcasmo superan un nivel determinado.
- Investigación sociolingüística: la clasificación de dialecto con probabilidad calibrada facilita estudios sobre distribución de dialectos en corpus de tuits y su evolución temporal, con la ventaja de que el modelo funciona offline sobre snapshots locales.
- Enriquecimiento de datasets: el modelo puede anotar automáticamente grandes volúmenes de tuits árabes con sentimiento, sarcasmo y dialecto, generando metadatos estructurados para entrenar otros modelos o para análisis posteriores.
- Sistemas de atención al cliente en árabe: integrado en un pipeline de clasificación, permite enrutar consultas de usuarios según su dialecto y tono emocional (incluido el sarcasmo) hacia agentes especializados o respuestas automatizadas.
- Detección de sarcasmo en encuestas de satisfacción: las respuestas sarcásticas en árabe pueden distorsionar métricas de satisfacción; este modelo permite filtrarlas con una probabilidad calibrada antes de agregar los resultados.

## Benchmarks y rendimiento

Resultados en el split de test oficial de ArSarcasm-v2 (2988 tuits). Base = motor vega-U zero-shot con el mismo lector y preguntas. ECE = error de calibración esperado (menor es mejor).

| Pregunta | n | Base acc | Base macro-F1 | Base ECE % | Merged acc | Merged macro-F1 | Merged ECE % |
|---|---|---|---|---|---|---|---|
| sentiment | 2988 | 0.494 | 0.422 | 8.41 | 0.685 | 0.636 | 3.27 |
| sarcasm | 2988 | 0.690 | 0.569 | 11.46 | 0.746 | 0.710 | 3.36 |
| dialect | 2986 | 0.322 | 0.202 | 8.78 | 0.587 | 0.398 | 5.16 |

Slice de dialecto gulf del split de test (319 tuits):

| Pregunta | n | Base acc | Base macro-F1 | Base ECE % | Merged acc | Merged macro-F1 | Merged ECE % |
|---|---|---|---|---|---|---|---|
| sentiment | 319 | 0.467 | 0.410 | 8.86 | 0.593 | 0.560 | 7.18 |
| sarcasm | 319 | 0.781 | 0.547 | 19.86 | 0.777 | 0.692 | 4.50 |
| dialect | 319 | 0.025 | 0.012 | 28.18 | 0.310 | 0.158 | 17.64 |

Comparativa con otros sistemas en cinco conjuntos de prueba:

| Sistema | ArSarcasm sentiment acc | ArSarcasm sarcasm F1 | ArSarcasm dialect F1 | QADI dialect F1 | QADI UAE tagged Gulf | iSarcasmEval F1 | iSarcasmEval F1-sarcastic | AJGT acc | HARD acc |
|---|---|---|---|---|---|---|---|---|---|
| vega-arabic Jais-3-0.9B | 0.690 | 0.712 | 0.397 | 0.371 | 0.542 | 0.688 | 0.472 | 0.922 | 0.850 |
| vega-arabic Qwen3.5-4B (este modelo) | 0.685 | 0.709 | 0.399 | 0.310 | 0.349 | 0.679 | 0.448 | 0.902 | 0.840 |
| vega-arabic Qwen3.5-0.8B | 0.648 | 0.679 | 0.335 | 0.264 | 0.328 | 0.645 | 0.392 | 0.825 | 0.816 |
| laya-ara | 0.460 | 0.632 | 0.172 | 0.281 | 0.578 | 0.578 | 0.252 | 0.810 | 0.797 |
| laya-multilingual | 0.505 | 0.524 | 0.216 | 0.239 | 0.406 | 0.496 | 0.076 | 0.790 | 0.773 |
| Qwen3.5-4B, prompted | 0.487 | 0.428 | 0.299 | 0.251 | 0.234 | 0.323 | 0.281 | 0.771 | 0.879 |
| Jais-3-0.9B, prompted | 0.675 | 0.515 | 0.175 | 0.091 | 0.000 | 0.501 | 0.274 | 0.900 | 0.710 |

## Requisitos de hardware

- VRAM estimada para inferencia: el snapshot completo ocupa 9,5 GB en disco, incluyendo backbone y motor. En FP16, un modelo de 4B requiere aproximadamente 8-10 GB de VRAM para los pesos, más memoria para el motor de decisión y el contexto.
- GPU recomendadas: A100, H100 o RTX 4090 para inferencia en FP16 sin cuantización. Para GPUs de menor VRAM, sería necesaria cuantización, aunque no se documentan tipos de cuantización disponibles en la información proporcionada.
- Cabe en GPU de consumo: sí, en GPUs con 12 GB o más de VRAM (RTX 3060 12GB, RTX 4070, RTX 4080, RTX 4090) si se ejecuta en FP16 o con cuantización adecuada, aunque no se especifican los formatos de cuantización soportados.
- Opciones de despliegue: la librería vegaml es el método documentado para cargar el modelo (`vegaml.load(path)`). No se documentan opciones de despliegue con vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque | Rendimiento destacado |
|---|---|---|---|---|---|
| vega-arabic-qwen3.5-4b | 4B | no disponible | Apache 2.0 | Decisión tipada sobre lector Qwen3.5-4B | ArSarcasm sentiment acc 0.685; sarcasm F1 0.709; dialect F1 0.399 |
| vega-arabic-jais-3-0.9B | 0.9B | no disponible | no disponible | Decisión tipada sobre lector Jais-3-0.9B | ArSarcasm sentiment acc 0.690; sarcasm F1 0.712; dialect F1 0.397 |
| vega-arabic-qwen3.5-0.8B | 0.8B | no disponible | no disponible | Decisión tipada sobre lector Qwen3.5-0.8B | ArSarcasm sentiment acc 0.648; sarcasm F1 0.679; dialect F1 0.335 |
| Qwen3.5-4B prompted | 4B | no disponible | no disponible | Generación con prompt directo | ArSarcasm sentiment acc 0.487; sarcasm F1 0.428; dialect F1 0.299 |

## Limitaciones y advertencias

- El modelo no genera texto: solo responde a las preguntas tipadas definidas en `arabic_questions.json`. Cualquier otra tarea de decisión requiere el motor vega-U estándar.
- La formulación exacta de las preguntas debe mantenerse; el modelo fue entrenado con esa redacción concreta y cambiarla puede degradar el rendimiento.
- La precisión de dialecto puede caer por debajo del baseline en el conjunto de test completo: el motor base etiqueta casi todo como MSA (77% del test), lo que infla la accuracy pero empeora el macro-F1. El macro-F1 es la métrica más justa para dialecto.
- En el slice de dialecto gulf (319 tuits), el sentimiento y el dialecto muestran un rendimiento notablemente inferior al del conjunto completo, con ECE más alto (7.18% y 17.64% respectivamente).
- Riesgo de alucinación: aunque el modelo no genera texto libre, las probabilidades calibradas pueden ser erróneas en dominios alejados de los datos de entrenamiento (tuits de ArSarcasm-v2).
- Cobertura lingüística limitada al árabe; no soporta otros idiomas.
- El modelo está entrenado sobre tuits, por lo que su rendimiento en textos formales, literarios o de otros dominios puede ser inferior.
- Aunque la licencia es Apache 2.0, el modelo base Qwen3.5-4B puede tener sus propias condiciones de uso que deben verificarse antes de un despliegue comercial.
- No se documentan sesgos específicos, pero al estar entrenado sobre datos de redes sociales, puede heredar sesgos presentes en el corpus.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yasserrmd/vega-arabic-qwen3.5-4b
- Modelo base Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Motor vega-U estándar: https://huggingface.co/nandakishorm/vega-U
- Repositorio de vegaml: https://github.com/NandhaKishorM/vegaml
- Dataset ArSarcasm-v2: https://huggingface.co/datasets/iabufarha/ArSarcasm-v2
- QADI: https://github.com/qcri/QADI
- iSarcasmEval: https://github.com/iabufarha/iSarcasmEval
- AJGT: https://github.com/komari6/Arabic-twitter-corpus-AJGT
- HARD: https://github.com/elnagara/HARD-Arabic-Dataset
