# ProprietaryLegal/Muse-Glimmer-1.5-30B-Megaspeed-Honeypot-NVFP4

## Resumen

Muse-Glimmer-1.5-30B-Megaspeed-Honeypot-NVFP4 es una cuantizacion de 4 bits en formato NVFP4 del modelo multimodal Muse-Glimmer-1.5-30B de meta-models, publicada por el usuario ProprietaryLegal (PLI Labs) bajo licencia Apache 2.0. El modelo base tiene 30.000 millones de parametros y se distribuye aqui con un peso de repositorio de 17,4 GB, aproximadamente un 70 % menos que los 59,6 GB del original en 16 bits. La cuantizacion se ha disenado especificamente para ejecutarse en GPUs Tesla V100 (arquitectura Volta) sin activaciones de 4 bits, un escenario en el que el release oficial de Meta no funciona.

El problema que aborda es la perdida de fidelidad tipica de las cuantizaciones de 4 bits. Segun las mediciones del autor sobre 139 filas de 2.048 tokens, esta version queda de media un 36,9 % mas cerca del original en 16 bits que el release NVFP4 oficial de Meta, medido como divergencia KL media del siguiente token (0,0212 frente a 0,0336). En un conjunto de 4.750 preguntas publicas obtiene un 91,4 % de aciertos, frente al 91,8 % de Meta y el 92,3 % del modelo en 16 bits.

Su relevancia actual es doble: por un lado demuestra que la cuantizacion NVFP4 sin activaciones de 4 bits es viable en hardware Volta, donde los kernels estandar no estan soportados; por otro, el autor publica un motor de inferencia propio en Rust y CUDA para V100, lo que convierte al modelo en una opcion practica para despliegues con GPUs de generacion anterior. El nombre incluye "Honeypot", que conviene tratar como una senal de cautela y no como una caracteristica tecnica documentada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 30.000 millones (segun el nombre del modelo; el recuento de parametros del repo no esta verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la model card menciona lecturas de 30.000 tokens en pruebas de rendimiento, sin declarar ventana maxima) |
| Tipos de cuantizacion | NVFP4, 4 bits, sin activaciones de 4 bits; tambien etiquetado como 8-bit y modelopt |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base ni sobre su proceso de entrenamiento: el material disponible no describe tipo de transformer, numero de capas, mecanismos de atencion, volumen de tokens, composicion del dataset ni si hubo RLHF o DPO. Tampoco se detalla la tecnica de cuantizacion empleada por el autor mas alla de que usa NVFP4 y de que evita activaciones de 4 bits para poder ejecutarse en Tesla V100.

La metodologia de evaluacion de la cuantizacion si esta documentada: se compararon 139 filas de 2.048 tokens (textos publicos y respuestas del original a preguntas publicas) frente al modelo en 16 bits, con un intervalo bootstrap del 95 % de 35,5 a 38,3 % de reduccion en divergencia KL. La receta de cuantizacion se selecciono sobre otros 135 conjuntos distintos, por lo que las filas de evaluacion no participaron en su eleccion. El desglose por tipo de texto muestra mejoras de entre el 32 % y el 56 %, con el mayor margen en llamadas a herramientas (de 0,0127 a 0,0056) y el menor en respuestas de codigo (de 0,0165 a 0,0112).

## Capacidades

- Generacion de texto y razonamiento, con resultados notables en GPQA Diamond (86,4 %) y MMLU-Pro (84,3 %) segun el autor.
- Generacion de codigo en varios lenguajes evaluada en HumanEval, HumanEval+, MBPP y MBPP+.
- Razonamiento matematico, con GSM8K en el 97,3 % y MATH-500 en el 99,4 %.
- Capacidad multimodal de entrada: el pipeline declarado es image-text-to-text, aunque no se detallan las tareas de vision concretas soportadas.
- Llamadas a herramientas: la cuantizacion mide especificamente la fidelidad en texto de tool calls y obtiene la mayor mejora relativa en esa categoria.
- Cumplimiento de instrucciones, con IFEval en el 91,7 %.
- Dominio juridico, con LegalBench en el 78,4 %.
- Capacidades multilingues: no disponibles.
- No se documenta modo de razonamiento extendido, entrada de audio ni soporte de agentes multi-paso.

## Casos de uso

