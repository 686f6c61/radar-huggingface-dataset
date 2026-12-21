# YuyaoTechnology/MatterSeek

## Resumen

MatterSeek es un modelo de la familia YuyaoTechnology orientado a ciencia de materiales, con la variante publicada en este repositorio bajo el nombre MatterSeek-New-Materials-Reverse-Design. El autor lo etiqueta explicitamente como `non-LLM`, por lo que no debe tratarse como un modelo de lenguaje generativo convencional aunque su `pipeline_tag` sea `text-generation`: su proposito declarado es el diseno inverso de nuevos materiales y la prediccion de propiedades de formulaciones inorganicas.

El modelo se presenta como parte de una plataforma mas amplia (Industry Edition 1.0) que cubre 13 industrias, 159 aplicaciones, 263 submodelos, 1.193 vinculos escenario-propiedad y 237 reglas de propiedades, segun los datos de la model card. Resuelve dos tareas complementarias: dada una formulacion, predecir propiedades (diseno directo); y dados unos objetivos de propiedades, proponer formulaciones candidatas (diseno inverso), con ejemplos como imanes de NdFeB sinterizados y catodos de LiFePO4.

Su relevancia actual radica en la aplicacion de IA a descubrimiento de materiales con restricciones fisicas y de proceso (temperatura, presion de contacto, direccion de medida, tasa C, numero de ciclos), un nicho donde los LLM genericos no son adecuados. El repositorio ocupa 0,8 GB y soporta chino e ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el autor lo etiqueta como `non-LLM`; no se especifica transformer, MoE ni SSM) |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Chino (zh) e ingles (en) |
| Licencia | `yuyaotechnology-matterseek-eula` (licencia propia, categoria `other`) |
| Formato de pesos | No disponible (tamano del repositorio: 0,8 GB) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna. El autor la clasifica explicitamente con la etiqueta `non-LLM`, lo que descarta que se trate de un modelo de lenguaje autoregresivo estandar, pero no concreta si emplea redes fisicamente informadas (`physics-informed`), modelos de grafos, ensembles de submodelos o una combinacion. La model card menciona 263 submodelos y 237 reglas de propiedades dentro de la plataforma, lo que sugiere una arquitectura modular orientada a escenarios y propiedades concretas mas que un unico modelo monolitico.

Tampoco se publican datos sobre volumen de entrenamiento, composicion del dataset, uso de RLHF/DPO ni innovaciones tecnicas como decodificacion especulativa o atencion lineal. Las etiquetas `physics-informed`, `computational-materials` e `inorganic-materials` indican que el entrenamiento incorpora conocimiento fisico y se restringe a materiales inorganicos, pero no hay cifras verificables en la informacion proporcionada.

## Capacidades

- Diseno inverso de materiales: a partir de 1 a 3 propiedades objetivo con direccion de optimizacion y umbral, propone formulaciones candidatas; permite bloquear hasta 4 elementos.
- Prediccion directa de propiedades: dada una formulacion, estima propiedades seleccionadas por el usuario.
- Seleccion de elementos: tabla periodica codificada por colores con hasta 8 elementos, o una combinacion de un compuesto con hasta 7 elementos.
- Procesamiento por lotes: importacion de ficheros CSV, TSV o XLSX de hasta 10.000 filas y 8 MB por fichero.
- Gestion de condiciones de proceso: temperatura, medio, duracion, tasa C, numero de ciclos, presion de contacto, direccion de medida y espesor.
- Deteccion de conflictos y verificacion de unidades entre propiedades de un mismo escenario.
- Exportacion de tareas a JSON o PDF para briefings de laboratorio.
- Soporte bilingue chino-ingles en la interfaz y la documentacion.
- Evaluacion personalizada para 4 a 6 propiedades simultaneas (bajo solicitud).
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision ni audio.

## Casos de uso

