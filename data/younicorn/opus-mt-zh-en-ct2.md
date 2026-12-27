# Younicorn/opus-mt-zh-en-CT2

## Resumen

`Younicorn/opus-mt-zh-en-CT2` es una conversion a CTranslate2 del modelo de traduccion automatica `Helsinki-NLP/opus-mt-zh-en`, orientada a la traduccion de chino a ingles. Lo publica el usuario Younicorn el 26 de diciembre de 2026 y no acumula descargas ni "likes" en el momento de redactar esta ficha. El modelo original pertenece a la familia OPUS-MT de Helsinki-NLP, basada en la arquitectura MarianNMT (transformer encoder-decoder) y entrenada sobre corpus paralelos de OPUS.

La relevancia de esta publicacion es practica: no aporta un modelo nuevo, sino dos carpetas ya convertidas y cuantizadas listas para servir con CTranslate2, con tipos de computo seleccionables en tiempo de carga. La variante `int8_float16/` ocupa 83 MB y la `float16/` 160 MB, lo que permite desplegar traduccion zh-en en CPU o en GPU de gama media con una huella de memoria de proceso de unos 409 MB en carga ligera.

El autor reporta una calidad de 53,08 chrF en FLEURS zh-en para `float16/` y 52,62 chrF para `int8_float16/`, asi como 211,2 y 156,7 frases por segundo respectivamente en una RTX 4070 Ti.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (MarianNMT, modelo base Helsinki-NLP/opus-mt-zh-en) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | float16, bfloat16, int8_float16, int8_bfloat16, int8_float32, int8, float32, int16 (Intel CPUs) |
| Idiomas soportados | zh, en |
| Licencia | cc-by-4.0 |
| Formato de pesos | CTranslate2 (carpetas `float16/` e `int8_float16/`) |

## Arquitectura y entrenamiento

El modelo es una conversion de `Helsinki-NLP/opus-mt-zh-en`, un sistema de traduccion neuronal de la familia OPUS-MT construido sobre la arquitectura MarianNMT: un transformer encoder-decoder con atencion estandar, entrenado para traduccion directa zh a en. La model card no detalla el numero de capas, dimensiones ocultas, cabezas de atencion ni el volumen de tokens de entrenamiento, por lo que esos datos figuran como no disponibles.

La contribucion de esta publicacion es exclusivamente de despliegue: CTranslate2 convierte los pesos originales a su formato propio y ofrece dos carpetas con precisiones distintas. La carpeta `float16/` puede cargarse con cualquiera de los tipos de computo soportados (`float16`, `bfloat16`, `int8_float16`, `int8_bfloat16`, `int8_float32`, `int8`, `float32` e `int16` para CPU Intel), mientras que `int8_float16/` reduce a la mitad la descarga y solo admite los tipos int8. No se menciona entrenamiento adicional, fine-tuning ni tecnicas de RLHF o DPO.

## Capacidades

- Traduccion automatica de chino a ingles (pipeline `translation`).
- Inferencia en CPU y en GPU mediante CTranslate2, con precision configurable en tiempo de carga.
- Ejecucion en 8 bits (int8) con una perdida de calidad medida de 0,46 puntos chrF respecto a float16.
- Procesamiento por lotes de frases, con throughput medido de 156,7 a 211,2 frases por segundo en GPU.
- Soporte de precisiones alternativas para hardware concreto (por ejemplo, int16 en CPU Intel).
- No dispone de soporte documentado de tool calling, agentes, vision ni audio.
- No dispone de modo de razonamiento ni capacidades multilingues mas alla del par zh-en.

## Casos de uso

- Traduccion de documentacion tecnica en chino a ingles: el modelo puede procesar lotes de parrafos con CTranslate2 en CPU o GPU, y la variante `int8_float16/` de 83 MB permite incluirlo en contenedores pequenos sin renunciar apenas a calidad (52,62 frente a 53,08 chrF).
- Traduccion de resenas y comentarios de usuarios en plataformas de comercio electronico: el throughput de mas de 150 frases por segundo en GPU permite procesar volumenes elevados por lotes en pipelines de analitica.
- Localizacion de fichas de producto y catalogos: con 409 MB de memoria de proceso en carga ligera, se puede ejecutar en paralelo con otros servicios en una misma GPU de consumo.
- Investigacion en traduccion automatica: las dos precisiones preconvertidas sirven de linea base reproducible para comparar impacto de cuantizacion int8 frente a float16 sobre FLEURS zh-en.
- Traduccion de subtitulos y transcripciones en tiempo casi real: la velocidad reportada de 211,2 frases/s en `float16/` sobre una RTX 4070 Ti deja margen para transcripcion y traduccion en streaming.
- Despliegue en entornos sin GPU: CTranslate2 ejecuta las dos carpetas en CPU, incluido int16 en procesadores Intel, lo que permite traducir en servidores sin acelerador.
- Procesamiento por lotes de corpus academicos zh-en: el modelo puede integrarse en scripts de conversion masiva de articulos o patentes con memoria acotada.

