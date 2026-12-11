# parseh/opus-mt-inc-en

## Resumen

`parseh/opus-mt-inc-en` es una conversión a ONNX con cuantización int8 dinámica del modelo de traducción automática neuronal `Helsinki-NLP/opus-mt-tc-bible-big-inc-en`, desarrollado por el grupo Helsinki-NLP (Universidad de Helsinki) dentro del proyecto OPUS-MT y del Tatoeba Translation Challenge. El modelo original es un transformer Marian de tipo encoder-decoder entrenado para traducir desde lenguas indoarias (código `inc`, con el hindi como idioma principal soportado en esta ficha) hacia el inglés. La conversión la firma el usuario `parseh` para su aplicación Parseh, un traductor para Android que ejecuta inferencia con ONNX Runtime.

La relevancia de esta ficha es doble. Por un lado, documenta un caso de uso muy concreto de despliegue en dispositivo: pesos exportados con `optimum`, cuantizados a `QUInt8` por canal y empaquetados junto con los tokenizadores SentencePiece originales, lo que permite ejecutar traducción hindi-inglés en CPU sin dependencia de frameworks de deep learning pesados. Por otro lado, sirve como referencia de las limitaciones de este tipo de conversiones: no hay reentrenamiento ni ajuste fino, no se han publicado mediciones de calidad de traducción y el modelo está pensado para una única dirección (hindi a inglés).

Arquitectónicamente se trata de un Marian NMT clásico, no de un modelo generativo de propósito general: 6 capas de decoder, 16 cabezas de atención de dimensión 64, tokenizadores SentencePiece con vocabularios independientes para origen y destino, y una longitud máxima de generación de 512 tokens. El repositorio ocupa 0,4 GB y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder Marian (NMT) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible como ventana de contexto; `max_length` de generación = 512 tokens |
| Tipos de cuantizacion | int8 dinámica (ONNX Runtime, pesos QUInt8, per channel, subgrafos incluidos) |
| Idiomas soportados | hindi (origen) e inglés (destino); el modelo base es multilingüe `inc`-en |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`encoder_model.int8.onnx`, `decoder_model_merged.int8.onnx`), tokenizadores SentencePiece (`source.spm`, `target.spm`) y `vocab.json` |

## Arquitectura y entrenamiento

El modelo subyacente es un Marian NMT de tipo transformer encoder-decoder, la arquitectura estándar de la familia OPUS-MT. Según la model card, el decoder consta de 6 capas con 16 cabezas de atención de dimensión 64, y el grafo ONNX incluye un decoder fusionado (`decoder_model_merged.onnx`) que cubre tanto el paso inicial sin caché como los pasos posteriores con `past_key_values`. El tokenizador es SentencePiece con modelos separados para origen y destino, y el vocabulario se mapea a IDs mediante `vocab.json`. El decoder arranca con el token de padding (id 62025) y la generación se detiene en `</s>` (id 701); la búsqueda por defecto de Helsinki-NLP es beam search de anchura 4.

El modelo base `Helsinki-NLP/opus-mt-tc-bible-big-inc-en` procede del Tatoeba Translation Challenge y del corpus OPUS, con un entrenamiento orientado a traducción multilingüe de lenguas indoarias al inglés. La model card del repositorio convertido no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo etapas de ajuste con RLHF o DPO; esos datos corresponden a la documentación del modelo original de Helsinki-NLP, no incluida aquí. La conversión realizada por `parseh` no introduce reentrenamiento ni ajuste fino: solo exporta con `optimum` (opset 17, tarea `text2text-generation-with-past`) y aplica cuantización dinámica de ONNX Runtime. Se verificó únicamente que la inferencia produce salida en el alfabeto de destino, estable entre ejecuciones y sin token de padding; la propia model card advierte que esto no constituye una medición de calidad de traducción.

## Capacidades

- Traducción automática hindi a inglés en una única dirección (`hi-en`), sin token de idioma de destino.
- Ejecución en CPU mediante ONNX Runtime, sin necesidad de PyTorch ni de GPU.
- Tokenización SentencePiece integrada para origen y destino, con manejo de piezas desconocidas como `<unk>` (id 959).
- Decodificación con caché (`past_key_values`) para generación autorregresiva eficiente paso a paso.
- Compatible con beam search (por defecto beam 4 en la configuración original) y con decodificación greedy.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento; es un modelo de traducción especializado y no un LLM generativo.
- Capacidad multilingüe limitada: aunque el modelo base cubre lenguas indoarias, esta ficha y la model card documentan únicamente el par hindi-inglés.

## Casos de uso

