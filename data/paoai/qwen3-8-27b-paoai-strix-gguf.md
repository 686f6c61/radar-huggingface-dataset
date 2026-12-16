# PaoAI/Qwen3.8-27B-PaoAI-STRIX-GGUF

## Resumen

Qwen3.8-27B-PaoAI-STRIX-GGUF es una cuantizacion comunitaria en formato GGUF del modelo denso Qwen3.8-27B (Qwen/Qwen3.8-27B), publicada por PaoAI y optimizada especificamente para equipos AMD Strix Halo (Ryzen AI Max+ 395, arquitectura gfx1151). El paquete se distribuye como un unico archivo de 24,64 GB (22,95 GiB) pensado para ejecutarse con el motor paoai-engine (contenedor Podman) y llama.cpp, con aceleracion de prompt y decodificacion especulativa sin perdida incluidas de serie.

El modelo base es un transformer denso de 27B parametros con 44.433.459.200 pesos totales segun los metadatos del Hub, cuantizado a 4 bits mediante imatrix. La propuesta de valor es clara: conservar la calidad del modelo original en 16 bits con una deriva minima (Mean KLD 0,0825; perplejidad +0,60% en wikitext-2) mientras se reduce el peso en disco de 52,1 GiB a 22,95 GiB, permitiendo contextos de hasta 128K en memoria unificada de 64 o 128 GB.

Es relevante ahora porque demuestra que un modelo de 27B puede ejecutarse en un PC con GPU integrada de gran memoria unificada (Strix Halo) con velocidades de lectura de prompt superiores a 500 t/s incluso a 128K de contexto, lo que abre la puerta a flujos de trabajo de programacion asistida y agentes locales sin depender de GPUs dedicadas de gama alta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen3.8-27B) |
| Parametros totales | 44.433.459.200 (27B nominales) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Hasta 128K verificado (prueba needle a 128.019 tokens); configuraciones medidas con PAOAI_CTX=73728 y 139264 |
| Tipos de cuantizacion | Q4 (4 bits, imatrix) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion de Qwen3.8-27B, un transformer denso de 27B parametros. La cuantizacion se realizo a 4 bits con imatrix, produciendo un archivo unico de 24,64 GB que conserva la fidelidad del modelo original en 16 bits: Mean KLD de 0,0825 (± 0,0018) frente a F16 en 32 fragmentos, perplejidad de 6,445 frente a 6,407 del original (+0,60%) en wikitext-2, y un 89,0% de coincidencia en la eleccion greedy del siguiente token. No se dispone de informacion sobre el dataset de entrenamiento del modelo base, el numero de tokens utilizados ni si hubo fases de RLHF o DPO.

La innovacion tecnica destacable esta en el runtime: el motor paoai-engine (licencia MIT) incorpora aceleracion de prompt y decodificacion especulativa sin perdida, con una deriva maxima de 0,000000 en las probabilidades de muestreo verificada sobre 1.461 tokens. Ademas, el despliegue aprovecha conjuntamente la GPU y la NPU del SoC Strix Halo mediante ajustes de kernel especificos (iommu=pt, amdgpu.gttsize=126976, ttm.pages_limit=32505856 y limites de memlock). El modelo tambien es compatible con llama.cpp y con el formato GGUF estandar.

## Capacidades

- Generacion de texto conversacional en ingles, con soporte de modo Thinking (razonamiento extendido) activable o desactivable.
- Razonamiento multi-paso y tareas de codigo, con aceleracion automatica para codigo y ediciones estructuradas en el motor paoai-engine.
- Contexto largo verificado: pruebas needle exactas superadas a 64K (63.841 tokens) y 128K (128.019 tokens).
- Decodificacion especulativa integrada en el motor, con verificacion de que no altera las probabilidades de muestreo.
- Compatibilidad con endpoints (tag endpoints_compatible) para integracion en servidores de inferencia.
- Capacidades multilingues limitadas al ingles segun los metadatos del modelo.

## Casos de uso

- Programacion asistida local: el modelo mantiene velocidades de escritura de 23,5 a 38,4 t/s en tareas de codigo entre 4K y 128K de contexto, lo que permite integrarlo en editores y asistentes de codigo que necesitan leer repositorios completos sin salir del equipo.
- Edicion y reescritura de codigo en bloque: las tareas de edicion alcanzan 39,5 a 69,0 t/s segun profundidad de contexto, adecuadas para refactorizaciones guiadas y generacion de parches sobre archivos extensos.
- Analisis de documentos largos: con contexto verificado de 128K tokens y lectura de prompt de 524 t/s a esa profundidad, es viable resumir o consultar manuales tecnicos, contratos o bases de codigo extensas en una sola pasada.
- Agentes locales con razonamiento: el modo Thinking permite cadenas de razonamiento multi-paso para tareas de planificacion y uso de herramientas, con 27,4 t/s medidos en modo Thinking-ON.
- Despliegue en estaciones de trabajo sin GPU dedicada: al caber en 32 GB de memoria unificada (y con margen en 64 o 128 GB), permite ejecutar un modelo de 27B en un PC con Ryzen AI Max+ 395 sin tarjeta grafica independiente.
- Servicio de inferencia autoalojado: la compatibilidad con endpoints y llama.cpp facilita exponer el modelo como API interna para equipos de desarrollo que requieren confidencialidad de datos.
- Prototipado de aplicaciones conversacionales en ingles: el formato GGUF y el contenedor listo para usar reducen el tiempo de puesta en marcha a minutos (podman pull mas un archivo de modelo).

