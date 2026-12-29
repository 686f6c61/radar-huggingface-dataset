# sister-software/mailwoman-en-us

## Resumen

Mailwoman es un analizador neuronal de direcciones postales (address parser) desarrollado por sister-software. No es un modelo generativo de lenguaje, sino un etiquetador de secuencias (sequence tagging) especializado en descomponer direcciones postales en sus componentes estructurales: numero de portal, via, localidad, codigo postal, pais, etc. Resuelve un problema acotado pero critico en logistica, geocodificacion y normalizacion de datos: convertir texto libre de direcciones, con formatos heterogeneos y ruido, en campos estructurados y geolocalizables.

La version documentada es la 14.0.0, lanzada como pesos base globales (`en-us`) compartidos por los overlays locales del proyecto Mailwoman. Se distribuye en ONNX y ejecuta tanto en Node.js con `onnxruntime-node` (kernel nativo AVX-512 VNNI/NEON/AVX2) como en navegador y Cloudflare Workers mediante un kernel Rust compilado a `wasm32-simd128`. La arquitectura combina un stem byte-CNN multi-escala con un encoder RoPE/RelPos de 8 capas y un modulo CRF/semi-CRF para el etiquetado, con anclas de codigo postal en 36 dimensiones (Sphere2Vec) y un sidecar de pares canonicos ("dark-matter sidecar") de 64.728.054 pares unicos. Su relevancia actual reside en que ofrece un parser estructural de direcciones determinista y desplegable en el borde (borde de red, navegador, workers) sin depender de LLM generativos, con licencia AGPL-3.0 u opcion comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Stem byte-CNN multi-escala (ventana 48, longitud maxima 128) + encoder RoPE/RelPos de 8 capas (h=512, 8 cabezas, FFN 1536) + condicionamiento SMEAR LoRA+FiLM en capa 2 + capa CRF/semi-CRF |
| Parametros totales | No disponible (el repo ocupa 0,4 GB en onnxruntime) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (longitud maxima de secuencia de entrada: 128 tokens de bytes) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | en, fr, de, es, it, pt, nl, pl, ru, ar, hi, ja, ko, zh |
| Licencia | AGPL-3.0-only OR LicenseRef-Commercial |
| Formato de pesos | ONNX (`model.onnx`), ademas formato propietario `model.mwn1` y sidecars binarios (`postcode-us.bin`, `postcode-prefix-us.bin`, `pair-index-us.bin`) y JSON de transiciones |

## Arquitectura y entrenamiento

El modelo emplea un pipeline especifico de etiquetado de secuencias en lugar de un transformer de lenguaje convencional. El stem es una CNN sobre bytes a escala multiple con ventana de 48 y longitud maxima 128, con embeddings separados de mayusculas/minusculas (`case_ids`) y de delimites de palabra (`boundary_ids`). Sobre el stem se aplica un encoder de 8 capas con RoPE/posicional relativa, dimension oculta 512, 8 cabezas de atencion y FFN de 1536. En la capa 2 se inyecta condicionamiento SMEAR mediante LoRA y FiLM. La salida se decodifica con capas de CRF y semi-CRF usando ficheros de transiciones (`crf-transitions.json`, `semi-crf-transitions.json`). Adicionalmente incorpora anclas de codigo postal en 36 dimensiones (Sphere2Vec) y una cabeza de entorno fisico de 8 canales que modela un simplex de 4 vias de asentamiento y 4 sigmoides de cuantiles. Segun la model card, se eliminaron los ficheros SentencePiece heredados.

En cuanto a datos y entrenamiento, la version consultada corresponde al paso 84.500 con semilla 42 dentro de la run `v10.1.0-bytestem-v14-global-v095-s42`. Se entreno sobre el corpus `v0.9.5-compact` de `sister-software/mailwoman-osm-training-extract` (datos de OpenStreetMap) y se combino con un sidecar global `DMSB1` (`v0.9.5-compact-v2.dmsb1`) de 64.728.054 pares canonicos unicos y 96,74 % de cobertura de filas. El modelo es multilingue y cubre alfabetos latin, cirilico, arabe, indico y los siete corpus CJK (Japon, Corea del Sur, Taiwan y China). No se documenta el uso de RLHF/DPO ni el numero exacto de tokens de entrenamiento.

## Capacidades

- Etiquetado y analisis de direcciones postales (address parsing / NER) sobre texto libre y ruidoso.
- Segmentacion estructural en campos (portal, via, localidad, region, codigo postal, pais).
- Normalizacion geocodificable mediante anclas de codigo postal y cobertura de pares canonicos (`pair-index`).
- Inferencia en Node.js y en navegador/Cloudflare Workers via WASM SIMD128.
- Multilingue a nivel de modelo base (14 idiomas declarados, aunque el overlay activo es `en-us`).
- Uso de lexicos de apoyo: `street-type-lexicon-v4`, `locality-surface-lexicon-v7`, `anchor-lexicon-v1`, `country-surface-lexicon-v1`.
- No ofrece generacion de texto, razonamiento conversacional, tool calling, agentes ni vision. Es una capacidad acotada de etiquetado de secuencias.

