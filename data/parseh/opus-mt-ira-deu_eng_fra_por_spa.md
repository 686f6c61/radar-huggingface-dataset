# parseh/opus-mt-ira-deu_eng_fra_por_spa

## Resumen

`parseh/opus-mt-ira-deu_eng_fra_por_spa` es una conversión a ONNX con cuantización dinámica int8 del modelo Marian de traducción neuronal `Helsinki-NLP/opus-mt-tc-bible-big-ira-deu_eng_fra_por_spa`, desarrollado originalmente por el grupo Helsinki-NLP de la Universidad de Helsinki dentro del proyecto OPUS-MT y del Tatoeba Translation Challenge. El autor de la conversión, parseh, lo publica para el traductor de su aplicación Android, que ejecuta inferencia con ONNX Runtime en el dispositivo.

El modelo original es un transformer encoder-decoder de arquitectura Marian (6 capas en el decodificador, 16 cabezas de 64 dimensiones) entrenado para traducir desde lenguas iranias (`ira`) hacia alemán, inglés, francés, portugués y español, con el token de lengua destino como primer token de la secuencia fuente. La conversión no reentrena ni ajusta los pesos: solo exporta a ONNX (opset 17) y aplica cuantización dinámica de pesos a QUInt8 por canal, reduciendo el repositorio a unos 0,4 GB.

Su relevancia práctica es acotada pero concreta: ofrece un artefacto listo para producción móvil y edge con licencia Apache 2.0, pensado para traducción offline de persa a inglés (y, potencialmente, del resto de lenguas iranias cubiertas por el modelo base) sin dependencia de servicios en la nube. No obstante, el propio autor advierte de que no se ha medido la calidad de traducción de esta conversión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder Marian (OPUS-MT) |
| Parametros totales | no disponible (modelo base de tipo `big`; el repositorio ONNX ocupa 0,4 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (`max_length` del modelo fuente) |
| Tipos de cuantizacion | int8 dinamica (QUInt8, por canal, subgrafos incluidos) para ONNX Runtime |
| Idiomas soportados | fuente: lenguas iranias (`ira`, p. ej. persa); destino: aleman, ingles, frances, portugues y espanol. La model card declara `en` y `fa` como idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`encoder_model.int8.onnx`, `decoder_model_merged.int8.onnx`) + tokenizador SentencePiece (`source.spm`, `target.spm`, `vocab.json`) |

## Arquitectura y entrenamiento

El modelo base es un transformer encoder-decoder de la familia Marian, el mismo tipo que emplea OPUS-MT para traducción automática neuronal. El decodificador consta de 6 capas con 16 cabezas de atención de 64 dimensiones; el vocabulario compartido usa SentencePiece con tokens especiales (`<unk>` id 760, `</s>` id 502, pad id 60955). El entrenamiento original proviene del Tatoeba Translation Challenge (modelo `opusTCv20230926max50+bt+jhubc_transformer-big_2024-05-30`), con datos de OPUS y *backtranslation*, pero la model card de esta conversión no detalla el número de tokens ni la composición exacta del dataset.

La innovación de esta ficha no está en el entrenamiento, sino en el empaquetado: exportación con `optimum` (`text2text-generation-with-past`, decodificador fusionado en un único grafo con `use_cache_branch`) y cuantización dinámica de ONNX Runtime. El decodificador arranca con el token pad y requiere enmascararlo en cada paso; la generación se detiene en `</s>` o al alcanzar el límite de longitud. El autor declara explícitamente que no se hizo ninguna medición de calidad de traducción, solo una comprobación funcional (una frase corta por dirección, decodificación greedy).

## Capacidades

- Traducción automática de texto de lenguas iranias (principalmente persa) a inglés, con token de destino `>>eng<<` (id 778) como primer token.
- Traducción potencial a alemán, francés, portugués y español mediante el token de lengua destino correspondiente (p. ej. `>>fas<<`), según el diseño multilingüe del modelo base.
- Ejecución local en dispositivos Android mediante ONNX Runtime, sin conexión a red.
- Inferencia con caché de clave-valor (decodificador fusionado con `past_key_values`).
- Decodificación greedy verificada; el modelo fuente usa búsqueda beam de 4 por defecto.
- No soporta tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido.
- Capacidades multilingües limitadas al conjunto de lenguas del modelo base; no es un modelo generativo de propósito general.

## Casos de uso

