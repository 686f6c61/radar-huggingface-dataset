# Zenbu/embeddinggemma-2-audio-lid-probe

## Resumen

EmbeddingGemma 2 audio-lid-probe es una sonda lineal de clasificación de idioma hablado desarrollada por Zenbu sobre la torre de audio del modelo multimodal `google/embeddinggemma-2`. No es un modelo generativo ni un transformer completo: es un clasificador lineal de 61.460 parámetros en float32 (unos 230 KB) que se aplica sobre las características pooled de la torre de audio congelada del modelo base. Resuelve un problema concreto: EmbeddingGemma 2 alinea voz y texto en un espacio semántico de 768 dimensiones, pero la similitud entre esos vectores no revela qué idioma se ha hablado; esta sonda recupera esa señal antes de que la pase por el backbone de lenguaje de 24 capas.

La sonda clasifica 20 clases: 17 idiomas hablados (en, pt, es, fr, de, it, nl, pl, ru, uk, tr, ar, hi, zh, ja, ko, vi), más `other_speech` (bolsa abierta para idiomas fuera de la lista), `music` y `non_speech`. Está pensada para ejecutarse sola sobre `audio_tower` (evitando cargar el backbone de 24 capas) o para capturar las posteriores de ventana a mitad de pasada mientras se generan embeddings multimodales. Es relevante ahora porque añade identificación de idioma a un pipeline de recuperación multimodal con un coste computacional prácticamente nulo y sin depender de un modelo de LID separado.

El modelo se distribuye con licencia CC-BY-4.0, en formato safetensors, con implementaciones de referencia para PyTorch y Apple MLX. El repo es de diciembre de 2026, tiene 35 descargas y 1 like, y el pipeline declarado es `audio-classification`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sonda lineal (una matmul) sobre características pooled de `audio_tower` de EmbeddingGemma 2 |
| Parametros totales | 61.460 float32 (230 KB); pesos `W_eff` (20, 3072) y `b_eff` (20,) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventana de hasta 150 frames de torre (6,0 s a 25 Hz); clips largos con ventanas solapadas de 5,0 s y hop de 2,5 s; helper para grabaciones > 30 s con chunks <= 30 s |
| Tipos de cuantizacion | No disponible (pesos float32; el modelo base se ofrece en 8-bit MLX) |
| Idiomas soportados | 17 idiomas hablados: en, pt, es, fr, de, it, nl, pl, ru, uk, tr, ar, hi, zh, ja, ko, vi; más `other_speech`, `music` y `non_speech` |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors (float32); implementaciones PyTorch y MLX |

## Arquitectura y entrenamiento

La sonda es un clasificador lineal que opera sobre un vector de 3072 dimensiones construido concatenando la media y la desviación estándar (con `ddof=0` y `1e-6` antes de la raíz) de los frames válidos de `audio_tower` en 25 Hz, de forma `(T, 1536)`. Los pesos `W_eff` y `b_eff` ya incorporan el `StandardScaler` de entrenamiento y la temperatura calibrada (`T = 0.95763`), de modo que la inferencia es una única multiplicación de matrices. El modelo base es `google/embeddinggemma-2`, cuya torre de audio se mantiene congelada; no se entrena ni se modifica el backbone de lenguaje de 24 capas.

El entrenamiento se realizó sobre los datasets `google/fleurs`, `TalTechNLP/voxlingua107_wds`, `PolyAI/minds14`, `DTU54DL/common-accent`, `facebook/voxpopuli`, `philgzl/fsd50k` y `benjamin-paine/free-music-archive-commercial-16khz-full`. La clase `other_speech` se entrenó con 49 idiomas de FLEURS y 42 de VoxLingua107, dejando húngaro, rumano y danés completamente fuera del entrenamiento y la calibración para medir generalización a idiomas no vistos. No se especifica en la información disponible el número de tokens, la composición exacta del dataset ni si hubo RLHF o DPO (no aplica a un clasificador lineal).

