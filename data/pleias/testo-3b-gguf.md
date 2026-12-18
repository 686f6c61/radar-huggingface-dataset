# PleIAs/testo-3b-GGUF

## Resumen

Testo-3B GGUF es la distribucion en formato GGUF de Testo-3B, un checkpoint de 3.244 millones de parametros desarrollado por PleIAs, un laboratorio de IA centrado en eficiencia de datos y modelos de razonamiento verticales para empresa. El modelo esta orientado a dos capacidades concretas: invocacion de herramientas (tool calling) y lectura de documentos largos de hasta 32.768 tokens de contexto.

La arquitectura es hibrida con capas Gated DeltaNet (una variante de atencion lineal con estado recurrente) combinada con atencion clasica, lo que permite sostener ventanas de 32k tokens con un coste de memoria inferior al de un transformer puramente atencional del mismo tamano. Se distribuye bajo licencia Apache 2.0 y cubre nueve idiomas europeos: ingles, frances, aleman, espanol, italiano, portugues, neerlandes, griego y danes.

Su relevancia practica radica en que un modelo de 3B cuantizado a 8 bits ocupa 3,5 GB y puede ejecutarse en GPU de consumo, manteniendo tool calling y contexto largo, lo que lo hace viable para despliegues locales de agentes documentales sin depender de APIs externas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida con Gated DeltaNet (atencion lineal recurrente) y atencion clasica |
| Parametros totales | 3.244.373.520 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | Q8_0 (8 bits) y BF16 (precision completa) |
| Idiomas soportados | en, fr, de, es, it, pt, nl, el, da |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

Testo-3B emplea una arquitectura hibrida que combina capas Gated DeltaNet con atencion tradicional. Gated DeltaNet es una familia de mecanismos de atencion lineal con estado recurrente que mantiene un coste computacional lineal respecto a la longitud de la secuencia, lo que explica que un modelo de solo 3B de parametros pueda operar con 32k tokens de contexto sin el crecimiento cuadratico de memoria tipico de la atencion completa. La model card etiqueta el modelo como "gated-deltanet" y "hybrid", y las instrucciones de ejecucion requieren un runtime reciente con soporte `qwen35` en llama.cpp, lo que indica que la implementacion de estas capas sigue la ruta de soporte de esa familia de arquitecturas en el ecosistema GGUF.

El entrenamiento se realizo sobre el dataset PleIAs/SYNTH, una coleccion sintetica del propio laboratorio. La model card no detalla el numero de tokens, la composicion del dataset ni si hubo fases de RLHF o DPO. La informacion publica si especifica el comportamiento de razonamiento: la fuerza de razonamiento es `low` cuando se proporcionan herramientas y `medium` en caso contrario, y puede modificarse anadiendo `{reasoning strength: high}` al final del mensaje. El chat template se incluye en los archivos del repositorio.

## Capacidades

- Generacion de texto conversacional multi-turno en nueve idiomas europeos.
- Tool calling y function calling: el modelo fue entrenado con esquemas de herramientas concretos, y la model card incluye un servidor MCP de ejemplo con tres herramientas (`search_wikipedia`, `get_wikipedia_page` y `open_url`) que replican nombres y esquemas vistos en entrenamiento.
- Razonamiento con niveles de esfuerzo configurables (bajo, medio, alto) mediante directiva en el mensaje.
- Contexto largo de hasta 32.768 tokens, adecuado para lectura y sintesis de documentos extensos.
- Modo conversacional con plantilla de chat incluida en los archivos GGUF.
- Compatibilidad con endpoints y con el ecosistema de runtimes GGUF (LM Studio, Ollama, llama.cpp).
- No se mencionan capacidades de vision, audio ni generacion de codigo especializada en la informacion disponible.

## Casos de uso

