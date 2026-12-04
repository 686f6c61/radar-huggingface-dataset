# pakutoma/jasmine-yomi-0.8b

## Resumen

jasmine-yomi-0.8b es un modelo especializado en conversión de grafemas a fonemas (G2P) para japonés, concretamente en la estimación de lecturas de kanji en contexto (lectura yomi y generación de furigana). Lo desarrolla el usuario independiente pakutoma mediante un ajuste fino completo (full SFT) del modelo base Qwen/Qwen3.5-0.8B, un transformer causal de 24 capas con hidden_size=1024 y 752 millones de parámetros en bfloat16.

El problema que resuelve es clásico en el procesamiento del japonés: la lectura de un kanji depende del contexto léxico y gramatical, por lo que un diccionario estático no basta. El modelo recibe texto japonés con kanji y kana mezclados y devuelve la lectura en hiragana respetando el contexto, incluyendo la expansión de palabras en inglés y cifras numéricas.

Es relevante porque combina una precisión de estado del arte en su tarea concreta (99,01 % de exactitud estricta sobre el benchmark JKYB-Parakeet, 13.536 frases) con un tamaño muy reducido (0,75 B de parámetros) y licencia Apache-2.0, lo que permite desplegarlo en CPU o GPU de consumo. Existe además una familia completa (0.8b, 2b y 4b) con versiones GGUF para llama.cpp.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal decoder-only (Qwen3_5ForCausalLM, text-only, 24 capas, hidden_size=1024) |
| Parámetros totales | 752.393.024 (0,75 B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el ejemplo de vLLM fija max_model_len=2048; max_pair_tokens de entrenamiento=512) |
| Tipos de cuantización | BF16 (nativo), Q8_0 y Q4_K_M en la versión GGUF |
| Idiomas soportados | Japonés (ja) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (bfloat16); GGUF (BF16, Q8_0, Q4_K_M) en repo separado |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Qwen3.5, en su variante text-only de 24 capas y dimensión oculta 1024, con pesos en bfloat16. No emplea mezcla de expertos ni arquitecturas híbridas: es un modelo denso pequeño ajustado para una única tarea de transformación texto a texto. El ajuste se realizó con full SFT (actualización de todos los parámetros) sin truncamiento y con max_pair_tokens=512.

Los datos de entrenamiento provienen de pakutoma/reazonspeech-v2-reading (derivado de ReazonSpeech v2) y de CC-100. Las anotaciones de lectura se generaron automáticamente con tres modelos docentes: DeepSeek-V4-Flash-0731 (MIT), Qwen3.8-27B (Apache-2.0) y Gemma 4 31B (Apache-2.0). La innovación destacable no está en la arquitectura sino en el protocolo de inferencia: no se usa plantilla de chat, sino que el texto de entrada se concatena directamente con el token especial `<sep>` (ID 248077) sin token BOS, y la generación se detiene en `<|im_end|>` (ID 248046) con decodificación greedy.

## Capacidades

- Estimación de lectura de kanji en contexto (yomi): convierte kanji y katakana a hiragana según el contexto de la frase.
- Generación de furigana a nivel de frase completa, no palabra a palabra.
- Expansión de palabras en inglés y de cifras numéricas (incluidos kanji numéricos) a hiragana.
- Conservación de las partículas は y へ tal como están escritas (no las convierte en わ ni え), y preservación de la puntuación básica 。、！？.
- Conservación del signo de prolongación vocálica ー en la salida.
- No soporta tool calling ni function calling: es un modelo de tarea única, no un asistente general.
- No soporta agentes ni razonamiento multi-paso más allá de la propia frase de entrada.
- Capacidad monolingüe: únicamente japonés.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Generación de furigana para textos educativos: el modelo recibe cada frase de un libro de texto y devuelve la lectura en hiragana, lo que permite renderizar ruby sobre los kanji; su precisión del 99,01 % en lectura on y 98,77 % en kun lo hace adecuado para materiales de aprendizaje.
- Síntesis de voz (TTS) en japonés: la salida en hiragana sirve como entrada fonética para motores TTS, resolviendo la ambigüedad de lectura de kanji que de otro modo produciría pronunciaciones erróneas.
- Preprocesado para pipelines de ASR y alineamiento: convertir transcripciones con kanji a kana para comparar contra salidas fonéticas de reconocedores de voz o para calcular tasas de error a nivel de kana.
- Indexación y búsqueda fonética: generar lecturas para permitir búsquedas por sonido (por ejemplo, localizar un nombre propio escrito en kanji a partir de cómo suena) en catálogos o bases de datos.
- Normalización de texto para motores de lectura de pantalla y accesibilidad: producir la lectura correcta de menús, avisos y documentos administrativos con abundantes kanji compuestos.
- Anotación de corpus a bajo coste: al ser un modelo de 0,75 B con licencia Apache-2.0, puede ejecutarse en lote sobre grandes volúmenes de texto en CPU o en una sola GPU de consumo, sustituyendo a modelos docentes mucho mayores en la fase de anotación de lecturas.
- Verificación de diccionarios de lectura: detectar entradas de un diccionario G2P cuya lectura estática falla en contexto comparándola con la salida del modelo.

## Benchmarks y rendimiento

Evaluación sobre JKYB-Parakeet (Parakeet-Inc/joyo-kanji-yomi-benchmark-parakeet), 13.536 frases, jkyb-eval 0.2.0, comando g2p, decodificación greedy:

