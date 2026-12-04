# yuuki14202028/kanakanji-encdec-35m

## Resumen

kanakanji-encdec-35m es un modelo encoder-decoder de 34,6 millones de parámetros especializado en conversión de kana a kanji (かな漢字変換), la tarea central de cualquier motor de entrada japonés (IME). Lo desarrolla el usuario independiente yuuki14202028 y toma como punto de partida el decoder y el tokenizador Unigram de llm-jp/llm-jp-3-150m, reducidos y adaptados a una arquitectura con encoder bidireccional y cross-attention. El modelo recibe una lectura en katakana y un contexto izquierdo opcional, y devuelve texto mixto kanji-kana.

La relevancia del modelo está en su tamaño: con solo 34,6M de parámetros y un repo de 0,6 GB, ofrece una alternativa ligera a los modelos de conversión kana-kanji basados en transformers grandes, apta para ejecutarse en CPU y en dispositivos con recursos limitados. Además, incorpora una innovación práctica: al desactivar la cross-attention en las posiciones del contexto izquierdo, permite reutilizar la caché KV del contexto aunque cambie la lectura, lo que acelera la conversión incremental típica de un IME.

El modelo se entrenó sobre el dataset zenz-v2.5 junto con datos de pseudo-lectura generados a partir de corpus web japonés, con un total de 717 millones de ejemplos, y se publica bajo licencia Apache-2.0. Está pensado exclusivamente para japonés y su uso previsto es la conversión kana-kanji y, opcionalmente, el modo Pure-LM como modelo de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder con encoder bidireccional Transformer y decoder compatible con Llama, con cross-attention en las capas 2, 3 y 4 del decoder |
| Parametros totales | 34.580.995 (encoder 2,6M + cross-attention 3,2M + decoder 28,9M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos publicados en safetensors, evaluacion en fp32) |
| Idiomas soportados | Japones (ja) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (model.safetensors), con codigo PyTorch propio (modeling_encdec.py, tokenization_encdec.py) |

Detalles adicionales de arquitectura: encoder de 3 capas, hidden 256, 4 cabezas, SwiGLU 768, RoPE + QK-Norm; decoder de 6 capas, hidden 512, 8 cabezas con GQA kv=4, SwiGLU 2048, RoPE; vocabulario de salida y contexto de 12.288 tokens (Unigram con byte-fallback, embeddings compartidos) y vocabulario de lectura de 640 tokens a nivel de caracter.

## Arquitectura y entrenamiento

La arquitectura es un encoder-decoder asimétrico. El encoder procesa la lectura en katakana de forma bidireccional con 3 capas y hidden 256, mientras que el decoder, de 6 capas y hidden 512, sigue el esquema de Llama con GQA (kv=4). La conexión entre ambos se realiza mediante cross-attention únicamente en las capas 2, 3 y 4 del decoder, con QK-Norm y una puerta escalar tanh(α). En las posiciones correspondientes al contexto izquierdo se desactiva la cross-attention, lo que permite reutilizar la caché KV del contexto cuando cambia la lectura. El modelo también puede invocarse con `kana_ids=None` para funcionar como Pure-LM.

El entrenamiento parte de pesos del decoder y del tokenizador Unigram de llm-jp/llm-jp-3-150m, reducidos, y utiliza el dataset Miwa-Keita/zenz-v2.5-dataset junto con datos de pseudo-lectura derivados de texto japonés, sumando 717 millones de ejemplos. La model card menciona reordenamiento de candidatos y destilación con llm-jp/llm-jp-3-1.8b y sarashina2.2-3b como modelos profesores, lo que sugiere una fase de post-entrenamiento orientada a mejorar la calidad de la conversión. No se detalla el número exacto de tokens de entrenamiento ni la composición porcentual del dataset.

## Capacidades

- Conversión kana-kanji: transforma lecturas en katakana a texto mixto kanji-kana, con o sin contexto izquierdo.
- Conversión condicionada por contexto: acepta contexto izquierdo para desambiguar lecturas, con reutilización de caché KV.
- Modo Pure-LM: puede operar como modelo de lenguaje invocándolo con `kana_ids=None`.
- Generación de texto en japonés dentro del modo lenguaje.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidad multilingüe limitada al japonés.
- No se documenta modo thinking, visión ni audio.

## Casos de uso

