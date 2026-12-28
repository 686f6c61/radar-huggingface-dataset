# XB82/gliner2.5-multi-onnx-fp32

## Resumen

GLiNER2.5 Multi (base) en formato ONNX FP32 es una conversión del modelo de reconocimiento de entidades nombradas zero-shot `fastino/gliner2.5-multi-v1`, publicada por el usuario XB82 con el objetivo de permitir la inferencia local en CPU dentro de PseudoCraft. Se trata de un modelo de token classification multilingüe especializado en detección de información personal identificable (PII) y en extracción de entidades guiadas por etiquetas definidas en tiempo de ejecución.

La ficha corresponde a una conversión no oficial, sin fine-tuning adicional: el encoder mDeBERTa-v3-base se exporta a ONNX FP32 (aproximadamente 1,1 GB) junto con cabezas de frontera para longitudes de texto de 64, 128 y 256 posiciones, un grafo de gather y el tokenizador original. No se trata de un modelo utilizable directamente con `transformers`: requiere un código invocador que construya el prompt de etiquetas, seleccione la cabeza adecuada y decodifique los pares.

Su relevancia radica en que permite ejecutar detección de PII multilingüe en entornos sin GPU y sin dependencias de PyTorch, con licencia Apache 2.0. Ahora bien, el autor advierte explícitamente de que no se ha evaluado la calidad de esta conversión más allá de comprobaciones de paridad sobre unos pocos textos sintéticos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (mDeBERTa-v3-base) con cabezas de frontera para GLiNER2, exportado a grafos ONNX |
| Parametros totales | No disponible (el encoder mDeBERTa-v3-base tiene del orden de 278 M, dato no declarado en la ficha) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 64, 128 y 256 posiciones de texto según la cabeza de frontera seleccionada; los textos largos deben trocearse en ventanas |
| Tipos de cuantizacion | Solo FP32 en esta conversión |
| Idiomas soportados | Multilingüe (conjunto de idiomas no detallado) |
| Licencia | Apache 2.0 (encoder mDeBERTa-v3-base bajo MIT) |
| Formato de pesos | ONNX (`encoder_fp32.onnx`, `boundary_head_L{64,128,256}_fp32.onnx` y `.data`, `routed_gather_fp32.onnx`) |

## Arquitectura y entrenamiento

El modelo subyacente es GLiNER2.5 Multi (base), un modelo de token classification que combina un encoder transformer mDeBERTa-v3-base con cabezas de frontera encargadas de emparejar menciones con etiquetas. La conversión a ONNX separa el grafo del encoder, tres cabezas de frontera para 64, 128 y 256 posiciones y un grafo de gather enrutado; el invocador debe construir el prompt de etiquetas, elegir la cabeza según la longitud del texto y decodificar los pares entidad-etiqueta.

No se documenta el proceso de entrenamiento del modelo fuente: la model card indica que los datos de entrenamiento no están documentados. Tampoco consta si hubo etapas de ajuste con RLHF, DPO o supervisión específica. Esta conversión no añade fine-tuning; únicamente se realizó una comprobación de paridad frente a PyTorch sobre unos pocos textos sintéticos.

## Capacidades

- Extracción de entidades nombradas zero-shot guiada por etiquetas definidas en tiempo de ejecución (no requiere reentrenamiento para nuevas categorías).
- Detección de información personal identificable (PII) en textos multilingües, caso de uso declarado en las etiquetas del repositorio.
- Token classification con salida de pares mención-etiqueta mediante cabezas de frontera.
- Procesamiento multilingüe (idiomas concretos no detallados).
- Inferencia local en CPU mediante ONNX Runtime, sin necesidad de GPU ni de PyTorch.
- No soporta tool calling, agentes, visión ni audio según la información disponible.

## Casos de uso