- Despliegue en clústeres con Tesla V100: es el caso principal, ya que el modelo esta cuantizado para funcionar en Volta sin activaciones de 4 bits y el autor ofrece un motor especifico en Rust y CUDA. Permite reutilizar hardware de generacion anterior sin sustituirlo.
- Asistencia en codigo dentro de un IDE o pipeline: con un 97,0 % en HumanEval y 95,2 % en MBPP, el modelo es adecuado para autocompletado, generacion de tests y revisiones. La variante cuantizada reduce a un tercio el espacio de pesos frente al original, lo que facilita tener varias instancias servidas.
- Razonamiento matematico y cuantitativo: el 97,3 % en GSM8K y el 99,4 % en MATH-500 lo hacen util para tutoria automatica, validacion de problemas y generacion de explicaciones paso a paso con verificacion posterior.
- Automatizacion con llamadas a herramientas: al ser la categoria donde la cuantizacion conserva mejor la fidelidad (0,0056 de divergencia KL frente a 0,0127 de Meta), es una opcion razonable para agentes que emiten JSON estructurado hacia APIs externas.
- Analisis documental con entrada de imagen: al declarar el pipeline image-text-to-text, permite extraer y resumir informacion de documentos escaneados o capturas, siempre que se valide previamente el comportamiento real de la rama de vision.
- Apoyo en tareas juridicas: con un 78,4 % en LegalBench, puede usarse para triaje de consultas, clasificacion de clausulas o borradores preliminares, con revision humana obligatoria dado el riesgo de error.
- Evaluacion de cuantizaciones en investigacion: la model card aporta datos reproducibles de distancia KL por categoria de texto y comparacion con otras cuantizaciones, lo que sirve como referencia metodologica para medir perdida de fidelidad.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados). La tabla compara el modelo cuantizado con el release NVFP4 oficial de Meta y con el original en 16 bits sobre el mismo conjunto:

| Conjunto | Preguntas | Original 16 bits | NVFP4 de Meta | Este modelo | Intervalo 95 % |
|---|---:|---:|---:|---:|---|
| HumanEval | 164 | 97,0 | 98,8 | 97,0 | 93,1 a 98,7 |
| HumanEval+ | 164 | 93,9 | 95,1 | 93,3 | 88,4 a 96,2 |
| MBPP | 378 | 96,0 | 95,0 | 95,2 | 92,6 a 97,0 |
| MBPP+ | 378 | 78,8 | 78,0 | 78,8 | 74,4 a 82,7 |
| GSM8K | 1.319 | 97,4 | 97,3 | 97,3 | 96,3 a 98,1 |
| MATH-500 | 500 | 99,8 | 99 | 99,4 | no disponible |
| MMLU-Pro | no disponible | no disponible | no disponible | 84,3 | no disponible |
| LegalBench | no disponible | no disponible | no disponible | 78,4 | no disponible |
| IFEval | no disponible | no disponible | no disponible | 91,7 | no disponible |
| GPQA Diamond | no disponible | no disponible | no disponible | 86,4 | no disponible |

Agregado sobre 4.750 preguntas, el autor reporta un 91,4 % de aciertos para este modelo, un 91,8 % para el NVFP4 de Meta y un 92,3 % para el original en 16 bits. La diferencia entre ambos modelos de 4 bits no se considera significativa (p = 0,29), mientras que la diferencia frente al original si lo es (p < 0,01).

Metricas de fidelidad frente al original (divergencia KL media del siguiente token, 0 = identico):

| Metrica | Este modelo | NVFP4 de Meta | Xylolabs NVFP4 (21,4 GB) |
|---|---:|---:|---:|
| KL media global | 0,0212 | 0,0336 | 0,0312 |
| Mismo token mas probable | 95,5 % | 94,3 % | no disponible |

Desglose por tipo de texto (KL de Meta frente a este modelo): chat 0,0477 frente a 0,0290; opiniones judiciales 0,0425 frente a 0,0262; respuestas juridicas 0,0403 frente a 0,0252; enciclopedias 0,0351 frente a 0,0224; codigo 0,0284 frente a 0,0187; respuestas de codigo 0,0165 frente a 0,0112; llamadas a herramientas 0,0127 frente a 0,0056; razonamiento 0,0126 frente a 0,0083.

## Requisitos de hardware

