# Waxech/d3-lstm-bahdanau-uz-tr

## Resumen

D3 es un modelo de traducción automática neuronal uzbeko-turco desarrollado por el equipo Waxech como parte del proyecto académico COE025 Project 4. Se trata de un sistema seq2seq recurrente entrenado desde cero sobre un único corpus paralelo, con 42,06 millones de parámetros, que cubre ambas direcciones (uzbeko a turco y turco a uzbeko) mediante una única red y etiquetas de destino al inicio de la frase fuente. Su relevancia es fundamentalmente didáctica y de investigación: sirve como referencia de línea base frente a modelos preentrenados de gran tamano como NLLB-200 en el mismo conjunto de evaluación FLORES-200.

La arquitectura combina un codificador LSTM bidireccional de 2 capas con atención aditiva de Bahdanau y un decodificador LSTM de 2 capas, todo con embeddings de 512 dimensiones compartidos entre entrada, salida y capa final. El vocabulario se construye con SentencePiece unigram de 16.000 piezas para ambos idiomas. El modelo se entrena sobre 108.808 pares limpios extraídos de OPUS, con un fuerte peso de texto religioso (Tanzil) y cadenas de software (GNOME, KDE4).

Es importante subrayar que no es un traductor de producción: los propios autores lo describen como un proyecto de curso y advierten que queda muy por debajo de NLLB-200 en calidad. Aun así, su publicación resulta útil para reproducibilidad, para comparaciones controladas de arquitecturas recurrentes frente a transformers preentrenados y para estudiar el comportamiento de la atención de Bahdanau en pares de lenguas túrquicas de bajos recursos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Seq2seq recurrente: encoder LSTM bidireccional 2 capas + atención aditiva de Bahdanau + decoder LSTM 2 capas |
| Parametros totales | 42,06 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible como ventana fija; frases de hasta 200 piezas SentencePiece en entrenamiento; decodificación con máximo min(250, 2 × piezas fuente + 10) |
| Tipos de cuantizacion | no disponible (pesos PyTorch en punto flotante; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | uzbeko (uzn_Latn) y turco (tur_Latn) |
| Licencia | other, license_name opus-uz-tr-mixed; uso solo para investigación y docencia |
| Formato de pesos | PyTorch (`d3_model.pt`), más `spm.model` (SentencePiece) y código Python (`model.py`, `batches.py`, `translate.py`) |

## Arquitectura y entrenamiento

El modelo sigue el esquema clásico de traducción neuronal recurrente. El codificador es un LSTM bidireccional de 2 capas con 512 unidades por dirección; la atención es aditiva (Bahdanau), con 512 dimensiones, y la consulta es el estado previo del decodificador. El decodificador es un LSTM de 2 capas con 1024 unidades, cuya entrada combina la palabra anterior con el contexto de atención, y emplea una capa de salida profunda. Los embeddings de 512 dimensiones están atados entre la entrada del codificador, la entrada del decodificador y la capa de salida. Se aplica dropout de 0,3. El vocabulario es SentencePiece unigram de 16.000 piezas compartido entre ambos idiomas, más las etiquetas de destino `<2tr>` y `<2uz>` al inicio de la frase fuente.

El entrenamiento usa teacher forcing, entropía cruzada con label smoothing de 0,1, optimizador Adam con tasa 0,001 reducida a la mitad cuando la métrica de desarrollo deja de mejorar, recorte de gradiente de 1,0 y precisión mixta, con lotes de unos 8.000 tokens con padding y descartando frases de más de 200 piezas. Se entrenó sobre 108.808 pares del corpus limpio de OPUS uz-tr, cada par en ambas direcciones, con la siguiente composición: Tanzil 60.739, wikimedia 26.706, KDE4 10.901, TED2020 5.209, GNOME 3.365, QED 1.241, Tatoeba 330 y tldr-pages 317. La selección de checkpoint se hizo por chrF medio en FLORES-200 dev (mejor época: 15), con parada temprana tras 3 épocas sin mejora y un máximo de 15. El entrenamiento se realizó en una Tesla T4. La decodificación es por búsqueda de haz con 4 haces, sin muestreo, con penalización de longitud α = 1,0 elegida en dev entre 0,0, 0,6 y 1,0.

## Capacidades

- Traducción bidireccional uzbeko-turco con un único modelo, seleccionando dirección mediante las etiquetas `<2tr>` o `<2uz>`.
- Traducción de frases de hasta 200 piezas SentencePiece (aprox. oraciones de longitud moderada).
- Decodificación por búsqueda de haz configurable (4 haces por defecto) con penalización de longitud ajustable.
- Manejo de script latino para uzbeko (uzn_Latn) y turco (tur_Latn).
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No dispone de modo thinking, visión, audio ni otras modalidades.
- Capacidad multilingüe limitada estrictamente a los dos idiomas entrenados.

## Casos de uso

- Investigación académica en traducción automática de bajos recursos: sirve como línea base reproducible para comparar arquitecturas recurrentes con atención frente a transformers preentrenados en el par uzbeko-turco, usando el mismo conjunto FLORES-200 y las mismas métricas (chrF, BLEU).
- Docencia de sistemas seq2seq: el repositorio incluye `model.py`, `batches.py` y `translate.py`, lo que permite a estudiantes inspeccionar la implementación completa de atención de Bahdanau, búsqueda de haz y entrenamiento con teacher forcing.
- Experimentos controlados de tokenización: al usar SentencePiece unigram de 16.000 piezas compartido, se puede estudiar el efecto de un vocabulario conjunto en pares de lenguas túrquicas emparentadas.
- Evaluación de transferencia entre lenguas túrquicas: útil para medir cuánto rinde un modelo entrenado solo con 108.808 pares frente a sistemas multilingües masivos en el mismo dominio de evaluación.
- Traducción exploratoria de cadenas de software: dado el peso de GNOME y KDE4 en el corpus, el modelo puede generar borradores aproximados de cadenas técnicas entre uzbeko y turco, siempre con revisión humana.
- Reproducción de experimentos: los autores publican `prepare_log.json` y `D3_run_record.json` con recuentos, hashes y versiones de librerías, lo que facilita replicar el pipeline en una sola GPU Tesla T4.

## Benchmarks y rendimiento

Resultados publicados por los autores en FLORES-200 dev (997 frases), sacreBLEU:

| Direccion | chrF | BLEU |
|---|---|---|
| Uzbeko → Turco | 35,0 | 6,0 |
| Turco → Uzbeko | 36,3 | 5,6 |

Los resultados de test (FLORES-200 devtest, 1.012 frases) y la comparación con los demás sistemas del proyecto están en el repositorio del equipo, no en la model card. No se han publicado en la información disponible resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros).

