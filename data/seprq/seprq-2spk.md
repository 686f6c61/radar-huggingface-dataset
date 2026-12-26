# SepRQ/seprq-2spk

## Resumen

SepRQ (2 speakers) es un modelo de representacion auto-supervisada de audio para mezclas de dos hablantes, desarrollado por el equipo SepRQ (Severin Baroudi, Herve Bredin y Ricard Marxer) y publicado en el articulo arXiv:2610.04690. El modelo actua como extractor de caracteristicas sobre formas de onda mono de 16 kHz, produciendo una secuencia de 576 dimensiones por frame a 50 Hz (un frame cada 20 ms) con 13 capas de estados ocultos.

SepRQ se enmarca en la familia de SSL de tipo "cocktail-party": en lugar de aprender representaciones de habla limpia, se entrena directamente sobre mezclas de dos hablantes generadas al vuelo desde el conjunto LibriSpeech de 960 horas, con posible contaminacion de ruido WHAM! y habla adicional. Resuelve tareas de diarizacion de hablantes, separacion de fuentes y realce de voz con un backbone de tipo Base de 85,68 millones de parametros, frente a los 94,7 millones de WavLM Base o los 316 millones de los modelos Large alternativos.

Su relevancia actual radica en que obtiene mejores resultados que modelos Base y Large mas grandes en las metricas SUPERB de diarizacion (DER 2,08), separacion (SI-SDRi 12,10), realce (PESQ 2,67) y STOI 94,4 con solo 960 horas de datos y una licencia Apache 2.0, lo que facilita su uso comercial y su despliegue en pipelines de transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder auto-supervisado de representacion de habla para mezclas multi-hablante (detalles en el articulo 2610.04690) |
| Parametros totales | 88.557.584 (85,68 M segun la comparativa del articulo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada: forma de onda mono a 16 kHz; salida de 50 Hz, un frame cada 20 ms) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (entrenado con habla inglesa de LibriSpeech) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers, custom_code) |

## Arquitectura y entrenamiento

SepRQ es un encoder de representacion de habla auto-supervisado disenado para mezclas multi-hablante. La arquitectura completa se describe graficamente en el articulo asociado (arXiv:2610.04690) y se expone en el repositorio mediante un wrapper `custom_code` que se carga con `trust_remote_code=True`. El backbone sigue la familia de transformadores de audio tipo HuBERT/WavLM, con una dimension de estado oculto de 576, 13 estados ocultos devueltos por `output_hidden_states=True` y una tasa de salida de 50 frames por segundo. El preprocesador de la forma de onda conserva la amplitud y el encoder aplica la normalizacion de caracteristicas propia del checkpoint.

El entrenamiento se realiza de forma auto-supervisada sobre mezclas de dos hablantes generadas al vuelo a partir del conjunto LibriSpeech de 960 horas, anadiendo en algunos casos ruido WHAM! y habla adicional de LibriSpeech. En el articulo se describe el metodo como un aprendizaje auto-supervisado sin enmascaramiento (mask-free) basado en separacion de fuentes a multiples escalas, en contraste con C-HuBERT, que depende de enmascaramiento. La comparativa incluye una ablation "BestRQ (50 Hz, 100 h)" que reporta DER 7,24 y SI-SDRi 9,55 con solo 100 horas de datos, aunque el checkpoint publicado de 960 horas no tiene puntuacion propia en esa tabla.

## Capacidades

- Extraccion de caracteristicas a partir de forma de onda mono de 16 kHz, con salida de 576 dimensiones por frame a 50 Hz.
- Devuelve 13 estados ocultos (`output_hidden_states=True`) que pueden usarse como features para clasificadores descendentes.
- Backbone congelado o afinable: el codigo de ejemplo permite alternar `requires_grad_(False)` a `True` para fine-tuning.
- Procesamiento de lotes irregulares mediante `padding=True` y la mascara de atencion devuelta.
- Soporte de las tareas multi-hablante evaluadas en SUPERB: diarizacion de hablantes (SD), separacion de habla (SS) y realce de habla (SE).
- Compatible con la libreria `transformers` (`AutoFeatureExtractor`, `AutoModel`) y con el paquete `seprq` (`SepRQEncoder`).
- No incluye cabezas de generacion de texto, razonamiento, codigo, vision ni tool calling: es exclusivamente un extractor de caracteristicas.

