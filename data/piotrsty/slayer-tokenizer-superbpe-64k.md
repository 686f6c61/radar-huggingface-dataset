# PiotrSty/slayer-tokenizer-superbpe-64k

## Resumen

Slayer Tokenizer SuperBPE-64k es un tokenizador de nivel de byte desarrollado por PiotrSty, publicado bajo licencia Apache-2.0 y orientado a un uso bilingue polaco-ingles con presencia de codigo y JSON de agentes. No es un modelo de lenguaje, sino el componente de tokenizacion que se situaria por delante de un modelo transformer; su interes radica en la receta de construccion en dos etapas y en las metricas de compresion reportadas sobre un corpus de evaluacion held-out.

La receta combina una primera fase de BPE byte-level con normalizacion NFC y un patron regex heredado de cl100k (51 456 tokens) y una segunda fase SuperBPE con maxlen=32 y max_sym=8 que anade 12 288 tokens hasta un vocabulario de 63 744 entradas. El objetivo declarado por el autor es ofrecer un vocabulario pequeno con alta compresion, pensado para comparaciones controladas entre vocabularios de tamano similar.

El autor es explicito sobre el compromiso: la fertility (tokens por palabra) es de 1,29 en polaco y 1,05 en ingles, pero el BPB downstream medido con una sonda tiny-LM es de 2,10 en polaco y 2,05 en ingles, peor que la variante de 256k del mismo autor (BPB 1,95). La relevancia actual es acotada: sirve como referencia metodologica para quien disene tokenizadores multilingues y quiera cuantificar la separacion entre compresion y calidad downstream.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizador BPE byte-level en dos etapas (BPE + SuperBPE) |
| Parametros totales | no disponible (no es un modelo neuronal) |
| Parametros activos | no aplica |
| Longitud de contexto | no disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no aplica (vocabulario discreto) |
| Idiomas soportados | polaco (pl), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | no disponible (artefacto de tokenizador; el repositorio no detalla el formato de fichero) |

Otros datos de la receta:

| Elemento | Valor |
|---|---|
| Vocabulario total | 63 744 tokens |
| Stage 1 (BPE byte-level, NFC, regex cl100k-r2l) | 51 456 tokens |
| Stage 2 (SuperBPE, maxlen=32, max_sym=8) | +12 288 tokens |
| Composicion del corpus | PL 0,40 / EN 0,35 / codigo 0,15 / JSON de agente 0,10 |
| Normalizacion | NFC (round-trip 100 %) |
| Corpus de evaluacion held-out | 1341 muestras PL + 635 muestras EN |

## Arquitectura y entrenamiento

El tokenizador sigue un esquema de dos fases. La primera es un BPE byte-level clasico con normalizacion NFC y un patron de pre-tokenizacion regex cl100k-r2l, que produce 51 456 tokens y garantiza cobertura completa de bytes (round-trip del 100 %). La segunda fase aplica SuperBPE con longitud maxima de fusion de 32 y hasta 8 simbolos por token, anadiendo 12 288 tokens que capturan secuencias mas largas y frecuentes en el corpus mixto.

El corpus de construccion esta ponderado hacia el polaco (0,40) y el ingles (0,35), con un 0,15 de codigo y un 0,10 de JSON orientado a agentes, lo que explica tanto la fertility baja en ambos idiomas como la presencia de tokens utiles para estructuras de llamadas a herramientas. La evaluacion se realizo con una sonda tiny-LM entrenada durante 4000 pasos sobre un held-out de 1341 muestras en polaco y 635 en ingles, midiendo fertility, bits por byte (BPB) y porcentaje de NFD.

La innovacion principal no es algorítmica sino metodologica: el autor cuantifica explicitamente el tradeoff entre compresion y calidad downstream, y cita el principio de que la compresion no equivale a mejor modelo (Schmidt, 2024). La variante de 256k del mismo proyecto alcanza fertility 1,03 y BPB 1,95, lo que situa a esta version de 64k como la opcion de compromiso cuando el presupuesto de vocabulario es limitado.

## Capacidades

- Tokenizacion byte-level con cobertura total de bytes y round-trip del 100 % verificado.
- Segmentacion eficiente en polaco (fertility 1,29) e ingles (fertility 1,05) sobre el held-out reportado.
- Manejo de codigo fuente y de JSON de agentes gracias a la ponderacion del corpus de entrenamiento.
- Normalizacion NFC con 0,00 % de NFD en la evaluacion, lo que reduce variantes Unicode inesperadas.
- Fusion de secuencias largas mediante SuperBPE (hasta 32 caracteres y 8 simbolos por token), util para identificadores y expresiones recurrentes.
- No soporta generacion de texto, razonamiento, vision ni tool calling: es exclusivamente un componente de preprocesado.
- No dispone de modo de razonamiento ni de etiquetas think, al no ser un modelo generativo.

## Casos de uso

