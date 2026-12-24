# stealth-model/cat-jam

## Resumen

Cat Jam es una vista previa (preview) del modelo Beam 1.0 de Reflection AI, distribuida por Stealth Models en el repositorio `stealth-model/cat-jam`. Se presento publicamente el 13 de octubre de 2026 como un modelo sigiloso orientado a programacion agentica rapida, sin desarrollador identificado en aquel momento, y el 16 de octubre de 2026 Reflection AI revelo que tanto Cat Jam como MISSINGNO. eran previews de Beam 1.0. El modelo esta especializado en generacion de texto, razonamiento, codigo y uso de herramientas (tool calling).

La ficha tecnica publicada indica una ventana de contexto de 1.048.576 tokens (1M) y entrada exclusivamente de texto. El modelo final, Beam 1.0, se publica con arquitectura MoE de 501.000 millones de parametros totales y 23.000 millones activos (nomenclatura `Beam-1.0-501B-A23B`), aunque el repositorio de Cat Jam en si no contiene pesos: el tamano del repo es de 0,0 GB y el acceso a la vista previa ha finalizado. Su relevancia actual radica en que documenta el cambio de un modelo cerrado en fase stealth a un lanzamiento abierto bajo Apache 2.0, con archivos GGUF derivados en el repositorio MISSINGNO. y una evaluacion publica en StealthMark (puntuacion 31,7).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible para Cat Jam; el modelo final Beam 1.0 usa arquitectura MoE (501B totales / A23B) |
| Parametros totales | no disponible para Cat Jam; 501.000 millones en Beam 1.0 |
| Parametros activos | no disponible para Cat Jam; 23.000 millones en Beam 1.0 (MoE) |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantizacion | GGUF, incluyendo IQ2_XXS (134 GB) en el repositorio MISSINGNO. |
| Idiomas soportados | no disponible |
| Licencia | CC BY 4.0 (repositorio Cat Jam); Beam 1.0 se publica bajo Apache 2.0 |
| Formato de pesos | no disponible en Cat Jam (repo vacio, 0,0 GB); GGUF en el repositorio MISSINGNO. |

## Arquitectura y entrenamiento

No hay informacion publicada sobre la arquitectura concreta de Cat Jam ni sobre su proceso de entrenamiento. La ficha asociada al modelo final identifica a Beam 1.0 como un Mixture of Experts de 501.000 millones de parametros totales con 23.000 millones activos por token (denominacion `Beam-1.0-501B-A23B`), lo que sugiere que Cat Jam es una preview de esa misma familia. Tampoco se detallan el numero de tokens de entrenamiento, la composicion del dataset ni el uso de tecnicas como RLHF o DPO.

Como innovacion documentada, destaca la coincidencia exacta entre Cat Jam y MISSINGNO. en las 24 frases de la prueba de conteo de tokens de Stealth Models, lo que servia como evidencia indirecta de un mismo tokenizador o vision de vocabulario compartida antes de la revelacion oficial. El modelo esta optimizado para cargas agenticas con llamadas a herramientas y contexto de 1M de tokens.

## Capacidades

- Generacion de texto con ventana de contexto de 1.048.576 tokens.
- Razonamiento (etiqueta `reasoning` en el modelo) y resolucion de problemas multi-paso.
- Generacion y asistencia de codigo (etiqueta `coding`).
- Soporte de tool calls / function calling (el campo "Tool calls" de la ficha es "Yes").
- Uso en flujos agenticos y escenarios de programacion agentica rapida, segun la descripcion inicial del lanzamiento.
- Entrada exclusivamente de texto; no se menciona vision ni audio.
- Idiomas soportados: no disponibles.

## Casos de uso

- Asistentes de programacion en IDE: con 1M de tokens de contexto, el modelo puede cargar un repositorio o una varios ficheros completos y mantener el hilo de una refactorizacion larga sin perder referencias entre modulos.
- Agentes de codigo autonomos: al soportar tool calling, encaja en bucles de agente que ejecutan pruebas, leen resultados y proponen parches dentro de pipelines de CI/CD.
- Analisis de codigo legado: el contexto de 1M tokens permite procesar bases de codigo extensas y responder preguntas sobre dependencias, APIs internas o historial de cambios en una sola pasada.
- Revision de pull requests: el modelo puede recibir diffs extensos junto con documentacion y emitir comentarios estructurados, aprovechando las capacidades de razonamiento y la etiqueta `long-context`.
- Razonamiento multi-paso con herramientas: idoneo para tareas que requieren planificar, invocar varias funciones y mantener estado a lo largo de decenas de llamadas.
- Evaluacion comparativa en benchmarks propios: la familia se expone en StealthMark para medir capacidades generales y visuales en pruebas como Beach, Foresight o Raccoon, lo que permite integrar el modelo en pipelines de evaluacion interna.
- Sustitucion de modelos de 500B en despliegues con restricciones de VRAM: la variante MoE con 23B activos y la cuantizacion IQ2_XXS de 134 GB permiten ejecutar el modelo final en una maquina de 192 GB o en una GPU de 32 GB con 128 GB de RAM del sistema.

