# Uhama/dictai-lfm2.5-1.2b-meeting-gguf

## Resumen

DictAI LFM2.5-1.2B-Meeting es un ajuste fino especializado del modelo LiquidAI/LFM2.5-1.2B-Instruct, publicado por el usuario Uhama en formato GGUF Q4_0. Su proposito no es la generacion de texto general, sino una tarea muy concreta dentro del pipeline de DictAI: la estructuración incremental de transcripciones de reuniones. El modelo recibe ventanas de parrafos numerados extraidos de una transcripcion y devuelve, sin reescribir ni una palabra del texto original, los limites de cambio de tema junto con subtitulos y resumenes concisos en frances.

El modelo base es un transformer de 1.170.340.608 parametros (aproximadamente 1,2 mil millones) desarrollado por LiquidAI. Esta version conserva esa arquitectura y ese tamano, pero ha sido reentrenada para una unica funcion de segmentacion. El resultado es un artefacto de unos 696 MB que puede ejecutarse en CPU de cuatro nucleos y que se descarga de memoria automaticamente cuando no se usa, lo que lo hace apto para despliegues locales y de bajo coste.

Su relevancia actual radica en que demuestra un patron de uso muy practico de los modelos pequenos: en lugar de emplear un LLM generalista para una tarea estrecha, se especializa un modelo de 1,2B con una salida estructurada y verificable. El modelo esta pensado exclusivamente para frances y se distribuye bajo la licencia lfm-open-license-v1.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de LiquidAI/LFM2.5-1.2B-Instruct) |
| Parametros totales | 1.170.340.608 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_0 (unico publicado en este repo) |
| Idiomas soportados | frances (fr) |
| Licencia | lfm-open-license-v1.0 (etiquetada como "other" en el Hub) |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del LFM2.5-1.2B-Instruct de LiquidAI, un transformer de aproximadamente 1,2 mil millones de parametros. La model card no detalla la composicion del dataset de ajuste fino ni el numero de tokens empleados, por lo que esos datos deben considerarse no disponibles. Lo que si se documenta es el objetivo del entrenamiento: la tarea `mode=segment` del sistema DictAI, en la que el modelo debe identificar cambios de tema en ventanas de parrafos numerados (`[P1]`, `[P2]`, etc.) y emitir una salida JSON con la forma `{"sections": [{"start": 1, "subtitle": "...", "summary": "..."}]}`.

La innovacion tecnica mas destacable no esta en la arquitectura sino en el diseno de la tarea: el modelo tiene prohibido reescribir el transcript, de modo que solo produce metadatos de segmentacion. El procesamiento es incremental, con ventanas deslizantes de 12 parrafos y un solapamiento de 2 parrafos, pensado para ejecutarse en segundo plano durante reuniones de una a dos horas. Segun el autor, cada ventana tarda aproximadamente 3,6 segundos en una CPU de cuatro nucleos. La validacion reportada es de 25/25 ventanas con esquema valido e indices de parrafo monotonos sobre ventanas no vistas, ademas de una evaluacion de precision en los limites de tema sobre una reunion simulada de 102 parrafos y dos horas. No se especifica si hubo RLHF, DPO u otras etapas de alineacion adicionales.

## Capacidades

- Segmentacion tematica de transcripciones: identifica cambios de tema entre parrafos numerados y los delimita.
- Generacion de subtitulos y resumenes de seccion en frances, concisos y estructurados.
- Salida JSON estricta con esquema `sections` (campo `start`, `subtitle`, `summary`).
- Procesamiento incremental por ventanas deslizantes con solapamiento, apto para flujos en streaming.
- Integridad del transcript: no reescribe ni altera el texto de entrada.
- Ejecucion en CPU sin GPU, con carga y descarga automatica del modelo.
- No se documentan capacidades de tool calling, agentes multi-paso, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Estructuracion de actas de reunion en tiempo real: el modelo procesa ventanas de 12 parrafos mientras la reunion transcurre y va generando secciones con subtitulos, de modo que al terminar se dispone de un indice tematico sin postprocesado manual.
- Generacion automatica de indices de actas: los subtitulos y resumenes producidos permiten construir una tabla de contenidos navegable de una reunion de una o dos horas sin intervencion humana.
- Postprocesado de transcripciones de ASR: integrado detras de un sistema como TinyASR, segmenta el texto crudo en bloques tematicos sin tocar las palabras reconocidas, lo que preserva la trazabilidad del transcript original.
- Herramientas de busqueda y navegacion en actas: las secciones delimitadas permiten saltar a un tema concreto dentro de una transcripcion larga, util en repositorios de reuniones corporativas.
- Despliegue en entornos sin GPU: al ejecutarse en CPU de cuatro nucleos con unos 696 MB de pesos, encaja en portatiles, mini-PC o contenedores ligeros donde no hay acelerador disponible.
- Preprocesado para resumenes posteriores: las secciones generadas pueden alimentar un modelo mayor que resuma cada bloque por separado, reduciendo el contexto necesario en la segunda etapa.
- Automatizacion de notas en herramientas de videoconferencia: el modelo puede invocarse como paso intermedio que etiqueta temas antes de enviar el acta a un sistema de gestion documental.

