# shashi0001/colexpand-column-expander-2.0b

## Resumen

colexpand-column-expander-2.0b es un modelo de generacion de texto de 1.720.574.976 parametros (aproximadamente 1,7B) desarrollado por el usuario shashi0001, obtenido mediante fine-tuning con LoRA (rango 16) sobre Qwen/Qwen3-1.7B-Base con los adaptadores fusionados en los pesos finales. Su tarea es expandir nombres de columnas cripticos de bases de datos a frases legibles en ingles: por ejemplo, `cust_nm_tx_dt` se convierte en `customer name transaction date`.

El modelo resuelve un problema muy concreto de catalogacion de datos y construccion de capas semanticas: los esquemas de bases de datos suelen usar abreviaturas opacas que dificultan la comprension y el gobierno del dato. El modelo acepta un formato de prompt fijo con la abreviatura y una lista opcional de pistas (hints) con abreviaturas ya resueltas por un glosario, de modo que el glosario cubre lo conocido y el modelo infiere el resto.

Es relevante por su enfoque especializado y ligero: un modelo de 1,7B parametros con licencia Apache 2.0, entrenado sobre 500.000 filas de entrenamiento del conjunto ColexPand mas variantes sinteticas y pares de fuentes publicas (SEC tickers, ROR, O*NET, Wikidata, MeSH, HPO, openFDA). Su ventana de contexto y su ambito quedan limitados a nombres de columna cortos (longitud maxima de entrenamiento de 64 tokens) y al idioma ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-1.7B-Base) con fine-tuning LoRA rango 16 fusionado |
| Parametros totales | 1.720.574.976 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible de forma explicita; longitud maxima de entrenamiento de 64 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el autor menciona carga en float16) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 6,9 GB |
| Modelo base | Qwen/Qwen3-1.7B-Base |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-1.7B-Base, un transformer decoder-only de 1,7B parametros, y se ajusta con LoRA de rango 16 cuyos adaptadores se fusionan en los pesos finales, de modo que la inferencia se realiza con el modelo completo sin necesidad de cargar adaptadores separados. El entrenamiento uso AdamW con schedule coseno, early stopping sobre la perdida de validacion, 1 epoca, batch size de 32 con acumulacion de gradiente de 2, learning rate de 0,0002 y longitud maxima de 64 tokens; la mejor perdida de evaluacion fue 0,7855.

Los datos de entrenamiento provienen de los splits procesados de ColexPand en formato `abbrev => phrase` (500.000 filas de entrenamiento, 50.000 de validacion y 50.000 de test), complementados con variantes sinteticas generadas a partir de frases canonicas, pares de fuentes publicas (SEC tickers, ROR, acronimos de O*NET, Wikidata) y pares verificados curados. Se usaron sinonimos de MeSH, O*NET, HPO y openFDA para generar variantes sinteticas, y se excluyeron del entrenamiento los codigos identificadores (aeropuertos, UN/LOCODE). No se menciona el uso de RLHF ni DPO.

La innovacion tecnica principal es el diseno del formato de prompt, que forma parte del modelo: `abbr: <nombre>` seguido de `hints: <pares clave=valor o none>` y `full:`. Las pistas permiten condicionar la expansion a un glosario externo, y la salida se normaliza siempre a palabras en minusculas.

## Capacidades

- Expansion de abreviaturas y nombres de columnas cripticos a frases legibles en ingles (`cust_nm_tx_dt` a `customer name transaction date`).
- Generacion de texto condicionada a un formato de prompt fijo con seccion de pistas (hints) para abreviaturas ya conocidas.
- Normalizacion de salida: siempre devuelve palabras en minusculas, lo que simplifica el postprocesado.
- Inferencia determinista recomendada (`do_sample=False`) con `max_new_tokens=40`, adecuada para tareas de extraccion corta.
- No dispone de capacidades de vision, audio, tool calling, agentes ni razonamiento multi-paso; es un modelo especializado en una unica tarea de expansion de texto.
- Soporte multilingue: no; solo ingles.

## Casos de uso

