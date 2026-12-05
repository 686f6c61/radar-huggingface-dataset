# spheron/Inkling-2-Mini-opencode-adapted

## Resumen

Inkling-2-Mini-opencode-adapted es un adaptador LoRA entrenado con aprendizaje por refuerzo (GRPO asincrono mediante TRL) sobre el modelo base thinkingmachines/Inkling-2-Mini. Lo desarrolla Spheron y su objetivo es convertir el modelo base en el motor de un agente de programacion concreto: OpenCode (version 2.2.7 del CLI), operando en tareas de ingenieria de software y de terminal. El adaptador se ha disenado para funcionar con `reasoning_effort="none"`, es decir, sin modo de razonamiento extendido, y aun asi igualar o superar el rendimiento del modelo base cuando este opera con `reasoning_effort="high"`.

La propuesta central es la eficiencia: segun la model card, el adaptador alcanza un 43,8 % en las 89 tareas de Terminal-Bench 2.1 frente al 42,7 % del base en modo alto, pero generando entre 3,7 y 4,4 veces menos tokens (mediana de 5,3k frente a 23,5k), un 34 % menos de llamadas a herramientas y un 32,5 % menos de tiempo de reloj en las tareas resueltas por ambos. Ademas, es compatible sin reentrenamiento con la decodificacion especulativa DSpark, que aporta una aceleracion de 2,12 veces en un unico H200.

El adaptador tiene 13.369.344 parametros (pesos LoRA, no el modelo completo), se distribuye bajo licencia Apache 2.0 y esta pensado para servirse con vLLM o llama.cpp (incluye GGUF) junto al agente OpenCode. No es un modelo autonomo: requiere cargar el base thinkingmachines/Inkling-2-Mini y aplicar el adaptador encima.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer multimodal image-text-to-text; entrenado con GRPO asincrono en TRL |
| Parametros totales | 13.369.344 (adaptador LoRA; el modelo base no se especifica en la informacion disponible) |
| Parametros activos | no disponible |
| Longitud de contexto | 131.072 tokens (configuracion de evaluacion indicada en la model card) |
| Tipos de cuantizacion | GGUF (formato publicado en el repo); niveles concretos no disponibles |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT) y GGUF |

## Arquitectura y entrenamiento

El adaptador se construye sobre thinkingmachines/Inkling-2-Mini, un modelo multimodal image-text-to-text (incluye torre de vision, aunque en las evaluaciones publicadas no se sirve y se opera solo con texto). Sobre el base se aplica un LoRA entrenado con aprendizaje por refuerzo: GRPO asincrono implementado con TRL, orientado a tareas de agente (uso de herramientas, terminal y edicion de codigo). Los datasets de entrenamiento citados son harness-hub/scale800-harbor y harness-hub/termgrade-train-harbor, ambos centrados en entornos tipo Harbor/OpenEnv.

El entrenamiento se realizo dentro del harness de OpenCode 2 (CLI 2.2.7, `opencode run --standalone --auto`), con un presupuesto de 100 pasos de agente por tarea, contexto de 131.072 tokens, timeout de 1.800 s por tarea (1.200 s en SWE-rebench) y muestreo a temperatura 0,8 para `effort=none` (coincidiendo con el entrenamiento) y 1,0 para `effort=high`. El checkpoint publicado es el paso 70. La innovacion principal es que el adaptador concentra la capacidad de resolucion del modo de razonamiento alto en el modo sin razonamiento, reduciendo drasticamente los tokens generados y las llamadas a herramientas, y manteniendo compatibilidad directa con el modelo de borrador de DSpark para decodificacion especulativa sin reentrenar el draft.

## Capacidades

