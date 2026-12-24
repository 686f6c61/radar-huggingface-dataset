# stealth-model/fledge-alpha

## Resumen

Fledge Alpha es un modelo de la organizacion stealth-model, presentado como un modelo de razonamiento y multimodalidad con una ventana de contexto declarada de 1.048.576 tokens. Segun la informacion disponible, el desarrollo es de autor desconocido ("Revealed: not yet"), fue detectado por primera vez el 1 de octubre de 2026 y su acceso finalizo el 11 de octubre de 2026, fecha en la que se confirmo su retirada.

La model card es inusual: no documenta pesos, arquitectura ni proceso de entrenamiento, sino que recoge la investigacion de Stealth Models sobre el comportamiento del modelo. La principal hipotesis publicada es que Fledge Alpha es en realidad un enrutador (router) que delega en modelos muy rapidos situados detras, basandose en que una misma peticion contabilizo 7.536 tokens de entrada dos veces y despues 6.499.

El repositorio de Hugging Face ocupa 0.0 GB y no contiene artefactos de pesos descargables, por lo que actualmente no es posible ejecutar el modelo. Su relevancia es principalmente documental: sirve como caso de estudio de modelos opacos, posiblemente enrutados, con especificaciones declaradas pero no verificables.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (hipotesis publicada: router con modelos rapidos detras) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens (declarada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | CC BY 4.0 |
| Formato de pesos | no disponible (repositorio de 0.0 GB, sin pesos publicados) |

Datos adicionales de la ficha: entrada de texto e imagen, soporte de tool calls, tres ajustes de razonamiento en la vista previa, velocidad medida de aproximadamente 63 tok/s, pipeline de text-generation y fechas de creacion 28 de octubre de 2026 y actualizacion 22 de diciembre de 2026.

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna ni sobre los datos de entrenamiento. La model card no indica numero de parametros, tipo de transformer, composicion del dataset, volumen de tokens ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documenta ninguna innovacion tecnica propia.

La unica evidencia tecnica publicada es la relativa a un posible enrutado: al repetir una misma peticion, el sistema contabilizo 7.536 tokens de entrada dos veces y a continuacion 6.499, lo que sugiere un preprocesado o una ruta distinta entre llamadas. Stealth Models plantea como hipotesis que el modelo es un router que distribuye las peticiones entre modelos rapidos subyacentes, pero no aporta confirmacion del desarrollador.

## Capacidades

- Generacion de texto con un contexto declarado de 1.048.576 tokens.
- Entrada multimodal de imagen, ademas de texto.
- Soporte de tool calls o function calling, segun la vista previa del modelo.
- Tres ajustes de razonamiento seleccionables (modo de razonamiento configurable).
- Razonamiento de multiples pasos y uso en flujos de agentes, segun las etiquetas de la ficha.
- Capacidades multilingues: no disponibles.
- No se documentan capacidades de audio, vision avanzada ni generacion de imagenes.

## Casos de uso

Dado que el modelo no esta disponible publicamente y no se han publicado pesos, los casos siguientes son escenarios teoricos derivados de las capacidades declaradas en la vista previa:

- Analisis de documentacion extensa: con una ventana declarada de 1.048.576 tokens, el modelo se planteo para procesar repositorios completos o expedientes largos en una sola llamada, evitando fragmentacion y perdida de contexto entre trozos.
- Procesamiento de imagenes junto a texto: la entrada de imagen permitiria tareas de descripcion, extraccion de datos de capturas o revision de diagramas combinadas con instrucciones textuales.
- Agentes con herramientas: el soporte de tool calls lo haria apto para orquestar llamadas a APIs y ejecutar flujos de varios pasos, con la latencia de aproximadamente 63 tok/s como referencia de rendimiento.
- Razonamiento configurable: los tres ajustes de razonamiento permitirian elegir entre respuestas rapidas y modos de analisis mas profundo segun la tarea, algo util en pipelines con presupuesto variable de tokens.
- Clasificacion y extraccion sobre lotes grandes: la velocidad medida (63 tok/s) y el contexto largo lo situarian en tareas de procesamiento masivo de documentos con salidas estructuradas.
- Evaluacion de sistemas de enrutado: como caso documentado, el modelo sirve para estudiar como se comportan los routers opacos frente a peticiones repetidas y contabilizacion de tokens.

## Benchmarks y rendimiento

Los resultados publicados corresponden a StealthMark 1.10.3, un benchmark propio de Stealth Models, no a benchmarks academicos estandar (MMLU, HumanEval, GSM8K).

| Metrica | Resultado |
|---|---|
| Puntuacion global StealthMark | 33,0 |
| General Intelligence | 25,1 |
| Visual Intelligence | 42,9 |
| Raccoon | 63,4 |
| Selfie | 61,1 |
| Beach | 43,4 |
| Ground Truth | 36,8 |
| Mona Lisa | 28,3 |
| Newton's Mirror | 16,4 |
| Foresight, Latch, Last Hour, Stitchlight | no evaluados |

El patron de resultados es desigual: el modelo rinde claramente mejor en pruebas con personajes que interactuan (63,4 en Raccoon) que en tareas de reflexiones o coherencia visual (16,4 en Newton's Mirror). No se han publicado resultados en benchmarks academicos estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible, al no existir pesos publicados ni datos de parametros.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; no hay artefactos descargables.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no disponibles; el repositorio de 0.0 GB no contiene pesos ni configuraciones de inferencia.
- Latencia y throughput: la unica medicion publicada es de aproximadamente 63 tok/s en las pruebas de Stealth Models, sin especificar el hardware empleado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Fledge Alpha | no disponible | 1.048.576 tokens (declarada) | StealthMark 33,0 global | CC BY 4.0 | Acceso finalizado el 11 de octubre de 2026 |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre modelos comparables de la misma categoria o tamano en la documentacion proporcionada.

## Limitaciones y advertencias

- Acceso terminado: la retirada se confirmo el 11 de octubre de 2026 y el repositorio no contiene pesos, por lo que no es desplegable.
- Identidad del desarrollador desconocida: la ficha indica "Revealed: not yet" y "Developer: unknown", lo que impide trazar la procedencia del modelo.
- Especificaciones no verificadas: el contexto de 1.048.576 tokens figura como "listed", es decir, declarado por la vista previa y no confirmado tecnicamente.
- Hipotesis de enrutado: la contabilizacion inconsistente de tokens en peticiones repetidas (7.536 dos veces y luego 6.499) sugiere comportamiento no determinista en el preprocesado, relevante para produccion.
- Rango de rendimiento estrecho: 63,4 en Raccoon frente a 16,4 en Newton's Mirror indica debilidad marcada en tareas de coherencia visual o reflexiones.
- Idiomas no documentados, lo que impide garantizar calidad en castellano u otros idiomas distintos del contexto de pruebas.
- Sin datos sobre sesgos, alucinacion o comportamiento fuera de las pruebas de StealthMark.
- Licencia CC BY 4.0: permite uso comercial con atribucion, pero al no haber pesos distribuidos su aplicabilidad practica es limitada.
- La model card procede de un tercero evaluador (Stealth Models) y mezcla datos del modelo con opiniones de investigacion.

## Enlaces

- Hugging Face: https://huggingface.co/stealth-model/fledge-alpha
- Guia de Fledge Alpha: https://stealthmodels.com/fledge-alpha
- Evidencia del router: https://stealthmodels.com/fledge-alpha#router-hypothesis
- Resultados en StealthMark: https://stealthmark.ai/models/fledge-alpha
- Benchmark Newton's Mirror: https://stealthmark.ai/benchmarks/newtons-mirror
- Resultados completos por modelo: https://stealthmodels.com/benchmarks/models/fledge-alpha
- Leaderboard StealthMark: https://huggingface.co/spaces/stealth-model/stealthmark
- Sitio de Stealth Models: https://stealthmodels.com/
