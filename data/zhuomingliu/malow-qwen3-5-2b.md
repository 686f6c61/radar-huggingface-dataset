# zhuomingliu/MaLoW-Qwen3.5-2B

## Resumen

MaLoW-Qwen3.5-2B es un checkpoint de inferencia publicado por zhuomingliu para el trabajo "Memory as Weights: Internalizing Long-Term History for Streaming Videos". No es un modelo base autonomo: se trata de un conjunto de modulos de inferencia (adaptadores bajo la tecnica que el autor denomina memory-as-weights) que se cargan sobre Qwen/Qwen3.5-2B, que debe descargarse por separado. El objetivo es dotar a un modelo pequeno de 2B parametros de memoria de largo plazo para video en streaming, internalizando el historial en los pesos en lugar de mantenerlo en un contexto textual creciente.

El modelo resuelve un problema concreto: en tareas de video-text-to-text sobre emisiones continuas, los enfoques habituales acumulan frames o resumenes en el contexto, lo que dispara el coste y degrada la coherencia temporal. MaLoW propone comprimir ese historial en el adaptador, de modo que el modelo pueda responder preguntas sobre eventos pasados ("backward"), en tiempo real ("real-time") y de forma anticipada ("forward") sin reenviar todo el video.

Es relevante por su eficiencia: con unos 170,7 millones de parametros en safetensors y un repo de 0,7 GB, ofrece resultados publicados en OVO-Bench y StreamingBench que el autor reporta como referencia, y se distribuye con licencia Apache-2.0. Esta pensado para investigadores que quieran reproducir el metodo y para desarrolladores que necesiten analitica de video en directo con requisitos de memoria acotados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador memory-as-weights sobre transformer Qwen3.5-2B (no se detalla la arquitectura interna del adaptador) |
| Parametros totales | 170.729.528 (safetensors del repo; el base Qwen3.5-2B se descarga aparte) |
| Parametros activos | no disponible (no es MoE segun la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (pesos y metadatos de inferencia; modelos base y assets de benchmark bajo sus terminos) |
| Formato de pesos | safetensors (con metadatos JSON de configuracion de inferencia) |

## Arquitectura y entrenamiento

El checkpoint se apoya en Qwen/Qwen3.5-2B, un transformer de 2B parametros, y anade modulos de adaptador que implementan el mecanismo "memory as weights": en lugar de almacenar el historial de video como tokens de contexto, el estado de memoria se materializa en pesos del adaptador. El pipeline declarado es video-text-to-text, orientado a video en streaming. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO; esa informacion no esta disponible en el material proporcionado.

La innovacion tecnica destacable es precisamente esa internalizacion del historial de largo plazo, que permite evaluar tareas backward (eventos pasados), real-time (frame actual) y forward (prediccion) sin reenviar el video completo. El repo incluye metadatos JSON con la configuracion de inferencia y debe cargarse a traves del runtime MaLoW, no con un cargador generico de transformers. No se especifican tecnicas adicionales como decodificacion especulativa o attention linear.

## Capacidades

- Comprension de video en streaming y respuesta a preguntas video-texto (pipeline video-text-to-text).
- Razonamiento temporal sobre eventos pasados (tareas backward), presentes (real-time) y futuros (forward).
- Memoria de largo plazo internalizada mediante adaptadores, sin crecimiento lineal del contexto.
- Evaluacion en OVO-Bench y StreamingBench segun los resultados de referencia del autor.
- Capacidades del modelo base Qwen3.5-2B (texto, codigo, matematicas) potencialmente disponibles, aunque no verificadas en esta ficha.
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Capacidades multilingues: no disponible en la informacion.

## Casos de uso

- Analitica de video en directo: procesar una emision continua y responder preguntas sobre lo ocurrido minutos atras sin almacenar todos los frames en contexto, gracias a la memoria internalizada en el adaptador.
- Videovigilancia y monitorizacion: detectar y describir eventos pasados en una camara en streaming y anticipar eventos proximos con las tareas forward del modelo.
- Asistencia en retransmisiones deportivas: generar comentarios en tiempo real y recuperar jugadas anteriores a partir del historial comprimido en pesos.
- Investigacion en memoria de modelos: reproducir el metodo MaLoW sobre Qwen3.5-2B para comparar estrategias de memoria en contexto frente a memoria en pesos.
- Moderacion de contenido en plataformas de video: analizar flujos continuos y consultar eventos previos para decisiones de moderacion con coste de contexto acotado.
- Prototipado en hardware modesto: al ser un adaptador de ~170 M de parametros sobre un base de 2B, permite experimentar con video-texto en GPUs de gama consumer, sujeto a los requisitos del runtime MaLoW.
- Educacion y accesibilidad: describir y resumir clases o charlas grabadas en directo, respondiendo preguntas sobre lo ya expuesto.

## Benchmarks y rendimiento

Resultados de referencia reportados por el autor (porcentaje):

| Benchmark | Metrica | Valor |
|---|---|---|
| OVO-Bench | Backward | 63,08 |
| OVO-Bench | Real-time | 70,14 |
| OVO-Bench | Forward | 49,33 |
| OVO-Bench | Average | 60,85 |
| StreamingBench | Average | 68,82 |
| StreamingBench | Real-time | 80,28 |
| StreamingBench | Omni | 54,3 |
| StreamingBench | Proactive | 54,4 |
| StreamingBench | SQA | 55,6 |

No se proporcionan resultados comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- El repo pesa 0,7 GB e incluye ~170,7 M de parametros en safetensors; hay que sumar el base Qwen3.5-2B descargado aparte.
- VRAM estimada: no disponible de forma oficial; como orientacion, un base de 2B en FP16 ronda los 4-5 GB y en cuantizacion de 4 bits alrededor de 1,5-2 GB, mas el adaptador y el estado de video.
- GPU recomendadas: no especificadas. Por tamano, es plausible en RTX 4090, RTX 3090 y GPUs consumer con 8-16 GB, ademas de A100/H100 para lotes grandes.
- Despliegue: requiere el runtime MaLoW (repositorio dragonlzm/MaLoW); no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque de memoria | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MaLoW-Qwen3.5-2B | ~170,7 M (adaptador) + base 2B | no disponible | Memoria en pesos | Apache-2.0 | Hugging Face + repo MaLoW |
| Qwen/Qwen3.5-2B (base) | 2B | no disponible | Contexto textual estandar | segun Qwen | Hugging Face |
| Otros adaptadores de video en streaming | no disponible | no disponible | Contexto creciente o resumenes | variable | no disponible |

No se dispone de datos de rendimiento de alternativas comparables en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: sin el base Qwen3.5-2B y el runtime MaLoW no funciona; los cargadores genericos de transformers no bastan.
- Resultados de benchmarks reportados por el autor, sin verificacion independiente en la informacion disponible.
- Idiomas soportados no documentados; el comportamiento multilingue no esta garantizado.
- Longitud de contexto y politica de cuantizacion no especificadas; el rendimiento puede degradarse fuera de la configuracion de inferencia registrada en el JSON.
- Riesgo de alucinacion inherente a modelos de 2B, especialmente en preguntas sobre eventos no cubiertos por la memoria internalizada.
- Sesgos: no documentados; heredables del corpus de entrenamiento del base y del adaptador.
- La licencia Apache-2.0 cubre pesos y metadatos, pero el modelo base y los assets de benchmark conservan sus terminos upstream; revisar LICENSE y NOTICE antes de uso comercial.
- Comunidad muy reducida (25 descargas, 0 likes) y fecha de creacion reciente; soporte y mantenimiento no garantizados.

## Enlaces

- Hugging Face: https://huggingface.co/zhuomingliu/MaLoW-Qwen3.5-2B
- Paper: https://arxiv.org/abs/2610.22070
- Repositorio de codigo: https://github.com/dragonlzm/MaLoW
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
