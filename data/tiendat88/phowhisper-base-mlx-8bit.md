# Tiendat88/PhoWhisper-base-mlx-8bit

## Resumen

PhoWhisper-base-mlx-8bit es una versión cuantizada a 8 bits del modelo de reconocimiento automático del habla (ASR) en vietnamita `vinai/PhoWhisper-base`, convertida por el usuario Tiendat88 para su ejecución en chips Apple Silicon mediante la librería `mlx-whisper`. El modelo original lo desarrolla VinAI Research y está basado en la arquitectura Whisper de OpenAI, en su variante de tamaño base. Resuelve el problema de transcripción de voz a texto en vietnamita con un tamaño reducido y sin necesidad de GPU dedicada, lo que facilita su despliegue local en macOS.

La relevancia de esta versión concreta radica en su reducción de tamaño: el repositorio ocupa 0,1 GB y el archivo cuantizado pesa 78 MB, frente a los 144 MB de la versión MLX en 16 bits. La cuantización afecta a las capas `Linear` y `Embedding` con `group_size=64`, manteniendo el resto de parámetros en 16 bits. El autor mide una degradación mínima de precisión respecto a la versión sin cuantizar, por lo que se posiciona como una opción práctica para transcripción embebida en portátiles y equipos de sobremesa con chip de Apple.

Se trata de una conversión comunitaria, no oficial de VinAI, y está publicada con licencia BSD 3-Clause heredada del modelo base. Su uso recomendado es la transcripción en vietnamita sin marcas de tiempo, ya que los modelos PhoWhisper pequeños tienden a omitir o repetir texto cuando se les solicita generar timestamps.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder tipo Whisper (tamaño base) |
| Parametros totales | no disponible (modelo base Whisper-base: ~74 millones de parámetros) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit MLX (capas Linear y Embedding cuantizadas con group_size=64; resto en 16-bit) |
| Idiomas soportados | vietnamita (vi) |
| Licencia | BSD 3-Clause |
| Formato de pesos | MLX (pesos cuantizados para Apple Silicon, gestionados por `mlx-whisper`); tamaño del repo 0,1 GB, archivo 78 MB |

## Arquitectura y entrenamiento

El modelo base es `vinai/PhoWhisper-base`, una adaptación al vietnamita de la arquitectura Whisper de OpenAI. Whisper emplea un encoder-decoder transformer convolucional procesando espectrogramas mel de 80 canales como entrada y generando tokens de texto como salida. Phoenix específicamente afina Whisper para el idioma vietnamita con entrenamiento en datos de reconocimiento del habla en ese idioma. El paper original (Le, Nguyen y Nguyen, ICLR 2024 Tiny Papers) describe el proceso de entrenamiento, pero la información disponible en la model card no detalla el número exacto de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

La versión MLX concretamente no es un reentrenamiento, sino una conversión de pesos trasladados al formato MLX y cuantizados a 8 bits. La cuantización se aplica exclusivamente a las capas Lineales y de Embedding con `group_size=64`, manteniendo el resto de los pesos en 16 bits. Esta intervención quirúrgica conserva la precisión de las capas más sensibles mientras reduce el tamaño del modelo casi a la mitad respecto a los 144 MB de la versión en 16 bits sin cuantizar. La librería MLX está optimizada para aprovechar la GPU unificada y los aceleradores neuronales de los chips Apple M-series.

## Capacidades

- Reconocimiento automático del habla (ASR) en vietnamita, convirtiendo audio a texto en formato continuo.
- Transcripción de archivos de audio en diversos formatos (MP3 y otros soportados por ffmpeg).
- Ejecución completamente local en Apple Silicon mediante `mlx-whisper`, sin conexión a internet ni servidores externos.
- Salida de texto transcripcional; opcionalmente puede generar marcas de tiempo, aunque el autor recomienda desactivarlas para modelos de tamaño pequeño por riesgo de omisiones o repeticiones.
- Cuantización 8-bit que mantiene una precisión muy cercana a la versión 16-bit (ver benchmarks), facilitando el despliegue en dispositivos con memoria unificada limitada.
- No dispone de soporte documentado de tool calling, razonamiento multi-paso ni capacidades multimodales adicionales más allá de la transcripción de voz.

## Casos de uso

- Transcripción de reuniones y apuntes en vietnamita en un MacBook: el modelo puede ejecutarse localmente con `mlx-whisper`, transcribiendo grabaciones de voz de reuniones sin enviar los audios a servicios en la nube, con un consumo de memoria de pico de aproximadamente 0,5 GB.
- Subtitulado y búsqueda de contenido audiovisual en vietnamita: sirve para generar textos indexables de podcasts y vídeos, aunque el autor recomienda desactivar las marcas de tiempo por defecto; si se necesitan timestamps, conviene evaluar con muestras propias.
- Aplicaciones de dictado por voz en macOS: integrado en utilidades de escritorio, transcribe entradas de voz a texto en vietnamita con baja latencia y sin ocupar VRAM dedicada al aprovechar la memoria unificada del chip.
- Investigación en ASR para vietnamita en entornos sin GPU NVIDIA: el formato MLX permite ejecutar experimentos y evaluaciones en MacBooks y Mac Studio, ampliando el acceso a investigadores con hardware Apple.
- Herramientas de accesibilidad con reconocimiento de voz offline: permite asistencia por voz en tiempo real en aplicaciones que requieren funcionamiento sin conexión por requisitos de privacidad en instalaciones.
- Pipelines de procesado de audio en servidores Mac mini / Mac Studio: se despliega como componente de reconocimiento en flujos batch sobre ficheros cuantizados 8-bit, con un tamaño de modelo de 78 MB que faculta empaquetar múltiples instancias o procesar en paralelo.

