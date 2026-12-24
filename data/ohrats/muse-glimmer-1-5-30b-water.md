# OhRats/Muse-Glimmer-1.5-30B-Water

## Resumen

OhRats/Muse-Glimmer-1.5-30B-Water es una coleccion de cuantizaciones del modelo multimodal `meta-models/Muse-Glimmer-1.5-30B`, desarrollada por OhRats Technologies y publicada en Hugging Face bajo licencia Apache 2.0. El pipeline declarado es image-text-to-text, por lo que el modelo base recibe imagenes y texto y genera texto. El repositorio ocupa 77,8 GB e incluye cuatro niveles de cuantizacion (`3.0b`, `3.9b`, `5.0b` y `6.0b`) generados con la tecnica propietaria Water Trellis2D.

La relevancia de esta publicacion reside en su metodo de cuantizacion: cada checkpoint se calibra con Fisher y se asigna con un unico multiplicador lagrangiano, buscando un equilibrio entre calidad y espacio de memoria. El autor reporta metricas medidias sobre un RTX 3090 con 2.046 tokens de WikiText-2 reservados para evaluacion, incluyendo Top-1, divergencia KL, VRAM a contexto de 1M y velocidad de decodificacion. Los mejores resultados llegan al 97,1% de Top-1 con un checkpoint de 21,2 GiB.

El modelo requiere el runtime Water del mismo autor para cargar y servir los pesos, lo que limita la portabilidad frente a formato GGUF o safetensors convencionales. El repositorio se creo el 21 de diciembre de 2026 y no registra descargas ni likes en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base multimodal image-text-to-text; se desconoce si es transformer denso, MoE o hibrido) |
| Parametros totales | No disponible de forma explicita; la nomenclatura "30B" del nombre sugiere aproximadamente 30.000 millones |
| Parametros activos | No disponible |
| Longitud de contexto | 1M tokens (mencionada como referencia para el calculo de VRAM con esquema K4V2) |
| Tipos de cuantizacion | Water Trellis2D en cuatro niveles: `3.0b`, `3.9b`, `5.0b` y `6.0b` (calibracion Fisher y multiplicador lagrangiano unico por checkpoint) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Checkpoints nativos del runtime Water (libreria `water`); no se indica soporte GGUF ni safetensors |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base `meta-models/Muse-Glimmer-1.5-30B`: la model card no detalla si se trata de un transformer denso, un MoE, un hibrido o un SSM, ni el numero de capas, cabezas de atencion o dimensiones ocultas. Tampoco se documentan los datos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF, DPO o cualquier otra etapa de alineamiento). El sufijo 30B del identificador y el tamano del repositorio (77,8 GB) son coherentes con un modelo de aproximadamente 30.000 millones de parametros, pero no se ha publicado el desglose exacto.

La innovacion tecnica documentada esta en la cuantizacion, no en la arquitectura del modelo. Water Trellis2D aplica calibracion Fisher para estimar la importancia de cada peso y asigna un unico multiplicador lagrangiano por checkpoint, en lugar de usar un esquema de cuantizacion uniforme. La evaluacion se realiza sobre 2.046 tokens de WikiText-2 no vistos, midiendo Top-1, divergencia KL y throughput en un RTX 3090. El autor ademas reporta que con decodificacion especulativa DFlash-2 sobre el mismo RTX 3090, los checkpoints `3.0b` y `3.9b` alcanzan 100 tok/s, casi duplicando su velocidad base (52 y 48 tok/s respectivamente).

## Capacidades

- Generacion de texto condicionada por imagen y texto, segun el pipeline image-text-to-text declarado.
- Razonamiento sobre contenido visual combinado con instrucciones textuales: no hay documentacion adicional sobre el tipo de tareas.
- Soporte de tool calling / function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: no documentadas; el campo de idiomas esta vacio.
- Contexto extendido hasta 1M tokens segun el calculo de VRAM, aunque no hay evaluacion publicada de calidad a esa longitud.
- Cuantizacion seleccionable por nivel de calidad y memoria: cuatro puntos en la frontera de Pareto.
- Decodificacion especulativa compatible (DFlash-2) segun las pruebas del autor.

