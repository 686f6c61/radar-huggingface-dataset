# xeon39/xera-ckb-en

## Resumen

Xêra (خێرا, "rápido" en sorani) es un modelo de traducción automática de kurdo central (sorani, `ckb`) a inglés, publicado por el usuario xeon39 en Hugging Face. Se trata de un ajuste fino del modelo OPUS-MT `Helsinki-NLP/opus-mt-tc-bible-big-ira-deu_eng_fra_por_spa`, un transformer encoder-decoder de arquitectura Marian de aproximadamente 240 millones de parámetros, exportado a CTranslate2 con cuantización int8 en un único artefacto de 233 MB.

El modelo resuelve un nicho concreto y poco cubierto: la traducción desde sorani, una lengua iraní con recursos limitados y escasa presencia en sistemas de traducción de propósito general. Su entrenamiento se basa en 21.055 pares sintéticos generados a partir de leyendas de COCO traducidas al sorani mediante MADLAD-400-3B, lo que le permite traducir descripciones de escenas y preguntas sobre ellas con una latencia muy baja (unos 100 ms por frase en CPU de escritorio con 4 hilos).

Es relevante ahora por su perfil de despliegue: al estar empaquetado en CTranslate2 int8, se ejecuta en CPU sin GPU y con un coste computacional mínimo, lo que lo hace apto para pipelines de búsqueda multimodal, indexación de vídeo o preprocesamiento de consultas en entornos con recursos limitados. No obstante, su vocabulario efectivo está acotado al dominio COCO y no compite en calidad general con traductores de mayor tamaño.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Marian/OPUS-MT) |
| Parametros totales | ~240 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrenado con frases cortas; sin límite publicado) |
| Tipos de cuantizacion | int8 (exportación CTranslate2) |
| Idiomas soportados | ckb (kurdo central/sorani), en (inglés) |
| Licencia | Apache-2.0 |
| Formato de pesos | CTranslate2 (int8); tokenizer SentencePiece (`source.spm`/`target.spm`, vocab 60k) en `tokenizer/` |

## Arquitectura y entrenamiento

El modelo parte de OPUS-MT, un transformer encoder-decoder de tipo Marian con atención estándar y vocabulario SentencePiece de 60.000 tokens. El ajuste fino se realizó con `MarianMTModel` de transformers en modo full fine-tune, con AdamW, learning rate 5e-5, batch de 32, 3 épocas y semilla 0, sobre una única RTX 5060 Ti en unos 4 minutos. La pérdida en el conjunto reservado por época fue 2,993 (antes del ajuste), 0,957, 0,915 (modelo conservado) y 0,937.

Los datos de entrenamiento son 21.055 pares sintéticos construidos a partir de 24.000 leyendas del conjunto COCO train-2017 (CC BY 4.0). Cada leyenda se convirtió en una descripción plana o en una de 8 plantillas de pregunta ("When does the video show ...?"), y MADLAD-400-3B (int8, greedy) generó la versión en sorani. Se descartaron pares no traducidos, demasiado largos o desalineados por longitud, quedando 21.555 pares, de los cuales 500 se reservaron para validación. La dirección de aprendizaje es sorani → inglés original. No se emplearon datos traducidos por personas ni con licencia share-alike.

La exportación se realizó con `ct2-transformers-converter --quantization int8`, generando un artefacto de 233 MB. El tokenizador Marian se distribuye en el subdirectorio `tokenizer/` y los ajustes exactos de entrenamiento están en `TRAINING.json`. Cada frase de origen debe ir precedida del token de idioma `>>eng<<`.

## Capacidades

- Traducción de texto de sorani (kurdo central) a inglés, con foco en frases cortas descriptivas y preguntas.
- Traducción de preguntas interrogativas generadas con 8 plantillas distintas ("When does the video show ...?", entre otras).
- Ejecución en CPU con cuantización int8 y latencia de aproximadamente 0,1 s por frase corta con 4 hilos.
- Integración con la librería CTranslate2 y con el tokenizador de transformers (`AutoTokenizer`).
- No dispone de tool calling, function calling, capacidades de agente, razonamiento multi-paso, visión ni audio.
- Capacidad multilingüe limitada estrictamente al par ckb → en; no traduce a sorani ni cubre otros idiomas.

## Casos de uso