## Requisitos de hardware

- VRAM estimada para inferencia: muy reducida; con 42,06 M de parámetros en fp32 los pesos ocupan aproximadamente 170 MB, y el repositorio completo pesa 0,2 GB. Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el entrenamiento se realizó en una Tesla T4, y la inferencia funciona también en CPU.
- Cabe en GPU consumer: sí, en modelos como GTX 1650, RTX 3060, RTX 4090 o incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: al ser un modelo PyTorch con código propio, requiere cargar `model.py` y `batches.py` junto con `d3_model.pt` y `spm.model`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamano y la naturaleza recurrente, la decodificación es secuencial y el throughput por lote será limitado en comparación con transformers.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| D3 (este modelo) | 42,06 M | frases de hasta 200 piezas | LSTM + Bahdanau, entrenado desde cero | other (solo investigación/docencia) | Hugging Face, pesos PyTorch |
| NLLB-200 distilled 600M | 600 M | no disponible en la información | Transformer multilingüe preentrenado | CC-BY-NC 4.0 (según modelo original) | Hugging Face |
| Fine-tuned NLLB del mismo proyecto | no disponible | no disponible | NLLB ajustado sobre los mismos pares | no disponible | repositorio del equipo |

La model card indica explícitamente que D3 se espera muy por debajo de NLLB-200 distilled 600M en el mismo FLORES-200. No se dispone de otros modelos comparables documentados en la información proporcionada.

## Limitaciones y advertencias

- Entrenado con solo unos 109.000 pares, con fuerte presencia de texto religioso (Tanzil) y cadenas de software (GNOME, KDE4); FLORES-200 es texto periodístico, de viajes y conocimiento general, por lo que nombres propios, números y palabras raras suelen traducirse mal.
- Al ser un LSTM pequeno entrenado desde cero, se espera una puntuación muy inferior a la de NLLB-200; no debe usarse como traductor de producción.
- Ningún miembro del equipo habla uzbeko; las comprobaciones humanas se apoyaron en la referencia profesional de FLORES-200, lo que limita la validación cualitativa.
- Riesgo elevado de alucinación y de errores en terminología especializada, especialmente fuera de los dominios del corpus de entrenamiento.
- Licencia restrictiva: los corpus de entrenamiento conservan sus propias licencias, algunas no comerciales (Tanzil, TED2020) o solo para investigación (QED); los pesos deben usarse únicamente para investigación y docencia.
- Cobertura lingüística limitada a uzbeko latino y turco; no cubre otras variantes ni transliteraciones.
- No soporta tool calling, agentes ni modos de razonamiento; su uso está acotado a traducción de frases.
- El formato de pesos es específico (PyTorch con código propio), lo que complica su integración en stacks estándar de serving.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Waxech/d3-lstm-bahdanau-uz-tr
- Repositorio del equipo (código, datos y resultados): https://github.com/ata-sesli/nlp-project-4
- Corpus limpio de entrenamiento: https://github.com/ata-sesli/nlp-project-4/blob/f88f26767863fb2a4b8454b3a388fa259aab456b/data/clean/train.tsv
- OPUS (Tiedemann, 2012): https://opus.nlpl.eu/
- Bahdanau, Cho y Bengio (2015), Neural Machine Translation by Jointly Learning to Align and Translate: https://arxiv.org/abs/1409.0473
- Johnson et al. (2017), Google's Multilingual Neural Machine Translation System: https://arxiv.org/abs/1611.04558
- FLORES-200 (NLLB Team et al., 2022): https://arxiv.org/abs/2207.04672
