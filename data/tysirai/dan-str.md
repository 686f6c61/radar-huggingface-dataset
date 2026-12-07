# tysirai/DAN-STR

## Resumen

DAN-STR es un modelo de reconocimiento de texto en escena (scene text recognition, STR), es decir, un sistema de vision por computador que transcribe el texto contenido en imagenes del mundo real: rotulos, senalizacion, matricula de vehiculos, carteles o capturas de pantalla. Lo desarrolla el usuario tysirai y se distribuye con licencia MIT tanto para el codigo como para los pesos, lo que facilita su uso comercial sin restricciones adicionales. El modelo resuelve el problema de convertir una imagen recortada que contiene una palabra o linea de texto en la cadena de caracteres correspondiente.

Se trata de un modelo compacto, con 18.231.967 parametros totales y un repositorio de apenas 0,1 GB, lo que lo hace muy ligero para despliegue en produccion o en hardware modesto. La model card lo etiqueta con la tarea `str/recognition` y lo entrena sobre los datasets sinteticos MJSynth y SynthText, un enfoque clasico en el campo del reconocimiento de texto en escena. La arquitectura concreta no se detalla en la informacion disponible, aunque el nombre "DAN" sugiere una red de tipo attention o de alineamiento, y el tag `arxiv:1912.10205` apunta al paper de referencia asociado.

Su relevancia actual radica en que ofrece un reconocedor de texto ligero, con licencia permisiva y resultados publicados en el conjunto estandar de benchmarks de STR (IIIT5K, SVT, IC03, IC13, IC15, SVTP, CUTE80, entre otros), lo que permite evaluarlo rapidamente frente a alternativas comerciales o de mayor tamano. No obstante, los resultados en dominios dificiles como texto curvo, multi-orientado o escenas naturales no acotadas son notablemente bajos, lo que delimita su ambito de aplicacion realista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de reconocimiento de texto en escena, probablemente red neuronal con atencion; tag arxiv:1912.10205) |
| Parametros totales | 18.231.967 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (entrenado sobre MJSynth y SynthText, predominantemente ingles) |
| Licencia | MIT (codigo, pesos); datos de entrenamiento: desconocido |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo. El nombre DAN-STR y el tag `arxiv:1912.10205` sugieren una red de reconocimiento de texto con mecanismo de atencion o alineamiento, pero no se confirma en la model card. El modelo cuenta con 18.231.967 parametros, un tamano propio de reconocedores de texto ligeros disenados para inferencia rapida.

El entrenamiento se realizo sobre dos datasets sinteticos ampliamente usados en el campo: MJSynth (texto renderizado sobre fondos variados) y SynthText (texto sintetico incrustado en imagenes naturales). No se especifica el numero de tokens ni de imagenes de entrenamiento, ni si hubo etapas de ajuste fino supervisado, RLHF o similares. Tampoco se documentan innovaciones tecnicas concretas como decodificacion especulativa o atencion lineal.

## Capacidades

- Reconocimiento de texto en escena (STR): transcribe palabras o lineas de texto contenidas en imagenes recortadas.
- Tarea de image-to-text segun el model-index, orientada a la lectura de texto en imagenes.
- Entrenado sobre datos sinteticos (MJSynth, SynthText), lo que le aporta cierta robustez ante variaciones de fuente y fondo.
- No se documenta soporte de tool calling, function calling ni capacidades de agente.
- No se documenta modo thinking, vision general (mas alla de OCR), audio ni otras capacidades especiales.
- Capacidades multilingues: no disponibles; el entrenamiento con MJSynth y SynthText sugiere un sesgo hacia el alfabeto latino y el ingles.

## Casos de uso

- Digitalizacion de documentos escaneados: el modelo puede transcribir recortes de texto impreso en documentos, facturas o formularios, aprovechando su entrenamiento con texto sintetico renderizado y su bajo coste computacional.
- Lectura de matriculas y senalizacion en imagenes controladas: adecuado para recortes bien delimitados de texto horizontal, como placas o carteles frontales, donde el modelo alcanza precisiones cercanas al 88-90 % en benchmarks como IIIT5K o IC03.
- Preprocesado en pipelines de OCR: puede actuar como etapa de reconocimiento de palabra sobre recortes generados por un detector de texto, integrándose en un sistema OCR completo.
- Moderacion y extraccion de texto en capturas de pantalla: util para extraer texto de imagenes de interfaz con tipografia limpia, un dominio cercano al texto renderizado sinteticamente.
- Indexacion de imagenes con texto para busqueda: permite enriquecer metadatos de imagenes con el texto detectado, habilitando busqueda por contenido textual.
- Prototipado e investigacion en STR: su licencia MIT y su tamano reducido lo hacen idoneo como linea base reproducible para experimentos academicos o para comparar con reconocedores mas pesados.
- Despliegue en dispositivos con recursos limitados: con 18 millones de parametros y pesos safetensors de ~0,1 GB, puede ejecutarse en CPU o GPUs de gama baja para tareas de reconocimiento puntual.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados, `verified: false`), sobre la tarea image-to-text:

