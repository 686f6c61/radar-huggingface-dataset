# sister-software/mailwoman-cjk

## Resumen

Mailwoman CJK es un modelo de etiquetado de secuencias (token classification) especializado en el análisis sintáctico de direcciones postales en japones, coreano y chino. Lo desarrolla sister-software como parte de la familia Mailwoman, un conjunto de herramientas de geocodificación y parseo de direcciones, y constituye la variante "character-path" de esa familia: en lugar de usar un tokenizador tipo SentencePiece, trabaja directamente sobre puntos de código Unicode con una ventana de contexto de ±3 caracteres.

El modelo resuelve un problema concreto y bien delimitado: extraer la estructura jerarquica de una dirección (prefectura, municipio, distrito, bloque, numero de portal, unidad) a partir de texto libre, devolviendo etiquetas BIO sobre cada carácter. Con 7.551.857 parámetros y un grafo ONNX de 29,8 MiB en fp32, está disenado para ejecutarse tanto en Node.js como en el navegador mediante ONNX Runtime Web, lo que lo hace adecuado para aplicaciones de geocodificación del lado del cliente sin dependencia de servidores.

Su relevancia actual radica en la cobertura de tres mercados asiáticos con sistemas de direccionamiento muy distintos (japones basado en bloques, coreano basado en nombres de vía, chino con escalera organizativa), todo ello con una licencia dual AGPL-3.0 o comercial y un formato de despliegue ligero que evita infraestructura de GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (`h=384`, 4 capas, 6 cabezas, `ffn=1536`), embedding de caracteres de 64 dimensiones |
| Parametros totales | 7.551.857 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 96 unidades (caracteres); ventana de contexto de ±3 caracteres por unidad |
| Tipos de cuantizacion | No disponible (solo se publica fp32) |
| Idiomas soportados | Japones (ja), coreano (ko), chino (zh), taiwanes |
| Licencia | AGPL-3.0-only OR LicenseRef-Commercial |
| Formato de pesos | ONNX (opset 18), fp32, 31.201.690 bytes (29,8 MiB) |

## Arquitectura y entrenamiento

El modelo es un transformer encoder de 4 capas con dimension oculta 384, 6 cabezas de atencion y FFN de 1536, precedido por un embedding de caracteres de 64 dimensiones. No emplea tokenizador subword: el encoder emite una unidad por cada punto de código Unicode, con una ventana de contexto de ±3 caracteres sobre un vocabulario sellado de 4.451 caracteres (`char-vocab.json`). Las entradas del grafo son `char_ids` (`int64`, `batch × sequence × 7`) y `attention_mask` (`int64`, `batch × sequence`), y la salida es `logits` (`batch × sequence × 49`). La cabeza de clasificación produce 49 etiquetas BIO (1 `O` + 24 tags × 2) del conjunto `stage3-cjk`, que extiende las etiquetas latinas con niveles japoneses (prefecture, municipality, district, block, sub_block, building_number, building_name) y la escalera organizativa china (`locality_unit`).

El entrenamiento se realizó desde cero (configuración `v8-cjk-regs`, semilla 42, 8.000 pasos, batch 256, bf16, scheduler coseno) sobre aproximadamente 7,8 millones de filas: 2.000.000 de filas japonesas renderizadas desde direcciones de Overture Maps en cinco registros (forma postal, chōme arábigo, número compacto plegado, forma con designador y lectura kana del municipio), 2.000.000 de filas coreanas del registro nacional de direcciones por nombre de vía (주소DB) en siete registros, 2.000.000 de filas taiwanesas de Overture Maps en cinco registros, 1.666.000 direcciones de negocios tipadas de tres registros gubernamentales y 126 filas de unidades organizativas chinas. Las direcciones coreanas y taiwanesas reutilizan las etiquetas BIO existentes: 시/도 y 縣市 se mapean a `region`, 시군구 y 鄉鎮市區 a `subregion`, 읍면동/리 y 村里 a `dependent_locality`, nombres de vía a `street`, números de portal a `house_number` y plantas o subnúmeros a `unit`.

## Capacidades

- Análisis sintáctico de direcciones japonesas, coreanas, taiwanesas y chinas en texto libre, devolviendo estructura jerarquica etiquetada por carácter.
- Etiquetado de secuencias BIO con 49 etiquetas que cubren niveles administrativos, vías, números de portal y unidades.
- Manejo de múltiples registros de escritura por idioma: forma postal, números arábigos, formas compactas, lecturas kana, formas sin espacios, formato de número de lote, etc.
- Ejecución en Node.js y en navegador mediante ONNX Runtime Web, sin necesidad de backend.
- Procesamiento por carácter con ventana de contexto, lo que evita dependencias de tokenizadores subword.
- Capacidades multilingües limitadas a ja, ko, zh y taiwanes; no cubre latin ni otras escrituras (existe un modelo companero `mailwoman-en-us`).
- Integración con el ecosistema Mailwoman (`@mailwoman/neural`, `@mailwoman/core/decoder`, `@mailwoman/neural-weights-cjk` en npm).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso; es un modelo de extracción de entidades puro.

## Casos de uso

