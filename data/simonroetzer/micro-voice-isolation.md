# simonroetzer/micro-voice-isolation

## Resumen

Micro voice isolation es un modelo de procesamiento de audio (audio-to-audio) publicado por simonroetzer que aísla la voz más cercana a un micrófono de auriculares y atenúa el resto de interlocutores antes de la transcripción. Está diseñado para ejecutarse localmente en CPU mediante un runtime nativo escrito en ensamblador, con una latencia por defecto de 48 ms, lo que lo hace apto para filtrado en tiempo real en flujos de captura específicos. El objetivo es reducir el error de reconocimiento automático del habla en llamadas con varios oradores y micrófonos próximos, sin depender de infraestructura en la nube.

El modelo se publica en nueve variantes organizadas en tres tamaños (Micro-32, Micro-64 y Micro-128) y tres formatos (original, INT4 directo e INT4 ajustado), con archivos NFW listos para inferencia y su versión compacta MLB (por ejemplo, el paquete compacto de Micro-128 ocupa 137,5 kB y se expande a 439,4 kB). La arquitectura interna, el número de parámetros y los datos de entrenamiento no se detallan en la información proporcionada. La licencia es Apache 2.0.

Su relevancia actual radica en una propuesta de eficiencia extrema: cubre un caso específico de mejora de voz con un tamaño de repositorio de 0,0 GB y ejecución en CPU con AVX2 y FMA, de modo que permite experimentar con aislamiento de voz dentro de pipelines de transcripción locales sin GPU dedicada.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de audio-to-audio; variantes Micro-32, Micro-64 y Micro-128) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (procesamiento en tramas; retardo por defecto de 48 ms) |
| Tipos de cuantización | original, INT4 directo e INT4 ajustado |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | NFW (inferencia directa) y MLB (paquete compacto expandible a NFW) |

## Arquitectura y entrenamiento

La información proporcionada no describe la arquitectura interna del modelo (no se indica si es una red convolucional, recurrente o de otro tipo), ni su número de parámetros, ni la composición del conjunto de entrenamiento. El repositorio publica dos checkpoints de entrenamiento correspondientes a los modelos originales Micro-64 y Micro-128, y ofrece variantes cuantizadas a INT4 (directa y ajustada) además de los modelos originales en precisión completa.

La inferencia se realiza con un runtime nativo en ensamblador que lee y escribe PCM mono de 16 bits en little-endian y soporta macOS, Linux y Windows; en CPUs Intel y AMD exige las extensiones AVX2 y FMA. El repositorio incluye un script de desempaquetado (`scripts/unpack-int4.py`, Python 3.9 o superior) para convertir los archivos MLB en NFW antes de la inferencia. No se detalla en la información disponible si se aplicó RLHF, DPO u otras técnicas de ajuste, ni el número total de tokens o horas de audio empleados.

## Capacidades

- Aislamiento de voz: mantiene la voz más cercana al micrófono y atenúa otros oradores antes de la transcripción.
- Mejora de voz (speech enhancement) para audio mono de 16 kHz y PCM de 16 bits little-endian.
- Ejecución local en CPU con retardo por defecto de 48 ms, orientada a filtrado en tiempo real.
- Integración con FFmpeg para filtrar archivos o flujos de audio desde línea de comandos.
- Variantes escalables según recursos disponibles: Micro-128 INT4 por defecto y Micro-32 para entornos más restrictivos o micrófonos muy próximos.
- Salida audio-to-audio que puede alimentar un reconocedor de voz posterior.
- No consta soporte de tool calling, agentes, razonamiento multietapa, visión, audio de entrada distinto de voz ni capacidades multilingües declaradas.

## Casos de uso

- Filtrado previo a transcripción de llamadas: el modelo recibe el audio mono de la llamada y discrimina la voz del interlocutor más cercano al micrófono de auriculares, de forma que el ASR reduce errores causados por otros oradores; en las pruebas del autor con Parakeet TDT 0.6B v2 sobre 521 clips de AMI y NOTSOFAR-1 el error de palabra fue del 8,96 % con Micro-128 INT4 directo frente al 9,10 % del original.
- Procesamiento de archivos de reuniones con FFmpeg: el flujo encadenado `ffmpeg | micro | ffmpeg` descrito por el autor permite limpiar grabaciones WAV existentes de 16 kHz mono antes de almacenarlas o transcribirlas, sin recompilar ni portar el modelo.
- Ejecución local en estaciones sin GPU: al funcionar sobre CPU con AVX2/FMA y tener un retardo de 48 ms, puede ir integrado en herramientas de transcripción en el puesto de trabajo del usuario que no disponen de acelerador dedicado.
- Integración en pipelines de transcripción de contact centers: un paso de aislamiento de voz antes del ASR reduce las confusiones de palabras entre interlocutores en llamadas con varios participantes, aunque el autor recomienda validarlo con los micrófonos y el reconocedor propios.
- Pruebas de percepción de mejora de voz en conjuntos de audio: las variantes original, INT4 directo e INT4 ajustado permiten comparar calidad y tamaño de almacenamiento en un banco de evaluación de 31.024 palabras de referencia.
- Despliegue en herramientas de escritorio ligeras: empaquetar el ejecutable y un modelo MLB/NFW (por ejemplo, Micro-128 compacto de 137,5 kB) dentro de una aplicación local para aislar voz antes de enviar audio a un servicio o herramienta de dictado.

