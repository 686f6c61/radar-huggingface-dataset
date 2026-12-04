# tysirai/GOT-OCR-2.0-STR

## Resumen

GOT-OCR-2.0-STR es un modelo alojado (hosted) publicado por el usuario tysirai en Hugging Face, especializado en reconocimiento de texto en escena (scene text recognition, STR). No se trata de un modelo entrenado desde cero, sino de un envoltorio de inferencia zero-shot sobre los pesos originales de stepfun-ai/GOT-OCR-2.0-hf, un modelo de visión-lenguaje (VLM) de tipo end-to-end presentado en el paper "General OCR Theory: Towards OCR-2.0 via a Unified End-to-end Model" (Wei et al., arXiv:2409.01704, 2024).

El modelo resuelve la tarea de extraer texto a partir de imágenes, devolviendo dos salidas: las etiquetas de texto reconocidas (`text:labels`) y una máscara booleana de limpieza (`text:clean`). Su relevancia radica en que expone los pesos de GOT-OCR-2.0 bajo una interfaz estandarizada del ecosistema TysirAI, con licencia Apache-2.0 tanto para código como para pesos, lo que facilita su integración en pipelines de reconocimiento óptico de caracteres sin necesidad de gestionar manualmente el modelo base.

La información pública disponible es muy limitada: el repositorio tiene un tamaño de 0.0 GB (los pesos no se copian, se cargan desde el repositorio original), no registra descargas ni likes, y no se especifican parámetros totales, longitud de contexto ni idiomas soportados en la model card. La arquitectura subyacente corresponde a la del modelo GOT-OCR-2.0 original, un VLM end-to-end, pero los detalles concretos de tamaño y entrenamiento no se detallan en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM end-to-end (modelo base GOT-OCR-2.0); detalles no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (la model card menciona uso en bfloat16) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (codigo y pesos); datos de entrenamiento no divulgados |
| Formato de pesos | safetensors (tag del repo); pesos cargados desde stepfun-ai/GOT-OCR-2.0-hf en el commit d3017ef2c2c1 |

## Arquitectura y entrenamiento

El modelo es un envoltorio de inferencia sobre GOT-OCR-2.0, un modelo de visión-lenguaje end-to-end descrito en el paper "General OCR Theory" (arXiv:2409.01704). La arquitectura concreta del modelo base no se detalla en la model card proporcionada; se sabe que es un VLM y que procesa imágenes como entrada y produce texto como salida. El envoltorio TysirAI define una interfaz con una entrada de tipo imagen (`images`) y dos salidas: `text:labels` (texto reconocido) y `text:clean` (tensor booleano por lote que indica limpieza).

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO. La model card indica explícitamente que los datos de entrenamiento son "undisclosed" (no divulgados). La innovación técnica destacable del envoltorio es su configuración de inferencia: decodificación greedy, un máximo de 16 tokens nuevos, pesos en bfloat16 y eliminación de espacios en blanco y de los caracteres `'.,\!?` en ambos extremos de la respuesta. Los pesos se cargan desde el repositorio original de stepfun-ai en el commit d3017ef2c2c1 y no se copian en este repositorio.

## Capacidades

- Reconocimiento de texto en escena (STR): extrae texto a partir de imágenes de entrada.
- Salida estructurada con dos campos: etiquetas de texto (`text:labels`) y máscara de limpieza booleana (`text:clean`).
- Inferencia zero-shot sobre los pesos de GOT-OCR-2.0, sin reentrenamiento específico para esta tarea.
- Procesamiento por lotes: la interfaz declara dimensión de lote (B) en las salidas.
- Decodificación greedy con límite de 16 tokens nuevos, adecuada para cadenas de texto cortas.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, visión general, audio ni modo thinking en la información disponible.
- Capacidades multilingües: no disponibles (no se especifican idiomas).

## Casos de uso

