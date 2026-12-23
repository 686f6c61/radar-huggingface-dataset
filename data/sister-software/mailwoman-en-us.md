# sister-software/mailwoman-en-us

## Resumen

Mailwoman es un analizador neuronal de direcciones postales (address parsing) desarrollado por sister-software. No es un modelo de lenguaje generativo, sino un etiquetador de secuencias (token classification / NER) especializado en descomponer direcciones postales en sus componentes estructurales (calle, numero, ciudad, codigo postal, pais, etc.) y normalizarlas. La version publicada en este repositorio es `mailwoman-en-us`, release `13.1.0`, orientada al locale estadounidense pero construida sobre un grafo de pesos global compartido entre los distintos overlays de idioma.

Tecnicamente combina un stem byte-CNN multi-escala (ventana 32, longitud maxima 128) con un encoder de 8 capas RoPE/RelPos de dimension oculta 512 (8 cabezas, FFN 1536), condicionamiento LoRA+FiLM de 10 familias y un canal de designador de ruta de 2 dimensiones (`route.rca1`). La salida se resuelve con una cabeza BIO de 49 etiquetas y un CRF lineal conjunto (decodificador Viterbi por defecto), con una cabeza semi-Markov opcional y cabezas auxiliares de sistema de direccionamiento (58 sistemas) y de resultado supervisado por QRank.

Su relevancia practica radica en que se distribuye como ONNX ejecutable tanto en Node.js (`onnxruntime-node`) como en navegador y Cloudflare Workers mediante un kernel Rust `wasm32-simd128`, sin tokenizador externo (opera sobre ventanas de unidades de codigo UTF-8), lo que permite normalizacion y geocodificacion de direcciones en el borde (edge) con latencia baja y sin dependencias de red.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Stem byte-CNN multi-escala (ventana 32, longitud max. 128) + encoder RoPE/RelPos de 8 capas (h=512, 8 cabezas, FFN 1536) + LoRA+FiLM de 10 familias + canal `route.rca1` |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | maxima de 128 unidades de byte (ventana de stem de 32) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, fr, de, es, it, pt, nl, pl, ru, ar, hi, ja, ko, zh |
| Licencia | agpl-3.0 (AGPL-3.0-only OR LicenseRef-Commercial) |
| Formato de pesos | ONNX (`model.onnx`), `model.mwn1`, `model-card.json`, binarios auxiliares (`postcode-us.bin`, `postcode-prefix-us.bin`, `pair-index-us.bin`), JSON de transiciones y lexicos |

## Arquitectura y entrenamiento

El modelo es un etiquetador de secuencias de tipo NER postal. El front-end es un stem byte-CNN multi-escala que procesa ventanas de 32 unidades de byte UTF-8 con longitud maxima de 128, lo que elimina la necesidad de un tokenizador y permite cubrir alfabetos latino, cirilico, arabe, indico y los siete corpus CJK (Japon, Corea del Sur, Taiwan y China). Sobre esa representacion se aplica un encoder de 8 capas con atencion RoPE/RelPos de dimension 512 (8 cabezas, FFN 1536), mas un condicionamiento LoRA+FiLM de 10 familias en la capa 2 y un canal de 2 dimensiones para designador de ruta (`route.rca1`).

La decodificacion se realiza con una cabeza BIO unificada de 49 etiquetas y un CRF lineal conjunto (Viterbi por defecto, con cabeza semi-Markov opcional), acompanado de una cabeza de 58 sistemas de direccionamiento y una cabeza de resultado de 6 clases supervisada por QRank (CC0). La version `v13.1.0` (seed 42, paso 84.500) amplia `v0.9.4-compact` con los conjuntos `overture-places-in` (815.497 filas), `rendered-in-register` (23.612 filas) y un `osm-in` reconstruido (57.169 filas), lo que multiplica por 16,1 las extracciones de epoca para India. Se mantienen el lexico `street-type-lexicon-v4.json` y los binarios de anclaje de codigo postal para `de-de`, `es-es` e `it-it`. El dataset de entrenamiento publicado es `sister-software/mailwoman-osm-training-extract`. No se detalla en la informacion disponible el numero total de tokens ni si hubo RLHF/DPO (no aplica a un modelo discriminativo de este tipo).

## Capacidades

- Parsing de direcciones postales en componentes estructurados (calle, numero, localidad, region, codigo postal, pais).
- Etiquetado de secuencias BIO con 49 etiquetas y decodificacion CRF (Viterbi) o semi-Markov opcional.
- Clasificacion del sistema de direccionamiento entre 58 sistemas distintos.
- Prediccion de resultado de 6 clases supervisada por QRank (CC0).
- Soporte de anclaje de codigo postal (postcode anchors) para `de-de`, `es-es` e `it-it`, y binarios de prefijo/indice de pares para US.
- Funcionamiento sin tokenizador (stem sobre bytes UTF-8), lo que facilita el despliegue en entornos sin bibliotecas NLP.
- Ejecucion en Node.js (`onnxruntime-node`) y en navegador / Cloudflare Workers via kernel Rust `wasm32-simd128`.
- Cobertura multilingue declarada en 14 idiomas (en, fr, de, es, it, pt, nl, pl, ru, ar, hi, ja, ko, zh).
- No es un modelo generativo: no produce texto libre, razonamiento, codigo ni tool calling.

