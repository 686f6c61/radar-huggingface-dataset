# RobbieHolland/Glyph-research

## Resumen

Glyph-research es un repositorio de pesos de autoencoders dispersos (sparse autoencoders, SAE) y diccionarios de conceptos preentrenados, publicados por RobbieHolland como parte del sistema Glyph, un motor de interpretabilidad orientado al descubrimiento cientifico sobre datos clinicos. No es un modelo generativo de lenguaje, sino un conjunto de artefactos de interpretabilidad: tres checkpoints SAE (`sae_image.ckpt`, `sae_findings.ckpt`, `sae_labs.ckpt`) que descomponen activaciones de modelos fundacionales aplicados a imagenes medicas, hallazgos radiologicos y analiticas de laboratorio en conceptos interpretables.

El repositorio acompana al articulo "Glyph: An Interpretability Engine for AI-Driven Scientific Discovery in Clinical Data" (arXiv:2611.08922) y se carga mediante la libreria `glyph-discovery>=0.2.3` con identificadores como `"ct-merlin"`, `"findings-qwen3"` o `"labs-loinc"`. Su relevancia radica en que expone representaciones internas de modelos clinicos como conceptos legibles por humanos, lo que permite auditar, formular y contrastar hipotesis sobre datos de salud con trazabilidad estadistica.

El repositorio ocupa 0,2 GB, esta distribuido bajo licencia MIT y registra 45 descargas y 1 like en el momento de la consulta. El pipeline declarado en Hugging Face es `feature-extraction` y el unico idioma listado es ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Autoencoder disperso (sparse autoencoder) sobre activaciones de modelos fundacionales; arquitectura de diccionario definida en `config.json` |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | No disponible; los checkpoints se distribuyen en formato `.ckpt` |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT (solo para los pesos SAE y activos Glyph del repositorio) |
| Formato de pesos | Checkpoints PyTorch (`.ckpt`) acompanados de `config.json`, `normalization.yaml` e `interpretations.csv` |

## Arquitectura y entrenamiento

El repositorio contiene tres autoencoders dispersos preentrenados: uno para imagenes (`sae_image.ckpt`), uno para hallazgos radiologicos (`sae_findings.ckpt`) y uno para analiticas de laboratorio (`sae_labs.ckpt`). Cada SAE proyecta activaciones de un modelo fundacional subyacente (los identificadores `"ct-merlin"`, `"findings-qwen3"` y `"labs-loinc"` sugieren los modelos de origen) sobre un diccionario disperso de conceptos, de modo que cada activacion se expresa como una combinacion rala de caracteristicas interpretables. La arquitectura concreta del diccionario, las dimensiones y las referencias a activos se especifican en `config.json`, que Glyph valida al cargar el checkpoint.

El repositorio incluye `normalization.yaml` con las estadisticas de normalizacion de entrada originales y `interpretations.csv`, que asigna a cada concepto una descripcion en lenguaje natural generada mediante un pipeline de AutoInterp. Segun la model card, las descripciones se usan directamente sin fichero de anotacion adicional; los valores de precision ausentes indican que la redaccion actual no tiene evaluacion held-out asociada, y los recuentos de muestras y metadatos temporales se conservan como procedencia del pipeline. Los pesos, indices de concepto, activaciones y asociaciones agregadas no cambian con las actualizaciones de anotacion. No se especifican en la informacion disponible el numero de tokens, la composicion del dataset de entrenamiento ni si se empleo RLHF o DPO, algo esperable al no tratarse de un modelo generativo.

## Capacidades

- Extraccion de caracteristicas interpretables sobre activaciones de modelos clinicos (imagen, hallazgos radiologicos y analiticas de laboratorio).
- Descomposicion dispersa de representaciones en conceptos con descripcion textual asociada via `interpretations.csv`.
- Soporte de AutoInterp con trazabilidad de procedencia (recuentos de muestras y metadatos temporales).
- Carga programatica mediante `Glyph.from_pretrained(...)` en `glyph-discovery>=0.2.3`, con validacion de dimensiones de diccionario y checkpoint.
- Aplicacion de normalizacion original y codificador disperso integrados en la libreria.
- No soporta generacion de texto, tool calling, agentes, vision directa ni capacidades multilingues: es un componente de interpretabilidad, no un modelo de proposito general.

## Casos de uso

