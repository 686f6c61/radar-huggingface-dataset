# nokkela-ai/Qwen4-35B-A3B-Strata

## Resumen

Qwen4-35B-A3B-Strata es una cuantizacion del modelo Qwen4-35B-A3B del equipo Qwen de Alibaba, distribuida por strata-engine y replicada en el repositorio de nokkela-ai. El modelo original es un transformer de tipo mezcla de expertos (MoE) con 35 mil millones de parametros totales de los que solo unos 3 mil millones se activan por token, lo que permite una inferencia mucho mas economica que un modelo denso del mismo tamano. Esta variante Strata reorganiza los pesos para que el motor homonimo mantenga los expertos activos en la GPU y el resto en RAM o disco, de modo que el modelo puede ejecutarse en tarjetas graficas de 6 GB o en un Mac con 16 GB de memoria unificada.

La relevancia de esta ficha esta en que ofrece tres packs de cuantizacion (Compact, Balanced y Ultra) con tamanos de 11,49 GB, 22,64 GB y 28,08 GB respectivamente, cada uno acompanado de una tabla de fidelidad frente al modelo original en BF16. El pack Ultra reproduce la siguiente palabra del modelo original el 97,6 % de las veces, el Balanced el 96,8 % y el Compact el 89,3 %, medido sobre 36 prompts y 5.760 tokens. Es, por tanto, una opcion practica para desplegar un MoE de 35B en hardware de consumo sin renunciar a buena parte de la calidad del original.

