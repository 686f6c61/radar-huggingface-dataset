# Tassels-zcx/MemDelta

## Resumen

MemDelta es un conjunto de checkpoints publicados por Chenxu Zhang y colaboradores (repositorio de Hugging Face `Tassels-zcx/MemDelta`) que implementa el mecanismo de memoria paramétrica de largo plazo descrito en el articulo "MemDelta: Learning Long-Term Parametric Memory for LLM Agents through Selective Delta-Rule Updates". No es un modelo de lenguaje completo, sino un conjunto de modulos que accompanan a un lector congelado (Qwen3-8B, Qwen3-4B o Ministral-3-8B-Instruct-2512) para almacenar informacion persistente entre sesiones en un estado fijo de 352 KiB.

El sistema se compone de dos piezas: un compilador de sesion unica, entrenado para convertir texto de entrada en un vector de contexto compacto, y un escritor de memoria con regla delta selectiva que decide que revisar y con que intensidad escribir en el estado de memoria. Los escritores se empaquetan en formato `safetensors` (esquema `memdelta-v1`) con 889.956 parametros activos cuando incluyen la compuerta selectiva y 822.018 en la variante sin compuerta.

La relevancia practica reside en que permite a agentes LLM mantener memoria persistente de una sesion a otra sin reentrenar el modelo base y con un coste de estado muy reduzido, lo que lo hace atractivo para despliegues de agentes conversacionales con perfil de usuario o preferencias estables.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modulos de memoria paramétrica sobre backbone congelado (compilador + escritor con regla delta selectiva); backbone subyacente transformer |
| Parametros totales | Compiladores: 657,3 M (Qwen3-8B), 580,7 M (Qwen3-4B), 659,7 M (Ministral-3-8B). Escritores: 889.956 activos (con compuerta) o 822.018 (sin compuerta) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Compiladores en `pytorch_model.bin` (PyTorch); escritores en `.safetensors` con esquema `memdelta-v1` |

## Arquitectura y entrenamiento

MemDelta mantiene un estado de memoria paramétrica de tamano fijo (352 KiB) compartido entre sesiones, dejando el backbone del LLM completamente congelado. El mecanismo separa dos decisiones: "que revisar" mediante una resta de proyeccion de rango 2 no expansiva, y "con que intensidad escribir" mediante una compuerta de escritura selectiva en dos etapas. Cada sesion se procesa primero con un compilador de sesion unica y un codificador de contexto (ModernBERT-base), que produce la representacion sobre la que despues actua el escritor.

El repositorio incluye compiladores entrenados para tres backbones (Qwen3-8B con 51.885 pasos, Qwen3-4B y Ministral-3-8B con 10.377 pasos; 36 y 34 capas respectivamente) y escritores para el lector Qwen3-8B en tres tareas (shared-multitask, PersonaMem-v2 y PrefEval) con tres semillas (42, 73 y 101). Tambien hay un escritor cruzado de familia para Ministral-3-8B en PrefEval (semilla 42). Los checkpoints se han verificado con equivalencia bit-exacta en forward (`max_abs_diff = 0.0`) frente a las ejecuciones del articulo y se sellan con el digest SHA-256 del compilador de sesion unica correspondiente. No se han publicado datos en la informacion disponible sobre la composicion exacta del dataset de entrenamiento ni sobre el uso de RLHF o DPO.

## Capacidades

- Memoria parametrica persistente entre sesiones en un estado fijo de 352 KiB.
- Actualizacion selectiva de memoria mediante regla delta con resta de proyeccion de rango 2.
- Escritura controlada por compuerta selectiva en dos etapas (version `w/o Gate` disponible sin compuerta).
- Compilacion de sesion unica con ModernBERT como codificador de contexto.
- Adaptacion a tres backbones distintos: Qwen3-8B, Qwen3-4B y Ministral-3-8B-Instruct-2512.
- Escritores especificos para tareas de memoria de usuario (PersonaMem-v2), preferencias (PrefEval) y multi-tarea compartida.
- Generalizacion cruzada de familia para Ministral-3-8B en PrefEval.

No se han documentado en la informacion disponible capacidades de vision, audio, tool calling o razonamiento multi-paso propias del modelo.

## Casos de uso

- Personalizacion conversacional persistente: un asistente puede conservar preferencias del usuario entre sesiones (cambio de sonido de alarma, tono de respuesta, etc.) sin reenviar el historial completo, gracias al estado fijo de 352 KiB.
- Agentes de atencion al cliente: el escritor mantiene hechos estables de cada cliente (plan contratado, incidencias previas) mediante actualizaciones selectivas que evitan interferencia entre recuerdos.
- Recomendacion con memoria de perfil: integracion del escritor PersonaMem-v2 para almacenar y actualizar rasgos del usuario que condicionen futuras recomendaciones.
- Alineacion con preferencias a largo plazo: uso del escritor PrefEval para registrar preferencias de estilo, formato o tono que el agente debe respetar en interacciones futuras.
- Agentes con despliegue con backbone congelado: permite incorporar memoria a un LLM ya desplegado (Qwen3-8B o Ministral-3-8B) sin reentrenar el backbone, reduciendo coste de mantenimiento.
- Investigacion en memoria paramétrica: uso de los checkpoints y del codigo asociado para reproducir experimentos de `delta-rule` en agentes con estado de memoria fijo.
- Evaluacion de interferencia entre recuerdos: la variante shared-multitask reporta 24/24 en la prueba de interferencia del articulo, util como linea base en estudios comparativos.

