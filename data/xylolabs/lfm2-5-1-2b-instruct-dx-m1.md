# Xylolabs/LFM2.5-1.2B-Instruct-DX-M1

## Resumen

LFM2.5-1.2B-Instruct-DX-M1 es un empaquetado en INT8 para la NPU DEEPX DX-M1 del modelo instructivo LFM2.5-1.2B-Instruct de LiquidAI, publicado por Xylolabs. No es un modelo entrenado desde cero, sino una cuantizacion y compilacion del modelo original en formato DXNN v9, orientada a ejecucion en aceleradores de borde con el runtime dx-open-runtime.

El paquete incluye los grafos de inferencia, los grafos de prefill S=16 que comparten los pesos de decodificacion y el tokenizer, con un peso de repositorio de 3,0 GB. Segun los datos publicados por el autor, la compilacion ocupa 1,10 GiB de memoria en la NPU, con un TTFT de 418,7 ms y una velocidad de decodificacion de 27,91 tokens por segundo en una DX-M1 en formato M.2 con 128 entradas y 128 salidas en modo greedy.

Su relevancia radica en que permite desplegar un modelo de 1,2B parametros de la familia LFM2 de LiquidAI en hardware de borde con NPU dedicada, manteniendo una fidelidad medida frente al modelo original (KL de 0,01501 en WikiText-2 y 0,05048 en chat, equivalentes a un 93,2 % y un 95,4 % respectivamente) y sin necesidad de GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal cuantizada en formato DXNN v9 para NPU DEEPX DX-M1; arquitectura base LFM2.5 de LiquidAI (no disponible en detalle en la informacion proporcionada) |
| Parametros totales | 1,2B (segun el nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (ejemplo de uso con contexto de 512 tokens y max_new de 128) |
| Tipos de cuantizacion | INT8 |
| Idiomas soportados | no disponible |
| Licencia | lfm1.0 (other), con modificaciones de empaquetado en NOTICE |
| Formato de pesos | DXNN v9 (grafos de NPU) y tokenizer.json; no disponible el detalle de formatos adicionales |
| Tamano del repositorio | 3,0 GB |
| Modelo base | LiquidAI/LFM2.5-1.2B-Instruct (commit b9d816ab510f) |
| Memoria en NPU | 1,10 GiB con grafos de prompt S=16 (archivos de grafo: 2,06 GiB) |
| Libreria / runtime | dxrt; dx-open-runtime v0.5.0 |
| Fecha de creacion | 2026-12-14 |
| Fecha de actualizacion | 2026-12-23 |

## Arquitectura y entrenamiento

El modelo es una cuantizacion a INT8 en formato DXNN v9 del modelo LiquidAI/LFM2.5-1.2B-Instruct, publicada por Xylolabs. El empaquetado genera grafos de inferencia para la NPU DEEPX DX-M1: grafos de decodificacion que comparten pesos y grafos de prefill correspondientes a S=16 (archivos de grafo de 2,06 GiB). La ejecucion se realiza mediante dx-open-runtime, compilado en Rust con el binario dx_open_llm.

No se dispone en la informacion proporcionada de detalles sobre los datos de entrenamiento originales, la composicion del dataset ni si hubo fases de RLHF o DPO. El proceso de esta ficha es esencialmente de cuantizacion post-entrenamiento y compilacion para NPU, sin entrenamiento adicional documentado. Las metricas de fidelidad publicadas (KL en WikiText-2 de 0,01501 y en formato chat de 0,05048) cuantifican la perdida introducida por la cuantizacion respecto al modelo base.

## Capacidades

- Generacion de texto e instrucciones en formato conversacional, con plantilla de chat (chat template) aplicable antes de codificar la entrada.
- Razonamiento y respuesta a preguntas evaluada con una prueba de respuesta de 23/33 aciertos segun el autor.
- Inferencia en hardware de borde con NPU dedicada, sin GPU.
- Ejecucion con prefill y decodificacion separados mediante grafos especificos (prefill S=16).
- Soporte de generacion greedy con 128 tokens de entrada y 128 de salida en la configuracion publicada.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento explicito en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Asistentes conversacionales en dispositivos de borde: el modelo puede ejecutarse en una NPU DX-M1 M.2 con 1,10 GiB de memoria, lo que permite integrar un asistente local en equipos sin GPU dedicada.
- Automatizacion en kioscos y terminales industriales: la inferencia a 27,91 tokens por segundo permite respuestas en tiempo real en flujos de atencion al usuario con poca latencia (TTFT de 418,7 ms en 128 tokens de prompt).
- Clasificacion y resumen de texto en dispositivos embebidos: el modelo recibe texto tokenizado y devuelve respuestas cortas, adecuado para paneles de control locales donde no hay conectividad a la nube.
- Prototipado de aplicaciones LLM en hardware DEEPX: el repositorio incluye grafos, tokenizer y runtime, lo que permite validar el rendimiento real en DX-M1 antes de migrar a modelos mayores.
- Procesamiento de entrada con contexto medio: con un ejemplo documentado de contexto de 512 tokens, es util para resumen de formularios, correos o tickets de soporte en local.
- Evaluacion y benchmark de cadenas de cuantizacion INT8: las metricas de fidelidad (WikiText-2 y chat KL) sirven para validar la perdida de calidad antes de desplegar en produccion.
- Ejecucion de inferencia con runtime propio: al usar dx-open-runtime en Rust, puede integrarse como dependencia en aplicaciones de sistema operativo de bajo nivel.

## Benchmarks y rendimiento

Datos publicados por el autor en DEEPX DX-M1 M.2 con dxm1-open 3.2.2, firmware 2.8.1, dx-open-runtime v0.5.0, 128 de entrada y 128 de salida en modo greedy, media de 4 ejecuciones:

| Metrica | Valor |
|---|---|
| Memoria en NPU | 1,10 GiB con grafos de prompt S=16 |
| Tamano de archivos de grafo | 2,06 GiB |
| TTFT | 418,7 ms |
| Velocidad de decodificacion | 27,91 tok/s (35,83 ms/tok) |
| KL en WikiText-2 | 0,01501 (93,2 %) |
| KL en chat | 0,05048 (95,4 %) |
| Prueba de respuesta (answer check) | 23/33 |

No se han publicado resultados de benchmarks comparativos tipo MMLU, HumanEval o GSM8K en la informacion proporcionada.

## Requisitos de hardware

- NPU DEEPX DX-M1 en formato M.2, con 1,10 GiB de memoria en NPU para los grafos de prompt S=16.
- Repositorio de 3,0 GB, que debe descargarse a almacenamiento local.
- Runtime dx-open-runtime (compilacion en Rust con cargo build --release) y el binario dx_open_llm.
- Dependencia de Python para tokenizacion con la libreria tokenizers (version inferior a 1).
- Configuracion de ejemplo con 6 hilos (--threads 6) y opciones --fast y --fast-math.
- No se proporcionan requisitos de VRAM de GPU, ya que el despliegue es sobre NPU. No hay datos de compatibilidad con vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput conocidos: TTFT 418,7 ms y 27,91 tok/s de decodificacion.

## Comparativa con modelos similares

No se ha encontrado informacion sobre modelos comparables en la informacion proporcionada. Como referencia, el modelo base LiquidAI/LFM2.5-1.2B-Instruct es la version sin cuantizar del mismo modelo, pero no se dispone de sus especificaciones detalladas ni de otros modelos comparables en la informacion disponible.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM2.5-1.2B-Instruct-DX-M1 | 1,2B | no disponible | TTFT 418,7 ms; 27,91 tok/s en DX-M1 | lfm1.0 | Hugging Face (este repositorio) |
| LiquidAI/LFM2.5-1.2B-Instruct | 1,2B | no disponible | no disponible | lfm1.0 | Hugging Face (modelo base) |
| Otros modelos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Restriccion de hardware: solo esta empaquetado para la NPU DEEPX DX-M1 en formato DXNN v9 y el runtime dx-open-runtime; no es ejecutable directamente en GPU o CPU convencionales segun la informacion disponible.
- Licencia lfm1.0 (other): se debe revisar el archivo LICENSE del repositorio para conocer las condiciones de uso comercial, ya que el modelo base mantiene su licencia original y el empaquetado anade cambios en NOTICE.
- La cuantizacion INT8 introduce una perdida medible frente al modelo original (KL de 0,01501 en WikiText-2 y 0,05048 en chat), lo que puede afectar a tareas sensibles a la precision.
- Prueba de respuesta con 23/33 aciertos: el modelo puede cometer errores en preguntas factuales o de razonamiento.
- Riesgo de alucinacion inherente a un modelo de 1,2B parametros; no se ha evaluado en la informacion proporcionada.
- No se documentan idiomas soportados; las capacidades multilingues no estan verificadas.
- El ejemplo de uso indica contexto de 512 tokens y un maximo de 128 tokens nuevos; no se especifica la longitud maxima real de contexto del modelo.
- El repositorio figura como proyecto comunitario independiente y no esta afiliado, avalado ni patrocinado por DEEPX Co., Ltd.; DEEPX y DX-M1 son marcas registradas de dicha empresa.
- En el momento de la ficha el repositorio tiene 0 descargas y 0 likes, lo que indica que aun no hay validacion por parte de la comunidad.

## Enlaces

- [Hugging Face: Xylolabs/LFM2.5-1.2B-Instruct-DX-M1](https://huggingface.co/Xylolabs/LFM2.5-1.2B-Instruct-DX-M1)
- [Modelo base: LiquidAI/LFM2.5-1.2B-Instruct](https://huggingface.co/LiquidAI/LFM2.5-1.2B-Instruct/tree/b9d816ab510f9a28dca37cb182e9da8b0226e13c)
- [Model Zoo run guide](https://modelzoo.xylolabs.com/m/lfm2.5-1.2b-instruct-deepx/)
- [Repositorio XylolabsInc/dx-open-suite](https://github.com/XylolabsInc/dx-open-suite)
- [Repositorio XylolabsInc/dx-open-runtime](https://github.com/XylolabsInc/dx-open-runtime)
- [Repositorio XylolabsInc/tensix-bfp-gptq](https://raw.githubusercontent.com/XylolabsInc/tensix-bfp-gptq/main/assets/xylolabs-lockup.svg)
- BENCHMARKS.md y MANIFEST.json dentro del repositorio del modelo
