# SpiritKing/VISION-Ornith-1.5-9B

## Resumen

VISION-Ornith-1.5-9B es un adaptador LoRA (PEFT) publicado por SpiritKing (SPIRIT ORG) sobre el modelo base ornith-ai/Ornith-1.5-9B, un modelo causal decoder-only de aproximadamente 9.000 millones de parametros. El adaptador especializa el modelo base para asistencia de escritorio local: invocacion de 27 herramientas de sistema (clima, bolsa, criptomonedas, ficheros, busqueda de codigo, renderizado de UI, control de ventanas y portapapeles, temporizadores, estado del sistema), escritura y reparacion de codigo, razonamiento paso a paso en matematicas y logica, y respuestas en formato hablado para modo voz.

El repositorio contiene unicamente los pesos del adaptador (unos 3,0 GB), no el modelo completo; para usarlo hay que cargar el base y aplicar el adaptador con PEFT. El autor publica ademas una version cuantizada en GGUF en un repositorio separado. La relevancia actual reside en su enfoque de entrenamiento continuo: el adaptador se reentrena a diario en la capa gratuita de Kaggle (2 x Tesla T4, presupuesto fijo de 4,2 horas) y solo sustituye a la version anterior si no empeora en una puerta de evaluacion fija. La iteracion publicada es la generacion continua numero 22.

El autor reporta una evaluacion propia de 43/48 (89,6%) frente al 68,4% del modelo base, con 82,8% en tareas reservadas (generalizacion) y 100% en tareas vistas durante el entrenamiento (memorizacion). Son cifras de una prueba de humo sobre un conjunto pequeno y fijo, no de un benchmark estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal decoder-only con adaptador LoRA (PEFT) sobre ornith-ai/Ornith-1.5-9B |
| Parametros totales | No disponible para el adaptador; el modelo base es de ~9B segun su denominacion |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | QLoRA durante el entrenamiento; version GGUF cuantizada publicada en repositorio separado (tipos concretos no disponibles) |
| Idiomas soportados | Ingles |
| Licencia | MIT (heredada del modelo base) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); GGUF en SpiritKing/VISION-Ornith-1.5-9B-GGUF |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA/QLoRA de ajuste continuo sobre un transformer causal decoder-only de 9B. El adaptador ensena cuatro competencias: llamada a 27 herramientas de escritorio, generacion y reparacion de codigo, razonamiento paso a paso y respuestas en formato hablado (frases cortas, sin Markdown, numeros escritos como se pronuncian). El modelo base emite razonamiento envuelto en etiquetas think antes de la respuesta final, y las llamadas a herramientas en una sintaxis propia basada en etiquetas tool_call/function/parameter, aunque a veces tambien produce llamadas en estilo JSON; ambas formas se aceptan.

El entrenamiento es continuo e incremental: cada pasada es una ejecucion de 4,2 horas sobre el adaptador anterior, con un presupuesto de reloj fijo, en la capa gratuita de Kaggle con 2 x Tesla T4. Los datos se mezclan a diario: ~690 filas de curriculo de codigo y razonamiento (Evol-Instruct, Magicoder, GSM8K, MATH-500), ~89 filas de voz (forma de respuesta hablada, robustez a erratas de ASR, intenciones habladas), ~61 filas de llamadas a herramientas y forma de codigo, y 200 filas de replay del dataset publicado para mitigar el olvido catastrofico. Cada candidato se verifica antes de entrar en el pool: el codigo Python se parsea con `ast`, se descartan prompts por debajo de un minimo de longitud y las llamadas a herramientas deben nombrar una herramienta real con argumentos de tipo objeto. La tasa de aceptacion actual ronda el 98%.

## Capacidades

- Generacion de texto conversacional en ingles.
- Llamada a funciones y herramientas (27 herramientas de escritorio: clima, bolsa, cripto, ficheros, busqueda de codigo, renderizado de UI, control de ventanas y portapapeles, temporizadores, estado del sistema).
- Escritura y reparacion de codigo en Python y otros lenguajes.
- Razonamiento paso a paso en matematicas y logica, con etiquetas think antes de la respuesta.
- Modo voz: respuestas cortas, sin Markdown y con numeros escritos como se pronuncian.
- Robustez a erratas de ASR en intenciones habladas.
- Capacidad de agente multi-paso limitada a proponer y explicar acciones; no ejecuta acciones por si mismo.
- No incluye vision real pese a la etiqueta "vision" del repositorio: la etiqueta parece referirse al nombre del proyecto, no a entrada multimodal.

## Casos de uso

