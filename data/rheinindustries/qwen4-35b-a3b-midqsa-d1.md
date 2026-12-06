# RheinIndustries/Qwen4-35B-A3B-MidQSA-D1

## Resumen

Qwen4-35B-A3B-MidQSA-D1 es un adaptador LoRA de tipo PEFT publicado por RheinIndustries sobre el modelo base Qwen/Qwen4-35B-A3B, un transformer de arquitectura Mixture-of-Experts con 35.000 millones de parametros totales. El adaptador no es un modelo autonomo: es un conjunto de pesos de bajo rango (r=16, alpha=32) que solo modifica cuatro capas del tramo medio de la red, concretamente las capas Full QSA en las posiciones {11, 15, 19, 23}. Su tamano es de 3,1 MB y 1,55 millones de parametros entrenables, lo que representa un 0,0044% del total del modelo base.

El objetivo declarado por el autor es experimental y causal: verificar la hipotesis de que los gradientes de las capas Full QSA alcanzan su maximo en la capa 19, con un factor de 5 a 14 veces respecto a otras capas, en seis modalidades evaluadas. El adaptador se entrena sobre datos publicos de correccion gramatical (EuroGEC-Real-12L) y traduccion (EuroMT-Clean-12L), y se presenta como una ablacion controlada frente a otras variantes del mismo estudio (D2, D3) y frente al modelo base (A0).

Es relevante ahora porque ejemplifica una linea de trabajo de bajo coste computacional: modificar quirurgicamente un subconjunto minimo de capas para obtener mejoras medibles en tareas linguisticas sin degradar las capacidades generales del modelo base. La ficha describe el adaptador, no el modelo base, del que no se dispone de especificaciones detalladas en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer MoE Qwen4-35B-A3B |
| Parametros totales | 1,55 M en el adaptador (0,0044% del base de 35B) |
| Parametros activos | no disponible (depende del enrutado MoE del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (entrenado en BF16 puro) |
| Idiomas soportados | no disponible (datos de entrenamiento multilingues europeos) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT) |
| Rango LoRA | r=16, alpha=32 |
| Capas objetivo | Full QSA {11, 15, 19, 23} |
| Tamano del repo | 0,0 GB (3,1 MB de adaptador) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen4-35B-A3B, un modelo Mixture-of-Experts de 35.000 millones de parametros. La innovacion del trabajo no esta en la arquitectura del adaptador, que es un LoRA estandar con rango 16 y alpha 32, sino en la seleccion de capas: solo se entrenan las cuatro capas Full QSA del tramo medio de la red, identificadas como {11, 15, 19, 23}. El autor denomina a esta estrategia "depth-surgical" y la justifica con un estudio previo de colocacion de n-gramas en el que los gradientes de las capas Full QSA alcanzan su maximo en la capa 19, con un factor de 5 a 14 veces respecto a otras capas en seis modalidades.

El entrenamiento se realizo en BF16 puro sobre 4.000 ejemplos emparejados extraidos de los splits publicos de train de los datasets RheinIndustries/EuroGEC-Real-12L y RheinIndustries/EuroMT-Clean-12L, ambos bajo licencia CC BY-SA 4.0. La configuracion fue de 250 pasos con batch de 16. No se menciona uso de RLHF ni DPO; el ajuste es supervisado sobre tareas de correccion gramatical y traduccion. El adaptador se presenta como una ablacion causal dentro de un estudio mayor que incluye las variantes D2 (capas medias mas tardias, 9,34 M de parametros) y D3 (control anti-pico con capas tempranas, 8,56 M de parametros).

## Capacidades

- Correccion gramatical y de estilo (GEC): el adaptador mejora la puntuacion F0.5 en la tarea EuroGEC de 0,3757 (base) a 0,5506, y reduce la tasa de errores de omision (OE) del 36,0% al 6,0%.
- Traduccion automatica multilingue europea: mantiene un rendimiento de 61,62 en MT All y mejora el par EN↔X hasta 73,37 frente a 69,90 del base.
- Retencion de capacidades generales: conserva un 92,5% en la prueba de retencion matematica (frente al 75,0% del base) y alcanza el 100% en la metrica de retencion parentetica.
- Capacidades del modelo base: al ser un adaptador PEFT, hereda las capacidades del Qwen4-35B-A3B subyacente, que no estan detalladas en la informacion disponible.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: orientadas a lenguas europeas segun los datasets de entrenamiento; el listado concreto de idiomas no esta disponible.
- Modo thinking, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Correccion gramatical en produccion editorial: el adaptador reduce la tasa de errores de omision al 6,0% en la tarea EuroGEC, por lo que puede integrarse en pipelines de revision de textos europeos donde se requiera un posprocesado ligero sobre el modelo base sin reentrenar el modelo completo.
- Traduccion automatica asistida para pares de lenguas europeas: con un rendimiento de 73,37 en EN↔X, es adecuado para sistemas de traduccion interna o borradores que luego revise un humano, especialmente en entornos con recursos limitados de GPU.
- Investigacion en interpretabilidad y cirugia de capas: sirve como referencia reproducible para estudiar como afecta el ajuste de un subconjunto minimo de capas (cuatro de decenas) a las metricas de tarea y a la retencion de capacidades, con un coste de almacenamiento de 3,1 MB.
- Despliegue sobre el modelo base en entornos con VRAM ajustada: al ser un adaptador de 3,1 MB, se puede cargar y descargar dinamicamente sobre una instancia del modelo base compartida, permitiendo especializar el mismo backbone para distintas tareas linguisticas sin duplicar pesos.
- Evaluacion de estrategias de PEFT en produccion: util para comparar el compromiso entre tamano del adaptador (1,55 M) y ganancia de tarea (F0.5 de 0,5506) frente a alternativas mayores como D2 (9,34 M, F0.5 de 0,5735) y decidir el punto de operacion.
- Filtrado y normalizacion de corpus multilingues: la mejora en la tasa de omision y la retencion del 92,5% en matematicas lo hacen apto para limpiar y normalizar grandes volumenes de texto europeo antes de usarlos en otros entrenamientos.
- Ablacion controlada en publicaciones cientificas: el adaptador D1 esta disenado explicitamente como brazo causal frente a D2 y D3, por lo que sirve para replicar el estudio de colocacion de n-gramas y validar la hipotesis del pico de gradiente en la capa 19.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre un split publico emparejado de 4.000 filas, en BF16 puro. La columna de retencion matematica muestra el valor principal y, entre parentesis, el valor parentetico.

