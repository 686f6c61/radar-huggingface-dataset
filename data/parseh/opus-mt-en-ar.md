# parseh/opus-mt-en-ar

## Resumen

parseh/opus-mt-en-ar es una conversión a ONNX con cuantización int8 del modelo de traducción automática Helsinki-NLP/opus-mt-tc-big-en-ar, desarrollado originalmente por el grupo de investigación Helsinki-NLP de la Universidad de Helsinki dentro del proyecto OPUS-MT y del Tatoeba Translation Challenge. El modelo traduce exclusivamente de inglés a árabe y está pensado para su integración en la aplicación Parseh (Android) mediante ONNX Runtime, sin reentrenamiento ni ajuste fino: los pesos son los originales de Helsinki-NLP y solo se han transformado mediante la exportación a ONNX y la cuantización dinámica de 8 bits.

Se trata de un transformer encoder-decoder de arquitectura Marian (la base de la familia OPUS-MT), con 6 capas en el decoder y 16 cabezas de atención de dimensión 64, y un vocabulario gestionado mediante tokenizadores SentencePiece independientes para origen y destino. El repositorio ocupa 0,4 GB e incluye dos grafos ONNX (encoder y decoder fusionado con caché de clave-valor) junto con los ficheros del tokenizador y las configuraciones originales.

Su relevancia radica en que ofrece un modelo de traducción inglés-árabe de la familia "big" de OPUS-MT en un formato ligero y portable (int8 ONNX), apto para despliegue en dispositivos con recursos limitados, con licencia CC-BY-4.0 que permite uso comercial con atribución. No obstante, el autor no ha realizado ninguna evaluación de calidad de traducción: la verificación se limita a comprobar que la salida es coherente, no vacía y en el alfabeto de destino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder Marian (OPUS-MT) |
| Parametros totales | no disponible (repo de 0,4 GB en int8) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (max_length del modelo fuente) |
| Tipos de cuantizacion | int8 dinámica (QUInt8, per channel) para ONNX Runtime |
| Idiomas soportados | inglés (en) y árabe (ar); dirección en→ar |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX (encoder_model.int8.onnx, decoder_model_merged.int8.onnx); tokenizadores SentencePiece (.spm) y vocab.json |

## Arquitectura y entrenamiento

El modelo es un transformer encoder-decoder de tipo Marian, la arquitectura estándar de la familia OPUS-MT. El decoder consta de 6 capas con 16 cabezas de atención de 64 dimensiones, y el decoder fusionado expone una única gráfica con soporte de caché de clave-valor (`use_cache_branch`) para la generación autorregresiva paso a paso. El tokenizador emplea SentencePiece con modelos separados para origen y destino, y el vocabulario se mapea mediante `vocab.json`; el token de inicio del decoder es el token de padding (id 61246), que debe excluirse de la selección en cada paso, y la generación termina en `</s>` (id 25897) o al alcanzar el límite de longitud.

Los pesos proceden del modelo Helsinki-NLP/opus-mt-tc-big-en-ar (revisión `ae9f1b2fd512000ca9440eb3b8ec9aa9acb298ac`, publicación del 25 de febrero de 2022), entrenado originalmente sobre los corpus multilingües de OPUS y del Tatoeba Translation Challenge, con datos de retro-traducción (bt) según indica el nombre del modelo original. Esta conversión concreta no incluye reentrenamiento ni ajuste fino: solo se aplicó el exportador ONNX de Optimum (opset 17, tarea text2text-generation-with-past) y cuantización dinámica de ONNX Runtime. No se dispone de detalles sobre el número exacto de tokens de entrenamiento ni sobre la composición del dataset en la información proporcionada.

## Capacidades

- Traducción automática unidireccional de inglés a árabe.
- Generación autorregresiva con búsqueda beam (por defecto beam 4 en el modelo fuente) o greedy.
- Manejo de contexto de hasta 512 tokens por segmento.
- Soporte de token de idioma destino (`>>ara<<`, id 4212) como primer token de la secuencia fuente.
- Ejecución en ONNX Runtime con grafos cuantizados int8, adecuada para CPU y dispositivos móviles.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No dispone de modo thinking, visión ni audio.
- Capacidad multilingüe limitada a los dos idiomas del par (inglés y árabe).

## Casos de uso

