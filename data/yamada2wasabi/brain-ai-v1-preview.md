# yamada2wasabi/brain-ai-v1-preview

## Resumen

brain-ai v1 preview es un modelo de lenguaje de tipo transformer, extremadamente pequeno (14.698.560 parametros totales, unos 14,7 millones), desarrollado por el usuario yamada2wasabi. Su objetivo declarado es funcionar de forma completamente offline en dispositivos de muy bajos recursos, concretamente en la electronic dictionary Sharp Brain, que opera bajo Windows CE 6.0 con solo 128 MB de RAM. El modelo se distribuye tambien como parte de una aplicacion empaquetada cuyo archivo de modelo ocupa aproximadamente 6,7 MB.

Se trata de un modelo de generacion de texto conversacional, especializado en japones, con soporte para invocacion de herramientas (calculadora, busqueda en enciclopedia offline, notas y consulta de hora). Su relevancia actual radica en que explora el limite inferior de tamano para modelos de lenguaje funcionales en hardware legacy, un nicho muy alejado de los modelos frontier pero interesante para investigacion sobre eficiencia extrema y despliegue en dispositivos sin GPU ni conectividad.

Es una version preview: el propio autor advierte que la precision del conocimiento y la capacidad de razonamiento estan muy limitadas y que no debe usarse en aplicaciones donde se requiera exactitud. La licencia es CC BY-SA 4.0, condicionada por incluir conocimiento derivado de Wikipedia en japones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (no se especifica variante concreta; cargable con `AutoModelForCausalLM`) |
| Parametros totales | 14.698.560 (aprox. 14,7 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el formato de distribucion en app ocupa aprox. 6,7 MB) |
| Idiomas soportados | japones (ja) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | safetensors (repo transformers); formato propietario en la app distribuida |

## Arquitectura y entrenamiento

La informacion disponible confirma que es un modelo transformer cargable mediante `AutoModelForCausalLM` de la libreria transformers, con un total de 14.698.560 parametros. No se detalla en la model card el numero de capas, dimensiones ocultas, mecanismo de atencion ni si emplea alguna variante especifica (por ejemplo, atencion lineal o decodificacion especulativa); estos datos figuran como no disponibles.

En cuanto a los datos de entrenamiento, la model card indica la composicion de las fuentes: Wikipedia en japones (bajo CC BY-SA 4.0), el dataset github-code-clean limitado a codigo con licencias MIT, Apache-2.0 y BSD, y datos generados sinteticamente por un modelo denominado Qwen3.8-27B (Apache-2.0). No se especifica el numero de tokens de entrenamiento ni si hubo fases de RLHF o DPO. El modelo emplea un formato de dialogo con etiquetas especiales (`<|user|>`, `<|end|>`, `<|bot|>`) y un mecanismo de llamada a herramientas mediante `<|call|>` y `<|result|>`. La funcion de calculo aritmetico precisa que menciona la model card no esta incluida en la version transformers, solo en la aplicacion distribuida.

## Capacidades

- Generacion de texto conversacional en japones, orientada a dialogos cotidianos y consultas sencillas.
- Invocacion de herramientas: calculadora (`calc`), busqueda en enciclopedia offline (`search`), notas (`memo`) y consulta de hora (`time`), mediante el protocolo `<|call|>` / `<|result|>`.
- Respuesta a preguntas basicas de programacion en Python, C, C++, Java y Go.
- Soporte de conversacion multi-turno mediante el formato de etiquetas de dialogo.
- Capacidad aritmetica asistida (suma, resta, multiplicacion, division, porcentajes y potencias) en la version de aplicacion, no en la de transformers.
- No dispone de vision, audio, modo thinking explicito ni capacidades multimodales.
- Capacidades multilingues limitadas al japones.

## Casos de uso

