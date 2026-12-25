# wallawalla47/Qwen3.8-Flash-Next-GSQ-RCO-IQ3_S-Infernix

## Resumen

Qwen3.8-Flash-Next-GSQ-RCO-IQ3_S-Infernix es un empaquetado en formato propietario Infernix de una cuantizacion IQ3_S generada con la receta GSQ-RCO sobre el modelo Qwen3.8-Flash-Next. El artefacto lo publica el usuario wallawalla47 a partir del GGUF de ISTA-DASLab y su proposito es ejecutar el modelo en una unica GPU RTX 5090 de 32 GB, apoyandose en memoria host fijada (pinned host RAM) y lectura desde NVMe para sostener los expertos enrutados fuera de la VRAM.

El modelo subyacente es un MoE multimodal de 48 capas con 512 expertos enrutados por capa y top-10 activacion, lo que da un total de 24.576 expertos enrutados que ocupan 46,9 GiB en la cuantizacion IQ3_S. Incluye tambien un cabezal de prediccion de multiples tokens (MTP) y una tabla PLE de n-gramas de 320.001.536 filas separada del cuerpo del modelo y servida como volumen independiente.

La relevancia de esta ficha es doble: por un lado documenta una tecnica de despliegue poco habitual que permite inferencia de un MoE de gran tamano en hardware de consumo con soporte de vision y drafting especulativo; por otro, advierte de que el motor Infernix, la receta de conversion y la propia model card fueron generados con ayuda de IA segun el autor, por lo que los datos deben tratarse con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (48 capas, 512 expertos enrutados por capa, activacion top-10) con cabezal MTP y tabla PLE de n-gramas |
| Parametros totales | No disponible el numero total; 24.576 expertos enrutados ocupan 46,9 GiB en IQ3_S |
| Parametros activos | No disponible (top-10 de 512 expertos por capa) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | IQ3_S (cuerpo del modelo, GSQ-RCO); tabla PLE en IQ4_NL (volumen de 29 GB) |
| Idiomas soportados | No disponible |
| Licencia | Qwen Community License 1.0 (componente heredado ISTA-DASLab Apache 2.0) |
| Formato de pesos | `.infernix` propietario (2 ficheros: 32.000.000.000 y 24.755.219.968 bytes) y volumen `.ngram` |

## Arquitectura y entrenamiento

La arquitectura corresponde a Qwen3.8-Flash-Next en su variante Flash-Next: 48 capas con 512 expertos enrutados por capa y encaminamiento top-10, acompanado de un cabezal MTP para decodificacion especulativa nativa y de una tabla PLE (probablemente de embedding por n-grama) independiente del cuerpo principal. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO; esos datos corresponderian a la model card original de Qwen y no aparecen en la informacion disponible.

El trabajo aportado por esta publicacion no es de entrenamiento sino de conversion y empaquetado: la cuantizacion IQ3_S se ha producido con GSQ y la asignacion de bits por tensor de RCO, y se ha empaquetado para el motor Infernix, un runtime C++/CUDA. La innovacion tecnica declarada es que Infernix conserva cada tensor GGUF bit a bit y calcula las operaciones con activaciones BF16 en aritmetica entera exacta: cada salida es la suma exacta de los pesos GGUF por las activaciones redondeada una sola vez, de modo que el resultado es identico independientemente de si un experto se ejecuta en VRAM, en PCIe o en CPU, y con cualquier batch. El autor senala que llama.cpp redondea las activaciones a 8 bits, con logits ligeramente distintos. Ademas incluye un `loop-adapter` (Looped Qwen3.8-Flash-Next, de Jason Titus, con licencia MIT) y un drafter alternativo DFlash2 opcional de 776 MB que, segun la card, decodifica entre un 8 y un 11 % mas rapido que el MTP propio (26 % en codigo muestreado).

## Capacidades

