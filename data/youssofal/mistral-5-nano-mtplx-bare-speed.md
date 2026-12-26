# Youssofal/Mistral-5-Nano-MTPLX-Bare-Speed

## Resumen

Mistral 5 Nano MTPLX Bare Speed es un empaquetado cuantizado a 4 bits en formato MLX del modelo Mistral 5 Nano de Mistral AI, publicado por el usuario Youssofal bajo el identificador Youssofal/Mistral-5-Nano-MTPLX-Bare-Speed. Deriva del modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview, un transformer de mezcla de expertos (MoE) con 95.200 millones de parámetros totales y 6.700 millones activos por token, pretrenado junto a NVIDIA y con una ventana de contexto de 1.048.576 tokens (1 millón). El pack incluye vision (image-text-to-text), atencion cuantizada a 4 bits con los expertos originales de Mistral y decodificacion especulativa mediante prediccion multi-token (MTP).

El problema que resuelve es la ejecucion local de un modelo de 95B en Macs con Apple Silicon de memoria limitada: el repositorio ocupa 56,54 GB y MTPLX lo carga total o parcialmente en memoria unificada en chips M3, M4 y M5 con 36 GB o mas, leyendo del SSD los expertos que no caben por debajo de 96 GB. Es relevante ahora porque ofrece un modelo frontera para codigo, agentes y vision en hardware de escritorio sin GPU dedicada, integrado con clientes como Claude Code, Codex, OpenCode, Pi y Hermes.

La ficha describe el pack cuantizado, no los pesos originales de Mistral, y todos los datos de rendimiento y calidad provienen de la model card del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), cuantizado a 4 bits en formato MLX; incluye vision (image-text-to-text) |
| Parametros totales | 95.2 mil millones (95.2B) |
| Parametros activos | 6.7 mil millones (6.7B) por token |
| Longitud de contexto | 1.048.576 tokens (1 millón); reducida a 155.648 / 212.992 / 258.048 tokens segun memoria disponible (36 / 48 / 64 GB) |
| Tipos de cuantizacion | 4-bit (mxfp4, atencion y capas densas a 4 bits, con Hadamard); existen packs alternativos en 8-bit (Optimized Speed) y FP16 para M1/M2 |
| Idiomas soportados | 50 idiomas: en, fr, de, es, pt, it, ja, ko, ru, zh, ar, fa, id, ms, ne, pl, ro, sr, sv, tr, uk, vi, hi, bn, bg, hr, cs, da, nl, et, fi, el, hu, ga, lv, lt, mt, sk, sl, th, he, ta, te, kn, ml, mr, gu, ur, or |
| Licencia | mistral-5-ecosystem-open-weight-license (etiquetada como "other") |
| Formato de pesos | safetensors (MLX, libreria mtplx) |
| Tamano del repositorio | 56.54 GB |
| Libreria | mtplx |
| Modelo base | mistralai/NemoChonk-Nano-95B-A7B-Preview (relacion: quantized) |
| Requisitos de sistema | macOS 14 o posterior, MTPLX 3.2 o posterior, Apple Silicon M3/M4/M5 desde 36 GB (M1/M2 requieren packs FP16) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer de mezcla de expertos: 95.200 millones de parametros en total con 6.700 millones activados por token, y 512 expertos por capa segun los datos de ejecucion parcial de la model card (con 36 GB se mantienen en memoria 163 de 512 expertos por capa; con 48 GB, 263 de 512; con 64 GB, 398 de 512). El modelo base fue pretrenado por Mistral junto a NVIDIA segun la informacion del autor, con soporte multimodal de imagen y texto y una ventana de contexto de un millon de tokens.

Este pack concreto cuantiza a 4 bits (mxfp4) la atencion y las capas densas, conserva los expertos originales de Mistral y aplica descuantizacion con transformada de Hadamard. Incorpora prediccion multi-token (MTP) que permite decodificacion especulativa en MTPLX. La model card no indica el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base uso RLHF o DPO; tampoco detalla innovaciones de atencion lineal u otras tecnicas fuera del MTP. La cuantizacion introduce una divergencia medible frente a los pesos originales en 32 bits: KL media de 0,0314 y coincidencia del token mas probable (top-1) del 93,2 %, frente a 0,0059 y 97,2 % del pack Optimized Speed en 8 bits.

## Capacidades

