# parseh/opus-mt-deu_eng_fra_por_spa-iir

## Resumen

`parseh/opus-mt-deu_eng_fra_por_spa-iir` es una conversión a ONNX con cuantización int8 del modelo Marian de traducción automática `Helsinki-NLP/opus-mt-tc-bible-big-deu_eng_fra_por_spa-iir`, desarrollado por el grupo Helsinki-NLP de la Universidad de Helsinki dentro del proyecto OPUS-MT y del Tatoeba Translation Challenge. El modelo original es un transformer encoder-decoder multilingüe entrenado para traducir entre las lenguas germánicas y románicas (alemán, inglés, francés, portugués y español) y las lenguas indoiranias, con el persa como destino principal.

Esta variante concreta no reentrena ni ajusta los pesos: se limita a exportar la red a ONNX (opset 17, decoder fusionado con caché) y aplicar cuantización dinámica de 8 bits para ONNX Runtime, con el objetivo declarado de integrarse en el traductor de la aplicación Parseh para Android. El resultado ocupa unos 0,4 GB en el repositorio, con un encoder de aproximadamente 141 MB y un decoder de aproximadamente 231 MB en formato int8.

Su relevancia práctica es la de un artefacto de despliegue: permite ejecutar traducción neuronal de calidad OPUS-MT en CPU y en dispositivos móviles sin dependencias de PyTorch, manteniendo la licencia Apache 2.0 del modelo original. La model card advierte explícitamente de que no se ha realizado ninguna medición de calidad de traducción sobre esta conversión.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Marian), exportado a ONNX |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (`max_length` del modelo fuente) |
| Tipos de cuantización | int8 dinámica (pesos QUInt8, por canal, subgrafos incluidos) |
| Idiomas soportados | en, fa (según metadatos); modelo base multilingüe deu/eng/fra/por/spa → lenguas indoiranias |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`encoder_model.int8.onnx`, `decoder_model_merged.int8.onnx`), tokenizador SentencePiece (`source.spm`, `target.spm`, `vocab.json`) |

## Arquitectura y entrenamiento

El modelo base es un Marian de tipo transformer encoder-decoder, en la variante "big" del Tatoeba Translation Challenge, entrenado sobre datos OPUS (corpus bíblicos y paralelos multilingües, con backtranslation y datos de jhuBC según el nombre del artefacto original `opusTCv20230926max50+bt+jhubc_transformer-big_2024-05-30`). La model card no detalla el número de tokens de entrenamiento ni la composición exacta del dataset; esa información corresponde a la documentación de Helsinki-NLP.

La arquitectura concreta que expone esta conversión es de 6 capas en el decoder con 16 cabezas de 64 dimensiones. El decoder es un grafo fusionado que sirve tanto para el paso inicial (sin caché, `use_cache_branch = [false]`) como para los pasos posteriores con `past_key_values` de cross-attention y self-attention. La generación arranca con el token pad (id 62089), que debe enmascararse en cada paso, y termina en `</s>` (id 467). El tokenizador es SentencePiece sin modificaciones respecto al original; para el modelo multilingüe es obligatorio anteponer el token de lengua destino (por ejemplo `>>fas<<`, id 802) al primer token de la frase fuente. La búsqueda por defecto del modelo fuente es beam de tamaño 4, aunque la verificación realizada por el autor usó decodificación greedy.

La innovación técnica de esta ficha es puramente de despliegue: exportación con `optimum` (`text2text-generation-with-past`), cuantización dinámica de ONNX Runtime y empaquetado con metadatos de procedencia (`meta.json`) que documentan el hash SHA-256 de cada fichero.

## Capacidades

- Traducción automática unidireccional verificada: inglés → persa (`en-fa`), con el token `>>fas<<` como prefijo obligatorio.
- Traducción multilingüe potencial desde alemán, inglés, francés, portugués y español hacia lenguas indoiranias, heredada del modelo base, aunque la model card solo documenta y verifica la dirección en-fa.
- Generación de texto seq2seq con decodificación greedy o beam search (beam 4 por defecto en el modelo fuente).
- Ejecución en ONNX Runtime sin PyTorch, apta para CPU y entornos móviles (Android).
- Tokenización SentencePiece con vocabulario compartido y tokens de control de lengua.
- No soporta tool calling, function calling, razonamiento multi-paso, agentes, visión ni audio.
- No dispone de modo thinking ni de etiquetas think.

## Casos de uso

