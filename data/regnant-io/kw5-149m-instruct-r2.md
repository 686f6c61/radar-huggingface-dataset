# regnant-io/kw5-149M-instruct-r2

## Resumen

KW5 149M Instruct r2 es un modelo de lenguaje causal en suajili (kiswahili) desarrollado por Regnant, ajustado por instrucciones a partir del modelo base kw5-149M, que fue preentrenado con 1,97 mil millones de tokens. Con 149 millones de parámetros de transformer y 173,6 millones totales (las embeddings de entrada y la cabeza de salida no están atadas, por lo que se cuentan por separado), está diseñado para responder en suajili, detener la generación correctamente y producir un bloque opcional de razonamiento delimitado por etiquetas `mawazo`.

La motivación explícita del modelo es la abstención: su predecesor de 109M declinaba responder solo 1 de 40 preguntas sin respuesta posible, y su mezcla de entrenamiento contenía apenas 137 ejemplos de abstención sobre 107.150. r2 incorpora ejemplos de rechazo y logra declinar aproximadamente la mitad de esas preguntas (22 de 40), aunque también rechaza 3 de 30 preguntas fáciles que debería haber contestado.

Es un modelo deliberadamente pequeño y de recursos limitados, orientado a lenguas africanas de bajos recursos, con licencia Apache 2.0. Su utilidad principal es la lectura de pasajes y la comprensión en suajili, no la generación de prosa de alta calidad: el propio autor advierte que escribe peor que la generación anterior. Requiere un formato de prompt específico (BOS al inicio, parada en el token `<|end|>` con id 7) y una implementación de arquitectura propia que no carga con `AutoModelForCausalLM` estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con capas Canon (familia kw5v2), embeddings de entrada y cabeza de salida no atadas |
| Parametros totales | 173.608.448 (incluye embeddings y cabeza separadas); 149M de parámetros de transformer |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (repo en safetensors, ~0,7 GB; no se documentan cuantizaciones GGUF) |
| Idiomas soportados | Suajili (sw / kiswahili) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, con `modeling_kw5v2.py` propio y tokenizador SentencePiece (`tokenizer.model`) |

## Arquitectura y entrenamiento

El modelo es un transformer causal de 149M de parámetros con una innovación estructural destacable: capas Canon, que no existen en la familia Llama y que impiden cargarlo con un `AutoModelForCausalLM` convencional; el repositorio incluye el archivo `modeling_kw5v2.py` necesario para instanciarlo como `KW5V2ForCausalLM`. Las embeddings de entrada y la cabeza de salida están desatadas (`tie_embeddings: false` en `config.json`), una consecuencia de que el entrenamiento base se trasladó a TPU y entrenó dos tensores independientes; el ajuste por instrucciones heredó esa configuración. Si se reconstruye el modelo con embeddings atadas, ambas claves se escriben en el mismo almacenamiento y la embedding de entrada se convierte silenciosamente en la cabeza de salida.

El preentrenamiento del modelo base kw5-149M utilizó 1,97 mil millones de tokens. El ajuste por instrucciones (SFT) empleó una mezcla que incluía 137 ejemplos de abstención sobre 107.150 totales, y todos los ejemplos SFT comenzaban con el token BOS. El tokenizador es SentencePiece con símbolos definidos por el usuario (`<|user|>`, `<|assistant|>`, `<|end|>`), mientras que `<s>` es un símbolo de control que no se obtiene codificando la cadena, sino anteponiendo el id 1 manualmente. La generación debe detenerse en `<|end|>` (id 7), no en `</s>`. El autor indica que el proceso de exportación rechaza publicar si estas condiciones dejan de cumplirse. No se documentan detalles sobre RLHF, DPO ni composición completa del dataset.

## Capacidades

- Generación de texto y conversación multi-turno en suajili, con formato de chat `<|user|>` / `<|assistant|>` / `<|end|>`.
- Razonamiento opcional mediante un bloque delimitado por etiquetas `mawazo`, que el modelo puede emitir antes de la respuesta final.
- Comprensión lectora de pasajes: responde preguntas sobre textos reales de Wikipedia y TyDiQA.
- Abstención calibrada parcialmente: declina alrededor de la mitad de las preguntas sin respuesta posible, con una plantilla de rechazo que incluye un hueco para el sujeto.
- Detención controlada de la generación al alcanzar el token de fin, siempre que se configure correctamente el EOS.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni capacidades multilingües más allá del suajili.

## Casos de uso

