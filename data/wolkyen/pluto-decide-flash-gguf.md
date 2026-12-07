# Wolkyen/Pluto-Decide-Flash-GGUF

## Resumen

Pluto Decide Flash es una familia de cuantizaciones GGUF ultracompactas del modelo Pluto Decide, un ajuste fino (finetune) desarrollado por Wolkyen sobre la base LiquidAI/LFM3-1.7B. Su proposito no es la generacion de texto abierta, sino la toma de decisiones cerrada entre 2 y 5 opciones (tareas `choice`, `noul` y `score`) mediante la lectura directa de los logits de los codigos de respuesta `A`-`E` en una sola pasada. Esto lo convierte en un clasificador-decisor determinista de un solo token, con una huella de memoria de aproximadamente 0,9 a 1,1 GB en RAM o VRAM.

El modelo parte de la arquitectura LFM3 de LiquidAI con 1.728.801.600 parametros totales y esta orientado exclusivamente al idioma ingles. La linea Flash prioriza velocidad y minimo consumo de memoria sobre precision: la variante IQ3_XS alcanza un 87,50% de acierto global en el benchmark multi-tema publicado por el autor, mientras que IQ2_XS baja al 76,67% e IQ1_M al 59,17%. Las velocidades de decodificacion en una RTX 3060 oscilan entre 200 y 238 tok/s, con prefill por encima de 6.900 tok/s.

Su relevancia practica reside en el nicho: routers de decisiones, clasificadores de intencion y selectores de herramienta que necesitan latencia minima y determinismo, ejecutables en hardware muy modesto. La licencia lfm1.0 (marcada como "other") condiciona el uso comercial, por lo que conviene revisar sus terminos antes de desplegarlo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base LiquidAI/LFM3-1.7B), ajustada como decisor de clasificacion |
| Parametros totales | 1.728.801.600 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (evaluado con `-c 1024` en los benchmarks) |
| Tipos de cuantizacion | IQ3_XS, IQ2_XS, IQ1_M (linea Flash); la release completa incluye BF16, F16, Q8_0, Q4_K_M, Q4_0, NVFP4, IQ3_M, IQ3_XS |
| Idiomas soportados | en (ingles) |
| Licencia | lfm1.0 (marcada como "other" en Hugging Face) |
| Formato de pesos | GGUF (con imatrix compartida `Pluto-Decide.imatrix`) |

## Arquitectura y entrenamiento

El modelo se construye sobre LiquidAI/LFM3-1.7B mediante un finetune orientado a la toma de decisiones. La innovacion central no esta en la arquitectura base, sino en el mecanismo de inferencia: en lugar de generar texto libre, el modelo lee los logits de los codigos de respuesta `A`-`E` en una unica pasada y selecciona la opcion ganadora, produciendo una generacion determinista de un solo token. Este diseno elimina la variabilidad de la decodificacion autoregresiva y reduce el coste computacional al minimo.

Las cuantizaciones de la linea Flash se generan con una matriz de importancia compartida (`Pluto-Decide.imatrix`) que guia la asignacion de bits en las variantes IQ. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en la informacion proporcionada. El autor documenta la evaluacion sobre 120 preguntas reservadas (`seed=42`, balanceadas entre A-E) extraidas de `tau/commonsense_qa`, `allenai/ai2_arc` (ARC-Challenge) y `fancyzhx/dbpedia_14`.

## Capacidades

- Decision cerrada entre 2 y 5 opciones mediante lectura de logits de los codigos `A`-`E` en una sola pasada.
- Tareas compatibles con `pplx-decider`: `choice`, `noul` y `score`.
- Clasificacion de texto por tema (100% en Topic Classification para IQ3_XS e IQ2_XS).
- Razonamiento de sentido comun y preguntas de ciencia a nivel de seleccion multiple (Commonsense QA y ARC-Challenge).
- Generacion determinista de un solo token, sin muestreo estocastico.
- No soporta generacion de texto abierta, tool calling, agentes multi-paso ni capacidades multimodales segun la informacion disponible.
- Soporte multilingue limitado al ingles.

## Casos de uso

- Enrutado de decisiones en pipelines: seleccionar entre 2 y 5 ramas de procesamiento (por ejemplo, que cola, que modelo o que accion aplicar) leyendo el codigo `A`-`E` en una sola pasada, con latencia de decodificacion de unos 200 tok/s en una RTX 3060.
- Clasificacion de intencion en asistentes conversacionales: mapear la consulta del usuario a una de las opciones predefinidas de intencion, aprovechando el 100% de acierto en Topic Classification de las variantes IQ3_XS e IQ2_XS.
- Seleccion de herramienta (tool routing): decidir cual de un conjunto cerrado de funciones invocar, dado que el modelo esta disenado para eleccion cerrada y determinista y no para generar llamadas libres.
- Moderacion y triaje de contenido: clasificar entradas en categorias discretas (permitir, revisar, bloquear) con un modelo de menos de 1,1 GB que cabe en entornos con recursos muy limitados.
- Despliegue en el borde o en contenedores pequenos: la variante IQ1_M (~0,9 GB) permite ejecutar el decisor en CPU o GPU de gama baja dentro de un servicio con memoria restringida.
- Evaluacion automatica de respuestas de seleccion multiple: puntuar opciones `A`-`E` en bancos de preguntas tipo ARC o Commonsense QA usando la tarea `score`.
- Filtrado previo en sistemas RAG: decidir si una consulta requiere recuperacion o puede responderse directamente, entre opciones discretas, antes de invocar un modelo mayor.

