# yanghaohan/opus-mt-tc-big-gmq-en

## Resumen

`yanghaohan/opus-mt-tc-big-gmq-en` es una conversión a ONNX del modelo de traducción automática `Helsinki-NLP/opus-mt-tc-big-gmq-en`, desarrollado originalmente por el proyecto OPUS-MT de la Universidad de Helsinki. Su función es traducir al inglés desde las lenguas germánicas septentrionales: danés, feroés, islandés, noruego (bokmål y nynorsk) y sueco. La conversión, publicada por el usuario yanghaohan, está pensada para ejecutarse en el navegador y en Node.js mediante Transformers.js, lo que la hace útil para aplicaciones web sin backend de inferencia.

El modelo original emplea la arquitectura Marian, una red transformer encoder-decoder orientada a traducción automática, y pertenece a la familia `opus-mt-tc-big`, la variante de mayor tamaño del proyecto OPUS-MT para pares multilingües. La conversión añade pesos en formato ONNX con varias cuantizaciones (int8, uint8, q8, q4, q4f16, bnb4, fp16, fp32) y genera un `tokenizer.json` a partir de los ficheros SentencePiece originales.

Es relevante para desarrolladores que necesitan traducción multilingüe nórdica a inglés directamente en el cliente, con modelos de menos de 600 MB en la mayoría de cuantizaciones y licencia CC BY 4.0, que permite uso comercial con atribución. No es una release oficial de Helsinki-NLP y la calidad de traducción de esta conversión no ha sido evaluada con benchmarks propios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Marian) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8, uint8, q8, q4, q4f16, bnb4, fp16, fp32 |
| Idiomas soportados | da, fo, is, nb, nn, no, sv (origen) → en (destino) |
| Licencia | CC BY 4.0 |
| Formato de pesos | ONNX (con tokenizer.json generado desde SentencePiece) |

## Arquitectura y entrenamiento

La arquitectura subyacente es Marian, un transformer encoder-decoder con atención multi-cabeza estándar, diseñado específicamente para traducción automática y entrenado por el proyecto OPUS-MT sobre corpus paralelos de OPUS. La variante `big` corresponde al tamaño mayor de la familia `tc` (translation challenge), pensada para pares multilingües con múltiples lenguas de origen compartiendo un único modelo hacia el inglés.

Esta ficha corresponde únicamente a la conversión a ONNX: no se ha reentrenado ni ajustado el modelo, solo se han exportado los pesos, se han añadido variantes cuantizadas y se ha generado el tokenizador. No se dispone de información sobre el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo etapas de RLHF o ajuste fino adicional en la información proporcionada. La model card de la conversión indica que el modelo original usa por defecto búsqueda por haces con 4 beams, mientras que los ejemplos probados en esta conversión emplearon decodificación greedy, lo que puede producir salidas distintas.

## Capacidades

