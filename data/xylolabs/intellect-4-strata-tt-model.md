# Xylolabs/INTELLECT-4-Strata-tt-model

## Resumen

INTELLECT-4-Strata-tt-model es un paquete de despliegue y cuantizacion publicado por Xylolabs para ejecutar el modelo PrimeIntellect/INTELLECT-4 sobre hardware Tenstorrent Blackhole P300x2. No se trata de un modelo entrenado desde cero, sino de una adaptacion (relacion `quantized` respecto al modelo base) empaquetada para la pila `tt-model` de Tenstorrent, con la que se ejecuta un MoE de 284B parametros y 43 capas sobre cuatro chips en configuracion TP4+EP4.

El problema que resuelve es de infraestructura: llevar un modelo de 284B parametros a aceleradores Blackhole con un formato de pesos empaquetado de 117 GB en disco que ocupa 27,3 GiB por chip, evitando descargar y reempaquetar los pesos originales (296 GB) en cada arranque. Segun la model card, el rendimiento medido es de 10,2 tok/s en decodificacion y 271,6 tok/s en prefill, con un consumo de 15,4 J/tok y 157,6 W en el perfil p300x2.

Su relevancia es acotada pero especifica: es una de las pocas rutas documentadas para servir un MoE de clase 284B en hardware no-GPU (Tenstorrent), orientada a un unico usuario y contexto de 4096 tokens. Los tags mencionan DeepSeek-V4 como referencia del linaje arquitectonico, aunque no se aportan detalles tecnicos de la arquitectura del modelo base en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (red de mezcla de expertos), 43 capas; linaje referenciado como DeepSeek-V4 en los tags |
| Parametros totales | 284B (heredados de PrimeIntellect/INTELLECT-4) |
| Parametros activos | no disponible |
| Longitud de contexto | 4096 tokens (limite de despliegue documentado) |
| Tipos de cuantizacion | Empaquetado propio tipo Strata a partir de los pesos originales (117 GB de store); no se detallan esquemas de bits en la informacion disponible |
| Idiomas soportados | no disponible (la model card indica texto en ingles como unica configuracion probada; no se declara lista de idiomas) |
| Licencia | MIT (pesos de PrimeIntellect/INTELLECT-4); scripts y configuracion del bundle: Apache-2.0 |
| Formato de pesos | Empaquetado propio para `tt-model` (store de 117 GB); los pesos originales se descargan en formato de Hugging Face |

## Arquitectura y entrenamiento

El modelo base, PrimeIntellect/INTELLECT-4, es un transformer MoE de 284B parametros y 43 capas segun la model card de esta adaptacion. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplico RLHF, DPO u otro esquema de alineamiento; tampoco se detalla el numero de expertos ni las dimensiones del modulo MoE.

Lo especifico de esta publicacion es la capa de despliegue: Xylolabs empaqueta los pesos originales en una representacion optimizada para Tenstorrent Blackhole (`tt-strata`, version `v0.1.5`), con paralelismo de tensor y de expertos (TP4+EP4) sobre cuatro chips en anillo 1x4. El arranque descarga los pesos originales (296 GB) y los transforma en un store de 117 GB; con el store ya construido, el primer arranque tarda 4 minutos en compilar los kernels y los posteriores menos de 2. La decodificacion usa reproduccion de un paso grabado ("decoding replays a recorded step"), lo que explica el throughput de 10,22 tok/s. Se soporta el parametro `reasoning_effort` (valores `low`, `high`, `max`, con `max` por defecto) para acotar el presupuesto de razonamiento, y la version del 2026-12-27 anade formato de prompt propio del modelo, llamadas a herramientas y decodificacion con paso grabado.

## Capacidades

- Generacion de texto en modo conversacional y autocompletado, con formato de prompt propio del modelo.
- Razonamiento con presupuesto configurable mediante `reasoning_effort` (`low`, `high`, `max`).
- Llamadas a herramientas (tool calls) anadidas en el changelog del 2026-12-27.
- Capacidad de razonamiento de tipo cadena de pensamiento derivada del modelo base, sin que la model card detalle el formato concreto.
- Servicio via `tt-model serve` en el puerto indicado, con verificacion rapida mediante `tt-model check`.
- Modo texto unicamente: no se declara vision, audio ni multimodalidad.
- Multilingue: no disponible; la unica prueba documentada usa prosa en ingles.
- Unica peticion concurrente (`max_num_seqs: 1`) y ventana de 4096 tokens.

## Casos de uso

- Evaluacion de hardware Tenstorrent en laboratorio: desplegar un MoE de 284B en cuatro chips Blackhole para medir throughput, consumo (157,6 W, 15,4 J/tok) y latencia antes de comprometer despliegues mayores; es el escenario principal del bundle.
- Investigacion sobre MoE en aceleradores no-GPU: comparar el comportamiento de TP4+EP4 en Blackhole con el de configuraciones equivalentes en GPU sin tener que reimplementar el packing de pesos.
- Asistente de desarrollo en local para un usuario individual: con `max_num_seqs: 1` y tool calling, puede usarse como asistente de codigo in situ integrado en el flujo de un desarrollador que ya dispone de un QuietBox 2.
- Punto de referencia para tuning de decodificacion: la decodificacion con paso grabado es reproducible y permite comparar variantes de kernels o de presupuesto de razonamiento sobre el mismo modelo.
- Demostraciones y articulos tecnicos: la combinacion de un modelo de 284B con 4096 tokens de contexto y una unica secuencia encaja en demostraciones en vivo de una sola pregunta por turno.
- Generacion de texto por lotes corta: tareas de autocompletado o resumen de prompts de menos de 512 tokens, donde el prefill a 271,6 tok/s y el TTFT de 1,88 s son aceptables.
- Validacion de la pila `tt-model` (`pull`, `serve`, `check`, `stop`): usar esta publicacion como test de integracion de la version `tt-strata v0.1.5` en CI de soporte de hardware.

