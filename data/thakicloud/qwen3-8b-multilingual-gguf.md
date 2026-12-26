# ThakiCloud/Qwen3-8B-Multilingual-GGUF

## Resumen

ThakiCloud/Qwen3-8B-Multilingual-GGUF es una cuantizacion GGUF de Qwen/Qwen3-8B (revision `b968826d9c46dd6066d109eabc6255188de91218`) publicada por ThakiCloud, orientada a llama.cpp y a un uso con huella de memoria muy reducida. El repositorio contiene un unico archivo, `Qwen3-8B-Multilingual-3.00bpw.gguf`, de 3,071,476,288 bytes (aproximadamente 3,07 GB), con una tasa de 3,000 bits por peso sobre el archivo completo y un tamaño de 81,3% menor que el BF16 del modelo base (16,39 GB).

La cuantizacion no emplea un metodo nuevo: usa la seleccion automatica de tipos por objetivo de tamano de llama.cpp (`llama-quantize --target-size ... --target-scoring measured`, build b13660) junto con una matriz de importancia (imatrix) calculada con `llama-imatrix --dkl-probe` sobre texto de calibracion multilingue que incluye ingles, codigo y matematicas, coreano, japones y chino. La matriz de importancia esta especializada en esos idiomas, lo que explica que el autor reporte mejoras frente a cuantizaciones genericas del mismo tamano en pruebas de coreano (menor tasa de repeticion) y en seleccion multiple.

Es relevante para desarrolladores que necesitan desplegar un modelo de ~8.190 millones de parametros en entornos con poca VRAM (por ejemplo, una GPU de 24 GB, junto con contexto, o incluso CPU) aceptando una perdida de precision medible frente a BF16: en los datos del autor, respecto a BF16 pierde 7,1 puntos en seleccion multiple y 8,0 puntos en GSM8K. El modelo base Qwen3-8B es de tipo conversacional con soporte de etiquetas think (modo de razonamiento). Los datos de arquitectura detallados del modelo base (capas, cabezas, atencion) no estan disponibles en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer del modelo base Qwen3-8B (detalles de capas y atencion no disponibles); cuantizacion GGUF de precision mixta con imatrix |
| Parametros totales | 8.190.735.360 (metadatos del Hub); tamano de archivo 3,07 GB a 3,000 bpw |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la ficha; la evaluacion del autor usa 32 slots de 4.096 tokens (131.072 tokens totales en servidor) sin indicar el maximo nativo |
| Tipos de cuantizacion | Mezcla de tipos elegida por llama.cpp con objetivo de tamano (`--target-scoring measured`) e imatrix con `--dkl-probe`; no se detalla la lista exacta de tipos por tensor |
| Idiomas soportados | Ingles, coreano, japones y chino (segun tags y calibracion); no se declara espanol |
| Licencia | Apache-2.0 (heredada del modelo base Qwen/Qwen3-8B) |
| Formato de pesos | GGUF, un archivo (`Qwen3-8B-Multilingual-3.00bpw.gguf`); no se publican safetensors en este repositorio |

Datos adicionales del archivo: SHA-256 `67c0ce8717977b4329a169ae0d378c4b1127a1c9a1846787d6e819db88a8dfeb`; generado con llama.cpp build b13660 (`4aec11771dacb1bb4cdd03a37cfc5021bef799da`); razon por la que el autor lo clasifica como "PRODUCT_GO" con H mean de 71,5% y tasa de bucle del 2,3% en su evaluacion.

## Arquitectura y entrenamiento

El repositorio no entrenamiento ningun modelo: es una cuantizacion del modelo Qwen/Qwen3-8B. La arquitectura, los datos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF/DPO) y las innovaciones del modelo base no se describen en la informacion proporcionada y deberian consultarse en la model card original de Qwen/Qwen3-8B.

En cuanto al proceso de cuantizacion, el autor documenta el metodo usado por archivo en los registros `recipes/<file name without .gguf>.json`: busqueda de tipos por tensor con `llama-quantize --target-size 3,071,525,760b --target-scoring measured` y seleccion de importancia mediante `llama-imatrix --dkl-probe` sobre texto de calibracion multilingue (ingles, codigo y matematicas, coreano, japones y chino). El autor declara explicitamente que no es un metodo de cuantizacion nuevo y que todas las puntuaciones se midieron en modo no-thinking. La evaluacion se hizo con codigo, items, build de llama.cpp, ajustes y GPU comunes, con intervalos de confianza bootstrap al 90%.

## Capacidades

