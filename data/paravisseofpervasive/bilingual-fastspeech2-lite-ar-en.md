# ParavisseOfPervasive/bilingual-fastspeech2-lite-ar-en

## Resumen

Bilingual FastSpeech2-Lite (AR+EN) es un modelo de sintesis de voz (text-to-speech) bilingue arabe-ingles desarrollado por el usuario de Hugging Face ParavisseOfPervasive. Se trata de una linea base acustica entrenada desde cero sobre audio equilibrado en arabe vocalizado y en ingles, con una arquitectura FastSpeech 2 ligera de 8,32 millones de parametros que emplea un alineador online interno (prior Beta-Binomial, CTCLoss Forward-Sum y Viterbi/MAS) para prescindir de alineamientos foneticos externos.

El modelo convierte texto a espectrogramas mel mediante tokenizacion en IPA unificada con espeak-ng (vocabulario de 153 simbolos) y sintetiza audio con vocoder Griffin-Lim de 48 iteraciones, sin pesos preentrenados de terceros. Por su licencia Apache-2.0 y su caracter bilingue, resulta relevante como punto de partida reproducible para experimentar con TTS arabe-ingles en entornos de pocos recursos, aunque su calidad acustica y su volumen de entrenamiento (unos 45 minutos por idioma) lo situal como un prototipo inicial mas que como un modelo de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastSpeech 2 ligera (Transformer no autorregresivo con Depthwise-Separable Conv1D; 4 bloques Encoder FFT y 4 bloques Decoder FFT; `d_model=256`) |
| Parametros totales | 8,32 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el text-to-speech no maneja contexto conversacional) |
| Tipos de cuantizacion | no disponible (solo checkpoints PyTorch en precision completa) |
| Idiomas soportados | arabe (vocalizado) e ingles |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch (`best.pt`, `last.pt`) con metadatos `vocab.json`, `norm_stats.json` y `config.json` |

Otros datos tecnicos: frecuencia de muestreo de 22050 Hz y limite `f_max` de 11025,0 Hz; tokenizacion IPA unificada con espeak-ng (`vocab_size=153`); audio de entrenamiento de 44,97 minutos en arabe y 44,93 minutos en ingles (50 por ciento / 50 por ciento en duracion); 5088 pasos de entrenamiento (18,00 minutos de bucle); mejor Mel L1 de validacion de 0,5539 en el paso 500 y Mel L1 final de validacion de 0,5822 (0,5314 en arabe y 0,6329 en ingles); vocoder Griffin-Lim con 48 iteraciones.

## Arquitectura y entrenamiento

El modelo sigue la familia FastSpeech 2 en su variante ligera: codificador y descodificador no autorregresivos basados en bloques FFT con convoluciones 1D separables en profundidad, dimension de modelo de 256 y cuatro bloques en cada lado. Como innovacion practica, incorpora un `OnlineAligner` interno que combina un prior Beta-Binomial, el Forward-Sum de CTCLoss y mecanismos Viterbi/MAS, lo que permite obtener alineaciones texto-audio sin un modelo externo de alineamiento forzado. La entrada es una secuencia de simbolos IPA unificada (espeak-ng, 153 simbolos) que comparte espacio para arabe e ingles.

El entrenamiento se realizo integramente desde cero (sin pesos preentrenados de terceros) en Google Colab, con un corpus equilibrado en duracion: 44,97 minutos de arabe vocalizado y 44,93 minutos de ingles, a 22050 Hz. Se completaron 5088 pasos en 18 minutos de bucle de entrenamiento. El vocoder es Griffin-Lim (48 iteraciones, sin pesos aprendidos). No consta el uso de RLHF, DPO ni tecnicas de refinamiento con preferencias humanas.

## Capacidades

- Generacion de voz (text-to-speech) a partir de texto en arabe vocalizado e ingles.
- Sintesis bilingue con un espacio fonetico IPA unificado compartido entre ambos idiomas.
- Alineacion texto-audio implicita mediante el alineador online integrado.
- Generacion de espectrogramas mel a 22050 Hz con posterior conversion a forma de onda via Griffin-Lim.
- No consta soporte de tool calling, function calling, agentes, razonamiento multi-paso ni capacidades de vision o audio de entrada.
- No hay indicios de modo de pensamiento (etiquetas think) ni de otras capacidades especiales mas alla del TTS.

## Casos de uso

