# netprojects/Nemotron-Labs-Dory2.0-4B-MLX-6bit

## Resumen

Nemotron-Labs Dory 2.0 4B es un modelo de lenguaje de NVIDIA perteneciente a su linea Nemotron-Labs. Se trata de un modelo "looped": un unico bloque compartido de 24 capas se ejecuta entre una y cuatro veces por cada token, de modo que un mismo checkpoint permite intercambiar velocidad por precision sin necesidad de cargar un segundo modelo. La arquitectura combina capas recurrentes Gated DeltaProduct con seis capas de atencion, y NVIDIA ha validado contextos de hasta 256 000 tokens.

La version aqui documentada es una conversion a MLX en cuantizacion de 6 bits creada por Paris Michalas (NetProjects, sin afiliacion con NVIDIA) para equipos Mac con Apple Silicon. El repositorio ocupa 3,41 GB y funciona en Macs con 8 GB de memoria. Respecto al modelo base en BF16, conserva el 96,3 % de los siguientes tokens identicos y presenta una divergencia KL de 0,0058, medidos sobre 8192 posiciones de documentos y codigo a 2 bucles.

Su relevancia actual radica en que el modelo razona antes de responder por defecto, soporta llamadas a herramientas y escala su rendimiento con el numero de bucles: NVIDIA reporta 94,6 en AIME25 y 65,5 en SWE-bench Verified a cuatro bucles, con un consumo de tokens por respuesta inferior al de menos bucles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con bloque compartido de 24 capas recurrentes (Gated DeltaProduct) mas 6 capas de atencion, ejecutado en bucle 1-4 veces por token |
| Parametros totales | 4 B (nominal segun el nombre del modelo; recuento de parametros no verificado) |
| Parametros activos | No disponible (no es MoE; el coste computacional varia segun el numero de bucles) |
| Longitud de contexto | Hasta 256 000 tokens (contextos validados por NVIDIA) |
| Tipos de cuantizacion | 6 bits (esta version), 8 bits, BF16 y GGUF en el ecosistema de conversiones de NetProjects |
| Idiomas soportados | No disponible |
| Licencia | OpenMDW 1.1 |
| Formato de pesos | Safetensors con libreria MLX; requiere codigo personalizado (`dory2.py`) |

## Arquitectura y entrenamiento

El modelo implementa un esquema de "looped model": un bloque de 24 capas compartidas se aplica de una a cuatro veces por token, lo que permite ajustar el esfuerzo computacional en tiempo de inferencia sin cambiar los pesos. Dentro del bloque se mezclan capas recurrentes Gated DeltaProduct, de tipo space-state, con seis capas de atencion. La configuracion de bucles se controla mediante la variable de entorno `DORY2_LOOPS`, el parametro `n_recurrent_loops` de `model_config` o el metodo `model.set_loops()` en Python. Existe ademas un modo de cache ahorro de memoria (`DORY2_KV_CACHE=last_loop`) que mantiene una cache de atencion por capa, de tamanio equivalente al de 1 bucle sea cual sea el numero de bucles.

No se dispone de datos en la informacion proporcionada sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. La model card tampoco detalla innovaciones de decodificacion como decodificacion especulativa. Si se indica que NVIDIA recomienda temperatura 1,0 y top_p 0,95, y que el modo de razonamiento ("thinking") esta activado por defecto y puede desactivarse mediante `enable_thinking: false` en la plantilla de chat.

La conversion a MLX fue validada frente a llama.cpp ejecutando el GGUF BF16 de NVIDIA: en float32 elige el mismo siguiente token en todas las posiciones comparadas a 1, 2 y 4 bucles, con una KL de aproximadamente 0,000001.

## Capacidades