- Traducción de texto de danés, feroés, islandés, noruego (bokmål y nynorsk) y sueco al inglés.
- Detección implícita del idioma de origen: no es necesario indicar el código de lengua en la entrada.
- Ejecución en navegador (WASM y WebGPU) y en Node.js mediante Transformers.js.
- Variantes cuantizadas para reducir el tamaño de descarga y el uso de memoria.
- Generación de texto secuencia a secuencia con decodificación greedy o por haces.
- No soporta tool calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Traducción en el navegador sin backend: integrar el pipeline de Transformers.js en una aplicación web para traducir contenido nórdico a inglés en el cliente, con la variante `q8` (293 MB) para minimizar la descarga inicial.
- Localización de documentación técnica: traducir manuales y guías escritas en sueco, danés o noruego a inglés antes de pasarlas por un pipeline de publicación, usando la variante `fp16` o `q8` según el equilibrio entre calidad y tamaño.
- Procesamiento de reseñas y feedback de usuarios: normalizar al inglés comentarios en lenguas nórdicas recogidos en plataformas de comercio electrónico para su análisis posterior con herramientas de NLP en inglés.
- Subtitulado y transcripción: traducir transcripciones o subtítulos generados en danés, sueco o noruego a inglés en un flujo de postproducción, aprovechando que el modelo no requiere indicar el idioma de origen.
- Extensiones de navegador: ofrecer traducción bajo demanda de páginas web en islandés o feroés, lenguas con menos cobertura en servicios comerciales, ejecutando el modelo en WebGPU con `q4` o `fp16`.
- Prototipado rápido en Node.js: validar ideas de producto de traducción multilingüe sin infraestructura de GPU, usando las variantes cuantizadas y el pipeline estándar de Transformers.js.
- Investigación en traducción de lenguas de bajos recursos: emplear el modelo como línea base para feroés e islandés, lenguas con menos recursos que el sueco o el danés, teniendo en cuenta que el feroés obtiene las puntuaciones más bajas en el conjunto Tatoeba del modelo original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card de esta conversión indica explícitamente que la calidad de traducción no ha sido evaluada para estos pesos y remite a la model card del modelo original para los benchmarks de los pesos originales, donde el feroés obtiene la puntuación más baja en el conjunto de prueba Tatoeba.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en todas las variantes; `q8` ocupa aproximadamente 293 MB, `fp32` alrededor de 1,163 MB.
- GPU recomendadas: no se requiere GPU dedicada; funciona en CPU. Para WebGPU se ha probado en Chrome 158 de escritorio con `q4` y `fp16`.
- Cabe en cualquier GPU de consumo e incluso en dispositivos móviles con las variantes cuantizadas, aunque la model card advierte que las pruebas en móvil son escasas o inexistentes.
- Opciones de despliegue: Transformers.js (Node.js y navegador) con WASM o WebGPU; al ser un modelo ONNX, puede ejecutarse con runtimes compatibles con ONNX, aunque la model card solo documenta Transformers.js.
- Latencia y throughput: no disponibles. Las pruebas realizadas son smoke tests con frases cortas y no incluyen mediciones de rendimiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas origen | Licencia | Formato |
|---|---|---|---|---|---|
| yanghaohan/opus-mt-tc-big-gmq-en (esta ficha) | no disponible | no disponible | da, fo, is, nb, nn, no, sv → en | CC BY 4.0 | ONNX |
| Helsinki-NLP/opus-mt-tc-big-gmq-en | no disponible | no disponible | da, fo, is, nb, nn, no, sv → en | CC BY 4.0 | safetensors / PyTorch |
| Helsinki-NLP/opus-mt-da-en | no disponible | no disponible | da → en | CC BY 4.0 | PyTorch |
| Helsinki-NLP/opus-mt-sv-en | no disponible | no disponible | sv → en | CC BY 4.0 | PyTorch |

La diferencia principal frente a los modelos bilingües de OPUS-MT es la cobertura multilingüe de origen en un único modelo y el formato ONNX listo para Transformers.js. No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- No es una release oficial de Helsinki-NLP; la conversión la mantiene un tercero y puede divergir del modelo original.
- La calidad de traducción de esta conversión no ha sido evaluada con benchmarks; las pruebas realizadas son smoke tests con frases cortas.
- Las salidas pueden diferir del modelo original: este usa búsqueda por haces con 4 beams por defecto, mientras que los ejemplos probados usaron decodificación greedy, y las variantes cuantizadas pueden diferir aún más.
- El tokenizador generado coincidió con el tokenizador Python original en las entradas comparadas, pero la comprobación no fue exhaustiva.
- Transformers.js puede emitir una advertencia indicando que `MarianTokenizer` no está completamente soportado.
- La calidad varía según el idioma de origen; el feroés obtiene las puntuaciones más bajas en Tatoeba según el modelo original.
- Solo se ha probado en Node.js con todas las variantes y en Chrome 158 de escritorio con `q8` en WASM y `q4`/`fp16` en WebGPU; otros navegadores y dispositivos móviles tienen poca o ninguna cobertura de pruebas.
- La licencia CC BY 4.0 permite uso comercial con atribución, pero exige mantener los créditos al proyecto OPUS-MT y a la Universidad de Helsinki.
- Riesgo de alucinación y sesgos: no hay información específica en la model card; al ser un modelo de traducción, los errores se manifiestan como traducciones inexactas o fluidez degradada, no como contenido inventado extenso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yanghaohan/opus-mt-tc-big-gmq-en
- Modelo original: https://huggingface.co/Helsinki-NLP/opus-mt-tc-big-gmq-en
- Proyecto OPUS-MT: https://github.com/Helsinki-NLP/Opus-MT
- Documentación de Transformers.js: https://huggingface.co/docs/transformers.js
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