- Redacción y anonimización de documentos: el modelo marca menciones de PII en textos antes de enviarlos a terceros o almacenarlos, con revisión humana posterior obligatoria dado que el propio autor advierte de falsos positivos y falsos negativos.
- Cumplimiento normativo (RGPD) en pipelines de datos: detección de nombres, direcciones u otros identificadores en corpus multilingües para inventariar y clasificar datos personales.
- Enmascarado previo a registro (logging) de aplicaciones: integración en el pipeline de ingesta para sustituir entidades sensibles por marcadores antes de escribir en almacenes analíticos.
- Extracción de entidades en documentos de negocio: definición de etiquetas como cliente, proveedor o número de contrato en tiempo de ejecución, útil para poblar bases de datos estructuradas a partir de texto libre.
- Procesamiento en entornos sin GPU: gracias a los grafos ONNX FP32, el modelo puede ejecutarse en servidores CPU o equipos de desarrollo, lo que reduce costes de infraestructura para volúmenes moderados.
- Preprocesado de datasets de entrenamiento: localización de menciones etiquetadas para construir o depurar conjuntos de datos de token classification en varios idiomas.
- Filtrado de contenido en herramientas internas: marcado de textos que contienen datos personales antes de mostrarlos en paneles o exportarlos a otros sistemas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no se proporciona ninguna cifra de calidad y que la conversión solo se verificó frente a PyTorch en unos pocos textos sintéticos.

## Requisitos de hardware

- VRAM estimada: no aplica para CPU; en GPU, el encoder FP32 de aproximadamente 1,1 GB requiere del orden de 2-3 GB de memoria considerando activaciones y cabezas (estimación orientativa, no declarada por el autor).
- GPU recomendadas: no se especifican; el objetivo declarado es la inferencia en CPU mediante ONNX Runtime.
- Cabe en GPU de consumo: sí, cualquier GPU con 4 GB o más de memoria podría alojar el encoder FP32, aunque el caso de uso previsto es CPU.
- Opciones de despliegue: ONNX Runtime (CPU o GPU). No es un modelo directamente compatible con `transformers`, vLLM, llama.cpp ni Ollama; requiere el invocador personalizado que construya el prompt de etiquetas, seleccione la cabeza (64, 128 o 256 posiciones) y decodifique los pares.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| XB82/gliner2.5-multi-onnx-fp32 | No disponible (encoder mDeBERTa-v3-base) | 64/128/256 posiciones por ventana | Sin benchmarks publicados | Apache 2.0 | Hugging Face, ONNX |
| fastino/gliner2.5-multi-v1 | No disponible | No disponible | No disponible en la información | Apache 2.0 | Hugging Face, PyTorch (modelo fuente) |
| Otros modelos GLiNER multilingües | No disponible | No disponible | No disponible | No disponible | No disponible en la información |

La única comparación directa posible es frente al modelo fuente, del que esta ficha es una conversión ONNX sin fine-tuning; las diferencias se limitan al formato (ONNX frente a PyTorch) y a la necesidad de un invocador externo.

## Limitaciones y advertencias

- El autor advierte de que el detector omite entidades y también marca palabras que no son entidades: no garantiza que un documento esté libre de datos personales y exige revisión humana.
- No se ha evaluado la calidad de esta conversión más allá de comprobaciones de paridad sobre unos pocos textos sintéticos; no hay cifras de precisión o recall.
- Los textos largos deben fragmentarse en ventanas de 64, 128 o 256 posiciones, lo que puede partir entidades en los límites de ventana.
- Los datos de entrenamiento del modelo fuente no están documentados, por lo que se desconocen sesgos y cobertura idiomática real.
- Es una conversión no oficial de Fastino; no cuenta con soporte del autor original.
- No es un modelo "drop-in" para `transformers`: requiere código propio para el prompt de etiquetas, la selección de cabeza y la decodificación.
- Licencia Apache 2.0 para el conjunto, con el encoder mDeBERTa-v3-base bajo MIT; las atribuciones y cambios constan en `NOTICE`.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/XB82/gliner2.5-multi-onnx-fp32
- Modelo fuente: https://huggingface.co/fastino/gliner2.5-multi-v1
- Revisión del modelo fuente citada: `7b005274e82da37dcf1f5fd9d6a2ef413c6a004c`
