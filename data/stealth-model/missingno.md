# stealth-model/missingno

## Resumen

MISSINGNO. es el nombre de una cuantizacion GGUF publicada por Stealth Models del modelo Beam 1.0 (501B-A23B), desarrollado por Reflection AI. La model card documenta el rastreo del modelo: MISSINGNO. aparecio como demo anonima el 10 de octubre de 2026 y se revelo el 16 de octubre de 2026 como Beam 1.0, con pesos abiertos bajo licencia Apache 2.0. Este repositorio contiene exclusivamente los ficheros GGUF en formato IQ2_XXS para su ejecucion con llama.cpp.

El modelo base es un transformer de tipo Mixture-of-Experts con 501.267.612.352 parametros totales y 23B activos (segun el sufijo A23B del identificador y los 52 expert layers citados en la model card). La longitud de contexto declarada es de 262.144 tokens. Su relevancia radica en que permite ejecutar un modelo de 501B en hardware de consumo o semiconsumo mediante cuantizacion agresiva a 2 bits y descarga de expertos a RAM del sistema.

La model card esta orientada a documentar la identidad del modelo y sus resultados en el benchmark propietario StealthMark, no a describir en detalle el entrenamiento. La informacion tecnica disponible sobre arquitectura y datos de entrenamiento es por tanto limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (52 expert layers) |
| Parametros totales | 501.267.612.352 (~501B) |
| Parametros activos | ~23B (sufijo A23B) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | GGUF IQ2_XXS (unica disponible en este repo) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (4 particiones, 134 GB) |
| Modelo base | reflection/Beam-1.0-501B-A23B |
| Entrada | Texto |
| Tool calls | Si, incluidas llamadas en paralelo |

## Arquitectura y entrenamiento

El modelo es un transformer Mixture-of-Experts de 501B parametros totales con aproximadamente 23B activos por token. La model card menciona explicitamente 52 expert layers, lo que se usa como parametro de configuracion en llama.cpp (`--n-cpu-moe 52`) para descargar todos los expertos a RAM del sistema. La ventana de contexto es de 262.144 tokens.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas especificas de inferencia mas alla de la propia arquitectura MoE. La model card indica que el tokenizer de Beam coincide con el de MiMo-V2.6-Pro en una prueba de conteo de tokens sobre 24 frases, dato que Stealth Models uso para identificar el modelo antes de su revelacion publica.

## Capacidades

- Generacion de texto conversacional.
- Razonamiento y resolucion de problemas (etiquetado como "reasoning" en los tags).
- Generacion de codigo (etiquetado como "coding").
- Uso de herramientas: soporte de tool calling, incluidas llamadas en paralelo.
- Capacidad de agente y razonamiento multi-paso derivada del soporte de tool calling.
- Capacidades multilingues: no disponible.
- Capacidades de vision: no disponibles (la entrada es solo texto; los resultados "Visual Intelligence" de StealthMark se refieren a tareas de evaluacion, no a entrada de imagen).
- Modo de razonamiento extendido: no disponible en la informacion proporcionada.

## Casos de uso

- Agentes de programacion autonomos: el modelo puede encadenar llamadas a herramientas en paralelo y mantener contexto de hasta 262.144 tokens, lo que permite trabajar sobre repositorios completos y ejecutar ciclos de edicion-verificacion dentro de un mismo contexto.
- Asistentes de desarrollo integrados en IDE: con tool calling y contexto largo puede gestionar conversaciones multi-turno sobre bases de codigo extensas, aunque la velocidad de ~846 tok/s en los tests de Stealth Models depende del hardware.
- Pipelines de generacion de codigo en produccion: la licencia Apache 2.0 permite uso comercial y el formato GGUF encaja en despliegues con llama.cpp o llama-server sin dependencias propietarias.
- Analisis de documentos extensos: la ventana de 262.144 tokens permite procesar informes, contratos o expedientes completos en una sola pasada sin fragmentacion.
- Atencion al cliente automatizada: soporta conversaciones multi-turno con contexto largo y llamadas a herramientas para consultar sistemas internos (pedidos, cuentas, tickets).
- Evaluacion comparativa de modelos: el repositorio sirve como referencia para reproducir los resultados de StealthMark sobre Beam 1.0 en hardware local.
- Investigacion sobre cuantizacion extrema: el fichero IQ2_XXS a 134 GB permite estudiar el impacto de la cuantizacion a 2 bits en un MoE de 501B con expertos descargados a CPU.

## Benchmarks y rendimiento

