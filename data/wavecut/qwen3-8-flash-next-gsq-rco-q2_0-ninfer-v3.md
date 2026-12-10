# WaveCut/Qwen3.8-Flash-Next-GSQ-RCO-Q2_0-NInfer-v3

## Resumen

Qwen3.8-Flash-Next GSQ-RCO Q2_0 NInfer v3 es un artefacto de inferencia cuantizado del modelo Qwen3.8-Flash-Next, un transformer de mezcla de expertos (MoE) de 125.000 millones de parametros con unos 6.000 millones de parametros activos por token. Lo publica WaveCut sobre el GGUF original de ISTA-DASLab, y esta empaquetado en el formato propietario `.ninfer` que consume el motor NInfer (rama `master` de iamwavecut/ninfer-all). El objetivo es ejecutar un modelo de escala frontier en GPU de consumo con un presupuesto de VRAM ajustado: el fichero ocupa 38,23 GiB y emplea 2,40 bits por peso de media sobre los pesos del transformer.

La relevancia del artefacto no esta en el modelo base sino en la cadena de cuantizacion: conserva los bloques ggml de cada tensor byte a byte (salvo las proyecciones de hiper-conexion, requantizadas de BF16 a Q8_0) y deja que el motor multiplique los bloques en sitio, evitando el coste de descompresion de los formatos con tabla de busqueda. Incorpora ademas el bloque MTP, el borrador especulativo DFlash2 de incoai en Q4_0 (339 MB) y la torre de vision en BF16 (0,9 GB), de modo que un unico fichero cubre texto, imagen y video.

El modelo esta pensado para estaciones de trabajo con RTX 3090, RTX 4090, RTX 5090 o RTX Pro 6000, y requiere una compilacion concreta de NInfer (desde el commit `5395ec30b`); las versiones estandar del motor rechazan estos ficheros. La licencia es la Qwen Community License 1.0, con las restricciones comerciales habituales de la familia Qwen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida: 48 capas, 512 expertos enrutados por capa (10 activos por token), 36 capas Gated DeltaNet y 12 capas de atencion dispersa (QSA) |
| Parametros totales | 125.000 millones (aproximado, segun model card) |
| Parametros activos | ~6.000 millones |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_0 (expertos enrutados), Q2_0 a Q6_K por tensor en expertos compartidos y capas GDN/QSA, Q5_K en cabeza de salida, Q3_K en tabla de tokens, BF16 en router, Q8_0 en proyecciones de hiper-conexion, BF16/FP32 en normas y controles GDN, BF16 en torre de vision, Q4_0 en borrador DFlash2; media de 2,40 bits por peso |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-license-1.0 |
| Formato de pesos | `.ninfer` (artefacto unico de 41.048.606.208 bytes / 38,23 GiB); derivado de GGUF |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-Flash-Next combina dos mecanismos de atencion en una pila de 48 capas: 36 capas Gated DeltaNet (familia de modelos de estado recurrente con decaimiento) y 12 capas de atencion dispersa QSA. La capa MoE intercala 512 expertos enrutados por capa con 10 activos por token, mas expertos compartidos, lo que da la relacion 125B/6B. La torre de vision es la de Qwen3.5/3.6, con 27 bloques de ancho 1152 que fusionan parches 2x2 sobre las 2.560 dimensiones del modelo de texto, e incluye preprocesadores de imagen y video.

El artefacto no documenta el entrenamiento del modelo base (numero de tokens, composicion del dataset, RLHF/DPO), solo la conversion. La innovacion tecnica esta en la representacion: cada tensor mantiene los bloques ggml del GGUF original y el motor los multiplica en sitio, con los expertos almacenados en orden major de experto para que cada uno sea un rango contiguo de bytes. Se anaden decodificacion especulativa con el borrador DFlash2 (cinco capas de ventana deslizante de ancho 2.560 que redactan desde los estados ocultos del propio modelo) y una tabla de n-gramas externa referenciada por hash SHA-256, publicada aparte e intercambiable por tablas de igual geometria, como la tabla FP8 de Edge0.

## Capacidades

- Generacion de texto y razonamiento multi-paso sobre contexto largo, con decodificacion especulativa integrada.
- Procesamiento de imagen y video mediante la torre de vision BF16 incluida en el mismo fichero.
- Generacion de codigo y matematicas (capacidades heredadas del modelo base Qwen3.8-Flash-Next; sin benchmarks publicados en este artefacto).
- Salida estructurada soportada por el motor NInfer.
- Hasta ocho peticiones concurrentes con reutilizacion de prefijo de prompt.
- Tabla de n-gramas externa para sesgo de decodificacion sobre dominios concretos.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling y uso como agente: no documentado explicitamente en la model card del artefacto.

## Casos de uso

- Despliegue local de un modelo de 125B en una unica RTX 5090 o RTX Pro 6000: el artefacto de 38,23 GiB con 6B activos permite servir el modelo en una estacion de trabajo sin cluster, usando NInfer con hasta ocho peticiones concurrentes.
- Asistente de codigo en estacion local: la ventana de contexto larga y la reutilizacion de prefijo de prompt de NInfer permiten mantener el repositorio como prefijo cacheado y responder consultas sobre el codigo sin reenviar el contexto completo en cada turno.
- Analisis de documentos con imagenes: la torre de vision integrada procesa capturas, diagramas y fotogramas de video junto al texto, util para extraccion de datos de informes escaneados o revision de interfaces.
- Procesamiento por lotes sensible a la privacidad: al ejecutarse en hardware propio, permite clasificar y resumir documentacion interna sin enviar datos a APIs externas, con la salvedad de la licencia Qwen para uso comercial.
- Decodificacion especulativa para agentes interactivos: el borrador DFlash2 reduce la latencia por token en flujos de varios pasos donde el tiempo de respuesta es critico, con la posibilidad de desactivarlo mediante el flag `--spec`.
- Ajuste de sesgo de dominio con tabla de n-gramas: sustituir la tabla por una especifica (por ejemplo, la FP8 de Edge0, que mejora la perplejidad de 2,542153 a 2,531971 en los primeros 40 KB de WikiText con KV INT8) para adaptar la decodificacion a jerga tecnica o legal.
- Investigacion sobre cuantizacion extrema: el artefacto sirve como referencia reproducible para estudiar el impacto de 2,40 bits por peso en un MoE de 125B con expertos contiguos y multiplicacion en sitio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato numerico es la perplejidad sobre los primeros 40 KB de WikiText con KV en INT8: 2,542153 con la tabla de n-gramas propia y 2,531971 con la tabla FP8 de Edge0.