## Benchmarks y rendimiento

Calidad frente al modelo original en 16 bits:

| Metrica | Original F16 | PaoAI STRIX Q4 | Diferencia |
|---|---:|---:|---|
| Mean KLD (32 fragmentos vs F16) | 0 | 0,0825 (± 0,0018) | Deriva muy pequena |
| Perplejidad (wikitext-2, 32 fragmentos) | 6,407 | 6,445 | +0,60% |
| Coincidencia top-1 greedy | 100% | 89,0% | -11,0 puntos |
| Deriva del muestreador especulativo | No aplica | 0,000000 max (1.461 tokens) | Sin alteracion |
| Tamano en disco | 52,1 GiB | 22,95 GiB (24,64 GB) | -56% |

Rendimiento medido en un Strix Halo de 128 GB (iommu=pt, temp=1.0, Thinking-OFF, NPU + GPU):

| Profundidad de contexto | Lectura pp (t/s) | Escritura prosa (t/s) | Escritura codigo (t/s) | Escritura ediciones (t/s) |
|---|---:|---:|---:|---:|
| 4K | 1.003 | 23,1 | 36,2 | 69,0 |
| 8K | 993 | 23,3 | 38,4 | 53,5 |
| 32K | 854 | 21,3 | 29,2 | 57,6 |
| 64K | 683 | 17,3 | 28,1 | 51,8 |
| 128K | 524 | 16,5 | 23,5 | 39,5 |

Pruebas adicionales: needle exacto a 64K (63.841 tokens, temp=0) superado con 685,5 t/s de lectura y 28,2 t/s de escritura; needle exacto a 128K (128.019 tokens, temp=0) superado con 512,0 t/s de lectura y 32,6 t/s de escritura; modo Thinking-ON a temp=1.0 con 27,4 t/s y finalizacion limpia.

## Requisitos de hardware

- Memoria unificada: 32 GB minimo para contextos cotidianos; 64 GB o 128 GB recomendados para contextos de 32K a 256K.
- Hardware objetivo: AMD Strix Halo (Ryzen AI Max+ 395, gfx1151). No hay build para Windows; el flujo probado apunta a Fedora 44 y Ubuntu 24.04 o superior en Linux.
- Espacio en disco: aproximadamente 27 GB (24,64 GB de modelo mas 1,5 GB de imagen de contenedor).
- Ajustes de kernel necesarios: iommu=pt, amdgpu.gttsize=126976, ttm.pages_limit=32505856 y limites de memlock unlimited para desbloquear la aceleracion NPU.
- Despliegue: contenedor paoai-engine 1.1.0 (tambien soportado por 2.3.0) via Podman, con llama.cpp como libreria compatible. No se documentan opciones para vLLM, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: lectura de prompt de 524 a 1.003 t/s segun contexto; escritura de 16,5 a 69,0 t/s segun tarea y profundidad de contexto (cifras medidas en el hardware objetivo descrito).
- No se dispone de datos de VRAM para GPUs dedicadas (A100, H100, RTX 4090) en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-PaoAI-STRIX-GGUF | 27B (44.433.459.200 pesos) | Hasta 128K verificado | GGUF Q4 imatrix | Apache 2.0 | Hugging Face (528 descargas) |
| Qwen/Qwen3.8-27B (original F16) | 27B | No disponible | No disponible | Apache 2.0 (segun modelo base) | Hugging Face |
| Flash-Next Q4-1.0 (mencionado en la model card) | No disponible | No disponible | GGUF | No disponible | Referenciado en la model card |

La comparativa con el modelo original muestra la reduccion de tamano (52,1 GiB a 22,95 GiB) con una perdida de calidad minima (+0,60% de perplejidad). Flash-Next aparece como referencia de compatibilidad del motor con velocidades de 1.611 t/s de lectura y 55,5 t/s de escritura en 8K para codigo, pero no se dispone de sus especificaciones completas. No hay datos de benchmarks comparativos con otros modelos de la misma categoria en la informacion disponible.

## Limitaciones y advertencias

- Idioma: el modelo solo declara soporte de ingles (en); el rendimiento en castellano no esta verificado.
- La cuantizacion a 4 bits introduce una deriva medible: 11 puntos porcentuales menos de coincidencia top-1 greedy frente a F16, aunque la perplejidad apenas cambia.
- Riesgo de alucinacion: no se documentan evaluaciones especificas de veracidad; como cualquier modelo generativo, puede producir contenido incorrecto, especialmente en modo Thinking con temperatura alta.
- Licencia Apache 2.0: permite uso comercial, pero es un cuantizacion comunitaria no afiliada al equipo de Qwen; el soporte y las garantias dependen del autor.
- Restricciones de plataforma: el flujo documentado depende de Linux (Fedora 44, Ubuntu 24.04+) y de ajustes de kernel especificos de Strix Halo; no hay build para Windows.
- El rendimiento medido corresponde a un unico equipo Strix Halo de 128 GB; en configuraciones de 32 GB los contextos largos pueden no caber.
- El motor paoai-engine es un contenedor de terceros (MIT); conviene auditar su procedencia antes de usarlo en produccion.
- Los datos de benchmarks se limitan a perplejidad, KLD y pruebas needle; no hay resultados publicados de MMLU, HumanEval, GSM8K ni similares en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/PaoAI/Qwen3.8-27B-PaoAI-STRIX-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Motor paoai-engine (MIT): https://github.com/guevae2/paoai-engine/tree/engine-27b
- Imagen de contenedor: ghcr.io/guevae2/paoai-engine:1.1.0
