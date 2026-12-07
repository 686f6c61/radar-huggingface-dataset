# tysirai/LLaVA-NeXT-Mistral-7B-STR

## Resumen

LLaVA-NeXT-Mistral-7B-STR es un modelo de vision-lenguaje (VLM) especializado en reconocimiento de texto en escena (scene text recognition, STR), desarrollado por el usuario tysirai y publicado en Hugging Face. Se construye sobre la receta LLaVA-NeXT, que combina un codificador visual con un modelo de lenguaje Mistral de 7.000 millones de parametros, y se ajusta especificamente para transcribir texto presente en imagenes naturales: rotulos, senalizacion, matricula, texto curvo, multi-orientado o artistico.

El modelo se distribuye como un artefacto alojado ("hosted") bajo la libreria propietaria `tysirai`, con pesos en formato safetensors y licencia Apache-2.0 tanto para codigo como para pesos (los datos de entrenamiento se declaran como no divulgados). Su relevancia practica radica en que aborda una tarea clasica de vision por computador (STR) mediante un enfoque generativo VLM, y publica resultados en el banco TysirAI STR board 2026.3 sobre once conjuntos de evaluacion estandar del dominio.

La informacion disponible sobre arquitectura interna, contexto, cuantizaciones o composicion del dataset de entrenamiento es escasa: la model card es fundamentalmente una declaracion de metadatos y resultados, sin seccion tecnica detallada. Esta ficha refleja esa limitacion e indica explicitamente "no disponible" en los campos que el autor no documenta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM basada en LLaVA-NeXT (codificador visual + LLM Mistral-7B); detalles internos no disponibles |
| Parametros totales | 7B en el componente de lenguaje (segun el nombre del modelo); total exacto con vision tower no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (codigo y pesos); datos de entrenamiento no divulgados |
| Formato de pesos | safetensors |
| Tarea | str/recognition (image-to-text) |
| Version declarada | v2 |
| Tamano del repo | 0.0 GB (reportado por Hugging Face; posiblemente incompleto o LFS no materializado) |
| Descargas / likes | 72 / 0 |

## Arquitectura y entrenamiento

El nombre del modelo indica que sigue la familia LLaVA-NeXT: un codificador visual (tipicamente CLIP o SigLIP en las variantes NeXT) que proyecta caracteristicas de imagen al espacio de embeddings de un LLM, en este caso Mistral-7B. El modelo se presenta como un VLM orientado a la tarea `str/recognition`, es decir, generar la transcripcion del texto contenido en una imagen. No se documenta en la informacion disponible ni el numero de tokens de entrenamiento, ni la composicion del dataset, ni si se aplicaron etapas de alineacion, instruccion o preferencia (RLHF/DPO).

La model card declara explicitamente que los datos de entrenamiento son "undisclosed" (no divulgados), por lo que no es posible verificar la procedencia de las imagenes ni de las anotaciones. Tampoco se describen innovaciones tecnicas especificas (decodificacion especulativa, atencion lineal, etc.). La unica evidencia de proceso es la publicacion de resultados en el banco TysirAI STR board 2026.3, con un identificador de ejecucion concreto (run ee381a7e0934ab1b), lo que sugiere una evaluacion estandarizada dentro del ecosistema del autor.

## Capacidades

- Reconocimiento de texto en escena (STR): transcripcion de texto presente en imagenes naturales, incluyendo escenas callejeras, senalizacion y rotulos.
- Manejo de texto curvo: evaluado en el benchmark curve de Union14M-L.
- Manejo de texto multi-orientado: evaluado en el benchmark multi-oriented de Union14M-L.
- Manejo de texto artistico o estilizado: evaluado en el benchmark artistic de Union14M-L.
- Robustez ante variaciones de resolucion y zoom: evaluado en TextZoom.
- Generacion de texto condicionada a imagen (pipeline image-to-text).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (no se declaran idiomas).
- Capacidades especiales (thinking mode, audio, etc.): no disponibles.

## Casos de uso

- Digitalizacion de rotulos y senalizacion urbana: el modelo puede procesar fotografias de carteles, placas y senales para extraer el texto y alimentar bases de datos de inventario urbano o sistemas de navegacion aumentada. Su rendimiento en IIIT5K (88,07 % de word accuracy) lo hace util en escenas controladas.
- Lectura de matriculas y paneles en imagenes de trafico: con un 86,55 % de word accuracy en SVT y 82,65 % en IC13, puede integrarse en pipelines de vision para registrar texto visible en vehiculos o infraestructuras, siempre con validacion posterior.
- Procesamiento de documentos fotografiados con perspectiva o zoom variable: el resultado en TextZoom (70,97 % de word accuracy) permite su uso como paso de preprocesado en digitalizacion de documentos capturados con movil.
- Extraccion de texto en imagenes artisticas o estilizadas: con 62,44 % en el benchmark artistic de Union14M-L, es adecuado para moderation de contenido o catalogacion de carteles con tipografias no estandar.
- Analisis de texto en escenas no controladas (in-the-wild): su 70,2 % en IC15 y 77,98 % en SVTP lo sitúan como opcion para tareas de reconocimiento en imagenes capturadas sin condiciones controladas, con expectativa de errores en casos dificiles.
- Transcripcion de texto curvo en entornos comerciales: el 75,1 % en el benchmark curve lo hace aplicable a la lectura de etiquetas, envoltorios o logotipos curvados en flujos de inventario.
- Asistencia a personas con discapacidad visual: como componente de un sistema de lectura de texto en imagenes capturadas por camara, siempre que se combine con sintesis de voz y se gestione la latencia.

## Benchmarks y rendimiento

