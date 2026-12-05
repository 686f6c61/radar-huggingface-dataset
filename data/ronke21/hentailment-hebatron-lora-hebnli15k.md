# ronke21/HEntailment-Hebatron-lora-hebnli15k

## Resumen

HEntailment-Hebatron-lora-hebnli15k es un adaptador LoRA publicado por el usuario ronke21 (Ron Keinan, en el contexto del trabajo con Reut Tsarfaty) sobre el modelo base Hebatron de HebArabNlpProject. Resuelve una tarea concreta: la inferencia de lenguaje natural (NLI) en hebreo, es decir, determinar si una hipótesis se deduce de una premisa (היסק / entailment), la contradice (סתירה / contradiction) o es neutral (ניטרלי / neutral). El adaptador se entrena sobre 15.000 filas equilibradas por clase del conjunto HebNLI, de origen traducido.

El interés del artefacto no está en el tamaño sino en el enfoque metodológico: el autor evalúa la transferencia cruzada entre tareas sobre cinco conjuntos de test del benchmark HEntailment (HeQ, QASem, HeSum, HebSummaries, Hebrew-Paraphrase), además de dos benchmarks traducidos (HebNLI y LCHAIM). Los resultados se publican como macro-F1 con media y desviación típica sobre tres semillas, lo que permite valorar la estabilidad del ajuste fino.

Se trata de un adaptador pequeño (repo de 1,8 GB, pesos en safetensors con configuración PEFT), licencia Apache 2.0 y uso previsto como generador de texto que emite una única palabra hebrea como etiqueta. No es un modelo de propósito general, sino una pieza especializada para pipelines de NLI en hebreo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only (modelo base Hebatron) |
| Parametros totales | no disponible (adaptador LoRA con r=16; los parametros del base no se detallan en la informacion proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Hebatron, no especificada) |
| Tipos de cuantizacion | no disponible (entrenamiento con paged AdamW 8-bit; no se documentan cuantizaciones de inferencia) |
| Idiomas soportados | hebreo (he) |
| Licencia | Apache 2.0 (se aplica tambien la licencia del modelo base a sus pesos) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Hebatron, un modelo de lenguaje causal de HebArabNlpProject, mediante LoRA con rango 16, alpha 32 y dropout 0,05. El entrenamiento usa tasa de aprendizaje 1e-4, hasta 3 épocas, optimizador paged AdamW de 8 bits, selección del mejor checkpoint por pérdida de validación y semilla 42. El conjunto de entrenamiento son 15.000 filas de HebNLI equilibradas por clase, con datos de origen traducido.

La innovación metodológica no está en la arquitectura sino en la formulación: la tarea NLI se resuelve como generación restringida a una de tres palabras hebreas, con decodificación greedy de 8 tokens nuevos y normalización posterior de la etiqueta. El prompt fija el formato (premisa, hipótesis y respuesta en una sola palabra), lo que convierte un clasificador de tres clases en una tarea de generación controlada. El paper asociado (EACL 2027) aborda la transferencia cruzada entre tareas para NLI, y los resultados se reportan sobre tres semillas para estimar la varianza.

## Capacidades

- Clasificación NLI en hebreo en tres clases: היסק (entailment), סתירה (contradiction) y ניטרלי (neutral).
- Generación de texto causal heredada del modelo base Hebatron.
- Respuesta a prompts en formato de plantilla con premisa e hipótesis.
- Evaluación mediante generación greedy con normalización de etiqueta.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingüe: el adaptador está entrenado y evaluado solo en hebreo.
- No se documenta modo thinking, visión ni audio.

## Casos de uso

- Detección de contradicciones en atención al cliente: dado un mensaje del cliente y una respuesta del agente, el modelo etiqueta si la respuesta se deduce, contradice o es neutral respecto a la política declarada, usando la plantilla de premisa e hipótesis.
- Verificación de resúmenes en hebreo: comparar un documento y su resumen generado para detectar afirmaciones no respaldadas (los resultados en HeSum y HebSummaries, aunque moderados, permiten este uso como filtro previo).
- Filtrado de pares pregunta-respuesta en bases de conocimiento: usar QASem para validar si una respuesta candidata es entailment de la pregunta-respuesta de referencia.
- Detección de paráfrasis y duplicados: con Hebrew-Paraphrase, comparar dos formulaciones y decidir si son equivalentes semánticas.
- Enriquecimiento de datasets de NLI en hebreo: generar etiquetas automáticas sobre pares de frases para preentrenar o aumentar corpus de entrenamiento.
- Moderación de contenido factual: marcar pares de afirmaciones donde una contradice a otra en foros o comentarios, aprovechando la clase סתירה.
- Evaluación de sistemas de generación en hebreo: usar el adaptador como métrica auxiliar de fidelidad entre fuente y salida.

