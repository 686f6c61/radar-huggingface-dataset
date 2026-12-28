# rimine/gemma4-26b-v61-r64-stage2-kkk-lora2-classifier

## Resumen

`rimine/gemma4-26b-v61-r64-stage2-kkk-lora2-classifier` es un adaptador LoRA de rango 64 (aproximadamente 284 MiB) entrenado sobre el modelo base `google/gemma-4-26B-A4B-it`, una arquitectura Mixture of Experts con 26.000 millones de parametros totales y aproximadamente 4.000 millones activos. Lo publica el usuario `rimine` en Hugging Face el 28 de diciembre de 2026 como segunda etapa (stage 2) de un pipeline de ajuste supervisado directo, partiendo de un adaptador previo (`gemma4-26b-v61-r64-lora2-classifier`).

El adaptador esta orientado a una tarea concreta de clasificacion y descripcion de defectos: dado un objeto, predice el tipo de defecto (`defect_type`), su severidad (`severity`) y una descripcion textual, segun se desprende de las ponderaciones de la funcion de perdida (CE ponderada por tokens con pesos 3.0, 1.5 y 0.5 respectivamente). El conjunto de entrenamiento declarado es de 204.000 filas etiquetadas como "KKK".

Su relevancia es acotada pero clara: demuestra un flujo de trabajo de especializacion eficiente en parametros (LoRA de rango 64 sobre un MoE de 26B) con evaluacion interna reportada sobre un conjunto de 47 cajas ("Clean7"), alcanzando un 80,8 % de acierto bruto y un 83,0 % auditado a 560 pixeles de resolucion de entrada. No obstante, la documentacion publica es muy escasa: sin licencia, sin idiomas declarados, sin pipeline y sin ficha tecnica detallada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rango 64) sobre modelo base Mixture of Experts `google/gemma-4-26B-A4B-it` |
| Parametros totales | Aproximadamente 284 MiB en pesos del adaptador; el modelo base declara 26B totales (no se detalla el desglose del adaptador) |
| Parametros activos | Aproximadamente 4B en el modelo base (segun el sufijo A4B); no disponible para el adaptador |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los pesos se publican en safetensors; no se mencionan variantes GGUF ni cuantizadas) |
| Idiomas soportados | No disponible (la model card indica 0 % CJK en los datos de entrenamiento, pero no enumera idiomas soportados) |
| Licencia | No disponible |
| Formato de pesos | safetensors (tamano del repo: 0,3 GB) |

## Arquitectura y entrenamiento

El adaptador aplica un ajuste LoRA de rango 64 sobre el modelo base `google/gemma-4-26B-A4B-it`, que por su nomenclatura corresponde a una arquitectura Mixture of Experts con 26.000 millones de parametros totales y aproximadamente 4.000 millones activos por token. El adaptador se construye sobre un adaptador de etapa 1 denominado `gemma4-26b-v61-r64-lora2-classifier`, lo que indica un pipeline de ajuste en dos fases.

Los hiperparametros declarados son: 32 pasos de entrenamiento, tamano de lote efectivo de 8, tasa de aprendizaje de 6e-6 con planificador coseno, aumentacion de datos con rotacion de 90 grados aplicada al 30 % de las muestras, mezcla 50/50 entre resoluciones de 560 y 1120 pixeles, y 0 % de datos en escritura CJK. La funcion de perdida es entropia cruzada ponderada por tokens con pesos distintos por campo: `defect_type` con 3.0, `severity` con 1.5 y `description` con 0.5, lo que prioriza la prediccion de la etiqueta de defecto sobre la descripcion generada. El conjunto de entrenamiento consta de 204.000 filas etiquetadas como "KKK".

El autor indica como verificacion de integridad que los 410 tensores del adaptador son finitos y no nulos. No se documentan el numero total de tokens de entrenamiento, la composicion completa del dataset, ni si se emplearon tecnicas de RLHF, DPO o similares.

## Capacidades

- Clasificacion de defectos en tres campos: tipo de defecto (`defect_type`), severidad (`severity`) y descripcion textual.
- Operacion en modo "Think-OFF", segun la evaluacion reportada (etiquetas think desactivadas).
- Procesamiento de entradas a dos resoluciones: 560 y 1120 pixeles (los datos de entrenamiento y evaluacion se expresan en esas resoluciones).
- Aumentacion de robustez frente a rotaciones de 90 grados durante el entrenamiento.
- Generacion de texto descriptivo asociado al defecto (campo `description` con peso menor en la perdida).
- Capacidades generales heredadas del modelo base `gemma-4-26B-A4B-it` (generacion de texto, razonamiento, codigo, tool calling, agentes, multilingue): no disponibles en esta ficha, ya que la model card del adaptador no las detalla.
- Capacidad especifica adicional: no disponible.

## Casos de uso

