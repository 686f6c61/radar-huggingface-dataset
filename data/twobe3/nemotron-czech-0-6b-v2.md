# twobe3/nemotron-czech-0.6b-v2

## Resumen
Nemotron Czech 0.6B v2 es un modelo de reconocimiento automático del habla (ASR) en checo, desarrollado por Libor Kovář (usuario twobe3) en diciembre de 2026 como ajuste fino del modelo checo v1, a su vez derivado de NVIDIA Nemotron 3.5 ASR Streaming 0.6B. Con 0,6 mil millones de parámetros y arquitectura FastConformer con decodificador RNNT, transcribe audio mono a 16 kHz a texto checo con diacríticos y mantiene estado entre segmentos, lo que le permite funcionar de forma continua (streaming).

El modelo resuelve el problema de la transcripción continua de voz checa en streaming con un tamaño compacto (pesos de 2,55 GB en formato NeMo), adecuado para despliegue en CPU o GPU consumer. Su relevancia radica en la mejora respecto a la versión v1: en un conjunto de desarrollo de 4 409 grabaciones checas, el WER con normalización de números bajó del 26,28 % al 18,38 %, equivalente a un 30,1 % menos de errores de palabra. Se distribuye con licencia personalizada (nemotron-czech-0.6b-v2-1.0) que permite uso gratuito también para despliegue interno en toda una empresa, con restricciones para quienes lucran principalmente con el modelo o con el servicio de transcripción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NVIDIA Nemotron 3.5 ASR Streaming 0.6B: FastConformer con decodificador RNNT |
| Parametros totales | 0,6 B |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrada: audio mono a 16 kHz procesado por segmentos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | checo (cs) |
| Licencia | nemotron-czech-0.6b-v2-1.0 (licencia "other" personalizada) |
| Formato de pesos | NeMo (.nemo), 2,55 GB |

## Arquitectura y entrenamiento
El modelo emplea la arquitectura NVIDIA Nemotron 3.5 ASR Streaming 0.6B, basada en FastConformer (un encoder Conformer con submuestreo agresivo) junto con un decodificador RNNT (Recurrent Neural Network Transducer), diseñada para reconocimiento de voz en streaming. El modelo procesa audio de forma continua y conserva estado entre segmentos, lo que permite transcripción incremental sin reiniciar el contexto en cada fragmento.

Se trata de un ajuste fino de twobe3/nemotron-czech-0.6b-v1. El entrenamiento se realizó en el supercomputador LUMI con aceleradores AMD Instinct MI250X. Los datos de entrenamiento provienen de cuatro corpora checos mencionados en la model card: ufal/parczech4speech-segmented, google/fleurs, espnet/yodas-granary y facebook/voxpopuli. No se especifican en la información disponible el número de tokens de audio, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO, que en un modelo ASR resultarían atípicas. La documentación tampoco detalla innovaciones adicionales como decodificación especulativa.

## Capacidades
- Reconocimiento automático del habla en checo con salida de texto con diacríticos.
- Transcripción en streaming con mantenimiento de estado entre segmentos.
- Entrada de audio mono a 16 kHz; conversión de formatos mediante ffmpeg en el ejemplo de uso.
- Pipeline etiquetado como `automatic-speech-recognition`; no es un modelo de texto generativo.
- No dispone de capacidades de tool calling, agentes, visión ni generación de texto libre.
- Sin capacidades multilingües documentadas: el único idioma declarado es checo (cs).
- Referencia de implementación en Python con PyTorch 2.11.0 y NeMo 3.1.0 desde una revisión concreta del repositorio de NVIDIA.

## Casos de uso
- Transcripción de sesiones parlamentarias y actas: el modelo se entrenó mayoritariamente con voz parlamentaria (el conjunto de reserva contiene 3 746 clips de ParCzech sobre 4 326), por lo que es adecuado para diarización y subtitulado de debates.
- Subtitulado en directo de audio en streaming: la arquitectura RNNT con estado persistente permite generar texto incremental en aplicaciones de accesibilidad en checo.
- Despliegue interno en empresas sin coste de licencia: la licencia permite uso gratuito para toda la plantilla; se puede instalar en servidores propios sin enviar audio a terceros.
- Procesamiento de grabaciones de archivo checas: conversión de audio mono 16 kHz a texto para digitalización de corpus de VoxPopuli, FLEURS y ParCzech.
- Integración en atención al cliente con transcripción local: el tamaño de 0,6 B permite inferencia en CPU (el autor verificó la demostración en CPU), indicado para entornos con requisitos de privacidad.
- Investigación en ASR checo de bajo recurso: como base para ajustes finos adicionales sobre el modelo v1, aprovechando el descenso de WER de 26,28 % a 18,38 % en el conjunto de desarrollo.

## Benchmarks y rendimiento
Los resultados declarados por el autor (`verified: false`) en el model-index y en la model card son:

| Conjunto | Clips | Palabras ref. | WER con normalizacion de numeros | WER habitual | CER |
|---|---:|---:|---:|---:|---:|
| Set de desarrollo (v1 frente a v2) | no disponible (4 409 grabaciones) | no disponible (29 899 palabras ref.) | v1: 26,28 % / v2: 18,38 % | v1: 26,56 % / v2: 18,87 % | v1: 10,92 % / v2: 6,91 % |
| Czech ASR MAX Broad (5 fuentes) | 4 229 | 42 922 | 14,67 % | 14,79 % | 4,51 % |
| Czech ASR MAX Reserve (parlamentario) | 4 326 | 67 220 | 11,96 % | 12,00 % | 3,98 % |

Notas del autor: el conjunto de desarrollo se usó también para seleccionar el modelo, por lo que sus resultados pueden ser más favorables que en datos nuevos. El dato histórico de 9,18 % de la página de v1 procede de otra prueba sobre Common Voice; al ejecutar ambas versiones sobre la misma mezcla de cinco fuentes la comparación es la mostrada. Con selección automática de idioma, el WER de desarrollo pasa de 27,18 % a 18,34 %. El conjunto reserva contiene 3 746 clips de ParCzech, 453 de VoxPopuli y 127 de Common Voice, con 55 grupos de hablantes documentados, y el autor advierte que su resultado no debe extrapolarse a habla cotidiana.

## Requisitos de hardware
- VRAM estimada: no disponible; los pesos .nemo ocupan 2,55 GB en el repositorio de 2,6 GB.
- GPU recomendadas: no especificadas por el autor más allá de indicar `device="cuda"` para tarjetas compatibles; el entrenamiento se hizo con AMD Instinct MI250X en LUMI.
- Compatibilidad consumer: el autor verificó la muestra en CPU; al ser 0,6 B con pesos de 2,55 GB, cabe en GPU consumer con al menos 3 GB de VRAM disponibles, aunque no se dan cifras por modelo.
- Opciones de despliegue: NVIDIA NeMo (requiere clonar el repositorio en la revisión f613eed86ed4696db0891aac4e9104337a39142c), PyTorch 2.11.0, NeMo 3.1.0, Python 3.11; también existe un `load_nemotron.py` de muestra. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nemotron Czech 0.6B v2 | 0,6 B | Audio mono 16 kHz, streaming con estado | WER 18,38 % (dev), 14,67 % (MAX Broad), 11,96 % (MAX Reserve) | nemotron-czech-0.6b-v2-1.0 | Hugging Face, .nemo 2,55 GB |
| Nemotron Czech 0.6B v1 | 0,6 B | Audio checo | WER 26,28 % (dev), 26,56 % habitual, CER 10,92 % | no disponible | Hugging Face |
| NVIDIA Nemotron 3.5 ASR Streaming 0.6B | 0,6 B | Audio en streaming, multilingüe (según base) | no disponible | no disponible | Hugging Face / NVIDIA |
| Otros modelos ASR checos | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación cuantitativa documentada por el autor es frente a la v1. No se han publicado comparaciones frente a Whisper large-v3 ni otros modelos ASR checos en la información disponible.

## Limitaciones y advertencias
- El conjunto de desarrollo usado para la mejora reportada (18,38 %) también sirvió para seleccionar el modelo; el autor advierte que los resultados pueden ser más favorables que en datos nuevos.
- El conjunto reserva está dominado por voz parlamentaria (3 746 de 4 326 clips) y el autor indica que su WER no es extrapolable a habla ordinaria.
- Solo soporta checo; no hay capacidades multilingües documentadas.
- Alucinación y sesgos: no hay información específica sobre sesgos; al ser un modelo ASR los errores se manifiestan como sustituciones, omisiones e inserciones de palabras, con WER de 11,96 %–18,38 % en los conjuntos evaluados.
- La licencia es personalizada ("other"): permite uso gratuito, incluyendo despliegue interno en toda la empresa; si los clientes pagan principalmente por el modelo o por la transcripción se requiere consentimiento previo por escrito del autor, según la model card. Debe revisarse el texto completo en LICENSE antes de un uso comercial.
- El despliegue requiere PyTorch 2.11.0 y NeMo 3.1.0 desde una revisión concreta del código de NVIDIA; la instalación desde fuentes es relevante para el módulo de streaming.
- Algunos modos de registro de NeMo pueden guardar transcripciones en ficheros locales, según advierte el autor.
- La demostración del modelo solo se verificó en CPU; el rendimiento en GPU concreta y la latencia no están documentados.

## Enlaces
- Hugging Face: https://huggingface.co/twobe3/nemotron-czech-0.6b-v2
- Modelo base v1: https://huggingface.co/twobe3/nemotron-czech-0.6b-v1/tree/146cc07bccdecf74564427ac4c0c68ba0d03b659
- Licencia: https://huggingface.co/twobe3/nemotron-czech-0.6b-v2/blob/main/LICENSE
- Discusión sobre consentimiento: https://huggingface.co/twobe3/nemotron-czech-0.6b-v2/discussions
- Pesos: https://huggingface.co/twobe3/nemotron-czech-0.6b-v2/blob/main/nemotron-czech-0.6b-v2.nemo
- Script de muestra: https://huggingface.co/twobe3/nemotron-czech-0.6b-v2/blob/main/load_nemotron.py
- Repositorio NVIDIA NeMo: https://github.com/NVIDIA/NeMo
- Supercomputador LUMI: https://www.lumi-supercomputer.eu/
- Autor: https://huggingface.co/twobe3
