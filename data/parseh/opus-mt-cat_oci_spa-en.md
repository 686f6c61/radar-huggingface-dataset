# parseh/opus-mt-cat_oci_spa-en

## Resumen

`parseh/opus-mt-cat_oci_spa-en` es una exportación a ONNX con cuantización int8 del modelo de traducción automática `Helsinki-NLP/opus-mt-tc-big-cat_oci_spa-en`, desarrollado originalmente por Helsinki-NLP (Universidad de Helsinki) dentro del proyecto OPUS-MT y del Tatoeba Translation Challenge. El modelo traduce desde catalán, occitano y español hacia inglés, y esta versión concreta ha sido preparada por el usuario `parseh` para su uso en la aplicación Parseh (Android, ONNX Runtime).

No se trata de un modelo nuevo ni reentrenado: los pesos son los de Helsinki-NLP en la revisión `bf61da0ad53492bb780ec0b2c52981b9c95332e9` (publicada el 13 de marzo de 2022), y los únicos cambios son la exportación a ONNX (opset 17, decoder fusionado con past) y la cuantización dinámica de pesos a 8 bits (QUInt8, por canal) mediante ONNX Runtime. El resultado ocupa unos 0,4 GB en el repositorio, con el encoder en ~133 MB y el decoder en ~216 MB.

Es relevante para quien necesite traducción es-en ligera, ejecutable en CPU o dispositivos móviles sin GPU, con licencia CC-BY-4.0. La model card advierte explícitamente de que no se ha medido la calidad de traducción de esta conversión: solo se comprobó que la inferencia funciona y produce una línea no vacía en la dirección es-en.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Marian, familia OPUS-MT tc-big) |
| Parametros totales | no disponible (repo de 0,4 GB en int8) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (`max_length` del modelo fuente) |
| Tipos de cuantizacion | int8 dinamica (QUInt8, por canal) para ONNX Runtime |
| Idiomas soportados | entrada: catalan, occitano, espanol; salida: ingles (la model card lista en, es) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX (`encoder_model.int8.onnx`, `decoder_model_merged.int8.onnx`), tokenizador SentencePiece (`source.spm`, `target.spm`, `vocab.json`) |

## Arquitectura y entrenamiento

El modelo fuente es un transformer encoder-decoder de la familia Marian, entrenado por Helsinki-NLP con datos del corpus OPUS y del Tatoeba Translation Challenge, en la variante `opusTCv20210807+bt_transformer-big` (con backtranslation). La model card de esta conversión no detalla el volumen de tokens de entrenamiento, la composición exacta del dataset ni si hubo etapas de ajuste fino adicionales más allá de lo que documenta el modelo original.

La arquitectura concreta, tal como se describe en la model card, tiene 6 capas en el decoder y 16 cabezas de atención de dimensión 64. El decoder exportado es un grafo fusionado que gestiona tanto el paso inicial (sin caché) como los pasos posteriores con `past_key_values`; el decoder arranca con el token de padding (id 54728), que debe bloquearse en cada paso, y la generación se detiene en `</s>` (id 44614) o al alcanzar el límite de longitud. La búsqueda por defecto del modelo original es beam search de anchura 4. La innovación técnica de esta versión es puramente de despliegue: exportación con `optimum` (tarea `text2text-generation-with-past`) y cuantización dinámica int8, sin decodificación especulativa ni atención lineal.

## Capacidades

- Traducción automática de texto de catalán, occitano y español a inglés.
- Modelo multilingüe de entrada: el token de idioma destino (por ejemplo `>>fas<<`) se coloca como primer token de la frase fuente cuando el modelo lo requiere; para es-en no se usa token de idioma destino.
- Tokenización SentencePiece con vocabularios separados para fuente y destino.
- Inferencia en CPU mediante ONNX Runtime, sin necesidad de GPU.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento (thinking mode); es exclusivamente un traductor secuencia a secuencia.
- Capacidad multilingüe limitada a las direcciones indicadas; no traduce a catalán, occitano o español, solo desde ellos hacia inglés.

## Casos de uso

