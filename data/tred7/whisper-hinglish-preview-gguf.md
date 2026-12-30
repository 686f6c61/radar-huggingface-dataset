# tred7/whisper-hinglish-preview-gguf

## Resumen

Whisper Hinglish preview GGUF es una cuantización en formato GGUF del modelo de reconocimiento automático de voz Trelis/whisper-hinglish-preview, un fine-tuning de Whisper large-v3 especializado en habla que mezcla hindi e inglés (hinglish o code-switching). Lo publica el usuario tred7 y está empaquetado para el motor transcribe.cpp, de modo que puede ejecutarse sin Python y en un único archivo de 1,1 GB frente a los 6,2 GB del modelo original.

El modelo resuelve la transcripción de audio donde el hablante alterna entre hindi y inglés dentro de una misma frase, detectando automáticamente el idioma y escribiendo el hindi en devanagari y el inglés en alfabeto latino. Con 1.543.517.968 parámetros de pesos completos, es relevante porque permite desplegar ASR bilingüe en entornos con recursos limitados: la cuantización Q5_0 reduce el tamaño a aproximadamente una sexta parte sin degradación medible frente a 8 bits según el autor.

Esta copia no fue creada ni aprobada por Trelis; se trata de una conversión de pesos con ajustes de vocabulario y tokens especiales para que transcribe.cpp 0.6.0 pueda consumirla. No se entrenó nada nuevo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Whisper (transformer encoder-decoder) de OpenAI, fine-tune de large-v3 |
| Parámetros totales | 1.543.517.968 |
| Parámetros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible (ventana de audio recomendada de 18 segundos como máximo) |
| Tipos de cuantización | Q5_0 (5 bits); el autor indica que con 8 bits el número de errores fue el mismo |
| Idiomas soportados | hindi (hi) e inglés (en), incluido code-switching entre ambos |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo `whisper-hinglish-preview-Q5_0.gguf`, 1.093.344.320 bytes, SHA-256 `88fb4862b3f8a964e2abc9093163132a9d1c4f4a466bda09f395d1e230d1af6a`) |

## Arquitectura y entrenamiento

El modelo base es Whisper large-v3 de OpenAI, un transformer encoder-decoder para reconocimiento automático de voz. Sobre él, Trelis realizó un fine-tuning partiendo del modelo hindi de ARTPARK (IISc), proyecto Vaani, para cubrir el code-switching hindi-inglés. Esta publicación de tred7 no entrena nada: convierte los pesos de Trelis a GGUF, los redondea a Q5_0 y toma la configuración y el vocabulario del archivo de transcribe.cpp para Whisper large-v3.

Los ajustes técnicos son concretos: se añade el token `<|mixedcode|>` como token 51866 y se renombran dos marcas para que el motor encuentre `<|mixedcode|>` como primera marca y `<|transcribe|>` como segunda, ya que el modelo fue entrenado con `<|mixedcode|>` antes de `<|transcribe|>` mientras el motor solicita `<|transcribe|>` y luego `<|notimestamps|>`. Una palabra rusa del vocabulario pierde su significado original y se usa como prefijo de control para forzar puntuación. Sin la marca de mixedcode, el 20 % de las palabras mixtas evaluadas resultaron incorrectas.

## Capacidades

- Transcripción automática de voz con detección automática de idioma entre hindi e inglés.
- Manejo de code-switching dentro de una misma frase: hindi en devanagari e inglés en alfabeto latino.
- Procesamiento de audio de hasta 18 segundos por pasada; el motor corta a 256 tokens.
- Puntuación mejorada mediante el prefijo de control (en la prueba del autor, 57 de 60 textos en inglés terminaron con punto con prefijo frente a 53 sin él).
- Ejecución sin Python mediante transcribe.cpp, con CLI (`transcribe-cli -m ... recording.wav`).
- No dispone de tool calling, capacidades de agente, visión ni audio generativo: es exclusivamente ASR.

## Casos de uso

- Dictado personal bilingüe: integrado en una aplicación de dictado que corta el audio en pausas, transcribe correctamente inglés de EE. UU. (2,7 % de palabras erróneas) y habla mixta hindi-inglés (7,3 %), con salida en los dos alfabetos.
- Atención al cliente en India: transcripción de llamadas donde el usuario alterna hindi e inglés para alimentar sistemas de análisis de calidad o búsqueda sobre las transcripciones.
- Subtitulado de contenido audiovisual indio: generación de subtítulos para vídeos con diálogo hinglish, escribiendo cada segmento en el alfabeto correspondiente al idioma detectado.
- Reuniones y notas de voz: conversión a texto de grabaciones cortas (hasta 18 segundos por segmento) en entornos corporativos indios, ejecutándose en GPU de consumo.
- Investigación en code-switching: evaluación y reproducción de experimentos con el dataset CoSHE-500 y los leaderboards MonsoonASR de VoiceArena.
- Despliegue embebido o sin dependencias: al ser un único GGUF de 1,1 GB para transcribe.cpp, encaja en dispositivos con poca memoria y sin entorno Python, a costa de mayor latencia en CPU.

