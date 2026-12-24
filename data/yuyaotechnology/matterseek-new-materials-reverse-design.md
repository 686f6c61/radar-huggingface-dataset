# YuyaoTechnology/MatterSeek-New-Materials-Reverse-Design

## Resumen

MatterSeek-New-Materials-Reverse-Design es un modelo publicado por YuyaoTechnology (2026) orientado al diseno inverso y la prediccion de propiedades de materiales inorganicos, con aplicaciones en descubrimiento de materiales, informatica de materiales e IA para la ciencia. Aunque la etiqueta de pipeline en Hugging Face es `text-generation`, la propia model card lo clasifica como «non-LLM»: no es un modelo de lenguaje generalista, sino un sistema especializado en formulaciones y propiedades de materiales.

El repositorio ocupa 0,8 GB y admite chino e ingles como idiomas de interfaz y documentacion. La model card detalla funciones de prediccion directa de propiedades (por ejemplo, densidad o band gap) y de diseno inverso a partir de objetivos (por ejemplo, imanes sinterizados de NdFeB con remanencia objetivo y coercitividad intrinseca minima), ademas de una edicion industrial anunciada con 13 industrias, 159 aplicaciones y 263 submodelos.

Su relevancia actual radica en la combinacion de flujos de diseno inverso y prediccion directa en una misma herramienta, con soporte para condiciones de medida (temperatura, C-rate, ciclos, presion de contacto, direccion de medida) y reglas de propiedades, lo que facilita comparar formulaciones bajo condiciones equivalentes antes de fabricar o ensayar muestras.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (la model card lo etiqueta como «non-LLM»; la arquitectura interna no se detalla) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | chino (zh), ingles (en) |
| Licencia | yuyaotechnology-matterseek-eula (licencia personalizada, etiquetada como «other») |
| Formato de pesos | no disponible (repositorio de 0,8 GB; no se especifica safetensors, GGUF ni otro formato) |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna ni el proceso de entrenamiento: no se indican numero de parametros, tipo de red, volumen de datos, composicion del dataset ni si se emplearon tecnicas como RLHF, DPO o entrenamiento guiado por fisica, mas alla de la etiqueta generica «physics-informed» incluida en los tags del repositorio. Tampoco se detalla si el sistema combina varios submodelos; la model card menciona 263 submodelos en el contexto de la edicion industrial, sin especificar su naturaleza.

Como innovacion destacable, la documentacion hace enfasis en la integracion de reglas de propiedades (237 reglas citadas), vinculos escenario-propiedad (1.193) y parametros de condicion experimental (temperatura, C-rate, numero de ciclos, espesor, presion de contacto, direccion de medida). Esta capa de condiciones permite que las predicciones y los objetivos de diseno inverso se comparen en terminos homogeneos.

## Capacidades