- Traducción integrada en aplicaciones Android: el modelo está pensado para la app Parseh y se ejecuta con ONNX Runtime en el dispositivo, sin conexión, gracias a sus ~350 MB de pesos int8.
- Traducción de contenido catalán a inglés en webs o documentación: se puede procesar texto por fragmentos de hasta 512 tokens, adecuado para párrafos y secciones cortas.
- Normalización de textos multilingües en pipelines de datos: convertir reseñas o formularios en catalán, occitano o español a inglés antes de pasarlos a un analizador o clasificador entrenado en inglés.
- Traducción de subtítulos o mensajes cortos en servidores sin GPU: el modelo cabe en CPU y ofrece latencia baja para frases de una o dos líneas.
- Preprocesado para búsqueda y recuperación de información: traducir consultas en catalán o español a inglés para un motor de búsqueda que indexa solo en inglés.
- Traducción de correspondencia administrativa o atención al ciudadano en entornos catalanohablantes: el modelo cubre catalán→inglés, útil para organismos que publican en inglés a partir de originales en catalán.
- Prototipado y evaluación de pipelines de traducción: al ser un modelo pequeño y cuantizado, sirve para validar infraestructura ONNX antes de pasar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que la comprobación realizada (una frase corta por dirección, decodificación greedy) no es una medida de calidad de traducción y que no se hizo ninguna evaluación de este tipo.

## Requisitos de hardware

- VRAM estimada: no aplica en el sentido habitual; el modelo está pensado para CPU. En memoria, los pesos int8 suman aproximadamente 350 MB (133 MB encoder + 216 MB decoder).
- GPU recomendadas: no se especifican; el modelo es compatible con ONNX Runtime en CPU y puede ejecutarse en GPU si el runtime lo permite, pero no es su objetivo.
- Cabe en cualquier dispositivo con ~0,5 GB de RAM libre, incluidos móviles Android de gama media, que es el caso de uso declarado.
- Opciones de despliegue: ONNX Runtime (versión comprobada 1.32.0, Python, CPU); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato.
- Latencia y throughput: no disponibles; la model card no publica medidas de rendimiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| parseh/opus-mt-cat_oci_spa-en (esta ficha) | no disponible (0,4 GB int8) | 512 | cat/oci/es → en | CC-BY-4.0 | ONNX int8 |
| Helsinki-NLP/opus-mt-tc-big-cat_oci_spa-en | no disponible | 512 | cat/oci/es → en | CC-BY-4.0 | PyTorch/safetensors (modelo fuente) |
| Otros modelos OPUS-MT de Helsinki-NLP | variable segun variante | 512 | pares de idiomas concretos | CC-BY-4.0 | PyTorch |

La comparación relevante es con el modelo fuente: mismos pesos y misma licencia, pero esta versión está cuantizada a int8 y empaquetada para ONNX Runtime, con menor tamaño y sin dependencia de PyTorch. No se dispone de datos de calidad comparativa entre ambas versiones.

## Limitaciones y advertencias

- No se ha evaluado la calidad de traducción de esta conversión; la única comprobación fue que la inferencia produce salida válida en es-en.
- La cuantización int8 puede degradar la calidad respecto al modelo original en fp32; no se documenta el grado de degradación.
- El contexto está limitado a 512 tokens; textos más largos deben dividirse en fragmentos.
- El modelo solo traduce hacia inglés; no cubre la dirección inversa ni otros idiomas.
- Riesgo de alucinación y de traducciones inexactas inherente a los modelos de traducción neuronales, especialmente en terminología especializada o frases ambiguas.
- La model card no documenta sesgos específicos, pero al entrenarse con corpus OPUS puede reflejar sesgos de los datos de origen.
- Licencia CC-BY-4.0: permite uso comercial con atribución a Helsinki-NLP; es necesario conservar el aviso de atribución y citar los trabajos indicados.
- La conversión no está avalada por Helsinki-NLP, según indica la propia model card.
- El repositorio registra 0 descargas y 0 likes, por lo que no hay evidencia de uso en producción ni validación por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/parseh/opus-mt-cat_oci_spa-en
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-tc-big-cat_oci_spa-en
- Proyecto OPUS-MT: https://github.com/Helsinki-NLP/Opus-MT
- Tatoeba Translation Challenge: https://github.com/Helsinki-NLP/Tatoeba-Challenge
- European Language Grid: https://www.european-language-grid.eu/
- Proyecto piloto ELG 2866: https://live.european-language-grid.eu/catalogue/#/resource/projects/2866
- Proyecto FoTran: https://www.helsinki.fi/en/researchgroups/natural-language-understanding-with-cross-lingual-grounding
- Paper OPUS-MT (EAMT 2020): https://aclanthology.org/2020.eamt-1.61
- Paper Tatoeba Translation Challenge (WMT 2020): https://aclanthology.org/2020.wmt-1.139