- Generacion de texto y resolucion de tareas de ingenieria de software dentro de un bucle de agente (lectura de repositorio, edicion de ficheros, ejecucion de comandos).
- Operacion en terminal: ejecucion de comandos, interpretacion de salida y recuperacion ante errores, con presupuesto de pasos y timeout.
- Uso intensivo de tool calling / function calling: la model card reporta una media de 19,2 llamadas por tarea resuelta (frente a 29,1 del base en modo alto).
- Razonamiento multi-paso orientado a agentes: planificacion y ejecucion de secuencias de acciones dentro de OpenCode.
- Modo de bajo esfuerzo (`reasoning_effort="none"`): el adaptador esta entrenado especificamente para este regimen, sin cadena de razonamiento extendida.
- Capacidad multimodal image-text-to-text heredada del base (torre de vision), aunque no se sirve en las evaluaciones publicadas.
- Compatibilidad con decodificacion especulativa DSpark (modelo borrador intuit/Inkling-2-Mini-dspark) sin reentrenamiento.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Agente de programacion autonomo en CI/CD: integrado como motor de OpenCode, el adaptador puede recibir una tarea de issue o un test fallido y ejecutar el ciclo completo (leer codigo, editar, ejecutar tests, iterar) con un presupuesto acotado de pasos y tiempo, lo que encaja en pipelines automatizados donde el coste por token importa.
- Reparacion de bugs en repositorios reales: los resultados en SWE-rebench-V2.1 (73,3 % en contenedores validos sobre 50 repos no vistos) indican que puede abordar correcciones de bugs en codigo desconocido, util para triaje automatizado de incidencias.
- Automatizacion de tareas de terminal y administracion de sistemas: el modelo esta entrenado en entornos tipo Harbor/OpenEnv y puede ejecutar comandos, interpretar salidas y corregir errores, adecuado para scripts de operaciones o entornos de sandbox.
- Asistente de codigo de baja latencia en IDE o CLI: al operar con `effort=none` y generar 3,7-4,4 veces menos tokens, reduce el coste y la latencia en sesiones interactivas donde no se necesita razonamiento extendido.
- Servicio de agente a gran escala con vLLM: la compatibilidad con DSpark permite alcanzar 214,3 tok/s en concurrencia 1 y 1.498,7 tok/s en concurrencia 16 en un H200, lo que lo hace viable para servir muchos agentes concurrentes.
- Evaluacion y benchmarking de agentes: sirve como referencia reproducible para comparar harnesses (OpenCode, Terminus, Claude Code) y para estudiar el efecto de reducir el esfuerzo de razonamiento en tareas de SWE.
- Despliegue en local con llama.cpp: la publicacion de pesos GGUF permite ejecutar el adaptador en entornos sin GPU de datacenter para pruebas o desarrollo offline.

## Benchmarks y rendimiento

Resultados publicados en la model card bajo el harness OpenCode 2.2.7 (una tentativa por tarea, contexto 131.072, 100 pasos, 1.800 s de timeout; 1.200 s en SWE-rebench; solo texto):

| Benchmark | Base (`effort=none`) | Base (`effort=high`) | Adaptador (`effort=none`, paso 70) |
|---|---:|---:|---:|
| Terminal-Bench 2.1 (89 tareas) | 38,2 % (34/89) | 42,7 % (38/89) | 43,8 % (39/89) |
| Terminal-Bench 2.1 (49 tareas no usadas para seleccion) | 38,8 % (19/49) | no disponible | 42,9 % (21/49) |
| SWE-rebench-V2.1 (45 contenedores validos / 50 repos) | 77,8 % (35/45) | no disponible | 73,3 % (33/45) |

| Metrica de eficiencia | Base (`effort=high`) | Adaptador (`effort=none`) |
|---|---:|---:|
| Tokens medianos (89 tareas) | 23,5k | 5,3k (4,4x menos) |
| Tokens medianos (31 tareas resueltas por ambos) | 18,0k | 4,8k (3,7x menos; -47,5 % de media) |
| Llamadas a herramientas por tarea | 29,1 | 19,2 (-34,1 %) |
| Tiempo de reloj en tareas compartidas | 400 s | 270 s (-32,5 %) |
| Timeouts de 1.800 s | 21 | 13 (-38,1 %) |

