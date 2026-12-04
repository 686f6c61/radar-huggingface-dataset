# Sentovara/Sentinel-3B

## Resumen

Sentinel-3B es un ajuste fino (finetune) completo del modelo SmolLM3-3B de Hugging Face, desarrollado por Sentovara. Su proposito concreto es el uso de herramientas (tool calling / function calling): el modelo esta entrenado para invocar funciones correctamente y, de forma destacada, para abstenerse de invocarlas cuando ninguna de las herramientas ofrecidas encaja con la peticion del usuario. No es un modelo nuevo desde cero: la mayor parte de su capacidad procede de SmolLM3-3B, sobre el que se aplico un adaptador LoRA (r16) que posteriormente se fusiono en los pesos, de modo que se distribuye como un modelo unico sin codigo adicional.

Tecnicamente es un transformer de 3.075.098.624 parametros (unos 3B) con licencia Apache 2.0, distribuido en formato safetensors y compatible con la libreria transformers y con endpoints. Su relevancia reside en que aborda un problema practico habitual en produccion: los modelos pequenos tienden a invocar herramientas de forma indiscriminada cuando se les presentan opciones, y Sentinel-3B documenta explicitamente un proceso de seleccion de checkpoint orientado a corregir ese comportamiento, con resultados medidos sobre el kit oficial de BFCL v4.

