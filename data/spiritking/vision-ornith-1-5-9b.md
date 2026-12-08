# SpiritKing/VISION-Ornith-1.5-9B

## Resumen

VISION-Ornith-1.5-9B es un adaptador LoRA (PEFT) desarrollado por SPIRIT ORG que se aplica sobre el modelo base ornith-ai/Ornith-1.5-9B, un transformer decoder-only de 9.000 millones de parametros. El adaptador especializa el modelo base para asistencia de escritorio local: llamada a 27 herramientas del sistema (clima, bolsa, criptomonedas, gestion de ficheros, busqueda de codigo, renderizado de UI, control de ventanas y portapapeles, temporizadores y estado del sistema), generacion y reparacion de codigo, razonamiento paso a paso y respuestas en formato hablado para el modo voz de la aplicacion.

El modelo se distribuye exclusivamente como pesos de adaptador (2,2 GB de repositorio), con una version GGUF cuantizada publicada en un repositorio separado. La licencia es MIT, heredada del modelo base, y el unico idioma declarado es el ingles. El adaptador corresponde a la generacion continua numero 18: se reentrena automaticamente cada dia en la capa gratuita de Kaggle (2 x Tesla T4) con un presupuesto fijo de 4,2 horas y solo sustituye al adaptador anterior si no empeora en una puerta de evaluacion fija.

La relevancia actual del proyecto reside en su enfoque de entrenamiento continuo de bajo coste y en su orientacion a un asistente de escritorio completamente local, sin dependencia de servicios en la nube. No obstante, la evaluacion publicada es un smoke test sobre un conjunto fijo pequeno (38 tareas), no una encuesta de capacidades, y el propio autor advierte de que las puntuaciones perfectas en tareas vistas en entrenamiento miden memorizacion, no generalizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Ornith-1.5-9B) con adaptador LoRA/QLoRA (PEFT) |
| Parametros totales | 9B en el modelo base; el adaptador LoRA no declara numero de parametros entrenables |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (QLoRA en entrenamiento); build GGUF cuantizado en repositorio separado (niveles no especificados) |
| Idiomas soportados | Ingles |
| Licencia | MIT (heredada del modelo base) |
| Formato de pesos | safetensors (adaptador PEFT); GGUF en repositorio separado |
| Modelo base | ornith-ai/Ornith-1.5-9B |
| Dataset de entrenamiento | SpiritKing/VISION-v2-Agent-Dataset |
| Libreria | peft (compatible con transformers) |
| Tamano del repositorio | 2,2 GB |
| Descargas | 458 |
| Likes | 1 |
| Fecha de creacion | 2026-10-21 |
| Ultima actualizacion | 2026-12-07 |

## Arquitectura y entrenamiento

El adaptador se aplica sobre un transformer decoder-only causal de 9B parametros mediante LoRA/QLoRA con fine-tuning continuo sobre el adaptador previo. El entrenamiento se ejecuta en la capa gratuita de Kaggle sobre 2 x Tesla T4 con un presupuesto exacto de 4 horas de reloj por dia, impuesto por un temporizador; el tiempo por paso se calibra para ajustarse a ese presupuesto. Cada generacion es una actualizacion continua pequena, no un preentrenamiento, y no anade conocimiento nuevo al modelo base.

Los datos se mezclan a diario a partir de cuatro fuentes: curriculum de codigo y razonamiento (~690 filas, con Evol-Instruct, Magicoder, GSM8K y MATH-500), voz (~89 filas para la forma de respuesta hablada, robustez ante errores de ASR e intenciones habladas), llamadas a herramientas y forma de codigo (~61 filas con llamadas explicitas para las 27 herramientas y codigo multifuncion) y replay (200 filas del dataset publicado para resistir el olvido catastrofico). La telemetria de feedback de usuario permanece a 0 hasta que la aplicacion se lance. Cada candidato se verifica antes de entrar en el pool: el codigo Python se parsea con `ast`, se descartan prompts por debajo de un umbral de longitud y las llamadas a herramientas deben nombrar una herramienta real con argumentos objeto; la tasa de aprobacion actual es de aproximadamente el 98%.