- Asistente de escritorio local: el adaptador invoca las 27 herramientas del proyecto VISION para consultar clima, bolsa, cripto, estado del sistema o gestionar ficheros y portapapeles desde una aplicacion de escritorio que corre en la maquina del usuario, sin enviar datos a la nube.
- Modo voz en aplicaciones de escritorio: el adaptador genera respuestas cortas, sin Markdown y con numeros escritos como se pronuncian, adecuadas para sintesis de voz directa y para entradas con erratas de reconocimiento automatico del habla.
- Reparacion de codigo en editores locales: el modelo escribe y corrige codigo Python (y otros lenguajes) y puede integrarse en un asistente de IDE que proponga parches, con validacion posterior mediante parseo `ast` o tests.
- Automatizacion de consultas de datos de mercado: con las herramientas de bolsa y cripto, el modelo puede responder preguntas del tipo "como va X hoy" encadenando llamada a herramienta y respuesta en lenguaje natural.
- Tutoria de matematicas y logica: el modo de razonamiento con etiquetas think permite mostrar el desarrollo paso a paso antes de la respuesta, util en herramientas educativas locales.
- Prototipado de agentes de escritorio: el dataset y el adaptador sirven como base para experimentar con function calling y entrenamiento continuo en hardware gratuito (Kaggle T4), replicando el ciclo diario de reentrenamiento con puerta de evaluacion.
- Gestion de temporizadores y recordatorios locales: el modelo puede crear y consultar temporizadores mediante las herramientas de sistema en una aplicacion de productividad de escritorio.

## Benchmarks y rendimiento

Evaluacion propia del autor sobre un conjunto fijo de 48 tareas (prueba de humo, no benchmark estandar):

| Conjunto | Aprobadas | Total | Tasa | Significado |
|---|---|---|---|---|
| Reservadas (held out) | 24 | 29 | 82,8% | Generalizacion |
| Vistas en entrenamiento | 19 | 19 | 100,0% | Memorizacion |
| Total | 43 | 48 | 89,6% | Comparado con 68,4% del modelo base (+31,6 puntos) |

Rendimiento medido en 2 x Tesla T4 con cuantizacion de 4 bits: 5,98 tokens/s y 9,86 s por tarea. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; para un modelo base de 9B en float16 se situa en torno a 18-20 GB, y en cuantizacion de 4 bits alrededor de 5-6 GB (estimacion orientativa, no confirmada por el autor).
- GPU recomendadas: el autor entrena en 2 x Tesla T4 (16 GB cada una); para inferencia en 4 bits cabe en GPUs consumer de 8 GB o mas (por ejemplo RTX 3060 Ti, RTX 4060, RTX 4070, RTX 4090) usando la version GGUF.
- Cabe en GPU consumer: si, con la version GGUF cuantizada; en float16 requiere GPUs de gama profesional o consumer de 24 GB.
- Opciones de despliegue: transformers + peft (carga del base y aplicacion del adaptador), llama.cpp/Ollama con la version GGUF, y servidores compatibles con GGUF; vLLM y TGI no estan documentados para este adaptador en la informacion disponible.
- Latencia y throughput: 5,98 tokens/s y 9,86 s por tarea en 2 x Tesla T4 con 4 bits, segun el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VISION-Ornith-1.5-9B (adaptador) | Base ~9B + LoRA | No disponible | 89,6% en prueba propia de 48 tareas | MIT | Hugging Face (adaptador + GGUF) |
| ornith-ai/Ornith-1.5-9B (base) | ~9B | No disponible | 68,4% en la misma prueba propia | No disponible | Hugging Face |
| Alternativas de 9B con function calling | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos publicados de modelos comparables de la misma categoria en la informacion proporcionada; la unica comparacion disponible es frente al modelo base.

## Limitaciones y advertencias

- Entrenamiento de solo unas horas diarias en 2 x T4: es una actualizacion continua pequena, no un preentrenamiento, y no anade conocimiento nuevo al modelo base.
- El pool de entrenamiento esta dominado por curriculos publicos de codigo y matematicas; el comportamiento especifico de la aplicacion VISION es una minoria de la mezcla.
- La evaluacion de 43/48 es una prueba de humo sobre un conjunto pequeno y fijo, no una encuesta representativa; una puntuacion alta no garantiza calidad general y una baja en una categoria indica carencia de esa habilidad.
- Solo ingles; no se soportan otros idiomas.
- Riesgo de alucinacion en respuestas y en argumentos de llamadas a herramientas; el codigo generado debe validarse (por ejemplo con `ast` o tests).
- El comportamiento de seguridad es solo seguimiento de instrucciones, no una garantia: la aplicacion debe imponer permisos de forma independiente y nunca tratar el juicio del modelo como frontera de seguridad.
- Uso fuera de alcance: consejo medico, legal o financiero; sistemas criticos de seguridad; control autonomo del ordenador (el modelo propone y explica, no hace clic, escribe ni borra por si mismo); cualquier caso que exija correccion garantizada sin revision humana.
- La licencia MIT se hereda del modelo base; conviene verificar las condiciones del modelo base antes de uso comercial.
- La etiqueta "vision" del repositorio no implica capacidades multimodales de imagen; la model card no describe entrada visual.

## Enlaces

- Repositorio Hugging Face del adaptador: https://huggingface.co/SpiritKing/VISION-Ornith-1.5-9B
- Version GGUF cuantizada: https://huggingface.co/SpiritKing/VISION-Ornith-1.5-9B-GGUF
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-9B
- Dataset de entrenamiento: https://huggingface.co/datasets/SpiritKing/VISION-v2-Agent-Dataset
- Repositorio GitHub del proyecto: https://github.com/Akilesh8950/VISION
- Paper: no disponible
- Demo: aplicacion de escritorio VISION para Windows (local, no alojada)