## Casos de uso

- Analisis documental con imagenes y texto largo: con hasta 1M tokens de contexto teorico, el modelo puede recibir capturas, diagramas o escaneos junto a instrucciones extensas; el checkpoint `3.9b` ofrece 92,8% de Top-1 con 14,5 GiB de pesos, una combinacion razonable para servidores con 24 GB de VRAM.
- Prototipado de productos multimodal en entornos limitados: en un RTX 3090 de 24 GB, el checkpoint `3.0b` ocupa 11,8 GiB y alcanza 100 tok/s con DFlash-2, lo que permite iterar en aplicaciones de descripcion de imagenes, extraccion de datos de formularios o generacion de captions sin hardware dedicado de centro de datos.
- Evaluacion comparativa de tecnicas de cuantizacion: la publicacion sirve como referencia para investigadores que quieran reproducir la frontera Pareto entre tamano, calidad (Top-1, KL) y throughput medida en WikiText-2.
- Despliegue en pipeline de inicio a fin con control de presupuesto de VRAM: los cuatro niveles permiten elegir el punto de operacion segun la GPU disponible (15,9 GiB a 1M tokens en `3.0b`, 25,3 GiB en `6.0b`).
- Generacion de respuestas asistidas por imagen de baja latencia: combinando DFlash-2 con el checkpoint `3.9b` se obtienen 100 tok/s en RTX 3090, adecuado para interfaces interactivas.
- Banco de pruebas para integracion del runtime Water: el modelo permite validar el servidor HTTP del runtime (`water.serving.http_api`) y las librerias de cuantizacion del proyecto antes de llevarlo a otros modelos del catalogo.
- Investigacion sobre cuantizacion con calibracion Fisher y multiplicador lagrangiano: los cuatro checkpoints permiten analizar la curva de degradacion de Top-1 (88,4% -> 92,8% -> 94,5% -> 97,1%) frente al coste de memoria (11,8 -> 21,2 GiB).

## Benchmarks y rendimiento

Los datos publicados por el autor corresponden a evaluacion sobre 2.046 tokens reservados de WikiText-2, con VRAM medida a contexto de 1M con esquema K4V2 y throughput en RTX 3090:

| Cuantizacion | Tamano | VRAM @ 1M (K4V2) | Top-1 | KL | RTX 3090 (tok/s) | Con DFlash-2 |
|---|---:|---:|---:|---:|---:|---:|
| 3.0b | 11,8 GiB | 15,9 GiB | 88,4% | 0,093 | 52 | 100 |
| 3.9b | 14,5 GiB | 18,7 GiB | 92,8% | 0,036 | 48 | 100 |
| 5.0b | 18,1 GiB | 22,2 GiB | 94,5% | 0,016 | 28 | No disponible |
| 6.0b | 21,2 GiB | 25,3 GiB | 97,1% | 0,007 | 14 | No disponible |