- Control de calidad en lineas de inspeccion: el adaptador etiqueta cada objeto inspeccionado con tipo y severidad de defecto, lo que permite enrutar automaticamente las piezas a reproceso o descarte segun el umbral de severidad. Su entrenamiento con rotaciones de 90 grados lo hace adecuado para camaras colocadas en orientaciones variables.
- Etiquetado asistido de grandes volumenes de imagenes: con 204.000 filas de entrenamiento en la tarea, el modelo sirve como pre-etiquetador para reducir el coste de anotacion manual, dejando a un revisor humano la validacion de los casos con severidad intermedia.
- Generacion de informes de defectos en lenguaje natural: el campo `description` produce una explicacion textual del defecto, util para informes de trazabilidad o para alimentar un sistema de gestion de calidad (QMS).
- Evaluacion de proveedores y auditoria de lotes: combinando el tipo de defecto y la severidad se pueden calcular tasas de defecto por lote y comparar proveedores sin anotacion manual adicional.
- Filtro previo a revision humana: el modelo se ejecuta en modo Think-OFF, lo que reduce latencia y lo hace viable como primera etapa de un pipeline con revision humana en la segunda.
- Demostracion de especializacion LoRA sobre MoE: para equipos de investigacion, el repositorio sirve como referencia reproducible de un pipeline SFT en dos etapas con ponderacion de perdida por campo y mezcla de resoluciones.
- Integracion en servidores de inferencia: el adaptador es pequeno (284 MiB) y puede montarse sobre una instancia del modelo base servida con vLLM o TGI mediante carga de adaptadores LoRA dinamicos.

## Benchmarks y rendimiento

| Conjunto | Resolucion | Acierto bruto | Acierto auditado | MAE de severidad (Old22) |
|---|---|---|---|---|
| Clean7 (47 cajas) | 560 px | 38/47 (80,8 %) | 39/47 (83,0 %) | 0,682 |
| Clean7 (47 cajas) | 1120 px | 33/47 (70,2 %) | 35/47 (74,5 %) | 0,636 |

El autor recomienda la configuracion a 560 pixeles por equilibrio entre velocidad y precision. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, ni comparativas con otros adaptadores o modelos.

## Requisitos de hardware

- VRAM estimada para el adaptador: aproximadamente 0,3 GB adicionales sobre la memoria necesaria para el modelo base. El modelo base `gemma-4-26B-A4B-it` tiene 26B parametros totales, aunque solo se activan aproximadamente 4B por token; el requisito real de memoria viene determinado por el modelo base y su cuantizacion, que no se detalla en la informacion disponible.
- GPU recomendadas: no disponible (no se especifica en la model card).
- Compatibilidad con GPU de consumo: no disponible. Dado el tamano del modelo base (26B totales), es probable que requiera cuantizacion para caber en GPU de consumo, pero el repositorio no publica variantes cuantizadas ni datos de memoria.
- Opciones de despliegue: no se indican explicitamente. Por el formato safetensors y la naturaleza de adaptador LoRA, las opciones habituales son vLLM, TGI o transformers con PEFT; no se publican variantes GGUF ni Ollama.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No hay modelos comparables documentados en la informacion proporcionada. El adaptador es especifico de una tarea y un conjunto de datos propietarios ("KKK", "Clean7") cuyo significado no se detalla, lo que impide situarlo frente a alternativas externas. Como referencia, el propio pipeline del autor incluye una etapa previa (`gemma4-26b-v61-r64-lora2-classifier`) y dos configuraciones evaluadas del adaptador actual (560 y 1120 pixeles), que se resumen en la tabla de benchmarks.

## Limitaciones y advertencias

- Licencia no declarada: no hay informacion sobre permisos de uso comercial, redistribucion ni condiciones de atribucion. Debe contactarse con el autor antes de cualquier uso en produccion.
- Tamano de evaluacion muy reducido: los resultados se basan en 47 cajas ("Clean7"), por lo que la varianza del acierto es alta y no permite extrapolar a un conjunto de produccion.
- Vocabulario y datos no documentados: no se explica que significan "KKK", "Clean7" ni "Old22", lo que impide verificar la representatividad del dominio.
- Entrenamiento con solo 32 pasos y 204.000 filas: el riesgo de sobreajuste o de sesgo hacia los patrones especificos del dataset es relevante.
- Posible sesgo de dominio: 0 % CJK en los datos de entrenamiento, lo que puede degradar el comportamiento con texto o etiquetas en escrituras CJK.
- Dependencia del modelo base: el adaptador no es autonomo; requiere cargar `google/gemma-4-26B-A4B-it` y respetar la licencia de ese modelo base.
- Riesgo de alucinacion en el campo `description`: tiene el peso mas bajo en la perdida (0.5), por lo que las descripciones generadas pueden ser menos fieles que las etiquetas de tipo y severidad.
- Sin documentacion de contexto, idiomas ni cuantizaciones: impide planificar el despliegue con datos fiables.
- Repositorio con 0 descargas y 0 likes: sin evidencia de validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/rimine/gemma4-26b-v61-r64-stage2-kkk-lora2-classifier
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it (referenciado en la model card; no verificado en la busqueda)
- Adaptador de etapa 1: `rimine/gemma4-26b-v61-r64-lora2-classifier` (referenciado en la model card; URL no proporcionada)
- No se han encontrado papers, blogs, repositorios de codigo ni demos adicionales en la informacion disponible.