## Benchmarks y rendimiento

La model card solo publica una medición de error de palabra con Parakeet TDT 0.6B v2 sobre 521 clips de AMI y NOTSOFAR-1 (31.024 palabras de referencia):

| Variante | Error de palabra | Errores sobre 31.024 palabras |
|---|---|---|
| Micro-128 INT4 directo | 8,96 % | 2.781 |
| Micro-128 original | 9,10 % | 2.824 |

El propio autor señala que la diferencia entre ambos valores «puede ser variación de muestreo». No se publican resultados de MMLU, HumanEval ni de otros benchmarks estándar, ya que se trata de un modelo de audio-to-audio.

## Requisitos de hardware

- VRAM: no aplica, la inferencia se ejecuta en CPU con un runtime nativo.
- CPU: Intel y AMD con AVX2 y FMA obligatorias para el runtime nativo.
- Sistemas operativos soportados: macOS, Linux y Windows.
- No consta ejecución en GPU ni despliegue mediante vLLM, llama.cpp, Ollama o TGI; la vía prevista es el ejecutable del runtime más un archivo NFW (o MLB expandido con Python 3.9+).
- Latencia: retardo por defecto de 48 ms según el autor; no se proporcionan más cifras de latencia ni de throughput.
- Almacenamiento: el paquete compacto de Micro-128 ocupa 137,5 kB y se expande a 439,4 kB; el resto de tamaños no tienen cifra explícita en la información disponible.
- La cuantización INT4 directa reduce tamaño y mantiene el error de palabra en 8,96 % frente a 9,10 % del original en la prueba del autor.

## Comparativa con modelos similares

No se proporcionan en la información disponible datos de modelos comparables (por ejemplo, otros aisladores de voz o mejoradores de voz) con parámetros, contexto y rendimiento que permitan una tabla rigurosa.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Micro voice isolation (simonroetzer) | no disponible | no disponible | EER 8,96 % con Parakeet TDT 0.6B v2 en 521 clips (variante INT4 directa) | apache-2.0 | Hugging Face y GitHub |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Puede suprimir un interlocutor callado o distante y perder palabras, según advierte el propio autor.
- No repara voz dañada; su función es atenuar otros oradores, no restaurar audio corrupto.
- El autor recomienda evaluarlo con los micrófonos y el reconocedor propios antes de usarlo para transcripción en vivo.
- No se informan sesgos conocidos, cobertura de idiomas ni límites de contexto más allá del retardo de 48 ms.
- Requiere AVX2 y FMA en CPU Intel/AMD; no funcionará en procesadores sin esas extensiones.
- La documentación no describe la arquitectura, los parámetros ni el dataset de entrenamiento, lo que dificulta auditar su comportamiento fuera de las pruebas publicadas.
- La licencia Apache 2.0 permite uso comercial, pero no hay indicaciones del autor sobre condiciones adicionales ni sobre el origen de los datos de entrenamiento más allá del archivo NOTICE.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/simonroetzer/micro-voice-isolation
- Repositorio GitHub: https://github.com/MrFruitDude/micro-voice-isolation
- Ejecutable (release asm-v0.2.0): https://github.com/MrFruitDude/micro-voice-isolation/releases/tag/asm-v0.2.0
- Detalles del benchmark INT4: https://github.com/MrFruitDude/micro-voice-isolation/blob/asm-v0.2.0/benchmark/INT4.md
- Método y entrenamiento: https://github.com/MrFruitDude/micro-voice-isolation/blob/asm-v0.2.0/METHOD.md
- Código fuente y runtime: https://github.com/MrFruitDude/micro-voice-isolation/tree/asm-v0.2.0
- Créditos de datos: NOTICE en el repositorio