## Benchmarks y rendimiento

Precision (%) sobre 120 preguntas reservadas, por tema y numero de opciones:

| Modelo | Global (120) | Commonsense (40) | Science QA (40) | Topic Class. (40) | 2 opciones (30) | 3 opciones (30) | 4 opciones (30) | 5 opciones (30) |
|---|---|---|---|---|---|---|---|---|
| Pluto-Decide-Flash_IQ3_XS | 87,50% | 87,50% | 75,00% | 100,00% | 96,67% | 93,33% | 86,67% | 73,33% |
| Pluto-Decide-Flash_IQ2_XS | 76,67% | 67,50% | 62,50% | 100,00% | 83,33% | 76,67% | 83,33% | 63,33% |
| Pluto-Decide-Flash_IQ1_M | 59,17% | 55,00% | 37,50% | 85,00% | 66,67% | 66,67% | 56,67% | 46,67% |
| Pluto-Decide BF16 Safetensors | 85,00% | 80,00% | 80,00% | 95,00% | 80,00% | 86,67% | 83,33% | 90,00% |
| Pluto-Decide IQ3_XS | 89,17% | 87,50% | 80,00% | 100,00% | 96,67% | 93,33% | 86,67% | 80,00% |

Velocidad en NVIDIA GeForce RTX 3060 (12 GB), `llama-bench`:

| Modelo | Prefill pp512 (tok/s) | Prefill pp128 (tok/s) | Generacion tg128 (tok/s) | Generacion tg32 (tok/s) |
|---|---|---|---|---|
| Pluto-Decide-Flash_IQ3_XS | 8181,23 | 6484,06 | 212,72 | 208,86 |
| Pluto-Decide-Flash_IQ2_XS | 6961,58 | 5489,16 | 200,67 | 197,24 |
| Pluto-Decide-Flash_IQ1_M | 6902,32 | 4000,41 | 237,75 | 232,56 |
| Pluto-Decide-Q8_0 | 9070,97 | 6589,12 | 153,96 | 151,78 |
| Pluto-Decide-Q4_0 | 8518,36 | 6736,90 | 241,67 | 236,79 |

## Requisitos de hardware

- VRAM/RAM estimada: IQ3_XS ~1,1 GB; IQ2_XS ~1,0 GB; IQ1_M ~0,9 GB.
- GPU recomendada para las cifras publicadas: NVIDIA GeForce RTX 3060 (12 GB VRAM); cabe holgadamente en cualquier GPU consumer con 2 GB o mas.
- Tambien ejecutable en CPU, dado el tamano inferior a 1,1 GB.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama y cualquier runtime compatible con GGUF; el autor documenta flags `-ngl 99 -fa on -ctk q8_0 -ctv q8_0 -c 1024`.
- Rendimiento medido: prefill de 6.900 a 8.181 tok/s y decodificacion de 200 a 238 tok/s en RTX 3060 para la linea Flash.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision global | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pluto-Decide-Flash_IQ3_XS | 1,73 B | no disponible | 87,50% | lfm1.0 | GGUF en HF |
| Pluto-Decide IQ3_XS (linea principal) | 1,73 B | no disponible | 89,17% | lfm1.0 | GGUF en HF |
| Pluto-Decide BF16 Safetensors | 1,73 B | no disponible | 85,00% | lfm1.0 | Safetensors en HF |

No se dispone de datos de benchmarks de modelos externos comparables en la informacion proporcionada; la comparativa se limita a las variantes de la misma release.

## Limitaciones y advertencias

- El modelo no genera texto libre: solo emite una eleccion entre opciones predefinidas; usarlo fuera de ese esquema produce resultados invalidos.
- La precision cae con el numero de opciones: IQ3_XS baja del 96,67% con 2 opciones al 73,33% con 5; IQ1_M cae al 46,67% con 5 opciones.
- La cuantizacion agresiva degrada la precision de forma notable: IQ1_M pierde casi 28 puntos globales frente a IQ3_XS.
- Idioma limitado al ingles; no se garantiza comportamiento en castellano.
- Licencia lfm1.0 marcada como "other": es imprescindible revisar los terminos antes de cualquier uso comercial.
- Riesgo de sesgo y alucinacion inherente al modelo base LFM3-1.7B; no se documentan evaluaciones de sesgo en la informacion disponible.
- No se documentan capacidades de tool calling, agentes ni multimodalidad; no deben asumirse.
- El contexto maximo no esta declarado; los benchmarks usan `-c 1024`, por lo que no hay garantia de rendimiento con entradas mas largas.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/Wolkyen/Pluto-Decide-Flash-GGUF
- Repositorio principal BF16 Safetensors: https://huggingface.co/Wolkyen/Pluto-Decide
- Repositorio GGUF principal: https://huggingface.co/Wolkyen/Pluto-Decide-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Sitio del autor: https://wolkyen.com
- Licencia: LICENSE (incluida en el repositorio de Hugging Face)
