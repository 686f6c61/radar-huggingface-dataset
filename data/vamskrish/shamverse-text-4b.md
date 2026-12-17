# vamskrish/shamverse-text-4b

## Resumen

ShamVerse Text 4B es un adaptador PEFT (QLoRA) publicado por el usuario vamskrish sobre el modelo base Qwen/Qwen3.5-4B, orientado a una tarea muy concreta: responder preguntas en ingles sobre registros breves de texto, devolviendo la respuesta junto con el identificador de la evidencia citada o una abstención explícita cuando no hay soporte suficiente. No es un modelo entrenado desde cero ni una mejora general de instrucciones, sino un piloto de investigación con un contrato de salida JSON estricto.

El adaptador aplica LoRA de rango 8 y alpha 16 sobre las proyecciones query y value de la atención del camino de texto de Qwen3.5-4B. Aunque el modelo base es multimodal, este piloto solo entrena y evalúa la ruta textual, sin evaluación de visión. El entrenamiento se realizó con 120 registros sintéticos y una secuencia máxima de 512 tokens, lo que acota el alcance real del adaptador a entradas cortas.

Su relevancia radica en el enfoque de "grounded question answering" con abstención verificable: el modelo debe devolver `{"answer": ..., "evidence": ...}` o `{"answer": null, "evidence": null}`, y el sistema debe validar la cita en la aplicación. Es un ejemplo de adaptador pequeño y reproducible (60 pasos, una Tesla T4) para evaluar contratos de salida estrictos, no un modelo listo para producción general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre Qwen/Qwen3.5-4B; rango 8, alpha 16 en proyecciones query y value de atención de texto |
| Parametros totales | No disponible (adaptador LoRA; el base Qwen3.5-4B tiene 4B) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible de forma nativa; el entrenamiento usó un tope de 512 tokens y entradas mayores no están verificadas para este adaptador |
| Tipos de cuantizacion | QLoRA durante el entrenamiento; cuantizaciones de inferencia no especificadas |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`adapter_model.safetensors`, `adapter_config.json`) |

## Arquitectura y entrenamiento

El adaptador se monta sobre la revisión `851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a` de Qwen/Qwen3.5-4B, un modelo base multimodal del que aquí solo se utiliza la ruta de texto. El flujo es: pregunta más registros fuente numerados → tokenizador de texto y plantilla de chat → ruta de lenguaje de Qwen3.5 con LoRA en atención → respuesta y registro fuente en JSON. Los LoRA se aplican a las proyecciones query y value de la atención con rango 8 y alpha 16.

El entrenamiento fue un piloto QLoRA con 120 registros sintéticos y un conjunto de validación de 36 con entidades y valores distintos. Las tres particiones son de igual tamaño: respuestas soportadas, evidencia ausente y registros en conflicto. Se planificaron 60 pasos de actualización, 2 microbatches por paso y un tope de secuencia de 512 tokens. La ejecución registrada en Kaggle (versión `383896228`) duró 659,1 segundos (0,183 horas) con una Tesla T4 activa y 60 pasos completados. No se documentan fases de RLHF, DPO ni otras técnicas de alineamiento.

## Capacidades

- Generación de texto en ingles orientada a respuesta sobre registros cortos.
- Question answering con evidencia: devuelve la respuesta y el identificador del registro citado en JSON.
- Abstención explícita: devuelve `{"answer": null, "evidence": null}` cuando falta soporte o los registros entran en conflicto.
- Cumplimiento de contrato de salida JSON estricto (sin claves extra ni duplicadas) en el conjunto de evaluación.
- Manejo de tres escenarios: respuesta soportada, evidencia ausente y registros conflictivos.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de razonamiento ampliado; el autor indica explícitamente que los resultados no establecen idoneidad para esas tareas.

## Casos de uso