## Benchmarks y rendimiento

| Carpeta | Tamano | Calidad (FLEURS zh-en, chrF) | Velocidad (GPU) | Memoria de proceso |
|---|---|---|---|---|
| `float16/` | 160 MB | 53,08 | 211,2 frases/s | 409 MB |
| `int8_float16/` | 83 MB | 52,62 | 156,7 frases/s | 409 MB |

Las mediciones se realizaron en una NVIDIA RTX 4070 Ti (12 GB) con CTranslate2 y CUDA, segun la model card. La memoria indicada corresponde a una carga ligera; lotes mayores consumen mas memoria. No se han publicado resultados de benchmarks adicionales (BLEU, MMLU, HumanEval u otros) en la informacion disponible.

## Requisitos de hardware

- Memoria de proceso: 409 MB en carga ligera para ambas carpetas, segun la medicion del autor en RTX 4070 Ti.
- Tamano en disco: 160 MB para `float16/` y 83 MB para `int8_float16/`.
- GPU recomendadas: cualquier GPU compatible con CUDA y con al menos 1 GB de VRAM libre; el autor verifico el rendimiento en una RTX 4070 Ti de 12 GB.
- Cabe en GPU de consumo: si, practicamente en cualquier GPU NVIDIA moderna; tambien en CPU mediante CTranslate2 (int16 en Intel CPUs).
- Opciones de despliegue: CTranslate2 (libreria principal), con soporte de carga por tipo de computo (`float16`, `bfloat16`, `int8_float16`, `int8_bfloat16`, `int8_float32`, `int8`, `float32`, `int16`); puede integrarse en servidores compatibles con CTranslate2 como servidores de traduccion propios.
- Latencia y throughput: 211,2 frases/s en `float16/` y 156,7 frases/s en `int8_float16/` sobre RTX 4070 Ti con CUDA; no se reportan cifras para CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| `Younicorn/opus-mt-zh-en-CT2` (`float16/`) | no disponible | no disponible | zh, en | cc-by-4.0 | CTranslate2 | 53,08 chrF en FLEURS zh-en; 160 MB |
| `Younicorn/opus-mt-zh-en-CT2` (`int8_float16/`) | no disponible | no disponible | zh, en | cc-by-4.0 | CTranslate2 | 52,62 chrF en FLEURS zh-en; 83 MB |
| `Helsinki-NLP/opus-mt-zh-en` | no disponible | no disponible | zh, en | cc-by-4.0 | safetensors / PyTorch | Modelo base sin cuantizar |
| Otros modelos zh-en de la familia OPUS-MT | no disponible | no disponible | zh, en o multilingue | cc-by-4.0 | variable | no disponible |

La comparativa detallada con alternativas como NLLB-200 o modelos de traduccion de mayor tamano no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Solo traduce en la direccion chino a ingles; no soporta en a zh ni otros pares de idiomas.
- Al ser un modelo de traduccion de la familia MarianNMT de tamano reducido, la calidad puede degradarse en dominios especializados, jerga tecnica y textos con estructura no convencional.
- Riesgo de alucinacion en traduccion: los modelos OPUS-MT pueden omitir, repetir o inventar contenido en frases largas o poco representadas en el corpus de entrenamiento.
- No hay informacion sobre la longitud maxima de contexto soportada en la model card; conviene segmentar textos largos en frases o parrafos.
- La cuantizacion int8 reduce la calidad en 0,46 puntos chrF respecto a float16 y ademas baja el throughput segun la medicion del autor, por lo que conviene seleccionar la precision segun el equilibrio calidad/espacio.
- No se documentan sesgos conocidos del modelo base en la informacion disponible.
- La licencia cc-by-4.0 permite uso comercial con atribucion; no se imponen restricciones adicionales en la model card.
- El repositorio tiene 0 descargas y 0 "likes" en el momento de redactar la ficha; no existe validacion comunitaria del artefacto publicado.
- La fecha de creacion (26 de diciembre de 2026) y la ausencia de documentacion adicional implican que el artefacto no ha sido probado fuera del entorno del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Younicorn/opus-mt-zh-en-CT2
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-zh-en
- Repositorio de CTranslate2: no disponible en la informacion proporcionada
- Paper o articulo tecnico asociado: no disponible en la informacion proporcionada
- Demos: no disponible en la informacion proporcionada