- Motor de entrada japonés (IME): el modelo convierte lecturas katakana en texto kanji-kana en tiempo real; su tamaño de 34,6M permite ejecución en CPU y la reutilización de caché KV acelera la conversión incremental mientras el usuario escribe.
- Corrección y normalización de texto japonés: dado un texto con lecturas o furigana, se puede reconstruir la forma kanji-kana adecuada en pipelines de procesamiento de corpus.
- Asistentes de escritura para japonés: integrado en editores, sugiere la conversión correcta de una lectura según el contexto izquierdo de la frase.
- Preprocesamiento para TTS y ASR: convierte transcripciones fonéticas en katakana a texto escrito con kanji para síntesis de voz o subtitulado.
- Anotación lingüística y creación de datasets: genera formas kanji-kana a partir de lecturas para construir corpus paralelos o datos de entrenamiento.
- Aplicaciones móviles y embebidas: al caber en 0,6 GB y requerir poca memoria, puede desplegarse en dispositivos con recursos limitados sin GPU dedicada.
- Experimentación académica: su arquitectura encoder-decoder con cross-attention selectiva sirve como base para investigar conversión kana-kanji eficiente.

## Benchmarks y rendimiento

Resultados con decodificación greedy en fp32, según la model card:

| Benchmark | Acc@1 | CER micro | CER macro |
|---|---:|---:|---:|
| AJIMEE-Bench (200 casos) | 0,855 (171/200) | 0,0125 | 0,0157 |
| Anthy corpus.1 (1.745 casos) | 0,724 (1.263/1.745) | 0,0405 | 0,0454 |
| Anthy corpus.3 (9.311 casos, no visto) | 0,750 (6.980/9.311) | 0,0494 | 0,0653 |

Desglose de AJIMEE-Bench: con contexto 85/100 (0,850) y sin contexto 86/100 (0,860). Perplejidad Pure-LM sobre textos AJIMEE: 90,99 (frente a 100,31 de la línea base antes de destilación).

## Requisitos de hardware

- VRAM estimada: el modelo tiene 34,6M de parámetros; en fp32 ocupa aproximadamente 138 MB y en fp16 unos 69 MB, más el espacio de activaciones y caché KV, muy reducido.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; una RTX 4090 o una RTX 3060 van sobradas. También funciona en CPU.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 1 GB de memoria, e incluso en CPU.
- Opciones de despliegue: el modelo requiere código PyTorch propio incluido en el repo (modeling_encdec.py y tokenization_encdec.py); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se han publicado cifras concretas; el tamaño reducido y la reutilización de caché KV sugieren latencia baja en CPU, pero no hay mediciones disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kanakanji-encdec-35m | 34,6M | No disponible | Conversion kana-kanji | Apache-2.0 | Hugging Face |
| llm-jp/llm-jp-3-150m | 150M | No disponible | Modelo de lenguaje general | Apache-2.0 | Hugging Face |
| zenz-v2.5 (familia) | No disponible | No disponible | Conversion kana-kanji | No disponible | Hugging Face |

La comparación con modelos específicos de conversión kana-kanji no está disponible en la información proporcionada; los datos de zenz-v2.5 se limitan al dataset utilizado para el entrenamiento.

## Limitaciones y advertencias

- La entrada debe estar en katakana; si se pasa hiragana, la conversión falla.
- La precisión disminuye con entradas que contienen muchos números y símbolos, y con frases extremadamente largas.
- El modelo solo soporta japonés; no hay capacidades multilingües.
- Riesgo de alucinación en el modo Pure-LM y en conversiones ambiguas sin contexto suficiente.
- No se documentan sesgos específicos, pero al entrenarse con corpus web japonés puede heredar sesgos de esos datos.
- La licencia Apache-2.0 permite uso comercial, pero los datos de entrenamiento (zenz-v2.5-dataset, CC-BY-SA 4.0 / ODC-BY) imponen obligaciones de atribución y compartir-igual que conviene revisar antes de un despliegue comercial.
- El despliegue requiere cargar código Python propio del repositorio, lo que añade complejidad frente a modelos con soporte nativo en frameworks estándar.
- No hay soporte documentado de tool calling, agentes ni cuantizaciones GGUF listas para usar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yuuki14202028/kanakanji-encdec-35m
- Modelo base: https://huggingface.co/llm-jp/llm-jp-3-150m
- Dataset de entrenamiento: https://huggingface.co/datasets/Miwa-Keita/zenz-v2.5-dataset
- Benchmark AJIMEE-Bench: https://github.com/azooKey/AJIMEE-Bench
- Corpus Anthy: https://github.com/netsphere-labs/anthy
- Modelo profesor llm-jp-3-1.8b: https://huggingface.co/llm-jp/llm-jp-3-1.8b
- Modelo profesor sarashina2.2-3b: https://huggingface.co/sbintuitions/sarashina2.2-3b