- Traducción offline en aplicación Android: el artefacto ONNX int8 está diseñado para ejecutarse en ONNX Runtime en el dispositivo, permitiendo traducir persa a inglés sin conexión y con baja huella de almacenamiento (0,4 GB).
- Asistencia a usuarios persófonos en apps locales: integrar el traductor en la interfaz para convertir mensajes o formularios de persa a inglés antes de enviarlos a un backend que solo entiende inglés.
- Preprocesamiento en pipelines de datos: traducir corpus persas a inglés antes de alimentar modelos de análisis, búsqueda o clasificación que operan en inglés.
- Traducción de contenido de bajo volumen en entornos con recursos limitados: servir traducciones en servidores pequeños o contenedores sin GPU, dado el tamaño reducido del modelo cuantizado.
- Prototipado de sistemas de traducción multilingüe: usar los tokens de destino (`>>deu<<`, `>>fra<<`, `>>por<<`, `>>spa<<`) para evaluar la cobertura multilingüe del modelo base en un entorno ONNX.
- Investigación sobre cuantización: servir como caso de estudio reproducible de exportación `optimum` + cuantización dinámica int8 y su impacto funcional en un modelo Marian.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo documenta una comprobación funcional (una frase corta por dirección, decodificación greedy, misma salida en dos ejecuciones, sin token pad y una línea no vacía) y advierte explícitamente de que no se realizó ninguna medición de calidad de traducción.

## Requisitos de hardware

- VRAM/RAM estimada: el repositorio completo ocupa 0,4 GB; encoder (139,7 MB) y decoder (228,7 MB) en int8 caben holgadamente en memoria de dispositivos móviles y equipos de escritorio.
- GPU recomendadas: no requiere GPU; validado con ONNX Runtime 1.32.0 en CPU (Python). Cualquier GPU consumer (RTX 4090, etc.) puede ejecutarlo, pero es innecesaria.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos ~1 GB de memoria libre, y en CPU y dispositivos Android.
- Opciones de despliegue: ONNX Runtime (principal, validado), potencialmente otros runtimes compatibles con ONNX; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| parseh/opus-mt-ira-deu_eng_fra_por_spa (esta ficha) | no disponible (repo 0,4 GB, int8) | 512 | iranias → de/en/fr/pt/es | Apache 2.0 | ONNX int8 |
| Helsinki-NLP/opus-mt-tc-bible-big-ira-deu_eng_fra_por_spa | no disponible (modelo `big`) | 512 | iranias → de/en/fr/pt/es | Apache 2.0 | safetensors/PyTorch |
| Otros modelos OPUS-MT bilingües (p. ej. Helsinki-NLP/opus-mt-fa-en) | no disponible | 512 | par específico | Apache 2.0 | PyTorch/ONNX |
| NLLB-200 (Meta) | hasta 54.500 M | 512 | 200 lenguas | CC-BY-NC 4.0 | PyTorch |

La comparativa se limita a alternativas de la misma familia o categoría; no se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- No se ha medido la calidad de traducción de esta conversión; la única validación es funcional (una frase por dirección, greedy).
- La cuantización dinámica int8 puede degradar la calidad respecto al modelo original en fp32; no cuantificado en la documentación.
- El modelo base está entrenado principalmente con datos bíblicos y de OPUS, lo que puede sesgar el dominio y el registro hacia textos religiosos o formales.
- Sesgos conocidos: no documentados en la model card; heredables del corpus OPUS/Tatoeba.
- Riesgo de alucinación y de traducciones incorrectas en frases largas o dominios especializados; el límite de 512 tokens restringe entradas extensas.
- La model card declara solo `en` y `fa` como idiomas, aunque el modelo base cubre más lenguas iranias y destinos; la cobertura real de cada par no está verificada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la conversión no está avalada por Helsinki-NLP y requiere atribución (ver `NOTICE` y las citas BibTeX).
- El decodificador requiere enmascarar el token pad (id 60955) y gestionar manualmente el token de lengua destino; un uso incorrecto produce salidas inválidas.
- No es un modelo de propósito general: no soporta agentes, tool calling ni generación libre fiable.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/parseh/opus-mt-ira-deu_eng_fra_por_spa
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-tc-bible-big-ira-deu_eng_fra_por_spa
- Proyecto OPUS-MT: https://github.com/Helsinki-NLP/Opus-MT
- Tatoeba Translation Challenge: https://github.com/Helsinki-NLP/Tatoeba-Challenge
- Paper OPUS-MT (Tiedemann et al., 2023): https://doi.org/10.1007/s10579-023-09704-w
- Paper OPUS-MT servicios (Tiedemann y Thottingal, 2020): https://aclanthology.org/2020.eamt-1.61
- ONNX Runtime: https://onnxruntime.ai/
- Optimum (exportador ONNX): https://github.com/huggingface/optimum
