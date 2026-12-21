# YuyaoTechnology/MatterSeek-New-Materials-Reverse-Design

## Resumen

MatterSeek-New-Materials-Reverse-Design es un modelo publicado por YuyaoTechnology en Hugging Face, orientado al diseno inverso y la prediccion de propiedades de materiales inorganicos. Aunque la model card lo etiqueta con el pipeline `text-generation`, las etiquetas del repositorio incluyen explicitamente `non-LLM`, `ai-for-science`, `physics-informed` y `computational-materials`, lo que indica que no se trata de un modelo de lenguaje generativo al uso, sino de un sistema de modelado cientifico con interfaz textual para tareas de ciencia de materiales.

El modelo aborda dos flujos de trabajo complementarios: diseno inverso (dadas unas propiedades objetivo, proponer formulaciones candidatas) y prediccion directa (dada una formulacion, estimar propiedades como capacidad especifica reversible, retencion de capacidad o propiedades magneticas en imanes NdFeB sinterizados). La model card menciona una edicion Industry 1.0 con 13 industrias, 159 aplicaciones, 263 submodelos, 1.193 enlaces escenario-propiedad y 237 reglas de propiedades.

Su relevancia actual radica en la combinacion de un espacio de busqueda de formulaciones con restricciones de elementos disponibles y condiciones de ensayo explicitas (temperatura, C-rate, ciclos, presion de contacto, direccion de medida), lo que facilita la comparabilidad de resultados entre equipos de investigacion, proceso y ensayo. El repositorio ocupa 0,8 GB, lo que sugiere un conjunto de pesos y artefactos de tamano moderado, aunque no se detalla la arquitectura interna.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiquetado como `non-LLM`, `physics-informed`) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | zh, en |
| Licencia | yuyaotechnology-matterseek-eula (licencia personalizada, `license: other`) |
| Formato de pesos | no disponible (tamano del repo: 0,8 GB) |

## Arquitectura y entrenamiento

La informacion proporcionada no detalla la arquitectura interna del modelo. Las etiquetas del repositorio (`non-LLM`, `physics-informed`, `scientific-machine-learning`, `computational-materials`) indican que se trata de un sistema de aprendizaje automatico cientifico con componente fisico, no de un transformer de lenguaje. La model card describe una organizacion en submodelos: 263 submodelos repartidos en 159 aplicaciones y 13 industrias, con 1.193 enlaces escenario-propiedad y 237 reglas de propiedades.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni innovaciones tecnicas como decodificacion especulativa o atencion lineal. Tampoco se especifica si el entrenamiento combino datos experimentales, calculos DFT o simulaciones de dinamica molecular. Toda esta informacion debe considerarse no disponible a partir del material consultado.

## Capacidades

