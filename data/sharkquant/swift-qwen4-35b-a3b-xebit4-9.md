# SharkQuant/Swift-Qwen4-35B-A3B-XeBit4.9

## Resumen

Swift-Qwen4-35B-A3B-XeBit4.9 es una cuantizacion comunitaria del modelo Swift-Qwen4-35B-A3B de UkisAI, publicada por SharkQuant. Se trata de un modelo de mezcla de expertos (MoE) de la familia Qwen4, con 35B de parametros totales y 3B activos, orientado a tareas de razonamiento, generacion de codigo, tool calling y comprension de imagen y texto. La cuantizacion emplea XeBit4.9, un formato de precision mixta propietario del runtime xe-serve, disenado especificamente para GPUs Intel Arc Xe2 (Battlemage, como la Arc Pro B70 de 32 GB).

El checkpoint incluye el codificador de vision, la cabeza de prediccion multi-token nativa (MTP) y el tokenizador con plantilla de chat. Requiere descargar ademas una tabla PLE (n-gram lookup table) INT8 compartida de 19,37 GiB, lo que eleva el espacio total en disco a unos 40,91 GiB. El modelo esta pensado para servirse en local con xe-serve v0.14.1 o superior; los cargadores estandar de Transformers y GGUF no soportan estos tensores empaquetados.

La relevancia del modelo radica en su eficiencia en hardware de consumo profesional: segun las mediciones del autor en una unica Arc Pro B70, la variante Swift obtiene un 5,48 % mas de precision en codigo y un 15,32 % menos de tokens de salida que el Qwen4 original, lo que se traduce en un 21,9 % mas de respuestas correctas por minuto. La licencia Apache 2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) de tipo transformer, con MTP nativo y codificador de vision |
| Parametros totales | 35B (segun denominacion del modelo; recuento no verificado en la ficha) |
| Parametros activos | 3B (segun denominacion del modelo; recuento no verificado en la ficha) |
| Longitud de contexto | Hasta 32.768 tokens en la configuracion de ejemplo de xe-serve |
| Tipos de cuantizacion | XeBit4.9 (precision mixta propia de xe-serve); KV cache en BF16, INT8 o k8v4; tabla PLE en INT8 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors empaquetados (81 shards indexados), compatible solo con xe-serve |

## Arquitectura y entrenamiento

El modelo base es Swift-Qwen4-35B-A3B de UkisAI, una variante afinada del Qwen4-35B-A3B con arquitectura MoE: 35B de parametros totales de los que se activan aproximadamente 3B por token. El checkpoint cuantizado conserva el codificador de vision, lo que habilita el pipeline image-text-to-text, y una cabeza de prediccion multi-token (MTP) nativa que permite decodificacion especulativa con K=2 en xe-serve.

