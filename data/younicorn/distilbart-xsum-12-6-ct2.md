# Younicorn/distilbart-xsum-12-6-CT2

## Resumen

Distilbart-xsum-12-6-CT2 es una conversión a formato CTranslate2 del modelo de resumen abstractivo sshleifer/distilbart-xsum-12-6, una variante destilada de BART entrenada para el conjunto de datos XSum (resúmenes de una sola frase de artículos de la BBC). El autor de la conversión es Younicorn, que publica dos carpetas de pesos (float16 e int8_float16) para permitir elegir el tipo de cómputo en tiempo de carga. El modelo original fue desarrollado por el equipo de Hugging Face (sshleifer) como parte de la familia DistilBART, que reduce el tamaño de BART mediante destilación manteniendo la arquitectura encoder-decoder.

El problema que resuelve es el despliegue eficiente de un modelo de resumen en entornos con recursos limitados: al estar en formato CTranslate2, puede ejecutarse en CPU y CUDA con cuantización int8, reduciendo el peso a 311 MB en la variante int8_float16. Es relevante para pipelines de resumen de noticias o documentos donde se prioriza latencia y huella de memoria sobre la calidad máxima de un modelo grande.

La información disponible sobre arquitectura, parámetros y contexto es escasa en la model card; se infiere del modelo base DistilBART, pero los datos concretos no se detallan en la documentación proporcionada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (BART destilado, DistilBART) |
| Parámetros totales | no disponible (el modelo base DistilBART 12-6 tiene aproximadamente 400M, dato no confirmado en la información) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | float16, bfloat16, int8_float16, int8_bfloat16, int8_float32, int8, float32, int16 (int16 solo en CPU Intel) |
| Idiomas soportados | no disponible (el modelo base está orientado a inglés por el corpus XSum) |
| Licencia | apache-2.0 |
| Formato de pesos | CTranslate2 (carpetas float16/ e int8_float16/) |

## Arquitectura y entrenamiento

El modelo es una conversión a CTranslate2 de sshleifer/distilbart-xsum-12-6, que a su vez es una versión destilada de BART con 12 capas en el encoder y 6 en el decoder (de ahí el sufijo 12-6). La destilación reduce el número de capas respecto al BART original, manteniendo la arquitectura transformer encoder-decoder con atención completa. El modelo base fue afinado para resumen abstractivo sobre XSum, un corpus de artículos de la BBC con resúmenes de una sola frase.

La conversión a CTranslate2 no altera los pesos originales, sino que los reempaqueta para inferencia optimizada. La model card indica que se almacenan dos variantes: float16/ (613 MB) y int8_float16/ (311 MB), y que el tipo de cómputo se elige al cargar el modelo entre los tipos listados. No se detallan en la información proporcionada los datos de entrenamiento (número de tokens, composición del dataset) ni si hubo RLHF o DPO; el modelo base es un fine-tuning supervisado sobre XSum.

## Capacidades

- Generación de resumen abstractivo de textos, especialmente orientado a noticias y documentos con resúmenes de una sola frase.
- Generación de texto condicionada por el encoder (seq2seq).
- Ejecución en CPU y CUDA gracias al backend CTranslate2.
- Cuantización int8 para reducir huella de memoria y acelerar inferencia en CPU.
- No se documenta soporte de tool calling, function calling ni agentes.
- No se documenta capacidad multilingüe; el modelo base está orientado a inglés.
- No se documenta modo thinking, visión ni audio.

## Casos de uso

- Resumen de titulares de noticias: el modelo está afinado sobre XSum, por lo que genera resúmenes de una frase a partir de artículos, adecuado para portadas o newsletters.
- Resumen en servidores sin GPU: la variante int8_float16 (311 MB) permite ejecutar el modelo en CPU con CTranslate2, útil para servicios de bajo coste.
- Preprocesado de documentos en pipelines de búsqueda: resumir pasajes largos antes de indexarlos o mostrarlos en resultados.
- Generación de resúmenes en aplicaciones de escritorio o edge: el tamaño reducido de las variantes permite empaquetarlo en aplicaciones locales.
- Prototipado rápido de sistemas de resumen: al ser una conversión CTranslate2, se integra con el ecosistema de inferencia optimizada para pruebas de concepto.
- Resumen de actas o informes internos: aunque el modelo está orientado a noticias, puede usarse para condensar textos en una frase, con la advertencia de que la calidad fuera de dominio puede degradarse.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; por tamaño de pesos, float16 ocupa 613 MB y int8_float16 311 MB, por lo que la VRAM necesaria es del orden de menos de 1 GB para los pesos.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de memoria libre; no se detallan modelos concretos en la información.
- Cabe en GPU de consumo: sí, por el tamaño reducido de los pesos (menos de 1 GB).
- Opciones de despliegue: CTranslate2 (formato nativo), con soporte para CPU y CUDA; no se documentan otras opciones como vLLM, llama.cpp u Ollama.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Younicorn/distilbart-xsum-12-6-CT2 | no disponible (base DistilBART 12-6) | no disponible | apache-2.0 | CTranslate2 | Hugging Face |
| sshleifer/distilbart-xsum-12-6 | no disponible (base DistilBART 12-6) | no disponible | apache-2.0 | safetensors/PyTorch | Hugging Face |
| facebook/bart-large-xsum | no disponible (BART large) | no disponible | apache-2.0 | PyTorch | Hugging Face |

No se dispone de datos de rendimiento comparativo en la información proporcionada; la comparativa se limita a licencia, formato y disponibilidad.

## Limitaciones y advertencias

- El modelo base está orientado a inglés y al dominio de noticias (XSum); su rendimiento en otros idiomas o dominios puede ser deficiente.
- Riesgo de alucinación inherente a los modelos generativos de resumen; los resúmenes pueden contener información no presente en el texto fuente.
- No se documentan sesgos específicos, pero el corpus XSum (BBC) puede introducir sesgos editoriales y de dominio.
- La licencia apache-2.0 permite uso comercial, pero se recomienda verificar las condiciones del modelo base y del corpus de entrenamiento.
- La información sobre parámetros, contexto y benchmarks no está disponible en la model card; se debe consultar la documentación del modelo base para datos técnicos completos.
- Al ser una conversión CTranslate2, requiere el runtime de CTranslate2 y no es directamente compatible con pipelines de Transformers sin conversión adicional.

## Enlaces

- [Hugging Face: Younicorn/distilbart-xsum-12-6-CT2](https://huggingface.co/Younicorn/distilbart-xsum-12-6-CT2)
- [Modelo base: sshleifer/distilbart-xsum-12-6](https://huggingface.co/sshleifer/distilbart-xsum-12-6)
- [CTranslate2](https://github.com/OpenNMT/CTranslate2)
