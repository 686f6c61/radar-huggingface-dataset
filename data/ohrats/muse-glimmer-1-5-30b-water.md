# OhRats/Muse-Glimmer-1.5-30B-Water

## Resumen

Muse-Glimmer-1.5-30B-Water es una coleccion de cuantizaciones de precision mixta del modelo base meta-models/Muse-Glimmer-1.5-30B, un VLM denso de 30.000 millones de parametros en BF16, publicada por OhRats Technologies bajo licencia Apache 2.0. El modelo resuelve el problema del coste de almacenamiento y de memoria en la inferencia de un VLM de gran tamano: mediante asignacion de bits por capa basada en sensibilidad Fisher-Rao y codificacion entropica ECTCQ-rANS, reduce el peso de los parametros de texto mientras mantiene el torre de vision intacta en BF16.

La ficha describe dos niveles de cuantizacion: `water-24g` (24,07 GB totales, 5,79 bits por peso de media en texto, KL media 0,00182 frente a BF16 y 98,53 % de acuerdo top-1) y `water-16g` (16,17 GB totales, 3,49 bits por peso, KL media 0,03319 y 93,63 % de acuerdo top-1). Ambos incluyen los 3,85 GB del codificador de vision y del adaptador de vision en BF16 sin modificar.

Es relevante ahora porque permite ejecutar un VLM de 30B en GPUs de consumo y en nodos de inferencia con VRAM limitada, con una perdida de fidelidad medida y documentada, y porque el formato `water-v1` se publica con codigo y pruebas formales en Lean 4, lo que facilita la reproducibilidad y la auditoria del metodo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM denso multimodal (image-text-to-text) con torre de vision y adaptador de vision; arquitectura interna del transformer base no disponible |
| Parametros totales | 30B (modelo base denso; 3,85 GB de pesos de vision en BF16) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Precision mixta `water-v1`: ECTCQ-rANS de 256 estados (nu = 8) con preacondicionamiento RHT y codificacion rANS condicional de 16 bits; dos niveles: `water-24g` (5,79 bpw medios en texto) y `water-16g` (3,49 bpw medios en texto); vision en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors por shards + `water_manifest.json`, con config y tokenizer originales del modelo base |

## Arquitectura y entrenamiento

El modelo base es un VLM denso de 30B parametros en BF16 con pipeline `image-text-to-text`, compuesto por un codificador de vision, un adaptador y proyeccion de vision (3,85 GB en total) y un cuerpo de lenguaje denso. No se dispone de informacion sobre el numero de capas, dimensiones, mecanismo de atencion ni datos de entrenamiento del modelo base en la informacion proporcionada.

La innovacion de esta publicacion es el metodo de cuantizacion. Se aplica un reverse water-filling con un unico multiplicador lagrangiano sobre la sensibilidad Fisher-Rao por capa, calculada tras sustraer el suelo de 1 ULP en BF16 (0,00036), con `eps = 1e-2` y `ctrl_eps = 1e-9`, y sin datos de calibracion externos. Cada capa recibe una asignacion de bits distinta segun su sensibilidad, y los pesos cuantizados se codifican con ECTCQ-rANS de 256 estados y rANS condicional de 16 bits. El empaquetado se verifica bit-exacto en GPU mediante kernels NVRTC. Las capas de vision (`vision_tower`, `vision_adapter`, `vision_projection`) y las normas se conservan en BF16 sin perdida.

## Capacidades

- Generacion de texto e inferencia multimodal image-text-to-text: el pipeline declarado acepta imagenes y texto como entrada.
- Razonamiento y generacion de codigo: capacidades heredadas del modelo base; no hay evaluacion publicada en la informacion disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (el campo de idiomas no esta informado).
- Capacidades especiales: vision por imagen mediante torre de vision en BF16; no se documentan modos de pensamiento, audio ni otras modalidades.

## Casos de uso

- Despliegue de un VLM de 30B en una unica GPU de 24 GB: con `water-16g` (16,17 GB de pesos) el modelo cabe en una RTX 4090 o en una L4/A10 de 24 GB dejando margen para la cache KV y el procesamiento de imagenes, algo inviable con el BF16 original.
- Analisis documental y extraccion de informacion de imagenes: el modelo puede recibir capturas, escaneos o diagramas y devolver texto estructurado; la torre de vision en BF16 preserva la calidad de la representacion visual.
- Atencion al cliente con soporte de imagenes: integrado en un servicio de chat multi-turno que acepta capturas de pantalla o fotos del producto, con el nivel `water-24g` cuando la fidelidad frente a BF16 es prioritaria (98,53 % de acuerdo top-1).
- Clasificacion y moderacion de contenido visual: uso de `water-16g` en pipelines de alto volumen donde el coste por inferencia y la VRAM son restrictivos y se tolera una KL media de 0,03319.
- Investigacion en cuantizacion y reproducibilidad: el formato `water-v1`, el manifiesto y las pruebas en Lean 4 permiten auditar la asignacion de bits y reproducir la curva tasa-distorsion con el suelo de 1 ULP sustraido.
- Evaluacion comparativa de VLMs en entornos academicos: ejecutar un modelo de 30B en hardware de laboratorio con GPU consumer para estudios de fidelidad, sesgo o rendimiento sin acceso a clusters de A100/H100.
- Prototipado de asistentes visuales en local: con `water-16g` y un runtime que soporte el formato `water-v1`, es posible probar flujos de imagen-texto en estaciones de trabajo sin depender de APIs externas.

