# Torick63/opus-mt-en-pt-onnx-int8

## Resumen

`Torick63/opus-mt-en-pt-onnx-int8` es una conversión a ONNX con cuantización dinámica int8 del modelo de traducción `Helsinki-NLP/opus-mt-tc-big-en-pt`, desarrollado por el grupo de investigación en tecnología del lenguaje de la Universidad de Helsinki (OPUS-MT). El modelo resuelve traducción automática inglés→portugués, con soporte para portugués europeo y brasileño mediante tokens de destino explícitos. Es relevante porque reduce el peso del modelo original a unos 351 MB y permite inferencia en CPU o dispositivos con recursos limitados sin necesidad de PyTorch.

La arquitectura es Marian NMT (transformer encoder-decoder) en su variante "big", con 16 cabezas de atención y dimensión de modelo 1024, lo que lo sitúa por encima de los modelos opus-mt base. El contexto es limitado, propio de un modelo de traducción por frases. La licencia Apache-2.0 permite uso comercial sin restricciones adicionales.

La conversión la firma Torick63, un tercero, no el equipo original de OPUS-MT. Esto implica que la calidad de la exportación y de la cuantización no está respaldada por los autores del modelo base, aunque el autor reporta coincidencia de salida con el original en 29 de 30 frases cortas de prueba con decodificación greedy.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Marian NMT (transformer encoder-decoder), variante big |
| Parámetros totales | no disponible (repo de 0.7 GB; pesos ONNX int8 ~351 MB) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | int8 dinámica (ONNX Runtime `quantize_dynamic` con `EnableSubgraph`) |
| Idiomas soportados | inglés (en) → portugués europeo (`>>por<<`) y portugués brasileño (`>>pob<<`) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`encoder_model.onnx`, `decoder_model_merged.onnx`), SentencePiece (`source.spm`, `target.spm`), `vocab.json` |

## Arquitectura y entrenamiento

El modelo base es un Marian NMT de tipo transformer encoder-decoder, en la variante "big" del proyecto OPUS-MT: 16 cabezas de atención y `d_model` de 1024. Es un modelo multilingüe en el lado del destino, lo que exige prefijar la entrada con `>>por<<` (portugués europeo) o `>>pob<<` (portugués brasileño) para seleccionar la variante. Los embeddings de palabras no se reducen con la cuantización dinámica, según indica el autor, lo que preserva mejor la señal léxica.

La conversión se realizó con Optimum usando la tarea `text2text-generation-with-past`: un encoder y un decoder fusionado que gestiona tanto el primer paso como los pasos con caché KV mediante la entrada `use_cache_branch`, de modo que los pesos del decoder se almacenan una sola vez. La cuantización es int8 dinámica de pesos con ONNX Runtime, aplicada también a las capas internas de las ramas del decoder fusionado (`EnableSubgraph`). No hay información sobre el dataset de entrenamiento original ni sobre fases de RLHF o DPO; el modelo base procede del pipeline OPUS-MT, entrenado sobre corpus paralelos recopilados en OPUS.

## Capacidades

- Traducción de texto inglés→portugués (europeo y brasileño) por frases.
- Selección de variante dialectal mediante tokens de destino (`>>por<<`, `>>pob<<`).
- Inferencia en CPU sin dependencia de PyTorch, gracias al formato ONNX.
- Ejecución con caché KV en el decoder fusionado, lo que acelera la generación autoregresiva.
- Tokenización con SentencePiece para origen y destino.
- No soporta tool calling, agentes, visión, audio ni modo de razonamiento; es un modelo especializado de traducción.

## Casos de uso