## Casos de uso

- Diarizacion de hablantes en reuniones o transcripciones: sus features sirven de entrada a un clasificador de cambios de hablante; con DER 2,08 en SUPERB supera a WavLM Base+ (3,50) y se acerca a WavLM Large (3,24).
- Separacion de dos fuentes en audios de entrevistas o podcasts: el modelo aprende representaciones orientadas a separacion (SI-SDRi 12,10) y puede integrarse en pipelines aguas abajo de separacion.
- Realce de voz en llamadas con mezcla de dos hablantes y ruido WHAM!: sus features alcanzan PESQ 2,67 y STOI 94,4, al nivel de los modelos Large.
- Preentrenamiento de clasificadores de habla para pipelines de ASR: las 13 capas de estados ocultos permiten congelar el encoder y entrenar solo cabezas ligeras, reduciendo el coste frente a sacar un WavLM Base separado.
- Analisis forense o de calidad de audio en centros de atencion: la salida a 50 Hz (20 ms por frame) permite localizar cambios de hablante con resolucion temporal suficiente para inspeccion manual.
- Fine-tuning en dominios especificos con pocos datos: el tamano de 85,68 M de parametros y el codigo de ejemplo con `requires_grad_(True)` facilitan adaptarlo a conjuntos propios con presupuesto de GPU limitado.
- Investigacion en SSL de habla: el modelo sirve como baseline reproducible sobre LibriSpeech-960 para comparar tecnicas de separacion sin enmascaramiento frente a C-HuBERT.

## Benchmarks y rendimiento

Resultados multi-speaker SUPERB reportados en la model card (LS = LibriSpeech, LL = Libri-Light, Mix = LL-60k + GigaSpeech-10k + VoxPopuli-24k). SD = diarizacion de hablantes (DER, menor es mejor); SS = separacion de habla (SI-SDRi, mayor es mejor); SE = realce de habla (PESQ y STOI, mayor es mejor).

| Modelo | Clase | Parametros (M) | Datos (h) | DER ↓ | SI-SDRi ↑ | PESQ ↑ | STOI ↑ |
|---|---|---|---|---|---|---|---|
| HuBERT Base | Base | 94,68 | LS-960 | 5,88 | 9,36 | 2,58 | 93,9 |
| WavLM Base | Base | 94,70 | LS-960 | 4,55 | 10,37 | 2,58 | 94,0 |
| WavLM Base+ | Base | 94,70 | Mix-94k | 3,50 | 10,85 | 2,63 | 94,3 |
| HuBERT Large | Large | 316,62 | LL-60k | 5,75 | 10,45 | 2,64 | 94,2 |
| WavLM Large | Large | 316,62 | Mix-94k | 3,24 | 11,19 | 2,70 | 94,5 |
| C-HuBERT Base | Base | 96,00 | LS-960 | 2,77 | 11,08 | 2,63 | 94,0 |
| C-HuBERT Large | Large | 318,00 | LL-60k | 2,65 | 11,24 | 2,65 | 94,3 |
| SepRQ (2 speakers) | Base | 85,68 | LS-960 | 2,08 | 12,10 | 2,67 | 94,4 |
| BestRQ (50 Hz, 100 h ablation) | Base | — | LS-100 | 7,24 | 9,55 | — | — |