- Generacion de texto conversacional (pipeline declarado: conversational; etiqueta endpoints_compatible).
- Razonamiento y respuestas con etiquetas think del modelo base Qwen3-8B; las mediciones publicadas se hicieron en modo no-thinking.
- Generacion de codigo y matematicas: el texto de calibracion incluye codigo y matematicas, y se evalua GSM8K (84,2% en este archivo).
- Capacidades multilingues limitadas a ingles, coreano, japones y chino; no se reportan capacidades en espanol.
- Evaluacion de seleccion multiple y generacion por idioma (ko, en, ja, zh); respuesta en coreano con tasa de repeticion del 0,2% en el archivo de 3,00 bpw.
- Compatibilidad con llama.cpp y con el servidor de llama.cpp (mediciones con 32 slots de 4.096 tokens).
- Soporte de tool calling, agentes, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue en GPU de consumo con poco margen de VRAM: con 3,07 GB de pesos, el modelo cabe holgadamente en tarjetas de 8-12 GB junto con contexto moderado, lo que permite servir un Qwen3-8B cuantizado a 3 bpw en estaciones de trabajo.
- Servidores con muchos slots concurrentes: el autor midio el servidor con 32 slots de 4.096 tokens y un pico de VRAM de 21.982 MiB (con casi todo el consumo dedicado a memoria de contexto); es adecuado para un servidor microbatched en una GPU de 24 GB o un A100 de 40 GB.
- Inferencia en CPU o entornos sin GPU: al ser GGUF para llama.cpp, puede ejecutarse con memoria reducida (3,07 GB de pesos) donde BF16 (16,39 GB) no cabe.
- Aplicaciones multilingues en coreano, japones o chino: la imatrix se calibro con esos idiomas y el archivo reduce la tasa de repeticion en coreano en 7,5 puntos porcentuales frente a `unsloth/Qwen3-8B-UD-IQ2_M`, lo que ayuda en tareas de generacion continua en esos idiomas.
- Tareas aritmeticas simples en la periferia (edge): GSM8K de 84,2% es suficiente para resolver problemas de aritmetica basica aunque haya penalizacion de 8,0 puntos frente a BF16.
- Prototipado rapido y pruebas de integracion de pipelines llama.cpp: el archivo unico y el SHA-256 publicado facilitan la reproducibilidad de despliegues y comparativas, algo util en equipos que validan recetas de cuantizacion.
- Clasificacion o seleccion multiple a escala: con 71,5% de H mean, sirve para tareas de discriminacion entre opciones menos exigentes, aunque en ese caso el autor recomienda `ISTA-DASLab/Qwen3-8B-GGUF-GSQ` `qwen3-8b-Q2_K.gguf` si la precision importa mas que el tamano.

## Benchmarks y rendimiento

Los datos siguientes provienen de la evaluacion del autor (mismo codigo, items, build de llama.cpp y GPU; modo no-thinking). Las diferencias son "este archivo menos el otro" con intervalos bootstrap al 90%.

| Metrica | Este archivo (3,000 bpw) | unsloth IQ2_M (3,038 bpw) | ISTA-DASLab Q2_K (3,205 bpw) | BF16 (16,006 bpw) |
|---|---|---|---|---|
| Tamano | 3.071.476.288 B | 3.110.897.472 B | 3.281.732.960 B | 16.388.043.776 B |
| Seleccion multiple (H mean) | 71,5% (+3,8 pp vs unsloth; -5,4 pp vs GSQ; -7,1 pp vs BF16) | 67,7% | 76,9% | 78,5% |
| GSM8K | 84,2% (-2,0 pp vs unsloth; -2,5 pp vs GSQ; -8,0 pp vs BF16) | 86,3% | 86,7% | 92,3% |
| Repeticion en coreano | 99,8% de respuesta (-7,5 pp vs unsloth; -9,6 pp vs GSQ; +1,9 pp vs BF16) | 99,8% | 100,0% | 100,0% |
| Tasa de bucle | 2,3% | 9,7% | 11,8% | 0,3% |
| Generacion por idioma (media ko/en/ja/zh) | 72,6% | 68,9% | 77,0% | 79,7% |
| pp512 (t/s) | 11.006 | 10.880 | 11.145 | 36.516 |
| tg128 (t/s) | 273,4 | 271,5 | 363,9 | 235,4 |
| VRAM de servidor (MiB, 32 slots de 4.096 tokens) | 21.982 | 21.958 | 22.176 | 33.776 |

El propio autor advierte de una comparacion perdida: frente a `ISTA-DASLab/Qwen3-8B-GGUF-GSQ` `qwen3-8b-Q2_K.gguf` pierde 5,4 pp en seleccion multiple, 2,5 pp en GSM8K y 9,6 pp en coreano, a cambio de un archivo 6,4% mas pequeno. Frente a BF16 pierde 7,1 pp en seleccion multiple y 8,0 pp en GSM8K, aunque mejora 1,9 pp en coreano y es 81,3% mas pequeno. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 3,07 GB de pesos para inferencia; en servidor de evaluacion con 32 slots de 4.096 tokens, el pico medido fue de 21.982 MiB, gran parte atribuible a memoria de contexto. El pico de `llama-bench` con contexto corto (un solo slot) no se reproduce en la informacion proporcionada.
- GPU recomendadas: cualquier GPU con 6-8 GB o mas de VRAM para contexto corto; para el escenario de 32 slots de 4.096 tokens, el autor midio con una GPU (modelo no especificado) que consume 21.982 MiB, encajando en tarjetas de 24 GB, A100 de 40/80 GB o H100.
- GPU de consumo: cabe en RTX 4090 (24 GB), RTX 3090 (24 GB) y, con contexto reducido, en tarjetas de 8-12 GB (RTX 4060 Ti 16 GB, RTX 4070, etc.).
- Opciones de despliegue: llama.cpp (build b13660 documentado) y servidor de llama.cpp; la etiqueta `endpoints_compatible` sugiere compatibilidad con endpoints tipo OpenAI, extremo que conviene verificar. No se mencionan vLLM, TGI ni Ollama en la informacion disponible.
- Latencia y throughput: pp512 de 11.006 t/s y tg128 de 273,4 t/s en la GPU de evaluacion (modelo no especificado); el BF16 alcanza 36.516 t/s en pp512 pero solo 235,4 t/s en tg128, por lo que la version cuantizada ofrece mayor velocidad de generacion a costa de calidad.