La curva muestra una mejora de 8,7 puntos porcentuales de Top-1 y una reduccion de la divergencia KL de mas de un orden de magnitud al pasar de `3.0b` a `6.0b`, a cambio de casi duplicar el tamano en disco y reducir el throughput medido de 52 a 14 tok/s sin decodificacion especulativa. No hay resultados de MMLU, HumanEval, GSM8K ni otras tareas estandarizados en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia a contexto de 1M con K4V2: 15,9 GiB (`3.0b`), 18,7 GiB (`3.9b`), 22,2 GiB (`5.0b`) y 25,3 GiB (`6.0b`). Para contextos mas cortos el consumo de la cache KV sera proporcionalmente menor.
- GPU recomendadas: los checkpoints `3.0b` y `3.9b` caben en una RTX 3090 o RTX 4090 de 24 GB con contexto de 1M. `5.0b` entra ajustado en 24 GB. `6.0b` (25,3 GiB) supera los 24 GB dentro de ese contexto y necesita una GPU de centro de datos (A100 40 GB, H100) o reducir la longitud de contexto.
- Cabe en GPU de consumo: si, en RTX 3090 y RTX 4090 para los tres niveles inferiores, segun las mediciones del autor sobre RTX 3090.
- Opciones de despliegue: el autor exige el runtime Water (Python, `pip install -e .` desde el repositorio GitHub) con el servidor `water.serving.http_api`. No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI.
- Throughput medido: 100 tok/s con DFlash-2 en RTX 3090 para `3.0b` y `3.9b`; 52/48 tok/s sin especulacion. Latencia absoluta no publicada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formatos | Rendimiento publicado |
|---|---|---|---|---|---|
| OhRats/Muse-Glimmer-1.5-30B-Water | ~30B (nomenclatura) | 1M (segun calculo VRAM) | Apache 2.0 | Water | Top-1 88,4-97,1% en WikiText-2 (2.046 tokens) |
| meta-models/Muse-Glimmer-1.5-30B (base) | No disponible | No disponible | No disponible | No disponible | No documentado en la informacion disponible |
| Alternativas multimodales de ~30B (p. ej. modelos tipo Qwen-VL, LLaVA, Llama-3.2-Vision) | 30-32B tipicamente | 8k-128k en general | Varía (Apache 2.0, Llama, etc.) | GGUF, safetensors, AWQ, EXL2 | Datos no disponibles en la informacion proporcionada para esta ficha |

La unica comparacion solida que se puede hacer con los datos escritos es frente al propio modelo base sin cuantizar: se desconoce su Top-1 de referencia en el mismo conjunto de 2.046 tokens, por lo que no se puede cuantificar la perdida exacta de la cuantizacion en terminos absolutos, aunque la KL declarada (0,007 en `6.0b`) sugiere una desviacion muy baja frente a la distribucion original.

## Limitaciones y advertencias

- Informacion muy limitada: la model card no documenta arquitectura, datos de entrenamiento, idiomas, sesgos ni licencia del modelo base, por lo que no se puede garantizar su comportamiento fuera de los benchmarks publicados.
- Dependencia de runtime propietario: cargar los checkpoints requiere el runtime Water de OhRats Technologies y su instalacion desde GitHub; no hay versiones GGUF ni safetensors y la integracion con vLLM, llama.cpp u Ollama no esta soportada.
- Cobertura de benchmarks reducida: solo se reportan Top-1 y KL sobre 2.046 tokens de WikiText-2. No hay evaluaciones de tareas en las que el pipeline image-text-to-text suele usarse (VQA, OCR, grounding), ni de capacidades en espanol u otros idiomas.
- Riesgo de alucinacion: sin datos sobre alineamiento (RLHF, DPO) ni evaluaciones de veracidad, no se puede acotar el riesgo de alucinaciones en produccion.
- Contexto de 1M no evaluado: la cifra de 1M aparece asociada al calculo de VRAM con K4V2, sin resultados publicados de calidad a esa longitud; usar contextos tan amplios aumenta el riesgo de degradacion.
- Licencia: el repositorio se distribuye con Apache 2.0, pero la licencia del modelo base `meta-models/Muse-Glimmer-1.5-30B` no se declara, lo que puede afectar al uso comercial de los derivados.
- Uso comercial en produccion: al ser una cuantizacion de una publicacion reciente (diciembre de 2026) sin descargas ni comunidad que la valide, no hay evidencia independiente del rendimiento reportado por el autor.
- La calibracion Fisher se ha evaluado sobre WikiText-2 en ingles; el rendimiento en otros dominios (codigo, conversacion, multilingue) puede ser inferior al reportado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OhRats/Muse-Glimmer-1.5-30B-Water
- Runtime Water en GitHub: https://github.com/OhRats-Technologies/water
- Modelo base: meta-models/Muse-Glimmer-1.5-30B (usado como referencia en las etiquetas; no se dispone de enlace directo en la informacion proporcionada)
- Imagen de frontera Pareto referenciada en la model card: `pareto.png` dentro del repositorio de Hugging Face
- No se han encontrado papers, blogs, repos adicionales ni demos en la informacion proporcionada.
