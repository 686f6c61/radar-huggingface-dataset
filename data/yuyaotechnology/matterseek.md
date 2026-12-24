# YuyaoTechnology/MatterSeek

## Resumen

MatterSeek es un modelo de YuyaoTechnology orientado a ciencia de materiales, diseno inverso de formulaciones y prediccion de propiedades de materiales inorganicos. Aunque en Hugging Face aparece con la etiqueta de pipeline `text-generation`, la propia model card se autoidentifica con la etiqueta `non-LLM`, por lo que debe tratarse como un sistema especializado de IA para ciencia de materiales mas que como un modelo generativo de proposito general.

El modelo se presenta como parte de una plataforma mayor (MatterSeek Web / Industry Edition) que incluye escenarios industriales, submodelos y reglas de propiedades. El repositorio ocupa aproximadamente 0,8 GB, lo que sugiere un modelo de pequeno a mediano tamano, aunque no se publican detalles sobre arquitectura ni numero de parametros.

Su relevancia actual radica en el creciente interes por modelos de IA para ciencia (AI for Science) aplicados a descubrimiento y diseno de materiales, con soporte para chino e ingles y una licencia propia (EULA) que condiciona su uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiquetado como `non-LLM`) |
| Parametros totales | no disponible (tamano de repo ~0,8 GB) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | chino (zh), ingles (en) |
| Licencia | yuyaotechnology-matterseek-eula (other) |
| Formato de pesos | no disponible |

## Arquitectura y entrenamiento

No se proporcionan detalles sobre la arquitectura interna del modelo. La model card lo etiqueta explicitamente como `non-LLM`, lo que indica que no se trata de un transformer autoregresivo convencional de lenguaje, sino de un sistema especializado para tareas de materiales. Se mencionan caracteristicas como `physics-informed` y `scientific-machine-learning`, pero sin especificar la metodologia concreta (por ejemplo, si emplea redes neuronales, modelos basados en grafos, modelos fisicos hibridos u otras aproximaciones).

Tampoco se documentan datos de entrenamiento: no hay informacion sobre numero de tokens, composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o similares. La plataforma asociada menciona cifras de cobertura funcional (13 industrias, 159 aplicaciones, 263 submodelos, 1.193 enlaces escenario-propiedad y 237 reglas de propiedades), pero no especifica como se relacionan con el modelo publicado en el repositorio.

## Capacidades

- Prediccion de propiedades de materiales (forward prediction), con ejemplos como densidad, band gap, remanencia magnetica, coercividad intrinseca, capacidad especifica reversible y retencion de capacidad.
- Diseno inverso de materiales (inverse design): dada una o varias propiedades objetivo, sugiere formulaciones.
- Soporte para materiales inorganicos y formulaciones basadas en elementos de la tabla periodica.
- Filtrado y cribado de lotes de formulaciones (se menciona importacion CSV, TSV o XLSX de hasta 10.000 filas y 8 MB).
- Gestion de condiciones de medida (temperatura, C-rate, numero de ciclos, presion de contacto, direccion de medida) para comparar formulaciones.
- Capacidades multilingues limitadas a chino e ingles.
- No se documenta soporte de tool calling, agentes ni razonamiento multi-paso en el sentido de LLM.

## Casos de uso

- **Diseno inverso de imanes permanentes (NdFeB sinterizado)**: fijar objetivos de remanencia (por ejemplo, 1,56-1,58 T) y coercividad intrinseca (>=16 kOe), restringir los elementos disponibles y obtener formulaciones candidatas para fabricar y ensayar.
- **Prediccion de propiedades de catodos de bateria (LiFePO4)**: estimar capacidad especifica reversible y retencion de capacidad bajo condiciones concretas de temperatura, C-rate y numero de ciclos, permitiendo comparar formulaciones en igualdad de condiciones.
- **Seleccion de materiales para gestion termica de chips**: evaluar conductividad termica junto con resistencia termica interfacial, espesor, presion de contacto y direccion de medida para decidir que muestra ensayar primero.
- **Cribado masivo de lotes**: importar un archivo CSV/TSV/XLSX con hasta 10.000 formulaciones y predecir propiedades para priorizar experimentos.
- **Definicion de tareas de investigacion**: describir en lenguaje natural el requisito operativo (temperatura, medio, duracion) y localizar propiedades relevantes entre escenarios, con comprobacion de unidades y conflictos.
- **Evaluacion previa a sintesis**: comparar densidades o band gaps de candidatos antes de elegir la muestra a sintetizar o medir.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el tamano de repo es de ~0,8 GB, lo que sugiere que podria ejecutarse en GPU de consumo, pero no se confirma).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada; por el tamano del repositorio es plausible, pero no hay datos oficiales.
- Opciones de despliegue: no se documentan (ni vLLM, llama.cpp, Ollama ni TGI se mencionan).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. MatterSeek se etiqueta como `non-LLM` y esta orientado a ciencia de materiales, por lo que no es directamente comparable con LLM de proposito general.

## Limitaciones y advertencias

- Licencia propia (`yuyaotechnology-matterseek-eula`), no estandar; es necesario revisar los terminos antes de cualquier uso comercial.
- La model card incluye referencias a un servicio web con registro, periodo de prueba de 7 dias y creditos limitados (10 ejecuciones gratuitas); parte de la funcionalidad parece depender de la plataforma, no del repositorio local.
- Algunos ejemplos de la model card son "objetivos de practica" y la vista previa "no ejecuta calculos", por lo que la capacidad predictiva real del modelo publicado no queda verificada por la documentacion.
- No se publican arquitectura, parametros, datos de entrenamiento ni benchmarks, lo que limita la evaluacion tecnica independiente.
- Idiomas limitados a chino e ingles.
- Etiquetado como `non-LLM` pero con `pipeline_tag: text-generation`: existe ambiguedad sobre el formato de entrada/salida esperado.
- No hay informacion sobre sesgos, riesgo de alucinacion ni validacion experimental.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/YuyaoTechnology/MatterSeek
- Space de demostracion: https://huggingface.co/spaces/YuyaoTechnology/MatterSeek
- Coleccion "MatterSeek Your Next Experiment": https://huggingface.co/collections/YuyaoTechnology/matterseek-your-next-experiment
- Ejercicio de iman (dos objetivos): https://huggingface.co/YuyaoTechnology/MatterSeek-New-Materials-Reverse-Design/blob/main/magnet-exercise.md
- Pagina de prueba global (21-27 dic 2026): https://matterseek-next-experiment-2026.workspace-548264.chatgpt.site/?lang=en&src=HF
- Registro en plataforma web: https://www.yuyaomatterseek.com/webModel/register
- Video "Design to Lab": https://huggingface.co/YuyaoTechnology/MatterSeek-New-Materials-Reverse-Design/resolve/main/MatterSeek_Design_to_Lab_EN.mp4