- Traducción offline en Android: la aplicación Parseh integra los dos grafos ONNX y los tokenizadores para traducir texto hindi a inglés sin conexión, aprovechando el tamaño reducido (0,4 GB) y la cuantización int8 para ejecutar en CPU de móvil.
- Traducción por lotes en servidores sin GPU: al ser ONNX puro, se puede desplegar con ONNX Runtime en contenedores ligeros para procesar grandes volúmenes de texto hindi-inglés en pipelines de datos.
- Localización de contenido: traducción de documentación, subtítulos o catálogos de productos del hindi al inglés como paso previo a una revisión humana, dado el bajo coste computacional por frase.
- Preprocesamiento para análisis de datos: conversión de reseñas, tickets o mensajes de usuario en hindi a inglés para alimentar herramientas de análisis de sentimiento o clasificación entrenadas en inglés.
- Sistemas de traducción asistida en entornos con recursos limitados: integración en dispositivos embebidos o Raspberry Pi mediante ONNX Runtime, donde no es viable cargar un modelo transformer grande.
- Evaluación de pipelines de cuantización: sirve como ejemplo reproducible de exportación `optimum` + cuantización dinámica int8 para comparar latencia y fidelidad frente al modelo Marian original en FP32.
- Traducción de emergencia en campo: uso en aplicaciones de asistencia humanitaria o sanitaria donde se requiere traducción hindi-inglés sin conectividad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo documenta una comprobación funcional (una frase corta por dirección, decodificación greedy, salida en el alfabeto de destino, estable entre ejecuciones y sin token de padding) y advierte explícitamente que no se realizó ninguna medición de calidad de traducción.

## Requisitos de hardware

- VRAM estimada: no aplica para el despliegue previsto; el modelo está pensado para CPU. En GPU, los dos grafos int8 (aproximadamente 230 MB el decoder y 140 MB el encoder) caben holgadamente en cualquier GPU con 2 GB o más.
- GPU recomendadas: no requiere GPU; si se usa, cualquier GPU moderna (RTX 3060, RTX 4090, A100, H100) es sobredimensionada para este modelo.
- GPU de consumo: cabe en cualquier GPU de consumo, e incluso en iGPU y en CPU de móvil, que es el objetivo del autor.
- Opciones de despliegue: ONNX Runtime (Python, Android, C++), con los grafos `encoder_model.int8.onnx` y `decoder_model_merged.int8.onnx`; no se mencionan integraciones con vLLM, TGI, llama.cpp ni Ollama, que no aplican a este formato.
- Latencia y throughput: no disponibles. La model card no publica tiempos de inferencia; solo indica que se verificó con ONNX Runtime 1.32.0 en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / max_length | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| `parseh/opus-mt-inc-en` (esta ficha) | no disponible | 512 tokens de generación | hi → en | Apache 2.0 | ONNX int8 |
| `Helsinki-NLP/opus-mt-tc-bible-big-inc-en` | no disponible | 512 tokens de generación | inc → en (multilingüe) | Apache 2.0 | safetensors / PyTorch |
| `Helsinki-NLP/opus-mt-hi-en` | no disponible | no disponible | hi → en | Apache 2.0 | PyTorch |
| Modelos NLLB-200 (Meta) | hasta 54.500 M en la variante grande | no disponible | 200 idiomas | CC-BY-NC 4.0 (no comercial) | PyTorch / CTranslate2 |

La comparación con NLLB-200 es relevante por licencia: NLLB restringe el uso comercial, mientras que esta conversión es Apache 2.0. Los modelos OPUS-MT de Helsinki-NLP comparten arquitectura Marian y licencia permisiva, pero el repositorio convertido añade el formato ONNX int8 y la ejecución en CPU. No se dispone de datos de calidad comparativa entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Solo traduce hindi a inglés; no soporta la dirección inversa ni otros pares de idiomas en esta conversión.
- No se ha medido la calidad de traducción; la verificación del autor es puramente funcional y no garantiza fidelidad semántica.
- La cuantización int8 dinámica puede degradar ligeramente la calidad respecto al modelo FP32 original; no se documenta el impacto.
- Riesgo de alucinación y de traducciones incorrectas en dominios especializados (técnico, legal, médico) y en textos con jerga o code-switching hindi-inglés.
- Sesgos potenciales heredados de los corpus OPUS y Tatoeba, que pueden infrarrepresentar variedades dialectales del hindi o sobrerrepresentar ciertos registros.
- El modelo base es multilingüe `inc`-en; esta conversión documenta solo el par hindi-inglés, por lo que otros idiomas indoarios no están garantizados.
- La conversión no está avalada por Helsinki-NLP; para citas académicas debe referenciarse el modelo original.
- Licencia Apache 2.0: permite uso comercial, pero exige conservar el aviso de licencia y la atribución a Helsinki-NLP.
- El decoder debe arrancar con el token de padding (id 62025) y excluirlo en cada paso; una implementación incorrecta produce salidas degeneradas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/parseh/opus-mt-inc-en
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-tc-bible-big-inc-en
- Proyecto OPUS-MT: https://github.com/Helsinki-NLP/Opus-MT
- Tatoeba Translation Challenge: https://github.com/Helsinki-NLP/Tatoeba-Challenge
- Paper OPUS-MT (Tiedemann et al., 2023): https://doi.org/10.1007/s10579-023-09704-w
- Paper OPUS-MT servicios (Tiedemann y Thottingal, 2020): https://aclanthology.org/2020.eamt-1.61
- Paper Tatoeba Translation Challenge (Tiedemann, 2020): https://aclanthology.org/2020.wmt-1.139
