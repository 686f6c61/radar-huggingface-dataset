# Sxlo777/Yuzu-TTS-Nano

## Resumen

Yuzu-TTS Nano es un modelo de síntesis de voz (text-to-speech) en inglés, de un único hablante, desarrollado por el usuario Sxlo777. Se presenta como una versión cuantizada y comprimida de Yuzu-TTS-Mini, entrenado originalmente sobre grabaciones reales de un lector del corpus Hi-Fi TTS. Su rasgo diferencial es el tamaño extremo: la red de voz contiene 1.971.629 parámetros y el paquete completo de aplicación Python cabe en 979.758 bytes, por debajo de 1 MB.

El modelo sintetiza audio mono a 24 kHz ejecutándose en un solo hilo de CPU, sin GPU ni conexión a red. Según el autor, alcanza una mediana de 65,73× tiempo real en un hilo de Ryzen 7 5700X, lo que lo sitúa en el terreno de la síntesis local de baja latencia en hardware muy modesto. La compresión se logró cuantizando los pesos de Mini, ajustando escalas y tensores pequeños frente a las respuestas internas de Mini durante 360 pasos, y podando 22.560 parámetros no utilizados.

Es relevante ahora porque muestra hasta dónde se puede llevar la compresión de un modelo TTS sin un profesor TTS: todo el entrenamiento se hizo con grabaciones reales, y la etapa de compresión no usó nuevas grabaciones de voz. La licencia Apache 2.0 facilita su integración en proyectos comerciales y de código abierto.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red neuronal de síntesis de voz (lector y generador de forma de onda) implementada en PyTorch; tipo exacto no disponible |
| Parámetros totales | 1.971.629 en la red de voz (incluye lector y generador de forma de onda); el modelo de pronunciación es un componente separado de 133.964 bytes |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible; la entrada está limitada a 500 caracteres por llamada |
| Tipos de cuantización | Pesos en enteros de precisión mixta con escalas y codificación entrópica; al cargar se convierten a coma flotante en CPU |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Binario propio (yuzu-nano.bin, 820.550 bytes) con cargador PyTorch personalizado; no safetensors ni GGUF |

## Arquitectura y entrenamiento

La model card describe una red de voz de 1.971.629 parámetros que integra el lector de texto y el generador de forma de onda, junto a un modelo independiente de conversión de grafema a fonema (spelling-to-phoneme) con excepciones, de 133.964 bytes. El formato de almacenamiento emplea enteros de precisión mixta, escalas y codificación entrópica, y el modelo se ejecuta en PyTorch sobre CPU tras convertir los pesos a coma flotante. No se detalla si el generador es un vocoder neuronal, un decoder de tipo diffusion o autoregresivo, ni si emplea arquitecturas híbridas o mecanismos de atención específicos.

El entrenamiento parte de Yuzu-TTS-Mini, entrenado desde cero en una RTX 2070 de 8 GB con 8 horas y 58 minutos de grabaciones de un solo lector (reader 92 de Hi-Fi TTS), sin profesor TTS. La etapa de compresión de Nano recogió estadísticas de capa con 80 prompts de texto, cuantizó los pesos de Mini y ajustó escalas y tensores pequeños frente a las respuestas internas de Mini durante 360 pasos sobre 318 textos, sin nuevas grabaciones de voz. Además se podaron 22.560 parámetros no utilizados, reduciendo el checkpoint de voz un 90,00 % respecto a Mini. El modelo de pronunciación se entrenó por separado a partir del diccionario de Mini. El tiempo registrado de entrenamiento de las tres ejecuciones originales ronda las 4 horas y 21 minutos, excluyendo preparación de datos y compresión posterior.

## Capacidades

