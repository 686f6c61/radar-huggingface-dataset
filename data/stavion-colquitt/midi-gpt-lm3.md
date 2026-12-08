# Stavion-Colquitt/MIDI-GPT-LM3

## Resumen

MIDI-GPT-LM3 es un modelo GPT de 18,2 millones de parámetros especializado en generación de música simbólica en formato MIDI. Lo desarrolla Stavion-Colquitt y parte de su modelo anterior, MIDI-GPT-LM2 (17,7M de parámetros), al que se le añade la capacidad de seguir un prefijo de control corto que especifica tempo, compás, tonalidad, familias de instrumentos y densidad de notas. Resuelve el problema de la generación musical condicionada: en lugar de producir MIDI libre, el modelo respeta una petición explícita en lenguaje de control codificado como tokens.

La arquitectura es un transformer decoder-only estilo GPT con 8 capas, 6 cabezas de atención y dimensión de modelo 384. La representación musical usa MidiTok en formato REMI con tokenización BPE sobre un vocabulario base de 8.192 tokens, ampliado hasta 8.256 para acomodar 64 tokens de control. La ventana de contexto es de 2.048 tokens, aproximadamente un minuto de música, el doble que la versión anterior.

Es relevante porque demuestra que un modelo de tamaño muy reducido, entrenado en una sola GPU de consumo (RTX 4060) durante unas 12 horas, puede aprender control condicional interpretable sobre generación musical multi-instrumento. La evaluación publicada por el autor, aunque limitada y con tasas de acierto moderadas, es inusualmente transparente para un modelo de este tamaño y ofrece una referencia concreta sobre qué cabe esperar de un LM musical de 18M de parámetros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo GPT (8 capas, 6 cabezas, d_model 384) |
| Parametros totales | 18.153.216 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens (aproximadamente 1 minuto de musica) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | no disponible (modelo de musica simbolica, no de lenguaje natural) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria pytorch) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only con 8 capas, 6 cabezas de atención y dimensión de modelo 384, entrenado con tokenización MidiTok en formato REMI más BPE. Todas las pistas de una canción se serializan en un único flujo de tokens en el que los tokens de instrumento indican quién toca. El vocabulario base tiene 8.192 tokens y se amplía a 8.256 con 64 tokens de control nuevos (ids 8192-8255): 8 bins de tempo, 6 compases, 24 tonalidades más "none", 17 familias de instrumentos, 6 bins de densidad, un token de fin de control y un token de estilo reservado. Un prefijo de control típico es un token de tempo, uno de compás, uno de tonalidad, uno por familia instrumental presente, uno de densidad y el token de fin de control.

El entrenamiento parte de los pesos de LM2 en el paso 112.000. Las filas nuevas del embedding se inicializan con la media de las antiguas y la tabla posicional de 1.024 filas se estira a 2.048 por interpolación lineal antes del ajuste fino. Los datos son el split lmd_full del Lakh MIDI Dataset: 170.570 canciones de entrenamiento y unos 1.240 millones de tokens. El ajuste fino duró 57.289 pasos, unas 12 horas en una RTX 4060 en fp16 con ventanas de 2.048 tokens. Durante el entrenamiento el prefijo de control se fijó delante de cada ventana y no se calculó pérdida sobre él, porque es una entrada dada y no un objetivo a predecir. El mejor checkpoint, en el paso 53.000, alcanzó una pérdida de validación de 1,029 y es el que se publica.

## Capacidades

- Generación de MIDI multi-instrumento condicionada por tempo, compás, tonalidad, familias de instrumentos y densidad de notas.
- Serialización de todas las pistas de una canción en un único flujo de tokens con marcadores de instrumento.
- Control interpretable mediante un prefijo de 64 tokens de control, sin necesidad de prompt en lenguaje natural.
- Generación de aproximadamente un minuto de música por ventana de contexto (2.048 tokens, media de 136,1 pulsos generados en la evaluación).
- Soporte de hasta 17 familias instrumentales: Piano, ChromPerc, Organ, Guitar, Bass, Strings, Ensemble, Brass, Reed, Pipe, SynthLead, SynthPad, SynthFX, Ethnic, Perc y otras.
- Control de densidad en 6 bins (bordes en 1, 2, 4, 8 y 16 notas por pulso agregadas entre pistas).
- Salida decodificable directamente a archivo MIDI mediante `check_midi.py` y utilidades de `lm3_vocab`.
- Sin soporte de tool calling, agentes, visión, audio o razonamiento multi-paso: es un modelo puramente generativo de música simbólica.

## Casos de uso

- Generación de bocetos musicales por especificación: un compositor pide "120 BPM, La menor, batería + bajo + guitarra + piano, densidad media" y obtiene un MIDI de partida para editar en el DAW. El prefijo de control hace que la petición sea explícita y reproducible con semilla fija.
- Prototipado rápido de arreglos: el modelo produce varias propuestas con `--n 4` y distintas semillas para explorar combinaciones de instrumentos y densidades antes de escribir a mano.
- Generación de música de fondo para vídeo o juegos en tiempo real: al ser un modelo de 18M de parámetros, la inferencia es barata en CPU o en GPU de consumo, lo que permite generar MIDI bajo demanda en un servidor modesto.
- Aumentación de datasets musicales: generar variaciones controladas de tempo, tonalidad y densidad sobre un estilo dado para entrenar otros modelos o para pruebas de pipelines de análisis MIDI.
- Educación musical y análisis: usar el modelo para ilustrar cómo se relacionan tempo, tonalidad, instrumentación y densidad en un arreglo, comparando la petición con lo que devuelve `controls_from_score`.
- Investigación en modelos musicales pequeños: servir como baseline reproducible (MIT, pesos abiertos, script de evaluación incluido) para estudiar control condicional en LMs musicales de menos de 20M de parámetros.
- Integración en herramientas de DAW o plugins: la licencia MIT y el tamaño reducido permiten embeberlo en aplicaciones de escritorio que generen pistas MIDI a partir de parámetros de UI.