- Diseno inverso de materiales: a partir de 1 a 3 propiedades objetivo con direccion de optimizacion y umbral, propone formulaciones candidatas; permite bloquear hasta 4 elementos de la tabla periodica.
- Prediccion directa de propiedades: dada una formulacion, estima propiedades seleccionadas por el usuario.
- Seleccion de elementos: hasta 8 elementos en una tabla periodica codificada por colores, o un compuesto combinado con hasta 7 elementos.
- Procesamiento por lotes: importacion de ficheros CSV, TSV o XLSX de hasta 10.000 filas y 8 MB cada uno.
- Gestion de condiciones de ensayo: permite especificar temperatura, C-rate, numero de ciclos, espesor, presion de contacto y direccion de medida para hacer comparables las predicciones.
- Exportacion de tareas: guardado de la tarea y exportacion a JSON o PDF para briefings de laboratorio.
- Evaluacion personalizada: solicitud de evaluacion a medida para 4 a 6 propiedades (frente a 1-3 en diseno inverso estandar).
- Idiomas: chino (zh) e ingles (en).
- No se documenta soporte de tool calling, agentes multi-paso, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Diseno inverso de imanes NdFeB sinterizados: el modelo permite fijar objetivos como una remanencia de 1,58 T manteniendo una coercitividad intrinseca de al menos 16 kOe, bloquear los elementos disponibles y obtener formulaciones candidatas para ensayar en laboratorio. Es adecuado porque gestiona multiples objetivos simultaneos con umbrales y restricciones de elementos.
- Prediccion de propiedades de catodos LiFePO4: dada una formulacion, se seleccionan capacidad especifica reversible y retencion de capacidad, y se fijan temperatura, C-rate y ciclos para comparar formulaciones en condiciones equivalentes.
- Cribado de lotes de formulaciones: importacion de hasta 10.000 filas en CSV/TSV/XLSX para predecir propiedades de forma masiva, util en fases de exploracion combinatoria.
- Gestion termica de chips: el escenario de refrigeracion de chips incorpora resistencia termica interfacial ademas de conductividad termica, con parametros de espesor, presion de contacto y direccion de medida, lo que permite comparar resultados entre equipos de investigacion y proceso.
- Briefing de laboratorio: exportacion de la tarea a JSON o PDF con las condiciones de ensayo ya confirmadas, para iniciar la discusion con el equipo experimental.
- Exploracion de aplicaciones por industria: la edicion Industry 1.0 cubre 13 industrias y 159 aplicaciones, lo que permite localizar propiedades relevantes y detectar conflictos entre requisitos antes de disenar.
- Evaluacion de multiples propiedades: solicitud de evaluacion personalizada para 4 a 6 propiedades cuando el diseno inverso estandar (1-3) no cubre los requisitos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 0,8 GB, lo que sugiere que los pesos pueden caber en GPU de consumo, pero no se confirma el regimen de inferencia ni si requiere servicios externos.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: no confirmado; el tamano del repo (0,8 GB) es compatible con GPUs de consumo, pero no hay datos de arquitectura ni de memoria en tiempo de ejecucion.
- Opciones de despliegue: no disponible. La model card apunta a un Space de Hugging Face y a un portal web (yuyaomatterseek.com) como vias de uso; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. La categoria (diseno inverso de materiales inorganicos con restricciones de elementos y condiciones de ensayo) no tiene equivalentes documentados en el material consultado.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MatterSeek-New-Materials-Reverse-Design | no disponible | no disponible | no disponible | EULA personalizada | Hugging Face + portal web |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La model card indica que los ejemplos mostrados son solo de configuracion de tarea y que los valores son objetivos de practica; la vista previa no ejecuta calculos ni consume creditos de prueba.
- El acceso a la edicion Industry 1.0 requiere registro; los nuevos usuarios disponen de 10 ejecuciones gratuitas en los primeros 7 dias.
- La licencia es una EULA personalizada (`yuyaotechnology-matterseek-eula`), no una licencia open source estandar; deben revisarse las restricciones de uso comercial antes de integrar el modelo en produccion.
- El modelo esta etiquetado como `non-LLM`, por lo que no debe esperarse generacion de texto libre ni razonamiento conversacional; su uso esta acotado a tareas de ciencia de materiales.
- Solo se declaran idiomas zh y en; no hay soporte documentado de castellano.
- No se documentan sesgos conocidos ni tasas de alucinacion, pero al tratarse de predicciones cientificas deben validarse experimentalmente antes de tomar decisiones de formulacion.
- El diseno inverso estandar admite 1 a 3 propiedades y hasta 4 elementos bloqueados; para 4 a 6 propiedades se requiere evaluacion personalizada.
- La importacion por lotes esta limitada a 10.000 filas y 8 MB por fichero.
- No hay informacion sobre reproducibilidad, versionado de submodelos ni trazabilidad de los datos de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/YuyaoTechnology/MatterSeek-New-Materials-Reverse-Design
- Space de MatterSeek: https://huggingface.co/spaces/YuyaoTechnology/MatterSeek
- Coleccion MatterSeek: https://huggingface.co/collections/YuyaoTechnology/matterseek-your-next-experiment
- Ejercicio de iman de dos objetivos: https://huggingface.co/YuyaoTechnology/MatterSeek-New-Materials-Reverse-Design/blob/main/magnet-exercise.md
- Pagina de la Global Trial Week (21-27 de diciembre de 2026): https://matterseek-next-experiment-2026.workspace-548264.chatgpt.site/?lang=en&src=HF
- Portal de registro: https://www.yuyaomatterseek.com/webModel/register?utm_source=huggingface&utm_medium=referral&utm_campaign=industry_10&utm_content=model_top
- Video Design to Lab: https://huggingface.co/YuyaoTechnology/MatterSeek-New-Materials-Reverse-Design/resolve/main/MatterSeek_Design_to_Lab_EN.mp4
