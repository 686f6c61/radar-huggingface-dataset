# stealth-model/cat-jam

## Resumen

Cat Jam es el nombre en clave de un modelo de lenguaje de tipo preview (vista previa) desarrollado por Stealth Models y posteriormente atribuido a Reflection AI. Aparecio el 13 de octubre de 2026 como modelo stealth orientado a codigo agentico rapido y fue revelado el 16 de octubre de 2026 como una demostracion previa de Beam 1.0, el modelo definitivo publicado por Reflection AI bajo licencia Apache 2.0. Su interes principal radica en su ventana de contexto de 1.048.576 tokens y en su soporte de tool calling, caracteristicas pensadas para tareas de razonamiento de multiples pasos y generacion de codigo.

La model card no detalla la arquitectura interna, el numero de parametros ni el proceso de entrenamiento. El repositorio de Hugging Face asociado a Cat Jam tiene un tamano de 0,0 GB, lo que sugiere que no contiene pesos del modelo, sino material descriptivo y de evaluacion. Los pesos operativos se distribuyen a traves del modelo sucesor (Beam 1.0) y de los archivos GGUF publicados en el repositorio `stealth-model/missingno`.

La relevancia actual de Cat Jam es principalmente historica y de trazabilidad: documenta la transicion de un preview anonimo a un modelo abierto con licencia permisiva. Las evaluaciones publicadas corresponden al modelo Beam 1.0 ya liberado, no a un artefacto independiente de Cat Jam, por lo que cualquier uso en produccion deberia dirigirse al modelo sucesor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | IQ2_XXS (formato GGUF publicado para el modelo sucesor) |
| Idiomas soportados | no disponible |
| Licencia | CC BY 4.0 (Cat Jam); Apache 2.0 (Beam 1.0) |
| Formato de pesos | no disponible para Cat Jam; GGUF para el sucesor |
| Entrada | Texto |
| Tool calling | Si |
| Desarrollador | Reflection AI (revelado el 16 de octubre de 2026) |
| Primera aparicion | 13 de octubre de 2026 |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna de Cat Jam en la documentacion proporcionada. La model card no especifica si se trata de un transformer denso, un modelo de mezcla de expertos (MoE) o una arquitectura hibrida, ni detalla el numero de tokens de entrenamiento, la composicion del dataset o si se aplicaron tecnicas de RLHF o DPO.

La unica innovacion tecnica documentada de forma indirecta es la prueba de conteo de tokens realizada por Stealth Models, que comparo 24 frases y encontro coincidencia total entre Cat Jam y MISSINGNO, lo que llevo a identificar ambos como previews del mismo modelo subyacente (Beam). Esta metodologia de huella de tokenizador constituye una tecnica de atribucion de modelos stealth, no una caracteristica del modelo en si. Cualquier detalle adicional sobre arquitectura o entrenamiento debe consultarse en la documentacion del modelo Beam 1.0.

## Capacidades

- Generacion de texto y razonamiento de multiples pasos, segun las etiquetas de la model card (reasoning, tool-use).
- Generacion y asistencia en codigo, orientada a flujos de trabajo agenticos (coding).
- Soporte de tool calling y function calling, indicado explicitamente en la ficha de hechos.
- Manejo de contexto largo de hasta 1.048.576 tokens, adecuado para repositorios extensos o conversaciones prolongadas.
- Capacidades de agente para tareas encadenadas con uso de herramientas.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades de vision: no disponibles; la entrada declarada es unicamente texto.
- Etiquetas think: no mencionadas en la model card.

## Casos de uso

- Asistencia de codigo sobre repositorios completos: con una ventana de 1.048.576 tokens, el modelo puede ingerir grandes bases de codigo y responder preguntas de arquitectura o refactorizacion sin fragmentar el contexto.
- Agentes de desarrollo autonomos: el soporte de tool calling permite encadenar llamadas a compiladores, linters y ejecutores de tests dentro de un bucle de razonamiento de multiples pasos.
- Revision de pull requests a gran escala: el contexto largo permite analizar diffs extensos junto con el codigo circundante y el historial relevante en una sola pasada.
- Automatizacion de tareas de CI/CD: el modelo puede integrarse como paso de analisis para generar parches, sugerir correcciones o validar cambios mediante herramientas externas.
- Migracion y modernizacion de codigo legacy: la ventana de contexto facilita procesar modulos antiguos completos y proponer traducciones a frameworks modernos manteniendo coherencia entre archivos.
- Documentacion tecnica automatizada: generacion de guias y referencias de API a partir de codigo fuente extenso, aprovechando la capacidad de mantener contexto sobre multiples ficheros.
- Analisis de trazas y logs de sistemas distribuidos: el contexto amplio permite correlacionar eventos dispersos en ficheros de registro voluminosos.