La cuantizacion XeBit4.9 es un formato de precision mixta especifico del runtime xe-serve, con tensores empaquetados que no son compatibles con Transformers ni con llama.cpp/GGUF. El modelo depende ademas de una tabla PLE (n-gram lookup table) INT8 externa de 19,37 GiB, que el servidor puede cargar desde NVMe; el autor indica que la tabla exportada desde Swift coincide byte a byte con la tabla INT8 publicada por SergiioB. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla de chat incluida.
- Razonamiento con niveles de esfuerzo configurables (off, low, high, xhigh) mediante el parametro `reasoning_effort`; el autor menciona etiquetas think en el modo de razonamiento.
- Generacion y depuracion de codigo, con mejora medida del 5,48 % en precision de codigo frente al Qwen4 original en esfuerzo High.
- Tool calling y function calling, con soporte de esquemas de herramientas en las peticiones.
- Razonamiento multi-paso y uso en agentes, con decodificacion especulativa MTP para reducir latencia.
- Capacidades de vision: el checkpoint incluye el codificador de vision y el pipeline es image-text-to-text.
- Matematicas y tareas de simulacion (el autor menciona resultados en tareas de "simulate").
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente de codigo en local: el modelo puede servir peticiones de generacion y revision de codigo con tool calling y esquemas JSON, integrándose en un servidor compatible con la API de chat completions de xe-serve para entornos de desarrollo sin conexion a la nube.
- Atencion al cliente automatizada: con 32K tokens de contexto y modo conversacional, puede gestionar hilos multi-turno con historial largo; el modo de razonamiento bajo reduce el tiempo de respuesta un 42,8 % frente a High, segun el autor.
- Agentes autonomos con herramientas: el soporte de function calling y multi-step reasoning permite encadenar llamadas a APIs externas; la cabeza MTP K=2 eleva la decodificacion de 131,63 a 186,66 tok/s en la B70.
- Analisis de imagenes y documentos: al incluir el codificador de vision, puede describir capturas, diagramas o imagenes tecnicas en un flujo image-text-to-text.
- Razonamiento matematico y simulacion: el modo High ofrece la mayor precision en codigo y el autor reporta resultados en tareas de simulacion; util para resolver problemas paso a paso con etiquetas think.
- Despliegue en estaciones de trabajo con GPU Intel Arc: es una de las pocas opciones MoE de 35B cuantizadas especificamente para Battlemage, con un consumo total de unos 41 GiB en disco y 32 GB de VRAM en la B70.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye CSV de tareas puntuadas y scripts de benchmark, util para investigadores que comparan formatos EXL3 y XeBit en el mismo hardware.

## Benchmarks y rendimiento

El autor publica comparativas de Swift frente al Qwen4 original, ambos en XeBit4.9 y sobre una Arc Pro B70:

| Cambio relativo frente a Qwen4 | High | XHigh |
|---|---:|---:|
| Respuestas correctas por minuto | +21,9 % | +22,56 % |
| Tokens de salida | −15,32 % | −17,94 % |
| Energia de GPU por respuesta correcta | −16,79 % | −18,10 % |
| Precision global | +2,00 % | 0,00 % |

Precision en codigo en esfuerzo High: +5,48 %. El intervalo de confianza del 95 % para la precision global incluye cero, segun el autor.

Rendimiento de servicio en una B70 con xe-serve 0.14.1, vision desactivada y PLE en NVMe:

| Escenario | Tokens de prompt | Prefill (tok/s) | Decode (tok/s) |
|---|---:|---:|---:|
| Serial | 73 | 1.263,5 | 131,63 |
| MTP nativo K=2 | 73 | 1.178,5 | 186,66 |
| Serial, KV INT8 | 9.522 | 9.537,4 | 127,10 |
| Serial, KV k8v4 | 9.522 | 9.574,1 | 121,06 |
| Serial, KV INT8 con estado GDN BF16 | 9.522 | 9.556,1 | 128,94 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el checkpoint ocupa 21,54 GiB en disco y la tabla PLE 19,37 GiB; con PLE en NVMe y vision en RAM, el modelo cabe en una GPU de 32 GB como la Arc Pro B70.
- GPU recomendadas: Intel Arc Pro B70 (32 GB, Battlemage/Xe2), unica GPU validada por el autor. No hay datos de funcionamiento en A100, H100 ni RTX 4090.
- GPU de consumo: no hay informacion sobre compatibilidad con GPUs consumer; el formato XeBit4.9 solo lo carga xe-serve, por lo que no es desplegable en llama.cpp, Ollama ni TGI.
- Opciones de despliegue: xe-serve v0.14.1 o superior con sus kernels correspondientes; servidor HTTP compatible con `/v1/chat/completions`. Transformers y GGUF no son compatibles.
- Latencia y throughput: 131,63 tok/s en decodificacion serial y 186,66 tok/s con MTP K=2 en prompts cortos; 121-129 tok/s con prompts de 9.522 tokens y KV cuantizada INT8 o k8v4.
- Almacenamiento: se recomienda reservar espacio adicional para descargas temporales; el total es de 40,91 GiB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / runtime | Notas |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-XeBit4.9 | 35B totales / 3B activos | 32.768 | Apache 2.0 | XeBit4.9 / xe-serve | Cuantizacion para Intel Arc Xe2 |
| Mako Pro Qwen4-35B-A3B-EXL3-4.17bpw | 35B totales / 3B activos | No disponible | Apache 2.0 (segun coleccion) | EXL3 | Variante de precision de 4,17 bpw del mismo autor |
| Mako Speed Qwen4-35B-A3B-EXL3-4.17bpw | 35B totales / 3B activos | No disponible | Apache 2.0 (segun coleccion) | EXL3 | Orientada a velocidad, misma familia |
| ukisai/Swift-Qwen4-35B-A3B | 35B totales / 3B activos | No disponible | No disponible | No disponible | Modelo base sin cuantizar |

