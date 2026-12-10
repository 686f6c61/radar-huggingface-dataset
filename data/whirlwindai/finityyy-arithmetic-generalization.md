# WhirlwindAI/FINITYYY.Arithmetic-Generalization

## Resumen

FINITYYY.Arithmetic-Generalization es un modelo de lenguaje de pequeno tamano (9,4 millones de parametros) publicado por WhirlwindAI bajo licencia Apache 2.0. La model card lo presenta como un experimento centrado en la generalizacion aritmetica, con objetivos declarados de rendimiento en tareas de aritmetica (Arith3, Arith4) y en benchmarks de sentido comun (HellaSwag, PIQA). Su relevancia no reside en competir con modelos de gran escala, sino en servir como banco de pruebas controlado para estudiar hasta que punto una red de muy pocos parametros puede aprender a generalizar operaciones aritmeticas en lugar de memorizarlas.

El modelo se publica con fecha de lanzamiento prevista para el 11 o 12 de diciembre de 2026, lo que indica que la model card describe objetivos de entrenamiento mas que resultados consolidados. La informacion disponible es muy escasa: no se documentan arquitectura, datos de entrenamiento, tokenizador ni proceso de alineacion. Cualquier evaluacion practica debe tratarse como preliminar.

Por su escala (9,4M de parametros) encaja en la categoria de modelos de investigacion para entornos con recursos muy limitados, formacion y experimentacion academica. No esta pensado para despliegues de produccion con cargas reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 9,4M |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura interna del modelo (tipo de transformer, numero de capas, dimensiones ocultas, mecanismo de atencion ni tokenizador). La unica referencia estructural es el recuento de 9,4 millones de parametros, coherente con un transformer de pocas capas o con un modelo de investigacion de escala reducida.

Tampoco se documentan los datos de entrenamiento: no se indica el numero de tokens, la composicion del corpus, si hubo entrenamiento supervisado, RLHF o DPO, ni si se aplicaron tecnicas como decodificacion especulativa o atencion lineal. La model card solo declara objetivos de rendimiento (Arith3 99,9%, Arith4 75,0%, HellaSwag >35%, PIQA >60%), sin especificar el protocolo de evaluacion ni los resultados obtenidos.

## Capacidades

- Generacion de texto: no confirmada de forma explicita en la documentacion disponible.
- Razonamiento aritmetico: el eje declarado del modelo; se fijan objetivos para Arith3 y Arith4, aunque no se detalla el formato de las tareas.
- Evaluacion en sentido comun: se declaran objetivos para HellaSwag y PIQA.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Investigacion sobre generalizacion aritmetica: usar el modelo como sujeto de experimentos controlados para medir si aprende reglas aritmeticas o memoriza ejemplos, aprovechando su tamano reducido para entrenar y evaluar muchas variantes.
- Docencia y divulgacion: ilustrar en cursos de aprendizaje automatico el comportamiento de un transformer de 9,4M de parametros en tareas de aritmetica y sentido comun, con coste computacional minimo.
- Pruebas de pipelines de evaluacion: integrar el modelo en un arnes de benchmarks (HellaSwag, PIQA, conjuntos aritmeticos propios) para validar la infraestructura de evaluacion antes de escalar a modelos mayores.
- Ablaciones de tokenizacion y datos: al ser pequeno, permite iterar rapidamente sobre corpus sinteticos de aritmetica y medir el efecto en los objetivos Arith3 y Arith4.
- Prototipado en entornos sin GPU: su huella de memoria es minima, por lo que puede ejecutarse en CPU para demos y pruebas de integracion.
- Referencia base en estudios de escalado: comparar su rendimiento con modelos mayores en las mismas tareas aritmeticas para analizar curvas de escalado.

## Benchmarks y rendimiento

La model card solo declara objetivos, no resultados medidos. No se han publicado resultados de benchmarks en la informacion disponible.

| Benchmark | Objetivo declarado | Resultado publicado |
|---|---|---|
| Arith3 | 99,9% | no disponible |
| Arith4 | 75,0% (objetivo optimo >95,0%) | no disponible |
| HellaSwag | >35% | no disponible |
| PIQA | >60% | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB en fp32 (9,4M de parametros ocupan unos 38 MB en fp32 y unos 19 MB en fp16), sin contar el tokenizador ni el runtime.
- GPU recomendadas: cualquier GPU consumer; el modelo cabe holgadamente en GTX 1060, RTX 3060, RTX 4090 o superiores. Tambien es viable en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna e incluso en sistemas embebidos.
- Opciones de despliegue: llama.cpp, Ollama o Transformers de Hugging Face, siempre que se confirme el formato de pesos (no disponible). vLLM y TGI estan pensados para modelos mayores y su utilidad aqui es marginal.
- Latencia y throughput: no disponibles; a esta escala se espera una latencia muy baja en CPU y GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo, por lo que la comparativa se limita a parametros y licencia.

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| FINITYYY.Arithmetic-Generalization | 9,4M | no disponible | Apache 2.0 | Objetivos aritmeticos declarados, sin resultados publicados |
| Modelos tipo TinyLlama | ~1,1B | 2K-4K tokens (segun variante) | Apache 2.0 | Escala muy superior; no comparable en coste |
| Modelos tipo GPT-2 small | 124M | 1K tokens | MIT | Referencia clasica de investigacion; ~13x mas parametros |
| Modelos tipo Pythia-14M | 14M | 2K tokens | Apache 2.0 | Escala cercana; pensado para estudios de interpretabilidad |

La comparacion de rendimiento con estas alternativas no es posible con la informacion disponible.

## Limitaciones y advertencias

- Ausencia total de documentacion tecnica: sin arquitectura, datos ni tokenizador publicados, es imposible reproducir el entrenamiento o auditar el modelo.
- Objetivos no verificados: las cifras de Arith3, Arith4, HellaSwag y PIQA son metas declaradas, no resultados medidos; no deben citarse como rendimiento real.
- Riesgo de alucinacion: con 9,4M de parametros, la capacidad de generar texto factual coherente es muy limitada; no es apto para tareas de conocimiento general.
- Idiomas: no se declara ningun idioma soportado; el soporte multilingue es improbable.
- Contexto: se desconoce la ventana de contexto, lo que impide planificar usos con entradas largas.
- Uso comercial: la licencia Apache 2.0 lo permite, pero la falta de documentacion y de garantias de calidad desaconseja su uso en produccion.
- Fecha de publicacion futura (diciembre de 2026): la model card puede describir un modelo en desarrollo y cambiar sin aviso.
- Sin Senales de adopcion: cero descargas y cero likes en el momento de la consulta, sin comunidad ni soporte asociado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WhirlwindAI/FINITYYY.Arithmetic-Generalization
- Paper, blog, repositorio o demo: no disponible