- Asistente conversacional offline en electronic dictionaries y dispositivos Windows CE: el modelo esta disenado especificamente para ejecutarse en 128 MB de RAM sin GPU ni conectividad, integrado en la app distribuida con un archivo de modelo de 6,7 MB.
- Calculo asistido en dispositivos sin calculadora cientifica: la app invoca la herramienta `calc` para resolver operaciones aritmeticas y porcentajes de forma exacta, evitando los errores tipicos de un modelo de este tamano en matematicas.
- Consulta rapida de conceptos mediante enciclopedia offline: la herramienta `search` permite recuperar informacion local sin conexion, util en entornos sin red.
- Toma de notas por voz o texto en dispositivos legacy: la herramienta `memo` permite registrar apuntes desde el propio dialogo.
- Ayuda basica de programacion en dispositivos sin IDE: responde preguntas sencillas sobre Python, C, C++, Java y Go, adecuado para consultas de sintaxis o conceptos elementales.
- Demostracion educativa de modelos de lenguaje en hardware embebido: sirve como caso de estudio de entrenamiento e inferencia de un LLM de ~14,7 M de parametros en un entorno con restricciones severas de memoria.
- Prototipado de agentes con tool calling en entornos de bajos recursos: el protocolo `<|call|>` / `<|result|>` permite experimentar con flujos de invocacion de funciones sin infraestructura de servidor.

## Benchmarks y rendimiento

La model card reporta unicamente evaluaciones propias, no estandarizadas:

| Test | Resultado |
|---|---|
| Razonamiento (700 preguntas: calculo, ordenacion, logica) | 69,0% |
| Generacion de codigo Python (50 problemas, evaluados por ejecucion) | 11 / 50 |

El autor indica que la comparacion con benchmarks estandar externos se publicara en el futuro. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Las areas declaradas como deficitarias son el calculo de dias de la semana, la referencia a contenido previo de la conversacion, la generacion de textos largos y el conocimiento factual preciso.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en el formato transformers (14,7 M de parametros); en la app distribuida el modelo ocupa unos 6,7 MB.
- GPU recomendadas: no requiere GPU; puede ejecutarse en CPU. Cualquier GPU consumer moderna (por ejemplo, RTX 4090) es sobredimensionada para este modelo.
- Cabe en cualquier GPU consumer e incluso en dispositivos embebidos; el objetivo declarado es Windows CE 6.0 con 128 MB de RAM.
- Opciones de despliegue: transformers (`AutoModelForCausalLM`), la aplicacion empaquetada `app/brainai-v1-preview.zip` (PC Windows, Brain y Device Emulator). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El autor indica que el funcionamiento en hardware Brain real no esta verificado; solo se ha probado en Device Emulator.

## Comparativa con modelos similares

No se dispone de datos de benchmarks estandar ni de modelos comparables documentados en la informacion proporcionada. Por tamano (aprox. 14,7 M de parametros) se situaria por debajo de modelos pequenos habituales como TinyLlama o Qwen2-0.5B, pero no hay datos que permitan una comparacion rigurosa de rendimiento, contexto o licencia. Se indica por tanto: no disponible.

## Limitaciones y advertencias

- El propio autor advierte que es una version preview con gran limitacion de conocimiento y razonamiento; no debe usarse en aplicaciones que requieran exactitud.
- Riesgo elevado de alucinacion y de generar contenido factualmente incorrecto.
- Limitaciones declaradas: calculo de dias de la semana, referencia a contenido previo de la conversacion, generacion de textos largos y conocimiento factual preciso.
- La version transformers no incluye la funcion de calculo asistido de la app, por lo que los resultados pueden diferir de los de la aplicacion distribuida.
- El funcionamiento en el dispositivo Brain real no esta verificado; solo se ha probado en Device Emulator.
- Licencia CC BY-SA 4.0: permite uso comercial, pero impone atribucion y compartir bajo la misma licencia las obras derivadas; incluye contenido de Wikipedia en japones bajo esa misma licencia.
- Idioma limitado al japones; no se documenta soporte de otros idiomas.
- Longitud de contexto no especificada, lo que dificulta planificar su uso en conversaciones largas.
- Modelo de muy baja difusion (79 descargas, 0 likes) y sin validacion externa publicada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yamada2wasabi/brain-ai-v1-preview
- Contacto indicado por el autor: love-linux-brain@proton.me
- No se han encontrado en la informacion proporcionada enlaces adicionales a papers, blogs, repositorios o demos.