- Generacion de texto conversacional multi-turno.
- Procesamiento de imagen y texto (pipeline `image-text-to-text`, vision integrada).
- Razonamiento y codigo, por el perfil de la familia Qwen y por la mencion explicita a "sampled code" en las pruebas de drafting.
- Decodificacion especulativa mediante cabezal MTP propio y, opcionalmente, con el drafter DFlash2.
- Soporte de aritmetica exacta por experto en el runtime Infernix, con resultados independientes del dispositivo de ejecucion.
- Compatibilidad declarada con CUDA y GPUs Blackwell (RTX 5090).
- Capacidades multilingues: no disponibles (el campo de idiomas no esta informado).

## Casos de uso

- Inferencia local de un MoE grande en una sola GPU de consumo: con los expertos enrutados en RAM host fijada y una cache de expertos calientes en VRAM sobre una RTX 5090 de 32 GB, este empaquetado permite probar un modelo con 24.576 expertos enrutados sin infraestructura de centro de datos.
- Asistentes de vision locales: el pipeline image-text-to-text habilita turnos conversacionales con imagenes en el propio equipo, util en prototipos de analisis documental o descripcion de imagenes que no deben salir a una API externa.
- Evaluacion y experimentacion con decodificacion especulativa: los dos caminos de drafting (MTP propio y DFlash2) permiten medir ganancias de velocidad en codigo y texto muestreado, con numeros declarados de 8-11 % y 26 % respectivamente.
- Reproducibilidad numerica en pipelines de investigacion: la aritmetica entera exacta con un unico redondeo garantiza que los logits no cambien segun el experto se resuelva en VRAM, PCIe o CPU, lo que facilita diagnosticar diferencias entre ejecuciones y anchuras de batch.
- Banco de pruebas de formatos de la tabla PLE: el volumen n-gram se distribuye en cinco formatos intercambiables (FP8, BF16, BF16 P12, NVFP4 e IQ4_NL) y permite comparar precision frente a huella en disco o RAM.
- Entornos con presupuesto de VRAM estricto: la combinacion de volumen n-gram en NVMe y parte del computo de fallos de experto en CPU hace viable explorar el modelo en maquinas de 32 GB de VRAM y 96 GB de RAM, aunque con latencia penalizada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica cuantitativa declarada es la mejora de velocidad de decodificacion con el drafter DFlash2 frente al MTP propio: 8-11 % con `--draft-tokens auto` y 26 % en codigo muestreado.

## Requisitos de hardware

- VRAM: 32 GB de la GPU dedicados a cache de expertos calientes y capas; el cuerpo IQ3_S son 56,76 GB en dos ficheros y los expertos enrutados suman 46,9 GiB en RAM host fijada, con parte de los fallos computados en CPU.
- GPU recomendada: una RTX 5090 (32 GB, arquitectura Blackwell) segun el autor; el motor es C++/CUDA.
- Memoria host: el volumen n-gram IQ4_NL de este repo ocupa 29,1 GB y puede residir en RAM en una maquina de 96 GB; si no cabe, se lee en bloques aleatorios de 4 KiB desde NVMe.
- Almacenamiento: NVMe recomendado para el volumen `.ngram`; los dos ficheros del modelo deben mantenerse en el mismo directorio.
- Cabe en GPU de consumo: si, en RTX 5090 de 32 GB con apoyo de RAM host. No se documenta soporte para GPUs de menor VRAM.
- Opciones de despliegue: motor Infernix con `infernix-serve`, pasando el fichero parte 1 y, opcionalmente, `--spec dflash2 --draft-model` y `--ngram-volume`. No hay conversion a GGUF estandar en este repo; el GGUF de origen esta en ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF y podria usarse con llama.cpp, aunque la card advierte de diferencias de logits por el redondeo de activaciones a 8 bits.
- Latencia y throughput: no disponibles en valores absolutos; solo los porcentajes relativos del drafter DFlash2.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-GSQ-RCO-IQ3_S-Infernix (este) | MoE 48 capas, 512 expertos/capa top-10; expertos enrutados 46,9 GiB en IQ3_S | No disponible | Qwen Community License 1.0 | Hugging Face, formato `.infernix` | Pensado para una RTX 5090 con RAM host |
| ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF | Mismo modelo, cuantizacion GSQ-RCO en GGUF | No disponible | Apache 2.0 (segun la card) | Hugging Face | Modelo base del que deriva este empaquetado; ejecutable con llama.cpp |
| Wallawalla47/Qwen3.8-Flash-Next-NVIDIA-NVFP4-Infernix | Mismo modelo en NVFP4 | No disponible | Qwen Community License 1.0 | Hugging Face | Incluye el volumen n-gram FP8 recomendado |
| Wallawalla47/Qwen3.8-Flash-Next-FP8-Infernix | Mismo modelo en FP8 | No disponible | Qwen Community License 1.0 | Hugging Face | Distribuye los volumenes BF16 y BF16 P12 |

