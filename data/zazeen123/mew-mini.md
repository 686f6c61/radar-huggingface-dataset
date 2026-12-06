# zazeen123/Mew-mini

## Resumen

Mew-mini es un ajuste fino (SFT) del modelo Qwen3.5-0.8B desarrollado por el usuario zazeen123, orientado especificamente a tareas de agentic tool calling y razonamiento multi-paso en tailandes e ingles. El modelo parte de una base de aproximadamente 0,55 mil millones de parametros (548.444.992 segun los pesos en safetensors) y aplica una cirugia de modelo que incluye la expansion del vocabulario hasta 48.000 tokens para mejorar la cobertura del tailandes, ademas de una configuracion de arquitectura de 12 capas.

El modelo resuelve un problema concreto: dotar a un LLM de tamano reducido de capacidades fiables de llamada a herramientas y de absteccion (es decir, saber cuando responder "no lo se" en lugar de alucinar). Segun la model card, el ajuste se realizo con solo 100 ejemplos diversos durante 3 epocas, lo que lo convierte en un experimento de bajo coste computacional (unos 107 segundos en una RTX 5060 Ti de 16 GB).

Es relevante ahora porque demuestra que un modelo pequeno puede mejorar comportamientos especificos de agente (tool calling y absteccion) con un dataset minimo, manteniendo la licencia Apache 2.0 del modelo base. No obstante, se trata de un modelo experimental con cero descargas y cero likes en el momento de redactar esta ficha, por lo que debe evaluarse con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen3.5), configuracion de 12 capas con "loop architecture" (L1) segun la model card |
| Parametros totales | 548.444.992 (~0,55B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (la model card indica max length de entrenamiento de 2048 tokens) |
| Tipos de cuantizacion | no disponible de forma explicita; se distribuyen pesos en safetensors y GGUF |
| Idiomas soportados | Tailandes e ingles (segun tags y model card); japones con rendimiento debil |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

Mew-mini se construye sobre Qwen3.5-0.8B mediante un proceso de model surgery que incluye la expansion del vocabulario a 48.000 tokens para cubrir el tailandes y una configuracion de 12 capas descrita como "loop architecture" (L1). La model card no detalla el mecanismo exacto de esa arquitectura de bucle ni si altera el numero de capas efectivas del modelo base. El modelo resultante ocupa aproximadamente 1,05 GB en bf16.

El entrenamiento consistio en un SFT con 100 ejemplos diversos: 40 de agentic tool calling, 30 de formato de llamada a herramientas y 30 de absteccion (distinguir entre lo que el modelo sabe y lo que no). Se entrenaron 3 epocas con learning rate de 1e-5, batch size de 2 con acumulacion de gradiente de 4, longitud maxima de 2048 tokens y un tiempo total de aproximadamente 107 segundos en una unica RTX 5060 Ti de 16 GB. No se menciona el uso de RLHF ni DPO, ni el numero de tokens de entrenamiento mas alla de los 100 ejemplos citados.

## Capacidades

- Generacion de texto conversacional en tailandes e ingles.
- Llamada a herramientas (tool calling) con un conjunto predefinido: `list_dir`, `read_file`, `write_file`, `run_tests`, `search_code`, `git_log` y `run_command`.
- Razonamiento multi-paso orientado a tareas de agente.
- Absteccion: el modelo esta entrenado para reconocer cuando no dispone de informacion y responder en consecuencia (mejora de +18,91 puntos segun la model card).
- Soporte de plantilla de chat mediante `apply_chat_template` de transformers.
- Capacidad multilingue limitada a tailandes e ingles; el japones presenta un rendimiento bajo (26,67% de precision).
- No se mencionan capacidades de vision, audio ni modo de razonamiento explicito (la evaluacion se realizo con "thinking off").

## Casos de uso

- Agente de gestion de repositorios: el modelo puede encadenar llamadas a `list_dir`, `read_file` y `search_code` para responder preguntas sobre la estructura y el contenido de un proyecto, gracias a su entrenamiento especifico en estas herramientas.
- Automatizacion de tareas de desarrollo: con `run_tests` y `run_command`, puede integrarse en flujos que ejecuten pruebas o comandos de shell a partir de instrucciones en lenguaje natural, en ingles o tailandes.
- Asistente de control de versiones: la herramienta `git_log` permite construir interfaces conversacionales que resuman el historial de commits de un repositorio.
- Atencion al cliente en tailandes: su soporte nativo de tailandes (73,08% de precision en las pruebas) y su comportamiento de absteccion lo hacen adecuado para entornos donde el modelo debe admitir desconocimiento en lugar de inventar respuestas.
- Despliegue en hardware de consumo: con ~1,05 GB en bf16 y formatos GGUF disponibles, puede ejecutarse en GPUs de gama media o incluso en CPU mediante llama.cpp u Ollama, lo que facilita prototipos locales de agentes.
- Filtrado de consultas sin herramienta disponible: la categoria de absteccion "no-tool" (7/16 aciertos) sugiere uso en sistemas que deben decidir cuando no procede invocar ninguna herramienta, aunque con margen de mejora.
- Investigacion sobre SFT de bajo coste: sirve como referencia reproducible para estudiar como 100 ejemplos y 107 segundos de entrenamiento afectan al comportamiento agentico de un modelo pequeno.

## Benchmarks y rendimiento

Los datos proceden de la model card del autor, evaluados con decodificacion greedy, thinking off y seed 0.

| Metrica | Baseline (Qwen3.5-0.8B) | Mew-mini | Delta |
|---|---|---|---|
| agentic_fresh | 46,67% | 53,33% | +6,66 |
| toolcall | 87,14% | 85,71% | -1,43 |
| abstain | 51,09% | 70,0% | +18,91 |

Desglose por idioma:

| Idioma | Items | Precision |
|---|---|---|
| Ingles | 87 | 78,16% |
| Tailandes | 78 | 73,08% |
| Japones | 15 | 26,67% |

Desglose de tool call por idioma:

| Idioma | Correctos |
|---|---|
| Ingles | 27/27 |
| Tailandes | 28/28 |
| Japones | 4/15 |

Desglose de absteccion por categoria:

| Categoria | Correctos |
|---|---|
| Missing info | 17/24 |
| Fictional | 19/24 |
| No-tool | 7/16 |
| Answerable | 11/16 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,05 GB en bf16 para los pesos; con overhead de activaciones y cache KV, se recomienda al menos 2-4 GB de VRAM para contexto corto.
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM; el autor entreno en una RTX 5060 Ti de 16 GB, pero la inferencia cabe en GPUs mucho menores.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090, etc.) e incluso en iGPUs con suficiente memoria compartida.
- Opciones de despliegue: transformers (referencia oficial en la model card), llama.cpp y Ollama mediante los pesos GGUF publicados; vLLM y TGI no estan confirmados en la informacion disponible.
- Latencia y throughput: no disponibles. El unico dato temporal es el entrenamiento (~107 s), no la inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Mew-mini | ~0,55B | no disponible (entrenamiento a 2048) | Apache 2.0 | Ajuste SFT para tool calling y absteccion en tailandes/ingles |
| Qwen3.5-0.8B (base) | ~0,8B | no disponible | Apache 2.0 | Modelo base; peor absteccion (51,09%) y agentic_fresh (46,67%) |
| Qwen2.5-0.5B | ~0,5B | 32.768 tokens (segun especificaciones publicas de Qwen2.5) | Apache 2.0 | Alternativa generalista sin ajuste agentico especifico |
| SmolLM2-360M | ~0,36B | 8.192 tokens (segun especificaciones publicas) | Apache 2.0 | Modelo pequeno generalista, sin soporte nativo de tailandes |

