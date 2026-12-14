# SummerML/Minidora-Swarm-1000

## Resumen

Minidora Swarm 1000 es un prototipo de investigacion desarrollado por SummerML que implementa un sistema de seleccion y verificacion de roles especialistas sobre CPU local. El repositorio contiene un registro de 1.000 definiciones de rol distribuidas en 24 dominios, de las cuales un despachador selecciona hasta siete por peticion (cuatro por defecto) segun la relevancia con la consulta.

Es importante subrayar que este lanzamiento **no incluye pesos de un modelo neuronal**: se distribuye codigo fuente, definiciones de roles y mediciones de rendimiento. Los backends exactos cubren un subconjunto de matematicas, logica proposicional, estadistica y sintesis de programas tipados; el resto de dominios solo estan disponibles para enrutamiento y consultas a un glosario reducido, no para generacion especialista completa.

Su relevancia actual reside en que propone una alternativa simbolica y verificable frente a los agentes basados en LLM para tareas acotadas de razonamiento exacto, con latencias de enrutamiento del orden de 0,1 ms en CPU, lo que permite ejecutar el sistema en entornos sin GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sistema simbolico de enrutamiento y despacho de roles (no es una red neuronal) |
| Parametros totales | No aplica (sin pesos neuronales) |
| Parametros activos | No aplica |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No aplica |
| Idiomas soportados | No disponibles (la model card incluye ejemplos en japones) |
| Licencia | No disponible |
| Formato de pesos | No aplica; se distribuye un archivo ZIP con codigo fuente (`Minidora-Swarm-1000.zip`) |

## Arquitectura y entrenamiento

Minidora Swarm 1000 no es un transformer ni un modelo MoE: es un prototipo de investigacion que combina un registro de 1.000 roles especialistas en 24 dominios con un despachador que selecciona hasta siete roles por consulta (cuatro por defecto). El sistema se ejecuta en CPU local y no requiere GPU.

Los backends exactos implementan calculo simbolico verificable para matematicas seleccionadas (por ejemplo, maximo comun divisor, factorizacion prima), logica proposicional, estadistica y sintesis de programas tipados con ramificacion condicional. Los programas sintetizados se ejecutan unicamente a traves de primitivas acotadas y autorizadas; no se ejecuta codigo generado arbitrario. Los dominios restantes solo participan en el enrutamiento y en consultas a un glosario pequeno. No se dispone de informacion sobre datos de entrenamiento, numero de tokens ni procesos de RLHF o DPO, ya que no existe un modelo neuronal subyacente.

## Capacidades

- Enrutamiento de consultas hacia roles especialistas dentro de 24 dominios, con seleccion de hasta siete roles por peticion.
- Calculo exacto y verificable en matematicas seleccionadas (por ejemplo, GCD y factorizacion prima).
- Razonamiento en logica proposicional con verificacion simbolica.
- Calculo estadistico exacto en dominios acotados.
- Sintesis de programas tipados con ramificacion condicional, ejecutados sobre primitivas acotadas y autorizadas.
- Consultas a glosario reducido en dominios no cubiertos por backends exactos.
- Ejecucion completamente en CPU, sin dependencias de GPU.
- No dispone de generacion de texto libre, tool calling generico, vision, audio ni modo de razonamiento tipo LLM.

## Casos de uso

