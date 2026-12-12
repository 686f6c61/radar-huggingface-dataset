# shashi0001/colexpand-column-expander-2.0b

## Resumen

colexpand-column-expander-2.0b es un modelo de lenguaje de 1.720 millones de parametros especializado en una tarea muy concreta: expandir nombres de columnas cripticos de bases de datos a frases legibles en ingles. Por ejemplo, transforma `cust_nm_tx_dt` en `customer name transaction date`. Lo desarrolla el usuario shashi0001 y parte del modelo base Qwen/Qwen3-1.7B-Base, sobre el que se aplico un ajuste fino con LoRA (rango 16) cuyos pesos se fusionaron en el modelo final.

El modelo resuelve un problema recurrente en ingenieria de datos y catalogacion: los esquemas heredados emplean abreviaturas opacas que dificultan la comprension del dato y la construccion de capas semanticas. En lugar de depender exclusivamente de un glosario de abreviaturas conocidas, el modelo completa los huecos adivinando el significado de las que no estan documentadas, aceptando ademas pistas (`hints`) sobre abreviaturas ya resueltas.

Es relevante por su enfoque de proposito unico: un modelo pequeno (unos 3 GB en 16 bits) que cabe en GPU de consumo y que se integra en un flujo de catalogacion asistida con revision humana. La licencia Apache 2.0 y el formato safetensors estandar de transformers facilitan su adopcion. No obstante, sus metricas de evaluacion son modestas (23,5 % de coincidencia exacta en el conjunto de test), por lo que debe tratarse como un asistente de sugerencias, no como un oraculo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Qwen3-1.7B-Base) |
| Parametros totales | 1.720.574.976 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrenamiento con longitud maxima de 96 tokens) |
| Tipos de cuantizacion | no disponible (el autor menciona carga en 16 bits, `float16`) |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de tipo causal para generacion de texto, heredado de Qwen3-1.7B-Base. Sobre esa base se aplico un ajuste fino supervisado con LoRA de rango 16, optimizador AdamW, schedule coseno y early stopping sobre la perdida de validacion. Los hiperparametros declarados son: 2 epocas, batch size de 32 con acumulacion de gradiente de 2, learning rate 0,0002 y longitud maxima de 96 tokens. La mejor perdida de evaluacion fue 1,6781. Los pesos del adaptador se fusionaron en los pesos base, de modo que el repositorio se carga como un modelo denso estandar.

Los datos de entrenamiento proceden de los splits procesados de ColexPand en formato `abbrev => phrase`, con 218.691 filas de entrenamiento, 2.000 de validacion y 2.000 de test. Se complementaron con variantes sinteticas generadas a partir de frases canonicas, pares de fuentes publicas (tickers de la SEC, ROR, acronimos de O*NET, Wikidata) y pares verificados curados manualmente. Para generar sinonimos sinteticos se usaron MeSH, O*NET, HPO y openFDA; los codigos identificadores (aeropuertos, UN/LOCODE) se excluyeron del entrenamiento. El formato de prompt (`abbr: ...\nhints: ...\nfull:`) forma parte del modelo y debe respetarse literalmente, y la salida es siempre en minusculas.

## Capacidades

- Expansion de abreviaturas en nombres de columnas de bases de datos a frases legibles en ingles.
- Aceptacion de pistas (`hints`) que orientan la expansion de abreviaturas ambiguas ya resueltas por un glosario.
- Generacion de texto causal generica, heredada del modelo base Qwen3-1.7B.
- Salida normalizada: siempre palabras en minusculas, sin puntuacion adicional.
- No dispone de tool calling ni function calling documentados.
- No dispone de modo de razonamiento (thinking) ni de vision o audio.
- Capacidad multilingue limitada al ingles.
- No se documenta soporte de agentes ni razonamiento multi-paso.

## Casos de uso