Una innovación destacable es la polaridad de máscaras: en PyTorch (`transformers`) `True` significa frame válido, mientras que en MLX (`mlx-vlm`) `True` significa frame de padding o inválido (hay que pasar `~input_features_mask`). Sobre entradas equivalentes, las características pooled de PyTorch FP32 en Tesla T4 y MLX 8-bit en Apple Silicon coinciden con coseno 1,000000 y 0,99999994.

## Capacidades

- Identificación de idioma hablado entre 17 idiomas concretos sobre clips de al menos 2 s.
- Detección de idiomas fuera de la lista como `other_speech` (12/12 en húngaro, rumano y danés no vistos).
- Detección de música genérica (vocal e instrumental) mediante la clase `music`.
- Detección de audio no hablado (ambiental, efectos, pitidos, ruido sintético) mediante `non_speech`.
- Abstención calibrada: `language_confident` exige un idioma nombrado por encima del umbral 0,65, `music_ratio <= speech_ratio` y al menos 2,0 s de habla.
- Ejecución autónoma sobre `audio_tower`, sin cargar el backbone de lenguaje de 24 capas.
- Captura de posteriores de ventana a mitad de pasada durante la generación de embeddings multimodales.
- Robustez a ruido, canales telefónicos de 8 kHz, Opus VoIP de 12 kbps y acentos globales del inglés.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un clasificador, no un modelo generativo.

## Casos de uso

- Enrutado de pipelines de recuperación multilingüe: antes de consultar un índice vectorial, la sonda identifica el idioma del audio y permite seleccionar el índice o el modelo de embedding adecuado, evitando mezclar espacios semánticos entre idiomas.
- Indexación de archivos de audio a escala: al procesar grandes volúmenes de grabaciones, la sonda etiqueta cada clip por idioma a coste casi nulo, ya que solo requiere `audio_tower` y una matmul de 20×3072.
- Guardia de pipelines English-only: si el sistema de recuperación solo está validado para inglés, la sonda puede rechazar o marcar clips en otros idiomas antes de que entren en el pipeline, usando `language_confident` para abstenerse cuando hay duda.
- Filtrado de contenido no hablado en datasets de voz: las clases `music` y `non_speech` permiten descartar automáticamente pistas musicales, efectos de sonido y ruido ambiental de corpus de entrenamiento o evaluación.
- Transcripción y subtitulado con selección de modelo ASR: el idioma detectado guía qué modelo de reconocimiento de voz cargar, con abstención explícita para clips demasiado cortos o ambiguos.
- Análisis de llamadas de atención al cliente: sobre audio telefónico de 8 kHz y Opus de baja tasa, la sonda identifica el idioma del interlocutor para enrutar la llamada al agente o al modelo adecuado.
- Detección de idioma en memorandos de voz y notas personales: con el helper `trim_silence_and_chunk` para grabaciones largas, se trocea el audio, se eliminan silencios de más de 1 s y se agregan las ventanas para obtener el idioma dominante.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado |
|---|---|---|
| EDACC (15 acentos de inglés) | Precision primaria | 88,3 % |
| EDACC con `language_confident = true` | Precision | 100,0 % |
| Idiomas no vistos (húngaro, rumano, danés) | Aciertos como `other_speech` | 12/12 |
| MUSDB18 accompaniment stems | Deteccion de `music` | 48/48 |
| MUSDB18 vocal mixes | Deteccion de `music` | 46/48 |
| CAiRE/ASCEND (1.315 turnos conversacionales en inglés y mandarín) | Precision de predicciones confiadas | 100,0 % (558/558) |
| PyTorch FP32 (T4) vs MLX 8-bit (Apple Silicon) | Similitud coseno de features pooled | 1,000000 / 0,99999994 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, ya que el modelo no es generativo.

## Requisitos de hardware