El repositorio declara licencia Apache 2.0 y un total de 20.480.395.008 parametros en los ficheros safetensors, cifra que no coincide con los 35B nominales del nombre y que conviene tratar con cautela. La model card esta orientada a la aplicacion de escritorio Strata y no incluye informacion sobre datos de entrenamiento, idiomas o benchmarks estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), segun el modelo base Qwen4-35B-A3B |
| Parametros totales | 35B nominales; 20.480.395.008 en safetensors del repo |
| Parametros activos | Aproximadamente 3B por token (A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Tres packs propietarios Strata: Compact (11,49 GB), Balanced (22,64 GB), Ultra (28,08 GB); tabla de lookup de 11,52 GB (o 21,76 GB en version precisa) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (tag del repo); safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos: de los 35B parametros totales solo se activan unos 3B por token, lo que reduce el coste computacional de cada paso de decodificacion. La model card no detalla el numero de expertos, la proporcion de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO; toda esa informacion corresponde al modelo original de Qwen y no se reproduce aqui.

La innovacion de esta variante es el formato Strata, un esquema de cuantizacion y offloading que separa los expertos activos (residentes en VRAM) del resto de pesos (en RAM o disco). El motor Strata 0.2.26 o superior gestiona ese reparto de forma transparente y mantiene la tabla de lookup de embeddings aparte, sin consumir memoria de GPU. La model card menciona el tag `mtp`, asociado a multi-token prediction en la familia Qwen, aunque no se aportan detalles tecnicos sobre su implementacion en este fork.

## Capacidades

- Generacion de texto autoregresiva en modo chat, con y sin modo de razonamiento (thinking).
- Modo thinking con ajustes de muestreo propios: temperature 1.0, top_p 0.95, top_k 20, presence_penalty 0.0.
- Modo sin thinking con temperature 0.7, top_p 0.80, top_k 20 y presence_penalty 1.5.
- Razonamiento multi-paso y decodificacion de cadenas largas, segun las capacidades heredadas del modelo base Qwen4.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible para este fork.
- Capacidades multilingues: no disponibles en la model card.
- Vision o audio: no disponible.
- Ejecucion local en GPU de consumo mediante el motor Strata, con offloading automatico a RAM y disco.

## Casos de uso

- Asistente de escritorio local: el pack Compact (11,49 GB) permite ejecutar un MoE de 35B en una GPU de 12 GB o en un Mac de 16 GB, util para prototipos y uso personal sin conexion.
- Generacion de texto en estaciones de trabajo con una sola GPU de 24 GB: el pack Balanced (22,64 GB) mantiene el 96,8 % de fidelidad frente al original y es adecuado para redaccion asistida y resumen de documentos.
- Despliegue en servidores con GPU de 32 GB: el pack Ultra (28,08 GB) ofrece la mayor fidelidad (97,6 %) y sirve para tareas donde la coherencia del siguiente token es critica, como la generacion de codigo o la respuesta a preguntas tecnicas.
- Razonamiento con modo thinking en entornos sin API externa: los ajustes recomendados (temperature 1.0, top_p 0.95) permiten usar el modelo para analisis de problemas y planificacion multi-paso en local.
- Evaluacion de tecnicas de cuantizacion: la tabla de fidelidad (KL, coincidencia top-1 y top-5) convierte este repo en un banco de pruebas para comparar esquemas de compresion sobre un MoE.
- Investigacion sobre offloading de expertos: el diseno de Strata, que mantiene los expertos activos en VRAM y el resto en RAM, es un caso de estudio para quienes trabajan en inferencia eficiente de modelos MoE.
- Chatbot de atencion al cliente en infraestructura propia: con licencia Apache 2.0 y ejecucion local, encaja en entornos con requisitos de privacidad, aunque la longitud de contexto no esta documentada y debe validarse antes de usarlo con historiales largos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card solo incluye una tabla de fidelidad de los packs frente al modelo original en BF16, medida sobre 36 prompts y 5.760 tokens generados:

| Pack | Misma siguiente palabra | Top-5 del original en top-5 del pack | Deriva (KL) | Cambia una palabra segura |
|---|---:|---:|---:|---:|
| Ultra | 97,622 % | 100,000 % | 0,013379 | 0,04 % |
| Balanced | 96,788 % | 99,983 % | 0,026649 | 0,13 % |
| Compact | 89,288 % | 99,514 % | 0,213052 | 3,69 % |

El prompt mas dificil de los 36 obtuvo 91,87 % en Ultra, 90,62 % en Balanced y 75,62 % en Compact. Una palabra segura es aquella a la que el original asigna probabilidad igual o superior al 90 %.

## Requisitos de hardware

- VRAM estimada: 6 GB como minimo para cualquier pack; 12 GB recomendados para Compact, 24 GB para Balanced y 32 GB para Ultra.
- Mac: 16 GB de memoria unificada como minimo.
- GPU recomendadas por pack: 12 GB (Compact), 24 GB (Balanced), 32 GB (Ultra).
- Cabe en GPU de consumo: si, en tarjetas de 12 GB como la RTX 3060 de 12 GB o la RTX 4070; los packs mayores requieren RTX 4090 (24 GB) o GPUs profesionales de 32 GB.
- Memoria adicional: tabla de lookup de 11,52 GB (o 21,76 GB en version precisa), en RAM, sin consumo de VRAM.
- Opciones de despliegue: motor Strata 0.2.26 o superior (aplicacion de escritorio para Windows, Linux y Mac, o CLI `strata launch`). No se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles; la model card solo indica que con menos memoria las respuestas son mas lentas pero cualitativamente iguales.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-Strata (este) | 35B (20,48B en safetensors) | ~3B | no disponible | Apache 2.0 | GGUF / Strata | Cuantizacion con offloading para hardware de consumo |
| Qwen4-35B-A3B (base) | 35B | ~3B | no disponible | Apache 2.0 | safetensors | Modelo original en BF16, requiere hardware de datacenter |
| Alternativas MoE de ~30-40B | no disponible | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificados en la informacion proporcionada |

## Limitaciones y advertencias

- La model card no documenta sesgos, idiomas soportados ni comportamiento en dominios sensibles; hay que asumir los sesgos del modelo base Qwen4.
- Riesgo de alucinacion propio de los modelos generativos, no cuantificado en este repo.
- El pack Compact cambia una palabra segura en el 3,69 % de los casos y su fidelidad baja al 89,3 %; no es adecuado para tareas que exijan maxima precision.
- La medicion de fidelidad se hizo sobre un unico conjunto de 36 prompts y 5.760 tokens; no refleja el comportamiento en todo tipo de tareas.
- La longitud de contexto no esta disponible, lo que impide garantizar conversaciones largas o documentos extensos.
- El total de parametros en safetensors (20,48B) no coincide con los 35B del nombre; conviene verificar la integridad de los pesos antes de usarlos en produccion.
- El despliegue esta ligado al motor Strata; no se documenta compatibilidad con otros runners, lo que limita la portabilidad.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen4 puede tener terminos adicionales que deben revisarse.
- El repositorio tiene solo 50 descargas y 0 likes, y fue creado en diciembre de 2026; es un fork reciente con poca validacion externa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/nokkela-ai/Qwen4-35B-A3B-Strata
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio original de Strata: https://huggingface.co/strata-engine/Qwen4-35B-A3B-Strata
- Motor Strata en GitHub: https://github.com/Niko1221/Strata
- Descargas de Strata: https://github.com/Niko1221/Strata/releases/latest