- Prediccion directa de propiedades de materiales a partir de una formulacion, con ejemplos como densidad y band gap.
- Diseno inverso: dado un objetivo de propiedad y umbrales (por ejemplo, remanencia de 1,56–1,58 T y coercitividad intrinseca >= 16 kOe en imanes sinterizados de NdFeB), proponer formulaciones candidatas.
- Restricciones de elementos disponibles: seleccion de hasta 8 elementos en una tabla periodica codificada por colores, o combinacion de un compuesto con hasta 7 elementos.
- Carga de lotes de formulaciones desde CSV, TSV o XLSX de hasta 10.000 filas y 8 MB por archivo para cribado masivo.
- Gestion de condiciones experimentales y reglas de propiedad (unidades, condiciones aplicables, conflictos potenciales).
- Cobertura declarada de 13 industrias, 159 aplicaciones y 263 submodelos en la edicion industrial.
- Idiomas de trabajo: chino e ingles.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Diseno inverso de imanes permanentes: fijar un objetivo de remanencia y coercitividad intrinseca, bloquear los elementos disponibles y obtener formulaciones candidatas de NdFeB sinterizado antes de fabricar muestras, lo que reduce el numero de aleaciones a sintetizar.
- Prediccion de propiedades de catodos de bateria: introducir una formulacion de LiFePO4 y obtener capacidad especifica reversible y retencion de capacidad bajo condiciones seleccionadas de temperatura, C-rate y numero de ciclos, permitiendo comparar variantes en igualdad de condiciones.
- Cribado masivo de formulaciones: cargar un CSV, TSV o XLSX de hasta 10.000 filas con un lote de composiciones y predecir las propiedades seleccionadas para priorizar que muestras pasar a laboratorio.
- Seleccion de materiales para gestion termica de chips: definir un objetivo de refrigeracion considerando conductividad termica y resistencia termica interfacial, con espesor, presion de contacto y direccion de medida, para alinear a los equipos de investigacion, proceso y ensayo.
- Exploracion de materiales inorganicos: comparar densidad o band gap entre candidatos antes de decidir que muestra ensayar, como propone la propia model card.
- Definicion de requisitos con lenguaje natural: describir las condiciones de operacion con palabras propias y verificar despues temperatura, medio y duracion frente a las reglas de propiedad del sistema.
- Evaluacion preliminar de aplicaciones industriales: recorrer las 159 aplicaciones y 1.193 vinculos escenario-propiedad para identificar que propiedades son relevantes y que condiciones deben controlarse en cada caso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; no se especifican parametros ni formato de pesos, y el repositorio ocupa 0,8 GB.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: la model card propone el uso mediante el Space de Hugging Face (YuyaoTechnology/MatterSeek) y la web de Yuyao MatterSeek; no se documentan despliegues locales con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible. La model card indica que la vista previa de la edicion industrial no ejecuta calculos y no consume creditos de prueba.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MatterSeek-New-Materials-Reverse-Design | no disponible | no disponible | no disponible | EULA propia (yuyaotechnology-matterseek-eula) | Repositorio en Hugging Face (0,8 GB), Space y web con registro |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia personalizada (yuyaotechnology-matterseek-eula): es necesario revisar el archivo LICENSE antes de cualquier uso comercial o redistribucion; no se documentan aqui sus terminos.
- La model card advierte de que los ejemplos mostrados son configuraciones de tarea con valores de practica y que la vista previa no ejecuta calculos; las expectativas de resultado deben ajustarse al modo de acceso contratado.
- Uso en la web con registro mediante correo corporativo y 7 dias de prueba; nuevos usuarios con 10 ejecuciones gratuitas en los primeros 7 dias. El acceso al modelo en produccion depende de las condiciones comerciales del proveedor.
- No se detallan sesgos, tasas de error ni validacion experimental de las predicciones; cualquier candidato propuesto por diseno inverso requiere verificacion en laboratorio.
- Cobertura linguistica limitada a chino e ingles; no se declara soporte para castellano.
- La model card no describe la arquitectura ni el formato de pesos, lo que dificulta auditar el modelo o desplegarlo en infraestructura propia.
- La documentacion esta orientada a la promocion del servicio (trial week del 21 al 27 de diciembre de 2026, edicion industrial «coming soon»), por lo que parte de las capacidades anunciadas pueden no estar operativas en la version publicada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/YuyaoTechnology/MatterSeek-New-Materials-Reverse-Design
- Space de MatterSeek: https://huggingface.co/spaces/YuyaoTechnology/MatterSeek
- Coleccion MatterSeek: https://huggingface.co/collections/YuyaoTechnology/matterseek-your-next-experiment
- Ejercicio de iman con dos objetivos: https://huggingface.co/YuyaoTechnology/MatterSeek-New-Materials-Reverse-Design/blob/main/magnet-exercise.md
- Video Design to Lab: https://huggingface.co/YuyaoTechnology/MatterSeek-New-Materials-Reverse-Design/resolve/main/MatterSeek_Design_to_Lab_EN.mp4
- Licencia (archivo LICENSE del repositorio): https://huggingface.co/YuyaoTechnology/MatterSeek-New-Materials-Reverse-Design/blob/main/LICENSE
- Web de MatterSeek: https://www.yuyaomatterseek.com/webModel/register?utm_source=huggingface&utm_medium=referral&utm_campaign=industry_10&utm_content=model_top
- Pagina de la trial week: https://matterseek-next-experiment-2026.workspace-548264.chatgpt.site/?lang=en&src=HF