- Generacion de texto con modo de razonamiento activado por defecto (las etiquetas think se exponen en el campo `reasoning` del servidor compatible con OpenAI).
- Razonamiento matemático, resolución de problemas competitivos (AIME, IMO-AnswerBench) y conocimiento científico (GPQA, SciCode).
- Generacion de codigo y resolucion de tareas de ingenieria de software (SWE-bench Verified, LiveCodeBench v6, Terminal-Bench).
- Llamadas a herramientas y funciones (tool calling), con las llamadas devueltas en el campo `tool_calls`.
- Uso en agentes y razonamiento de multiples pasos, con capacidad de ajustar el numero de bucles para tareas agenticas.
- Seguimiento de instrucciones (IFBench) y tareas de conocimiento laboral (GDPval).
- Manejo de contextos largos: tareas de lectura de contexto largo evaluadas en AA-LCR y ventanas de hasta 256 000 tokens.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Agentes de ingenieria de software en macOS: con 4 bucles y tool calling se obtiene un 65,5 % en SWE-bench Verified; el modelo puede integrarse en flujos que parchean repositorios, ejecutan tests y corrigen errores desde un portatil Apple Silicon con 8 GB de memoria.
- Asistente de terminal y automatizacion de operaciones: el rendimiento en Terminal-Bench 2.1 (30,8 a 3 bucles) lo hace adecuado para orquestar comandos de shell y diagnosticar fallos en entornos de desarrollo.
- Atención al cliente automatizada: con la ventana de hasta 256 000 tokens puede gestionar conversaciones multipaso con historiales extensos y documentacion de cliente cargada en el contexto.
- Analisis de codigo y documentos extensos: la ventana de 256K y el buen resultado en AA-LCR (73,0 a 4 bucles) permiten resumir, auditar o responder preguntas sobre repositorios y expedientes largos completos en una sola pasada.
- Tutoria y resolucion de problemas matematicos: el 94,6 en AIME25 a 4 bucles lo hace util para explicar paso a paso problemas de competicion, generando el razonamiento intermedio en el campo `reasoning`.
- Servidor local compatible con OpenAI: `mlx_lm.server` expone los campos `reasoning` y `tool_calls`, de modo que cualquier cliente compatible con la API de OpenAI puede conectarse a un servidor local en un Mac sin enviar datos a la nube.
- Aplicaciones de privacidad local: al ejecutarse integramente en Apple Silicon con un pico de 4,1 GB, permite desplegar generacion asistida en entornos sin conexion o con requisitos de confidencialidad.

## Benchmarks y rendimiento

Los datos siguientes son los publicados por NVIDIA para el modelo BF16 del que deriva esta conversion; la tabla muestra el efecto del numero de bucles.

| Benchmark | 1 bucle | 2 bucles | 3 bucles | 4 bucles |
|---|---|---|---|---|
| GDPval (conocimiento laboral, Elo) | 651 | 878 | 941 | 943 |
| τ³-Banking | 10.7 | 18.4 | 20.0 | 19.7 |
| Terminal-Bench 2.1 | 14.5 | 25.8 | 30.8 | 30.1 |
| HLE | 8.5 | 13.7 | 15.7 | 15.8 |
| GPQA | 65.7 | 72.5 | 74.6 | 75.6 |
| AIME25 | 74.8 | 91.4 | 93.2 | 94.6 |
| AIME26 | 72.8 | 89.6 | 91.4 | 93.4 |
| IMO-AnswerBench | 59.2 | 76.6 | 81.4 | 82.8 |
| SciCode | 20.3 | 32.4 | 35.2 | 35.2 |
| LiveCodeBench v6 | 57.8 | 72.8 | 76.0 | 77.4 |
| SWE-bench Verified | 47.1 | 61.5 | 64.1 | 65.5 |
| IFBench | 67.0 | 72.7 | 75.3 | 76.0 |
| AA-LCR | 57.0 | 69.2 | 72.2 | 73.0 |

Datos medidos sobre esta conversion MLX de 6 bits en un MacBook Pro M5 Max (128 GB) el 23 de diciembre de 2026:

| Metrica | Valor (a 2 bucles) |
|---|---|
| Mismo siguiente token que BF16 | 96,3 % |
| KL frente a BF16 | 0,0058 |
| Velocidad a 1 / 2 / 4 bucles | 128 / 88 / 54 tok/s |
| Memoria pico | 4,1 GB |

A 4 bucles, la fidelidad frente a BF16 permanece dentro de 0,2 puntos en coincidencia de siguiente token y 0,0002 en KL. Las velocidades corresponden a una unica peticion que genera 128 tokens.

## Requisitos de hardware

