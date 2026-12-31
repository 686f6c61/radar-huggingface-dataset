# Tiendat88/PhoWhisper-large-mlx-4bit

## Resumen

PhoWhisper-large-mlx-4bit es una cuantizacion a 4 bits en formato MLX del modelo vinai/PhoWhisper-large, un sistema de reconocimiento automatico del habla (ASR) especializado en vietnamita. La conversion la ha realizado el usuario Tiendat88 de forma comunitaria, sin vinculacion con VinAI, el desarrollador original del modelo base. El objetivo es ejecutar un ASR de calidad sobre chips de Apple (Apple silicon) mediante la libreria mlx-whisper, reduciendo el peso del modelo a 0,88 GB (frente a los 3,08 GB de la version sin cuantizar en 16 bits).

El modelo resuelve la transcripcion de audio en vietnamita en entornos locales con memoria limitada, lo que lo hace relevante para desarrolladores que trabajan en macOS y necesitan inferencia de ASR sin depender de la nube. La cuantizacion afecta solo a las capas Linear y Embedding (group_size=64), mientras que el resto de capas permanece en 16 bits. Segun las mediciones del autor, el coste en calidad es moderado: el WER en FLEURS vi pasa de 9,06 a 9,58 y en Common Voice 17 vi de 8,27 a 9,26, con una memoria pico de 1,8 GB y una velocidad medida de 14,1x tiempo real en un M3 Max.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (transformer encoder-decoder) |
| Parametros totales | no disponible (modelo base Whisper-large; cifra exacta no indicada en la informacion) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit MLX (capas Linear y Embedding, group_size=64; resto en 16-bit) |
| Idiomas soportados | vietnamita (vi) |
| Licencia | BSD 3-Clause (Copyright 2024 VinAI) |
| Formato de pesos | MLX (libreria mlx-whisper); tamano del repo 0,9 GB |

## Arquitectura y entrenamiento

El modelo es una adaptacion comunitaria de vinai/PhoWhisper-large, que a su vez es un ajuste de la arquitectura Whisper (encoder-decoder transformer) para reconocimiento automatico del habla en vietnamita. La cuantizacion a 4 bits se aplica exclusivamente sobre las capas Linear y Embedding con group_size=64, manteniendo el resto de parametros en 16 bits para preservar precision en partes sensibles del modelo.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base dentro de la informacion proporcionada. El paper original de PhoWhisper fue publicado en el ICLR 2024 Tiny Papers track. La model card documenta una evaluacion en 300 clips aleatorios por conjunto de test (FLEURS vi y Common Voice 17 vi) con decodificacion greedy (temperature=0), idioma fijado a "vi", sin puntuacion, en minusculas y con normalizacion de marcas de tono.

## Capacidades

- Reconocimiento automatico del habla en vietnamita a partir de archivos de audio (mp3 y formatos compatibles con ffmpeg).
- Transcripcion de audio de forma local en Apple silicon mediante mlx-whisper.
- Decodificacion greedy con language="vi" para transcripciones deterministas.
- Ejecucion con baja huella de memoria (1,8 GB pico en la medicion del autor).
- Velocidad elevada en Apple silicon: 14,1x tiempo real medido en M3 Max 64 GB.
- No dispone de soporte de tool calling, agentes, vision, audio bidireccional ni modo de razonamiento; el pipeline declarado es unicamente automatic-speech-recognition.

## Casos de uso

- Transcripcion de reuniones y entrevistas en vietnamita en equipos con Mac: el modelo cabe en 1,8 GB de memoria pico, por lo que puede ejecutarse en portatiles Apple sin GPU dedicada y transcribir audio a mas de 10 veces tiempo real en chips M3 Max.
- Generacion de subtitulos para contenido audiovisual vietnamita: el modelo permite procesar archivos de audio locales con mlx-whisper y producir texto transcrito sin enviar el audio a servicios externos, lo que reduce costes y preserva la privacidad.
- Prototipado rapido de aplicaciones de voz en macOS: al instalarse con `pip install mlx-whisper` y cargarse directamente desde el repositorio de Hugging Face, permite validar pipelines de ASR en minutos demos en un Mac.
- Transcripcion offline en entornos con conectividad limitada: al residir el modelo completo en 0,88 GB, puede incluirse en aplicaciones de escritorio que necesiten funcionar sin acceso a internet.
- Analisis de llamadas o notas de voz archiva en vietnamita: util para procesar grabaciones pregrabadas en lotes donde priman la portabilidad y la baja huella de memoria frente a la maxima precision.
- Investigation y evaluacion de cuantizacion: el repositorio incluye mediciones comparativas 16-bit, 8-bit y 4-bit con intervalos de confianza bootstrap, lo que permite estudiar el impacto de la cuantizacion en ASR sobre chips Apple.

## Benchmarks y rendimiento

WER (%) — cuanto menor, mejor. 300 clips aleatorios por conjunto de test.