- Síntesis de voz en inglés con una única voz fija de estilo audiolibro.
- Generación de audio mono a 24 kHz, limitada a entradas de hasta 500 caracteres por llamada.
- Ejecución completamente offline en CPU de un solo hilo, sin GPU ni red.
- Salida en WAV PCM16 mono mediante la interfaz de línea de comandos y devolución de una forma de onda NumPy en coma flotante mediante la API Python.
- Reproductor de escritorio incluido en el archivo .pyz (requiere Tk; reproducción directa en Windows).
- Conversión de texto a fonemas mediante el modelo de pronunciación integrado.
- No dispone de tool calling, function calling, capacidades de agente ni razonamiento multi-paso.
- No soporta visión, audio de entrada ni clonación de voz; no acepta grabaciones de hablante.

## Casos de uso

- Lectura de avisos y notificaciones locales en aplicaciones de escritorio: el modelo sintetiza frases cortas en CPU sin GPU, lo que permite integrarlo en sistemas de notificación de bajo consumo sin depender de servicios en la nube.
- Accesibilidad para lectores de pantalla en dispositivos antiguos o embebidos: con menos de 1 MB de paquete y 65,73× tiempo real en un hilo de CPU, es viable en Raspberry Pi o portátiles sin aceleración.
- Narración de prototipos y demos de audio: genera clips WAV PCM16 de forma reproducible para pruebas de interfaz o documentación sin coste de API.
- Automatización de lectura de resúmenes o alertas en pipelines de datos: la API Python devuelve la forma de onda como array NumPy, facilitando la integración en scripts de procesamiento de audio.
- 生成 de audio para aplicaciones de aprendizaje de inglés: la voz única y consistente sirve para práctica de listening en herramientas didácticas, siempre que se revisen nombres y cifras.
- Kioscos y sistemas de megafonía en entornos sin conectividad: la ejecución offline y el origen Apache 2.0 permiten desplegarlo en instalaciones sin acceso a red.
- Pruebas de regresión de pipelines TTS: los 102 pares de renders comparados antes y después de la poda, con coincidencia byte a byte en máquina local, permiten usarlo como referencia determinista en validaciones de build.

## Benchmarks y rendimiento

| Métrica | Valor | Condiciones |
|---|---|---|
| UTMOS22 Strong | 3,890 (media) | 20 frases reservadas para evaluación tras selección |
| WER (Whisper tiny.en) | 2,02 % (4 ediciones en 198 palabras), todas por formato de moneda y variante ortográfica | Mismo conjunto de 20 frases |
| Velocidad de síntesis | Mediana de 65,73× tiempo real | Un hilo de Ryzen 7 5700X, cinco pasadas en caliente; excluye arranque, escritura de archivo y reproducción |
| Consistencia tras poda | Coincidencia byte a byte en muestras y WAV | 102 pares de renders, 100 prompts distintos, en la máquina del autor |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. El conjunto de evaluación es pequeño y los resultados dependen del evaluador.

## Requisitos de hardware

- VRAM: no requiere GPU; la inferencia se ejecuta en CPU con PyTorch y NumPy.
- GPU recomendadas: no aplica; el autor entrenó el modelo base en una RTX 2070 de 8 GB, pero la inferencia de Nano es solo CPU.
- Cabe en cualquier GPU de consumo, pero no es necesario usarla; el despliegue previsto es CPU de un solo hilo.
- Despliegue: Python 3.12 con torch>=2.6 y numpy>=1.26; paquete Yuzu-Nano.pyz autocontenido; interfaz de línea de comandos y reproductor de escritorio con Tk. No hay integración documentada con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: mediana de 65,73× tiempo real en un hilo de Ryzen 7 5700X sobre cinco pasadas en caliente, sin contar arranque, escritura ni reproducción. El build previo a la poda midió 64,27× en la prueba emparejada.
- Almacenamiento: archivo .pyz de 979.758 bytes; pesos de 820.550 bytes; datos de pronunciación de 133.964 bytes.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Licencia | Ejecución | Disponibilidad |
|---|---|---|---|---|---|
| Yuzu-TTS Nano | 1.971.629 (red de voz) | Hasta 500 caracteres por llamada | Apache 2.0 | CPU, 24 kHz mono | Hugging Face y GitHub |
| Yuzu-TTS Mini (modelo base) | No disponible (checkpoint de voz ~90 % mayor) | No disponible | No disponible | No disponible | Hugging Face y GitHub |
| Alternativas TTS locales de tamaño similar | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de otros modelos TTS comparables en la información proporcionada para establecer comparaciones cuantitativas de calidad o velocidad.

