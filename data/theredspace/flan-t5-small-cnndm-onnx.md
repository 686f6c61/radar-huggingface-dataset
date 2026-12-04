# theredspace/flan-t5-small-cnndm-onnx

## Resumen

`theredspace/flan-t5-small-cnndm-onnx` es una exportación a ONNX cuantizada en int4 del modelo `spacemanidol/flan-t5-small-cnndm`, un ajuste fino de FLAN-T5-small sobre el corpus CNN/DailyMail para resumen abstractivo. El autor, theredspace, lo publica con el objetivo declarado de ejecutar resumen de texto en el propio dispositivo dentro de la aplicación Read Aloud, lo que explica la elección de un modelo de 77 millones de parámetros y su empaquetado en grafos ONNX separados (encoder y decoder con caché de claves y valores).

La relevancia práctica de esta ficha es acotada: no se trata de un modelo de propósito general ni de una nueva arquitectura, sino de un artefacto de despliegue. Su interés está en mostrar un patrón concreto de inferencia local: pesos int4, tokenizador SentencePiece incluido, embeddings externos en int8 y un límite duro de 512 tokens de entrada. Cualquier evaluación debe hacerse con esa restricción en mente.

El repositorio ocupa 0,2 GB, no registra descargas ni interacciones y fue creado el 29 de noviembre de 2026. La información disponible no incluye métricas de calidad, detalles del proceso de cuantización ni resultados de benchmarks, por lo que los apartados correspondientes se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (T5), exportado a ONNX |
| Parametros totales | 77 millones (FLAN-T5-small; no confirmado en la model card) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 512 tokens de entrada (límite indicado por el autor) |
| Tipos de cuantizacion | int4 en los grafos ONNX; embeddings compartidos en int8 |
| Idiomas soportados | no disponible (el modelo base se entrena principalmente en inglés) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`encoder_model_quantized.onnx`, `decoder_model_merged_quantized.onnx`, `shared_embedding.bin`) |

## Arquitectura y entrenamiento

El modelo subyacente es FLAN-T5-small, un encoder-decoder transformer denso con atención completa y sesgo relativo de posición, ajustado con instrucciones (FLAN) y posteriormente especializado en resumen mediante fine-tuning sobre CNN/DailyMail por spacemanidol. La exportación conserva la estructura T5 estándar, pero separa el grafo en un encoder y un decoder fusionado que incorpora la rama `use_cache_branch` para reutilizar las claves y valores de atención entre pasos de decodificación, lo que reduce el coste por token generado en inferencia autorregresiva.

La cuantización aplicada por theredspace es a int4 en los dos grafos y a int8 en la matriz de embeddings, almacenada como dato externo en `shared_embedding.bin` y compartida por ambos grafos. No se documentan en la model card ni el número de tokens de entrenamiento, ni la composición del dataset, ni si hubo RLHF o DPO; tampoco se detalla el método exacto de cuantización (por ejemplo, si es peso-only o con calibración de activaciones). El tokenizador incluido es un SentencePiece unigram.

## Capacidades