| Brazo | Capas entrenables | Parametros | EuroGEC F0.5 ↑ | OE ↓ | MT All ↑ | MT EN↔X ↑ | Retencion (Math) ↑ |
|---|---|---:|---:|---:|---:|---:|---:|
| A0 (base) | Ninguna | 0,00 M | 0,3757 | 36,0% | 61,91 | 69,90 | 75,0% (70%) |
| D1 (este adaptador) | Mid-QSA {11,15,19,23} | 1,55 M (3,1 MB) | 0,5506 | 6,0% | 61,62 | 73,37 | 92,5% (100%) |
| D2 | Mid-QSA + Late-Shared/Rtr {28..39} | 9,34 M (18 MB) | 0,5735 | 8,0% | 61,82 | 72,66 | 97,5% (100%) |
| D3 (control anti-pico) | Early-QSA {3,7} + Early-Shared {0..11} | 8,56 M | 0,5478 | 10,0% | 59,96 | 67,55 (-5,82) | 92,5% (70%) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- El adaptador en si ocupa 3,1 MB, pero requiere cargar el modelo base Qwen4-35B-A3B en memoria para funcionar.
- VRAM estimada para inferencia: depende del modelo base de 35B. En BF16, un modelo de 35B requiere aproximadamente 70 GB solo para pesos, mas overhead de activaciones y cache KV; no disponible el dato exacto para este modelo.
- GPU recomendadas: para el modelo base en BF16, GPUs de 80 GB como A100 o H100; el adaptador puede cargarse sobre una instancia ya desplegada del base.
- Cabe en consumer GPU: el adaptador por si solo si (3,1 MB), pero el modelo base completo no cabe en GPUs de consumo de 24 GB en BF16; seria necesario cuantizar el base, opcion no documentada en la informacion disponible.
- Opciones de despliegue: la model card muestra uso con transformers y peft (PeftModel.from_pretrained). No se documentan opciones con vLLM, llama.cpp, Ollama o TGI para este adaptador.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

Comparativa con las variantes del mismo estudio y el modelo base, todos sobre Qwen4-35B-A3B:

| Modelo | Parametros adaptador | Capas | EuroGEC F0.5 | MT EN↔X | Retencion Math | Licencia |
|---|---:|---|---:|---:|---:|---|
| A0 (base) | 0 | ninguna | 0,3757 | 69,90 | 75,0% | Apache 2.0 |
| D1 (este) | 1,55 M | 4 | 0,5506 | 73,37 | 92,5% | Apache 2.0 |
| D2 | 9,34 M | 12 | 0,5735 | 72,66 | 97,5% | Apache 2.0 |
| D3 | 8,56 M | 13 | 0,5478 | 67,55 | 92,5% | Apache 2.0 |

Frente a modelos de correccion gramatical de proposito general, no se dispone de comparaciones en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador no es un modelo autonomo: requiere descargar y cargar el modelo base Qwen4-35B-A3B, con el coste de VRAM asociado (aproximadamente 70 GB en BF16).
- Los benchmarks publicados son del propio autor, sobre un split de 4.000 filas, y no han sido replicados de forma independiente.
- El adaptador solo modifica cuatro capas; su efecto esta acotado a las tareas de entrenamiento (GEC y traduccion europea) y no se documenta su comportamiento en otras tareas.
- La retencion de capacidades generales se mide con una unica prueba de matematicas; no hay evaluacion de otros dominios como codigo o razonamiento.
- Riesgo de alucinacion: no evaluado en la informacion disponible.
- Sesgos conocidos: no documentados; los datasets de entrenamiento son multilingues europeos y pueden introducir sesgos de dominio y de lengua.
- La lista concreta de idiomas soportados no esta disponible; el entrenamiento se limita a los pares y lenguas presentes en EuroGEC-Real-12L y EuroMT-Clean-12L.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.
- Licencia Apache 2.0 en el adaptador, pero los datasets de entrenamiento son CC BY-SA 4.0; conviene revisar la compatibilidad para uso comercial derivado de los datos.
- No se documentan opciones de cuantizacion ni despliegue en vLLM, llama.cpp u Ollama.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RheinIndustries/Qwen4-35B-A3B-MidQSA-D1
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante D2: https://huggingface.co/RheinIndustries/Qwen4-35B-A3B-DepthSurgical-D2
- Companero de produccion (EuroGEC-QSA): https://huggingface.co/RheinIndustries/Qwen4-35B-A3B-EuroGEC-QSA
- Informe visual interactivo: https://huggingface.co/spaces/RheinIndustries/qwen4-ngram-placement-study
- Codigo y benchmarks: https://github.com/Rhein-Industries/qwen4-ngram-placement-study
- Dataset EuroGEC-Real-12L: https://huggingface.co/datasets/RheinIndustries/EuroGEC-Real-12L
- Dataset EuroMT-Clean-12L: https://huggingface.co/datasets/RheinIndustries/EuroMT-Clean-12L