## Benchmarks y rendimiento

Evaluación del autor sobre 60 peticiones de control aleatorias pero con semilla fija, 1.536 tokens por generación, temperatura 0,9 y top_k 50. Los controles se midieron decodificando el MIDI de salida con `lm3_vocab.controls_from_score`.

| Metrica | Tasa global |
|---|---|
| Decodificado correctamente | 98,3% |
| Tempo dentro del 10% | 55,9% |
| Tonalidad exacta | 37,3% |
| Tonalidad permitiendo relativo mayor/menor | 40,7% |
| Todos los instrumentos pedidos presentes | 42,4% |
| Recall medio de instrumentos | 74,2% |
| Precisión media de instrumentos | 93,7% |
| Bin de densidad exacto | 42,4% |
| Bin de densidad dentro de 1 | 86,4% |
| Pulsos generados (media) | 136,1 |
| Pistas generadas (media) | 3,0 |

Desglose por modo de la tonalidad solicitada:

| Metrica | Mayor (34 peticiones) | Menor (26 peticiones) |
|---|---|---|
| Decodificado | 100,0% | 96,2% |
| Tempo dentro del 10% | 61,8% | 48,0% |
| Tonalidad exacta | 52,9% | 16,0% |
| Tonalidad con relativo | 55,9% | 20,0% |
| Todos los instrumentos presentes | 55,9% | 24,0% |
| Recall medio de instrumentos | 81,1% | 64,7% |
| Precisión media de instrumentos | 95,8% | 90,7% |
| Bin de densidad exacto | 35,3% | 52,0% |
| Bin de densidad dentro de 1 | 82,4% | 92,0% |

No se han publicado resultados frente a otros modelos musicales en la información disponible; la comparación con alternativas no está cubierta por el autor.

## Requisitos de hardware

- VRAM estimada para inferencia: por debajo de 1 GB en fp16 (18,2M de parámetros, unos 36 MB de pesos más overhead de activaciones y contexto); cabe holgadamente en cualquier GPU de consumo.
- GPU recomendadas: cualquiera con al menos 2 GB de VRAM; el propio autor entrenó en una RTX 4060. También es viable en CPU para generación puntual.
- Cabe en GPU de consumo: sí, en todas las gamas actuales (RTX 3060, 4060, 4090, etc.) e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: al ser un modelo PyTorch con safetensors, se usa directamente con `torch` y el script `generate.py` del repositorio. No hay variantes GGUF, ni integración con vLLM, llama.cpp, Ollama o TGI documentadas en la información disponible.
- Latencia y throughput: no disponible. El autor no publica tiempos de inferencia; por el tamaño del modelo se espera generación de un minuto de música en segundos en GPU moderna, pero es una estimación no verificada.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos musicales en la información disponible. Como referencia de categoría, el propio autor cita MIDI-GPT-LM2 (17,7M de parámetros, contexto 1.024, sin control condicional, mismo dataset y licencia MIT) como modelo base; LM3 lo supera en contexto (2.048 frente a 1.024) y añade el prefijo de control. No hay datos públicos en la información proporcionada sobre alternativas como MusicGen, MuseNet u otros LMs musicales simbólicos que permitan una comparación rigurosa de parámetros, contexto y rendimiento.

## Limitaciones y advertencias

- Control condicional moderado: solo el 37,3% de las tonalidades pedidas se aciertan de forma exacta y el 42,4% de las peticiones contienen todos los instrumentos solicitados. En tonalidades menores el acierto exacto cae al 16,0%.
- Fallos típicos documentados por el autor: tempo que se ajusta a 121 BPM, menor que se convierte en mayor, bajo que desaparece y aparición de instrumentos no pedidos (por ejemplo, órgano o piano).
- Una de las 60 peticiones de evaluación produjo un archivo MIDI vacío (req_25), lo que indica riesgo de salidas degeneradas con ciertas combinaciones de control.
- El modelo solo genera música simbólica (MIDI); no produce audio, no entiende lenguaje natural y no admite prompts de texto libre.
- Contexto limitado a unos 60 segundos de música por generación; no está pensado para piezas largas ni para estructura formal a nivel de canción completa.
- Entrenado únicamente con el split lmd_full de Lakh MIDI, con el sesgo de estilo, instrumentación y anotación de ese corpus; puede reproducir patrones presentes en él.
- Sin datos publicados sobre sesgos culturales o de género más allá del propio corpus; la evaluación se limita a 60 peticiones y no cubre robustez estadística amplia.
- Licencia MIT: permite uso comercial y modificación, pero el autor no ofrece garantías ni soporte; conviene revisar la procedencia de los datos de Lakh MIDI si se usa en producción.
- El modelo se describe como asistido por Claude en su desarrollo; las decisiones creativas y técnicas son del autor, según la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Stavion-Colquitt/MIDI-GPT-LM3
- Modelo base LM2: https://huggingface.co/Stavion-Colquitt/MIDI-GPT-LM2
- Lakh MIDI Dataset (origen de los datos): no disponible enlace directo en la información proporcionada
- MidiTok (tokenizador REMI/BPE): no disponible enlace directo en la información proporcionada