## Benchmarks y rendimiento

Resultados reportados por el autor en la model card:

| Checkpoint | Backbone | Setting | Resultado |
|---|---|---|---|
| `writers/qwen3-8b/shared-multitask` | Qwen3-8B | Shared multi-task (51K pasos) | 68,67% macro de 3 benchmarks; 24/24 en interferencia |
| `writers/qwen3-8b/shared-multitask-wo-gate` | Qwen3-8B | Shared multi-task sin compuerta (36K pasos) | 67,38% macro de 3 benchmarks |
| `writers/qwen3-8b/personamem-v2` | Qwen3-8B | PersonaMem-v2 task-specific | 44,15% Overall (media 3 semillas) |
| `writers/qwen3-8b/prefeval` | Qwen3-8B | PrefEval task-specific | 77,12% Avg. (78,39% a 300 turnos) |
| `writers/ministral-3-8b/prefeval` (seed 42) | Ministral-3-8B | Cross-family PrefEval | 73,27% (+6,11 pp frente a RPMem) |

No se han publicado en la informacion disponible resultados comparativos de benchmarks generales tipo MMLU, HumanEval o GSM8K; los datos anteriores son especificos de las tareas de memoria evaluadas en el articulo.

## Requisitos de hardware

- Compiladores: 2,32 GB (Qwen3-4B), 2,63 GB (Qwen3-8B) y 2,64 GB (Ministral-3-8B) en pesos; hay que sumar el backbone completo correspondiente (~4 a 8 mil millones de parametros, del orden de 8 a 16 GB en bf16 segun el modelo).
- Escritores: 3,56 MB con compuerta y 3,29 MB sin compuerta; el estado de memoria consume 352 KiB.
- GPU recomendadas: para Qwen3-8B o Ministral-3-8B en bf16 se requiere aproximadamente 16 a 24 GB de VRAM (A100, H100, L40S, RTX 4090). Para Qwen3-4B la demanda es menor y cabe en RTX 3090 o 4090 con margen.
- Opciones de despliegue: el entorno soportado en la model card es `transformers==4.57.6` para el Quickstart de Qwen3-8B; Ministral-3-8B requiere una version de Transformers con soporte para el `ministral3` model config. No se han documentado integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MemDelta (este repo) | Compilador 580,7-659,7 M + escritor hasta 889.956 activos | No disponible | 68,67% macro en shared-multitask; hasta 77,12% en PrefEval | Apache-2.0 | Hugging Face `Tassels-zcx/MemDelta` |
| RPMem | No disponible en la informacion | No disponible | Referencia frente a la que se compara (Ministral-3-8B: +6,11 pp superior MemDelta) | No disponible | No disponible |
| Memoria basada en contexto expandido (historial completo) | Backbone | Depende del LLM | No disponible | Segun backbone | Generalizada |

No se dispone de informacion suficiente en la fuente para construir una comparativa detallada con alternativas concretas mas alla de RPMem.

## Limitaciones y advertencias

- No es un modelo autonomo: necesita un backbone congelado (Qwen3-8B, Qwen3-4B o Ministral-3-8B-Instruct-2512) y un codificador (ModernBERT-base) que no se redistribuyen en este repositorio.
- La model card no reporta idiomas soportados ni cobertura multilingue; no se puede asumir buen comportamiento fuera del ingles.
- No se especifica la longitud de contexto ni la latencia de actualizacion de memoria.
- Los escritores solo existen para Qwen3-8B y Ministral-3-8B (este ultimo unicamente en PrefEval); para Qwen3-4B solo se proporciona compilador y hay que entrenar el escritor correspondiente.
- Riesgo de olvido o interferencia entre recuerdos: aunque el setting shared-multitask reporta 24/24 en el test de interferencia, la memoria esta acotada a 352 KiB y puede no capturar informacion rica en detalles o numerica.
- La version `w/o Gate` obtiene 67,38% frente a 68,67% con compuerta; prescindir de la compuerta selectiva implica sacrificar algo de rendimiento.
- Los checkpoints estan sellados con SHA-256, pero no se documenta un uso comercial en produccion regulada; la licencia Apache-2.0 permite uso comercial con las obligaciones habituales (atribucion y aviso de cambios).
- Requiere una version concreta de Transformers (`4.57.6`) para Qwen3-8B, lo que limita su integracion directa en stacks desactualizadas.
- No se publican benchmarks generales (MMLU, HumanEval, GSM8K) que permitan situar la calidad del backbone subyacente.

## Enlaces

- Hugging Face: https://huggingface.co/Tassels-zcx/MemDelta
- Repositorio de codigo: https://github.com/Tasselszcx/MemDelta
- Pagina del proyecto: https://tasselszcx.github.io/MemDelta/
- Backbone Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B
- Backbone Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B
- Backbone Ministral-3-8B-Instruct-2512: https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512
- Codificador ModernBERT-base: https://huggingface.co/answerdotai/ModernBERT-base
- Dataset de referencia: https://huggingface.co/PolarSnowLeopard/RPMem-data