- Agente documental local: el modelo puede leer contratos, informes o expedientes de hasta 32k tokens y responder preguntas sobre ellos, con la ventaja de que el texto no sale de la maquina al ejecutarse en GGUF sobre hardware propio.
- Asistente con busqueda web integrada: usando el servidor MCP de ejemplo (`search_wikipedia`, `get_wikipedia_page`, `open_url`) como plantilla, se puede construir un agente que resuelva consultas factuales consultando fuentes externas y citando resultados.
- Atencion al cliente multilingue: cubre nueve idiomas europeos con una sola implementacion, lo que simplifica despliegues en mercados como Francia, Alemania, Italia, Portugal o Paises Bajos sin mantener un modelo por idioma.
- Extraccion estructurada de informacion: el soporte de tool calling permite definir funciones con esquemas JSON para extraer campos de documentos largos (fechas, importes, clausulas) de forma programatica.
- Clasificacion y resumen de correos o tickets: con 32k de contexto se pueden procesar hilos completos y devolver categoria, prioridad y resumen en una sola pasada.
- Prototipado rapido en portatil o estacion de trabajo: al ocupar 3,5 GB en Q8_0, permite iterar sobre prompts, plantillas de herramientas y flujos de agente sin coste de API ni infraestructura dedicada.
- Pipeline de CI/CD para pruebas de agentes: sirve como modelo de referencia ligero para validar esquemas de herramientas y plantillas de chat antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,5 GB para la cuantizacion Q8_0 y 6,5 GB para BF16, segun los tamanos de archivo publicados en la model card.
- GPU recomendadas: cualquier GPU con al menos 6 GB de VRAM para Q8_0; para BF16 se recomienda partir de 8 GB. En el rango profesional, A100, H100 o L40S ejecutan el modelo con holgura, aunque el modelo esta claramente orientado a hardware de consumo.
- GPU de consumo compatibles: RTX 3060 de 12 GB, RTX 4060 Ti de 8 GB, RTX 4070, RTX 4080 y RTX 4090 pueden ejecutar Q8_0 con 32k de contexto; las GPU de 6 GB o menos requeriran reducir la ventana de contexto.
- Opciones de despliegue: llama.cpp (`llama-server -hf PleIAs/testo-3b-GGUF:Q8_0 --jinja -c 32768 --temp 0.1`), Ollama (`ollama run hf.co/PleIAs/testo-3b-GGUF:Q8_0`) y LM Studio (`lms import`). Es imprescindible un runtime reciente con soporte `qwen35` en llama.cpp.
- Parametros de inferencia recomendados por el autor: temperatura 0.1, repeat penalty desactivado y contexto de hasta 32.768 tokens.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas publicadas en la informacion proporcionada que permitan contrastar Testo-3B con alternativas concretas. Como referencia estructural, el modelo compite en la categoria de modelos de 3B con contexto largo y tool calling, donde el diferenciador declarado es la arquitectura hibrida Gated DeltaNet y el soporte de nueve idiomas europeos bajo Apache 2.0. Cualquier comparacion numerica con otros modelos de la misma categoria requeriria datos de evaluacion no disponibles en esta ficha.

## Limitaciones y advertencias

- Es un checkpoint temprano ("early 3B checkpoint" segun la model card), por lo que su calidad puede estar por debajo de modelos 3B mas maduros.
- No hay resultados de benchmarks publicados, lo que impide verificar el rendimiento real en tareas estandar como MMLU, HumanEval o GSM8K.
- Riesgo de alucinacion no cuantificado; la model card no documenta tasas de error ni evaluaciones de factualidad.
- Una lista larga de herramientas puede impedir que el modelo invoque correctamente las funciones; el autor recomienda habilitar solo los servidores MCP necesarios.
- Requiere un runtime reciente con soporte `qwen35` en llama.cpp; versiones antiguas de llama.cpp, Ollama o LM Studio pueden no cargar el modelo correctamente.
- La fuerza de razonamiento por defecto baja a `low` cuando hay herramientas disponibles, lo que puede reducir la calidad en tareas que requieran razonamiento profundo si no se ajusta explicitamente.
- La licencia Apache 2.0 permite uso comercial sin restricciones adicionales conocidas, pero no se documentan clausulas especificas de uso aceptable en la informacion disponible.
- El modelo esta entrenado sobre un dataset sintetico propio (PleIAs/SYNTH); no se detalla la composicion ni la cobertura linguistica real por idioma.
- El repositorio tiene 5 descargas y 1 like en el momento de la consulta, por lo que la validacion comunitaria es practicamente inexistente.

## Enlaces

- Repositorio GGUF en Hugging Face: https://huggingface.co/PleIAs/testo-3b-GGUF
- Modelo base en Hugging Face: https://huggingface.co/PleIAs/testo-3b
- Blog post del lanzamiento: https://pleias.ai/blog/testo
- Web de PleIAs: https://pleias.ai/
- Pagina sobre PleIAs: https://pleias.ai/about
- Perfil de PleIAs en Hugging Face: https://huggingface.co/PleIAs
- Articulo sobre PleIAs y Common Corpus: https://www.leptidigital.fr/actualites/common-corpus-pleias-54783/
- Pagina de PleIAs en LinkedIn: https://www.linkedin.com/company/pleias
