# simoniceberg/Nex-IC-GGUF

## Resumen

Nex-IC-GGUF es una coleccion de cuantizaciones en formato GGUF del modelo Nex-IC, desarrollado originalmente por Nex-AGI y adaptado aqui por el usuario simoniceberg para su uso con el runtime DwarfStar. Nex-IC es una adaptacion de DeepSeek V4.1 Flash orientada a tareas de diseno analogico, diseno digital y diseno fisico en el ambito de circuitos integrados (RTL, EDA y verificacion). El modelo base cuenta con 754.638.867.584 parametros segun los metadatos del Hub.

La relevancia de esta publicacion radica en que ofrece versiones cuantizadas (Q2 y Q4_K) de un modelo de casi 755.000 millones de parametros que, de otro modo, seria inviable en hardware local. Las cuantizaciones permiten ejecutar el modelo en una GPU profesional como la RTX PRO 6000 (96 GB de VRAM) mediante streaming de expertos desde disco SSD, con un contexto de 16.384 tokens. El repo incluye tambien un encoder de vision opcional de 0,97 GB, aunque la inferencia de imagen no ha sido probada.

El modelo esta publicado bajo licencia MIT y su uso previsto es la generacion, verificacion y diseno de circuitos RTL en entornos locales. No se dispone de informacion sobre idiomas soportados ni sobre la arquitectura interna mas alla de lo indicado en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base derivado de DeepSeek V4.1 Flash) |
| Parametros totales | 754.638.867.584 |
| Parametros activos | no disponible |
| Longitud de contexto | 16.384 tokens (configuracion de ejemplo en la model card) |
| Tipos de cuantizacion | Q2 (IQ2_XXS-Q2_K con tablas de busqueda FP8), Q4_K (expertos Q4_K con tablas FP8 nativas) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (safetensors no disponible en este repo) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo en la informacion proporcionada. La model card indica que Nex-IC adapta DeepSeek V4.1 Flash para tareas de diseno analogico, digital y fisico. El hecho de que las cuantizaciones Q4_K se describan como "expertos Q4_K" sugiere una arquitectura de mezcla de expertos (MoE), aunque no se confirma explicitamente ni se detallan el numero de expertos, los parametros activos ni la composicion del dataset de entrenamiento.

Tampoco se especifican datos sobre el numero de tokens de entrenamiento, tecnicas de alineacion (RLHF, DPO) ni innovaciones tecnicas como decodificacion especulativa o atencion lineal. La unica informacion tecnica adicional es que el runtime DwarfStar emplea streaming de expertos desde SSD para ejecutar el modelo con memoria limitada, lo que refuerza la hipotesis de una arquitectura MoE de gran escala.

## Capacidades

- Generacion de codigo RTL para diseno digital de circuitos integrados.
- Tareas de diseno analogico y diseno fisico (physical design) segun la model card del modelo base.
- Verificacion de diseno y tareas EDA (Electronic Design Automation).
- Razonamiento con modo de pensamiento (thinking), aunque las pruebas publicadas se realizaron con thinking desactivado.
- Capacidad de vision mediante un encoder opcional (Nex-IC-Vision.gguf, 0,97 GB), con inferencia de imagen no probada.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Generacion de modulos RTL en local: el modelo puede producir codigo Verilog o SystemVerilog para tareas de diseno digital, ejecutandose en una RTX PRO 6000 con 96 GB de VRAM y streaming de expertos desde SSD. Es adecuado porque evita depender de APIs externas para propiedad intelectual sensible.
- Verificacion de diseno digital: el modelo puede revisar y validar bloques RTL existentes, tarea para la que fue adaptado segun la model card del modelo base.
- Diseno analogico asistido: con un presupuesto de salida de hasta 96K tokens (segun las cifras de Nex-AGI), el modelo aborda tareas de diseno analogico complejas, aunque las pruebas locales con cuantizacion muestran un rendimiento limitado (4/54 en AnalogPortBench).
- Prototipado de circuitos en entornos con requisitos de confidencialidad: al ejecutarse localmente con DwarfStar, los disenos no salen de la infraestructura del usuario, lo que es relevante para propiedad intelectual de semiconductores.
- Evaluacion de cuantizaciones para pipelines EDA: investigadores pueden comparar el impacto de Q2 frente a Q4_K en tareas RTL concretas usando los protocolos de benchmark incluidos en el repo.
- Generacion de codigo asistida en flujos de diseno fisico: el modelo puede apoyar tareas de physical design, aunque la model card advierte de que los disenos generados deben verificarse de forma independiente.
- Experimentacion con modelos de gran escala en hardware profesional: el repo sirve como referencia para ejecutar modelos de ~755.000 millones de parametros con streaming de expertos desde disco en GPUs de 96 GB.

## Benchmarks y rendimiento

Los resultados publicados corresponden a pruebas propias del autor de la cuantizacion, con protocolos distintos a los de Nex-AGI (temperatura cero, thinking desactivado, 40 tareas RTL faciles sin codigo inicial y 54 prompts analogicos, limites de 2.048 y 4.096 tokens generados).

