# parseh/opus-mt-gmw-en

## Resumen

`parseh/opus-mt-gmw-en` es una conversión a ONNX con cuantización dinámica int8 del modelo de traducción automática `Helsinki-NLP/opus-mt-tc-bible-big-gmw-en`, desarrollado por el grupo Helsinki-NLP de la Universidad de Helsinki dentro del proyecto OPUS-MT. El modelo original es un transformer Marian entrenado para traducir desde las lenguas germánicas occidentales (gmw) hacia el inglés, y esta versión concreta se ha exportado y cuantizado para su uso con ONNX Runtime en la aplicación Parseh para Android.

La relevancia de esta ficha es acotada: no se trata de un modelo nuevo ni de un entrenamiento adicional, sino de una redistribución optimizada para despliegue en dispositivos móviles. El autor declara explícitamente que no hay reentrenamiento ni ajuste fino, y que los pesos son los de Helsinki-NLP modificados únicamente por la exportación y la cuantización de 8 bits. La model card indica la dirección `de-en` (alemán a inglés) como la verificada, aunque el modelo base es multilingüe para el grupo gmw.

El repositorio ocupa 0,4 GB y contiene dos grafos ONNX (encoder y decoder fusionado) junto con los tokenizadores SentencePiece originales. La licencia es Apache 2.0, heredada del modelo base, y la conversión no está avalada por Helsinki-NLP según la propia model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Marian (encoder-decoder), exportado a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible; `max_length` de generación fijado en 512 |
| Tipos de cuantizacion | int8 dinámica (QUInt8, per channel) para ONNX Runtime |
| Idiomas soportados | de, en (dirección verificada `de-en`; el modelo base cubre el grupo gmw) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`encoder_model.int8.onnx`, `decoder_model_merged.int8.onnx`), tokenizadores SentencePiece (`source.spm`, `target.spm`, `vocab.json`) |

## Arquitectura y entrenamiento

La arquitectura es un transformer Marian estándar de tipo encoder-decoder. Según la model card de esta conversión, el decoder tiene 6 capas con 16 cabezas de atención de dimensión 64. El grafo ONNX del decoder está fusionado (`decoder_model_merged`) para cubrir tanto el paso inicial como los pasos con caché KV, con `use_cache_branch` como entrada de control. La exportación se realizó con el exportador `optimum` (tarea `text2text-generation-with-past`, opset 17) y la cuantización con la herramienta de cuantización dinámica de ONNX Runtime.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en esta ficha. El modelo base `Helsinki-NLP/opus-mt-tc-bible-big-gmw-en` procede de la Tatoeba Translation Challenge y del corpus OPUS, según la atribución de la model card, pero los detalles concretos del entrenamiento no se detallan en la información proporcionada. La innovación técnica de esta versión es exclusivamente el pipeline de exportación y cuantización para inferencia en Android con ONNX Runtime.

## Capacidades

- Traducción automática de alemán a inglés (dirección verificada en la model card).
- Traducción desde otras lenguas germánicas occidentales hacia el inglés, según el alcance del modelo base (no verificado en esta conversión).
- Generación de texto condicionada a la tarea de traducción (no es un modelo de propósito general).
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No dispone de modo thinking, visión ni audio.
- Capacidad multilingüe limitada al par de idiomas del modelo base.
- Inferencia en CPU mediante ONNX Runtime, orientada a dispositivos móviles.

## Casos de uso

- Traducción integrada en aplicaciones Android: el modelo está cuantizado a int8 y exportado a ONNX para ejecutarse con ONNX Runtime en el dispositivo, lo que permite traducir texto alemán a inglés sin conexión y sin enviar datos a un servidor.
- Traducción de documentación técnica en alemán: con un `max_length` de 512 tokens por segmento, es adecuado para párrafos y frases de manuales, fichas de producto o correos.
- Preprocesado de corpus para pipelines de NLP: puede usarse como paso de traducción de textos alemanes a inglés antes de aplicar análisis posteriores (clasificación, extracción de entidades) en un pipeline local.
- Traducción de subtítulos o textos cortos en tiempo real: la latencia reducida de un modelo Marian cuantizado en CPU encaja en escenarios de traducción de frases sueltas o diálogos breves.
- Prototipado y evaluación de sistemas de traducción: sirve como línea base ligera para comparar con modelos mayores en experimentos académicos o de ingeniería.
- Despliegue en entornos con recursos limitados: al ocupar 0,4 GB y ejecutarse en CPU, es viable en servidores sin GPU o en contenedores con restricciones de memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que la comprobación realizada con ONNX Runtime 1.32.0 fue únicamente una verificación de funcionamiento (una frase corta por dirección, decodificación greedy) y que no constituye una medición de calidad de traducción.