| Version | Tamano | FLEURS vi | Common Voice 17 vi | Memoria pico | Velocidad* |
|---|---|---|---|---|---|
| 16-bit (MLX sin cuantizar) | 3,08 GB | 9,06 | 8,27 | 3,9 GB | 11,0x |
| 8-bit (MLX) | 1,64 GB | 9,24 | 8,18 | 2,5 GB | 12,5x |
| 4-bit (MLX) | 0,88 GB | 9,58 | 9,26 | 1,8 GB | 14,1x |

*Veces mas rapido que tiempo real, medido en 40 clips FLEURS sobre M3 Max 64 GB con otras aplicaciones abiertas.

Diferencia de WER frente a 16-bit (intervalo de confianza del 95% con bootstrap emparejado):

| Version | FLEURS vi | Common Voice 17 vi |
|---|---|---|
| 8-bit | -0,03 … +0,52 | -0,23 … 0,00 |
| 4-bit | -0,14 … +1,17 | +0,27 … +1,79 |

Metodo de evaluacion: decodificacion greedy (temperature=0), language="vi", minusculas, sin puntuacion y con normalizacion unificada de marcas de tono. El autor advierte que el modelo escribe numeros con letras mientras que las referencias de FLEURS usan digitos, lo que infla el WER de FLEURS respecto al error real de escucha.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 1,8 GB de memoria pico para la inferencia segun la medicion del autor.
- Hardware objetivo: chips de Apple (Apple silicon). Las mediciones se realizaron sobre un M3 Max de 64 GB.
- GPU CUDA: no disponible; esta cuantizacion esta empaquetada para MLX, no para CUDA ni para llama.cpp.
- Cabida en hardware de consumo: disenado para Mac con Apple silicon; su huella de 1,8 GB permite ejecutarlo en una amplia gama de Macs.
- Opciones de despliegue: mlx-whisper (requiere ffmpeg). No se mencionan vLLM, llama.cpp, Ollama ni TGI como opciones compatibles.
- Latencia y throughput: 14,1x tiempo real en la version 4-bit (frente a 11,0x de la 16-bit), medido en 40 clips FLEURS en M3 Max 64 GB con otras aplicaciones en ejecucion.

## Comparativa con modelos similares

| Modelo | Cuantizacion | Tamano | FLEURS vi (WER) | Common Voice 17 vi (WER) | Memoria pico | Velocidad |
|---|---|---|---|---|---|---|
| Tiendat88/PhoWhisper-large-mlx-4bit | 4-bit MLX | 0,88 GB | 9,58 | 9,26 | 1,8 GB | 14,1x |
| Tiendat88/PhoWhisper-large-mlx-8bit | 8-bit MLX | 1,64 GB | 9,24 | 8,18 | 2,5 GB | 12,5x |
| PhoWhisper-large (MLX 16-bit) | 16-bit | 3,08 GB | 9,06 | 8,27 | 3,9 GB | 11,0x |

La version 4-bit sacrifica una fraccion minima de precision (diferencia de WER de entre -0,14 y +1,17 en FLEURS, y entre +0,27 y +1,79 en Common Voice 17) a cambio de reducir el peso a casi un tercio del 16-bit y casi la mitad del 8-bit, ademas de ganar velocidad y reducir la memoria pico.

## Limitaciones y advertencias

- Es una conversion comunitaria de Tiendat88, no oficial de VinAI; el autor advierte explicitamente de que no existe vinculacion con VinAI.
- El modelo presenta mas errores que la version 16-bit, con un incremento de WER en Common Voice 17 vi entre +0,27 y +1,79 puntos porcentuales (IC 95%).
- Los nombres propios y las palabras extranjeras se transcriben foneticamente con frecuencia, lo que produce errores.
- No ha sido evaluado con audio ruidoso, con personas hablando simultaneamente ni con calidad de llamada telefonica.
- Solo soporta vietnamita; no esta destinado a otros idiomas.
- El modelo escribe numeros con palabras, lo que complica la comparacion con referencias que usan digitos.
- La model card recomienda usar `condition_on_previous_text=False`: en una prueba con un archivo de 2 minutos 39 segundos, el valor por defecto produjo resultados notablemente peores en algunas ocasiones.
- La licencia BSD 3-Clause permite uso comercial con atribucion; se pide citar el paper de PhoWhisper (ICLR 2024 Tiny Papers track).
- En produccion debe tenerse en cuenta que esta cuantizacion requiere MLX y Apple silicon; no es desplegable directamente en infraestructura CUDA sin una conversion distinta.

## Enlaces

- Hugging Face (repo del modelo): https://huggingface.co/Tiendat88/PhoWhisper-large-mlx-4bit
- Modelo base original: https://huggingface.co/vinai/PhoWhisper-large
- Version 8-bit: https://huggingface.co/Tiendat88/PhoWhisper-large-mlx-8bit
- Libreria mlx-whisper: https://pypi.org/project/mlx-whisper/
- Paper PhoWhisper (ICLR 2024 Tiny Papers track): citado en la model card; enlace directo no disponible en la informacion proporcionada.