Resultados declarados por el autor en el banco TysirAI STR board 2026.3 (run ee381a7e0934ab1b). No verificados de forma independiente.

| Dataset | Word accuracy (%) | 1 - NED (%) |
|---|---|---|
| IIIT5K | 88,07 | 93,91 |
| SVT | 86,55 | 94,10 |
| IC03 | 83,69 | 89,24 |
| IC13 | 82,65 | 89,55 |
| IC15 | 70,20 | 85,04 |
| SVTP | 77,98 | 88,83 |
| CUTE80 | 83,33 | 90,45 |
| SVHN | 31,98 | 33,36 |
| COCO-Text-V2 (valid) | 51,54 | 68,46 |
| TextZoom | 70,97 | 82,12 |
| Union14M-L curve | 75,10 | 91,09 |
| Union14M-L multi-oriented | 53,54 | 72,34 |
| Union14M-L artistic | 62,44 | 84,96 |

El rendimiento es solido en conjuntos de escena controlada (IIIT5K, SVT, IC03, IC13, CUTE80, todos por encima del 82 % de word accuracy) y cae de forma notable en SVHN (31,98 %), lo que sugiere dificultades con texto numerico en escenas tipo Street View House Numbers. El resultado en multi-oriented (53,54 %) es el mas bajo de los benchmarks de Union14M-L, indicando margen de mejora en orientaciones arbitrarias.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa para un modelo de 7B en el componente de lenguaje, en FP16 se requieren aproximadamente 14-16 GB solo para los pesos, mas el codificador visual y los buffers de activacion; en cuantizacion de 4 bits podria reducirse a unos 4-6 GB, aunque el autor no documenta cuantizaciones.
- GPU recomendadas: no disponibles de forma oficial. Por tamano, una A100 40 GB o H100 son adecuadas para FP16; una RTX 4090 (24 GB) podria alojar el modelo en FP16 con margen limitado.
- Compatibilidad con GPU de consumo: probable en tarjetas con 24 GB o mas (RTX 3090, 4090) en FP16, y potencialmente en 16 GB con cuantizacion, aunque no hay confirmacion del autor.
- Opciones de despliegue: la libreria declarada es `tysirai`, propietaria; no se confirma soporte para vLLM, llama.cpp, Ollama o TGI. Al ser un VLM con codificador visual, la integracion en llama.cpp requeriria soporte especifico de la arquitectura.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos comparativos publicados en la informacion proporcionada para este modelo frente a alternativas de STR o VLM de proposito general. La comparativa queda como no disponible.

| Modelo | Parametros | Contexto | Word accuracy (IIIT5K) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tysirai/LLaVA-NeXT-Mistral-7B-STR | 7B (LLM) | no disponible | 88,07 % | Apache-2.0 | Hugging Face |
| Alternativas STR/VLM | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Datos de entrenamiento no divulgados: no es posible auditar la procedencia de las imagenes ni de las anotaciones, lo que dificulta evaluar sesgos y riesgos de copyright.
- Resultados no verificados: los benchmarks del model-index estan marcados con `verified: false`; proceden del propio autor y no de una evaluacion independiente.
- Rendimiento bajo en SVHN (31,98 % de word accuracy): el modelo no es fiable para reconocimiento de digitos en escenas tipo house numbers.
- Rendimiento limitado en texto multi-orientado (53,54 %) y en escenas no controladas (IC15 70,2 %, COCO-Text-V2 51,54 %): no recomendado como unico componente en produccion sin validacion humana.
- Idiomas no declarados: no hay garantia de cobertura multilingue; el comportamiento en alfabetos no latinos es desconocido.
- Contexto y cuantizaciones no documentados: dificulta el dimensionamiento de infraestructura y la planificacion de despliegue.
- Licencia Apache-2.0 en pesos y codigo permite uso comercial, pero la licencia de los datos de entrenamiento es desconocida, lo que introduce incertidumbre legal en produccion.
- Repo de 0.0 GB: el tamano reportado sugiere que los pesos podrian no estar completamente materializados o que el repositorio depende de un servicio alojado; conviene verificar la disponibilidad real de los safetensors antes de integrar.
- Riesgo de alucinacion: como modelo generativo, puede producir transcripciones plausibles pero incorrectas en imagenes con texto ambiguo o de baja calidad.

## Enlaces

- Hugging Face: https://huggingface.co/tysirai/LLaVA-NeXT-Mistral-7B-STR
- Resultados del banco STR (2026.3): https://huggingface.co/datasets/tysirai/STR-Leaderboard-results/tree/2026.3
- Dataset IIIT5K-STR: https://huggingface.co/datasets/tysirai/IIIT5K-STR
- Dataset SVT-STR: https://huggingface.co/datasets/tysirai/SVT-STR
- Dataset IC03-STR: https://huggingface.co/datasets/tysirai/IC03-STR
- Dataset IC13-STR: https://huggingface.co/datasets/tysirai/IC13-STR
- Dataset IC15-STR: https://huggingface.co/datasets/tysirai/IC15-STR
- Dataset SVTP-STR: https://huggingface.co/datasets/tysirai/SVTP-STR
- Dataset CUTE80-STR: https://huggingface.co/datasets/tysirai/CUTE80-STR
- Dataset SVHN-STR: https://huggingface.co/datasets/tysirai/SVHN-STR
- Dataset COCO-Text-V2-STR: https://huggingface.co/datasets/tysirai/COCO-Text-V2-STR
- Dataset TextZoom-STR: https://huggingface.co/datasets/tysirai/TextZoom-STR
- Dataset Union14M-L-STR: https://huggingface.co/datasets/tysirai/Union14M-L-STR