## Comparativa con modelos similares

| Modelo | Tamano | BPW | H mean | GSM8K | Coreano (resp.) | Loop | Licencia |
|---|---|---|---|---|---|---|---|
| ThakiCloud/Qwen3-8B-Multilingual-GGUF (3.00bpw) | 3,07 GB | 3,000 | 71,5% | 84,2% | 99,8% | 2,3% | Apache-2.0 |
| unsloth/Qwen3-8B-GGUF UD-IQ2_M | 3,11 GB | 3,038 | 67,7% | 86,3% | 99,8% | 9,7% | Apache-2.0 (heredada) |
| ISTA-DASLab/Qwen3-8B-GGUF-GSQ Q2_K | 3,28 GB | 3,205 | 76,9% | 86,7% | 100,0% | 11,8% | Apache-2.0 (heredada) |
| Qwen/Qwen3-8B BF16 (referencia) | 16,39 GB | 16,006 | 78,5% | 92,3% | 100,0% | 0,3% | Apache-2.0 |
| bartowski/Qwen_Qwen3-8B-GGUF IQ3_XS | 3,63 GB | 3,542 | 72,2% | 90,1% | 100,0% | 1,4% | Apache-2.0 (heredada) |

Frente a `bartowski` IQ3_XS (3,542 bpw, un 18% mas grande), este archivo pierde en H mean (71,5% frente a 72,2%), GSM8K (84,2% frente a 90,1%) y tasa de bucle (2,3% frente a 1,4%), pero ocupa menos espacio y mantiene un 99,8% en coreano. En general, el archivo es mas compacto que sus competidores del mismo rango de tamano, gana a unsloth en seleccion multiple y coreano, y pierde en GSM8K; frente a ISTA-DASLab pierde en todas las metricas de calidad excepto en tasa de bucle y tamano.

## Limitaciones y advertencias

- Perdida de calidad medible frente a BF16: -7,1 pp en seleccion multiple, -8,0 pp en GSM8K, con un tamano 81,3% menor. Para tareas sensibles a la precision, este archivo no es equivalente al modelo sin cuantizar.
- No gana a todas las alternativas del mismo tamano: ISTA-DASLab Q2_K le supera en seleccion multiple (+5,4 pp), GSM8K (+2,5 pp) y coreano (+9,6 pp); el autor lo reconoce explicitamente y recomienda esa alternativa cuando la precision manda.
- Idiomas: calibrar y declarar solo en, ko, ja, zh; no hay evidencia de calidad en espanol ni en otros idiomas, lo que limita su uso en productos hispanohablantes sin evaluacion adicional.
- Tasa de bucle del 2,3%: mayor que BF16 (0,3%) y que bartowski IQ3_XS (1,4%), por lo que conviene aplicar deteccion de repeticion o limites de generacion en produccion.
- El modelo base es de tipo conversacional con etiquetas think; aunque las pruebas se hicieron en modo no-thinking, el comportamiento en modo thinking con esta cuantizacion no esta documentado.
- Licencia Apache-2.0 heredada: permite uso comercial, pero conviene revisar las obligaciones de atribucion del modelo base Qwen/Qwen3-8B y el aviso de "no es un metodo de cuantizacion nuevo" para no atribuir mejoras tecnicas no verificadas.
- Datos no disponibles: contexto maximo nativo, lista exacta de tipos de cuantizacion, hardware de evaluacion (modelo de GPU), soporte de tool calling y resultados fuera de las metricas publicadas (seleccion multiple, GSM8K, repeticion en coreano y generacion en ko/en/ja/zh); las cifras de calidad proceden del propio autor y no de una evaluacion independiente.
- Descargas y likes en el Hub: 0 en el momento de la consulta, por lo que se trata de un artefacto recien publicado sin validacion de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ThakiCloud/Qwen3-8B-Multilingual-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Cuantizacion comparable (unsloth): https://huggingface.co/unsloth/Qwen3-8B-GGUF
- Cuantizacion comparable (ISTA-DASLab GSQ): https://huggingface.co/ISTA-DASLab/Qwen3-8B-GGUF-GSQ
- Cuantizacion comparable (bartowski): https://huggingface.co/bartowski/Qwen_Qwen3-8B-GGUF
- Papers, blogs, repos de codigo y demos: no disponibles en la informacion proporcionada.