La comparativa con Qwen2.5-0.5B y SmolLM2-360M se basa en caracteristicas publicas generales de esos modelos; no se dispone de evaluaciones cruzadas en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo experimental con cero descargas y cero likes en el momento de la ficha; no hay validacion independiente de los resultados.
- El ajuste se realizo con solo 100 ejemplos, lo que limita la generalizacion y aumenta el riesgo de sobreajuste a los formatos de herramienta concretos.
- El rendimiento en japones es muy bajo (26,67%), por lo que no debe usarse fuera de tailandes e ingles.
- La absteccion en la categoria "no-tool" es debil (7/16) y la de "answerable" tambien es limitada (11/16), lo que puede provocar rechazos indebidos o llamadas innecesarias a herramientas.
- El toolcall empeoro ligeramente respecto al baseline (-1,43 puntos), por lo que no hay garantia de mejora uniforme.
- La model card no especifica la longitud de contexto real del modelo ni los tipos de cuantizacion disponibles; el max length de 2048 corresponde al entrenamiento.
- Riesgo de alucinacion inherente a modelos de este tamano, especialmente en consultas fuera del dominio de herramientas entrenadas.
- La arquitectura "12-layer loop" no esta documentada en detalle; conviene verificar el comportamiento real antes de usarla en produccion.
- Licencia Apache 2.0 permite uso comercial, pero al ser un modelo derivado conviene revisar tambien las condiciones del modelo base Qwen3.5-0.8B.
- No se han publicado evaluaciones en benchmarks estandar, lo que dificulta comparar su calidad general con otros modelos.

## Enlaces

- Hugging Face: https://huggingface.co/zazeen123/Mew-mini
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- No se han encontrado en la busqueda web papers, blogs, repositorios o demos adicionales asociados a este modelo.