## Requisitos de hardware

- VRAM estimada: el fichero pesa 38,23 GiB; se necesita espacio adicional para cache KV (INT8 documentado) y estados de activacion, por lo que 48 GB es el minimo practico y 64-96 GB da margen para contexto largo y concurrencia.
- GPU recomendadas por el autor: RTX 3090 (24 GB, insuficiente para el fichero completo sin offload), RTX 4090, RTX 5090 (32 GB, ajustado), RTX Pro 6000 (96 GB, holgado).
- GPU de consumo: si, en RTX 5090 o RTX Pro 6000; en RTX 3090/4090 requiere descarga de expertos a host, lo que penaliza el throughput.
- Despliegue: exclusivamente NInfer (rama `master` de iamwavecut/ninfer-all desde el commit `5395ec30b`); no es compatible con llama.cpp, vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles; la model card solo indica soporte de hasta ocho peticiones concurrentes y reutilizacion de prefijo de prompt.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|---|
| Qwen3.8-Flash-Next GSQ-RCO Q2_0 NInfer v3 (este) | 125B | ~6B | no disponible | `.ninfer` | Qwen Community 1.0 | Vision, MTP, DFlash2; solo NInfer |
| ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF (base) | 125B | ~6B | no disponible | GGUF | Qwen Community 1.0 | Mismo esquema de cuantizacion, sin empaquetado NInfer |
| incoai/Qwen3.8-Flash-Next-DFlash2 | no disponible | no disponible | no disponible | safetensors/GGUF | no disponible | Borrador especulativo, no modelo completo |

## Limitaciones y advertencias

- Dependencia estricta de una compilacion concreta de NInfer: las versiones estandar del motor rechazan el fichero; cualquier actualizacion puede romper la compatibilidad.
- La cuantizacion a 2,40 bits por peso degrada la calidad frente al modelo en BF16; no hay evaluaciones publicadas que cuantifiquen esa perdida mas alla de la perplejidad en WikiText.
- La tabla de n-gramas no esta incluida en el fichero y debe descargarse por separado; sin ella el modelo no opera con el sesgo de decodificacion previsto.
- La licencia Qwen Community 1.0 impone restricciones al uso comercial que deben revisarse antes de desplegar en produccion.
- Riesgo de alucinacion propio de un modelo de lenguaje de gran escala, agravado por la cuantizacion agresiva en los expertos enrutados.
- Idiomas soportados no documentados en el artefacto; no se puede garantizar calidad fuera de los idiomas del modelo base.
- Longitud de contexto no especificada en la informacion disponible.
- El autor solicita patrocinio para costear las GPU de desarrollo, lo que indica un proyecto mantenido por una sola persona: riesgo de continuidad y de soporte a largo plazo.
- El repositorio incluye contenido promocional de patrocinio en la model card; no afecta al funcionamiento pero conviene tenerlo en cuenta al citar la fuente.

## Enlaces

- [Hugging Face: WaveCut/Qwen3.8-Flash-Next-GSQ-RCO-Q2_0-NInfer-v3](https://huggingface.co/WaveCut/Qwen3.8-Flash-Next-GSQ-RCO-Q2_0-NInfer-v3)
- [Modelo base GGUF: ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF](https://huggingface.co/ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF)
- [Motor NInfer: github.com/Neroued/ninfer](https://github.com/Neroued/ninfer)
- [NInfer-all: github.com/iamwavecut/ninfer-all](https://github.com/iamwavecut/ninfer-all)
- [Commit de referencia 5395ec30b](https://github.com/iamwavecut/ninfer-all/commit/5395ec30ba5653914ac59d265102414712a8721d)
- [Commit 57395b20b (soporte de tablas de n-gramas intercambiables)](https://github.com/iamwavecut/ninfer-all/commit/57395b20b4ee9c4ac792146d82ffac6b28396a9b)
- [Tabla de n-gramas: WaveCut/Qwen3.8-Flash-Next-ngram-table-NInfer-v3](https://huggingface.co/WaveCut/Qwen3.8-Flash-Next-ngram-table-NInfer-v3)
- [Tabla FP8 de Edge0](https://huggingface.co/WaveCut/Edge0-ngram-table-FP8-NInfer-v3)
- [Borrador DFlash2: incoai/Qwen3.8-Flash-Next-DFlash2](https://huggingface.co/incoai/Qwen3.8-Flash-Next-DFlash2)
- [DFlash2 en GGUF: nazeshinjite/Qwen3.8-Flash-Next-DFlash2-GGUF](https://huggingface.co/nazeshinjite/Qwen3.8-Flash-Next-DFlash2-GGUF)
- [Paper arXiv:2604.18556](https://arxiv.org/abs/2604.18556)
- [Paper arXiv:2605.00649](https://arxiv.org/abs/2605.00649)
- [Contacto del autor](https://selit.ski/#contact)
