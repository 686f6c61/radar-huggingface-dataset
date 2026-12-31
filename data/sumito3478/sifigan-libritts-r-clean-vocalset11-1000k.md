# sumito3478/sifigan-libritts-r-clean-vocalset11-1000k

## Resumen

SiFiGAN 24 kHz es un vocoder neuronal (generador de forma de onda) no oficial basado en la arquitectura SiFiGAN de Yoneyama, Wu y Toda (ICASSP 2023). Lo publica el usuario de Hugging Face sumito3478 y sintetiza audio mono a 24 kHz a partir de tres tipos de características acústicas: frecuencia fundamental continua (F0), mel-cepstrum de 40 bandas y aperiodicidad en 3 bandas, todas extraídas con el analizador WORLD.

El modelo se entrenó durante 1 000 000 de pasos con Adam (learning rate inicial 2e-4, con reducciones a la mitad en los pasos 200k, 400k, 600k y 800k, y batch size 16) sobre voz hablada en inglés de LibriTTS-R (`train-clean-100` y `train-clean-360`) y voz cantada de VocalSet 1.1 (`straight` y `vibrato`). Con 11 303 652 parámetros en FP32, es lo bastante pequeño para ejecutarse en CPU, y su principal atractivo es el control explícito del tono: permite re-sintetizar una grabación modificando la F0 sin alterar la velocidad del habla.

Es relevante porque separa la síntesis de forma de onda del análisis acústico (WORLD) y del front-end texto-a-fonemas, lo que lo convierte en una pieza intercambiable dentro de pipelines de conversión de voz, aumentación de datos y edición de prosodia. No incluye modelo texto-a-espectrograma ni selección de hablante.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SiFiGAN (generador neuronal tipo HiFi-GAN con control de tono, basado en Source-Filter HiFi-GAN); entrada WORLD: cf0, mcep, bap |
| Parametros totales | 11 303 652 (FP32) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (no aplica; entrada por tramas de 5 ms / 120 muestras) |
| Tipos de cuantizacion | no disponible (solo pesos FP32 en safetensors) |
| Idiomas soportados | inglés (datos de entrenamiento); síntesis verificada también con grabaciones en japonés |
| Licencia | CC BY 4.0 para pesos y estadísticas; MIT para `infer.py` y `config.json` |
| Formato de pesos | safetensors (`model.safetensors`), con `config.json` y `SHA256SUMS` |

## Arquitectura y entrenamiento

SiFiGAN es un vocoder generativo convolutional que sintetiza la forma de onda directamente a partir de características acústicas, incorporando el control de la frecuencia fundamental en el propio proceso de generación (de ahí "Source-Filter HiFi-GAN"). En esta distribución, la entrada son tres tensores alineados por trama (5 ms, 120 muestras): `cf0` de forma `(T,)` en Hz con los tramos sordos interpolados, `mcep` de forma `(T, 40)` con mel-cepstrum de órdenes 0 a 39 (`alpha=0.466`) y `bap` de forma `(T, 3)` con la aperiodicidad en dB que devuelve `code_aperiodicity` de WORLD. La salida es un array de punto flotante de longitud `120 × T`.

El entrenamiento parte de inicialización aleatoria y no reutiliza un checkpoint previo. Los datos son LibriTTS-R (OpenSLR 141, CC BY 4.0), en concreto `train-clean-100` y `train-clean-360` analizados con WORLD a 24 kHz, junto con VocalSet 1.1 (CC BY 4.0), del que se usan las técnicas `straight` y `vibrato` remuestreadas de 44,1 kHz a 24 kHz con soxr y divididas según el reparto original en 15 hablantes de entrenamiento y 5 de evaluación. No hay fase de RLHF ni de ajuste por preferencias: es un modelo puramente de reconstrucción espectral con pérdida de mel-espectrograma. El checkpoint distribuido es el diccionario de estado del generador antes de aplicar la reparametrización de pesos (weight normalization no desactivada).

## Capacidades

- Síntesis de forma de onda de voz hablada y cantada a 24 kHz, mono, a partir de características WORLD.
- Control de tono explícito: la F0 se pasa directamente como entrada, de modo que se puede multiplicar, escalar o sustituir sin cambiar la duración ni la velocidad del habla (por ejemplo `--pitch 1.2` aplica un factor 1,2).
- Conservación de la velocidad original al modificar el tono, al ser independiente el eje temporal de la F0.
- Re-síntesis de grabaciones completas mediante el script `infer.py`, que analiza el audio con WORLD (filtro paso alto de 70 Hz y búsqueda de F0 en el rango 60-1000 Hz) y genera el WAV de salida.
- Síntesis desde características precalculadas mediante la función `synthesize(folder, cf0, mcep, bap)`, útil para encadenar con un sistema TTS o de conversión de voz propio.
- No incluye texto-a-fonemas, ni modelo acústico texto-a-espectrograma, ni selección de hablante ni embeddings de locutor.
- No es un modelo de lenguaje: no hay generación de texto, razonamiento, código, tool calling ni agentes.
- El rango de F0 puede ajustarse con `--floor` y `--ceil`.