## Limitaciones y advertencias

- Diseñado para síntesis de voz corta y local en inglés; no es adecuado para textos largos en una sola llamada (límite de 500 caracteres).
- Una sola voz fija de estilo audiolibro; no permite clonación ni selección de hablante.
- Nombres propios, palabras dependientes del contexto y acentos pueden pronunciarse de forma incorrecta; el modelo puede sonar teatral.
- Los números, símbolos y abreviaturas deben escribirse desarrollados para evitar errores; las cuatro ediciones detectadas por Whisper tiny.en se debieron a formato de moneda y variante ortográfica.
- El conjunto de evaluación tiene solo 20 frases reservadas y los resultados dependen del evaluador; la cifra UTMOS22 Strong de 3,890 debe interpretarse con cautela.
- No hay evidencia de sesgos sistemáticos documentada por el autor, pero una única voz de un único lector de audiolibro implica un sesgo de estilo y registro limitado.
- Riesgo de alucinación de pronunciación en entradas fuera de distribución; el autor recomienda revisar la salida.
- Licencia Apache 2.0: uso comercial permitido con las obligaciones habituales de atribución y aviso.
- El tamaño del archivo .pyz excluye el runtime (PyTorch y NumPy se instalan por separado); la reproducción directa desde el reproductor de escritorio requiere Windows.
- El cargador de pesos es propio y requiere los archivos de código y pronunciación correspondientes; no existe conversión documentada a GGUF ni a formatos estándar.
- El rendimiento medido corresponde a un Ryzen 7 5700X; en CPUs más lentas el factor de tiempo real será inferior.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sxlo777/Yuzu-TTS-Nano
- Modelo base: https://huggingface.co/Sxlo777/Yuzu-TTS-Mini
- Aplicación Python (979.758 bytes): https://huggingface.co/Sxlo777/Yuzu-TTS-Nano/resolve/main/Yuzu-Nano.pyz?download=true
- Código fuente: https://github.com/skins-777/Yuzu-TTS-Nano
- Nota técnica (PDF): https://huggingface.co/Sxlo777/Yuzu-TTS-Nano/resolve/main/research/Yuzu-TTS-Nano.pdf
- Demo de audio: https://huggingface.co/Sxlo777/Yuzu-TTS-Nano/resolve/main/samples/demo.wav
- Vídeo de demostración: https://github.com/skins-777/Yuzu-TTS-Nano/releases/download/v1.0.0/Yuzu-TTS-Nano.mp4
- Script de recreación de la narración: https://huggingface.co/Sxlo777/Yuzu-TTS-Nano/blob/main/research/demo.py
- Receta de entrenamiento original: https://github.com/skins-777/Yuzu-TTS-Mini/blob/main/TRAINING.md
- Tiempos por etapa: https://huggingface.co/Sxlo777/Yuzu-TTS-Nano/resolve/main/research/mini-timing.json
- Documentación de la API Python: https://huggingface.co/Sxlo777/Yuzu-TTS-Nano/blob/main/extracted/README.md
- Pesos: https://huggingface.co/Sxlo777/Yuzu-TTS-Nano/resolve/main/extracted/yuzu-nano.bin?download=true
- Metodología de compresión: https://huggingface.co/Sxlo777/Yuzu-TTS-Nano/blob/main/research/Compression.md
- Comparación de 108 pares de frases: https://huggingface.co/Sxlo777/Yuzu-TTS-Nano/resolve/main/research/comparison.csv
- Sumas SHA256: https://huggingface.co/Sxlo777/Yuzu-TTS-Nano/blob/main/SHA256SUMS
- Corpus Hi-Fi TTS: https://www.openslr.org/109/