## Benchmarks y rendimiento

La model card no presenta resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.). Los unicos datos de rendimiento publicados son los de validacion de la propia tarea:

| Metrica | Resultado reportado |
|---|---|
| Esquema valido e indices monotonos (ventanas no vistas) | 25/25 (100%) |
| Precision de limites de tema (reunion simulada de 102 parrafos) | reportada como quirurgica, sin cifra numerica |
| Latencia por ventana (CPU de 4 nucleos) | ~3,6 s |

No se han publicado resultados de benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; en el caso de cargarlo en GPU, el archivo Q4_0 ocupa unos 696 MB, por lo que cabria en cualquier GPU con 1-2 GB libres.
- GPU recomendadas: no aplica; el modelo esta disenado para CPU. Cualquier GPU consumer moderna (RTX 3060 o superior) lo ejecutaria con holgura, pero no es el escenario previsto.
- Cabe en GPU consumer: si, en practicamente todas, aunque el caso de uso declarado es CPU.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), y por extension cualquier runtime compatible con GGUF. La model card menciona compatibilidad con endpoints (`endpoints_compatible` en los tags del Hub).
- Latencia y throughput: aproximadamente 3,6 segundos por ventana de 12 parrafos en una CPU de cuatro nucleos, segun el autor. No se publican cifras de throughput en tokens por segundo.
- Nota de rendimiento: la cuantizacion Q4_0 esta optimizada para KleidiAI con instrucciones `i8mm`, lo que sugiere mejor rendimiento en CPUs ARM recientes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Formato |
|---|---|---|---|---|---|
| DictAI LFM2.5-1.2B-Meeting | ~1,17B | no disponible | Segmentacion de reuniones (fr) | lfm-open-license-v1.0 | GGUF Q4_0 |
| LiquidAI/LFM2.5-1.2B-Instruct | ~1,17B | no disponible | Instrucciones generales | lfm-open-license-v1.0 | safetensors y otros |
| Qwen2.5-1.5B-Instruct | ~1,5B | 32.768 tokens (segun documentacion publica de Qwen) | Instrucciones generales | Apache 2.0 | safetensors, GGUF |
| Llama 3.2 1B Instruct | ~1,2B | 128.000 tokens (segun documentacion publica de Meta) | Instrucciones generales | Llama 3.2 Community License | safetensors, GGUF |

La comparacion directa es limitada: DictAI es un modelo de tarea unica, mientras que las alternativas son generalistas. Frente al modelo base, la diferencia esta en la especializacion y en el formato GGUF listo para llama.cpp; frente a Qwen2.5-1.5B o Llama 3.2 1B, DictAI ofrece una salida estructurada especifica para segmentacion en frances, pero carece de capacidades generales y de un contexto documentado. No se dispone de datos de benchmarks que permitan comparar calidad de forma objetiva.

## Limitaciones y advertencias

- Modelo de tarea unica: no esta pensado para generacion de texto general, codigo, matematicas ni conversacion abierta; su uso fuera de la segmentacion de reuniones producira resultados pobres.
- Solo frances: el unico idioma declarado es `fr`; no hay soporte documentado para castellano ni otros idiomas.
- Riesgo de alucinacion en subtitulos y resumenes: aunque no reescribe el transcript, los subtitulos y resumenes generados pueden contener imprecisiones respecto al contenido real de la seccion.
- Dependencia del formato de entrada: espera parrafos numerados (`[P1]`, `[P2]`, etc.) y ventanas de 12 parrafos con solapamiento de 2; entradas con otro formato pueden degradar la salida.
- Longitud de contexto no documentada: se desconoce el limite exacto del modelo base y como afecta a ventanas mayores.
- Licencia: lfm-open-license-v1.0, que no es una licencia de codigo abierto estandar; conviene revisar sus terminos antes de uso comercial. El Hub la etiqueta como "other".
- Madurez: el repositorio tiene cero descargas y cero likes en el momento de la consulta, y fue creado en diciembre de 2026; no hay evidencia de uso en produccion por terceros.
- Validacion limitada: las metricas reportadas (25/25 ventanas y una reunion simulada de 102 parrafos) provienen del propio autor y no han sido replicadas de forma independiente.
- Sin datos de sesgo: no se documentan evaluaciones de sesgo ni de robustez.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Uhama/dictai-lfm2.5-1.2b-meeting-gguf
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-1.2B-Instruct
- Licencia (referenciada en la model card): https://huggingface.co/LiquidAI/LFM2.5-1.2B-Instruct