- VRAM/resident memory: la conversion de 6 bits ocupa 3,41 GB en disco y alcanza un pico de 4,1 GB de memoria; la de 8 bits ocupa 4,39 GB con pico de 5,1 GB; la BF16 de MLX ocupa 8,25 GB con pico de 8,9 GB.
- GPU recomendadas: Apple Silicon con 8 GB o mas de memoria unificada es suficiente para la version de 6 bits; la conversion GGUF de NetProjects tiene variantes entre 1,83 y 4,39 GB.
- Cabida en GPU de consumo: si, en Macs con Apple Silicon desde 8 GB de memoria unificada. La model card no menciona requisitos para GPU NVIDIA o AMD.
- Opciones de despliegue: `mlx-lm` (version 0.32.2 o superior) con `--trust-remote-code` obligatorio para cargar `dory2.py`; `mlx_lm.generate`, `mlx_lm.server` compatible con OpenAI y la libreria Python de mlx-lm. Para otros entornos existe la conversion GGUF de NetProjects para llama.cpp.
- Latencia y throughput: 128 tok/s con 1 bucle, 88 tok/s con 2 bucles y 54 tok/s con 4 bucles en un MacBook Pro M5 Max para generacion de 128 tokens; las cifras de BF16 son 64 / 46 / 29 tok/s.
- Estrategia de memoria de cache: `DORY2_KV_CACHE=last_loop` mantiene la cache de atencion al tamanio de 1 bucle independientemente del numero de bucles configurado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nemotron-Labs Dory 2.0 4B (esta build, 6 bits MLX) | 4 B, bucle 1-4 | 256 K | AIME25 94,6 y SWE-bench Verified 65,5 a 4 bucles | OpenMDW 1.1 | Hugging Face, MLX y GGUF |
| Nemotron-Labs Dory 2.0 4B BF16 de NVIDIA | 4 B | 256 K | Referencia de calidad para esta comparativa | OpenMDW 1.1 | Hugging Face |
| Nemotron-Labs Dory 2.0 4B, MLX 8 bits (NetProjects) | 4 B | 256 K | 98,3 % de mismo siguiente token que BF16, KL 0,0015 | OpenMDW 1.1 | Hugging Face |
| Nemotron-Labs Dory 2.0 4B, GGUF (NetProjects) | 4 B | 256 K | no disponible | OpenMDW 1.1 | Hugging Face |

No se dispone de datos en la informacion proporcionada sobre modelos de otros desarrolladores con los que compararlo directamente.

## Limitaciones y advertencias

- Riesgo de alucinacion: como todo modelo generativo, especialmente en razonamiento encadenado; el modo de pensamiento activado por defecto alarga las respuestas y aumenta el coste computacional.
- Sesgos conocidos: no disponible; la model card no incluye evaluaciones de sesgo ni de seguridad.
- Idiomas: no se indica la cobertura de idiomas; no hay garantia documentada de rendimiento multilingue.
- Licencia: OpenMDW 1.1 (enlazada en https://openmdw.ai/license/1-1/); es responsabilidad del usuario verificar las condiciones de uso comercial de esta licencia antes de desplegarlo en produccion. El campo de la model card indica `license: other`.
- Codigo personalizado: la carga requiere `trust_remote_code=True` para ejecutar `dory2.py`, un archivo de codigo no auditado por Hugging Face; conviene revisarlo antes de ejecutarlo en produccion.
- Conversion no oficial: es un trabajo de NetProjects, sin afiliacion con NVIDIA; las garantias de calidad dependen de la validacion publicada por el autor, no del fabricante.
- Precaucion con el recuento de parametros: la propia tarjeta advierte que el alcance del recuento de parametros no esta verificado; no deben inferirse de el el tamanio real de los pesos ni la VRAM.
- El numero de bucles cambia el comportamiento generativo: resultados obtenidos a un numero de bucles concreto no se trasladan automaticamente a otro; conviene fijar el valor de bucles en pruebas de regresion.
- Al cambiar los bucles entre peticiones con `model.set_loops()` es necesario reiniciar la cache del prompt para evitar resultados incorrectos.
- El rendimiento en tareas agenticas (TT³-Banking, Terminal-Bench) mejora mucho con los bucles, por lo que usar 1 bucle en produccion ante tareas de agente puede degradar la calidad notablemente.
- Datos de velocidad medidos en un unico equipo (MacBook Pro M5 Max, 128 GB); no hay mediciones en otros chips Apple Silicon en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/Nemotron-Labs-Dory2.0-4B-MLX-6bit
- Modelo base (NVIDIA): https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16
- Conversion MLX de 8 bits: https://huggingface.co/netprojects/Nemotron-Labs-Dory2.0-4B-MLX-8bit
- Conversion MLX en BF16: https://huggingface.co/netprojects/Nemotron-Labs-Dory2.0-4B-MLX-bf16
- Conversion GGUF para llama.cpp: https://huggingface.co/netprojects/Nemotron-Labs-Dory2.0-4B-GGUF
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- NetProjects: https://netprojects.com
