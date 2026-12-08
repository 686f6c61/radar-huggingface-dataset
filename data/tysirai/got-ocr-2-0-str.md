# tysirai/GOT-OCR-2.0-STR

## Resumen

GOT-OCR-2.0-STR es un modelo de reconocimiento de texto en escena (scene text recognition, STR) publicado en Hugging Face por el usuario tysirai bajo el identificador `tysirai/GOT-OCR-2.0-STR`. Se trata de un modelo de visión-lenguaje (VLM) orientado a la transcripción de texto presente en imagenes, derivado del trabajo GOT-OCR 2.0 referenciado en el paper arXiv:2409.01704. El repositorio se distribuye como un modelo alojado ("hosted") dentro de la infraestructura de tysirai, con licencia Apache-2.0 tanto para codigo como para pesos.

La relevancia de esta ficha radica en que el modelo declara resultados de reconocimiento de texto sobre un conjunto amplio de benchmarks clasicos de STR (IIIT5K, SVT, IC03, IC13, IC15, SVTP, CUTE80, SVHN, COCO-Text-V2, TextZoom y los subconjuntos de Union14M-L), lo que permite evaluar su comportamiento en dominios muy distintos: texto recortado, texto en escena natural, texto curvado, artistico y multi-orientado.

No obstante, la informacion disponible es limitada: el repositorio ocupa 0.0 GB, la libreria declarada es `tysirai`, no se especifican parametros, longitud de contexto ni idiomas soportados, y todos los resultados de benchmarks aparecen marcados como no verificados (`verified: false`). El modelo debe evaluarse con cautela y validarse de forma independiente antes de usarlo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM (vision-lenguaje) segun tags; detalles no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (codigo y pesos); datos de entrenamiento no revelados |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se etiqueta como `vlm` (vision-lenguaje) y se asocia al paper arXiv:2409.01704, correspondiente a GOT-OCR 2.0. La model card no detalla la arquitectura interna (encoder visual, proyector y decodificador de lenguaje), el numero de parametros, la composicion del dataset de entrenamiento ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se especifica el numero de tokens de entrenamiento ni la estrategia de alineacion vision-texto.

La unica informacion tecnica concreta es que el modelo se distribuye en formato safetensors y que su tarea declarada es `str/recognition` (reconocimiento de texto en escena). El campo `training_data: undisclosed` en la metadata confirma que la composicion del corpus de entrenamiento no se hace publica, lo que impide auditar sesgos o cobertura linguistica.

## Capacidades

- Reconocimiento de texto en escena (STR): transcripcion de texto presente en imagenes, incluyendo texto recortado y texto en escena natural.
- Manejo de texto curvado y multi-orientado, segun los subconjuntos de Union14M-L evaluados (`curve`, `multi-oriented`, `artistic`).
- Reconocimiento de texto artistico y estilizado (subconjunto `artistic` de Union14M-L).
- Procesamiento de texto en imagenes de documentos y escenas naturales (COCO-Text-V2, TextZoom).
- Reconocimiento de digitos y texto numerico (SVHN).
- No se documenta soporte de tool calling, function calling, agentes ni modo de razonamiento explicito.
- Capacidades multilingues: no disponibles (no se declaran idiomas).

## Casos de uso

