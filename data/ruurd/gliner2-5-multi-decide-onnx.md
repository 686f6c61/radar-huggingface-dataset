# Ruurd/GLiNER2.5-multi-Decide-ONNX

## Resumen

GLiNER2.5-multi-Decide-ONNX es una conversión a ONNX del modelo fastino/GLiNER2.5-multi-Decide, publicada por Ruurd para su uso en el navegador a través de WebGPU dentro del proyecto Clinstruct. No es un modelo generativo: se trata de un encoder especializado en clasificación de documentos sobre etiquetas de enum definidas en tiempo de inferencia, sin generación de texto libre ni extracción de spans de evidencia. Su propósito es decidir, para cada campo candidato proporcionado por el usuario, cuál de las etiquetas disponibles aplica, devolviendo null cuando no hay candidatos válidos.

La relevancia de esta ficha radica en su carácter de artefacto de despliegue: los pesos se almacenan en FP16 pero la aritmética se mantiene en FP32 para preservar la compatibilidad con Chrome WebGPU, y el pipeline de preprocesado (división de palabras y marcadores de esquema) se ha reimplementado en JavaScript. Esto implica que no funciona con un cargador ONNX genérico de generación de texto, sino que requiere el adaptador gliner.worker.ts y el módulo gliner.ts de Clinstruct.

El repositorio ocupa 0,6 GB y se distribuye bajo licencia Apache 2.0. Al no disponer de datos públicos de benchmarks ni de especificaciones detalladas del modelo base en la información proporcionada, esta ficha distingue explícitamente entre lo que la model card documenta y lo que queda como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer con cabezas de clasificación, encoder de fronteras y scorer de spans aprendido (GLiNER2) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 4096 tokens (límite del adaptador, incluye el esquema) |
| Tipos de cuantizacion | Pesos en FP16 (almacenamiento), aritmética en FP32 |
| Idiomas soportados | no disponible (el modelo base se denomina "multi") |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (onnxruntime, WebGPU) |

## Arquitectura y entrenamiento

El modelo base GLiNER2.5-multi-Decide es un sistema de extracción de información basado en GLiNER2 que combina un encoder transformer con varias cabezas especializadas: un clasificador, un encoder de fronteras, un módulo de marginales y un scorer de spans aprendido. La conversión a ONNX reproduce fielmente estas operaciones, mientras que el preprocesado determinista (división de palabras, marcadores de esquema, pooling de candidatos y planificación de intervalos) se ha portado a JavaScript. No se añaden reglas de normalización clínica.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. La model card indica únicamente que se trata de una conversión de paridad respecto al checkpoint original en PyTorch, validada con tolerancias de 0,003 en clasificación y 0,005 en spans y atributos sobre identificadores de token y enrutamiento idénticos.

## Capacidades

- Clasificación de documentos sobre etiquetas de enum definidas en tiempo de inferencia.
- Decisión multi-etiqueta restringida a los candidatos proporcionados; devuelve null para campos sin candidatos.
- Retención de puntuaciones por etiqueta, menciones de soporte y offsets UTF-16 de navegador (text.slice(start,end)).
- Selección de la mención de mayor confianza como resultado escalar cuando hay varias menciones.
- En el paquete multitarea, los campos distintos de Decide devuelven spans literales.
- No incluye generación de texto libre, razonamiento aritmético ni reescritura de diagnósticos.
- No incluye chunking automático, registros, relaciones, salida multi-etiqueta ni interfaz de decodificación restringida en el adaptador de navegador.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Clasificación de documentos clínicos en el navegador: el adaptador permite cargar el modelo vía WebGPU y clasificar notas o informes contra un conjunto de etiquetas enum predefinidas, sin enviar datos a un servidor, lo que resulta adecuado para entornos con requisitos de privacidad.
- Etiquetado de campos estructurados en formularios: dado un esquema de campos candidatos, el modelo decide qué etiqueta aplica a cada uno y devuelve null cuando ninguno es válido, integrándose en flujos de captura de datos.
- Extracción de menciones con offsets: al conservar los offsets UTF-16 y las menciones de soporte, permite resaltar en la interfaz las evidencias que respaldan cada decisión, útil en herramientas de revisión humana.
- Preprocesado de pipelines de información clínica: dentro de Clinstruct, el modo Extract → ONNX WebGPU → GLiNER2.5-multi-Decide-ONNX encaja como primer paso de clasificación antes de un modelo generativo que realice tareas aritméticas o de reescritura.
- Validación de paridad en migraciones: el archivo parity-validation.json permite comprobar que la conversión ONNX reproduce el comportamiento del checkpoint PyTorch original, útil para equipos que migran inferencia a WebGPU.
- Despliegue en aplicaciones web sin backend de inferencia: al ejecutarse en Chrome WebGPU con pesos FP16 y aritmética FP32, permite distribuir la clasificación directamente en el cliente, reduciendo costes de infraestructura.
- Filtrado previo de candidatos en sistemas de extracción: la decisión sobre etiquetas enum acota el espacio de búsqueda antes de aplicar un modelo generativo o un extractor de spans más costoso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente documenta validaciones de paridad frente al checkpoint original (tolerancias de 0,003 en clasificación y 0,005 en spans y atributos) y ejecuciones sintéticas en Chrome WebGPU, sin métricas de precisión, recall o F1 sobre conjuntos de evaluación públicos.

