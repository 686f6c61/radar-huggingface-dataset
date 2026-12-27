# reaperdoesntknow/Structure-Over-Scale

## Resumen

Structure-Over-Scale es un repositorio de investigacion publicado en Hugging Face por el autor reaperdoesntknow (Convergent Intelligence LLC, Research Division) que documenta una metodologia de entrenamiento de modelos de lenguaje pequenos en CPU a precision FP32. El trabajo entrena 15 modelos de menos de 2.000 millones de parametros repartidos en cuatro familias de arquitectura (Mixture of Attentions, fusion cruzada Qemma, inteligencia de enjambre SAGI y modelos de lenguaje causal en espacio metrico DiscoverLM) sobre un unico procesador AMD EPYC 9454P de 48 nucleos, con un coste total de computo declarado de 24 dolares (1,60 dolares por modelo).

El argumento central es economico y de precision: sostiene que las arquitecturas dispersas disenadas para correccion geometrica encajan mejor con el branching de CPU que con el SIMD de GPU, y que el uso de FP16 en tensor cores introduce un "impuesto de precision" medible. El autor reporta ratios de error FP16/FP32 de hasta 23.225x a profundidad de 50 capas.

Su relevancia actual es metodologica mas que de rendimiento bruto: propone entrenamiento por curriculo de desarrollo, ingesta continua de datos sin truncamiento, optimizacion nativa para AMD Zen 4 (AOCL, OpenMP, asignacion NUMA) y gobernanza termodinamica autorregulada. No se trata de un modelo listo para produccion, sino de una publicacion de investigacion con DOI asociado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cuatro familias propias: Mixture of Attentions (MoA), fusion cruzada (Qemma), enjambre (SAGI) y espacio metrico causal (DiscoverLM) |
| Parametros totales | Menos de 2.000 millones (sub-2B); no se detalla el tamano exacto por modelo |
| Parametros activos | 0,02 % a 7 % del total por token (arquitecturas dispersas) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible; el entrenamiento se realiza en FP32 nativo |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible |

## Arquitectura y entrenamiento

El trabajo describe siete pilares metodologicos. El primero es la preservacion de precision FP32: el autor argumenta que FP16 (10 bits de mantisa, unos 3,3 digitos significativos) destruye informacion en el almacenamiento de pesos y activaciones, y presenta experimentos controlados sobre matrices 8x8 que muestran un error absoluto medio de 4,35e-8 en FP32 frente a 2,53e-4 en FP16 tras una sola multiplicacion (5.810 veces peor). Al iterar multiplicaciones con matrices ortogonales para aislar el efecto de precision, el ratio de error FP16/FP32 crece de 4.850x en la capa 1 a 23.225x en la capa 50, donde el error relativo FP16 alcanza el 6,71 %.

Las arquitecturas son dispersas por diseno: entre el 0,02 % y el 7 % de los parametros se activan por token, lo que el autor justifica como un patron de acceso compatible con el branching de CPU en lugar del SIMD de GPU. Entre las innovaciones citadas estan la atencion en espacio metrico, el cumplimiento de la desigualdad triangular y el enrutamiento disperso de expertos. El entrenamiento sigue un curriculo de desarrollo que progresa de lenguaje a logica, a transferencia y a profundidad, con ingesta continua de datos ("belt-fed") para eliminar el desperdicio por truncamiento, y optimizacion especifica para AMD Zen 4 mediante AOCL, OpenMP y asignacion NUMA. Tambien se menciona una gobernanza termodinamica autorregulada con medicion de temperatura basada en discrepancia L2-star. No se especifican el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto en ingles (unico idioma declarado).
- Razonamiento y logica mediante entrenamiento por curriculo de desarrollo (fases de lenguaje, logica, transferencia y profundidad).
- Arquitecturas orientadas a tareas cognitivas dispersas: enrutamiento de expertos, atencion en espacio metrico y fusion entre arquitecturas.
- Capacidades de knowledge distillation, segun las etiquetas del repositorio.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible como funcionalidad declarada.
- Capacidades multilingues: limitadas al ingles.
- Capacidades especiales (modo pensamiento, vision, audio): no disponibles.