- Digitalizacion de documentos escaneados: el modelo puede transcribir texto en imagenes de documentos, adecuado por sus resultados en TextZoom (91,4 % de word accuracy) y COCO-Text-V2 (72,28 %).
- Lectura de matriculas y senalizacion: el reconocimiento de texto en escenas naturales (SVT 93,2 %, IC13 95,62 %) lo hace util para tareas de lectura de carteles y rotulos en imagenes capturadas en exterior.
- Procesamiento de tickets y recibos: la capacidad de reconocer texto impreso en recortes (IIIT5K 96,73 %) permite integrarlo en pipelines de extraccion de datos de facturas y tickets.
- Analisis de imagenes de redes sociales: el reconocimiento de texto artistico y estilizado (subconjunto `artistic` 60,78 %) sirve para extraer texto de memes, carteles y publicaciones con tipografias no estandar.
- Reconocimiento de texto en imagenes aereas o de satelite: el subconjunto `multi-oriented` (40,69 %) sugiere utilidad limitada pero aprovechable en escenarios de texto rotado, siempre con validacion previa.
- Moderacion de contenido basada en texto en imagen: permite detectar texto ofensivo incrustado en imagenes, aunque el rendimiento en escenas complejas (IC15 84,4 %) exige umbrales conservadores.
- Automatizacion de accesibilidad: transcripcion de texto en imagenes para lectores de pantalla, apoyandose en los buenos resultados en texto recortado y en escena controlada.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (todos marcados como `verified: false`; fuente: TysirAI STR board 2026.3, run `64f9b1c7cf42c9e5`):

| Dataset | Word accuracy (%) | 1 - NED (%) |
|---|---|---|
| IIIT5K | 96,73 | 98,71 |
| SVT | 93,20 | 97,71 |
| IC03 | 94,95 | 97,31 |
| IC13 | 95,62 | 98,13 |
| IC15 | 84,40 | 93,30 |
| SVTP | 87,44 | 94,32 |
| CUTE80 | 92,71 | 96,72 |
| SVHN | 80,00 | 80,42 |
| COCO-Text-V2 (valid) | 72,28 | 84,27 |
| TextZoom | 91,40 | 95,11 |
| Union14M-L curve | 72,84 | 89,67 |
| Union14M-L multi-oriented | 40,69 | 60,89 |
| Union14M-L artistic | 60,78 | 84,03 |

No se han publicado en la informacion disponible resultados de benchmarks generales (MMLU, HumanEval, GSM8K) ni comparaciones con otros modelos en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no se declaran parametros ni tamano del modelo; el repositorio ocupa 0.0 GB, lo que sugiere pesos no incluidos o muy ligeros, pero no permite estimar VRAM).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no disponible (la libreria declarada es `tysirai`, sin soporte documentado en vLLM, llama.cpp, Ollama o TGI).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye comparaciones con otros modelos de STR o VLM, ni datos de parametros, contexto o licencia de alternativas que permitan una tabla comparativa fiable.

## Limitaciones y advertencias

- Todos los resultados de benchmarks estan marcados como no verificados (`verified: false`); deben validarse de forma independiente antes de usarlos como referencia.
- El rendimiento cae drasticamente en escenarios complejos: 40,69 % en Union14M-L multi-oriented y 60,78 % en artistic, frente a mas del 90 % en texto recortado.
- El rendimiento en SVHN (80,00 %) y COCO-Text-V2 (72,28 %) indica limitaciones en texto numerico y en escenas naturales densas.
- La composicion del dataset de entrenamiento no se revela (`training_data: undisclosed`), lo que impide evaluar sesgos y cobertura linguistica.
- No se declaran idiomas soportados; el uso multilingue no esta garantizado.
- No se documentan parametros, contexto ni cuantizaciones, lo que dificulta planificar el despliegue.
- Licencia Apache-2.0 permite uso comercial, pero la falta de transparencia sobre datos de entrenamiento puede implicar riesgos legales no evaluados.
- El repositorio ocupa 0.0 GB, lo que sugiere que los pesos podrian no estar incluidos o distribuirse por otra via; conviene verificar la disponibilidad real de los artefactos.
- Riesgo de alucinacion en la transcripcion de texto inexistente o degradado, especialmente en imagenes de baja calidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tysirai/GOT-OCR-2.0-STR
- Paper GOT-OCR 2.0: https://arxiv.org/abs/2409.01704
- Resultados del leaderboard STR (fuente de benchmarks): https://huggingface.co/datasets/tysirai/STR-Leaderboard-results/tree/2026.3
