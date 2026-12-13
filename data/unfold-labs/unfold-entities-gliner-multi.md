# unfold-labs/unfold-entities-gliner-multi

## Resumen

Unfold entities GLiNER multi es un modelo de reconocimiento de entidades nombradas (NER) especializado en notas de reunión, desarrollado por unfold-labs. Se trata de un ajuste fino del modelo base urchade/gliner_multi-v2.1, que a su vez se construye sobre microsoft/mdeberta-v3-base. El modelo está diseñado para ejecutarse de forma offline en el dispositivo, integrado en la aplicación Unfold Note, y su función concreta es extraer nombres de personas, organizaciones, proyectos, productos, herramientas y lugares de transcripciones e informes de reuniones para su exportación a Obsidian.

La relevancia de este modelo radica en su enfoque de despliegue: se distribuye como un único archivo ONNX en precisión completa (fp32) con el vocabulario de mDeBERTa podado de 250.105 piezas a únicamente las vistas en corpus franceses e ingleses, lo que reduce el tamaño del repositorio a 1,8 GB. El ajuste fino se realizó sobre reuniones anonimizadas mediante la técnica de sustitución de nombres (surrogates-v1), garantizando que ningún dato real de clientes abandonase la infraestructura del desarrollador.

El modelo emplea la arquitectura GLiNER, un enfoque de NER de tipo zero-shot que acepta etiquetas arbitrarias en tiempo de inferencia mediante un prompt de etiquetas. Está limitado a un máximo de 384 subtokens de entrada (incluyendo el prompt) y spans de hasta 12 palabras, con un umbral de 0,5 y NER plano (una etiqueta por span). Su licencia Apache-2.0 permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GLiNER sobre mDeBERTa-v3-base (transformer encoder, NER zero-shot con prompt de etiquetas) |
| Parametros totales | no disponible (modelo base mDeBERTa-v3-base; el autor no declara el recuento exacto tras la poda) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 384 subtokens como máximo (prompt de etiquetas incluido) |
| Tipos de cuantizacion | fp32 únicamente (el autor declara que la variante INT8 no se distribuye; gate int8_vs_fp32 marcado como no aplicable) |
| Idiomas soportados | francés (fr), inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`model.onnx`), tokenizer en formato del exportador de GLiNER |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de GLiNER multi v2.1, que implementa un enfoque de NER zero-shot: el modelo recibe un texto y un conjunto de etiquetas candidatas (en este caso, person, organization, project, product, tool, place) y predice spans con sus offsets de caracteres y etiqueta asociada. La columna vertebral es mDeBERTa-v3-base, un encoder transformer multilingüe de Microsoft con atención desenredada. Sobre él, GLiNER añade una cabeza que proyecta representaciones de spans y de etiquetas en un espacio común para el emparejamiento.

El entrenamiento se realizó sobre reuniones anonimizadas (versión del dataset 2026.11.17): transcripciones e informes en francés de cuentas de Unfold Note que dieron su consentimiento, anonimizados en el backend antes de salir de él mediante la técnica surrogates-v1, que reemplaza cada nombre de persona, empresa, producto, proyecto o lugar por uno inventado. Los datos no se publican y no se usaron para la poda de vocabulario. La configuración declarada es: 3 épocas, learning rate 5e-06, others_lr 1e-05, batch 8, semilla 0, sobremuestreo de la etiqueta project con factor 4, checkpoint-1424 con sha256 68f7263fad552e0739c0b184682c8863cd22b65f88a8ace8dbeb854efe1e6f20.

La innovación técnica principal es la poda de vocabulario: el vocabulario original de mDeBERTa (250.105 piezas) se reduce a las piezas observadas en corpus franceses e ingleses (fren-k1). Se recortan las filas de embedding y se remapean los ids del tokenizer y el id del token especial `<<ENT>>` incrustado, de modo que las palabras conservadas tokenizan exactamente igual que antes. El modelo se exporta a ONNX con el exportador propio de GLiNER en fp32, sustituyendo el export de onnx-community/gliner_multi-v2.1 (commit 6ddaeb9413b0e71ad8457da1aab378a165b24058, archivo onnx/model.onnx).