- Los pesos ocupan 17,4 GB en el repositorio, por lo que la inferencia requiere mas de 17,4 GB de memoria de GPU, mas la memoria de trabajo y la cache KV. En una Tesla V100 de 16 GB no caben; en la V100 de 32 GB si.
- GPU objetivo declarada: Tesla V100 con su motor V100 Megaspeed Honeypot, que es la razon de ser de esta cuantizacion.
- Las GPU consumer no son el objetivo: las tarjetas con menos de 24 GB no pueden alojar los pesos, y el soporte NVFP4 de los drivers y kernels actuales esta orientado a arquitecturas Blackwell.
- El release oficial de Meta con activaciones de 4 bits esta pensado para tarjetas Blackwell; el autor no ha comparado directamente ambos modelos en ese hardware.
- Opciones de despliegue: motor V100 Megaspeed Honeypot (Rust y CUDA, gratuito en GitHub). No se indica compatibilidad con vLLM, TGI, llama.cpp ni Ollama.
- Rendimiento declarado en una unica V100: 144 tokens/s generando codigo (frente a 135 del NVFP4 de Meta en el mismo hardware) y 1.315 tokens/s leyendo una entrada de 30.000 tokens (1.316 en el de Meta). El original en 16 bits no cabe en la GPU.
- Latencia no disponible de forma explicita; puede derivarse aproximadamente del throughput anterior.

## Comparativa con modelos similares

| Modelo | Parametros | Peso en disco | Contexto | Licencia | Nota |
|---|---|---:|---|---|---|
| Este modelo (PLI Labs) | 30.000 millones | 17,4 GB | no disponible | Apache 2.0 | 91,4 % en 4.750 preguntas, KL 0,0212 |
| Muse-Glimmer-1.5-30B-NVFP4 de meta-models | 30.000 millones | 17,4 GB | no disponible | no disponible | 91,8 %, KL 0,0336; requiere Blackwell |
| Muse-Glimmer-1.5-30B (16 bits) | 30.000 millones | 59,6 GB | no disponible | no disponible | 92,3 %, KL 0 |
| Xylolabs Muse-Glimmer-1.5-30B-NVFP4 | 30.000 millones | 21,4 GB | no disponible | no disponible | KL 0,0312 en el mismo conjunto |

## Limitaciones y advertencias

- Los benchmarks y las mediciones de fidelidad estan declarados por el autor y marcados como no verificados; no hay evaluacion independiente disponible.
- El autor reconoce que la mayor fidelidad token a token no se traduce en mejores puntuaciones en tests publicos: la diferencia de 16 preguntas frente al NVFP4 de Meta es atribuible al azar (p = 0,29).
- No hay informacion sobre sesgos, idiomas soportados ni comportamiento fuera del ingles.
- No se documenta la arquitectura del modelo base, por lo que no se pueden evaluar riesgos derivados de su diseno (atencion, contexto efectivo, mecanismos de memoria).
- La licencia Apache 2.0 del repositorio cubre la cuantizacion, pero no consta la licencia del modelo base subyacente; conviene verificarla antes de un uso comercial.
- El nombre del repositorio contiene "Honeypot" y el perfil del autor es de origen comercial, con cero descargas y cero likes en el momento de la consulta. Unico enlace de origen y sin comunidad de validacion.
- Requiere un motor de inferencia especifico mantenido por el propio autor; no hay evidencia de soporte en herramientas de despliegue extendidas.
- El soporte del pipeline image-text-to-text no viene acompanado de resultados de evaluacion en tareas de vision, por lo que su calidad multimodal es desconocida.
- La cuantizacion a 4 bits implica perdida de fidelidad medible (KL 0,0212), con mayor impacto en textos de chat y dominio juridico.

## Enlaces

- Hugging Face: https://huggingface.co/ProprietaryLegal/Muse-Glimmer-1.5-30B-Megaspeed-Honeypot-NVFP4
- Motor de inferencia: https://github.com/ProprietaryLegal/V100-MegaSpeed-Honeypot-Engine
- Web del autor: https://proprietarylegal.com/labs.html
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Release NVFP4 oficial: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4
- Cuantizacion alternativa de Xylolabs: https://huggingface.co/Xylolabs/Muse-Glimmer-1.5-30B-NVFP4
- Articulos citados en las etiquetas: arXiv 2505.22988, arXiv 2608.28113, arXiv 2606.07618, arXiv 2210.17323