Notas de la model card: la fila BestRQ corresponde a una ablation separada de 100 horas recogida en la Tabla 1 del articulo; el checkpoint publicado de 960 horas no tiene puntuacion en esa tabla. El resto de filas provienen de la Tabla 2. Un guion indica dato no reportado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El checkpoint pesa aproximadamente 0,4 GB en el repositorio del Hub, por lo que en `float16` es previsible que quepa ampliamente en GPU de consumo, pero no se han publicado cifras de VRAM medidas.
- GPU recomendadas: no disponible. Por tamano (85,68 M de parametros) deberia ejecutarse en RTX 3060, RTX 4090, A100 o H100, aunque no se han publicado mediciones de latencia ni throughput en la model card.
- Cabe en GPU de consumo: muy probablemente si, dado el tamano de 85,68 M; no confirmado con datos publicados.
- Opciones de despliegue: `transformers` con `AutoFeatureExtractor` y `AutoModel` (requiere `torch`, `torchaudio`, `speechbrain>=1.0.3`, `transformers>=4.57,<5` y `trust_remote_code=True`), o el paquete `seprq` (`SepRQEncoder("SepRQ", streams=2)`). No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros (M) | Datos (h) | DER ↓ | SI-SDRi ↑ | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| SepRQ (2 speakers) | 85,68 | LS-960 | 2,08 | 12,10 | Apache 2.0 | Hugging Face (transformers, `custom_code`) |
| C-HuBERT Base | 96,00 | LS-960 | 2,77 | 11,08 | no disponible | no disponible en la informacion |
| WavLM Base+ | 94,70 | Mix-94k | 3,50 | 10,85 | no disponible | no disponible en la informacion |
| WavLM Large | 316,62 | Mix-94k | 3,24 | 11,19 | no disponible | no disponible en la informacion |

En la tabla comparativa, SepRQ obtiene el mejor DER (2,08) y el mejor SI-SDRi (12,10) de todos los modelos reportados, con un 9-11 % menos de parametros que los modelos Base de HuBERT y C-HuBERT y casi una cuarta parte de los Large. Las licencias y disponibilidad de los modelos comparados no aparecen en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado solo con habla en ingles de LibriSpeech-960: los idiomas soportados figuran como no disponibles y el rendimiento en otros idiomas no se ha evaluado.
- La model card solo documenta mezclas de dos hablantes; el comportamiento con un numero mayor de fuentes o con hablantes unicos no se especifica.
- Riesgo de sesgo hacia las caracteristicas acusticas de LibriSpeech (audiobook reading speech); la generalizacion a audio de telefonia, ruido real o acentos no se cuantifica.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero las features pueden contener artefactos de separacion que degraden clasificadores aguas abajo; el articulo reporta SI-SDRi y DER, no garantias por dominio.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el codigo `custom_code` del repositorio debe revisarse antes de produccion y la carga obliga a `trust_remote_code=True`.
- Requiere `transformers>=4.57,<5` y `speechbrain>=1.0.3`: la restriccion de version puede chocar con entornos de produccion que usen versiones mas recientes.
- La salida a 50 Hz (20 ms por frame) limita la resolucion temporal para tareas muy finas; no es una interfaz de transcripcion de palabras.
- La model card advierte de un aviso de seguridad con instrucciones de carga; hay que cargar siempre pesos y codigo con confianza verificada.
- No se han publicado datos de latencia, throughput, cuantizacion ni VRAM medida.

## Enlaces

- Hugging Face: https://huggingface.co/SepRQ/seprq-2spk
- Repositorio SepRQ (modelo original): https://huggingface.co/SepRQ/SepRQ
- Checkpoint original (2 streams): https://huggingface.co/SepRQ/SepRQ/tree/9268e650fc222336cc8b944f3b4cf7effc704573/SepRQ/2_streams
- Articulo: https://arxiv.org/abs/2610.04690
- HTML del articulo: https://arxiv.org/html/2610.04690#S3
- Repositorio de codigo: https://github.com/SevKod/SepRQ
- Diagrama de arquitectura: https://raw.githubusercontent.com/SevKod/SepRQ/main/assets/seprq_architecture.png
- Paquete `seprq`: no disponible enlace directo en la informacion proporcionada (`pip install seprq`)