- VRAM para la sonda: despreciable (230 KB en float32); el coste real lo determina la torre de audio de EmbeddingGemma 2, no la sonda.
- Modo autónomo: solo requiere cargar `audio_tower`, evitando el backbone de lenguaje de 24 capas y reduciendo notablemente los requisitos frente al modelo completo.
- GPU recomendadas: cualquier GPU capaz de ejecutar `audio_tower`; la model card cita una Tesla T4 para la ruta PyTorch FP32.
- Apple Silicon: funciona con MLX y `mlx-vlm`; se ha validado contra `mlx-community/embeddinggemma-2-8bit` con coseno 0,99999994.
- Cabe en GPU de consumo: sí, ya que la sonda es un clasificador lineal y el cuello de botella es la torre de audio.
- Opciones de despliegue: script `probe_inference.py` con backends `mlx` o `pytorch`; carga directa de `model.safetensors` con `safetensors` y NumPy para una única matmul. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada; dependen del coste de extracción de características de `audio_tower`.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / ventana | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Zenbu/embeddinggemma-2-audio-lid-probe | Sonda lineal sobre audio tower | 61.460 | 6,0 s por ventana; chunks <= 30 s | 17 + other_speech + music + non_speech | CC-BY-4.0 | Hugging Face, 35 descargas |
| Whisper large-v3 (language ID) | Modelo encoder-decoder de ASR | No disponible en esta ficha | 30 s | ~99 idiomas | MIT (variante de OpenAI) | Ampliamente disponible |
| VoxLingua107 ECAPA-TDNN | Clasificador de idioma dedicado | No disponible en esta ficha | No disponible | 107 idiomas | No disponible en esta ficha | Disponible en Hugging Face |

La comparativa es orientativa: la sonda de Zenbu no compite en cobertura de idiomas con clasificadores dedicados, sino en coste computacional y en integración con el pipeline de EmbeddingGemma 2. No se dispone de datos de rendimiento comparables entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Clips de menos de 1,5 s y back-channels no son fiables: la sonda no se entrenó por debajo de 1,5 s y `language_confident` siempre devuelve falso por debajo de 2,0 s de habla.
- El cambio de código espontáneo y rápido en menos de 3 s no produce conjuntos de etiquetas exactos.
- No separa canto de acompañamiento instrumental: `has_music` indica presencia de música, no que alguien esté cantando.
- Solo cubre 17 idiomas nombrados; el resto se agrupa en `other_speech`, lo que impide identificar el idioma concreto fuera de la lista.
- La polaridad de máscaras se invierte entre PyTorch y MLX; un error silencioso aquí corrompe las features pooled.
- El pooling exige desviación estándar sesgada (`ddof=0`) y el término `1e-6`; usar `ddof=1` u omitirlo rompe clips cortos o casi constantes.
- Licencia CC-BY-4.0: permite uso comercial con atribución; conviene revisar los términos del modelo base `google/embeddinggemma-2` por separado.
- Riesgo de alucinación no aplica como tal (no genera texto), pero sí de clasificación errónea en audio ambiguo, ruidoso o de duración insuficiente.
- No se documentan sesgos por acento o idioma más allá de los resultados en EDACC; la cobertura de acentos fuera del inglés no está cuantificada en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Zenbu/embeddinggemma-2-audio-lid-probe
- Modelo base: https://huggingface.co/google/embeddinggemma-2
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
- Dataset VoxLingua107: https://huggingface.co/datasets/TalTechNLP/voxlingua107_wds
- Dataset MINDS-14: https://huggingface.co/datasets/PolyAI/minds14
- Dataset Common Accent: https://huggingface.co/datasets/DTU54DL/common-accent
- Dataset VoxPopuli: https://huggingface.co/datasets/facebook/voxpopuli
- Dataset FSD50K: https://huggingface.co/datasets/philgzl/fsd50k
- Dataset Free Music Archive: https://huggingface.co/datasets/benjamin-paine/free-music-archive-commercial-16khz-full
- Modelo MLX 8-bit del base: https://huggingface.co/mlx-community/embeddinggemma-2-8bit