- Catalogacion de datos: expandir automaticamente nombres de columnas de un esquema SQL o de un catalogo de datos para generar descripciones legibles que alimenten un diccionario de datos revisado por una persona.
- Construccion de capas semanticas: sugerir nombres legibles para columnas cripticas al redactar un modelo semantico (por ejemplo, en dbt o en una herramienta de BI), usando el glosario corporativo como `hints` y dejando que el modelo resuelva las abreviaturas no cubiertas.
- Migracion de bases de datos heredadas: generar propuestas de renombrado de columnas en un proceso de modernizacion de esquemas, con revision humana posterior antes de aplicar cambios.
- Documentacion tecnica automatizada: producir descripciones de columnas para documentacion de API o de modelos de datos a partir de los nombres originales, reduciendo el trabajo manual de redaccion.
- Enriquecimiento de pipelines de gobierno del dato: integrar el modelo en un pipeline que procese lotes de nombres de columna y los pase a un glosario central para su validacion.
- Normalizacion de abreviaturas en conjuntos de datos publicos: expandir acronimos de dominios como salud (MeSH, HPO) o farmacia (openFDA) en nombres de campos, aprovechando que el entrenamiento incluyo sinonimos de esas fuentes.
- Asistencia en revision de esquemas: como primer borrador en herramientas de revision de cambios de esquema, donde el revisor acepta o corrige las expansiones propuestas.

## Benchmarks y rendimiento

La model card incluye una tabla de evaluacion con las columnas "Test set", "n", "Exact match" y "Word accuracy", pero no se han publicado valores numericos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3 GB en float16 segun el autor; en cuantizaciones de 8 bits o 4 bits el requisito seria menor, aunque el autor no publica cifras concretas.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para float16; el autor indica cargar con `AutoModelForCausalLM.from_pretrained(repo, dtype=torch.float16).to('cuda')`.
- Cabe en GPU de consumo: si, en tarjetas con 4 GB o mas de VRAM (por ejemplo, RTX 3050, RTX 4060, RTX 4090) en float16.
- En CPU: requiere aproximadamente el doble de RAM (unos 6 GB) y el autor advierte que es lento.
- Opciones de despliegue: transformers (`AutoModelForCausalLM`, `AutoTokenizer`), text-generation-inference (etiqueta `text-generation-inference` en el Hub) y endpoints compatibles (etiqueta `endpoints_compatible`). No se mencionan vLLM, llama.cpp ni Ollama en la informacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| colexpand-column-expander-2.0b | 1,72B | no disponible (entrenamiento a 64 tokens) | Expansion de abreviaturas de columnas | Apache 2.0 | Hugging Face (55 descargas) |
| Qwen/Qwen3-1.7B-Base | 1,7B | no disponible en la informacion | Generacion de texto general | Apache 2.0 | Hugging Face |
| Alternativas especificas de expansion de abreviaturas | no disponible | no disponible | no disponible | no disponible | no disponible |

El modelo base Qwen/Qwen3-1.7B-Base es el punto de partida directo y comparte arquitectura y tamano, pero no esta especializado en expansion de abreviaturas ni incluye el formato de prompt con pistas. No se dispone de informacion sobre otros modelos comparables de la misma categoria.

## Limitaciones y advertencias

- Modelo compacto: el autor advierte de errores en palabras poco familiares y abreviaturas ambiguas como `tx`, `cur` o `act`.
- Las abreviaturas sinteticas del entrenamiento difieren de como abrevian realmente las personas; se recomienda probar con los esquemas propios antes de confiar en el modelo.
- Solo ingles; la salida es siempre en palabras en minusculas, lo que puede no encajar con convenciones de nomenclatura que requieran mayusculas o camelCase.
- El formato de prompt es parte del modelo y debe respetarse exactamente; cambios en el formato degradan la calidad de la salida.
- Riesgo de alucinacion en expansiones de abreviaturas desconocidas; el autor indica que una persona debe revisar la salida.
- La licencia Apache 2.0 permite uso comercial, pero el modelo deriva de Qwen3-1.7B-Base, cuya licencia tambien es Apache 2.0 segun los metadatos.
- La tabla de evaluacion de la model card no contiene valores numericos, por lo que no hay cifras publicadas de exact match ni word accuracy.
- El repositorio ocupa 6,9 GB, un tamano considerable para un modelo de 1,7B parametros, probablemente por incluir pesos en varios formatos o checkpoints.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shashi0001/colexpand-column-expander-2.0b
- Modelo base Qwen3-1.7B-Base: https://huggingface.co/Qwen/Qwen3-1.7B-Base