- Generacion de texto y chat multi-turno con contexto de hasta 1.048.576 tokens cuando el modelo reside completo en memoria.
- Razonamiento con niveles de esfuerzo configurables: low, high (por defecto) y xhigh ("max" segun Mistral).
- Capacidades de codigo, orientadas a asistentes de programacion (integracion con Claude Code, Codex, OpenCode, Pi, Hermes).
- Modalidad vision: entrada de imagen y texto (pipeline image-text-to-text).
- Llamada a herramientas (tool calling) y uso en agentes con razonamiento multi-paso, segun los tags y la descripcion del autor.
- Soporte multilingue en 50 idiomas, incluidos espanol, ingles, frances, aleman, portugues, italiano, arabe, hindi, chino, japones, coreano y coreano, entre otros.
- Decodificacion especulativa mediante prediccion multi-token (MTP) para acelerar la generacion.
- Servicio compatible con APIs de OpenAI y Anthropic en 127.0.0.1:8000 mediante `mtplx serve`.
- Muestreo por defecto del autor: temperature 1.0, top-p 1.0, min-p 0.005.

## Casos de uso

- Asistente de programacion local en Mac: el modelo puede atender peticiones de codigo en Claude Code u OpenCode con 1 M de contexto, lo que permite cargar repositorios completos y conversaciones largas sin salir del portatil.
- Agentes autonomos multi-paso: con tool calling y ventana de 1 millon de tokens, un agente puede mantener estado a lo largo de tareas largas (refactorizaciones, investigacion, generacion de informes) en 96 GB de memoria unificada.
- Atencion al cliente en 50 idiomas: el contexto largo permite gestionar historiales extensos y documentacion de producto, y la diversidad de idiomas cubre espanol, ingles, arabe, hindi y decenas mas.
- Analisis de documentos e imagenes: el soporte image-text-to-text permite describir capturas, diagramas o documentos escaneados junto con texto, util en extraccion de informacion y generacion de resumenes.
- Servidor local compatible con OpenAI/Anthropic: `mtplx serve` expone la modelo en una API local, lo que permite sustituir llamadas a la nube en pipelines internos de desarrollo, prototipado y pruebas sin coste por token.
- Procesamiento de contexto muy largo: informes tecnicos, bases de codigo, logs extensos o libros completos caben en 1.048.576 tokens con el modelo cargado en 96 GB o mas.
- Prototipado de agentes de investigacion en escritorio: la combinacion de MTP para velocidad de generacion (hasta 135 tokens/s medidos) y memoria unificada permite iterar rapido sin GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card solo aporta metricas de calidad frente a los pesos originales y de velocidad en hardware concreto:

| Metrica | Resultado |
|---|---|
| KL media frente a pesos originales (32 bits, 8.192 posiciones) | 0.0314 |
| Coincidencia top-1 ("same first word") | 93.2% |
| Velocidad en M5 Max 128 GB, respuesta larga (19.142 tokens tras prompt de 18.822) | 135 tokens/s generacion, 2.338 tokens/s lectura de prompt |
| Pregunta de codigo tras 4.000 tokens | 101 tokens/s generacion, 1.632 tokens/s lectura |
| Pregunta de chat tras 4.000 tokens | 74 tokens/s generacion, 1.338 tokens/s lectura |
| Modelo cargado completo en memoria (M5 Max limitado a 36/48/64 GB) | 72 tokens/s de referencia frente a 30 / 49 / 54 tokens/s con lectura parcial desde SSD |
| Con 36 GB de memoria | ~45% de la velocidad completa, contexto maximo 155.648 tokens |
| Con 48 GB de memoria | ~65% de la velocidad completa, contexto maximo 212.992 tokens |
| Con 64 GB de memoria | ~75% de la velocidad completa, contexto maximo 258.048 tokens |
| Con 96 GB o mas | 100% de velocidad, contexto completo de 1.048.576 tokens |

Comparativa de calidad del pack frente a las otras variantes del mismo autor (referencia de calidad del propio repositorio):

| Pack | Tamano | Atencion y capas densas | KL media | Top-1 |
|---|---|---|---|---|
| Bare Speed (este pack) | 56,54 GB | 4-bit | 0.0314 | 93,2% |
| Optimized Speed | 59,30 GB | 8-bit | 0.0059 | 97,2% |
| Optimized Quality | no disponible (la model card se corta) | no disponible | no disponible | no disponible |

## Requisitos de hardware