- Diseno inverso de imanes permanentes: fijar un objetivo de remanencia (por ejemplo, subir de 1,56 T a 1,58 T) manteniendo la coercitividad intrinseca en 16 kOe o mas, bloquear los elementos disponibles y obtener formulaciones candidatas de NdFeB sinterizado para priorizar sintesis en laboratorio.
- Prediccion de propiedades de catodos de bateria: introducir una formulacion de LiFePO4 y predecir capacidad especifica reversible y retencion de capacidad, fijando temperatura, tasa C y numero de ciclos para que las comparativas entre formulaciones sean homogeneas.
- Cribado masivo de formulaciones: importar un CSV, TSV o XLSX de hasta 10.000 filas y predecir propiedades en lote para descartar candidatos antes de ensayos costosos.
- Gestion termica de chips: evaluar un escenario de refrigeracion considerando no solo la conductividad termica sino tambien la resistencia termica interfacial, especificando espesor, presion de contacto y direccion de medida.
- Planificacion de experimentos: guardar la tarea configurada y exportarla en JSON o PDF para alinear a los equipos de investigacion, proceso y ensayo sobre las mismas condiciones de prueba.
- Exploracion de requisitos en 159 escenarios: describir en lenguaje natural las condiciones de operacion y localizar las propiedades relevantes con sus unidades, condiciones aplicables y posibles conflictos.
- Seleccion de elementos con restricciones de disponibilidad: usar la tabla periodica para limitar el espacio de busqueda a los elementos realmente disponibles en la planta o el laboratorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0,8 GB, lo que sugiere que el artefacto cabe holgadamente en GPU de consumo, pero no se especifica el consumo en ejecucion.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada; por tamano del repositorio es plausible en tarjetas consumer, pero el autor no lo documenta.
- Opciones de despliegue: no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI; la via recomendada por el autor es el Space de Hugging Face y la plataforma web con registro.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (diseno inverso de materiales inorganicos) ni datos de rendimiento que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- El modelo esta etiquetado como `non-LLM`: no debe evaluarse ni desplegarse como un modelo de lenguaje generativo estandar pese al `pipeline_tag: text-generation`.
- Restriccion de dominio: las etiquetas indican materiales inorganicos; no hay evidencia de cobertura para materiales organicos, biomateriales o polimeros.
- Los ejemplos de la model card (imanes, catodos) se presentan como valores de practica y la vista previa "no ejecuta calculos ni consume creditos de prueba", por lo que no constituyen validacion cientifica.
- La licencia es una EULA propia (`yuyaotechnology-matterseek-eula`) de tipo `other`: las condiciones de uso comercial, redistribucion y atribucion deben revisarse en el fichero LICENSE antes de cualquier despliegue en produccion.
- El acceso practico parece canalizarse por la plataforma web con registro y limites de uso (10 ejecuciones gratuitas en los primeros 7 dias para nuevos usuarios), lo que condiciona el uso en produccion.
- Riesgo de alucinacion o de predicciones no fiables: no se publican metricas de error, validacion experimental ni benchmarks, por lo que las salidas deben tratarse como hipotesis a validar en laboratorio.
- Idiomas limitados a chino e ingles; no hay soporte declarado de castellano.
- No se documentan sesgos conocidos ni limitaciones de contexto por parte del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/YuyaoTechnology/MatterSeek
- Space de demostracion: https://huggingface.co/spaces/YuyaoTechnology/MatterSeek
- Coleccion "Your next experiment": https://huggingface.co/collections/YuyaoTechnology/matterseek-your-next-experiment
- Ejercicio de iman con dos objetivos: https://huggingface.co/YuyaoTechnology/MatterSeek-New-Materials-Reverse-Design/blob/main/magnet-exercise.md
- Video "Design to Lab": https://huggingface.co/YuyaoTechnology/MatterSeek-New-Materials-Reverse-Design/resolve/main/MatterSeek_Design_to_Lab_EN.mp4
- Pagina de la Global Trial Week (21-27 de diciembre de 2026): https://matterseek-next-experiment-2026.workspace-548264.chatgpt.site/?lang=en&src=HF
- Registro en la plataforma web: https://www.yuyaomatterseek.com/webModel/register
- Licencia: https://huggingface.co/YuyaoTechnology/MatterSeek/blob/main/LICENSE