## Benchmarks y rendimiento

Los unicos datos publicados corresponden a la fidelidad de la cuantizacion frente a la referencia BF16, evaluada sobre 1.020 tokens auto-muestreados:

| Nivel | Tamano total (incl. 3,85 GB vision) | Peso de texto | bpw medios | KL media vs. BF16 | Acuerdo top-1 |
|---|---:|---:|---:|---:|---:|
| `water-24g` | 24,07 GB | 20,22 GB | 5,79 | 0,00182 | 98,53 % |
| `water-16g` | 16,17 GB | 12,32 GB | 3,49 | 0,03319 | 93,63 % |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, evaluaciones de vision, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 24 GB de pesos para `water-24g` y 16 GB para `water-16g`, mas cache KV y buffers de activacion; el consumo adicional depende del contexto y de la resolucion de imagen, no disponible.
- GPU recomendadas: A100 40/80 GB, H100 80 GB o L40S 48 GB para `water-24g` con contexto amplio; L4 24 GB, A10 24 GB o RTX 4090 24 GB para `water-16g`.
- Cabe en GPU consumer: `water-16g` cabe en RTX 4090 y RTX 3090 de 24 GB; `water-24g` queda muy ajustado en 24 GB y requiere contexto corto o cuantizacion adicional de la cache KV.
- Opciones de despliegue: el formato `water-v1` se distribuye como safetensors con manifiesto y kernels NVRTC del repositorio stcquant; el soporte en vLLM, llama.cpp, Ollama o TGI no esta documentado en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Water (`water-24g`) | 30B denso | no disponible | safetensors `water-v1` | Apache 2.0 | Hugging Face, 0 descargas |
| Muse-Glimmer-1.5-30B-Water (`water-16g`) | 30B denso | no disponible | safetensors `water-v1` | Apache 2.0 | Hugging Face, 0 descargas |
| meta-models/Muse-Glimmer-1.5-30B (BF16) | 30B denso | no disponible | safetensors BF16 | no disponible | modelo base referenciado |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre modelos comparables de terceros en la informacion proporcionada, por lo que la comparativa se limita a los niveles de cuantizacion y al modelo base.

## Limitaciones y advertencias

- Las metricas de fidelidad se calcularon sobre 1.020 tokens auto-muestreados; no sustituyen una evaluacion completa de tareas y pueden no reflejar el comportamiento en dominios especificos.
- `water-16g` presenta una KL media de 0,03319 y un acuerdo top-1 del 93,63 %, lo que implica degradacion apreciable frente a BF16; debe validarse en la tarea concreta antes de usarlo en produccion.
- No hay informacion sobre sesgos del modelo base, riesgo de alucinacion, idiomas soportados ni longitud de contexto.
- El formato `water-v1` no es un formato estandar de safetensors cuantizado: requiere los kernels NVRTC y el runtime del repositorio stcquant; el soporte en frameworks de inferencia habituales no esta documentado.
- La licencia Apache 2.0 permite uso comercial, pero las licencias y condiciones del modelo base deben verificarse por separado; no se informa de la licencia de meta-models/Muse-Glimmer-1.5-30B.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion comunitaria del artefacto.
- La torre de vision permanece en BF16 (3,85 GB), de modo que el ahorro de memoria se concentra en los pesos de texto y no reduce el coste del codificador visual.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OhRats/Muse-Glimmer-1.5-30B-Water
- Repositorio stcquant: https://github.com/OhRats-Technologies/stcquant
- Codigo del metodo Water: https://github.com/OhRats-Technologies/stcquant/tree/main/Water
- Motor de asignacion: https://github.com/OhRats-Technologies/stcquant/blob/main/water/engine.py
- Pruebas Lean 4 de asignacion lagrangiana: https://github.com/OhRats-Technologies/stcquant/blob/main/Water/Allocation/Lagrangian.lean
- Empaquetado ECTCQ-rANS: https://github.com/OhRats-Technologies/stcquant/blob/main/water/pack.py
- Licencia del repositorio: https://github.com/OhRats-Technologies/stcquant/blob/main/LICENSE
- Organizacion OhRats Technologies: https://github.com/OhRats-Technologies