El modelo esta declarado unicamente para ingles y su punto fuerte declarado son las llamadas de un solo turno (non-live y live), mientras que su rendimiento en tareas multiturno es muy bajo, algo que el propio autor reconoce y atribuye al conjunto de modelos de su categoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de SmolLM3-3B) |
| Parametros totales | 3.075.098.624 (~3B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos publicados en safetensors; cuantizaciones GGUF no confirmadas) |
| Idiomas soportados | Ingles (declarado en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de SmolLM3-3B (revision `a07cc9a0`), un transformer decoder-only de aproximadamente 3B parametros. Sentinel-3B no modifica la arquitectura: aplica un adaptador LoRA de rango 16 sobre el modelo base y fusiona los pesos resultantes, por lo que la inferencia se realiza exactamente igual que con cualquier modelo SmolLM3, sin cargar adaptadores adicionales.

El entrenamiento se realizo exclusivamente con datos de function calling ajenos a BFCL: Salesforce xLAM function-calling 60k (CC-BY-4.0), NousResearch Hermes function-calling y Glaive function-calling v2 (Apache 2.0). Segun el autor, ninguna pregunta de BFCL se uso en entrenamiento y cada pregunta de entrenamiento se verifico contra el conjunto completo de preguntas de BFCL v4. La innovacion metodologica destacable no esta en la arquitectura sino en el proceso de seleccion: se fijo de antemano una regla de aceptacion (non-live superior al 81,02%, live igual o superior al 61,07% y capacidad de "no invocar" de al menos 187/240 en non-live y 63,46% en live) y se descartaron intentos con mejores puntuaciones globales que fallaban el criterio de absteccion. Los ejemplos de "no invocar" del checkpoint publicado se construyeron emparejando una pregunta de xLAM con una herramienta no relacionada, con respuesta de rechazo.

## Capacidades

- Generacion de texto conversacional en ingles.
- Function calling / tool calling: invocacion de una o varias herramientas, con argumentos estructurados.
- Absteccion explicita: capacidad entrenada para no invocar ninguna herramienta cuando las ofrecidas no encajan, con tasas declaradas del 78,75% (189/240) en non-live y 69,34% (613/884) en live.
- Rechazos corteses y peticiones de aclaracion en el contexto de uso de herramientas.
- Compatibilidad con endpoints y con el ecosistema transformers.
- No dispone de modo de razonamiento extendido, vision ni audio segun la informacion disponible.
- Capacidades multilingues limitadas al ingles declarado.
- Razonamiento multiturno con herramientas muy debil (4,75% en BFCL multi-turn).

## Casos de uso

- Enrutamiento de peticiones a APIs internas: el modelo recibe un catalogo de funciones y la consulta del usuario en ingles y devuelve la llamada con argumentos; su ventaja frente a alternativas es la alta tasa de absteccion, que evita invocaciones erroneas cuando la peticion no corresponde a ninguna funcion disponible.
- Asistentes de soporte con catalogo cerrado de acciones: en escenarios donde el asistente solo puede ejecutar un conjunto fijo de operaciones (consultar pedido, abrir incidencia, cancelar suscripcion), el modelo puede decidir correctamente entre invocar o pedir aclaracion, con la salvedad de que las conversaciones deben mantenerse cortas por su debilidad multiturno.
- Automatizacion de back-office con herramientas bien definidas: extraccion de parametros desde texto libre hacia llamadas a sistemas internos (CRM, ERP), aprovechando el entrenamiento sobre xLAM, que incluye llamadas con multiples herramientas.
- Despliegue en entornos con recursos limitados: al ser un modelo de 3B en safetensors (repo de 6,2 GB), puede ejecutarse en una unica GPU consumer o incluso en CPU con cuantizacion, lo que lo hace apto para prototipos y servicios de bajo volumen.
- Filtro de intencion previo a un agente mayor: usar Sentinel-3B como primera etapa que decide si la consulta requiere una herramienta y cual, derivando el resto a un modelo mayor; su bajo coste de inferencia lo hace adecuado como clasificador-invocador barato.
- Evaluacion y experimentacion en investigacion sobre tool calling: al estar construido sobre SmolLM3-3B con Apache 2.0 y documentar el proceso de seleccion y los resultados en BFCL, sirve como referencia reproducible para estudiar el equilibrio entre invocar y abstenerse.
- Generacion de plantillas de llamadas en pipelines de datos: producir ejemplos sinteticos de llamadas correctas y de rechazos para aumentar datasets de entrenamiento de otros modelos.

## Benchmarks y rendimiento

Resultados declarados por el autor (autoevaluados, no verificados por terceros) sobre BFCL v4 (bfcl-eval 2026.3.23):

| Modelo | Non-live | Live | Multi-turn | No invocar (non-live) | No invocar (live) |
|---|---|---|---|---|---|
| Sentinel-3B (run 1) | 82,48% | 62,84% | 5,12% | 78,75% (189/240) | 69,34% (613/884) |
| Sentinel-3B (repeat run) | 82,10% | 62,84% | 4,75% | 78,75% (189/240) | 69,34% (613/884) |
| Llama-3.2-3B-Instruct (FC) | 82,17% | 58,40% | 4,25% | 62,50% (150/240) | 41,86% (370/884) |
| Phi-4-mini-instruct (FC) | 73,65% | 55,51% | 0,00% | 78,75% (189/240) | 82,47% (729/884) |
| SmolLM3-3B (base, sin entrenamiento) | 79,96% | 64,77% | 1,88% | 63,75% (153/240) | 63,69% (563/884) |

El autor no publica la puntuacion "Overall" de BFCL porque la seccion agentica (busqueda web y memoria) no se evaluo al requerir una clave de busqueda de pago. No hay resultados publicados de MMLU, HumanEval, GSM8K ni otros benchmarks generales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp16, los pesos de 3,07B parametros ocupan aproximadamente 6,2 GB, por lo que se necesitan alrededor de 7-8 GB de VRAM incluyendo cache de contexto. En cuantizacion de 8 bits, unos 3,5-4 GB; en 4 bits, unos 2-2,5 GB (estimaciones a partir del tamano de parametros; no confirmadas por el autor).
- GPU recomendadas: cualquier GPU con 8 GB o mas para fp16 (RTX 3060 Ti, RTX 4060 Ti, RTX 4070 y superiores); A100, H100 o L40S para despliegues con concurrencia.
- Cabe en GPU consumer: si, en tarjetas de 8 GB o mas en fp16 y en tarjetas de 4-6 GB con cuantizacion.
- Opciones de despliegue: transformers (libreria declarada), endpoints compatibles; vLLM, TGI, llama.cpp u Ollama no estan confirmados en la informacion disponible, aunque al ser un transformer estandar de SmolLM3 deberian ser adaptables.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | BFCL non-live | BFCL live | BFCL multi-turn | Licencia |
|---|---|---|---|---|---|---|
| Sentinel-3B | ~3B | No disponible | 82,10% | 62,84% | 4,75% | Apache 2.0 |
| SmolLM3-3B (base) | ~3B | No disponible | 79,96% | 64,77% | 1,88% | Apache 2.0 |
| Llama-3.2-3B-Instruct | ~3B | No disponible | 82,17% | 58,40% | 4,25% | Llama 3.2 Community |
| Phi-4-mini-instruct | ~3,8B | No disponible | 73,65% | 55,51% | 0,00% | MIT |

Sentinel-3B mejora a su base en non-live y multiturno y en capacidad de absteccion, pero queda ligeramente por debajo del base en live. Frente a Llama-3.2-3B esta practicamente empatado en non-live y por delante en live y multiturno, con mejor absteccion. Frente a Phi-4-mini gana en invocacion pero pierde en absteccion sobre preguntas live (69,34% frente a 82,47%).

## Limitaciones y advertencias

- Resultados autoevaluados y no verificados: el modelo no esta en el leaderboard oficial de BFCL y las cifras proceden de ejecuciones propias del autor con el kit oficial.
- Rendimiento multiturno muy bajo (4,75%): no es adecuado para agentes con conversaciones largas o encadenamiento de varias llamadas dependientes.
- Solo ingles declarado; el rendimiento en castellano u otros idiomas no esta evaluado y probablemente sea deficiente.
- No se evaluo la seccion agentica de BFCL (busqueda web y memoria), por lo que no hay datos sobre comportamiento agentico real.
- Riesgo de alucinacion en argumentos de llamadas y en texto generado, inherente a un modelo de 3B; requiere validacion de esquemas y de tipos en produccion.
- Sesgos: no se documentan evaluaciones de sesgo ni de seguridad en la informacion disponible.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base SmolLM3-3B debe cumplir tambien su propia licencia (Apache 2.0) y los datasets de entrenamiento tienen condiciones propias (xLAM CC-BY-4.0, Hermes y Glaive Apache 2.0).
- Longitud de contexto no documentada en la ficha; conviene consultar la model card de SmolLM3-3B antes de disenar prompts largos.
- El proceso de entrenamiento descarta checkpoints con mejores puntuaciones globales por fallar el criterio de absteccion; esto implica que el modelo esta optimizado para ese equilibrio concreto y no para maximizar la precision bruta de invocacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sentovara/Sentinel-3B
- Modelo base SmolLM3-3B: https://huggingface.co/HuggingFaceTB/SmolLM3-3B
- Dataset Salesforce xLAM function-calling 60k: https://huggingface.co/datasets/Salesforce/xlam-function-calling-60k
- Dataset NousResearch Hermes function-calling: https://huggingface.co/datasets/NousResearch/hermes-function-calling-v1
- Dataset Glaive function-calling v2: https://huggingface.co/datasets/glaiveai/glaive-function-calling-v2
- Berkeley Function Calling Leaderboard (BFCL): https://gorilla.cs.berkeley.edu/leaderboard.html