| Métrica | jasmine-yomi-0.8b |
|---|---:|
| Accuracy (exacta) | 99,01 % (13.402 / 13.536) |
| Relaxed Accuracy | 99,06 % |
| Target Kana-CER (raw / @1) | 1,03 % / 0,89 % |
| Sentence Kana-CER | 3,18 % |
| on_yomi (7.056 casos) | 99,32 % |
| kun_yomi (6.108 casos) | 98,77 % |
| joyo_appendix_reading (372 casos) | 97,04 % |

El autor advierte que el Sentence Kana-CER incluye una discrepancia sistemática: el benchmark escribe las partículas は y へ como ワ y エ, mientras que el modelo las emite tal cual se escriben, lo que penaliza esa métrica de frase sin reflejar un error real de lectura.

Comparación dentro de la familia jasmine-yomi (mismo benchmark):

| Modelo | Base | Parámetros | Accuracy | Relaxed Acc | Target CER (raw / @1) |
|---|---|---:|---:|---:|---:|
| jasmine-yomi-0.8b | Qwen3.5-0.8B | 0,75 B | 99,01 % | 99,06 % | 1,03 % / 0,89 % |
| jasmine-yomi-2b | Qwen3.5-2B | 1,88 B | 99,05 % | 99,10 % | 0,89 % / 0,80 % |
| jasmine-yomi-4b | Qwen3.5-4B | 4,21 B | 99,29 % | 99,33 % | 0,70 % / 0,61 % |

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 1,5 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica unos 2-3 GB.
- VRAM estimada en GGUF Q8_0: alrededor de 0,9-1 GB; en Q4_K_M: alrededor de 0,5-0,6 GB.
- GPU recomendadas: cualquier GPU con 4 GB o más de VRAM; funciona bien en RTX 3060, RTX 4060, RTX 4090, L4, A10, A100 y H100.
- Cabe holgadamente en GPU de consumo e incluso en CPU: con Q4_K_M es viable la inferencia en CPU con llama.cpp a velocidades interactivas para frases individuales.
- Opciones de despliegue: transformers (bfloat16), vLLM (el autor incluye ejemplo con max_model_len=2048), llama.cpp mediante el repo GGUF, y por extensión Ollama o TGI a partir de los mismos pesos.
- Latencia y throughput: no disponibles de forma oficial; dado el tamaño, se espera decodificación de decenas a cientos de tokens por segundo en GPU moderna, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Tarea | Accuracy en JKYB-Parakeet | Contexto | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|---|
| jasmine-yomi-0.8b | 0,75 B | G2P japonés | 99,01 % | no disponible | Apache-2.0 | HF + GGUF |
| jasmine-yomi-2b | 1,88 B | G2P japonés | 99,05 % | no disponible | Apache-2.0 (según familia) | HF + GGUF |
| jasmine-yomi-4b | 4,21 B | G2P japonés | 99,29 % | no disponible | Apache-2.0 (según familia) | HF + GGUF |

No se dispone en la información proporcionada de resultados de otros sistemas G2P japoneses (por ejemplo, diccionarios de lectura o modelos de la competencia) sobre el mismo benchmark, por lo que la comparación externa queda como no disponible.

## Limitaciones y advertencias

- Modelo de tarea única: no es un asistente conversacional ni un modelo de propósito general; usarlo fuera de la conversión a hiragana producirá resultados no fiables.
- El protocolo de inferencia es estricto: sin plantilla de chat, concatenando `<sep>` (ID 248077) al texto y sin BOS; ignorar esta convención degrada la salida.
- Solo japonés: no procesa otros idiomas ni mezclas de idiomas más allá de expandir palabras inglesas a kana.
- Las lecturas se generaron con modelos docentes automáticos, por lo que los errores de esos docentes pueden haberse propagado al conjunto de entrenamiento.
- Riesgo de alucinación en frases con kanji poco frecuentes, nombres propios o lecturas irregulares (jukujikun); el propio benchmark muestra un 97,04 % en la categoría de lecturas del apéndice de kanji jōyō, por debajo de la media.
- Política de salida específica: conserva は y へ como partículas escritas y no las convierte a su pronunciación, lo que puede no encajar con pipelines que esperan una transcripción fonética estricta.
- La longitud de contexto efectiva no está documentada; el ejemplo oficial limita a 2048 tokens y el entrenamiento usó pares de hasta 512 tokens, por lo que textos muy largos deben dividirse en frases.
- Licencia Apache-2.0: permite uso comercial, pero conviene verificar las condiciones de los datasets de origen (ReazonSpeech v2 y CC-100) si se redistribuyen derivados.
- El número de descargas (700) y de likes (0) indica una adopción todavía muy limitada; no hay validación independiente fuera del benchmark del propio autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pakutoma/jasmine-yomi-0.8b
- Versión GGUF: https://huggingface.co/pakutoma/jasmine-yomi-0.8b-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Dataset de entrenamiento (lecturas): https://huggingface.co/datasets/pakutoma/reazonspeech-v2-reading
- Dataset CC-100: https://huggingface.co/datasets/statmt/cc100
- Benchmark JKYB-Parakeet: https://huggingface.co/datasets/Parakeet-Inc/joyo-kanji-yomi-benchmark-parakeet
- Familia jasmine-yomi 2b: https://huggingface.co/pakutoma/jasmine-yomi-2b
- Familia jasmine-yomi 4b: https://huggingface.co/pakutoma/jasmine-yomi-4b
- Modelo docente DeepSeek-V4-Flash-0731: https://huggingface.co/deepseek-ai/DeepSeek-V4-Flash-0731
- Modelo docente Qwen3.8-27B: https://huggingface.co/Qwen/Qwen3.8-27B
- Modelo docente Gemma 4 31B: https://huggingface.co/google/gemma-4-31B-it
- Perfil del autor: https://huggingface.co/pakutoma
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
