# SpiritKing/VISION-Ornith-1.5-9B

## Resumen

VISION-Ornith-1.5-9B es un adaptador LoRA (PEFT) desarrollado por SPIRIT ORG sobre el modelo base `ornith-ai/Ornith-1.5-9B`, un transformer decoder-only de 9.000 millones de parametros. El adaptador ensena al modelo base a actuar como asistente de escritorio local: llamar a 27 herramientas del sistema (clima, bolsa, criptomonedas, gestion de ficheros, busqueda de codigo, control de ventanas y portapapeles, temporizadores), escribir y reparar codigo, razonar paso a paso y responder en formato hablado para el modo de voz de la aplicacion VISION.

El modelo resuelve el problema de dotar a un LLM generico de un contrato de tool calling concreto y de un estilo de respuesta oral sin reentrenar desde cero, mediante un ciclo de ajuste continuo (generacion 22) que se reentrena cada dia en la capa gratuita de Kaggle con un presupuesto fijo de 4,2 horas sobre 2 x Tesla T4. Solo se publica el adaptador si supera una puerta de evaluacion fija frente al adaptador vigente.

Es relevante por su enfoque de "continual learning" de bajo coste y por su transparencia metodologica: separa explicitamente tareas retenidas (generalizacion) de tareas vistas en entrenamiento (memorizacion), y publica la tasa de exito en ambas. El adaptador reporta 24/29 (82,8%) en tareas retenidas y 19/19 (100%) en tareas vistas, frente al 68,4% del modelo base. La licencia es MIT y los pesos se distribuyen en safetensors (adaptador) y GGUF cuantizado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only causal con adaptador LoRA/QLoRA (PEFT) sobre `ornith-ai/Ornith-1.5-9B` |
| Parametros totales | 9B (modelo base); tamano del adaptador no disponible en detalle |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (usado en la evaluacion); build GGUF publicada en `SpiritKing/VISION-Ornith-1.5-9B-GGUF`; otros tipos no disponibles |
| Idiomas soportados | Ingles unicamente (declarado en la model card) |
| Licencia | MIT (heredada del modelo base) |
| Formato de pesos | safetensors (adaptador PEFT); GGUF en el repositorio separado |
| Tamano del repositorio | 2,6 GB |
| Modelo base | `ornith-ai/Ornith-1.5-9B` |
| Dataset de entrenamiento | `SpiritKing/VISION-v2-Agent-Dataset` |
| Fecha de creacion | 2026-10-21 |
| Ultima actualizacion | 2026-12-13 |

## Arquitectura y entrenamiento

El adaptador se aplica sobre un transformer decoder-only causal de 9B parametros. No se especifica en la informacion disponible la arquitectura interna del base (atencion, capas, dimension oculta) ni la longitud de contexto. El ajuste se realiza con LoRA/QLoRA en modo de entrenamiento continuo: cada generacion parte del adaptador anterior y se entrena con un presupuesto exacto de 4 horas de reloj al dia, controlado por temporizador, sobre hardware gratuito (Tesla T4 en Kaggle). El adaptador actual es la generacion 22.

El dataset se mezcla a diario y se compone de cuatro fuentes: telemetria de la aplicacion (0 filas hasta que la app se publique), curriculo de codigo y razonamiento (~690 filas, con Evol-Instruct, Magicoder, GSM8K y MATH-500), datos de voz (~89 filas para forma de respuesta hablada, robustez a erratas de ASR e intenciones habladas), llamadas a herramientas y forma de codigo (~61 filas con llamadas explicitas a las 27 herramientas) y replay (200 filas del dataset publicado para mitigar el olvido catastrofico). Cada candidato se verifica antes de entrar al pool: el codigo Python se parsea con `ast`, se descartan prompts por debajo de un umbral de longitud y las llamadas a herramientas deben nombrar una herramienta real con argumentos de tipo objeto. La tasa de aceptacion actual es de aproximadamente el 98%.

La innovacion principal es el ciclo de publicacion condicionado: solo se sustituye el adaptador vigente si el candidato no empeora la puntuacion en una puerta de evaluacion fija. El modelo base emite razonamiento envuelto en etiquetas think antes de la respuesta y produce tool calls en formato XML propio (`<tool_call><function=...><parameter=...>`) o en estilo JSON, ambos aceptados por la aplicacion.

## Capacidades

- Generacion de texto conversacional en ingles con soporte de razonamiento paso a paso (etiquetas think).
- Tool calling / function calling sobre 27 herramientas de escritorio: clima, bolsa, criptomonedas, ficheros, busqueda de codigo, renderizado de UI, control de ventanas y portapapeles, temporizadores y estado del sistema.
- Llamadas multi-funcion y encadenamiento de varias herramientas en una misma respuesta.
- Generacion y reparacion de codigo en Python y otros lenguajes.
- Razonamiento matematico y logico (entrenado con GSM8K y MATH-500 entre otros).
- Modo de voz: respuestas cortas, sin markdown y con numeros escritos como se pronuncian, para sintesis de voz.
- Robustez a erratas de reconocimiento automatico del habla (ASR) en las entradas.
- Capacidad de aprendizaje continuo: el adaptador se reentrena a diario y se versiona por generaciones.
- No soporta vision real pese a la etiqueta "vision" del repositorio; la model card no describe entrada de imagenes.
- No soporta idiomas distintos del ingles.

## Casos de uso