## Casos de uso

- Edición de prosodia en locuciones: re-sintetizar una grabación alterando la F0 (por ejemplo, un factor 0,9 o 1,2) manteniendo el ritmo original, útil para ajustar el registro tonal de un narrador sin volver a grabar.
- Conversión de voz de un solo hablante hacia un registro objetivo: analizar la fuente con WORLD, aplicar una transformación de F0 constante o dependiente del tiempo y resintetizar con el vocoder.
- Aumentación de datos para entrenar sistemas de reconocimiento de voz o de identificación de locutor: generar variantes del mismo enunciado con distintos registros de tono para robustecer el modelo frente a cambios de prosodia.
- Integración en un pipeline TTS propio: un sistema externo produce cf0, mcep y bap (por ejemplo desde un modelo acústico) y este vocoder se encarga de la generación de波形; encaja especialmente en entornos sin GPU porque el script de ejemplo funciona en CPU.
- Prototipado de sistemas de canto sintético: los datos de VocalSet en técnicas `straight` y `vibrato` permiten usar el modelo para experimentos de síntesis de voz cantada y de vibración controlada por F0.
- Investigación en vocoders: base reproducible de 11,3 M de parámetros para comparar estrategias de control de tono o de análisis acústico con WORLD frente a otros vocoders.
- Anonimización parcial de voz en entornos de desarrollo: desplazar el tono de grabaciones de prueba para evitar que coincida con el registro del hablante original antes de compartir muestras de depuración.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MOS, PESQ, MCD, F0 RMSE, etc.) en la información disponible. Los únicos números reportados por el autor son de entrenamiento: a 1 000 000 de pasos, la pérdida de mel-espectrograma es 0,2031 en entrenamiento y 0,3263 en validación. La validación se calculó barajando `dev-clean` de LibriTTS-R y tomando segmentos aleatorios de 0,35 segundos en hasta 3 lotes, por lo que el autor advierte explícitamente que ese valor no permite inferir la calidad ni la percepción auditiva sobre el conjunto de test completo.

Como verificación de equivalencia numérica, el autor comparó tres grabaciones en japonés con factores de F0 de 1,0, 0,9 y 1,2, generando con el checkpoint original y con esta distribución (semilla 100): los tres WAV de salida en PCM de 16 bits coincidieron byte a byte.

## Requisitos de hardware

- El modelo tiene 11 303 652 parámetros en FP32 (unos 45 MB de pesos) más las estadísticas `stats.json`. La VRAM necesaria es muy reducida, del orden de unos cientos de MB incluyendo activaciones y buffers, aunque el autor no publica una medición explícita de VRAM.
- Cabe sin problema en cualquier GPU de consumo (RTX 3060, RTX 4090, etc.) y también se ejecuta en CPU, que es el dispositivo por defecto del script de ejemplo.
- El entorno de referencia del fork enlazado fija PyTorch 2.9.1 con CUDA 13.0, de modo que incluso en ejecución CPU se descargan los paquetes de CUDA; hay que tenerlo en cuenta en máquinas sin GPU.
- Opciones de despliegue: el script `pretrained/infer.py` del repositorio y la función `synthesize` desde Python. La integración con servidores de inferencia (vLLM, TGI, Ollama, llama.cpp) no está soportada, porque no es un modelo de lenguaje y no se publica en formato GGUF.
- Latencia y throughput: no disponibles. El autor no publica mediciones de tiempo de síntesis por segundo de audio ni de factor de tiempo real, ni en CPU ni en GPU. Se indica que el script admite `--device cuda` en máquinas con GPU NVIDIA compatible.
- Entorno verificado: Linux, Python 3.13.11, PyTorch 2.9.1+cu130, pyworld 0.3.5, pysptk 1.0.1 y safetensors 0.7.0.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Entrada | Control de F0 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| SiFiGAN 24 kHz (LibriTTS-R clean + VocalSet 1.1) | Vocoder neuronal | 11 303 652 | cf0, mcep (40), bap (3) de WORLD | Sí, explícito | CC BY 4.0 (pesos) / MIT (scripts) | Hugging Face |
| HiFi-GAN (vocoder original) | Vocoder neuronal | no disponible en esta ficha | Mel-espectrograma | No nativo | MIT (código) | Repositorios públicos |
| Source-Filter HiFi-GAN (implementación oficial de SiFiGAN) | Vocoder neuronal | no disponible en esta ficha | Características tipo WORLD | Sí | MIT (código) | GitHub |
| WORLD (vocoder DSP) | Sintetizador paramétrico | no aplica | cf0, mcep, bap | Sí | no disponible en esta ficha | Herramienta abierta |