- **Geocodificación del lado del cliente**: una aplicación web puede cargar el modelo ONNX (29,8 MiB) desde Hugging Face o desde un CDN y parsear direcciones introducidas por el usuario directamente en el navegador, sin enviar datos personales a un servidor.
- **Normalización de direcciones en pipelines de logística**: integrado en Node.js, el modelo convierte direcciones heterogéneas de pedidos japoneses, coreanos o chinos en campos estructurados (prefectura, municipio, distrito, portal) para su validación y enrutamiento.
- **Enriquecimiento de bases de datos de clientes**: procesamiento por lotes de registros con direcciones en texto libre para extraer componentes y cruzarlos con bases de datos postales o de geocodificación.
- **Formularios de checkout con autocompletado**: el modelo permite descomponer una dirección introducida como una sola línea en campos separados, mejorando la experiencia en comercio electrónico para mercados asiáticos.
- **Validación de direcciones en registros gubernamentales o de seguros**: verificación de que una dirección contiene los niveles administrativos esperados (por ejemplo, prefectura y municipio en Japón) antes de aceptarla.
- **Aplicaciones de mapas y navegación**: parseo de direcciones para alimentar un geocodificador o un motor de rutas, como en el geocodificador completo de earth.mailwoman.post.
- **Extracción de direcciones en documentos**: procesamiento de texto OCR o correos para aislar direcciones y sus componentes en entornos multilingües asiáticos.

## Benchmarks y rendimiento

| Tablero de evaluación | Resultado |
|---|---|
| Tablero japones (20.000 filas, 82 municipios reservados): aceptabilidad en registro nativo a 15 km | 0,9954 |
| Japones, coincidencia exacta por etiqueta: prefecture / municipality / district / house_number | 1,000 / 0,997 / 0,989 / 0,990 |
| Tablero coreano (20.000 filas, 26 시군구 reservados): region / subregion / dependent_locality exacto | 1,000 / 0,998 / 0,998 |
| Tablero coreano: street / house_number / postcode exacto | 0,999 / 1,000 / 1,000 |
| Tablero taiwanes (20.000 filas, 28 鄉鎮市區 reservados): region / subregion / street / house | No disponible (dato truncado en la model card) |

No se han publicado resultados comparativos frente a otros modelos de parseo de direcciones en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 30 MiB en fp32 (el grafo pesa 29,8 MiB); no se publican versiones cuantizadas.
- GPU recomendadas: no requiere GPU; puede ejecutarse en CPU. Cualquier GPU consumer (por ejemplo, RTX 3060 o superior) es sobredimensionada para este modelo.
- Cabe en cualquier GPU consumer e incluso en entornos sin GPU (navegador, Node.js, dispositivos móviles).
- Opciones de despliegue: ONNX Runtime (Node.js), ONNX Runtime Web (navegador), integración vía paquetes npm `@mailwoman/neural` y `@mailwoman/neural-weights-cjk`. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI, dado que no es un modelo generativo.
- Latencia y throughput estimados: no disponibles en la información proporcionada; al ser un encoder de 4 capas y 7,5 M de parámetros, la inferencia es de baja latencia, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Mailwoman CJK (este modelo) | 7,55 M | 96 caracteres | ja, ko, zh, taiwanes | AGPL-3.0 o comercial | ONNX |
| Mailwoman en-US (`sister-software/mailwoman-en-us`) | No disponible | No disponible | Latin / global | No disponible | No disponible |
| Otros modelos de parseo de direcciones | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de información sobre modelos comparables de la misma categoría (parseo de direcciones CJK) en la documentación proporcionada. El único comparable identificado es el modelo companero de la misma familia para latin y global, cuyas especificaciones no se detallan en la información disponible.

## Limitaciones y advertencias

- **Cobertura lingüística restringida**: solo cubre japones, coreano, chino y taiwanes; no procesa direcciones en latin ni en otras escrituras, para lo cual existe el modelo companero `mailwoman-en-us`.
- **Longitud máxima de 96 caracteres**: las direcciones que excedan esa longitud se truncan o requieren segmentación previa.
- **Vocabulario sellado de 4.451 caracteres**: los caracteres fuera de ese vocabulario se mapean a `<unk>`, lo que puede degradar el rendimiento en direcciones con caracteres poco frecuentes.
- **Riesgo de alucinación estructural**: al ser un modelo de etiquetado, puede asignar etiquetas incorrectas a fragmentos ambiguos o a texto que no sea una dirección, produciendo una estructura plausible pero errónea.
- **Sesgos de los datos de entrenamiento**: entrenado sobre Overture Maps y registros gubernamentales de Japón, Corea y Taiwán, por lo que puede reflejar sesgos de cobertura geográfica y de formato de esas fuentes.
- **Licencia AGPL-3.0**: el uso en servicios en red puede obligar a liberar el código fuente bajo AGPL; para uso comercial propietario es necesaria la licencia comercial (`LicenseRef-Commercial`).
- **Sin benchmarks comparativos**: no se han publicado comparaciones frente a alternativas, lo que dificulta evaluar su rendimiento relativo.
- **Modelo no generativo**: no soporta tool calling, agentes ni razonamiento; su uso en producción debe limitarse a la extracción de entidades de direcciones.
- **Precisión fp32 únicamente**: no se ofrecen versiones cuantizadas, lo que limita optimizaciones de tamano o velocidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sister-software/mailwoman-cjk
- Modelo companero latin/global: https://huggingface.co/sister-software/mailwoman-en-us
- Demo en navegador (solo parseo): https://huggingface.co/spaces/sister-software/mailwoman
- Geocodificador y mapa completo: https://earth.mailwoman.post
- Documentación: https://mailwoman.post/docs
- Código fuente: https://github.com/sister-software/mailwoman
