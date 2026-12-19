# reaperdoesntknow/Structure-Over-Scale

## Resumen

Structure-Over-Scale es un trabajo de investigacion publicado en Hugging Face por el autor reaperdoesntknow (Convergent Intelligence LLC, Research Division) que propone una metodologia de entrenamiento de modelos de lenguaje pequenos en CPU a precision FP32. El trabajo entrena 15 modelos repartidos en cuatro familias de arquitecturas novedosas —Mixture of Attentions (MoA), fusion cruzada de arquitecturas (Qemma), inteligencia de enjambre (SAGI) y modelos de lenguaje causal en espacio metrico (DiscoverLM)— con un coste total de computo de 24 dolares en un unico procesador AMD EPYC 9454P, lo que equivale a 1,60 dolares por modelo.

La tesis central es que, para modelos de menos de 2.000 millones de parametros, las arquitecturas dispersas y geometricamente fundamentadas favorecen la ejecucion en CPU frente a la GPU, y que la ventaja de velocidad de la GPU es en realidad un "impuesto de precision" disfrazado de prima de rendimiento. El repositorio se presenta como material de investigacion (etiquetas `research-paper`, `cpu-training`, `knowledge-distillation`) y no como un modelo listo para produccion: la model card es el articulo tecnico, no una ficha de uso.

Es relevante ahora porque cuestiona la economia dominante del entrenamiento de LLM y documenta experimentalmente el impacto de la precision FP16 frente a FP32 en profundidad de red, un argumento util para quienes disenan arquitecturas dispersas o entrenan en hardware no convencional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cuatro familias: Mixture of Attentions (MoA), fusion cruzada (Qemma), enjambre (SAGI) y espacio metrico causal (DiscoverLM) |
| Parametros totales | No disponible (el texto indica el rango "sub-2B", menos de 2.000 millones) |
| Parametros activos | 0,02 % - 7 % del total por token (arquitecturas dispersas) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el entrenamiento se realiza en FP32; no se documentan cuantizaciones de inferencia) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible |

## Arquitectura y entrenamiento

El trabajo describe siete pilares metodologicos: preservacion de precision FP32; arquitecturas cognitivas dispersas con activacion de entre el 0,02 % y el 7 % de los parametros por token; entrenamiento con curriculo de desarrollo (lenguaje, logica, transferencia y profundidad); ingestion continua de datos sin desperdicio por truncamiento; optimizacion nativa para AMD Zen 4 mediante AOCL, OpenMP y asignacion NUMA; gobernanza termodinamica autorregulada con medicion de temperatura emergente basada en discrepancia L2-star; y computo con estandares abiertos (SIMD AVX2 en FP32) sin dependencia de proveedores propietarios.

El argumento tecnico principal es empirico: en experimentos controlados con matrices 8x8 especificadas a cinco decimales, la multiplicacion en FP32 presenta un error absoluto medio de 4,35 x 10^-8 frente a la referencia FP64, mientras que FP16 alcanza 2,53 x 10^-4, es decir, 5.810 veces peor tras una sola operacion de multiplicacion-acumulacion. Al simular profundidad de red con matrices ortogonales, la relacion de error FP16/FP32 crece de 4.850x en la capa 1 a 23.225x en la capa 50, donde FP16 acumula cerca de un 7 % de error por valor. La propagacion del error es multiplicativa porque los bits truncados de la capa L alimentan como entrada corrupta a la capa L+1. El trabajo no documenta el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto y modelado de lenguaje causal en ingles.
- Razonamiento y logica como fases del curriculo de entrenamiento (lenguaje, logica, transferencia, profundidad).
- Destilacion de conocimiento (`knowledge-distillation`) como parte de la metodologia.
- Enrutamiento disperso de expertos con activacion de un subconjunto minimo de parametros por token.
- Capacidad multilingue: no disponible; el modelo declara solo ingles.
- Soporte de tool calling, function calling y agentes: no disponible en la informacion proporcionada.
- Capacidades especiales (modo de razonamiento, vision, audio): no disponible.

## Casos de uso

- Investigacion academica sobre eficiencia de entrenamiento: el trabajo sirve como referencia reproducible para comparar coste por capacidad entre entrenamiento en CPU a FP32 y entrenamiento en GPU a FP16/BF16, con datos de error por profundidad de capa.
- Prototipado de arquitecturas dispersas: las cuatro familias (MoA, Qemma, SAGI, DiscoverLM) permiten experimentar con enrutamiento de expertos y activacion dispersa en equipos sin acceso a GPU.
- Entrenamiento en entornos con restricciones de hardware: la metodologia esta disenada para un unico procesador AMD EPYC 9454P con AVX2, AOCL y asignacion NUMA, lo que la hace aplicable en laboratorios o instituciones sin clústeres de GPU.
- Docencia y formacion: el coste de 1,60 dolares por modelo y el uso de un stack abierto (AVX2, OpenMP) facilitan replicar el pipeline completo en un curso de sistemas de IA.
- Analisis de precision numerica: los experimentos de error FP16 frente a FP32 a distintas profundidades son utiles para justificar decisiones de precision en pipelines de entrenamiento mixto.
- Evaluacion de modelos pequenos en ingles: los 15 modelos publicados permiten estudiar el comportamiento de arquitecturas sub-2B en tareas de lenguaje y logica dentro del curriculo descrito.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato cuantitativo de rendimiento son las mediciones de error numerico FP16 frente a FP32 descritas en la seccion de arquitectura, que no constituyen benchmarks de calidad de modelo (MMLU, HumanEval, GSM8K, etc.).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el trabajo se centra en entrenamiento en CPU y no documenta requisitos de inferencia.
- GPU recomendadas: no aplica segun la metodologia, que esta disenada para CPU con AVX2 en FP32.
- CPU de referencia: AMD EPYC 9454P (48 nucleos, 96 hilos, precio de venta de 3.450 dolares), con optimizacion para Zen 4 mediante AOCL, OpenMP y asignacion NUMA.
- Cabe en GPU de consumo: no disponible; el enfoque declarado es CPU-nativo.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no disponible.
- Latencia y throughput: no disponible; el articulo no reporta tokens por segundo.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye comparaciones con modelos de la misma categoria ni datos de rendimiento de terceros.

## Limitaciones y advertencias

- El repositorio es material de investigacion, no un modelo de produccion: no se documentan pesos, formato, contexto ni pipeline de inferencia.
- El alcance declarado es de modelos sub-2B en ingles; no hay evidencia de capacidades multilingues ni de tareas fuera del curriculo descrito.
- El autor no reclama paridad con modelos frontera entrenados con billones de tokens; la afirmacion se limita a la eficiencia de capacidad marginal por dolar.
- Riesgo de alucinacion: no evaluado ni documentado en la informacion disponible.
- Sesgos conocidos: no documentados.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y avisos de licencia; no obstante, al tratarse de un articulo metodologico, la aplicabilidad comercial de los artefactos no esta detallada.
- Las mediciones de error FP16 frente a FP32 provienen de experimentos con matrices 8x8 y matrices ortogonales, no de redes neuronales completas, por lo que su extrapolacion a modelos reales debe tomarse como argumento metodologico y no como resultado de entrenamiento.
- El trabajo no documenta numero de tokens, composicion del dataset, ni uso de RLHF o DPO, lo que limita la reproducibilidad completa del pipeline.

## Enlaces

- Hugging Face: https://huggingface.co/reaperdoesntknow/Structure-Over-Scale
- DOI: 10.57967/hf/8165