## Benchmarks y rendimiento

Los resultados publicados corresponden al modelo Beam 1.0 liberado, no a un artefacto independiente de Cat Jam. Se presentan a continuacion tal como aparecen en la model card.

| Benchmark (StealthMark 1.8.10) | Puntuacion |
|---|---|
| Puntuacion global de benchmark | 31,9 |
| General Intelligence | 30,9 |
| Visual Intelligence | 33,8 |
| Beach | 52,4 |
| Foresight | 49,4 |
| Raccoon | 46,3 |
| Selfie | 45,4 |
| Latch | 37,3 |
| Ground Truth | 27,9 |
| Newton's Mirror | 21,7 |
| Mona Lisa | 0,7 |

La model card indica que Beam destaca en la composicion de escenas completas, con 52,4 en Beach. No se han publicado resultados en benchmarks estandar como MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para Cat Jam. Para el modelo sucesor, la cuantizacion IQ2_XXS ocupa 134 GB.
- GPU recomendadas: no disponibles de forma especifica. La model card indica que la cuantizacion IQ2_XXS esta pensada para maquinas con 192 GB de memoria o para una GPU de 32 GB combinada con 128 GB de RAM del sistema.
- Cabe en GPU de consumo: si, mediante cuantizacion IQ2_XXS y descarga parcial a RAM del sistema (32 GB de VRAM mas 128 GB de RAM).
- Opciones de despliegue: llama.cpp u otras herramientas compatibles con GGUF; no se detallan opciones como vLLM o TGI para este modelo.
- Latencia y throughput: no disponibles; la model card indica explicitamente "speed in our tests: unknown".

## Comparativa con modelos similares

La model card enlaza una comparacion con MiMo-V2.6-Flash, pero no se incluyen los datos de dicha comparacion en la informacion proporcionada.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Cat Jam | no disponible | 1.048.576 tokens | CC BY 4.0 | Preview finalizado |
| Beam 1.0 | no disponible | 1.048.576 tokens | Apache 2.0 | Publicado |
| MISSINGNO | no disponible | no disponible | no disponible | Preview |
| MiMo-V2.6-Flash | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Cat Jam fue un preview y su acceso ha finalizado; no debe utilizarse como artefacto de produccion. El modelo sucesor es Beam 1.0.
- El repositorio de Hugging Face tiene 0,0 GB y no contiene pesos del modelo, por lo que no es desplegable directamente desde esa ubicacion.
- No se dispone de informacion sobre sesgos conocidos ni sobre evaluaciones de seguridad.
- Riesgo de alucinacion: no cuantificado en la documentacion disponible.
- Idiomas soportados no especificados; no se puede garantizar un rendimiento multilingue.
- La licencia CC BY 4.0 permite uso comercial con atribucion, pero se aplica al material descriptivo; los pesos operativos se rigen por la licencia Apache 2.0 de Beam 1.0.
- Los benchmarks publicados corresponden a Beam 1.0 y no deben atribuirse a un modelo Cat Jam independiente.
- No hay datos de latencia ni throughput, lo que impide estimar costes operativos.
- La puntuacion de 0,7 en Mona Lisa y de 21,7 en Newton's Mirror sugieren debilidades en tareas especificas de percepcion o razonamiento visual segun StealthMark.

## Enlaces

- Repositorio de Cat Jam en Hugging Face: https://huggingface.co/stealth-model/cat-jam
- Sitio del desarrollador: https://stealthmodels.com/
- Pagina del proyecto Cat Jam: https://stealthmodels.com/cat-jam
- Detalles de la comparacion de tokenizador: https://stealthmodels.com/cat-jam#tokenizer-details
- Comparativa Beam 1.0 frente a MiMo-V2.6-Flash: https://stealthmodels.com/compare/beam-1.0-501b-a23b-vs-mimo-v2.6-flash
- Archivos GGUF del modelo sucesor: https://huggingface.co/stealth-model/missingno
- Leaderboard StealthMark: https://huggingface.co/spaces/stealth-model/stealthmark
- Modelo sucesor Beam 1.0: https://huggingface.co/reflection/Beam-1.0-501B-A23B