Los unicos resultados disponibles provienen del benchmark propietario StealthMark (version 1.10.3) aplicado a Beam 1.0 tal como lo publico Reflection AI:

| Prueba | Resultado |
|---|---|
| Benchmark score | 31.7 |
| General Intelligence | 32.0 |
| Visual Intelligence | 30.9 |
| Beach | 52.4 |
| Foresight | 49.4 |
| Raccoon | 46.3 |
| Selfie | 45.4 |
| Stitchlight | 40.4 |
| Latch | 37.3 |
| Last Hour | 36.0 |
| Ground Truth | 27.9 |
| Newton's Mirror | 21.7 |
| Mona Lisa | 0.7 |

Velocidad medida por Stealth Models: aproximadamente 846 tok/s. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM: el fichero IQ2_XXS ocupa 134 GB en 4 particiones. La model card recomienda maquinas con 192 GB de memoria o una GPU de 32 GB combinada con 128 GB de RAM del sistema.
- GPU recomendadas: no se especifican modelos concretos en la informacion disponible. La configuracion de referencia es una GPU de 32 GB con 128 GB de RAM.
- Consumer GPU: no cabe en una GPU de consumo por si sola; requiere descarga de expertos a RAM del sistema mediante `--n-cpu-moe`.
- Despliegue: llama.cpp / llama-server con los parametros `-ngl all --n-cpu-moe 52 -fa on --jinja --temp 0.7 --top-p 0.99`. En un Mac con 192 GB se puede omitir `--n-cpu-moe`.
- Ajuste de `--n-cpu-moe`: el valor 52 descarga todos los expert layers a RAM; se recomienda reducirlo mientras la GPU conserve memoria libre.
- Latencia y throughput: aproximadamente 846 tok/s segun las pruebas de Stealth Models (hardware no especificado).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Beam 1.0 (501B-A23B) | 501B totales / ~23B activos | 262.144 | Apache 2.0 | Pesos originales + GGUF | Modelo base de MISSINGNO. |
| MISSINGNO. (esta ficha) | 501B totales / ~23B activos | 262.144 | Apache 2.0 | GGUF IQ2_XXS | Cuantizacion de Beam 1.0 |
| MiMo-V2.6-Pro | no disponible | no disponible | no disponible | no disponible | Comparte tokenizer con Beam segun Stealth Models |

No se dispone de datos de rendimiento de MiMo-V2.6-Pro en la informacion proporcionada para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- La cuantizacion IQ2_XXS a 2 bits introduce perdida de precision significativa frente a los pesos originales; no se han publicado evaluaciones del impacto en calidad.
- La model card no documenta sesgos conocidos ni datos de entrenamiento, por lo que no es posible evaluar sesgos de forma rigurosa.
- Riesgo de alucinacion: no se ha publicado ninguna evaluacion especifica de fidelidad o alucinacion.
- Idiomas soportados: no disponible. No se puede confirmar el rendimiento en castellano.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y los datos de entrenamiento no estan documentados en esta ficha.
- El repositorio solo contiene GGUF IQ2_XXS; no hay cuantizaciones de mayor precision disponibles aqui.
- Los benchmarks presentados son de un benchmark propietario (StealthMark) y no comparables directamente con MMLU, HumanEval o GSM8K.
- El modelo base esta alojado en otro repositorio (reflection/Beam-1.0-501B-A23B); la disponibilidad y condiciones de ese repositorio deben verificarse por separado.
- La fecha de creacion del repositorio (2026-10-28) y los eventos descritos en la model card son posteriores al conocimiento de referencia; conviene verificar la vigencia de los enlaces.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/stealth-model/missingno
- Modelo base: https://huggingface.co/reflection/Beam-1.0-501B-A23B
- Guia de MISSINGNO.: https://stealthmodels.com/missingno
- Prueba de conteo de tokens: https://stealthmodels.com/missingno#tokenizer
- Benchmarks de Beam 1.0: https://stealthmodels.com/benchmarks/models/beam-1.0-501b-a23b
- Comparativa Beam vs MiMo-V2.6-Pro: https://stealthmodels.com/compare/beam-1.0-501b-a23b-vs-mimo-v2.6-pro
- StealthMark: https://stealthmark.ai/
- Modelo en StealthMark: https://stealthmark.ai/models/beam-1.0-501b-a23b
- Leaderboard de StealthMark: https://huggingface.co/spaces/stealth-model/stealthmark
- Web de Stealth Models: https://stealthmodels.com/