- Memoria: 36 GB minimo en Apple Silicon M3, M4 o M5; con 36, 48 o 64 GB parte de los expertos se lee desde el SSD. Con 96 GB o mas el modelo cabe completo en memoria. M1 y M2 no soportan este pack y requieren las variantes FP16 (las de 64 GB, parcialmente desde SSD).
- GPU recomendadas: Apple Silicon M3, M4 y M5; la medicion oficial usa un MacBook Pro con M5 Max y 128 GB de memoria. Los tags mencionan MacBook Pro y Mac Studio.
- Marcas de la model card: no cabe en Macs con menos de 36 GB; MTPLX ofrece modelos mas pequenos en ese caso.
- Opciones de despliegue: aplicacion MTPLX (mtplx.com) o CLI: `brew install youssofal/mtplx/mtplx` y `mtplx start claude-code --model Youssofal/Mistral-5-Nano-MTPLX-Bare-Speed`; tambien `pip install mtplx`. Para otros programas: `mtplx serve --model Youssofal/Mistral-5-Nano-MTPLX-Bare-Speed`, que expone APIs OpenAI y Anthropic en 127.0.0.1:8000. No es compatible con vLLM, llama.cpp, Ollama ni TGI por estar en formato MLX/mtplx.
- Latencia y throughput: en M5 Max 128 GB, 135 tokens/s en respuesta larga (con descenso de 148 a 119 tokens/s por calentamiento), 101 tokens/s en la prueba de codigo y 74 tokens/s en chat. Lectura de prompt entre 1.338 y 2.338 tokens/s. Con memoria insuficiente la velocidad baja aproximadamente al 45% (36 GB), 65% (48 GB) y 75% (64 GB).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mistral 5 Nano MTPLX Bare Speed (este) | 95.2B totales / 6.7B activos | 1.048.576 tokens (reducido segun memoria) | MLX 4 bits (safetensors) | mistral-5-ecosystem-open-weight-license | Hugging Face + MTPLX, Macs M3/M4/M5 >= 36 GB |
| Mistral 5 Nano MTPLX Optimized Speed (mismo autor) | 95.2B totales / 6.7B activos | 1.048.576 tokens | MLX 8 bits (59,30 GB) | misma | Hugging Face |
| Mistral 5 Nano MTPLX Optimized Quality (mismo autor) | 95.2B totales / 6.7B activos | 1.048.576 tokens | MLX (tamano no disponible) | misma | Hugging Face |
| NemoChonk-Nano-95B-A7B-Preview (modelo base de Mistral) | 95.2B totales / 6.7B activos | 1.048.576 tokens | Pesos originales (no disponible el detalle) | mistral-5-ecosystem-open-weight-license | Hugging Face (mistralai) |

No se dispone de comparativas con modelos de otros fabricantes ni de cifras de rendimiento frente a ellos en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 4 bits degrada la fidelidad: KL media de 0,0314 y coincidencia top-1 del 93,2 %, peor que el pack Optimized Speed en 8 bits (0,0059 y 97,2 %). Para tareas sensibles a la precision conviene el pack de 8 bits.
- Con menos de 96 GB la ventana de contexto se ve limitada por la memoria disponible (155.648 tokens con 36 GB, 212.992 con 48 GB, 258.048 con 64 GB), aunque el modelo base soporte 1 millon.
- La lectura parcial de expertos desde el SSD reduce la velocidad al 45-75 % y anade dependencia del rendimiento de almacenamiento; la model card indica que no se ha medido en Macs reales de 36, 48 o 64 GB (se simulo limitando un M5 Max).
- Exclusivo para macOS 14 o posterior con Apple Silicon M3/M4/M5 y MTPLX 3.2; no funciona en M1/M2 con este pack, ni en GPUs NVIDIA, AMD, Linux o Windows con esta libreria.
- Licencia "mistral-5-ecosystem-open-weight-license" (etiquetada como "other"): las condiciones concretas de uso comercial y redistribucion no estan disponibles en la informacion proporcionada; revisar LICENSE.md antes de desplegar.
- Riesgo de alucinacion inherente a modelos de lenguaje: la model card no reporta evaluaciones de veracidad ni benchmarks estandar que permitan cuantificarlo.
- La model card no documenta sesgos, datos de entrenamiento, composicion del corpus ni procesos de alineacion (RLHF/DPO), por lo que no se puede evaluar el comportamiento etico ni los sesgos conocidos.
- Repositorio con 0 descargas y 0 likes en el momento de la ficha: es un empaquetado de terceros, no oficial de Mistral, sin validacion de la comunidad; el recuento de parametros no esta verificado por el autor.
- El archivo de la model card esta truncado (la seccion "Quality" se corta en "Optimized Quali"), por lo que faltan datos de la variante Optimized Quality y del resto de la tabla.
- La interfaz de imagen no tiene evaluaciones publicadas ni detalles de resolucion o formato soportado en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Youssofal/Mistral-5-Nano-MTPLX-Bare-Speed
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Variante Optimized Speed: https://huggingface.co/Youssofal/Mistral-5-Nano-MTPLX-Optimized-Speed
- Variante Optimized Quality: https://huggingface.co/Youssofal/Mistral-5-Nano-MTPLX-Optimized-Quality
- Variante Optimized Speed FP16: https://huggingface.co/Youssofal/Mistral-5-Nano-MTPLX-Optimized-Speed-FP16
- Variante Bare Speed FP16: https://huggingface.co/Youssofal/Mistral-5-Nano-MTPLX-Bare-Speed-FP16
- Variante Optimized Quality FP16: https://huggingface.co/Youssofal/Mistral-5-Nano-MTPLX-Optimized-Quality-FP16
- Sitio de MTPLX: https://mtplx.com
- Licencia: LICENSE.md en el repositorio de Hugging Face (enlace directo no disponible)