## Benchmarks y rendimiento

La model card publica datos de perfil de inferencia, no benchmarks academicos:

| Perfil | ISL | OSL | Usuarios | TTFT | pp | tg | W | J/tok | Notas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| p300x2 | 512 | 128 | 1 | 1,88 s | 271,6 tok/s | 10,22 tok/s | 157,6 W | 15,42 | 4 chips TP4+EP4, trazado, 27,30 GiB/chip |

Condiciones declaradas: TT-QuietBox 2 (180 W/chip), batch 1, CPU host Ryzen 9 9950X con boost desactivado (4,3 GHz), prompt en prosa inglesa y decodificacion con reproduccion de paso grabado. No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K ni similares) en la informacion disponible.

## Requisitos de hardware

- Hardware obligatorio: Tenstorrent Blackhole `P300x2`, configurado como 2x p300c en anillo 1x4 con 128 GB de GDDR6 en total.
- Memoria: 27,30 GiB por chip en ejecucion, cuatro chips.
- Espacio en disco: store empaquetado de 117 GB; descarga inicial de 296 GB de pesos originales si no existe store previo.
- Sistema: Linux x86_64 con TT-KMD >= 2.11 y la herramienta `tt-model` del repositorio tenstorrent/tt-model-manager.
- No cabe en GPU de consumo: no hay rutas de despliegue para RTX 4090, llama.cpp, Ollama ni vLLM sobre GPU en la informacion proporcionada; los tags mencionan `vllm`, pero el procedimiento documentado es `tt-model`.
- Tiempos de arranque: 4 minutos la primera vez tras construir el store (compilacion de kernels) y menos de 2 minutos en arranques posteriores.
- Rendimiento esperado: TTFT de 1,88 s para 512 tokens de entrada, 271,6 tok/s de prefill, 10,22 tok/s de generacion y 157,6 W de consumo bajo el perfil documentado.

## Comparativa con modelos similares

| Criterio | INTELLECT-4-Strata-tt-model | PrimeIntellect/INTELLECT-4 | Otros MoE de ~280B (p. ej. familia DeepSeek) |
|---|---|---|---|
| Parametros totales | 284B (base) | 284B | no disponible |
| Contexto | 4096 tokens (limite de despliegue) | no disponible | no disponible |
| Hardware objetivo | 4 chips Blackhole P300x2 | GPU (no detallado aqui) | GPU (no detallado aqui) |
| Rendimiento | 10,22 tok/s generacion, 271,6 tok/s prefill, 15,42 J/tok | no disponible | no disponible |
| Licencia | MIT (pesos) + Apache-2.0 (bundle) | MIT | no disponible |
| Formato | Store empaquetado `tt-model` | Pesos Hugging Face | no disponible |

La comparativa con modelos de la misma categoria fuera de esta publicacion no puede completarse con la informacion disponible; el unico punto de comparacion directo es el modelo base, del que aqui solo consta tamano, numero de capas y licencia.

## Limitaciones y advertencias

- Contexto efectivo limitado a 4096 tokens; no es apta para tareas que requieran ventanas largas como analisis de repositorios completos o documentacion extensa.
- Una sola secuencia concurrente (`max_num_seqs: 1`): no soporta servicio multiusuario ni batching.
- Solo texto; sin vision, audio ni otras modalidades.
- Depende de hardware propietario Tenstorrent Blackhole P300x2 y de TT-KMD >= 2.11; no hay ruta documentada para GPU estandar en esta publicacion.
- La decodificacion usa reproduccion de un paso grabado, lo que puede limitar la diversidad de salidas y la generalidad frente a longitud de prompt o plantilla de chat.
- Requiere 296 GB de descarga inicial y 117 GB de store en disco; el coste de almacenamiento es alto.
- Sobre el modelo base no se declaran datos de sesgo, alineamiento, idiomas ni evaluaciones de seguridad; el riesgo de alucinacion no esta caracterizado en la informacion disponible.
- La licencia MIT del modelo base y Apache-2.0 del bundle permiten uso comercial, pero el bundle es un proyecto comunitario independiente y no esta afiliado ni respaldado por Tenstorrent Inc.; las marcas mencionadas pertenecen a sus propietarios.
- El changelog indica que el bundle del 2026-12-27 cambia el formato de prompt, el cierre de respuestas y las llamadas a herramientas; conviene fijar version si se integra en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/INTELLECT-4-Strata-tt-model
- Modelo base: https://huggingface.co/PrimeIntellect/INTELLECT-4
- Repositorio de `tt-model` (Tenstorrent): https://github.com/tenstorrent/tt-model-manager
- Repositorio de tensix-bfp-gptq (Xylolabs): https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md del bundle: https://huggingface.co/Xylolabs/INTELLECT-4-Strata-tt-model/blob/main/BENCHMARKS.md