## Benchmarks y rendimiento

Tasa de palabras erróneas medida por el autor con este archivo en una aplicación de dictado que corta el audio en pausas:

| Conjunto de grabaciones | Clips | Palabras erróneas |
|---|---:|---:|
| US English (VoiceArena/Dictation_Dataset) | 151 | 2,7 % |
| Indian English (VoiceArena/MonsoonASR-Open-ASR-leaderboard-en-IN) | 200 | 4,1 % |
| Everyday Hindi with English words (VoiceArena/MonsoonASR-Open-ASR-leaderboard-hi-IN) | 753 | 5,1 % |
| Hindi and English mixed (Trelis/CoSHE-500) | 100 | 7,3 % |

En hindi y habla mixta, una palabra cuenta como correcta en cualquiera de los dos alfabetos si suena igual, por lo que estos números no son comparables con los publicados por Trelis. Con 8 bits en lugar de 5, el autor reporta el mismo número de errores.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1,4 GB en GPU para el archivo Q5_0 de 1,1 GB.
- GPU recomendadas: cualquier GPU con al menos 1,4 GB de VRAM libre; el autor no especifica modelos concretos (A100, H100, RTX 4090, etc. no disponibles).
- Cabe en GPU de consumo: sí, dado el requisito de ~1,4 GB, aunque no se detallan modelos concretos.
- En CPU de portátil: 8 segundos de habla tardaron entre 14 y 17 segundos, según el autor.
- Opciones de despliegue: transcribe.cpp 0.6.0 (probado con esa versión; whisper.cpp usa otro formato y no puede leerlo). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: solo el dato de CPU anterior; no hay cifras de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto de audio | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| tred7/whisper-hinglish-preview-gguf (esta ficha) | 1.543.517.968 | hasta 18 s por pasada (límite del motor) | hi, en (code-switching) | Apache 2.0 | GGUF Q5_0, 1,1 GB |
| Trelis/whisper-hinglish-preview (modelo base) | no disponible en la información | no disponible | hi, en | Apache 2.0 | pesos originales, 6,2 GB |
| openai/whisper-large-v3 (modelo del que parte) | no disponible en la información | no disponible | multilingüe (no detallado) | no disponible en la información | no disponible |
| ARTPARK-IISc/whisper-large-v3-vaani-hindi | no disponible en la información | no disponible | hindi | no disponible en la información | no disponible |

Los datos de los tres modelos de referencia no aparecen en la información proporcionada; solo se conocen sus enlaces y su papel en la cadena de fine-tuning.

## Limitaciones y advertencias

- Es una copia no oficial: no fue creada ni aprobada por Trelis, y si Trelis publica una versión nueva, esta copia permanece igual.
- Trelis describe su modelo como research preview; no hay garantía de calidad para producción.
- Límite de 18 segundos de audio por pasada: el motor corta a 256 tokens y el devanagari consume muchos tokens.
- Incompatible con whisper.cpp: solo funciona con el formato de transcribe.cpp (probado con 0.6.0).
- El prefijo de control es una palabra rusa sin significado en este archivo; si aparece al inicio de la transcripción hay que eliminarla manualmente.
- En CPU la latencia es alta (8 s de audio en 14-17 s).
- Las métricas de palabras erróneas no son comparables con las de Trelis porque cuentan como correcta una palabra en cualquiera de los dos alfabetos si suena igual.
- Riesgo de alucinación y sesgos: no se documentan en la información disponible; al ser un fine-tune de Whisper, hereda las limitaciones del modelo base, que no se detallan aquí.
- Licencia Apache 2.0, permisiva para uso comercial, con aviso de atribución (archivo NOTICE) que indica quién cambió qué.

## Enlaces

- Hugging Face: https://huggingface.co/tred7/whisper-hinglish-preview-gguf
- Modelo base: https://huggingface.co/Trelis/whisper-hinglish-preview
- Motor transcribe.cpp: https://github.com/handy-computer/transcribe.cpp
- Configuración de Whisper large-v3 para transcribe.cpp: https://huggingface.co/handy-computer/whisper-large-v3-gguf
- Whisper large-v3 de OpenAI: https://huggingface.co/openai/whisper-large-v3
- Modelo hindi de ARTPARK (IISc), proyecto Vaani: https://huggingface.co/ARTPARK-IISc/whisper-large-v3-vaani-hindi
- Dataset de dictado en inglés: https://huggingface.co/datasets/VoiceArena/Dictation_Dataset
- Leaderboard MonsoonASR (inglés indio): https://huggingface.co/datasets/VoiceArena/MonsoonASR-Open-ASR-leaderboard-en-IN
- Leaderboard MonsoonASR (hindi): https://huggingface.co/datasets/VoiceArena/MonsoonASR-Open-ASR-leaderboard-hi-IN
- Dataset CoSHE-500: https://huggingface.co/datasets/Trelis/CoSHE-500
- Revisión concreta de los pesos de Trelis usados: https://huggingface.co/Trelis/whisper-hinglish-preview/tree/eab1188fd2d0e91f2584229b32b3bfe1901c896c