- **Verificacion exacta de operaciones aritmeticas en pipelines de datos**: el backend de matematicas puede calcular GCD, factorizacion prima y operaciones relacionadas de forma determinista, lo que resulta adecuado cuando se requiere un resultado auditable sin riesgo de alucinacion numerica.
- **Comprobacion de formulas de logica proposicional**: el sistema puede validar satisfacibilidad o consecuencia logica en dominios acotados, util como paso de verificacion en herramientas de analisis formal o en la ensenanza de logica.
- **Sintesis de programas pequenos con tipos**: el motor de sintesis tipada con ramificacion condicional es adecuado para generar funciones cortas sobre primitivas predefinidas, por ejemplo transformaciones de listas o calculos acotados, sin ejecutar codigo arbitrario.
- **Enrutamiento de consultas en un asistente simbolico**: el despachador selecciona hasta siete roles relevantes por peticion con latencia p50 de 0,102 ms en CPU, lo que permite integrarlo como capa de clasificacion previa en un sistema mayor.
- **Prototipado de investigacion en agentes simbolicos**: al no requerir GPU y distribuirse como codigo fuente con tests unitarios (`python -m unittest discover -v`), sirve como banco de pruebas para experimentar con seleccion de especialistas y verificacion exacta.
- **Benchmarking de metodos de enrutamiento**: el repositorio incluye `bench_upgrade.py` y `BENCHMARK.md` con procedimientos y tamanos de muestra, lo que facilita reproducir y comparar mediciones de enrutamiento y sintesis en CPU.
- **Soporte educativo en japones y otros dominios**: la model card incluye ejemplos en japones (por ejemplo, consultas sobre maximo comun divisor y factorizacion prima), utiles en entornos docentes con glosarios multilingues acotados.

## Benchmarks y rendimiento

| Test | Anterior | Optimizado |
|---|---:|---:|
| Enrutamiento en CPU p50, 149 prompts con salidas identicas | 1,752 ms | 0,102 ms |
| Sintesis en CPU p50, tras un ejemplo adicional, misma politica de preguntas | 8,44 ms | 1,35 ms |
| Tareas sinteticas nuevas de sintesis | 34/40 | 35/40, 0 decisiones incorrectas, 5 sin resolver |
| Matematicas estructuradas, logica y estadistica | 580/580 | 580/580 |

Estas cifras son mediciones locales en CPU de enrutamiento y busqueda, no velocidades de decodificacion de un LLM ni una puntuacion de razonamiento general. En el benchmark de sintesis, un oraculo sintetico responde a los ejemplos solicitados. Los procedimientos, tamanos de muestra y limitaciones se detallan en `BENCHMARK.md`.

## Requisitos de hardware

- No requiere GPU: el sistema esta disenado para ejecutarse en CPU local.
- VRAM estimada: 0 GB (sin pesos neuronales).
- GPU recomendadas: no aplica.
- Cabe en cualquier equipo consumer, incluidos portatiles sin GPU dedicada.
- Opciones de despliegue: ejecucion directa con Python (`swarm_registry.py`, `swarm_dispatch.py`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia estimada: enrutamiento p50 de 0,102 ms y sintesis p50 de 1,35 ms en las condiciones del benchmark; no se proporcionan datos de throughput.

## Comparativa con modelos similares

No disponible. Minidora Swarm 1000 no es un modelo neuronal y no se han identificado en la informacion proporcionada alternativas comparables de la misma categoria (sistemas simbolicos de enrutamiento de roles en CPU).

## Limitaciones y advertencias

- No contiene pesos neuronales: es un prototipo de investigacion con codigo fuente y mediciones, no un modelo listo para generacion de texto general.
- Los backends exactos solo cubren matematicas seleccionadas, logica proposicional, estadistica y sintesis de programas tipados; el resto de dominios solo sirven para enrutamiento y glosario.
- Los programas sintetizados se ejecutan unicamente sobre primitivas acotadas y autorizadas; no se ejecuta codigo generado arbitrario, lo que limita su aplicabilidad fuera de ese conjunto.
- Los benchmarks provienen de tareas sinteticas y de un oraculo sintetico en el caso de sintesis; no equivalen a una evaluacion de razonamiento general.
- La licencia no esta disponible, por lo que no puede confirmarse el uso comercial.
- No se dispone de informacion sobre sesgos, idiomas soportados ni riesgos de alucinacion en dominios no cubiertos por backends exactos.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y un tamano de 0,0 GB, lo que sugiere un lanzamiento muy reciente y sin validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/SummerML/Minidora-Swarm-1000
- Archivo de descarga: https://huggingface.co/SummerML/Minidora-Swarm-1000/resolve/main/Minidora-Swarm-1000.zip
- Benchmark: https://huggingface.co/SummerML/Minidora-Swarm-1000/blob/main/BENCHMARK.md