- Traducción integrada en aplicaciones Android: el modelo está pensado para el traductor de la app Parseh, ejecutándose con ONNX Runtime en el dispositivo sin conexión ni backend, gracias a sus ~370 MB en int8.
- Traducción inglés-persa en entornos sin GPU: al ser un modelo Marian de tamaño moderado y cuantizado, puede servirse en CPU con latencias aceptables para frases cortas.
- Preprocesado multilingüe de corpus: traducción de documentación técnica o contenido web del inglés al persa dentro de pipelines de datos, con la ventaja de una licencia Apache 2.0 sin restricciones de uso comercial.
- Traducción de subtítulos o textos breves en servicios de mensajería: la ventana de 512 tokens cubre frases y párrafos cortos, adecuada para chats y notas.
- Prototipado de sistemas de traducción en investigación: sirve como baseline reproducible en ONNX para comparar con modelos neuronales más grandes sin necesidad de infraestructura GPU.
- Despliegue en dispositivos de borde (edge computing): el formato ONNX int8 permite ejecución en Raspberry Pi o mini-PC con CPU, útil para kioscos o terminales de traducción.
- Integración en aplicaciones de escritorio multiplataforma: ONNX Runtime está disponible en Windows, macOS y Linux, lo que facilita empaquetar el traductor en herramientas de productividad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que la verificación realizada (una frase corta por dirección, decodificación greedy, CPU) "no es una medición de calidad de traducción; no se realizó ninguna".

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; por el tamaño de los ficheros int8 (~372 MB en total) se puede estimar en torno a 0,5-1 GB de memoria al cargar el modelo y los estados de atención, aunque es una estimación, no un dato publicado.
- GPU recomendadas: no disponible; el artefacto está orientado a CPU con ONNX Runtime.
- Compatibilidad con GPU de consumo: previsiblemente sí en cualquier GPU con suficiente memoria (RTX 3060 en adelante), aunque no hay datos publicados de rendimiento en GPU.
- Opciones de despliegue: ONNX Runtime (Python, C++, Android, etc.); no se distribuyen pesos en formato GGUF, por lo que llama.cpp u Ollama no son aplicables directamente sin conversión adicional.
- Latencia y throughput: no disponibles. La verificación del autor se limitó a una frase corta por dirección en CPU con decodificación greedy.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| parseh/opus-mt-deu_eng_fra_por_spa-iir (esta ficha) | no disponible | 512 | en→fa (verificado); base multilingüe | Apache 2.0 | ONNX int8 |
| Helsinki-NLP/opus-mt-tc-bible-big-deu_eng_fra_por_spa-iir | no disponible | 512 | deu/eng/fra/por/spa → iir | Apache 2.0 | safetensors / PyTorch |
| Helsinki-NLP/opus-mt-en-fa | no disponible | 512 | en→fa | Apache 2.0 | safetensors / PyTorch |
| NLLB-200 (facebook) | 600M-54B (según variante) | 512 | 200 lenguas | CC-BY-NC 4.0 (variantes grandes) | safetensors |

La comparación cuantitativa de calidad no está disponible. Frente al modelo base de Helsinki-NLP, esta variante pierde precisión potencial por la cuantización int8 pero gana portabilidad a ONNX Runtime. Frente a NLLB-200, la licencia Apache 2.0 es más permisiva para uso comercial, aunque la cobertura lingüística es mucho menor.

## Limitaciones y advertencias

- Solo se ha verificado la dirección inglés → persa; el resto de direcciones del modelo base no están documentadas ni probadas en esta conversión.
- La cuantización dinámica int8 puede degradar la calidad de traducción respecto al modelo original en fp32; no se ha medido esa pérdida.
- Riesgo de alucinación y de traducciones incorrectas inherente a los modelos Marian, especialmente en frases largas, dominios especializados o texto con ruido.
- Ventana de contexto limitada a 512 tokens; frases o párrafos más largos requieren segmentación previa.
- Sesgos lingüísticos y culturales heredados del corpus OPUS (predominantemente textos bíblicos y paralelos), que puede infrarepresentar registros coloquiales o técnicos.
- La model card advierte de que la conversión no está avalada por Helsinki-NLP; la atribución y los cambios deben reflejarse según el fichero NOTICE.
- Licencia Apache 2.0: permite uso comercial, pero exige conservar avisos de copyright y atribución a Helsinki-NLP.
- Sin soporte de tool calling, agentes ni razonamiento; no apto para tareas distintas de la traducción.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica escasa validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/parseh/opus-mt-deu_eng_fra_por_spa-iir
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-tc-bible-big-deu_eng_fra_por_spa-iir
- Proyecto OPUS-MT: https://github.com/Helsinki-NLP/Opus-MT
- Tatoeba Translation Challenge: https://github.com/Helsinki-NLP/Tatoeba-Challenge
- Paper OPUS-MT (Tiedemann et al., 2023): https://doi.org/10.1007/s10579-023-09704-w
- Paper OPUS-MT servicios (Tiedemann y Thottingal, 2020): https://aclanthology.org/2020.eamt-1.61
- ONNX Runtime: https://onnxruntime.ai
- Optimum (exportador ONNX): https://github.com/huggingface/optimum