| Variante | CVDP easy | AnalogPortBench | Limites de salida analogica alcanzados |
|---|---|---|---|
| Q2 | 29/40 | 4/54 | 1 |
| Q4_K | 31/40 | 4/54 | 9 |

Datos adicionales reportados:

| Metrica | Q2 | Q4_K |
|---|---|---|
| Perplejidad agrupada (muestra pequena emparejada) | 6,7608 | 5,6557 |
| Velocidad de decodificacion mediana | no disponible | 6,56 tokens/s (tres prompts cortos, streaming SSD, RTX PRO 6000) |
| Tamano del archivo | 365,71 GB | 518,60 GB |

Cifras del modelo original reportadas por Nex-AGI (checkpoint original, no estas cuantizaciones): 88,1% en CVDP Verified con agent harness y 53,7% en AnalogPortBench con el maximo esfuerzo de razonamiento y un presupuesto de salida de 96K tokens. El autor advierte que la diferencia entre estas cifras y las de las cuantizaciones no puede atribuirse a perdida por cuantizacion, ya que los protocolos difieren.

## Requisitos de hardware

- VRAM estimada: la configuracion Q2 planificada usa 71,97 GiB en una RTX PRO 6000 con 96 GB de VRAM, con streaming de expertos desde disco.
- GPU recomendadas: RTX PRO 6000 (96 GB) es la unica GPU mencionada en las pruebas. No se dispone de datos para A100, H100 u otras.
- GPU de consumo: no cabe en GPUs de consumo; el modelo base tiene ~755.000 millones de parametros y las cuantizaciones ocupan cientos de GB.
- Almacenamiento: se recomienda SSD local rapido. Para Q4_K se necesitan 1,04 TB libres si se conservan las partes y el archivo ensamblado.
- Opciones de despliegue: DwarfStar (revision concreta del repositorio antirez/ds4), con `--ssd-streaming` y cache de expertos en SSD (56 GB para Q2, 64 GB para Q4_K). Los cargadores GGUF genericos no estan verificados.
- Latencia y throughput: Q4_K decodifica a una mediana de 6,56 tokens/s en tres prompts cortos con streaming SSD en RTX PRO 6000. No hay datos de throughput para Q2.
- Para Q4_K en configuracion CUDA es necesario aplicar el parche `runtime/batch-cache.patch` antes de compilar DwarfStar.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. El unico punto de referencia es el modelo base Nex-IC de Nex-AGI, del que estas cuantizaciones derivan.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Nex-IC-GGUF (Q2/Q4_K) | 754.638.867.584 | 16.384 (config. de ejemplo) | MIT | GGUF en Hugging Face |
| Nex-IC (original) | no disponible | no disponible | MIT (segun repo) | Hugging Face (nex-agi/Nex-IC) |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El rendimiento de las cuantizaciones es muy inferior al del checkpoint original en las pruebas del autor (29-31/40 en CVDP easy frente al 88,1% reportado por Nex-AGI en CVDP Verified), aunque los protocolos no son comparables.
- El rendimiento en tareas de diseno analogico es muy bajo en ambas cuantizaciones (4/54 en AnalogPortBench).
- Los cargadores GGUF genericos no estan verificados; solo DwarfStar en la revision indicada esta probado.
- La inferencia de imagen con el encoder de vision no ha sido probada.
- El modelo requiere hardware profesional (RTX PRO 6000 o superior) y almacenamiento SSD rapido de gran capacidad; no es viable en GPUs de consumo.
- Los disenos generados deben verificarse de forma independiente antes de su uso, segun advierte el autor.
- No se dispone de informacion sobre sesgos, idiomas soportados ni riesgos de alucinacion especificos.
- La licencia MIT permite uso comercial, pero se recomienda revisar la card y citacion originales de Nex-AGI.
- El repositorio ocupa 885,3 GB en total, lo que implica requisitos de almacenamiento considerables.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/simoniceberg/Nex-IC-GGUF
- Modelo base Nex-IC: https://huggingface.co/nex-agi/Nex-IC
- Revision concreta del modelo base citada: https://huggingface.co/nex-agi/Nex-IC/tree/d59a72b05251cbc5533a788ce2bd6dd1dba428f8
- Runtime DwarfStar (revision probada): https://github.com/antirez/ds4/tree/dd23541a2df726dae82fbba1cbb4fb233a6e5f02
- Detalles de benchmark Q2: BENCHMARKS.md (en el repo)
- Mediciones Q2: measurements.json (en el repo)
- Detalles de benchmark Q4_K: BENCHMARKS-Q4_K.md (en el repo)
- Mediciones Q4_K: measurements-Q4_K.json (en el repo)
- Parche batch-cache: runtime/batch-cache.patch (en el repo)
- Licencia y citacion originales: https://huggingface.co/nex-agi/Nex-IC#license--citation