- Resumen abstractivo de documentos en inglés, con el prefijo obligatorio `summarize: ` en la entrada.
- Generación de texto condicionada a instrucciones, heredada del ajuste FLAN del modelo base.
- Ejecución en ONNX Runtime, sin dependencia de PyTorch en el momento de la inferencia.
- Inferencia local en dispositivo con pesos int4, adecuada para entornos con memoria limitada.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso.
- No se documenta capacidad multilingüe; el pipeline declarado es únicamente summarization.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Resumen de artículos en una aplicación de lectura: el modelo recibe el texto con el prefijo `summarize: ` y devuelve un resumen breve, integrándose en el flujo de Read Aloud tal como declara el autor.
- Procesamiento por lotes de noticias en un servidor modesto: al ser un modelo de 77 millones de parámetros en ONNX int4, se puede ejecutar con ONNX Runtime en CPU y resumir titulares y cuerpos de noticia de hasta 512 tokens.
- Preprocesado de correos y tickets de soporte: generar un resumen de una frase antes de enrutar el caso, siempre que el texto quepa en la ventana de 512 tokens y esté en inglés.
- Generación de metadatos para motores de búsqueda internos: producir descripciones cortas de documentos indexados en pipelines de ingesta.
- Prototipado rápido de funcionalidades de resumen: servir como línea base barata antes de invertir en modelos mayores, con la ventaja de que el artefacto ONNX se despliega sin entorno de entrenamiento.
- Aplicaciones de escritorio o móviles con requisitos de privacidad: al ejecutarse en el dispositivo, el texto no sale del equipo, lo que encaja en escenarios con datos sensibles.
- Evaluación de técnicas de cuantización: útil como referencia para medir la pérdida de calidad de int4 frente al modelo original en tareas de resumen.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas ROUGE ni comparaciones con el modelo base sin cuantizar, por lo que no es posible cuantificar la degradación introducida por la cuantización int4.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en int4 para los pesos; el repositorio completo ocupa 0,2 GB.
- Cabe en cualquier GPU consumer, incluidas GTX 1050, RTX 2060 o superiores, y también en CPU.
- GPU recomendadas: no requiere GPU dedicada; una RTX 4090 o A100 no aportan ventaja significativa frente a CPU para este tamaño, salvo en lotes grandes.
- Despliegue mediante ONNX Runtime (CPU o CUDA), con los grafos `encoder_model_quantized.onnx` y `decoder_model_merged_quantized.onnx` y el fichero `shared_embedding.bin` en el mismo directorio.
- No es directamente compatible con vLLM, llama.cpp, Ollama ni TGI, que esperan otros formatos de pesos.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| theredspace/flan-t5-small-cnndm-onnx | 77 M (FLAN-T5-small) | 512 tokens | ONNX int4 | Apache-2.0 | Hugging Face |
| spacemanidol/flan-t5-small-cnndm | 77 M | 512 tokens | Safetensors/PyTorch | no disponible en esta ficha | Hugging Face |
| google/flan-t5-small | 77 M | 512 tokens | Safetensors/PyTorch | Apache-2.0 | Hugging Face |
| google/flan-t5-base | 250 M | 512 tokens | Safetensors/PyTorch | Apache-2.0 | Hugging Face |

La comparación relevante es con el modelo base sin cuantizar, que ofrece la misma arquitectura y ventana de contexto pero requiere PyTorch y más memoria. Frente a `flan-t5-base`, esta variante sacrifica capacidad de resumen a cambio de un despliegue mucho más ligero.

## Limitaciones y advertencias

- Ventana de contexto de solo 512 tokens: los documentos más largos deben truncarse o dividirse, lo que puede perder información clave.
- Entrenado y ajustado principalmente en inglés; el rendimiento en castellano no está documentado y probablemente sea deficiente.
- Es un modelo de 77 millones de parámetros: la calidad del resumen es limitada frente a modelos de mayor tamaño, con riesgo de resúmenes genéricos o incompletos.
- Riesgo de alucinación inherente a los modelos generativos, especialmente al condensar textos largos truncados.
- La cuantización int4 puede degradar la fidelidad del resumen; no se han publicado evaluaciones que lo cuantifiquen.
- Requiere el prefijo `summarize: ` en la entrada; sin él, el comportamiento no está garantizado.
- El fichero `shared_embedding.bin` debe mantenerse junto a los grafos ONNX; su ausencia impide la carga.
- Licencia Apache-2.0, que permite uso comercial, pero el aviso NOTICE exige mantener la atribución y declarar los cambios realizados.
- Repositorio sin descargas ni validación comunitaria; no hay evidencia de uso en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/theredspace/flan-t5-small-cnndm-onnx
- Modelo base: https://huggingface.co/spacemanidol/flan-t5-small-cnndm
- FLAN-T5-small original: https://huggingface.co/google/flan-t5-small