La comparación cuantitativa de calidad (MOS, MCD) entre estas alternativas no está disponible en la información proporcionada. La diferencia principal frente a HiFi-GAN estándar es la entrada basada en WORLD y el control directo de F0; frente a WORLD puro, es un modelo neuronal con coste computacional mucho menor que un vocoder grande.

## Limitaciones y advertencias

- Riesgo de artefactos fuera de dominio: el modelo se entrenó solo con voz inglesa de LibriTTS-R y voz cantada de VocalSet; no hay evaluación auditiva sistemática para otros idiomas (incluido el japonés, donde solo se comprobó equivalencia numérica con el checkpoint original) ni para técnicas vocales distintas de `straight` y `vibrato`.
- Límites del análisis de F0 en el script de ejemplo: la búsqueda se restringe a 60-1000 Hz; en voces graves puede perder la F0 y en voces agudas puede introducir ruido. El rango es configurable con `--floor` y `--ceil`.
- No sirve para audio sin tramos sonoros: el script de ejemplo no funciona con entradas que solo contengan voz sorda o ruido.
- Requiere características WORLD coherentes: `mcep` y `bap` deben pasarse sin normalizar y `cf0` como valor positivo finito en Hz con los tramos sordos interpolados; si se rompe esa alineación temporal (tramas de 5 ms), la salida será incorrecta.
- La pérdida de validación reportada (0,3263) se calcula sobre segmentos de 0,35 s y no debe interpretarse como una medida de calidad sobre el test completo.
- Licencia: los pesos y estadísticas se distribuyen bajo CC BY 4.0, lo que obliga a atribuir (nombre del modelo, distribuidor, enlace a la licencia y mención de cambios) cuando se redistribuyan los pesos. El autor indica que no exige atribución por el uso, publicación o explotación comercial del audio generado, ni impone CC BY 4.0 sobre dicho audio, pero los derechos de terceros sobre las grabaciones de entrada y los guiones siguen vigentes.
- Formato no estándar de checkpoint: `model.safetensors` contiene el diccionario de estado del generador antes de deshacer la normalización de pesos, por lo que no puede cargarse directamente con el script de entrenamiento `sifigan-anasyn` del fork; hay que usar `infer.py` o `synthesize`.
- El aviso de datos de LibriTTS-R y VocalSet: ambos corpus son CC BY 4.0, por lo que un uso comercial del modelo entrenado con ellos debe revisar igualmente las condiciones de los corpus originales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sumito3478/sifigan-libritts-r-clean-vocalset11-1000k
- Revisión concreta con scripts y sumas de verificación: https://huggingface.co/sumito3478/sifigan-libritts-r-clean-vocalset11-1000k/tree/v1.0.0
- Licencia MIT de los scripts: https://huggingface.co/sumito3478/sifigan-libritts-r-clean-vocalset11-1000k/blob/v1.0.0/LICENSE-MIT
- Repositorio original de SiFiGAN: https://github.com/chomeyama/SiFiGAN
- Fork usado por el autor (con corrección del tipo de señal de excitación y filtro paso alto de análisis): https://github.com/mishinaha/SiFiGAN/tree/05421ed2ba02babd3d8dbafc584dea722042c986
- Configuración de entrenamiento: https://github.com/mishinaha/SiFiGAN/blob/05421ed2ba02babd3d8dbafc584dea722042c986/sifigan/bin/config/train/sifigan_1000k.yaml
- Bucle de validación: https://github.com/mishinaha/SiFiGAN/blob/05421ed2ba02babd3d8dbafc584dea722042c986/sifigan/bin/train.py#L338-L366
- Paper Source-Filter HiFi-GAN (ICASSP 2023): https://arxiv.org/abs/2210.15533
- Corpus LibriTTS-R (OpenSLR 141): https://www.openslr.org/141/
- Corpus VocalSet 1.1: https://zenodo.org/records/1203819
- DOI de VocalSet: https://doi.org/10.5281/zenodo.1203819
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