| Dataset | Word accuracy (%) | 1 - NED (%) |
|---|---|---|
| IIIT5K | 90,27 | 95,25 |
| SVT | 88,72 | 94,88 |
| IC03 | 89,82 | 94,07 |
| IC13 | 88,13 | 92,63 |
| IC15 | 71,59 | 84,94 |
| SVTP | 79,38 | 90,28 |
| CUTE80 | 84,03 | 93,17 |
| SVHN | 53,63 | 54,82 |
| COCO-Text-V2 (valid) | 55,06 | 70,37 |
| TextZoom | 82,48 | 89,05 |
| Union14M-L curve | 33,43 | 65,26 |
| Union14M-L multi-oriented | 3,65 | 19,36 |
| Union14M-L artistic | 38,67 | 72,82 |

Los mejores resultados se concentran en benchmarks de texto horizontal y relativamente limpio (IIIT5K, IC03, SVT), mientras que el rendimiento cae drasticamente en texto multi-orientado (3,65 % de word accuracy) y en escenas naturales no acotadas como SVHN o COCO-Text-V2.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 18,2 millones de parametros, el modelo en precision completa ocupa del orden de decenas de MB, y en cuantizacion de 8 o 4 bits aun menos (estimacion orientativa, no confirmada por el autor).
- GPU recomendadas: cualquier GPU moderna es suficiente; para lotes grandes se puede usar A100 o H100, aunque no son necesarias. Una RTX 4090 o incluso GPUs de gama media-baja cubren el caso de uso sin problema.
- Cabe en GPU de consumo: si, practicamente en cualquier GPU consumer e incluso en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: no se documentan integraciones especificas con vLLM, llama.cpp, Ollama o TGI (no es un modelo de lenguaje, por lo que estas herramientas no aplican directamente). El formato safetensors permite cargarlo con frameworks de vision habituales; la libreria indicada es `tysirai`, propietaria del autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tysirai/DAN-STR | 18,2 M | imagen de texto recortado | IIIT5K 90,27 %; IC15 71,59 % | MIT | Hugging Face |
| Alternativas de STR ligeras (p. ej. CRNN, Rosetta) | no disponible | imagen de texto recortado | no disponible | variable | variable |
| Reconocedores STR basados en transformer (p. ej. ABINet, PARSeq) | no disponible | imagen de texto recortado | no disponible | variable | variable |

No se dispone de datos comparativos verificados en la informacion proporcionada para establecer una comparacion cuantitativa con alternativas concretas; los modelos citados son referencias genericas del campo y sus cifras no estan confirmadas aqui.

## Limitaciones y advertencias

- Los resultados de benchmarks estan declarados por el autor y marcados como no verificados (`verified: false`); deben tomarse con cautela.
- Rendimiento muy bajo en texto multi-orientado (3,65 % de word accuracy en Union14M-L multi-oriented) y en texto artistico o curvo, lo que limita su uso en escenas naturales complejas.
- Resultados pobres en dominios como SVHN (53,63 %) y COCO-Text-V2 (55,06 %), tipicos de texto en escenas no acotadas.
- Entrenado sobre datos sinteticos (MJSynth, SynthText); la composicion exacta y la cobertura linguistica no estan documentadas, y el soporte multilingue no esta confirmado.
- Riesgo de alucinacion de caracteres: como todo modelo de reconocimiento, puede producir transcripciones plausibles pero incorrectas en imagenes de baja calidad o con tipografias no vistas.
- Licencia MIT para codigo y pesos, lo que permite uso comercial; sin embargo, la licencia de los datos de entrenamiento figura como "desconocida", lo que conviene revisar antes de un despliegue comercial.
- No se documentan sesgos especificos, pero al entrenarse con datos sinteticos puede presentar sesgos hacia ciertas fuentes o estilos de texto.
- La arquitectura y los detalles de entrenamiento no estan publicados, lo que dificulta la reproducibilidad y el analisis de fallos.

## Enlaces

- Hugging Face: https://huggingface.co/tysirai/DAN-STR
- Paper de referencia (tag arxiv:1912.10205): https://arxiv.org/abs/1912.10205
- Resultados del leaderboard STR (TysirAI str board 2026.3): https://huggingface.co/datasets/tysirai/STR-Leaderboard-results/tree/2026.3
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