- Prototipado academico de TTS bilingue: el modelo sirve como referencia reproducible, con pesos, configuracion y diagnosticos incluidos, para investigar arquitecturas FastSpeech 2 desde cero con muy pocos datos.
- Generacion de avisos breves en arabe y en ingles: por su tamano reducido (8,32 M de parametros) y su licencia Apache-2.0, puede desplegarse en entornos locales para locuciones cortas de prueba o demostraciones.
- Investigacion sobre alineadores online: su combinacion de prior Beta-Binomial, CTCLoss Forward-Sum y Viterbi/MAS ofrece un punto de partida para comparar estrategias de alineacion sin alineador externo.
- Sintesis de voces neurolingue para prototipos de dominio publico: el caracter permisivo de la licencia permite redistribuir y modificar el modelo en experimentos de laboratorio o divulgacion.
- Test de pipelines de procesamiento de texto arabe vocalizado: permite validar etapas de normalizacion, diacritizacion y conversion a IPA integrandolas con un TTS ligero.
- Benchmarking interno de vocoders: al usar Griffin-Lim, el modelo resulta util para experimentar con vocoders alternativos (por ejemplo, HiFi-GAN) sobre la misma salida mel, midiendo mejoras objetivas y subjetivas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card si recoge una metrica interna de reconstruccion mel: mejor Mel L1 en validacion de 0,5539 (paso 500) y Mel L1 final de validacion de 0,5822 (0,5314 en arabe y 0,6329 en ingles), junto con un `diagnostics_report.png` que incluye mapas de atencion, espectrogramas mel reales frente a predichos y curvas de perdida por idioma. No hay puntuaciones tipo MMLU, HumanEval ni GSM8K porque no son aplicables a un TTS.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 8,32 M de parametros, el modelo ocupa decenas de MB en precision compleja de 32 bits, y el vocoder Griffin-Lim (48 iteraciones) es la fase mas costosa en calculo y memoria.
- GPU recomendadas: cualquier GPU moderna; funcionalmente basta una GPU de consumo modestas e incluso una tarjeta integrada, dado el reducido tamano de la red. No requiere A100 ni H100.
- Cabe en cualquier GPU de consumo (RTX 3060, RTX 4090, GTX 1650) e incluso es viable en CPU para audios cortos.
- Opciones de despliegue: los checkpoints son PyTorch (`best.pt`, `last.pt`) acompanados de `config.json`, `vocab.json` y `norm_stats.json`; no se han publicado conversiones a GGUF, ONNX ni integracion con Ollama, vLLM o TGI.
- Latencia y throughput: no se han publicado mediciones; el entrenamiento completo de 5088 pasos tomo 18,00 minutos en Google Colab, pero no hay datos de inferencia en tiempo real por segundo de audio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / Uso | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Bilingual FastSpeech2-Lite (AR+EN) | 8,32 M | TTS no autorregresivo, 22050 Hz | Arabe (vocalizado) e ingles | Apache-2.0 | Hugging Face (repo de 0,3 GB, 0 descargas, 0 likes) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion proporcionada sobre modelos comparables de la misma categoria (TTS bilingue arabe-ingles o FastSpeech 2 ligeros desde cero) para establecer comparativas numericas objetivas.

## Limitaciones y advertencias

- Volumen de entrenamiento muy reducido: aproximadamente 45 minutos de audio por idioma; la calidad acustica sera propia de una linea base y probablemente insuficiente para produccion.
- Mejor Mel L1 de validacion de 0,5539 (paso 500) con degradacion posterior a 0,5822 en el paso final, lo que sugiere sobreajuste y refuerza su caracter experimental.
- Vocoder Griffin-Lim sin pesos aprendidos: la calidad percibida sera inferior a la de vocoders neuronales como HiFi-GAN.
- El arabe del entrenamiento es vocalizado; es previsible menor rendimiento con arabe sin diacriticos o con dialectos.
- El ingles puede quedar infrarrepresentado frente a un TTS monolingue dedicado con datos masivos, dado el reducido corpus.
- Riesgo de alucinacion acustica, errores de pronunciacion y artefactos propios de un modelo desde cero; no existe garantia de inteligibilidad en frases largas.
- No se ha documentado sesgo de hablantes, genero, edad ni acento en el corpus, por lo que la diversidad vocal no esta garantizada.
- No consta soporte de marcas SSML, control de prosodia ni ajuste fino documentado para nuevos hablantes.
- La licencia Apache-2.0 permite uso comercial, pero la calidad actual aconseja uso experimental y revision de derechos sobre los audios de entrenamiento, que no se detallan.
- El repositorio tiene 0 descargas y 0 likes y se creo el 2026-12-26, por lo que no existe validacion externa ni comunidad que respalde su funcionamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ParavisseOfPervasive/bilingual-fastspeech2-lite-ar-en
- Repositorio del autor en Hugging Face: https://huggingface.co/ParavisseOfPervasive
- Ficheros incluidos por el autor en el repositorio: `best.pt`, `last.pt`, `vocab.json`, `norm_stats.json`, `config.json`, `diagnostics_report.png` y muestras `samples/best_*.wav` / `samples/last_*.wav`
- Otros enlaces (paper, blog, repositorio de codigo o demo): no disponible en la informacion proporcionada.