- Traducción integrada en aplicaciones móviles Android: el formato ONNX int8 y el tamaño contenido (0,4 GB) permiten ejecutar el modelo en el propio dispositivo mediante ONNX Runtime, sin depender de servicios en la nube, como hace la app Parseh.
- Traducción de documentación técnica y contenido web del inglés al árabe: el contexto de 512 tokens cubre párrafos completos y permite procesar artículos por segmentos con calidad aceptable para contenido informativo.
- Localización de interfaces y cadenas de aplicación: al ser un modelo ligero, puede integrarse en pipelines de localización para traducir ficheros de recursos del inglés al árabe de forma automatizada.
- Preprocesamiento en sistemas de análisis de contenido en árabe: traducción previa de textos ingleses a árabe para alimentar clasificadores o buscadores entrenados en árabe.
- Atención al cliente en regiones araboparlantes: traducción de mensajes de usuarios en inglés a árabe para agentes o sistemas de soporte que operan en árabe.
- Traducción por lotes en entornos con recursos limitados: al ejecutarse en CPU con ONNX Runtime, puede desplegarse en servidores sin GPU para procesar grandes volúmenes de texto a bajo coste.
- Investigación en traducción automática de bajo recursos: sirve como línea base reproducible para experimentos con el par inglés-árabe y para comparar técnicas de cuantización.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que la verificación realizada (ejecución con ONNX Runtime 1.32.0 en CPU, decodificación greedy, una frase corta por dirección) no constituye una medición de la calidad de traducción y que no se realizó ninguna evaluación de este tipo.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el sentido habitual, ya que el modelo está pensado para CPU; los grafos int8 ocupan aproximadamente 140 MB (encoder) y 229 MB (decoder), por lo que la memoria necesaria ronda los 0,4 GB en total.
- GPU recomendadas: no se especifican; el modelo está optimizado para ONNX Runtime en CPU. Cualquier GPU con soporte de ONNX Runtime (por ejemplo, RTX 4090, A100) podría ejecutarlo, pero no es su objetivo.
- Cabe en cualquier GPU de consumo e incluso en dispositivos móviles; el tamaño reducido lo hace apto para entornos con poca memoria.
- Opciones de despliegue: ONNX Runtime (principal), potencialmente integrable en pipelines con Optimum; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este formato.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| parseh/opus-mt-en-ar (este) | no disponible (int8, 0,4 GB) | 512 | en→ar | CC-BY-4.0 | ONNX int8 |
| Helsinki-NLP/opus-mt-tc-big-en-ar | no disponible (modelo fuente) | 512 | en→ar | CC-BY-4.0 | PyTorch/safetensors |
| Helsinki-NLP/opus-mt-en-ar | no disponible | 512 | en→ar | CC-BY-4.0 | PyTorch/safetensors |
| Otros modelos OPUS-MT en→ar de la familia tc-big | no disponible | 512 | en→ar | CC-BY-4.0 | PyTorch |

La comparativa se limita a variantes de la misma familia OPUS-MT; no se dispone de datos de rendimiento para comparar con alternativas de otros proveedores. La diferencia principal de este modelo frente al original es el formato ONNX cuantizado int8, que reduce el tamaño y facilita el despliegue en dispositivos, a costa de una posible pérdida de calidad no cuantificada.

## Limitaciones y advertencias

- No se ha evaluado la calidad de traducción; el autor solo verificó que la salida es coherente y en el alfabeto correcto, por lo que no hay garantías sobre fidelidad, fluidez ni manejo de terminología especializada.
- La cuantización int8 puede degradar la calidad respecto al modelo original en PyTorch; no se han publicado comparaciones.
- El modelo solo traduce de inglés a árabe; no soporta la dirección inversa ni otros pares de idiomas.
- Contexto limitado a 512 tokens, insuficiente para documentos largos sin segmentación.
- Riesgo de alucinación y de errores en nombres propios, términos técnicos y expresiones idiomáticas, habitual en modelos de traducción neuronal.
- Sesgos potenciales heredados de los corpus de entrenamiento de OPUS (dominio web y Tatoeba), que pueden reflejar desequilibrios de género, registro o variedad dialectal del árabe.
- Licencia CC-BY-4.0: permite uso comercial con atribución a Helsinki-NLP; es necesario conservar el aviso de licencia y citar el trabajo original. La conversión no está avalada por Helsinki-NLP.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica escasa validación por parte de la comunidad.
- La fecha de creación indicada (2026-12-11) es posterior a la fecha actual, lo que sugiere un posible error en los metadatos del repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/parseh/opus-mt-en-ar
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-tc-big-en-ar
- Proyecto OPUS-MT: https://github.com/Helsinki-NLP/Opus-MT
- Tatoeba Translation Challenge: https://github.com/Helsinki-NLP/Tatoeba-Challenge
- Artículo OPUS-MT (EAMT 2020): https://aclanthology.org/2020.eamt-1.61
- Artículo Tatoeba Translation Challenge (WMT 2020): https://aclanthology.org/2020.wmt-1.139
- European Language Grid: https://www.european-language-grid.eu/
- Proyecto piloto ELG 2866: https://live.european-language-grid.eu/catalogue/#/resource/projects/2866
- Proyecto FoTran: https://www.helsinki.fi/en/researchgroups/natural-language-understanding-with-cross-lingual-grounding
