# sister-software/mailwoman-cjk

## Resumen

Mailwoman CJK es un modelo neuronal de etiquetado de secuencias (token classification) especializado en el análisis y descomposición de direcciones postales en japonés, coreano y chino. Lo desarrolla sister-software como parte de la familia Mailwoman, un conjunto de herramientas open source para análisis de direcciones y geocodificación, y en esta variante cubre el denominado "character-path" del proyecto: un único grafo ONNX con vocabulario sellado de 4.451 caracteres y una cabeza BIO de 49 etiquetas.

El problema que resuelve es la extracción estructurada de componentes de dirección (prefectura, municipio, distrito, bloque, número de edificio, etc.) a partir de texto libre no normalizado, algo especialmente complejo en escrituras CJK donde no existen delimitadores como espacios. El modelo devuelve campos jerárquicos como `prefecture`, `municipality`, `district`, `block` y `house_number`, lo que facilita tareas de geocodificación, validación de envíos y normalización de registros.

Con 7,5 millones de parámetros, 96 unidades máximas de entrada y una arquitectura Transformer encoder compacta, está pensado para ejecutarse en Node.js vía `onnxruntime-node` (paquete npm `@mailwoman/neural-weights-cjk`) o en entornos ligeros. Su relevancia actual radica en ofrecer un parser de direcciones CJK ligero, sin tokenizador SentencePiece y con Inferencia en ONNX opset 18, integrable en pipelines de logística, comercio electrónico o geocodificación a escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (h=384, 4 capas, 6 cabezas, ffn=1536, embedding de caracteres de 64 dimensiones) |
| Parametros totales | 7.551.857 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 96 unidades máximas (cada unidad es un punto de código Unicode con ventana de contexto de ±3 caracteres) |
| Tipos de cuantizacion | No disponible (pesos en fp32: 29,8 MiB) |
| Idiomas soportados | Japonés (ja), coreano (ko), chino (zh) |
| Licencia | AGPL-3.0-only OR LicenseRef-Commercial |
| Formato de pesos | ONNX (opset 18), grafo `v0.0.3` (`v8-cjk-regs`, step 8.000) |

Otros datos técnicos relevantes: vocabulario de 4.451 caracteres (`char-vocab.json`, con `<pad>`=0 y `<unk>`=1), salida de logits `batch × sequence × 49` (etiquetas BIO `stage3-cjk`), precisión fp32, MD5 del modelo `a876d99a1ce90faf1b3be5ab17ada97b`, MD5 del vocabulario `0fa613bcf93677f129e08f993bdf02c2`, semilla 42.

## Arquitectura y entrenamiento

El modelo es un Transformer encoder pequeño (4 capas, 384 dimensiones de oculto, 6 cabezas de atención, FFN de 1.536) que trabaja a nivel de carácter: el encoder emite una unidad por cada punto de código Unicode y construye una ventana de contexto de ±3 caracteres sobre `char-vocab.json`. Las entradas del grafo son `char_ids` (`int64`, `batch × sequence × 7`) y `attention_mask` (`int64`, `batch × sequence`), y la salida es `logits` (`batch × sequence × 49`). No emplea tokenizador SentencePiece ni subword, lo que simplifica el despliegue.

El entrenamiento se realizó desde cero (`v8-cjk-regs`, semilla 42, 8.000 pasos, batch 256, bf16, schedule coseno) sobre datos sintéticos rendidos de registros reales:

- 2.000.000 filas japonesas de Overture Maps en cinco registros (forma postal, chōme arábigo, número compacto plegado, forma con designador y lectura kana del municipio).
- 2.000.000 filas coreanas del registro nacional de direcciones por nombre de vía (주소DB) en siete registros (oficial, con nombre de edificio, sin 동, código postal primero, región corta, sin espacios y forma de número de lote).
- 2.000.000 filas taiwanesas de Overture Maps en cinco registros (oficial, sin 村里, espaciado, sin 縣市 y con unidad de piso).
- 1.666.000 direcciones comerciales tipadas de tres registros gubernamentales (permisos coreanos, empresas taiwanesas, números corporativos japoneses), alineadas contra cada registro antes del entrenamiento.
- 126 filas chinas de unidades organizativas.

