# ZhangXinWhut/BiMTokenizer

## Resumen

BiMTokenizer es un tokenizador de voz neuronal de tipo codec, desarrollado por Xin Zhang, Lin Li, Chuanbo Liu, Jianquan Liu y Kong Aik Lee, que emplea un modelado de espacio de estados bidireccional basado en Mamba para preservar el equilibrio entre informacion semantica y acustica en la tokenizacion de voz a bajo bitrate. El modelo convierte audio de 16 kHz en secuencias discretas de tokens y las reconstruye de vuelta a forma de onda, actuando como un cuello de botella de compresion extremo: entre 1087,5 y 2200 bps segun la variante, frente a los 16 kbps o mas de un codec clasico como Opus.

El repositorio publica seis checkpoints de la misma familia, diferenciados por el extractor de caracteristicas de partida (Whisper o SenseVoice) y por la estructura del codebook (cinco libros de 196560 entradas, o bien un libro semantico mas varios acusticos de 2048 entradas). Dos de las variantes de 8x2048 permiten un control dinamico del bitrate entre 137,5 y 1100 bps reutilizando el mismo checkpoint, lo que resulta poco habitual en esta categoria.

La relevancia actual del modelo radica en que los tokenizadores de voz discretos son la pieza que conecta los modelos de lenguaje con el audio: permiten tratar la senal hablada como una secuencia de tokens y alimentar con ella LLMs para tareas de reconocimiento, sintesis o dialogo hablado. La licencia Apache 2.0 y la publicacion de codigo de inferencia y pipeline de evaluacion facilitan su reproduccion y su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mamba bidireccional (state-space model) con cuantizador de codebooks tipo Leech |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los pesos se distribuyen en `.pt`; no se publican variantes GGUF ni cuantizaciones de inferencia) |
| Idiomas soportados | no disponible (entrenado sobre LibriSpeech y Emilia; el modelo card no declara lista de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch `.pt` (checkpoint) acompanado de `config.yaml` por variante |
| Frecuencia de muestreo | 16 kHz en todos los checkpoints |
| Bitrate | 1087,5 bps / 1100 bps / 2200 bps segun variante; controlable de 137,5 a 1100 bps en las variantes 8x2048 |
| Codebooks | 5 x 196560; 32768 + 6 x 4096; 1 semantico + 7 acusticos de 2048; 1 semantico + 15 acusticos de 2048 |
| Tamano del repositorio | 7,0 GB |

## Arquitectura y entrenamiento

BiMTokenizer sustituye el bloque transformer habitual de los codecs neuronales por capas Mamba dispuestas de forma bidireccional, de modo que cada posicion de la secuencia de voz accede a contexto pasado y futuro. Segun el paper, este diseno busca resolver el conflicto clasico entre fidelidad acustica (reconstruccion de la onda) y contenido semantico (utilidad de los tokens para tareas posteriores de reconocimiento o comprension), un equilibrio que en los enfoques unidireccionales suele decantarse hacia uno de los dos extremos.

La cuantizacion se realiza con codebooks de tipo Leech, cuyos ficheros de cache se distribuyen en el repositorio de codigo de GitHub. Los checkpoints se entrenan sobre LibriSpeech y sobre Emilia (hasta 20 000 horas en las variantes Emilia-2W). No se especifican en la informacion disponible el numero total de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron etapas de RLHF o DPO; al tratarse de un codec, lo habitual seria un objetivo de reconstruccion, pero el modelo card no lo detalla.

## Capacidades

- Tokenizacion y detokenizacion de voz a 16 kHz: convierte audio en secuencias discretas y las reconstruye a forma de onda.
- Compresion extrema de voz: bitrates de 1087,5 a 2200 bps, con control dinamico de 137,5 a 1100 bps en las variantes 8x2048.
- Separacion explicita entre tokens semanticos y acusticos en las variantes con codebook semantico dedicado (1 semantico + N acusticos).
- Reconstruccion de voz con calidad medida en LibriSpeech test-clean: STOI de hasta 0,95 y PESQ-NB de hasta 3,56 en la mejor variante.
- Preservacion de inteligibilidad suficiente para reconocimiento automatico sobre el audio reconstruido: WER de 2,44 en la mejor variante, frente a 2,16 del audio original.
- Soporte de multiples extractores de caracteristicas de entrada (Whisper y SenseVoice), lo que permite integrarlo en pipelines que ya dispongan de uno de ellos.
- No dispone de tool calling, function calling, capacidades de agente, vision ni audio bidireccional conversacional: es un componente de codificacion, no un modelo generativo de proposito general.

## Casos de uso

- Transmision de voz en redes de muy bajo ancho de banda: con 1100 bps, una conversacion de 10 minutos ocupa aproximadamente 82,5 kB, lo que permite enviar audio por enlaces LoRa, satelite o redes moviles congestionadas donde un codec convencional no cabria.
- Almacenamiento masivo de corpus de voz: archivar horas de audio como secuencias de tokens reduce el espacio en uno o dos ordenes de magnitud respecto a PCM o MP3, manteniendo STOI de 0,94-0,95 para poder reconstruir el audio cuando se necesite.
- Entrada de audio para modelos de lenguaje: los tokens discretos pueden alimentar directamente un LLM para tareas de reconocimiento de voz o comprension del habla, usando el libro semantico como representacion principal y los acusticos como informacion de detalle.
- Preprocesado en pipelines de ASR: la variante SenseVoice conserva WER de 2,53 sobre audio reconstruido en LibriSpeech test-clean, por lo que sirve como etapa de compresion previa a un reconocedor sin degradar de forma apreciable la transcripcion.
- Investigacion en modelos de habla: el par tokenizador mas LLM permite experimentar con dialogo hablado y traduccion de voz sin depender de un codec propietario, al estar todo bajo Apache 2.0.
- Evaluacion de codecs y comparativas reproducibles: el repositorio incluye el pipeline de evaluacion con el que se midieron las variantes 8x2048 sobre el conjunto completo de LibriSpeech test-clean, lo que facilita replicar las metricas SIM, STOI, PESQ, UTMOS y WER.
- Aplicaciones de preservacion de voz para archivo: la variante Whisper alcanza SIM de 0,87 y UTMOS de 4,21, superior al propio audio original en esa metrica, lo que la hace util para reconstruir grabaciones historicas o de baja calidad.

## Benchmarks y rendimiento

Resultados sobre LibriSpeech test-clean. Las filas de las variantes 8x2048 se midieron con el pipeline de evaluacion publicado; el resto son los valores del paper.

| Modelo | SIM ↑ | STOI ↑ | PESQ-NB ↑ | PESQ-WB ↑ | UTMOS ↑ | WER ↓ |
|---|---|---|---|---|---|---|
| Ground Truth | 1,00 | 1,00 | 4,55 | 4,64 | 4,09 | 2,16 |
| BiMTokenizer-Whisper | 0,87 | 0,95 | 3,56 | 3,03 | 4,21 | 2,44 |
| BiMTokenizer-SenseVoice | 0,85 | 0,94 | 3,45 | 2,85 | 4,18 | 2,53 |
| BiMTokenizer-SenseVoice (32768+4096) | 0,86 | 0,94 | 3,46 | 2,89 | 4,20 | 2,48 |
| BiMTokenizer-Whisper (8x2048) | 0,85 | 0,94 | 3,48 | 2,84 | 4,06 | 2,55 |
| BiMTokenizer-SenseVoice (8x2048) | 0,85 | 0,93 | 3,36 | 2,70 | 4,00 | 2,57 |

No se han publicado en la informacion disponible resultados de la variante SenseVoice Emilia-2W (16x2048, 2200 bps), ni comparativas directas con otros tokenizadores de voz como EnCodec, SoundStream o DAC.

## Requisitos de hardware

- VRAM estimada: no disponible. El repositorio ocupa 7,0 GB, pero incluye seis checkpoints; cada variante individual pesa aproximadamente 1 GB en precision completa, por lo que la inferencia cabria previsiblemente en GPUs de 4-8 GB, aunque el dato no esta confirmado en la informacion disponible.
- GPU recomendadas: no disponible. El ejemplo oficial usa `--device cuda` sin especificar modelo de tarjeta.
- Cabe en GPU de consumo: probablemente si, dado el tamano por checkpoint, pero no hay confirmacion oficial.
- Opciones de despliegue: solo se documenta el script `inference.py` del repositorio de GitHub, con argumentos `--config_path`, `--checkpoint_path`, `--input_dir`, `--output_dir`, `--device` y `--batch_size`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que ademas no aplican a un codec de este tipo.
- Latencia y throughput: no disponible. El ejemplo usa `--batch_size 1` sin cifras de rendimiento.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye comparaciones con otros tokenizadores de voz neuronales (EnCodec, SoundStream, DAC, SpeechTokenizer o WavTokenizer), por lo que no se pueden ofrecer cifras contrastadas de parametros, contexto, rendimiento ni licencia frente a alternativas.

## Limitaciones y advertencias

- Ambito restringido: es un codec de voz, no un modelo de lenguaje; no genera texto, no razona y no admite instrucciones.
- Frecuencia fija de 16 kHz: no se documenta soporte para 8, 22,05, 24, 44,1 o 48 kHz, lo que limita su uso directo sobre audio de musica o de alta fidelidad.
- Idioma no declarado: aunque se entrena sobre LibriSpeech (ingles) y Emilia (multilingue), el modelo card no especifica la lista de idiomas cubiertos ni garantiza calidad fuera de los dominios de entrenamiento.
- Riesgo de artefactos en la reconstruccion: PESQ-WB baja hasta 2,70 en la variante SenseVoice 8x2048, lo que indica perdida de calidad de banda ancha perceptible; no es adecuado para escucha critica o produccion musical.
- No se pueden mezclar checkpoints y configuraciones de variantes distintas, segun advierte el autor; hacerlo produce resultados incorrectos sin aviso.
- Dependencia de codebooks Leech en cache: la inferencia requiere los ficheros de `bimtokenizer/modules/quantizer/cache/` del repositorio de GitHub, que no forman parte del snapshot de Hugging Face.
- Licencia Apache 2.0: permite uso comercial y modificacion, pero no se documenta el regimen de licencia de los datasets de entrenamiento (LibriSpeech y Emilia) ni posibles restricciones derivadas de ellos.
- Sesgos: no disponible. No se publica analisis de sesgos por acento, genero, edad o variedad dialectal.
- Sin garantias de produccion: el repositorio tiene 40 descargas y 0 likes en el momento de la consulta, y no se documentan pruebas de robustez ante ruido, reverberacion o audio fuera de dominio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ZhangXinWhut/BiMTokenizer
- Paper: https://huggingface.co/papers/2609.00562
- Codigo: https://github.com/ZhangXinWhut/BiMTokenizer
- Demo de audio: https://zhangxinwhut.github.io/BiMTokenizer/
