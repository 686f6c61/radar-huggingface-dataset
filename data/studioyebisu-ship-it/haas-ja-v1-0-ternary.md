# StudioYebisu-ship-it/Haas-ja-v1.0-Ternary

## Resumen

Haas-ja-v1.0-Ternary es una version comprimida en formato ternario de un modelo de reconocimiento automatico del habla (ASR) para japones, derivada de `third-intelligence/Haas-ja-v1.0`. La publica el usuario `StudioYebisu-ship-it` como modelo no oficial, con licencia Apache 2.0. El modelo resuelve transcripcion de audio a texto en japones y su interes principal es el ahorro de espacio: pasa de 1.175,29 MiB del modelo base a 166,54 MiB, una reduccion del 85,83 %, manteniendo un CER de 5,68 % frente al 4,16 % del original en el conjunto de test de Google FLEURS japones.

La arquitectura subyacente corresponde al modelo base de third-intelligence (formato NeMo original), aunque la model card no detalla el tipo exacto de red ni el numero de parametros. El repositorio incluye los scripts de inferencia (`haas.py`, `packing.py`, `live.py`) y un vocabulario SentencePiece embebido dentro del propio archivo `.safetensors`, lo que permite inferencia completamente offline sin depender de librerias NeMo.

Es relevante ahora porque demuestra que la cuantizacion ternaria aplicada a modelos ASR permite ejecutar transcripcion en CPU con latencia baja (304,7 ms para 11,10 s de audio en un Ryzen 9 7950X3D con 8 hilos), habilitando despliegues en entornos sin GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base en formato NeMo; pesos ternarios empaquetados en safetensors) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (segmentacion de audio en ventanas de hasta 30 s) |
| Tipos de cuantizacion | Ternaria (weights ternarios empaquetados; expansion a BF16 en inferencia) |
| Idiomas soportados | Japones (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors propio con vocabulario SentencePiece embebido (`haas-ja-ternary.safetensors`, 166,54 MiB) |

## Arquitectura y entrenamiento

El modelo es una derivacion cuantizada del checkpoint `third-intelligence/Haas-ja-v1.0` (revision `660728d39019e5e065046154beca44ac9a66a540`). La model card no documenta la arquitectura interna del modelo base (tipo de encoder/decoder, numero de capas, dimensiones ni datos de entrenamiento). Lo que si se especifica es el proceso de compresion: los pesos se almacenan en formato ternario dentro de un archivo `.safetensors` propio, que se desempaqueta a BF16 en el momento de la carga mediante `packing.py`. En modo CPU BF16 los tensores del modelo ocupan aproximadamente 1,16 GiB en memoria.

No se proporciona informacion sobre el dataset de entrenamiento, el numero de tokens de audio, ni si hubo etapas de ajuste fino o RLHF. Tampoco se documentan innovaciones tecnicas adicionales mas alla de la propia cuantizacion ternaria y el empaquetado de pesos con tokenizador embebido, que permite inferencia offline con solo los scripts PyTorch incluidos.

## Capacidades

- Reconocimiento automatico del habla (ASR) en japones: transcripcion de audio a texto.
- Inferencia offline completa: el vocabulario SentencePiece va embebido en el `.safetensors` y no requiere librerias NeMo para cargar el modelo.
- Ejecucion en CPU y GPU: soporta BF16 en ambos dispositivos.
- Modo streaming: `live.py` permite transcripcion en directo desde microfono o desde archivo.
- Segmentacion automatica de audio largo: los audios de mas de 30 s se dividen en intervalos de bajo volumen.
- No soporta sintesis de voz (TTS).
- No soporta diarizacion de hablantes, marcas de tiempo ni diccionarios personalizados.
- No dispone de tool calling, razonamiento multi-paso ni capacidades de vision o audio generativo.

## Casos de uso

- Transcripcion de reuniones y notas de voz en japones: el modelo procesa audios largos dividiendolos en segmentos de hasta 30 s y genera texto plano; su reducido tamano permite ejecutarlo en portatiles sin GPU dedicada.
- Subtitulado en directo: mediante `live.py --mic` se obtienen transcripciones en streaming desde el microfono, adecuado para demos o herramientas de accesibilidad en japones.
- Procesamiento por lotes en servidores sin GPU: con un rendimiento de 304,7 ms por cada 11,10 s de audio en CPU (Ryzen 9 7950X3D, 8 hilos), es viable transcribir grandes volumenes de audio en infraestructura CPU-only.
- Integracion en pipelines de datos para entrenamiento de modelos de lenguaje en japones: permite convertir corpus de audio a texto de forma offline y reproducible, con integridad verificable mediante SHA-256.
- Despliegue en dispositivos con almacenamiento limitado: los 166,54 MiB del archivo de pesos frente a los 1.175,29 MiB del original facilitan la distribucion en contenedores o entornos embebidos.
- Uso dentro del proyecto OpenHinoVoice: la model card documenta la integracion colocando los pesos en `output/haas-ja-ternary.safetensors` junto a `haas.py`, `packing.py` y `LICENSE`.

## Benchmarks y rendimiento

Evaluacion sobre Google FLEURS japones, split `test` completo (650 muestras, 8.511,12 s de audio, 32.655 caracteres de referencia normalizados), con el mismo preprocesado y decodificador, en RTX 4090 con PyTorch 2.11.0+cu128 y encoder en BF16:

| Modelo | Tamano | Dispositivo / precision | Batch | Errores | CER | Empty |
|---|---:|---|---:|---:|---:|---:|
| `Haas-ja-v1.0.nemo` (base) | 1.175,29 MiB | CUDA BF16 | 16 | 1.360 | 4,16 % | 0 |
| `haas-ja-ternary.safetensors` | 166,54 MiB | CUDA BF16 | 16 | 1.854 | 5,68 % | 0 |
| `haas-ja-ternary.safetensors` | 166,54 MiB | CPU BF16 (8 hilos) | 8 | 1.857 | 5,69 % | 0 |

Velocidad en CPU: AMD Ryzen 9 7950X3D, 8 hilos, BF16, mediana de 304,7 ms (rango 286,2–315,4 ms) para 11,10 s de audio tras calentamiento, equivalente a 36,4 veces tiempo real, excluyendo aproximadamente 0,46 s de carga del modelo y arranque de Python.

Nota de la evaluacion: el CER se calcula tras normalizacion NFKC y minusculas, eliminando espacios y puntuacion Unicode; no es directamente comparable con JACER oficial ni con condiciones de ruido, conversacion o nombres propios.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo base en BF16 ocupa 1.175,29 MiB en disco y los tensores ternarios expandidos a BF16 ocupan aproximadamente 1,16 GiB en memoria (dato de la model card para CPU BF16).
- GPU recomendadas: la evaluacion se realizo en RTX 4090 con BF16; por el tamano de memoria necesario cualquier GPU con al menos 2 GB de VRAM deberia poder cargarlo.
- Cabe en GPU consumer: si, incluida cualquier GPU con 2 GB o mas de VRAM, y tambien en CPU.
- Opciones de despliegue: scripts PyTorch incluidos (`haas.py`, `live.py`) con `packing.py` para desempaquetar; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 304,7 ms medianos para 11,10 s de audio en CPU (Ryzen 9 7950X3D, 8 hilos, BF16), es decir, 36,4x tiempo real; en GPU no se publican cifras absolutas, solo CER con batch 16.

## Comparativa con modelos similares

| Modelo | Tamano en disco | Contexto / segmento | CER FLEURS ja | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| `Haas-ja-v1.0` (base) | 1.175,29 MiB | No disponible | 4,16 % | No disponible en la ficha | Hugging Face |
| `Haas-ja-v1.0-Ternary` | 166,54 MiB | Segmentos de hasta 30 s | 5,68 % | Apache 2.0 | Hugging Face |

No se dispone de datos sobre otros modelos ASR japoneses comparables en la informacion proporcionada; la comparativa se limita al modelo base del que deriva.

## Limitaciones y advertencias

- El archivo `.safetensors` usa un formato propio con tokenizador embebido: solo se puede cargar con `haas.py` y `packing.py` incluidos; no es compatible con carga directa en formato NeMo.
- La compresion ternaria aplica al almacenamiento en disco; en inferencia los pesos se expanden a BF16, por lo que el ahorro de memoria en ejecucion es mucho menor que el ahorro en disco.
- Penalizacion de precision: el CER sube de 4,16 % a 5,68 % respecto al modelo base en FLEURS japones.
- No soporta TTS, diarizacion, marcas de tiempo ni diccionarios personalizados.
- Audios de mas de 30 s se segmentan en intervalos de bajo volumen, lo que puede degradar la transcripcion en grabaciones continuas sin pausas.
- La evaluacion se hizo con normalizacion NFKC y sin puntuacion; no refleja condiciones reales con ruido, conversacion o nombres propios.
- Modelo no oficial: no lo publica el autor del modelo base, por lo que no hay garantia de mantenimiento ni de soporte.
- Riesgo de alucinacion y sesgos: no documentados en la model card; al ser un modelo ASR, los errores se manifiestan como sustituciones, omisiones o inserciones en la transcripcion.
- Licencia Apache 2.0: permite uso comercial con atribucion; se debe conservar el archivo `LICENSE` y la atribucion al modelo base.
- Requiere Python 3.11 o superior.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/StudioYebisu-ship-it/Haas-ja-v1.0-Ternary
- Modelo base: https://huggingface.co/third-intelligence/Haas-ja-v1.0
- Dataset de evaluacion (Google FLEURS): https://huggingface.co/datasets/google/fleurs
- Repositorio OpenHinoVoice: https://github.com/yebisu0529-ship-it/OpenHinoVoice
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