El conjunto de etiquetas amplía las etiquetas latinas `stage3` con niveles japoneses (`prefecture`, `municipality`, `district`, `block`, `sub_block`, `building_number`, `building_name`) y la escalera organizativa china (`locality_unit`). Las direcciones coreanas y taiwanesas reutilizan las etiquetas BIO existentes: 시/도 y 縣市 map a `region`, 시군구 y 鄉鎮市區 a `subregion`, 읍면동/리 y 村里 a `dependent_locality`, nombres de calle a `street`, números de edificio a `house_number` y pisos/subnúmeros a `unit`.

## Capacidades

- Análisis y descomposición de direcciones postales en japonés, coreano y chino (y direcciones taiwanesas) en campos estructurados.
- Etiquetado de secuencias BIO con 49 etiquetas que cubren desde nivel de prefectura/región hasta número de edificio y unidad.
- Manejo de múltiples "registros" o variantes de escritura: dirección oficial, sin espacios, con nombre de edificio, código postal primero, forma kana, número de lote, etc.
- Extracción de `locality_unit` para unidades organizativas en direcciones chinas.
- Inferencia en ONNX Runtime sin dependencia de tokenizador SentencePiece.
- Ejecución ligera en Node.js mediante `onnxruntime-node`, pensada para integrarse en servicios backend.
- No incorpora generación de texto, razonamiento general ni capacidades multimodales; es un clasificador de secuencias.
- No hay tool calling ni soporte de agentes en la model card.

## Casos de uso

- Validación y normalización de direcciones en plataformas de comercio electrónico: el parser devuelve prefecture/municipality/district/block/house_number de una dirección japonesa o taiwanesa escrita por el usuario, permitiendo completar formularios y detectar campos faltantes antes de generar una etiqueta de envío.
- Geocodificación previa a la consulta a un geocodificador: separar la dirección en componentes jerárquicos reduce ambigüedad cuando se busca la coordenada en una API de mapas, como se integra en el geocodificador completo en `earth.mailwoman.post`.
- Integración en carteras logísticas coreanas basadas en 주소DB: el modelo reconoce formas con nombre de edificio, sin 동, con código postal primero y con número de lote, lo que permite unificar direcciones heterogéneas de distintos operadores.
- Servicio backend en Node.js sin stack Python: el paquete npm `@mailwoman/neural-weights-cjk` + `@mailwoman/neural` permite añadir análisis de direcciones a una aplicación Express/Next sin levantar un servidor de inferencia separado.
- Limpieza de datasets de direcciones procedentes de Overture Maps o registros gubernamentales: aplicar el modelo a columnas de texto para separar campos o medir la calidad de los datos antes de ingestarlos en una base geoespacial.
- Verificación de identidad y formularios de registro de empresas: el set de etiquetas incluye `building_name` y `locality_unit`, útil para extraer la dirección de registros mercantiles japoneses, taiwaneses y coreanos en pipelines documentales.
- Demo interactiva en navegador: el espacio de Hugging Face ofrece una demo de solo parseo para probar direcciones CJK antes de decidir la integración en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona una métrica `accuracy` en los metadatos y un "evaluation board", pero la información disponible se interrumpe antes de ofrecer cifras concretas, por lo que no se reproducen valores numéricos.

## Requisitos de hardware

