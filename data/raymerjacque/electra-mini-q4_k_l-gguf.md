# raymerjacque/Electra-Mini-Q4_K_L-GGUF

## Resumen

Electra-Mini es un modelo de lenguaje de tipo transformer denso, derivado mediante ajuste fino del modelo base inclusionAI/Ling-3.0-tiny, y mantenido por MakuluLinux para su sistema operativo con IA integrada denominado AI-OS (nombre en clave Rift). El modelo se publica unicamente en formato GGUF con cuantizacion Q4_K_L, lo que lo orienta a inferencia local en equipos de escritorio y estaciones de trabajo con recursos moderados. Cuenta con aproximadamente 7.900 millones de parametros, un tamano de repositorio de 5 GB y licencia MIT, lo que facilita su redistribucion e integracion comercial.

El ajuste fino se ha orientado a habilidades especificas del escritorio AI-OS Rift: prompts de identidad y marca, flujos de llamada a herramientas (tool calling) y ejemplos de Linux y programacion. No se trata por tanto de un modelo generalista de proposito multiple, sino de un componente de sistema operativo pensado para asistentes locales, automatizacion de tareas de escritorio y asistencia tecnica en entornos Linux.

La relevancia actual del modelo radica en su enfoque: empaquetar un LLM de tamano medio en un formato cuantizado de 4 bits listo para ejecutarse en hardware de consumo, con una licencia permisiva y una orientacion clara a la integracion en el sistema operativo. La informacion publica disponible es, sin embargo, muy limitada: no se detallan idiomas soportados, composicion del dataset de ajuste fino ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de inclusionAI/Ling-3.0-tiny; arquitectura exacta no disponible) |
| Parametros totales | 7.893.392.800 (aproximadamente 7,9 mil millones) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_L (GGUF) |
| Idiomas soportados | No disponibles |
| Licencia | MIT |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de inclusionAI/Ling-3.0-tiny, un modelo de aproximadamente 7,9 mil millones de parametros con arquitectura transformer densa. Sobre esa base, MakuluLinux aplica un ajuste fino orientado a tareas concretas del escritorio AI-OS Rift: habilidades de escritorio, prompts de identidad y marca, flujos de llamada a herramientas y ejemplos de Linux y programacion. No se especifica en la informacion disponible el numero de tokens de ajuste fino, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO.

Tras el ajuste fino, el modelo se convierte a formato GGUF con la cuantizacion Q4_K_L, una variante de cuantizacion de 4 bits con escalas por bloque que busca preservar la calidad del modelo original reduciendo el peso a aproximadamente 5 GB. No se documentan innovaciones tecnicas adicionales como decodificacion especulativa, atencion lineal o arquitecturas hibridas.

## Capacidades

- Generacion de texto conversacional en un unico turno y multi-turno.
- Llamada a herramientas (tool calling) y function calling, segun la orientacion declarada del ajuste fino.
- Flujos de trabajo orientados a agentes de escritorio dentro de AI-OS Rift.
- Asistencia en tareas de Linux: comandos, configuracion y resolucion de problemas.
- Generacion y asistencia de codigo en contextos de programacion general.
- Prompts de identidad y marca especificos del sistema AI-OS.
- Capacidades multilingues: no disponibles en la informacion publica.
- Modo de razonamiento extendido, vision o audio: no disponibles.

## Casos de uso

- Asistente de escritorio integrado en AI-OS Rift: el modelo gestiona conversaciones con el usuario y ejecuta acciones del sistema mediante tool calling, aprovechando su ajuste especifico a las habilidades del escritorio.
- Automatizacion de tareas en Linux: interpretacion de peticiones en lenguaje natural y traduccion a comandos de shell o scripts, apoyandose en los ejemplos de Linux incluidos en el ajuste fino.
- Asistencia a la programacion en local: generacion de fragmentos de codigo y explicaciones dentro de un IDE o terminal, con inferencia en el propio equipo gracias al formato GGUF cuantizado.
- Soporte tecnico de primer nivel: respuestas a preguntas frecuentes sobre el sistema operativo y configuracion, con la ventaja de que el modelo puede ejecutarse sin conexion.
- Enrutamiento de herramientas en pipelines de agentes: uso del modelo como planificador que decide que funcion o herramienta invocar en cada paso de una tarea multi-paso.
- Personalizacion de marca y prompts de identidad: generacion de textos coherentes con la identidad de AI-OS en asistentes y pantallas del sistema.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse localmente y con licencia MIT, permite procesar datos sensibles sin enviarlos a servicios externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5-6 GB con la cuantizacion Q4_K_L incluida en el repositorio, mas overhead de contexto.
- GPU recomendadas: tarjetas con al menos 8 GB de VRAM para comodidad (RTX 3060 Ti, RTX 4060 Ti, RTX 4070); GPU de datacenter como A100 o H100 no son necesarias para este tamano.
- Cabe en GPU de consumo: si, en modelos con 8 GB o mas de VRAM; con 6 GB puede requerir offloading parcial a CPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y otros runners compatibles con GGUF; vLLM y TGI no soportan GGUF de forma nativa sin conversion.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Electra-Mini Q4_K_L | 7,9 mil millones | No disponible | MIT | GGUF | Ajuste fino para AI-OS Rift |
| inclusionAI/Ling-3.0-tiny | Aproximadamente 7,9 mil millones | No disponible | No disponible | No disponible | Modelo base del que deriva |
| Mistral 7B Instruct | 7,2 mil millones | 32k (segun version) | Apache 2.0 | Safetensors, GGUF | Referencia generalista de tamano similar |
| Llama 3.1 8B Instruct | 8,0 mil millones | 128k | Llama 3.1 Community License | Safetensors, GGUF | Referencia generalista de tamano similar |

La comparativa con Mistral 7B y Llama 3.1 8B se ofrece como referencia de categoria por tamano; no se dispone de datos de rendimiento de Electra-Mini que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- La informacion publica es muy escasa: no se documentan idiomas, contexto, dataset de entrenamiento ni benchmarks, lo que dificulta evaluar su calidad real.
- Al estar ajustado especificamente para AI-OS Rift, su rendimiento en tareas generales puede ser inferior al de modelos generalistas del mismo tamano.
- Riesgo de alucinacion inherente a los modelos de este tamano, agravado por la falta de evaluaciones publicadas.
- La cuantizacion Q4_K_L introduce perdida de precision respecto al modelo original; no se han publicado mediciones de esa degradacion.
- Solo se distribuye en GGUF Q4_K_L; no hay versiones en safetensors ni otras cuantizaciones en el repositorio.
- La licencia MIT permite uso comercial, pero el modelo base Ling-3.0-tiny podria tener condiciones adicionales no reflejadas en la informacion disponible; conviene verificar la licencia del modelo base antes de un despliegue comercial.
- El modelo tiene muy poca traccion (140 descargas, 1 like), por lo que no cuenta con validacion de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/raymerjacque/Electra-Mini-Q4_K_L-GGUF
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.0-tiny
- MakuluLinux (sitio del mantenedor): no disponible en la informacion proporcionada
- Paper, blog o demo: no disponibles en la informacion proporcionada
