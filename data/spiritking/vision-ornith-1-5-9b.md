# SpiritKing/VISION-Ornith-1.5-9B

## Resumen

VISION-Ornith-1.5-9B es un adaptador LoRA (PEFT) publicado por SpiritKing (SPIRIT ORG) sobre el modelo base ornith-ai/Ornith-1.5-9B, un transformer decoder-only de 9.000 millones de parametros. El adaptador no es un modelo completo: ensena al modelo base a desempenar cuatro tareas concretas de asistencia de escritorio: invocar 27 herramientas locales (clima, bolsa, criptomonedas, ficheros, busqueda de codigo, control de ventanas y portapapeles, temporizadores, estado del sistema), escribir y reparar codigo, razonar paso a paso en matematicas y logica, y responder en formato hablado (sin markdown, numeros escritos como se pronuncian) para el modo de voz de la aplicacion.

Su interes practico esta en el ciclo de entrenamiento continuo: el adaptador se reentrena automaticamente cada dia en la capa gratuita de Kaggle con GPU Tesla T4 y un presupuesto fijo de 4,2 horas, y solo sustituye al anterior si no empeora en una puerta de evaluacion fija. La version publicada corresponde a la generacion continua 16. El repositorio contiene unicamente los pesos del adaptador (2,0 GB), con una build GGUF cuantizada publicada aparte.

La relevancia es doble: por un lado, demuestra un patron de mejora incremental de bajo coste sobre un modelo abierto; por otro, su evaluacion declarada (38/38, 100%) es un smoke test sobre un conjunto fijo y pequeno, no una encuesta representativa, por lo que debe interpretarse con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only causal (modelo base Ornith-1.5-9B) con adaptador LoRA/QLoRA (PEFT) |
| Parametros totales | 9B en el modelo base; el adaptador LoRA anade un subconjunto no especificado |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (QLoRA en entrenamiento); build GGUF cuantizada publicada aparte; el adaptador se distribuye en safetensors |
| Idiomas soportados | Ingles |
| Licencia | MIT (heredada del modelo base) |
| Formato de pesos | safetensors (adaptador PEFT); GGUF en el repositorio separado |

## Arquitectura y entrenamiento

El adaptador se aplica sobre ornith-ai/Ornith-1.5-9B, un modelo de lenguaje causal de tipo decoder-only. El entrenamiento es un fine-tuning continuo con LoRA/QLoRA sobre el adaptador anterior, no un preentrenamiento: no anade conocimiento nuevo al modelo base. Cada pasada diaria se ejecuta en una GPU Tesla T4 de la capa gratuita de Kaggle con un presupuesto de reloj de 4,2 horas controlado por temporizador, y el candidato solo reemplaza al adaptador vigente si su puntuacion no empeora en una puerta de evaluacion fija.

La mezcla de datos se regenera cada dia: aproximadamente 690 filas de curriculo de codigo y razonamiento (Evol-Instruct, Magicoder, GSM8K, MATH-500), unas 89 filas de voz (forma de respuesta hablada, robustez a errores tipicos de ASR, intenciones habladas), unas 61 filas de llamadas a herramientas y forma de codigo (llamadas explicitas para las 27 herramientas, codigo multifuncion) y 200 filas de replay del dataset publicado para resistir el olvido catastrofico. Las filas de telemetria estan a cero hasta que la aplicacion se distribuya. Cada candidato se verifica antes de entrar al pool: el codigo Python se parsea con `ast`, se descartan prompts por debajo de un umbral de longitud y las llamadas a herramientas deben nombrar una herramienta real con argumentos de tipo objeto; la tasa de aceptacion actual ronda el 98%.

El modelo base emite razonamiento envuelto en etiquetas think antes de la respuesta y llamadas a herramientas en formato XML con etiquetas function y parameter, aunque tambien produce ocasionalmente llamadas en estilo JSON; ambas formas se aceptan.

## Capacidades

- Llamada a funciones y herramientas: invocacion explicita de las 27 herramientas de escritorio de VISION (clima, bolsa, cripto, ficheros, busqueda de codigo, renderizado de UI, control de ventanas y portapapeles, temporizadores, estado del sistema).
- Generacion y reparacion de codigo en Python y otros lenguajes.
- Razonamiento paso a paso en matematicas y problemas de logica.
- Modo de respuesta hablada: respuestas cortas, sin markdown y con numeros escritos como se pronuncian, para el modo de voz de la aplicacion.
- Razonamiento multi-paso orientado a agentes de escritorio (propone y explica acciones, sin ejecutarlas).
- Robustez a errores tipicos de transcripcion ASR en intenciones habladas.
- Capacidad multilingue: solo ingles.

## Casos de uso