- Catalogacion de datos heredados: dado un esquema con columnas cripticas, el modelo sugiere nombres legibles para cada una, que un ingeniero de datos revisa antes de publicar el catalogo. Es adecuado porque su tarea esta acotada y la revision humana mitiga los errores.
- Construccion de una capa semantica: al definir metricas y dimensiones sobre un almacen de datos, el modelo propone nombres descriptivos que sirven como punto de partida para las definiciones de negocio.
- Documentacion automatica de bases de datos: en un pipeline que recorre el esquema y genera descripciones, el modelo completa las abreviaturas no cubiertas por un glosario interno.
- Migracion de sistemas: al trasladar tablas de un sistema antiguo a uno nuevo, el modelo ayuda a mapear nombres abreviados a nombres normalizados, con validacion posterior.
- Enriquecimiento de glosarios: el modelo sugiere expansiones para abreviaturas desconocidas que, tras verificacion, se incorporan al glosario de la organizacion, mejorando las pasadas siguientes con `hints`.
- Asistencia en dominios regulados con vocabulario conocido: en banca y salud, donde el modelo obtiene sus mejores resultados (48,6 % y 54,7 % de precision por palabra), puede proponer nombres para columnas financieras o clinicas con revision obligatoria.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre los conjuntos de test:

| Conjunto de test | n | Coincidencia exacta | Precision por palabra |
|---|---:|---:|---:|
| valid | 2.000 | 23,4 % | 38,2 % |
| test | 2.000 | 23,5 % | 38,2 % |
| test/banking_finance | 903 | 29,6 % | 48,6 % |
| test/general_business | 665 | 6,5 % | 13,4 % |
| test/healthcare_pharma | 432 | 37,0 % | 54,7 % |

No se han publicado comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: unos 3 GB en 16 bits (`float16`) para cargar los pesos; el autor indica que en CPU requiere aproximadamente el doble en RAM y es lento.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para inferencia en 16 bits; tarjetas de consumo como RTX 3060, RTX 4060 o superiores son suficientes.
- Cabe en GPU de consumo: si, con holgura a partir de 6 GB de VRAM.
- Opciones de despliegue: transformers (`AutoModelForCausalLM`), text-generation-inference (etiqueta `text-generation-inference` en el repo) y endpoints compatibles. No se documenta soporte explicito de llama.cpp, Ollama o vLLM.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| colexpand-column-expander-2.0b | 1,72 B | no disponible | Expansion de nombres de columnas | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-1.7B-Base | 1,72 B | no disponible | Generacion de texto general | Apache 2.0 | Hugging Face |
| Modelos especializados en expansion de abreviaturas | no disponible | no disponible | Expansion de abreviaturas | no disponible | no disponible |

La comparacion con alternativas especializadas en la misma tarea no esta disponible en la informacion proporcionada. Frente a su modelo base, la diferencia es el ajuste fino especifico para la tarea, a costa de perder generalidad.

## Limitaciones y advertencias

- Precision limitada: 23,5 % de coincidencia exacta y 38,2 % de precision por palabra en el conjunto de test; el rendimiento cae drasticamente en dominios de negocio general (6,5 % de coincidencia exacta).
- Errores esperables en palabras poco frecuentes y abreviaturas ambiguas como `tx`, `cur` o `act`.
- Las abreviaturas sinteticas del entrenamiento no reflejan necesariamente como abrevian las personas en la practica; el autor recomienda probar sobre los propios esquemas antes de confiar en el modelo.
- Solo ingles: no soporta otros idiomas.
- La salida es siempre en minusculas, lo que puede no encajar con convenciones de nomenclatura que requieran mayusculas o separadores.
- El formato de prompt es fijo y forma parte del modelo; alterarlo degrada los resultados.
- Uso previsto con revision humana: no debe emplearse para generar nombres de forma desatendida en produccion.
- Licencia Apache 2.0: permite uso comercial, pero no se documentan garantias ni soporte.
- Riesgo de alucinacion inherente a un modelo generativo de este tamano; las expansiones deben validarse contra el esquema real.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shashi0001/colexpand-column-expander-2.0b
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B-Base