## Casos de uso

- Normalizacion de direcciones en formularios web: el modelo se carga en el navegador via WebAssembly y descompone la direccion introducida por el usuario en componentes canonicos antes de enviarla al backend, reduciendo errores de entrada y evitando una llamada de red.
- Geocodificacion en el borde (edge): combinado con los binarios de codigo postal y los lexicos de anclaje, puede resolver direcciones a coordenadas aproximadas dentro de un Cloudflare Worker sin infraestructura adicional.
- Enriquecimiento de datos de envio en pipelines ETL: en Node.js, procesar lotes de direcciones de registros OSM o de bases de clientes para separar calle, numero, localidad y codigo postal antes de ingestar en un almacen.
- Validacion de direcciones en atencion al cliente: comprobar que la direccion facilitada por un cliente contiene los componentes minimos y pertenece a un sistema de direccionamiento reconocido (58 sistemas), marcando casos dudosos para revision humana.
- Deteccion de duplicados y deduplicacion de registros: al normalizar direcciones a componentes estructurados, permite comparar registros de distintas fuentes y detectar entradas equivalentes.
- Clasificacion de direcciones internacionales: con cobertura de 14 idiomas y alfabetos latino, cirilico, arabe, indico y CJK, sirve para enrutar direcciones de remitentes globales al overlay de locale correspondiente.
- Extraccion de direcciones desde texto libre en documentos: al ser un NER de secuencias, puede ejecutarse sobre lineas extraidas de facturas o albaranes para aislar el bloque de direccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card declara las metricas `accuracy` y `f1` como metricas del modelo, pero no incluye valores numericos en el extracto proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 0,3 GB, lo que sugiere que el grafo ONNX completo cabe holgadamente en memoria de un dispositivo de consumo.
- GPU recomendadas: no disponible; el modelo esta disenado para ejecucion en CPU (Node.js y WebAssembly), no requiere GPU.
- Cabe en consumer GPU: si, y tambien en CPU y en navegador (kernel `wasm32-simd128`).
- Opciones de despliegue: `onnxruntime-node` en Node.js, `onnxruntime` en general, kernel Rust `wasm32-simd128` en navegador y Cloudflare Workers, paquetes npm `mailwoman` y `@mailwoman/neural-weights-en-us`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de modelos comparables en la informacion proporcionada. Como referencia estructural, se trata de un etiquetador de secuencias postal de dominio especifico, no comparable directamente con LLMs generativos. No disponible.

## Limitaciones y advertencias

- Licencia AGPL-3.0-only o comercial (`LicenseRef-Commercial`): el uso en productos propietarios o SaaS requiere licencia comercial; la AGPL impone obligaciones de liberacion de codigo en servicios en red.
- El modelo esta especializado exclusivamente en parsing de direcciones; no debe usarse para tareas generativas, razonamiento o codigo.
- Longitud maxima de entrada de 128 unidades de byte: direcciones muy largas o con texto adicional deben truncarse o segmentarse antes.
- El alcance de los binarios de codigo postal y anclajes incluidos en este repositorio es el locale estadounidense (`postcode-us.bin`, `postcode-prefix-us.bin`, `pair-index-us.bin`); otros locales requieren sus propios artefactos.
- Riesgo de errores en direcciones con formatos atipicos, abreviaturas no vistas en entrenamiento o mezclas de idiomas dentro de una misma direccion.
- La cobertura de 14 idiomas corresponde al grafo global compartido; el rendimiento por locale concreto no se detalla en la informacion disponible.
- No se han publicado metricas de evaluacion en el extracto disponible, por lo que no es posible verificar la calidad declarada (`accuracy`, `f1`) antes de desplegar en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/sister-software/mailwoman-en-us
- Demo en navegador: https://huggingface.co/spaces/sister-software/mailwoman
- Geocodificador y mapa: https://earth.mailwoman.post
- Documentacion: https://mailwoman.post/docs
- Codigo fuente: https://github.com/sister-software/mailwoman
- Paquete npm `mailwoman`: https://www.npmjs.com/package/mailwoman
- Paquete npm `@mailwoman/neural-weights-en-us`: https://www.npmjs.com/package/@mailwoman/neural-weights-en-us
- Dataset de entrenamiento: https://huggingface.co/datasets/sister-software/mailwoman-osm-training-extract