- Preprocesado de corpus bilingues polaco-ingles: el tokenizador mantiene una fertility equilibrada en ambos idiomas (1,29 y 1,05), lo que permite entrenar modelos con un unico vocabulario sin penalizar gravemente ninguna de las dos lenguas.
- Comparaciones controladas de vocabularios: al fijar el tamano en 63 744 tokens, sirve como linea base frente a otros tokenizadores del mismo orden para aislar el efecto del algoritmo de fusion en el BPB downstream.
- Procesamiento de pipelines de agentes: el 10 % de JSON en el corpus de construccion favorece la tokenizacion de estructuras de llamadas a herramientas, reduciendo el numero de tokens por peticion en ese formato.
- Analisis de codigo en entornos polacos: la ponderacion del 15 % en codigo permite segmentar identificadores y fragmentos de codigo con mayor eficiencia que un tokenizador puramente natural.
- Investigacion sobre tokenizacion multilingue: las metricas publicadas (fertility, BPB, NFD, round-trip) permiten reproducir el experimento de sonda tiny-LM y contrastar el tradeoff compresion-calidad.
- Despliegue en sistemas con presupuesto de vocabulario reducido: cuando el tamano del embedding condiciona el coste de memoria, un vocabulario de 64k con buena compresion es preferible a alternativas mayores.
- Normalizacion y limpieza de texto Unicode: la garantia de NFC con 0,00 % de NFD lo hace adecuado como paso previo en pipelines de datos que requieren consistencia de representacion.

## Benchmarks y rendimiento

| Metrica | Valor (64k) | Referencia 256k del mismo autor |
|---|---|---|
| Fertility PL | 1,29 | 1,03 |
| Fertility EN | 1,05 | no disponible |
| BPB PL | 2,10 | 1,95 |
| BPB EN | 2,05 | no disponible |
| NFD % | 0,00 | no disponible |
| Round-trip | 100 % | no disponible |
| Vocabulario | 63 744 | 256k (segun denominacion) |

Las cifras proceden de una sonda tiny-LM entrenada 4000 pasos sobre 1341 muestras PL y 635 EN en held-out. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, lo que es coherente con la naturaleza del artefacto.

## Requisitos de hardware

- VRAM para inferencia: no aplica como modelo; el tokenizador opera en CPU y su coste depende del vocabulario (63 744 entradas) y de la implementacion.
- GPU recomendadas: no aplica; cualquier CPU moderna es suficiente para la tokenizacion.
- Compatibilidad con GPU de consumo: no aplica al tokenizador en si; el modelo que lo utilice determinara los requisitos.
- Opciones de despliegue: al no detallarse el formato del artefacto, no se puede confirmar compatibilidad con vLLM, llama.cpp, Ollama o TGI; en general los tokenizadores BPE se integran via librerias de tokenizacion, pero este punto no esta documentado en la informacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Tokenizador | Vocabulario | Idiomas | Fertility PL | BPB PL | Licencia |
|---|---|---|---|---|---|
| Slayer SuperBPE-64k | 63 744 | pl, en | 1,29 | 2,10 | Apache-2.0 |
| Slayer SuperBPE-256k (mismo autor) | 256k (segun denominacion) | pl, en | 1,03 | 1,95 | Apache-2.0 |
| cl100k (referencia de regex) | no disponible | multilingue | no disponible | no disponible | no disponible |

La comparacion con cl100k se limita al patron regex reutilizado en la primera etapa; no se dispone de sus metricas de fertility ni BPB en la informacion proporcionada. No se conocen otros tokenizadores comparables con datos publicados en esta ficha.

## Limitaciones y advertencias

- El BPB downstream (2,10 en PL) es peor que el de la variante de 256k (1,95), lo que indica que la compresion lograda no se traduce en mejor calidad de modelo; el propio autor lo califica de compromiso consciente.
- La evaluacion se limita a una sonda tiny-LM de 4000 pasos sobre un held-out pequeno (1341 PL + 635 EN); los resultados pueden no extrapolarse a modelos de mayor escala.
- La cobertura linguistica declarada es solo polaco e ingles; no hay evidencia de comportamiento en castellano ni en otros idiomas.
- No se documenta el formato exacto del artefacto ni la API de carga, lo que dificulta la integracion directa en pipelines existentes.
- Riesgo de sesgo derivado de la composicion del corpus (40 % PL, 35 % EN, 15 % codigo, 10 % JSON): dominios poco representados pueden tokenizarse de forma ineficiente.
- La licencia Apache-2.0 permite uso comercial, pero al ser un tokenizador no cubre los modelos que se entrenen con el; conviene verificar la procedencia del corpus de construccion, no detallada.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion externa de las metricas reportadas.

## Enlaces

- Hugging Face: https://huggingface.co/PiotrSty/slayer-tokenizer-superbpe-64k
- Variante 256k del mismo autor: https://huggingface.co/PiotrSty/slayer-tokenizer-superbpe-256k
- Referencia citada por el autor: Schmidt, 2024 (compresion no equivale a modelo); no se dispone de URL en la informacion proporcionada.