- Modelo muy pequeño (7,55 M de parámetros, 29,8 MiB en fp32): la inferencia puede realizarse en CPU sin GPU dedicada con latencia baja por dirección, al operar sobre secuencias de hasta 96 unidades.
- VRAM estimada para GPU: inferior a 1 GB considerando pesos y activaciones de batch pequeño; no se publican mediciones exactas.
- Cabe holgadamente en cualquier GPU de consumo (GTX 10xx, RTX 20xx/30xx/40xx, incluso iGPUs con soporte ONNX), aunque no es necesario un acelerador para el rendimiento habitual.
- Despliegue previsto: Node.js con `onnxruntime-node` a través de `@mailwoman/neural`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, dado que no es un modelo generativo.
- Latencia y throughput: no disponibles. Al ser un encoder de 4 capas sobre 96 unidades, se espera una latencia de milisegundos por petición en CPU moderna, pero no se aportan medidas oficiales.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mailwoman CJK (`sister-software/mailwoman-cjk`) | 7,55 M | 96 unidades | ja, ko, zh | AGPL-3.0-only o comercial | Hugging Face + npm |
| Mailwoman global (`sister-software/mailwoman-en-us`) | No disponible | No disponible | Latin, cirílico, árabe, indic, CJK (unificado) | AGPL-3.0-only o comercial | Hugging Face |
| Otros parsers NER de direcciones (p. ej. libpostal, taggers CRF) | No disponible | No disponible | Multilingüe | Varía (libpostal MIT/GPL según versión) | GitHub/npm |

La alternativa más directa es el modelo global `mailwoman-en-us` con `model.mwn1`, orientado a inferencia en navegador con `WebNeuralWASMRunner` que cubre varios alfabetos en un solo modelo. Mailwoman CJK se especializa en escrituras CJK y en despliegue Node.js, con un vocabulario sellado de 4.451 caracteres y un conjunto de etiquetas jerárquico específico para direcciones japonesas, coreanas y chinas. No se dispone de datos comparativos de rendimiento entre ambos en la información disponible.

## Limitaciones y advertencias

- Licencia AGPL-3.0-only o comercial (`LicenseRef-Commercial`): el uso en productos cerrados o SaaS requiere gestionar la opción comercial; la AGPL impone obligaciones de liberación de código si se ofrece como servicio en red.
- Vocabulario sellado de 4.451 caracteres: los caracteres fuera del vocabulario se mapean a `<unk>`, lo que puede degradar el parseo de direcciones con caracteres raros, nombres propios poco frecuentes o variantes ortográficas no cubiertas.
- Contexto máximo de 96 unidades: direcciones muy largas o textos con metadatos extra (notas de envío, destinatarios, referencias) deberán recortarse o segmentarse antes de la inferencia.
- Entrenamiento sintético: los 6 millones de filas de direcciones se generan a partir de Overture Maps y registros gubernamentales; la cobertura de formatos puede sesgarse hacia los patrones presentes en esos conjuntos.
- Datos desbalanceados: apenas 126 filas de unidades organizativas chinas frente a millones de filas japonesas, coreanas y taiwanesas, lo que puede limitar el rendimiento del modelo en direcciones corporativas chinas.
- No es un modelo generativo: no produce texto explicativo ni resuelve consultas abiertas; solo etiqueta secuencias.
- Riesgo de alucinación de etiquetas: al ser un tagger BIO, puede asignar campos erróneos en direcciones mal formadas o fuera de dominio; conviene validación con el geocodificador y una capa de reglas.
- Sin datos públicos de precisión: no se han publicado cifras de accuracy o F1 verificables, por lo que las decisiones de producción deberían basarse en evaluación propia sobre los idiomas objetivo.

## Enlaces

- Hugging Face: https://huggingface.co/sister-software/mailwoman-cjk
- Demo en navegador (solo parseo): https://huggingface.co/spaces/sister-software/mailwoman
- Geocodificador y mapa completo: https://earth.mailwoman.post
- Documentación: https://mailwoman.post/docs
- Código fuente: https://github.com/sister-software/mailwoman
- Modelo compañero global (latino y multialfabeto): https://huggingface.co/sister-software/mailwoman-en-us