- Asistente de escritorio local: el adaptador permite al modelo interpretar ordenes del usuario y traducirlas en llamadas a herramientas del sistema (por ejemplo, consultar el estado del sistema o gestionar temporizadores) sin salir de la maquina del usuario.
- Consultas de datos en tiempo real: peticiones de clima, cotizaciones de bolsa o criptomonedas se resuelven mediante llamadas a funciones estructuradas, adecuadas porque el adaptador fue entrenado explicitamente con las definiciones de las 27 herramientas.
- Reparacion de codigo en el editor: dado un fragmento Python con errores, el modelo propone correcciones; el entrenamiento con curriculos de codigo (Magicoder, Evol-Instruct) y la verificacion con `ast` respaldan esta tarea.
- Modo de voz manos libres: respuestas breves y sin markdown, con numeros en forma hablada, encajan con la sintesis de voz de la aplicacion y con entradas degradadas por ASR.
- Resolucion guiada de problemas matematicos y de logica: el modelo razona paso a paso antes de responder, util para tutoria o asistencia en el puesto de trabajo.
- Automatizacion de busqueda de ficheros y codigo: localizar ficheros o fragmentos de codigo en el equipo mediante las herramientas de busqueda, integrable en flujos de trabajo del desarrollador.
- Prototipado de agentes con function calling: el formato XML de llamada y su variante JSON sirven como referencia para construir pipelines de agentes que necesiten un modelo pequeno ejecutable en local.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Tareas held out (formulacion distinta al entrenamiento) | 19/19 (100,0%) |
| Tareas vistas en entrenamiento | 19/19 (100,0%) |
| Total | 38/38 (100,0%) frente a 60,5% del modelo base (+39,5 puntos) |
| Velocidad en 2 x Tesla T4, 4-bit | 5,63 tokens/s |
| Tiempo por tarea | 9,92 s |

El propio autor advierte que la evaluacion es un smoke test sobre un conjunto fijo y pequeno, no una encuesta: una puntuacion alta no garantiza calidad general, aunque una puntuacion baja en una categoria si indica que esa habilidad falta. La puntuacion perfecta en tareas vistas mide memorizacion y no demuestra generalizacion por si sola.

## Requisitos de hardware

- VRAM estimada: el modelo base de 9B en fp16 requiere aproximadamente 18 GB; en 4-bit, alrededor de 5-6 GB, mas el overhead del adaptador LoRA.
- GPU recomendadas: A100 o H100 para fp16 sin cuantizar; Tesla T4 (validada por el autor en 2 unidades) o RTX 4090 para 4-bit.
- Cabe en GPU de consumo: si, en 4-bit en tarjetas con 8 GB o mas (por ejemplo RTX 3060 Ti, RTX 4060 Ti, RTX 4090); en fp16 requiere 24 GB o mas.
- Opciones de despliegue: transformers + PEFT (patron documentado en la model card); llama.cpp u Ollama mediante la build GGUF publicada en SpiritKing/VISION-Ornith-1.5-9B-GGUF; vLLM y TGI no estan documentados para este adaptador.
- Latencia y throughput: 5,63 tokens/s y 9,92 s por tarea medidos en 2 x Tesla T4 en 4-bit; no hay datos para otras GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VISION-Ornith-1.5-9B | 9B (base) + LoRA | no disponible | Asistente de escritorio con 27 herramientas y voz | MIT | Hugging Face (adaptador y GGUF) |
| ornith-ai/Ornith-1.5-9B | 9B | no disponible | Modelo base generalista | no disponible | Hugging Face |
| SpiritKing/VISION-Ornith-1.5-9B-GGUF | 9B (base) + LoRA | no disponible | Misma funcion, formato cuantizado | MIT | Hugging Face |

No se dispone de datos de benchmarks de modelos alternativos en la informacion proporcionada para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- Entrenado con pocas horas diarias de computo en 2 x T4: es una actualizacion continua pequena, no un preentrenamiento, y no anade conocimiento nuevo.
- El pool de entrenamiento esta dominado por curriculos publicos de codigo y matematicas; el comportamiento especifico de la aplicacion VISION es una minoria de la mezcla.
- La evaluacion es un smoke test sobre un conjunto fijo y pequeno; no debe extrapolarse a calidad general.
- Solo soporta ingles; el resto de idiomas queda fuera de alcance.
- El comportamiento de seguridad depende del instruction-following, no es una garantia: la aplicacion debe imponer permisos de forma independiente y nunca tratar el juicio del modelo como frontera de seguridad.
- Uso fuera de alcance: consejo medico, legal o financiero; tareas que exijan correccion garantizada sin revision humana; control autonomo del ordenador (el modelo propone y explica, no hace clic, escribe ni borra); sistemas de seguridad critica.
- Riesgo de alucinacion inherente a un modelo de 9B sin mecanismos de verificacion propios.
- El adaptador se distribuye como pesos PEFT: requiere cargar el modelo base por separado y no funciona de forma autonoma.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SpiritKing/VISION-Ornith-1.5-9B
- Build GGUF: https://huggingface.co/SpiritKing/VISION-Ornith-1.5-9B-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/SpiritKing/VISION-v2-Agent-Dataset
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-9B
- Repositorio GitHub: https://github.com/Akilesh8950/VISION
- Paper: no disponible
- Demo: aplicacion de escritorio VISION para Windows (local, no alojada)