## Benchmarks y rendimiento

Resultados de macro-F1 en test, comparando el checkpoint de la semilla 42 con la media ± desviación típica del paper sobre las semillas 42/43/44:

| Conjunto de test | Este modelo (semilla 42) | Paper: media ± SD |
|---|---:|---:|
| HeQ | 0,701 | 0,666 ± 0,071 |
| QASem | 0,718 | 0,717 ± 0,023 |
| HeSum | 0,517 | 0,495 ± 0,026 |
| HebSummaries | 0,467 | 0,458 ± 0,010 |
| Hebrew-Paraphrase | 0,489 | 0,496 ± 0,019 |
| HebNLI (traducido) | 0,899 | 0,902 ± 0,010 |
| LCHAIM (traducido) | 0,599 | 0,592 ± 0,021 |

Los conjuntos HebNLI y LCHAIM son benchmarks traducidos; los otros cinco son conjuntos de test de HEntailment. La diferencia entre el rendimiento en HebNLI (0,899) y en los conjuntos nativos (0,467-0,718) sugiere una brecha relevante entre datos traducidos y hebreo nativo.

## Requisitos de hardware

- VRAM estimada: no disponible para el adaptador de forma aislada; depende del modelo base Hebatron, cuyos parámetros no se detallan en la información proporcionada.
- El adaptador LoRA en sí ocupa un repo de 1,8 GB en safetensors, pero la inferencia requiere cargar el modelo base completo en bfloat16.
- GPU recomendadas: no disponible; el código de ejemplo usa `device_map="auto"` y `torch_dtype=torch.bfloat16`, lo que sugiere ejecución en GPU con memoria suficiente para el base.
- Compatibilidad con GPU de consumo: no confirmada en la información disponible.
- Opciones de despliegue: transformers + peft (documentado en la model card); vLLM, llama.cpp, Ollama y TGI no se mencionan.
- Latencia y throughput: no disponibles; la generación se limita a 8 tokens nuevos con decodificación greedy, lo que mantiene el coste por inferencia bajo en comparación con generación libre.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada. El propio paper reporta la comparación interna entre semillas, pero no frente a otros adaptadores o modelos de NLI en hebreo. Se indica "no disponible" para parámetros, contexto y rendimiento de alternativas.

| Modelo | Parametros | Contexto | Macro-F1 HebNLI | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HEntailment-Hebatron-lora-hebnli15k | no disponible (LoRA r=16) | no disponible | 0,899 | Apache 2.0 | Hugging Face |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El adaptador está entrenado solo en hebreo; no se espera un rendimiento fiable en otros idiomas.
- El entrenamiento se basa en HebNLI, un conjunto traducido; la caída de rendimiento en conjuntos nativos (0,467-0,718) frente al traducido (0,899) indica un posible sesgo hacia patrones de traducción.
- La evaluación depende de la normalización de la etiqueta generada; respuestas fuera de las tres palabras esperadas pueden requerir tratamiento adicional.
- Riesgo de alucinación inherente al modelo base de generación: el adaptador restringe la salida, pero no elimina la posibilidad de etiquetas incorrectas.
- La licencia Apache 2.0 del adaptador no sustituye la del modelo base Hebatron, que debe verificarse por separado para uso comercial.
- El modelo tiene 19 descargas y 0 likes en el momento de la consulta, lo que implica poca validación externa.
- No se documentan sesgos específicos, límites de contexto ni comportamiento en dominios fuera de los benchmarks evaluados.
- La varianza entre semillas es alta en HeQ (±0,071), por lo que el rendimiento en ese conjunto es inestable.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ronke21/HEntailment-Hebatron-lora-hebnli15k
- Modelo base: https://huggingface.co/HebArabNlpProject/Hebatron
- Paper: https://arxiv.org/abs/2611.37176
- Repositorio GitHub: https://github.com/Ronke21/HEntailment-Hebrew-NLI-Repurposing
- Dataset: https://huggingface.co/datasets/ronke21/HEntailment