## Benchmarks y rendimiento

Los resultados disponibles corresponden al Word Error Rate (WER, en %) sobre 300 clips aleatorios de los conjuntos de test de FLEURS vi y Common Voice 17 vi. Menor es mejor.

| Modelo | Tamaño | FLEURS vi | Common Voice 17 vi | Memoria pico |
|---|---|---|---|---|
| Original PyTorch (vinai/PhoWhisper-base) | – | 18,35 | 14,83 | – |
| 16-bit MLX (sin cuantizar) | 144 MB | 17,66 | 14,70 | 0,6 GB |
| 8-bit MLX (este modelo) | 78 MB | 17,49 | 14,88 | 0,5 GB |
| 4-bit MLX (no publicado) | 42 MB | 22,65 | 23,55 | 0,5 GB |

Diferencia de WER frente a 16-bit con intervalo de confianza del 95 % (bootstrap pareado):

| Versión | FLEURS vi | Common Voice 17 vi |
|---|---|---|
| 8-bit | −0,48 a +0,07 | −0,09 a +0,55 |
| 4-bit | +1,57 a +10,02 | +2,89 a +19,66 |

Método de evaluación: decodificación greedy (`temperature=0`), `language="vi"`, `without_timestamps=True`; normalización de texto en minúsculas, sin puntuación y con colocación unificada de marcas de tono. El WER de FLEURS se ve inflado porque el modelo escribe los números en letras mientras las referencias de FLEURS usan dígitos. No se han publicado resultados de benchmarks adicionales fuera de esta información.

## Requisitos de hardware

- El modelo está pensado exclusivamente para Apple Silicon (chip Apple M-series), ya que depende de la librería MLX.
- Memoria pico estimada: 0,5 GB durante inferencia (según los datos del autor), lo que permite ejecutarlo en cualquier Mac moderno con memoria unificada de 8 GB o superior.
- GPU recomendadas: no aplica GPU discreta; se ejecuta sobre la GPU integrada/unificada de chips Apple M1, M2, M3 o M4.
- Cabe en cualquier GPU consumer de Apple (MacBook Air, MacBook Pro, Mac mini, iMac), sin necesidad de RTX 4090 ni GPU NVIDIA.
- Opciones de despliegue: `mlx-whisper` (requiere ffmpeg instalado). Alternativas no soportadas directamente: vLLM, llama.cpp, Ollama, TGI (no aplican, al ser un modelo MLX específico).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER vi (FLEURS / CV17) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PhoWhisper-base-mlx-8bit (este) | ~74 M (base) | no disponible | 17,49 / 14,88 | BSD 3-Clause | Hugging Face, MLX |
| vinai/PhoWhisper-base (original PyTorch) | ~74 M (base) | no disponible | 18,35 / 14,83 | BSD 3-Clause | Hugging Face, PyTorch |
| PhoWhisper-base MLX 16-bit | ~74 M (base) | no disponible | 17,66 / 14,70 | BSD 3-Clause | Hugging Face, MLX |
| PhoWhisper-base MLX 4-bit | ~74 M (base) | no disponible | 22,65 / 23,55 | BSD 3-Clause | No publicado |

La comparativa se limita a las variantes del mismo modelo base, ya que no hay información en la ficha sobre otros modelos comparables de ASR vietnamita (como Whisper-large-v3 o los propios PhoWhisper small/medium de VinAI). No disponible información adicional.

## Limitaciones y advertencias

- Conversión comunitaria: no es un modelo oficial de VinAI y el autor así lo declara; no hay garantías de mantenimiento ni soporte.
- Precisión dependiente del hardware: al ser MLX, solo funciona en Apple Silicon; no puede ejecutarse en Linux con GPU NVIDIA ni en entornos sin chip Apple.
- Timestamps: el autor advierte que los modelos PhoWhisper pequeños omiten o repiten texto al generar sellos temporales; la precisión cae en Common Voice de 19 % a 29 % en el modelo tiny 16-bit. Se recomienda mantener `without_timestamps=True`.
- Sesgos y datos de evaluación limitados: no se ha evaluado con audio largo, ruido ambiental, solapamiento de parlantes ni audio telefónico; los resultados de WER pueden degradarse en esas condiciones.
- WER de FLEURS inflado por normalización: el modelo escribe números como texto mientras las referencias usan dígitos; la cifra de 17,49 % no refleja errores reales de reconocimiento en la misma medida que Common Voice.
- Licencia BSD 3-Clause: permite uso comercial, modificación y redistribución, pero requiere incluir el aviso de copyright (VinAI 2024) y la cláusula de exención, y prohíbe usar el nombre de VinAI para respaldar productos derivados.
- Alucinaciones: como todo modelo generativo de transcripción, puede producir palabras o frases no presentes en el audio, especialmente en segmentos silenciosos o con ruido. No hay medición específica de tasa de alucinación en la información disponible.
- Repositorio con 0 descargas y 0 likes a la fecha de la ficha: baja validación comunitaria; conviene evaluar el modelo con audios propios antes de usarlo en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tiendat88/PhoWhisper-base-mlx-8bit
- Modelo base: https://huggingface.co/vinai/PhoWhisper-base
- Librería mlx-whisper: https://pypi.org/project/mlx-whisper/
- Artículo original PhoWhisper (ICLR 2024 Tiny Papers, Le, Nguyen y Nguyen): no disponible el enlace directo en la información proporcionada.