Una innovacion operativa destacable es el mecanismo de puerta de evaluacion: el adaptador solo reemplaza al incumbente si no obtiene una puntuacion peor en un conjunto fijo de evaluacion, lo que convierte el ciclo diario en un proceso de integracion continua con regresion controlada. El modelo base emite su razonamiento envuelto en etiquetas think antes de la respuesta y las llamadas a herramientas en un formato XML propio (`<tool_call>`, `<function=...>`, `<parameter=...>`), aunque tambien produce ocasionalmente llamadas en estilo JSON; ambos formatos se aceptan.

## Capacidades

- Llamada a funciones y herramientas: soporte explicito de las 27 herramientas del escritorio VISION (clima, bolsa, criptomonedas, ficheros, busqueda de codigo, renderizado de UI, control de ventanas y portapapeles, temporizadores, estado del sistema) mediante el formato XML del modelo base.
- Generacion y reparacion de codigo en Python y otros lenguajes, con verificacion sintactica mediante `ast` en el pipeline de entrenamiento.
- Razonamiento paso a paso en matematicas y logica, con modo de razonamiento previo a la respuesta (etiquetas think).
- Respuestas en formato hablado: texto corto, sin markdown y con numeros escritos como se pronuncian, orientado al modo voz de la aplicacion.
- Robustez ante errores tipograficos de ASR en las intenciones habladas.
- Codigo multifuncion (varias funciones en una misma respuesta).
- Capacidades multilingues: solo ingles declarado; el resto de idiomas queda fuera de alcance.
- Capacidad de vision: el tag `vision` aparece en el repositorio, pero la model card no describe ninguna capacidad multimodal ni modulo de vision; se interpreta como referencia a la aplicacion VISION, no a entrada de imagenes.

## Casos de uso

- Asistente de escritorio local con control de herramientas: el adaptador traduce peticiones en lenguaje natural a llamadas estructuradas sobre las 27 herramientas del sistema (por ejemplo, consultar el estado del sistema o crear un temporizador), lo que permite integrar el modelo en la aplicacion VISION sin enviar datos a la nube.
- Generacion de codigo en el editor: dado que el entrenamiento incluye curriculum de codigo (Evol-Instruct, Magicoder) y verificacion con `ast`, el modelo puede proponer y reparar funciones Python dentro de un flujo de edicion asistida, con revision humana obligatoria antes de aplicar cambios.
- Modo voz de la aplicacion: gracias al entrenamiento especifico en forma hablada y robustez ante errores de ASR, el modelo produce respuestas breves y pronunciables, adecuadas para sintesis de voz en un asistente de escritorio.
- Consultas de datos de mercado: las herramientas de bolsa y criptomonedas permiten al modelo responder a preguntas de cotizacion delegando la obtencion del dato en la funcion correspondiente, reduciendo el riesgo de cifras inventadas si la aplicacion fuerza la llamada a herramienta.
- Razonamiento matematico asistido en local: con datos de GSM8K y MATH-500 en el curriculum, el modelo puede resolver problemas paso a paso en un entorno sin conexion, util para entornos con requisitos de privacidad.
- Automatizacion de busqueda en el codigo del usuario: la herramienta de busqueda de codigo permite al modelo localizar fragmentos relevantes en un repositorio local y explicarlos, como paso previo a una refactorizacion manual.
- Prototipado de agentes con tool calling: al aceptar tanto el formato XML nativo como llamadas estilo JSON, el adaptador sirve para probar pipelines de agentes de multiples pasos en hardware modesto (2 x T4 en 4-bit).

## Benchmarks y rendimiento

Los unicos datos publicados son la evaluacion propia del autor sobre un conjunto fijo de 38 tareas, dividido entre tareas retenidas (formuladas de forma distinta a los datos de entrenamiento) y tareas vistas en entrenamiento.

| Conjunto | Aprobadas | Total | Tasa | Interpretacion |
|---|---|---|---|---|
| Retenidas (held out) | 19 | 19 | 100,0% | Generalizacion |
| Vistas en entrenamiento | 19 | 19 | 100,0% | Memorizacion |
| Total | 38 | 38 | 100,0% | Smoke test |
| Modelo base (referencia) | no disponible | 38 | 68,4% | Linea base |