## Requisitos de hardware

- VRAM estimada: no aplica en el escenario principal, ya que el modelo está pensado para CPU mediante ONNX Runtime; en GPU, los dos grafos int8 suman aproximadamente 0,35 GB de pesos.
- GPU recomendadas: no se especifican; cualquier GPU con soporte de ONNX Runtime serviría, pero el diseño apunta a CPU.
- Cabe en GPU de consumo: sí, por tamaño (muy por debajo de 1 GB), aunque no es el caso de uso previsto.
- Opciones de despliegue: ONNX Runtime (Python, Android, C++), con los grafos `encoder_model.int8.onnx` y `decoder_model_merged.int8.onnx`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son compatibles con este formato.
- Latencia y throughput: no disponibles. La model card no publica mediciones de velocidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| `parseh/opus-mt-gmw-en` (esta ficha) | no disponible | `max_length` 512 | de, en | Apache 2.0 | ONNX int8 |
| `Helsinki-NLP/opus-mt-tc-bible-big-gmw-en` | no disponible | no disponible | gmw, en | Apache 2.0 | safetensors/PyTorch |
| `Helsinki-NLP/opus-mt-de-en` | no disponible | no disponible | de, en | Apache 2.0 | safetensors/PyTorch |

La comparativa se limita al ecosistema OPUS-MT porque no se dispone de datos de benchmarks ni de especificaciones de parámetros en la información proporcionada. La diferencia principal entre esta versión y el modelo base es el formato (ONNX int8 frente a PyTorch) y el tamaño reducido para despliegue móvil; la calidad de traducción debería ser equivalente, aunque no se ha medido.

## Limitaciones y advertencias

- La model card no reporta ninguna evaluación de calidad de traducción; solo se verificó que el modelo genera una salida no vacía y coherente en una frase de prueba.
- Riesgo de alucinación y errores de traducción inherentes a un modelo Marian de tamaño medio, sin datos de benchmarks que lo cuantifiquen.
- La dirección verificada es únicamente `de-en`; el resto de direcciones del grupo gmw no están validadas en esta conversión.
- El límite de `max_length` es de 512 tokens, lo que restringe la traducción de documentos largos a segmentos.
- La conversión no está avalada por Helsinki-NLP, según indica la propia model card.
- La licencia Apache 2.0 permite uso comercial, pero se debe conservar la atribución a Helsinki-NLP y el aviso de cambios (NOTICE).
- El modelo está diseñado para ONNX Runtime; no es directamente utilizable con frameworks como vLLM o llama.cpp.
- No se han publicado datos sobre sesgos; al ser un modelo de traducción entrenado con corpus OPUS, puede heredar sesgos presentes en dichos datos.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/parseh/opus-mt-gmw-en)
- [Modelo base Helsinki-NLP/opus-mt-tc-bible-big-gmw-en](https://huggingface.co/Helsinki-NLP/opus-mt-tc-bible-big-gmw-en)
- [Proyecto OPUS-MT (GitHub)](https://github.com/Helsinki-NLP/Opus-MT)
- [Tatoeba Translation Challenge (GitHub)](https://github.com/Helsinki-NLP/Tatoeba-Challenge)
- [Paper OPUS-MT (Tiedemann et al., 2023)](https://doi.org/10.1007/s10579-023-09704-w)
- [Paper OPUS-MT servicios (Tiedemann y Thottingal, 2020)](https://aclanthology.org/2020.eamt-1.61)
- [Paper Tatoeba Translation Challenge (Tiedemann, 2020)](https://aclanthology.org/2020.wmt-1.139)