## Limitaciones y advertencias

- El autor declara que el artefacto, la receta de conversion, el motor y buena parte de la card se hicieron con IA (mayoritariamente Claude Opus 5.5) y que es trabajo de aficion, potencialmente incompleto o inexacto.
- El campo `inference: false` aparece en los metadatos de la card, lo que puede implicar incompatibilidad con las herramientas estandar del Hub.
- Formato de pesos propietario (`.infernix`): no es portable a vLLM, TGI, Ollama ni llama.cpp sin conversion.
- Dependencia fuerte del motor Infernix y del hardware Blackwell; el drafter DFlash2 requiere un build cuyo `--help` liste `--draft-model`.
- La tabla PLE no esta contenida en los ficheros del modelo: sin `--ngram-volume` correctamente configurado el modelo no funciona; el volumen IQ4_NL de este repo ocupa 29,1 GB y se lee en bloques aleatorios de 4 KiB si no cabe en RAM.
- Riesgo de alucinacion no evaluado: no hay benchmarks ni evaluaciones publicadas en la informacion disponible.
- Sesgos conocidos: no disponibles.
- Idiomas soportados: no disponibles; no hay garantia documentada de cobertura multilingue.
- Restricciones de licencia: Qwen Community License 1.0, que no es una licencia permisiva al estilo Apache o MIT y puede imponer condiciones al uso comercial; debe revisarse antes de produccion. El componente GGUF de origen es Apache 2.0 y el `loop-adapter` es MIT.
- El repositorio ocupa 86,2 GB; el despliegue exige planificar espacio en NVMe y RAM host.
- Al estar soportado sobre RAM host y computo parcial en CPU, la latencia puede degradarse de forma marcada respecto a un despliegue enteramente en VRAM.

## Enlaces

- Hugging Face: https://huggingface.co/wallawalla47/Qwen3.8-Flash-Next-GSQ-RCO-IQ3_S-Infernix
- Modelo base GGUF: https://huggingface.co/ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF
- Motor Infernix: https://github.com/Wallawalla47/Infernix
- Drafter DFlash2 empaquetado para Infernix: https://huggingface.co/Wallawalla47/Qwen3.8-Flash-Next-DFlash2-Infernix
- Drafter DFlash2 original de Inco AI: https://huggingface.co/incoai/Qwen3.8-Flash-Next-DFlash2
- Volumen n-gram FP8 (recomendado): https://huggingface.co/Wallawalla47/Qwen3.8-Flash-Next-NVIDIA-NVFP4-Infernix
- Volumenes BF16 y BF16 P12: https://huggingface.co/Wallawalla47/Qwen3.8-Flash-Next-FP8-Infernix
- Volumen n-gram NVFP4: https://huggingface.co/Wallawalla47/Qwen3.8-Flash-Next-NVIDIA-FP4-Local-Infernix