## Casos de uso

- Normalizacion de bases de datos de clientes en comercio electronico: pasar direcciones escritas libremente a campos estructurados para su validacion y deduplicacion en procesos de envio.
- Geocodificacion previa a logistica de ultima milla: convertir direcciones a componentes canonicos y anclas de codigo postal para alimentar servicios de rutas.
- Validacion de direcciones en formularios web ejecutada en el cliente: gracias al kernel WASM SIMD128 y al paquete npm, se puede parsear en navegador sin enviar la direccion a un servidor.
- Edge computing en Cloudflare Workers: parsear direcciones en el borde de red antes de reenviar datos a servicios de envio o facturacion.
- Procesamiento de datos OpenStreetMap y fuentes historicas: extraer campos estructurados de direcciones no normalizadas, dado que el modelo se entreno sobre un extracto de OSM.
- Enrutado y purga de datos por pais: la normalizacion de direccion republica, localidad y codigo postal permite clasificar y corregir registros para su expedicion.
- Integracion en pipelines de backend con Node.js via `onnxruntime-node` y kernel nativo AVX2/AVX-512/NEON para alto volumen de registros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numericos en la informacion disponible. La model card declara las metricas `accuracy` y `f1` en la metadata del repositorio, pero no incluye tablas ni valores concretos, por lo que no se dispone de cifras para comparar con modelos similares.

## Requisitos de hardware

- El repositorio ocupa 0,4 GB en formato ONNX, lo que sugiere una huella de inferencia inferior a 1 GB de memoria en la mayoria de configuraciones.
- No se especifica VRAM exacta y el modelo esta disenado para ejecucion en CPU (`onnxruntime-node` con kernel nativo AVX-512 VNNI/AVX2/NEON), por lo que no es necesario GPU.
- Ejecutable en desktop, servidores, navegadores y Cloudflare Workers via WASM SIMD128.
- No se documentan opciones de despliegue como vLLM, llama.cpp, Ollama o TGI porque el modelo no sigue ese formato generativo; las integraciones oficiales son `mailwoman` (npm) y `@mailwoman/neural-weights-en-us`, y el kernel Rust WASM.
- No se proporcionan cifras de latencia ni throughput.

## Comparativa con modelos similares

No disponible: en la informacion proporcionada no se incluyen modelos comparables de la misma categoria (address parsing / token classification de direcciones). Sus alternativas mas habituales en el ecosistema son libaddresses y libpostal, pero no se aportan datos de estos en la busqueda.

## Limitaciones y advertencias

- Licencia AGPL-3.0-only por defecto; para uso comercial propietario se requiere la licencia comercial referenciada (`LicenseRef-Commercial`).
- El overlay activo en este repo es `en-us`; el resto de idiomas estan marcados como inactivos en los badges del README, por lo que el rendimiento multilingue debe validarse antes de usarlo.
- Longitud maxima de secuencia de 128, insuficiente para textos largos que no sean direcciones.
- Es un etiquetador de secuencias, no un generador: no admite conversacion, tool calling ni agentes; no debe usarse para tareas fuera del parsing de direcciones.
- Riesgo de alucinacion entendido como segmentacion erronea en direcciones muy ruidosas, formatos no vistos o idiomas no cubiertos por el overlay activo.
- Dependencia de ficheros auxiliares (lexicos, transiciones CRF, sidecars binarios) que deben acompañar al `model.onnx`; un despliegue incompleto degrada la salida.
- Las anclas de codigo postal y los sidecars incluidos parecen orientados a US (`postcode-us.bin`, `pair-index-us.bin`), por lo que no validan direcciones fuera de ese mientras no se aporten las variantes locales.
- Sin cuantizacion ni benchmarks publicos, no se puede garantizar un umbral de precision minimo en produccion sin evaluacion propia.

## Enlaces

- Hugging Face: https://huggingface.co/sister-software/mailwoman-en-us
- Demo en navegador: https://huggingface.co/spaces/sister-software/mailwoman
- Geocodificador y mapa: https://earth.mailwoman.post
- Documentacion: https://mailwoman.post/docs
- Codigo fuente: https://github.com/sister-software/mailwoman
- npm `mailwoman`: https://www.npmjs.com/package/mailwoman
- npm `@mailwoman/neural-weights-en-us`: https://www.npmjs.com/package/@mailwoman/neural-weights-en-us
- Dataset: https://huggingface.co/datasets/sister-software/mailwoman-osm-training-extract
