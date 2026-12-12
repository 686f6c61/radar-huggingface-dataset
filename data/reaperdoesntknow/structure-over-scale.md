# reaperdoesntknow/Structure-Over-Scale

## Resumen

Structure-Over-Scale es el repositorio asociado a un articulo de investigacion de Convergent Intelligence LLC que propone una metodologia para entrenar modelos de lenguaje pequenos (por debajo de 2.000 millones de parametros) en CPU a precision FP32, con un coste de computo declarado de 1,60 dolares por modelo. El autor, identificado como Roy C, afirma haber entrenado 15 modelos distribuidos en cuatro familias de arquitectura: Mixture of Attentions (MoA), fusion cruzada de arquitecturas (Qemma), inteligencia de enjambre (SAGI) y modelos de lenguaje causal en espacio metrico (DiscoverLM). Todo el entrenamiento se realizo, segun el texto, en un unico procesador AMD EPYC 9454P de 48 nucleos y 96 hilos.

El argumento central del trabajo es que las arquitecturas dispersas y con base geometrica (atencion en espacio metrico, cumplimiento de la desigualdad triangular, enrutamiento disperso de expertos) se adaptan mejor a la ejecucion en CPU que las arquitecturas transformer densas disenadas para GPU. El autor sostiene que la ventaja de velocidad de la GPU es una "tasa de precision disfrazada de prima de rendimiento", apoyandose en experimentos controlados de multiplicacion de matrices que muestran errores relativos de FP16 frente a FP32 crecientes con la profundidad de la red.

