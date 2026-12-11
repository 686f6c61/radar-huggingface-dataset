# parseh/opus-mt-tr-en

## Resumen

`parseh/opus-mt-tr-en` es una conversión a ONNX con cuantización int8 del modelo de traducción automática `Helsinki-NLP/opus-mt-tc-big-tr-en`, desarrollado originalmente por el grupo Helsinki-NLP (Universidad de Helsinki) en el marco del proyecto OPUS-MT y del Tatoeba Translation Challenge. El modelo traduce de turco a inglés y está pensado para su integración en la aplicación Parseh (Android), donde se ejecuta mediante ONNX Runtime.

La conversión no implica reentrenamiento ni ajuste fino: los pesos son los de Helsinki-NLP, modificados únicamente por la exportación a ONNX (exportador `optimum`, opset 17) y por la cuantización dinámica de 8 bits de ONNX Runtime (pesos `QUInt8`, por canal). El resultado son dos grafos ONNX (encoder y decoder merged) que suman aproximadamente 0,4 GB en el repositorio, lo que permite despliegue en dispositivos con recursos limitados.

Se trata de un transformer encoder-decoder de arquitectura Marian, con 6 capas en el decoder y 16 cabezas de atención de dimensión 64. Su relevancia radica en ser una alternativa ligera y cuantizada para traducción turco-inglés en entornos de borde, aunque el autor advierte explícitamente de que no se ha realizado ninguna medición de calidad de traducción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Marian) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (`max_length` del modelo fuente) |
| Tipos de cuantizacion | int8 dinamica (pesos QUInt8, por canal) para ONNX Runtime |
| Idiomas soportados | turco (tr), ingles (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX (`encoder_model.int8.onnx`, `decoder_model_merged.int8.onnx`) |

## Arquitectura y entrenamiento

El modelo base es un transformer Marian de tipo encoder-decoder, entrenado por Helsinki-NLP dentro del Tatoeba Translation Challenge (modelo `Tatoeba-MT-models/tur-eng/opusTCv20210807+bt_transformer-big_2022-03-17`, liberado el 2022-03-17). La variante "big" emplea 6 capas en el decoder con 16 cabezas de atención de 64 dimensiones, según se detalla en la model card de la conversión. No se dispone en la información proporcionada del número exacto de parámetros totales ni de la composición del dataset de entrenamiento (número de tokens, proporción de datos paralelos, uso de backtranslation más allá de la etiqueta `+bt` del nombre del modelo).

La innovación técnica de esta ficha no reside en el entrenamiento, sino en la conversión: exportación con `optimum` en modo `text2text-generation-with-past` (decoder merged, un único grafo para todos los pasos de decodificación) y cuantización dinámica de ONNX Runtime con pesos `QUInt8` por canal, incluyendo subgrafos. El tokenizador se mantiene exactamente como lo distribuye Helsinki-NLP (`source.spm`, `target.spm`, `vocab.json`), y los ficheros `config.json` y `generation_config.json` son los del modelo fuente sin cambios.

## Capacidades

- Traducción automática unidireccional turco → inglés.
- Generación de texto secuencial con decodificación autoregresiva y caché de clave-valor (past key values).
- Soporte de búsqueda por haz (beam search); el valor por defecto de Helsinki-NLP es beam 4.
- Tokenización SentencePiece con vocabulario compartido y mapeo a `vocab.json` (pieza desconocida → `<unk>`, id 52508).
- Ejecución en ONNX Runtime, incluyendo CPU y potencialmente entornos móviles (Android, según el caso de uso original).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión ni audio.
- Capacidad multilingüe limitada a la pareja turco-inglés; el modelo base es parte de una familia multilingüe, pero esta conversión está orientada a la dirección `tr-en`.

## Casos de uso

- Traducción integrada en aplicaciones Android: el modelo está exportado específicamente para ONNX Runtime y cabe en 0,4 GB, lo que permite incluirlo en la app Parseh o en aplicaciones similares que necesiten traducción offline sin depender de servicios en la nube.
- Traducción de documentación técnica turca a inglés: con una ventana de 512 tokens, puede procesar párrafos y secciones de manuales, fragmentando el texto por párrafos para respetar el límite.
- Preprocesamiento de datos para pipelines de NLP: traducción de corpus turcos a inglés antes de aplicar modelos de análisis de sentimiento, clasificación o extracción de entidades entrenados en inglés.
- Atención al cliente en entornos con conectividad limitada: al ejecutarse localmente con ONNX Runtime, permite traducir mensajes de usuarios turcos a inglés para que un agente o sistema posterior los procese, sin enviar datos a terceros.
- Traducción de reseñas y contenido generado por usuarios: útil en plataformas que reciben texto en turco y necesitan mostrarlo en inglés, con la ventaja de la cuantización int8 para reducir costes de cómputo en servidores CPU.
- Prototipado y evaluación de pipelines de traducción: al ser un modelo pequeño y ligero, sirve como línea base rápida para comparar con modelos de mayor tamaño o para validar infraestructura de despliegue ONNX antes de escalar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que la comprobación realizada con ONNX Runtime 1.32.0 (Python, CPU, decodificación greedy, una frase corta por dirección) verificó que la salida está en el alfabeto de destino, es idéntica en dos ejecuciones, no contiene el token de pad y produce una línea no vacía, pero concluye que "esto no es una medición de la calidad de traducción; no se realizó ninguna".

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 0,4 GB, por lo que la huella en memoria es reducida y apta para CPU.
- GPU recomendadas: no se especifican; el modelo está pensado para ONNX Runtime en CPU y en Android. Cualquier GPU con soporte de ONNX Runtime (por ejemplo, RTX 4090, A100, H100) podría ejecutarlo, pero no hay datos de rendimiento publicados.
- Cabe en GPU de consumo: sí, por tamaño (0,4 GB), aunque no se han publicado mediciones.
- Opciones de despliegue: ONNX Runtime (versión probada 1.32.0); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este formato.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| parseh/opus-mt-tr-en | no disponible | 512 | CC-BY-4.0 | ONNX int8 | Hugging Face |
| Helsinki-NLP/opus-mt-tc-big-tr-en | no disponible | 512 | CC-BY-4.0 | Safetensors/PyTorch (Marian) | Hugging Face |
| Otros modelos OPUS-MT tr-en de la familia Tatoeba | no disponible | 512 | CC-BY-4.0 | Safetensors/PyTorch | Hugging Face |

La comparación principal es con el modelo fuente: misma arquitectura y pesos, pero el original no está cuantizado ni exportado a ONNX, por lo que requiere PyTorch/Transformers y más memoria. No se dispone de datos de rendimiento comparativo entre ambos en la información proporcionada.

## Limitaciones y advertencias

- Solo traduce en la dirección turco → inglés; no soporta la dirección inversa ni otros pares de idiomas.
- Ventana de contexto limitada a 512 tokens, lo que obliga a fragmentar textos largos.
- No se ha realizado ninguna evaluación de calidad de traducción; el autor lo indica expresamente.
- Riesgo de alucinación y de errores de traducción inherente a los modelos Marian, especialmente en dominios especializados o texto con ruido.
- Sesgos potenciales heredados de los datos de entrenamiento de OPUS/Tatoeba, no documentados en la información disponible.
- La licencia CC-BY-4.0 permite uso comercial, pero exige atribución a Helsinki-NLP y al trabajo de conversión; debe conservarse el fichero `NOTICE` con la atribución y los cambios realizados.
- La conversión no está avalada por Helsinki-NLP, según advierte el autor.
- El token de pad (id 57059) debe excluirse en cada paso de decodificación y la generación debe detenerse en `</s>` (id 43741) o al alcanzar el límite de longitud.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica una adopción aún nula y ausencia de validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/parseh/opus-mt-tr-en
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-tc-big-tr-en
- Proyecto OPUS-MT: https://github.com/Helsinki-NLP/Opus-MT
- Tatoeba Translation Challenge: https://github.com/Helsinki-NLP/Tatoeba-Challenge
- Artículo OPUS-MT (EAMT 2020): https://aclanthology.org/2020.eamt-1.61
- Artículo Tatoeba Translation Challenge (WMT 2020): https://aclanthology.org/2020.wmt-1.139
- European Language Grid (proyecto piloto 2866): https://live.european-language-grid.eu/catalogue/#/resource/projects/2866
- Proyecto FoTran: https://www.helsinki.fi/en/researchgroups/natural-language-understanding-with-cross-lingual-grounding