- Traducción por lotes de documentación técnica: se puede procesar grandes volúmenes de texto en inglés a portugués en CPU, con bajo coste de infraestructura, usando ONNX Runtime y decodificación greedy.
- Traducción en el navegador o en el dispositivo: el tamaño de ~351 MB permite empaquetar el modelo en aplicaciones de escritorio o extensiones que necesiten traducción local sin enviar texto a un servidor.
- Localización de interfaces de usuario: integración en pipelines de CI/CD para traducir cadenas de recursos de aplicaciones antes de cada release, con selección de variante `>>por<<` o `>>pob<<` según el mercado.
- Preprocesado en sistemas de búsqueda o análisis: traducción de consultas o documentos en inglés a portugués antes de indexar o aplicar modelos de NLP posteriores.
- Atención al cliente en portugués: traducción de respuestas generadas en inglés por otro modelo, como paso intermedio en una arquitectura de dos etapas, aprovechando el bajo coste de ejecución.
- Investigación en traducción automática de bajo recursos: el modelo sirve como línea base reproducible en ONNX para comparar técnicas de cuantización o decodificación en entornos sin GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor solo reporta una comparación cualitativa: con decodificación greedy, los ficheros int8 producen la misma salida que el modelo PyTorch original en 29 de 30 frases cortas de prueba, con diferencias menores de redacción en el resto atribuibles a la cuantización.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; el modelo ocupa ~351 MB en disco y puede ejecutarse en CPU con ONNX Runtime.
- GPU recomendadas: no necesarias; cualquier GPU con soporte ONNX Runtime (por ejemplo, RTX 4090, A100, H100) puede acelerar la inferencia, pero el modelo está pensado para CPU.
- Cabe en cualquier GPU consumer e incluso en dispositivos de gama baja; el cuello de botella es la memoria RAM, no la VRAM.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#), Optimum con `ORTModelForSeq2SeqLM`, y servidores compatibles con ONNX. No se distribuye en GGUF, por lo que llama.cpp u Ollama no lo cargan directamente.
- Latencia y throughput: no disponibles en la información proporcionada; dependen del hardware y de la longitud de las frases.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Torick63/opus-mt-en-pt-onnx-int8 | no disponible (~351 MB int8) | no disponible | ONNX int8 | Apache-2.0 | Hugging Face |
| Helsinki-NLP/opus-mt-tc-big-en-pt | no disponible | no disponible | PyTorch (safetensors/bin) | Apache-2.0 | Hugging Face |
| Helsinki-NLP/opus-mt-en-pt (base) | no disponible | no disponible | PyTorch | Apache-2.0 | Hugging Face |

La comparativa se limita a variantes del mismo linaje OPUS-MT, ya que no se dispone de datos de rendimiento frente a otros sistemas de traducción (NLLB, M2M-100, etc.) en la información proporcionada.

## Limitaciones y advertencias

- Modelo de traducción por frases: no está diseñado para contextos largos ni para mantener coherencia en documentos extensos.
- Solo traduce inglés→portugués; no soporta la dirección inversa ni otros pares de idiomas.
- Requiere prefijar la entrada con `>>por<<` o `>>pob<<`; omitir el token puede producir una variante dialectal no deseada o degradar la salida.
- La cuantización int8 introduce diferencias de redacción respecto al modelo original, aunque el autor reporta alta coincidencia en pruebas cortas.
- No hay evaluación publicada de calidad (BLEU, COMET) para esta conversión concreta; la calidad heredada es la del modelo base, no medida aquí.
- Riesgo de alucinación y de traducciones literales en dominios especializados (términos técnicos, nombres propios, jerga).
- Sesgos heredados del corpus OPUS, que puede sobrerrepresentar ciertos registros (textos religiosos, políticos, subtítulos) y desequilibrar el vocabulario.
- La conversión la realiza un tercero; no hay garantía de mantenimiento ni de soporte por parte del equipo OPUS-MT.
- Licencia Apache-2.0: permite uso comercial, pero conviene conservar los avisos de atribución al proyecto OPUS-MT.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Torick63/opus-mt-en-pt-onnx-int8
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-tc-big-en-pt
- Repositorio OPUS-MT: https://github.com/Helsinki-NLP/OPUS-MT
- Paper de OPUS-MT (Tiedemann & Thottingal, 2020): https://aclanthology.org/2020.eamt-1.10/
- Optimum (exportación ONNX): https://github.com/huggingface/optimum
- ONNX Runtime: https://onnxruntime.ai/