- Digitalización de carteles y señalética: el modelo recibe imágenes de escenas y devuelve el texto reconocido, útil para inventariar texto en fotografías de calle o entornos reales.
- Extracción de texto en imágenes de documentos escaneados: con la salida `text:labels` se pueden poblar bases de datos a partir de capturas, siempre que las cadenas sean cortas (límite de 16 tokens nuevos).
- Preprocesado en pipelines de OCR: la máscara `text:clean` permite filtrar por lote qué resultados requieren limpieza o revisión posterior antes de pasarlos a un sistema downstream.
- Automatización de la lectura de etiquetas en entornos industriales o logísticos: el modelo puede procesar imágenes de productos o paquetes para extraer identificadores textuales.
- Moderación y auditoría de contenido visual: detección y extracción de texto incrustado en imágenes para revisiones de cumplimiento.
- Integración en aplicaciones de accesibilidad: lectura de texto presente en imágenes para transcripción a voz, usando la salida de texto del modelo como paso intermedio.
- Prototipado rápido con la librería tysirai: al cargarse los pesos desde el repositorio original mediante `tysirai.load("hf://tysirai/GOT-OCR-2.0-STR@v1")`, sirve para validar flujos de reconocimiento sin gestionar manualmente el modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente incluye una tabla de fidelidad del envoltorio (no de calidad del modelo):

| Salida | atol | rtol |
|---|---|---|
| `text:labels` | 0 | 0 |

Esta tabla indica que la salida del envoltorio reproduce exactamente la del modelo base en el conjunto de fidelidad `fidelity`, pero no aporta métricas de precisión (por ejemplo, exactitud de reconocimiento) frente a otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no se especifican parámetros totales del modelo base en la información proporcionada).
- GPU recomendadas: no disponible; la model card indica que las salidas de fidelidad se generaron en una NVIDIA L4 con bfloat16.
- ¿Cabe en GPU de consumo? no disponible.
- Opciones de despliegue: la vía documentada es la librería `tysirai` mediante `tysirai.load("hf://tysirai/GOT-OCR-2.0-STR@v1")`. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento ni especificaciones de modelos alternativos que permitan una comparación rigurosa. El modelo base GOT-OCR-2.0 (stepfun-ai/GOT-OCR-2.0-hf) es la referencia directa, pero no se dispone de sus métricas en esta ficha.

## Limitaciones y advertencias

- Datos de entrenamiento no divulgados: no es posible evaluar la composición del dataset ni los sesgos potenciales del modelo base.
- Riesgo de alucinación: al ser un VLM generativo, puede producir texto que no aparece en la imagen, especialmente en escenas con ruido visual.
- Límite de 16 tokens nuevos en la decodificación: restringe la longitud de las cadenas reconocidas; textos largos pueden truncarse.
- Eliminación de caracteres `'.,\!?` y espacios en los extremos: puede alterar resultados legítimos que contengan puntuación significativa.
- Idiomas soportados no especificados: no se garantiza cobertura multilingüe más allá de lo que haga el modelo base.
- Dependencia de pesos externos: el repositorio no contiene los pesos; la inferencia requiere acceso al repositorio stepfun-ai/GOT-OCR-2.0-hf en el commit fijado, lo que introduce una dependencia de disponibilidad externa.
- Reproducibilidad: la model card advierte que un VLM puede responder de forma distinta en otro dispositivo o versión de librería.
- Licencia Apache-2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base y la ausencia de garantías sobre los datos de entrenamiento no divulgados.
- Sin descargas ni likes registrados: el modelo no tiene validación comunitaria; úsese con cautela en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tysirai/GOT-OCR-2.0-STR
- Pesos originales: https://huggingface.co/stepfun-ai/GOT-OCR-2.0-hf
- Commit de los pesos externos: d3017ef2c2c1395888c8d635c5e0508bcb0ac78d
- Paper: Wei et al., General OCR Theory: Towards OCR-2.0 via a Unified End-to-end Model, arXiv:2409.01704 (2024): https://arxiv.org/abs/2409.01704