## Casos de uso

- Investigacion academica sobre entrenamiento en CPU: replicar la metodologia de precision FP32 y arquitecturas dispersas en entornos sin GPU para estudiar el impacto de la mantisa en la propagacion de error.
- Docencia y formacion: usar el repositorio como material didactico para explicar arquitecturas dispersas, enrutamiento de expertos y diseno de curriculos de entrenamiento con presupuesto minimo.
- Validacion de hipotesis de eficiencia: construir experimentos controlados que comparen coste-por-capacidad entre CPU y GPU en modelos sub-2B.
- Prototipado de arquitecturas novedosas: las familias MoA, Qemma, SAGI y DiscoverLM sirven como base para experimentar con atencion en espacio metrico y desigualdad triangular.
- Despliegue en entornos con restricciones de hardware: modelos pequenos entrenados en Zen 4 pueden evaluarse en servidores CPU sin aceleradores dedicados.
- Estudio de distillation: emplear las tecnicas de destilacion etiquetadas para reducir modelos existentes y medir la perdida de capacidad frente al ahorro de computo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El unico dato empirico reportado es la comparacion de error numerico FP16 frente a FP32 descrita en la tabla siguiente:

| Profundidad de capa | Error relativo FP32 | Error relativo FP16 | Ratio FP16/FP32 |
|---|---|---|---|
| 1 | 0,00003 % | 0,14 % | 4.850x |
| 10 | 0,00011 % | 0,68 % | 6.166x |
| 20 | 0,00008 % | 0,77 % | 9.371x |
| 50 | 0,00029 % | 6,71 % | 23.225x |

## Requisitos de hardware

- Entrenamiento: un unico AMD EPYC 9454P (48 nucleos, 96 hilos, precio de referencia 3.450 dolares), sin GPU. Coste de computo declarado de 24 dolares para 15 modelos.
- Inferencia: no se detallan requisitos de VRAM. Al ser modelos sub-2B en FP32, la huella de memoria es del orden de gigabytes por modelo, pero no se confirma un valor exacto en la informacion disponible.
- GPU recomendadas: no aplica segun la metodologia del autor; el diseno esta orientado a CPU.
- Cabe en GPU consumer: no disponible.
- Opciones de despliegue: no se especifican (no se mencionan vLLM, llama.cpp, Ollama ni TGI).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria ni resultados de rendimiento que permitan establecer una comparacion.

## Limitaciones y advertencias

- Solo se declara soporte de ingles; no hay evidencia de capacidades multilingues.
- No existen benchmarks publicados que permitan verificar la calidad de los modelos; las afirmaciones de eficiencia se basan en el analisis de error numerico y en el coste de computo, no en tareas estandar.
- El trabajo tiene caracter de investigacion (etiqueta research-paper) y proviene de un autor individual en un repositorio con 0 descargas y 3 likes; el grado de replicabilidad independiente no esta documentado.
- No se especifican el numero de tokens de entrenamiento, la composicion del dataset ni el proceso de alineacion (RLHF/DPO), lo que limita la evaluacion de sesgos y alucinacion.
- Las afirmaciones sobre un "impuesto de precision" de la GPU y sobre la superioridad economica del entrenamiento en CPU son tesis del autor y no estan contrastadas con resultados de terceros en la informacion disponible.
- Licencia Apache 2.0: permite uso comercial con atribucion y cumplimiento de los terminos de la licencia, pero no hay garantias de idoneidad para produccion.
- El resultado de busqueda web asociado (CoinDesk, bonos cubiertos y blockchain) no guarda relacion con el modelo y no se ha utilizado como fuente.

## Enlaces

- Hugging Face: https://huggingface.co/reaperdoesntknow/Structure-Over-Scale
- DOI: https://doi.org/10.57967/hf/8165