- Extracción de campos sobre registros estructurados breves: dado un conjunto de registros numerados con IDs estables, el modelo devuelve el valor solicitado y el ID de la fuente, útil para pipelines de extracción con trazabilidad.
- Verificación de citas en sistemas documentales: el adaptador produce la cita y la aplicación comprueba de forma independiente que el registro citado respalda la respuesta antes de aceptarla.
- Detección de evidencia ausente: en flujos donde la pregunta no está cubierta por los registros, el modelo devuelve abstención en lugar de inventar, lo que permite derivar a revisión humana.
- Resolución de conflictos entre fuentes: cuando dos registros discrepan, el adaptador devuelve abstención, adecuado para alertar de inconsistencias en bases de datos.
- Evaluación de contratos JSON en investigación: sirve como banco de pruebas para medir la capacidad de un modelo de 4B de emitir JSON exacto bajo instrucciones estrictas.
- Prototipado de asistentes de consulta sobre catálogos cortos: con entradas por debajo de 512 tokens, puede integrarse en demos de consulta de inventarios, fechas de envío o fichas de producto en ingles.
- Base para fine-tuning posterior: al ser un adaptador LoRA pequeño y reproducible, puede reutilizarse como punto de partida en experimentos de grounded QA con datos propios.

## Benchmarks y rendimiento

Resultados publicados por el autor en el conjunto de validación de 36 ejemplos, medidos como coincidencia exacta del objeto JSON (respuesta y evidencia):

| Coincidencia estricta de respuesta y evidencia | Baseline | Adaptado |
|---|---:|---:|
| Soportada | 0/12 | 10/12 |
| Ausente | 0/12 | 9/12 |
| Conflictiva | 0/12 | 11/12 |
| Total | 0/36 | 30/36 |

El autor advierte que estas cifras incluyen la capacidad de emitir JSON exacto, no solo de comprender la fuente, y que no demuestran idoneidad para chat arbitrario, decisiones sobre registros privados, tareas multilingües, tool calling ni razonamiento de contexto largo.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el adaptador se entrenó con QLoRA en una Tesla T4 (16 GB) sobre el base de 4B.
- GPU recomendadas: no especificadas por el autor; por el tamaño del base (4B), cabría esperar ejecución en GPUs consumer de gama alta con cuantización, aunque no hay datos publicados para este adaptador.
- Cabe en GPU consumer: no confirmado en la información disponible.
- Opciones de despliegue: carga mediante Transformers con `PeftModel.from_pretrained(base, adapter_repo_or_directory)` usando la revisión exacta del base y su tokenizador y plantilla de chat; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; solo se registra el tiempo de entrenamiento (659,1 segundos, 60 pasos, Tesla T4).

## Comparativa con modelos similares

No se han publicado comparativas con modelos alternativos en la información disponible. El autor solo reporta el baseline sin adaptador (0/36) frente al modelo adaptado (30/36) en su propio conjunto de evaluación.

## Limitaciones y advertencias

- Alcance muy restringido: entrenado con 120 registros sintéticos y evaluado con 36; no establece rendimiento en dominios reales ni en datos privados.
- Solo ingles; no hay evaluación multilingüe.
- Sin soporte documentado de tool calling, agentes, razonamiento multi-paso ni contexto largo; el tope de entrenamiento de 512 tokens no equivale a la ventana nativa del base y entradas mayores no están verificadas.
- Sin evaluación de visión pese a que el base es multimodal.
- Riesgo de alucinación: el propio autor indica que el texto generado es no confiable y que la aplicación debe verificar de forma independiente tanto la evidencia como la respuesta.
- El contrato JSON no garantiza que el registro citado respalde la respuesta; un JSON parseable no equivale a una respuesta verificada.
- En streaming, los fragmentos incompletos deben tratarse como texto hasta validar el JSON final.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el adaptador depende del modelo base Qwen/Qwen3.5-4B, cuyos términos deben respetarse por separado.
- El repositorio no incluye pesos fusionados, credenciales, chats de producción ni estado del optimizador; los pesos públicos no implican un endpoint de inferencia disponible.
- Los resultados de la tabla incluyen la capacidad de emitir JSON exacto, por lo que no deben interpretarse como comprensión lectora pura.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/vamskrish/shamverse-text-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Esquema de petición de referencia: request.schema.json (en el repositorio)
- Esquema de salida: schema.json (en el repositorio)
- Ejecución de entrenamiento en Kaggle: versión 383896228 (referenciada en la model card)