- Auditoria de modelos clinicos: cargando `sae_findings.ckpt` con `Glyph.from_pretrained("findings-qwen3")` se pueden inspeccionar los conceptos activados ante un hallazgo radiologico concreto y verificar si el modelo se apoya en senales clinicamente plausibles o en artefactos.
- Descubrimiento de hipotesis en datos de laboratorio: `sae_labs.ckpt` (`"labs-loinc"`) permite mapear asociaciones agregadas entre conceptos de analiticas y resultados, sirviendo de base para formular hipotesis contrastables con trazabilidad estadistica.
- Analisis de imagen medica: `sae_image.ckpt` (`"ct-merlin"`) descompone activaciones de un modelo de imagen en conceptos interpretables, util para estudiar que patrones visuales disparan una prediccion.
- Investigacion de sesgos y atajos: al disponer de descripciones por concepto y asociaciones agregadas, es posible detectar conceptos correlacionados con variables no clinicas y documentar sesgos antes de desplegar un modelo.
- Validacion de interpretabilidad reproducible: los checkpoints y indices de concepto son identicos a la release original, lo que permite reproducir analisis publicados con `glyph-discovery>=0.2.3`.
- Integracion en pipelines de investigacion clinica: el repositorio puede incorporarse a flujos que carguen `config.json`, apliquen `normalization.yaml` y exporten activaciones y asociaciones para analisis posteriores en notebooks o sistemas de informes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El repositorio completo ocupa 0,2 GB, por lo que los checkpoints son ligeros, pero la memoria necesaria depende del modelo fundacional cuyas activaciones se descomponen.
- GPU recomendadas: no disponible. Al tratarse de SAE sobre activaciones, la carga computacional dominante proviene del modelo de origen (`ct-merlin`, `findings-qwen3`, `labs-loinc`), cuyos requisitos no se detallan.
- Compatibilidad con GPU de consumo: no disponible; depende del modelo fundacional subyacente.
- Opciones de despliegue: carga mediante la libreria `glyph-discovery>=0.2.3` con `Glyph.from_pretrained(...)`. No se indica soporte para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Glyph-research (RobbieHolland) | SAE sobre activaciones clinicas | No disponible | No aplica | MIT | Hugging Face, 0,2 GB |
| RobbieHolland/HypothesisExtractor | Release previa de los mismos SAE | No disponible | No aplica | No disponible | Hugging Face |
| SAE genericos de interpretabilidad (p. ej. diccionarios de caracteristicas de LLM) | SAE sobre activaciones de LLM | No disponible | No aplica | Variable | Hugging Face |

La model card indica que los SAE preentrenados se publicaron previamente en `RobbieHolland/HypothesisExtractor`; los checkpoints e indices de concepto son identicos a esa release original. No se dispone de datos comparativos de rendimiento frente a otras alternativas.

## Limitaciones y advertencias

- No es un modelo generativo: no debe usarse para generacion de texto, codigo, matematicas ni tareas de chat.
- Solo soporta ingles (`en`) y esta orientado a datos clinicos; su aplicabilidad fuera de ese dominio no esta documentada.
- La licencia MIT cubre unicamente los pesos SAE y activos Glyph del repositorio; no cubre modelos fundacionales de terceros ni datasets clinicos, datos a nivel de estudio o conjuntos de asociaciones enlazados, que mantienen sus propias licencias y condiciones de acceso.
- Las descripciones de conceptos en `interpretations.csv` pueden no tener evaluacion held-out asociada cuando falta el valor de precision; la calidad de la interpretacion depende del pipeline de AutoInterp.
- Riesgo de sesgo y alucinacion: no evaluado en la informacion disponible; al operar sobre datos clinicos, los conceptos y asociaciones reflejan los sesgos de los modelos y datasets de origen.
- Requiere la libreria `glyph-discovery>=0.2.3` y no es compatible con `AutoModel` de Transformers, lo que limita su integracion en stacks estandar.
- El recuento de descargas de Hugging Face no incluye descargas previas solo de checkpoints, por lo que la cifra de 45 no refleja el uso total historico.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RobbieHolland/Glyph-research
- Articulo: https://huggingface.co/papers/2611.08922 (arXiv:2611.08922)
- Repositorio de codigo y demos: https://github.com/StanfordMIMI/Glyph
- Release previa: https://huggingface.co/RobbieHolland/HypothesisExtractor
- Licencia: https://huggingface.co/RobbieHolland/Glyph-research/blob/main/LICENSE