Es relevante ahora porque cuestiona la premisa economica dominante del entrenamiento de modelos, aunque lo hace con un alcance limitado a modelos pequenos y con evidencia empirica acotada. La model card disponible es el texto del articulo truncado en la seccion 2; no contiene fichas de pesos, configuraciones de inferencia ni resultados de benchmarks estandarizados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cuatro familias propias: Mixture of Attentions (MoA), fusion cruzada Qemma, enjambre SAGI y espacio metrico DiscoverLM; dispersa con activacion del 0,02-7 % de parametros por token |
| Parametros totales | Menos de 2.000 millones por modelo (cifra exacta no disponible) |
| Parametros activos | 0,02-7 % del total por token (no disponible el desglose por familia) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible; el entrenamiento se realiza en FP32 |
| Idiomas soportados | Ingles (segun el campo `language: en` de la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible |

## Arquitectura y entrenamiento

El trabajo describe arquitecturas dispersas con enrutamiento de expertos y sesgo geometrico: atencion en espacio metrico con refuerzo de la desigualdad triangular, mezcla de mecanismos de atencion (MoA) y esquemas de inteligencia de enjambre (SAGI). La tesis es que estas estructuras aprovechan mejor el branching y la jerarquia de cache de la CPU que el SIMD masivo de la GPU. El entrenamiento se ejecuta en FP32 nativo sobre AMD Zen 4, con optimizacion mediante AOCL, OpenMP y asignacion de memoria consciente de NUMA, usando SIMD AVX2.

La metodologia se articula en siete pilares declarados: preservacion de precision FP32, arquitecturas cognitivas dispersas, curriculo de desarrollo (lenguaje, logica, transferencia y profundidad), ingesta continua de datos sin truncamiento, optimizacion nativa de hardware, gobernanza termodinamica autorregulada y computo sobre estandares abiertos. El articulo incluye un experimento de precision que reporta una relacion de error FP16/FP32 de 4.850x en la capa 1 y de 23.225x en la capa 50 con matrices ortogonales. No se especifican en el texto disponible el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto en ingles, segun el campo de idioma de la model card.
- Razonamiento y logica: el curriculo de entrenamiento declarado progresa de lenguaje a logica y de ahi a transferencia y profundidad.
- Capacidades de transferencia entre dominios, segun el pilar de curriculo de desarrollo.
- Soporte de tool calling o function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles segun los metadatos.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Investigacion sobre eficiencia de entrenamiento: replicar la metodologia de entrenamiento en CPU con FP32 para comparar la relacion capacidad-coste frente a pipelines en GPU en modelos por debajo de 2.000 millones de parametros.
- Despliegue en entornos sin GPU: ejecutar los modelos en servidores con CPU AMD EPYC o equivalentes con AVX2, util en infraestructuras donde no hay aceleradores disponibles.
- Experimentacion academica de bajo presupuesto: el coste declarado de 1,60 dolares por modelo permite iterar sobre arquitecturas dispersas sin acceso a clústeres de GPU.
- Estudio de arquitecturas alternativas al transformer: emplear las familias MoA, Qemma, SAGI y DiscoverLM como base para investigar enrutamiento disperso y atencion en espacio metrico.
- Evaluacion de precision numerica: reutilizar los experimentos de error FP16 frente a FP32 como referencia para decidir el formato numerico en pipelines de entrenamiento propios.
- Prototipado de modelos de lenguaje en ingles para tareas de generacion de texto y logica simple, dado el curriculo declarado, siempre con validacion previa de calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El articulo solo reporta mediciones de error numerico FP16 frente a FP32 (relacion de 4.850x en la capa 1 y 23.225x en la capa 50), que no constituyen benchmarks de capacidad del modelo.

## Requisitos de hardware

- Entrenamiento declarado en un unico AMD EPYC 9454P (48 nucleos, 96 hilos, precio de referencia 3.450 dolares) a FP32.
- VRAM estimada para inferencia: no disponible; al tratarse de modelos por debajo de 2.000 millones de parametros, la inferencia en CPU con AVX2 es el escenario descrito.
- GPU recomendadas: no disponible; el trabajo no evalua despliegue en GPU.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no disponible; no se documentan formatos de pesos ni recetas de inferencia.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Structure-Over-Scale (MoA, Qemma, SAGI, DiscoverLM) | Menos de 2.000 M por modelo | No disponible | Apache 2.0 | Disperso, entrenado en CPU a FP32 |
| Familia Qwen de menos de 2.000 M | Menos de 2.000 M | No disponible | Apache 2.0 en varias variantes | Transformer denso entrenado en GPU |
| Familia Llama de menos de 2.000 M | Menos de 2.000 M | No disponible | Licencia comunitaria | Transformer denso entrenado en GPU |
| Familia Gemma de menos de 2.000 M | Menos de 2.000 M | No disponible | Gemma Terms of Use | Transformer denso entrenado en GPU/TPU |

La comparacion de rendimiento con estas alternativas no esta disponible porque el trabajo no publica benchmarks de capacidad.

## Limitaciones y advertencias

- La model card disponible esta truncada en la seccion 2 del articulo; no incluye fichas de pesos, configuracion de inferencia ni resultados de evaluacion.
- El propio autor reconoce que no se reclama paridad con modelos frontera entrenados con billones de tokens en miles de GPUs; el alcance se limita a modelos por debajo de 2.000 millones de parametros.
- Los resultados de eficiencia se basan en mediciones del propio autor y no se han replicado de forma independiente en la informacion disponible.
- Solo se declara soporte de ingles, lo que limita su uso en produccion en castellano u otros idiomas.
- Riesgo de alucinacion: no evaluado en la informacion disponible; al ser modelos pequenos, el riesgo es previsiblemente alto en tareas de conocimiento factual.
- Sesgos conocidos: no documentados.
- La licencia Apache 2.0 permite uso comercial, pero la ausencia de benchmarks y de artefactos de inferencia documentados desaconseja su adopcion en produccion sin una evaluacion propia.
- El repositorio registra 0 descargas y 3 likes en el momento de la consulta, lo que indica una adopcion practica muy limitada.

## Enlaces

- Model card en Hugging Face: https://huggingface.co/reaperdoesntknow/Structure-Over-Scale
- DOI del trabajo: https://doi.org/10.57967/hf/8165
- Repositorio o demo adicional: no disponible en la informacion proporcionada.