Rendimiento medido en 2 x Tesla T4 a 4 bits: 5,26 tokens/s y 10,87 s por tarea. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, y el propio autor advierte de que una puntuacion alta en este conjunto no demuestra que el modelo sea bueno.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; un modelo de 9B en fp16 requiere aproximadamente 18 GB de pesos, y en 4 bits alrededor de 5-6 GB, mas overhead de contexto y del adaptador.
- GPU recomendadas: el autor entrena y evalua en 2 x Tesla T4 (16 GB cada una); para inferencia en fp16 se recomienda una A100 o H100 por comodidad, aunque una unica T4 con cuantizacion 4-bit es suficiente segun la configuracion reportada.
- GPU de consumo: cabe previsiblemente en RTX 4090 (24 GB) en fp16 y en GPUs de 8-12 GB (RTX 3060, 4060, 4070) usando la build GGUF cuantizada; no hay mediciones publicadas para estas configuraciones.
- Opciones de despliegue: transformers + peft para el adaptador safetensors; llama.cpp u Ollama para la build GGUF; vLLM y TGI no estan documentados para este adaptador en la informacion disponible.
- Latencia y throughput: 5,26 tokens/s y 10,87 s por tarea en 2 x T4 a 4 bits; no hay datos para otras GPUs.

## Comparativa con modelos similares

No hay datos publicados que permitan comparar este adaptador con alternativas de la misma categoria (asistentes de escritorio con tool calling sobre modelos de ~9B). La tabla siguiente recoge solo los datos disponibles del propio modelo y de su base; el resto de campos se marca como no disponible.

| Modelo | Parametros | Contexto | Tool calling | Licencia | Evaluacion publicada |
|---|---|---|---|---|---|
| VISION-Ornith-1.5-9B (adaptador) | 9B (base) | no disponible | Si, 27 herramientas | MIT | 38/38 en conjunto propio (smoke test) |
| ornith-ai/Ornith-1.5-9B (base) | 9B | no disponible | Parcial (formato XML nativo) | no disponible | 68,4% en el mismo conjunto |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El adaptador es una actualizacion continua pequena (4 horas diarias en 2 x T4) y no anade conocimiento nuevo al modelo base; no debe tratarse como un modelo reentrenado.
- La evaluacion es un smoke test de 38 tareas sobre un conjunto fijo, no una encuesta de capacidades; las puntuaciones perfectas en tareas vistas miden memorizacion.
- El pool de entrenamiento esta dominado por curriculos publicos de codigo y matematicas; el comportamiento especifico de la aplicacion VISION es una minoria de la mezcla.
- Solo soporta ingles; el resto de idiomas queda explicitamente fuera de alcance.
- Riesgo de alucinacion inherente a un modelo de 9B: el autor excluye usos que requieran correccion garantizada sin revision humana (medico, legal, financiero) y sistemas de seguridad critica.
- El comportamiento de seguridad es instruction-following, no una garantia: la aplicacion debe imponer permisos de forma independiente y nunca tratar el juicio del modelo como frontera de seguridad.
- No se permite el control autonomo del ordenador: el modelo propone y explica, no hace clic, escribe ni borra por si mismo.
- La licencia MIT permite uso comercial, pero se hereda del modelo base; conviene verificar las condiciones de ornith-ai/Ornith-1.5-9B antes de desplegar en produccion.
- La telemetria de feedback de usuario esta a 0 hasta el lanzamiento de la aplicacion, por lo que el ciclo de mejora aun no se ha validado con datos reales.

## Enlaces

- Repositorio del adaptador en Hugging Face: https://huggingface.co/SpiritKing/VISION-Ornith-1.5-9B
- Build GGUF cuantizada: https://huggingface.co/SpiritKing/VISION-Ornith-1.5-9B-GGUF
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-9B
- Dataset de entrenamiento: https://huggingface.co/datasets/SpiritKing/VISION-v2-Agent-Dataset
- Repositorio de codigo: https://github.com/Akilesh8950/VISION
- Paper: no disponible
- Demo: aplicacion de escritorio VISION para Windows, local y no alojada