## Limitaciones y advertencias

- Dependencia total de xe-serve: los tensores empaquetados de XeBit4.9 no cargan en Transformers, llama.cpp, Ollama ni TGI; no hay alternativa de despliegue fuera de Intel Arc.
- Requiere descargar la tabla PLE INT8 externa de 19,37 GiB y verificar su hash SHA-256; sin ella el modelo no funciona.
- El recuento de parametros (35B/3B) no esta verificado por la plataforma; no debe inferirse el tamano de pesos ni la VRAM a partir de el.
- El intervalo de confianza del 95 % de la mejora de precision global incluye cero, por lo que la ganancia de precision no es concluyente; la mejora de codigo (+5,48 %) y de eficiencia (+21,9 % respuestas correctas por minuto) si se reportan como significativas por el autor.
- Las mediciones se realizaron en una unica B70 con vision desactivada, PLE en NVMe y una sola ejecucion por escenario; no hay datos de reproducibilidad en otros equipos.
- El benchmark HTTP con cabeza MTP externa de 1207 no esta incluido en el repositorio y usa configuraciones distintas.
- Riesgo de alucinacion y sesgos: no hay informacion especifica en la model card; al ser un modelo base Qwen4, se esperan los sesgos tipicos de modelos entrenados en datos web.
- Idiomas soportados no documentados; no se puede garantizar calidad fuera del ingles.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y la tabla PLE tienen sus propias condiciones que deben verificarse antes de produccion.
- El modelo se publica como cuantizacion comunitaria sin validacion oficial de Intel ni del equipo de Qwen.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/SharkQuant/Swift-Qwen4-35B-A3B-XeBit4.9
- Modelo base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Tabla PLE compartida: https://huggingface.co/SergiioB/Qwen4-35B-A3B-PLE
- Runtime xe-serve: https://github.com/SergiioB/xe-serve
- xe-serve v0.14.1: https://github.com/SergiioB/xe-serve/tree/v0.14.1#quick-start
- Benchmark oficial rapido: https://github.com/SergiioB/xe-serve/issues/143#issuecomment-7677000046
- Variante Mako Pro EXL3: https://huggingface.co/SharkQuant/Mako-Pro-Qwen4-35B-A3B-EXL3-4.17bpw
- Variante Mako Speed EXL3: https://huggingface.co/SharkQuant/Mako-Speed-Qwen4-35B-A3B-EXL3-4.17bpw
- Coleccion SharkQuant Mako Qwen4 Fusion: https://huggingface.co/collections/SharkQuant/sharkquant-mako-qwen4-fusion-series-6b254d8cd4b4c1d0ded8c41c
- Metodos y resultados pareados: https://huggingface.co/SharkQuant/Swift-Qwen4-35B-A3B-EXL3-4.17bpw/blob/main/benchmarks/b70/README.md#paired-task-evaluation
- Salidas puntuadas: https://huggingface.co/SharkQuant/Swift-Qwen4-35B-A3B-EXL3-4.17bpw/resolve/main/benchmarks/b70/xebit49-tasks.csv
- Ajustes de esfuerzo de razonamiento: https://huggingface.co/SharkQuant/Swift-Qwen4-35B-A3B-XeBit4.9/blob/main/benchmarks/Swift-reasoning.md