Resultados de decodificacion especulativa DSpark (1x H200, TP=1, k=7): longitud de aceptacion de 2,36-2,45 frente a 2,48-2,54 del base (retencion del 93,7-96,5 %), 214,3 tok/s en concurrencia 1 (2,12x frente al base sin especulacion) y 1.498,7 tok/s en concurrencia 16. Las diferencias de precision no alcanzan significacion estadistica segun los tests de signo reportados (p = 0,332 en Terminal-Bench frente a base `effort=none`; p = 0,688 en SWE-rebench).

## Requisitos de hardware

- VRAM estimada: no disponible para el adaptador en si (13,4 M de parametros); la VRAM real la determina el modelo base thinkingmachines/Inkling-2-Mini, cuyo tamano no se detalla en la informacion proporcionada.
- GPU recomendadas: los datos de rendimiento publicados se obtuvieron en un H200 (DSpark, TP=1). Para el base se recomienda consultar su model card; no hay datos de despliegue en otras GPU.
- GPU de consumo: no disponible. La existencia de pesos GGUF sugiere viabilidad en llama.cpp, pero no se publican requisitos de VRAM para ese camino.
- Opciones de despliegue: vLLM (soporte indicado en la model card), llama.cpp (GGUF), OpenCode CLI 2.2.7 como harness, y DSpark para decodificacion especulativa.
- Latencia y throughput: 214,3 tok/s en concurrencia 1 y 1.498,7 tok/s en concurrencia 16 con DSpark en un H200; sin DSpark, el base sin especulacion sirve de referencia (2,12x menor).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Terminal-Bench 2.1 | Licencia | Notas |
|---|---|---:|---:|---|---|
| Inkling-2-Mini-opencode-adapted (este) | 13,4 M (LoRA) | 131.072 | 43,8 % (`effort=none`) | Apache 2.0 | Adaptador para OpenCode; requiere el base |
| thinkingmachines/Inkling-2-Mini (base, `effort=high`) | no disponible | 131.072 | 42,7 % | Apache 2.0 | Modelo completo multimodal; mas tokens y latencia |
| thinkingmachines/Inkling-2-Mini (base, `effort=none`) | no disponible | 131.072 | 38,2 % | Apache 2.0 | Referencia de bajo esfuerzo sin adaptar |

No se dispone de datos de otros adaptadores o modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere el base thinkingmachines/Inkling-2-Mini; el repositorio solo contiene el adaptador LoRA (0,2 GB).
- Las cifras de benchmark dependen fuertemente del harness (OpenCode 2.2.7), del presupuesto de pasos y timeouts, y del modo solo texto; no son comparables con evaluaciones en Terminus, Claude Code, Codex u otros harnesses.
- En SWE-rebench-V2.1 el adaptador queda ligeramente por debajo del base (73,3 % frente a 77,8 %), aunque la diferencia no es estadisticamente significativa (p = 0,688); el beneficio principal es de eficiencia, no de precision bruta.
- Las mejoras en Terminal-Bench no alcanzan significacion estadistica segun los tests reportados (p = 0,332 frente a base `effort=none`); deben interpretarse con cautela.
- La torre de vision no se sirve en las evaluaciones publicadas; el rendimiento multimodal no esta caracterizado.
- Idiomas soportados no disponibles; el entrenamiento se centra en tareas de codigo y terminal en ingles, por lo que el rendimiento en castellano no esta validado.
- Riesgo de alucinacion y sesgos del base: no se documentan evaluaciones de sesgo ni de seguridad en la informacion disponible.
- Uso comercial permitido por Apache 2.0, pero conviene verificar las condiciones del modelo base y de los datasets de entrenamiento antes de desplegar en produccion.
- El checkpoint publicado es el paso 70; no se documenta estabilidad frente a otros checkpoints ni comportamiento fuera de la distribucion de entrenamiento.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/spheron/Inkling-2-Mini-opencode-adapted
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Modelo borrador DSpark: https://huggingface.co/intuit/Inkling-2-Mini-dspark
- OpenCode: https://opencode.ai
- Estudio de Spheron Research: https://www.spheron.network/research/inkling-2-mini-opencode-adapter/
- Dataset Terminal-Bench 2.1: https://huggingface.co/datasets/harborframework/terminal-bench-2.1