## Benchmarks y rendimiento

Los siguientes resultados corresponden a Beam 1.0 (el modelo final del que Cat Jam era preview), medidos en StealthMark 1.10.3:

| Metrica | Valor |
|---|---|
| StealthMark benchmark score | 31,7 |
| General Intelligence | 32,0 |
| Visual Intelligence | 30,9 |
| Beach | 52,4 |
| Foresight | 49,4 |
| Raccoon | 46,3 |
| Selfie | 45,4 |
| Stitchlight | 40,4 |
| Latch | 37,3 |
| Last Hour | 36,0 |
| Ground Truth | 27,9 |
| Newton's Mirror | 21,7 |
| Mona Lisa | 0,7 |

No se han publicado resultados de benchmarks en la informacion disponible para Cat Jam como tal; las cifras anteriores corresponden al lanzamiento de Beam 1.0 referenciado en la propia model card.

## Requisitos de hardware

- VRAM estimada para Cat Jam: no disponible (no hay pesos publicados en el repositorio).
- Para Beam 1.0 en cuantizacion IQ2_XXS: 134 GB de pesos, apto para una maquina con 192 GB de memoria o para una GPU de 32 GB con 128 GB de RAM del sistema.
- GPU recomendadas: no disponible. Por tamano del modelo final se necesita una configuracion de 192 GB o equivalentes; no se han publicado recomendaciones especificas (A100, H100, RTX 4090, etc.).
- Cabe en consumer GPU solo con cuantizacion muy agresiva (IQ2_XXS) y el apoyo de memoria del sistema mencionado; no es una carga directa para GPUs de consumo con kapacidad unica de VRAM.
- Opciones de despliegue: el repositorio MISSINGNO. distribuye archivos GGUF compatibles con llama.cpp y otros runners GGUF; no se han publicado instrucciones para vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles (el campo "Speed in our tests" indica "unknown").

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Cat Jam (stealth-model) | no disponible | 1.048.576 | CC BY 4.0 | Preview finalizada, repo sin pesos | Tokenizador coincidente con MISSINGNO. |
| Beam 1.0 (`Beam-1.0-501B-A23B`) | 501B totales / 23B activos | 1.048.576 | Apache 2.0 | Publicado | StealthMark 31,7 |
| MISSINGNO. | no disponible | no disponible | no disponible | GGUF en repositorio MISSINGNO. | Coincidencia exacta con Cat Jam en 24 conteos de tokens |
| MiMo-V2.6-Flash | no disponible | no disponible | no disponible | no disponible | Referenciado en StealthModels como comparativa |

No se dispone de datos suficientes para comparar parametros, rendimiento y disponibilidad de las alternativas en una tabla completa.

## Limitaciones y advertencias

- Cat Jam es una preview sin pesos publicados: el repositorio tiene 0,0 GB y el acceso ha finalizado. Para uso real debe emplearse Beam 1.0 o los GGUF de MISSINGNO.
- No hay informacion sobre idiomas soportados; no se puede garantizar calidad fuera del ingles o de los idiomas no documentados.
- No hay datos de entrenamiento ni evaluaciones de sesgo publicadas, por lo que el riesgo de sesgos y de alucinacion es desconocido.
- La entrada es solo de texto; no debe asumirse soporte de vision pese a que StealthMark publique metricas de "Visual Intelligence" atribuidas a Beam 1.0.
- La licencia del repositorio Cat Jam es CC BY 4.0; el modelo final Beam 1.0 se publica bajo Apache 2.0, pero cualquier material derivado debe verificar la licencia aplicable al estado correspondiente.
- Los benchmarks disponibles son de StealthMark (evaluacion propia de Stealth Models), no de suites externas estandar, y no han sido validados de forma independiente.
- Las capacidades de tool calling y contexto de 1M estan indicadas en la ficha, pero no se han publicado pruebas reproducibles de latencia ni de robustez en produccion.

## Enlaces

- Repositorio de Cat Jam en Hugging Face: https://huggingface.co/stealth-model/cat-jam
- Sitio de Stealth Models: https://stealthmodels.com/
- Guia de Cat Jam: https://stealthmodels.com/cat-jam
- Comparacion de conteo de tokens: https://stealthmodels.com/cat-jam#tokenizer-details
- Resultados de Beam 1.0: https://stealthmodels.com/benchmarks/models/beam-1.0-501b-a23b
- Comparativa Beam vs MiMo-V2.6-Flash: https://stealthmodels.com/compare/beam-1.0-501b-a23b-vs-mimo-v2.6-flash
- StealthMark: https://stealthmark.ai/
- Leaderboard StealthMark: https://huggingface.co/spaces/stealth-model/stealthmark
- Repositorio MISSINGNO. con archivos GGUF: https://huggingface.co/stealth-model/missingno