- Búsqueda multimodal de vídeo a partir de consultas en sorani: el modelo traduce la pregunta al inglés y esta se usa para buscar momentos en vídeo con SigLIP2; es el escenario para el que fue evaluado y donde su latencia de ~100 ms por consulta resulta adecuada.
- Indexación y etiquetado de contenido audiovisual: traducción por lotes de descripciones o metadatos en sorani a inglés para alimentar pipelines de búsqueda o catalogación.
- Preprocesamiento de consultas en aplicaciones de recuperación de información: normalización rápida de preguntas en sorani antes de pasarlas a un motor de búsqueda en inglés.
- Filtrado y enrutamiento en sistemas de atención al cliente: traducción de mensajes breves de usuarios soranihablantes para clasificarlos o derivarlos a un agente que opere en inglés.
- Componente auxiliar en sistemas de traducción en cascada: uso como traductor rápido de primera pasada junto a un modelo mayor para decidir cuándo se necesita una traducción de mayor calidad.
- Despliegue en entornos sin GPU: al ejecutarse en CPU con int8 y 233 MB, encaja en servidores modestos, contenedores ligeros o dispositivos de borde para traducción de frases cortas.
- Anotación y generación de datos: traducción de leyendas o descripciones en sorani a inglés para crear conjuntos de datos bilingües de bajo coste en dominios visuales.

## Benchmarks y rendimiento

Evaluación sobre 65 preguntas en sorani acerca de 20 vídeos con licencia abierta (77 minutos): cada pregunta se traduce y el inglés resultante se usa para buscar en los vídeos con SigLIP2; R@5 indica que el momento correcto está entre los 5 primeros resultados.

| Preguntas en sorani | MADLAD-400-3B | Xêra |
|---|---|---|
| Todas (65; dev 49 / test 16) | 75,5 / 81,2 | 63,3 / 62,5 |
| Las 14 más largas (más de 30 tokens MADLAD) | 10 encontradas | 10 encontradas |
| Tiempo por pregunta (CPU de escritorio, 4 hilos) | ~650 ms | ~100 ms |

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el modo documentado (CPU, int8); el artefacto ocupa 233 MB en disco y una huella de memoria del orden de cientos de MB.
- GPU recomendadas: no se especifican; el modelo está pensado para CPU con CTranslate2. Puede ejecutarse en GPU con CTranslate2 si se configura `device="cuda"`, pero no hay datos publicados de rendimiento en GPU.
- Cabe en cualquier GPU de consumo e incluso en CPU de escritorio; el ajuste fino se realizó en una RTX 5060 Ti.
- Opciones de despliegue: CTranslate2 (documentado), con tokenizador de transformers; no se mencionan integraciones con vLLM, TGI, llama.cpp u Ollama.
- Latencia y throughput: aproximadamente 0,1 s por frase corta en CPU de escritorio con 4 hilos; el throughput no se publica.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xêra (xeon39/xera-ckb-en) | ~240 M | no disponible | R@5 63,3 / 62,5 (dev/test); ~100 ms por pregunta en CPU | Apache-2.0 | Hugging Face (CTranslate2 int8) |
| MADLAD-400-3B | 3 B | no disponible | R@5 75,5 / 81,2 (dev/test); ~650 ms por pregunta en CPU | Apache-2.0 | Hugging Face |
| Helsinki-NLP/opus-mt-tc-bible-big-ira-deu_eng_fra_por_spa | ~240 M (estimado, familia OPUS-MT) | no disponible | no disponible | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- El modelo aprendió únicamente de leyendas de COCO, por lo que las palabras fuera del vocabulario de COCO se sustituyen a menudo por palabras de COCO: "sign" → "surfboard", "drone" → "doughnut", "fireworks" → "fire fighter".
- En preguntas largas, el resto de palabras suele localizar la escena correcta; en preguntas cortas, una sola palabra errónea hace perder el resultado.
- Calidad inferior a MADLAD-400-3B en la métrica R@5 (63,3 frente a 75,5 en dev), aunque con una latencia unas 6,5 veces menor.
- Entrenado con datos sintéticos generados por otro modelo, lo que puede propagar sesgos y errores de MADLAD-400-3B.
- Dominio restringido a descripciones visuales y preguntas sobre escenas; no es un traductor de propósito general.
- Solo cubre la dirección ckb → en; no traduce a sorani ni entre otros idiomas.
- Riesgo de alucinación léxica: sustituciones de palabras plausibles pero incorrectas, especialmente en vocabulario fuera de COCO.
- Licencia Apache-2.0, que permite uso comercial; los datos de entrenamiento derivan de COCO Captions (CC BY 4.0) y de traducciones de MADLAD-400 (Apache-2.0), sin datos share-alike.
- No hay datos publicados sobre longitud máxima de contexto ni sobre comportamiento con textos largos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/xeon39/xera-ckb-en
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-tc-bible-big-ira-deu_eng_fra_por_spa
- Traductor usado para generar los datos: https://huggingface.co/google/madlad400-3b-mt
- OPUS-MT (Tiedemann y Thottingal, EAMT 2020): no disponible enlace directo en la información proporcionada
- COCO Captions (Chen et al., 2015): no disponible enlace directo en la información proporcionada
- MADLAD-400 (Kudugunta et al., 2023): no disponible enlace directo en la información proporcionada