- Respuesta a preguntas sobre documentación en suajili: el modelo lee pasajes de Wikipedia o TyDiQA y extrae la respuesta; es su punto más fuerte (43% de acierto en 250 preguntas), adecuado para asistentes de consulta sobre corpus acotados donde se pueda verificar la respuesta contra el texto fuente.
- Sistemas de preguntas frecuentes con abstención: al declinar cerca de la mitad de las preguntas sin respuesta, puede integrarse en un flujo donde la duda se derive a un humano en lugar de inventar, siempre que se añada una capa de validación porque la otra mitad de las veces responde con invenciones.
- Extracción de hechos en textos con información redundante: rinde mejor (54%) cuando un pasaje contiene dos hechos del mismo tipo y hay que elegir el correcto, útil en tareas de desambiguación sobre documentos estructurados.
- Prototipado e investigación en lenguas de bajos recursos: su tamaño (0,7 GB) y licencia Apache 2.0 permiten experimentar con ajuste fino y evaluación de modelos en suajili sin grandes presupuestos de cómputo.
- Educación y divulgación en suajili: puede generar explicaciones y esquemas sobre conceptos, aunque la calidad de la prosa es limitada y requiere revisión humana antes de publicarse.
- Filtrado y clasificación previa en pipelines de datos: como modelo pequeño y rápido, puede usarse para descartar o marcar contenido en suajili antes de pasarlo a un modelo mayor, aprovechando su capacidad de lectura de pasajes.
- Demostraciones y entornos con recursos mínimos: cabe en CPU y en GPU de consumo, y el ejemplo del autor se ejecuta tal cual en Google Colab, lo que lo hace apto para talleres y pruebas de concepto.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son evaluaciones internas del autor, no benchmarks estándar:

| Evaluacion | Resultado |
|---|---|
| Preguntas sobre pasajes reales de Wikipedia y TyDiQA (250 preguntas) | 43% de acierto |
| Pasajes con dos hechos del mismo tipo y elección del correcto | 54% de acierto |
| Preguntas sin respuesta posible (40) | 22 declinadas (55%) |
| Preguntas fáciles que debería responder (30) | 3 declinadas erróneamente (10%) |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa aproximadamente 0,7 GB en safetensors; en fp32 la inferencia requiere del orden de 1 GB o menos, y en fp16/bf16 alrededor de 0,4-0,5 GB de pesos.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; el modelo se ejecuta también en CPU, como demuestra el ejemplo del autor en Google Colab.
- Cabe en GPU de consumo: sí, en cualquier RTX, GTX o integrada con memoria suficiente; también en CPU.
- Opciones de despliegue: el modelo requiere su implementación propia (`modeling_kw5v2.py` con `KW5V2ForCausalLM`) y no carga con `AutoModelForCausalLM`; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kw5-149M-instruct-r2 | 149M transformer / 173,6M totales | No disponible | Suajili, instruct, abstención | Apache 2.0 | Hugging Face |
| kw5-149M-instruct | 109M (generación previa) | No disponible | Suajili, instruct | Apache 2.0 | Hugging Face |
| kw5-149M | 149M | No disponible | Suajili, base preentrenado (1,97B tokens) | Apache 2.0 | Hugging Face |

El autor compara r2 con kw5-149M-instruct: r2 lee mejor (mayor acierto en comprensión y abstención) pero escribe peor (prosa con etiquetas en inglés y generación que se alarga hasta el límite de tokens). No se dispone de datos de benchmarks comparativos con modelos de otras familias en la información proporcionada.

## Limitaciones y advertencias

- Calidad de generación limitada: el propio autor califica la muestra de salida como mala; ante una petición de definición breve produce un esquema en markdown con etiquetas en inglés y sigue generando hasta el límite de 200 tokens.
- Alucinación frecuente: la mitad de las preguntas sin respuesta posible reciben una invención, por ejemplo atribuir un nombre a un perro del vecino.
- Abstención no fiable: los rechazos son una plantilla con un hueco para el sujeto; el modelo aprendió dónde colocar un sustantivo, no cuándo usar la plantilla. Además rechaza erróneamente el 10% de preguntas fáciles.
- Precisión en comprensión lectora: falla aproximadamente la mitad de las veces (43% de acierto), por lo que no debe usarse sin verificación contra la fuente.
- Formato de prompt estricto: requiere BOS (id 1) antepuesto manualmente y parada en `<|end|>` (id 7); usar `</s>` hace que la generación continúe más allá del final de cada respuesta.
- Carga no estándar: no funciona con `AutoModelForCausalLM`; hay que usar el `modeling_kw5v2.py` incluido y respetar `tie_embeddings: false`.
- Cobertura lingüística exclusiva del suajili; no se documentan capacidades multilingües.
- Longitud de contexto no documentada; no se recomienda para tareas que dependan de ventanas largas.
- Licencia Apache 2.0 permite uso comercial, pero la baja fiabilidad del modelo hace necesaria una capa de validación en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/regnant-io/kw5-149M-instruct-r2
- Modelo base: https://huggingface.co/regnant-io/kw5-149M
- Generación anterior: https://huggingface.co/regnant-io/kw5-149M-instruct
- Sitio del autor (Regnant): https://www.regnant.io/