## Capacidades

- Reconocimiento de entidades nombradas zero-shot con etiquetas definidas en tiempo de inferencia (el autor usa person, organization, project, product, tool, place).
- NER plano: una etiqueta por span, con offsets de caracteres exactos.
- Extracción de entidades en francés e inglés sobre textos cortos de reunión (transcripciones y notas).
- Procesamiento offline en el dispositivo, sin dependencia de servicios en la nube.
- Integración con exportación a Obsidian dentro de la aplicación Unfold Note (versión mínima 2.12.1).
- Verificación de integridad de archivos mediante `entities-model.json` con tamaños y sha256.
- No soporta tool calling, agentes, razonamiento multi-paso, visión ni audio.

## Casos de uso

- Extracción de asistentes y organizaciones en notas de reunión: el modelo identifica personas y empresas en transcripciones para poblar automáticamente los metadatos de la nota y enlazarlos con contactos en Obsidian.
- Generación de un grafo de conocimiento personal: a partir de las entidades extraídas (proyectos, productos, herramientas, lugares), la aplicación puede construir enlaces bidireccionales entre notas y mantener un vocabulario propio de contactos y memoria como primera fuente de nombres.
- Procesamiento offline en escritorio y móvil: al distribuirse como ONNX fp32 de 1,8 GB y ejecutarse en CPU, permite NER sin conexión en dispositivos de usuario, útil para entornos con requisitos de privacidad o conectividad limitada.
- Anonimización previa a compartición: las entidades detectadas (nombres de personas y empresas) pueden usarse para enmascarar o sustituir información sensible antes de exportar o compartir notas.
- Enriquecimiento de informes de reunión en francés: extracción de proyectos y herramientas mencionadas para clasificar actas y generar índices temáticos en flujos de trabajo documentales.
- Preprocesado para pipelines de búsqueda: las entidades extraídas pueden indexarse como metadatos para mejorar la recuperación de notas por persona, proyecto o lugar en un sistema de búsqueda local.
- Etiquetado asistido de corpus franceses e ingleses: el modelo puede servir como primer paso de anotación en proyectos de NER donde las etiquetas sean personas, organizaciones, proyectos, productos, herramientas o lugares.

## Benchmarks y rendimiento

El autor publica gates de validación sobre 60 frases cortas de reunión en francés e inglés, escritas para este propósito y etiquetadas a mano (sin contenido real de reuniones), una frase por ejecución en CPU. Un span solo cuenta si coincide exactamente en offsets de caracteres y etiqueta. La muestra held-out son 150 frases de noticias, Wikipedia y Tatoeba en francés e inglés que la poda de vocabulario nunca vio.

| Gate | Medida | Valor | Umbral | Resultado |
|---|---|---|---|---|
| int8_vs_fp32 | mejor variante INT8 vs fp32, acuerdo de spans F1 (no distribuida) | 0,000 | >= 0,95 | no aplicable (build fp32) |
| pruned_vs_full | vocabulario podado vs completo, acuerdo de spans F1 | 1,000 | >= 0,95 | pasa |
| hand_labels | span F1 contra etiquetas manuales (P 0,880, R 0,880) | 0,880 | >= 0,6 | pasa |
| js_processor | procesador de la app (palabras, ids de token, words_mask) idéntico a GLiNER en Python | 60/60 | todos | pasa |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, lo cual es esperable en un modelo de token-classification.

## Requisitos de hardware