## Requisitos de hardware

- VRAM estimada: no disponible; el repositorio ocupa 0,6 GB y los pesos se almacenan en FP16, pero no se especifica el consumo en ejecución.
- GPU recomendadas: no disponibles; el adaptador está orientado a Chrome WebGPU, por lo que requiere un navegador compatible con dicha API.
- Compatibilidad con GPU de consumo: no confirmada explícitamente; depende del soporte WebGPU del navegador y del hardware del usuario.
- Opciones de despliegue: onnxruntime con WebGPU a través del adaptador gliner.worker.ts de Clinstruct; no es compatible con cargadores ONNX genéricos de generación de texto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLiNER2.5-multi-Decide-ONNX (este) | no disponible | 4096 tokens | Clasificación sobre etiquetas enum en navegador | Apache 2.0 | Hugging Face, ONNX WebGPU |
| fastino/GLiNER2.5-multi-Decide | no disponible | no disponible | Clasificación y extracción GLiNER2 | no disponible | Hugging Face (checkpoint PyTorch) |
| Modelos GLiNER previos | no disponible | no disponible | Extracción de entidades zero-shot | no disponible | Hugging Face |

No se dispone de datos suficientes para comparar parámetros, rendimiento o contexto con alternativas de la misma categoría.

## Limitaciones y advertencias

- No es un modelo generativo: no realiza aritmética arbitraria ni reescritura de diagnósticos; para ello se requiere un modelo generativo o etiquetas candidatas explícitas.
- Las puntuaciones son preferencias del modelo, no certeza clínica calibrada ni una traza de razonamiento verbal.
- El límite de 4096 tokens incluye el esquema; las peticiones demasiado largas fallan en lugar de truncarse silenciosamente.
- No incluye chunking automático, registros, relaciones, salida multi-etiqueta ni interfaz de decodificación restringida en el adaptador de navegador.
- La validación de paridad establece equivalencia de conversión, no precisión clínica: en los ejemplos documentados tanto el modelo original como el convertido omiten algunas menciones de tabaquismo y clasifican mal algunas referencias alcohólicas no cuantificadas.
- Requiere el adaptador específico de Clinstruct; no funciona con un cargador ONNX genérico de generación de texto.
- No se dispone de información sobre sesgos, idiomas soportados ni restricciones adicionales de uso comercial más allá de la licencia Apache 2.0.
- El repositorio registra 0 descargas y 0 likes, por lo que no existe evidencia de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Ruurd/GLiNER2.5-multi-Decide-ONNX
- Modelo base: https://huggingface.co/fastino/GLiNER2.5-multi-Decide/tree/36e46e4c94b7307e8bd59b23b6dfa36519a23269
- Proyecto Clinstruct: https://github.com/RuurdKuiper/clinstruct
- Exportador de referencia: tools/gliner en el repositorio de Clinstruct