- Asistente de escritorio local: el adaptador esta disenado para integrarse en la aplicacion VISION en Windows y ejecutar intenciones del usuario sobre 27 herramientas del sistema (clima, bolsa, ficheros, ventanas) sin enviar datos a la nube, gracias a que corre en la maquina del usuario.
- Automatizacion de tareas de ficheros y portapapeles: el modelo puede proponer y estructurar llamadas para leer, mover o buscar ficheros y manipular el portapapeles, con la aplicacion aplicando los permisos de forma independiente.
- Modo de voz manos libres: sus respuestas en formato hablado (sin markdown, numeros pronunciados) lo hacen adecuado para un asistente por voz que sintetiza la respuesta con TTS en tiempo real.
- Generacion y reparacion de codigo en editores locales: el adaptador mantiene la capacidad de codigo del base y anade forma de llamada a herramientas, por lo que puede integrarse en flujos de "explicar y reparar" fragmentos de Python.
- Razonamiento matematico asistido: util para resolver problemas paso a paso con razonamiento visible en etiquetas think, adecuado para tutoria o verificacion humana posterior.
- Prototipado de agentes de bajo coste: al ser un adaptador LoRA sobre un base de 9B y distribuirse tambien en GGUF, permite montar demos de agentes con tool calling en hardware modesto (por ejemplo, una unica T4 o GPU de consumo).
- Evaluacion de pipelines de aprendizaje continuo: sirve como caso de estudio reproducible de entrenamiento diario con puerta de calidad y mitigacion de olvido mediante replay.

## Benchmarks y rendimiento

La model card solo publica una evaluacion propia de tipo smoke test sobre un conjunto fijo de 48 tareas, separando tareas retenidas y vistas en entrenamiento. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

| Metrica | Adaptador VISION | Modelo base |
|---|---|---|
| Tareas retenidas (generalizacion) | 24/29 (82,8%) | no disponible por categoria |
| Tareas vistas en entrenamiento (memorizacion) | 19/19 (100,0%) | no disponible por categoria |
| Total | 43/48 (89,6%) | 68,4% |
| Velocidad (2 x Tesla T4, 4-bit) | 5,98 tokens/s; 9,86 s por tarea | no disponible |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; para un base de 9B en 4-bit se situa en torno a 6-8 GB, y en float16 en torno a 18-20 GB (estimacion, no publicada por el autor).
- GPU recomendadas para el adaptador: el autor evaluo en 2 x Tesla T4 (16 GB cada una) a 4-bit, con 5,98 tokens/s y 9,86 s por tarea.
- GPU de consumo: el build GGUF publicado permite ejecucion en GPUs consumer con suficiente VRAM para 9B cuantizado; modelos concretos no confirmados por el autor.
- Opciones de despliegue: transformers + PEFT (metodo documentado en la model card), llama.cpp/Ollama a traves del GGUF; vLLM y TGI no estan documentados para este adaptador.
- Latencia y throughput: 5,98 tokens/s en 2 x T4 a 4-bit; no hay datos para otras configuraciones.
- Entrenamiento: 4 horas de reloj al dia sobre Tesla T4 en la capa gratuita de Kaggle, con QLoRA.

## Comparativa con modelos similares

No se dispone de datos de benchmarks estandar ni de comparaciones publicadas con otros adaptadores de asistente de escritorio en la informacion proporcionada. La unica comparacion disponible es contra el modelo base.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VISION-Ornith-1.5-9B (adaptador) | 9B (base) + LoRA | no disponible | 89,6% en suite propia (48 tareas) | MIT | Hugging Face (adaptador + GGUF) |
| Ornith-1.5-9B (base) | 9B | no disponible | 68,4% en la misma suite | no disponible en la informacion | Hugging Face |
| Otros adaptadores de asistente de escritorio | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Entrenamiento de solo 4 horas diarias en 2 x T4: es una actualizacion continua pequena, no un preentrenamiento, y no anade conocimiento nuevo al modelo base.
- Solo ingles: el autor declara explicitamente que el uso fuera del ingles queda fuera de alcance.
- La evaluacion es un smoke test sobre 48 tareas fijas, no una encuesta representativa; una puntuacion alta no garantiza calidad general y una baja en una categoria si indica carencia concreta.
- Riesgo de alucinacion inherente al modelo base; el adaptador no incorpora verificacion factual.
- El pool de entrenamiento esta dominado por curriculos publicos de codigo y matematicas; el comportamiento especifico de la app VISION es una minoria de la mezcla.
- El comportamiento de seguridad es solo instruction-following, no una garantia: la aplicacion debe aplicar permisos de forma independiente y nunca tratar el juicio del modelo como frontera de seguridad.
- Uso fuera de alcance declarado: consejo medico, legal o financiero; cualquier tarea que exija correccion garantizada sin revision humana; control autonomo del ordenador (el modelo propone y explica, no hace clic, escribe ni borra por si mismo); sistemas criticos de seguridad; idiomas distintos del ingles.
- La telemetria de usuario esta a 0 filas hasta que la aplicacion se publique, por lo que el adaptador no se ha ajustado aun con correcciones reales de usuarios.
- La etiqueta "vision" del repositorio puede inducir a error: no se documenta entrada de imagenes.
- Licencia MIT heredada del base: permite uso comercial, pero el autor no ofrece garantias ni soporte.

## Enlaces

- Repositorio del adaptador en Hugging Face: https://huggingface.co/SpiritKing/VISION-Ornith-1.5-9B
- Build GGUF cuantizada: https://huggingface.co/SpiritKing/VISION-Ornith-1.5-9B-GGUF
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-9B
- Dataset de entrenamiento: https://huggingface.co/datasets/SpiritKing/VISION-v2-Agent-Dataset
- Repositorio de codigo: https://github.com/Akilesh8950/VISION
- Paper: no disponible
- Demo: aplicacion de escritorio VISION para Windows (local, no alojada)