- VRAM estimada para inferencia: al ejecutarse en CPU y distribuirse en fp32, no requiere GPU; el archivo ONNX ocupa 1,8 GB en disco y la memoria en tiempo de ejecución es del orden del tamaño del modelo más los buffers de activación para secuencias de hasta 384 tokens.
- GPU recomendadas: no aplica para el caso de uso declarado (inferencia en CPU en el dispositivo). Cualquier GPU con al menos 4 GB de memoria podría ejecutar el modelo, pero el autor no publica requisitos de GPU.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer con suficiente memoria para el archivo fp32, aunque el despliegue previsto es en CPU.
- Opciones de despliegue: ONNX Runtime (formato nativo del modelo), exportador de GLiNER, integración en aplicación de escritorio o móvil. No se declara soporte para vLLM, llama.cpp, Ollama ni TGI, que no son adecuados para un modelo de token-classification de este tipo.
- Latencia y throughput: no disponibles. El autor solo indica que las evaluaciones se ejecutaron en CPU, una frase por ejecución, sin cifras de latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| unfold-labs/unfold-entities-gliner-multi | no disponible (base mDeBERTa-v3-base, vocabulario podado) | 384 subtokens | fr, en | Apache-2.0 | ONNX fp32 | Ajustado a notas de reunión, 6 etiquetas, NER plano |
| urchade/gliner_multi-v2.1 | no disponible (base mDeBERTa-v3-base) | no disponible en la información | multilingüe | Apache-2.0 | PyTorch / ONNX | Modelo base sin ajuste a reuniones ni poda de vocabulario |
| onnx-community/gliner_multi-v2.1 | no disponible | no disponible en la información | multilingüe | sin licencia propia declarada (conversión del base) | ONNX fp32 | Export de formato del modelo base, sin ajuste fino |

La comparativa se limita a la familia GLiNER porque no se dispone de datos de otros modelos NER en la información proporcionada. El modelo ajustado hereda las capacidades multilingües del base pero restringe el vocabulario a francés e inglés, por lo que no es equivalente en cobertura idiomática a gliner_multi-v2.1.

## Limitaciones y advertencias

- Confusión entre tipos de entidad: proyectos, productos y organizaciones se distinguen por contexto y el modelo a menudo asigna un tipo por otro; los nombres cortos o ambiguos son el punto más débil.
- Cobertura idiomática restringida: aunque el modelo base es multilingüe, la poda de vocabulario y el ajuste fino están orientados a francés e inglés; el rendimiento en otros idiomas no está validado.
- Longitud limitada: máximo de 384 subtokens incluyendo el prompt de etiquetas y spans de hasta 12 palabras, insuficiente para documentos largos sin troceado previo.
- NER plano: no resuelve entidades anidadas ni solapadas; una etiqueta por span.
- Riesgo de alucinación de spans: como todo modelo NER, puede generar offsets o etiquetas incorrectas; el umbral de 0,5 y la verificación de offsets exactos mitigan pero no eliminan el problema.
- Datos de entrenamiento no publicados: el ajuste fino usa reuniones anonimizadas de cuentas de Unfold Note, no reproducibles ni auditables externamente.
- Dependencia de la aplicación: el modelo está diseñado para Unfold Note (versión mínima 2.12.1) y su vocabulario de etiquetas está fijado por la app; su uso fuera de ese contexto requiere adaptar el prompt de etiquetas.
- Sin variante cuantizada distribuida: solo se publica fp32; el gate INT8 no es aplicable y no hay build INT8 disponible.
- Licencia Apache-2.0: permite uso comercial, pero la licencia del export ONNX de onnx-community no está declarada explícitamente; el autor lo redistribuye bajo Apache-2.0 del modelo base.
- Sesgos: no se documentan análisis de sesgo; al entrenarse con reuniones de cuentas consentidoras, la distribución puede no representar otros dominios o registros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/unfold-labs/unfold-entities-gliner-multi
- Modelo base: https://huggingface.co/urchade/gliner_multi-v2.1
- Export ONNX del base: https://huggingface.co/onnx-community/gliner_multi-v2.1
- Modelo mDeBERTa-v3-base: https://huggingface.co/microsoft/mdeberta-v3-base
- Unfold (toolkit para storytellers): https://unfold.com/
- Unfold Pro: https://unfold.com/pro
