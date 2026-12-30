# Xylolabs/Qwen3-4B-Thinking-2507-DEEPX

## Resumen

Qwen3-4B-Thinking-2507-DEEPX es una compilación del modelo Qwen3-4B-Thinking-2507 de Alibaba Qwen en grafos DXNN de precisión mixta (6 y 8 bits) para la NPU DEEPX DX-M1, publicada por Xylolabs bajo licencia Apache 2.0. No es un modelo nuevo: es una redistribución empaquetada del checkpoint original (`768f209d9ea8`) orientada a inferencia en hardware de borde mediante el runtime abierto `dx-open-runtime`.

La relevancia de esta ficha es de despliegue más que de investigación: demuestra que un modelo de razonamiento de 4.000 millones de parámetros con ventana nativa de 262.144 tokens puede ejecutarse íntegramente en DRAM de NPU (3,35 GiB, 56 grafos residentes sin intercambio de bancos), a unos 9,8-10,1 tokens por segundo. Para desarrolladores que evalúan modelos de razonamiento en dispositivos de borde, es una referencia concreta de qué coste en memoria y qué fidelidad numérica respecto a FP32 implica la cuantización a 6/8 bits en este acelerador.

El modelo base conserva las capacidades de Qwen3-4B-Thinking-2507: modo pensamiento obligatorio, razonamiento lógico, matemáticas, ciencia y código, con instrucciones y uso de herramientas mejorados respecto a la generación anterior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal decoder-only (GQA: 32 cabezas Q, 8 cabezas KV; 36 capas) |
| Parametros totales | 4.000 millones (3.600 millones sin embeddings) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 262.144 tokens nativos en el modelo base; en esta build de NPU el ejemplo de uso emplea `--ctx 2176`, y no se indica el máximo soportado por los grafos compilados |
| Tipos de cuantizacion | Grafos DXNN de precisión mixta 6 y 8 bits (más variantes opcionales de KV en FP32 o INT8 en tiempo de ejecución) |
| Idiomas soportados | No disponible de forma explícita en la model card; las pruebas de razonamiento del autor cubren inglés y coreano |
| Licencia | Apache 2.0 |
| Formato de pesos | Grafos DXNN (`.dxnn`) dentro de un pack `model/pack` con `tokenizer.json`; repositorio de 4,4 GB |

## Arquitectura y entrenamiento

El modelo base es un transformer causal denso de 36 capas con atención por grupos (GQA, 32 cabezas de consulta y 8 de clave/valor), 4.000 millones de parámetros de los cuales 3.600 millones son no-embedding, y una ventana de contexto nativa de 262.144 tokens. La versión 2507 fue sometida a un entrenamiento de post-entrenamiento centrado en escalar la capacidad de razonamiento del Qwen3-4B, con mejoras declaradas en razonamiento lógico, matemáticas, ciencia, código, seguimiento de instrucciones, uso de herramientas y alineación con preferencias humanas. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon RLHF o DPO.

La contribución propia de esta build es la compilación a DXNN: 56 grafos (un grafo `l00_qkv`, 36 bloques transformer fusionados y 19 fragmentos de LM-head) cuantizados en precisión mixta 6/8 bits y cargados de forma residente en 3,35 GiB de DRAM de la NPU DX-M1, con un tiempo de carga de 2,18-2,26 s. Los grafos se ejecutan con `dx-open-runtime` (`dx_open_llm`), que permite elegir KV cache en FP32 o INT8, así como modos `--fast`, `--spin-us` y `--async-reap`. La fidelidad numérica frente a PyTorch FP32 se documenta con divergencia KL y coincidencia top-1 sobre WikiText-2 y un conjunto de chat.

## Capacidades

- Razonamiento lógico, matemático y científico con modo pensamiento obligatorio: el modelo base solo funciona en modo thinking y la plantilla de chat inserta la etiqueta think de apertura de forma implícita.
- Generación de código e instrucciones técnicas complejas, con mejoras declaradas en seguimiento de instrucciones y uso de herramientas.
- Comprensión de contexto largo: 262.144 tokens nativos en el modelo base (en la build de NPU la ventana depende de los grafos compilados).
- Capacidades de agente y razonamiento multipaso, según las mejoras de la versión 2507 del modelo base.
- Multilingüismo: no se especifica la lista de idiomas; las pruebas del autor incluyen inglés y coreano.
- Ejecución en NPU de borde DEEPX DX-M1 con todo el grafo residente en memoria y sin intercambio de bancos.

## Casos de uso

- Razonamiento en dispositivo de borde sin GPU: el paquete de 3,35 GiB se ejecuta en una tarjeta DX-M1 M.2 (PCIe 3.0 x4) con un procesador de escritorio convencional, lo que permite razonamiento de varios miles de tokens en equipos industriales o embebidos sin acelerador gráfico.
- Asistentes locales con contexto moderado: con una ventana operativa de unos 2.000 tokens en el ejemplo oficial y unos 10 tokens/s, encaja en asistentes de consulta puntual (preguntas técnicas, resolución de dudas) donde la privacidad exige no enviar datos a la nube.
- Generación de explicaciones razonadas en documentación técnica: el modo pensamiento obligatorio produce una cadena de razonamiento antes de la respuesta, útil para justificar decisiones en informes o revisiones automáticas.
- Validación de cuantización en pipelines de IA: los datos de KL (0,0382 en WikiText-2; 0,0485 en chat) y top-1 (91,3 % y 92,1 %) sirven como referencia para decidir si una cuantización 6/8 bits es aceptable en una aplicación concreta antes de desplegarla en producción.
- Prototipado de agentes en hardware de bajo consumo: la combinación de razonamiento multipaso y runtime abierto permite probar flujos de agente en NPU antes de escalar a GPU, manteniendo el mismo checkpoint base.
- Evaluación de portabilidad de modelos Qwen3 a aceleradores especializados: el repositorio documenta el proceso completo (descarga, tokenización, ejecución) y es un punto de partida para portar otros modelos de la familia Qwen3 a DXNN.

## Benchmarks y rendimiento

Datos publicados por el autor en una DX-M1 M.2 (PCIe 3.0 x4) con host Ryzen 5 9600X, `dx_open_llm` de `dx-open-runtime`, prompt de 128 tokens de WikiText-2 y 128 tokens greedy (mediana de 3 ejecuciones, 59-61 °C):

| Metrica | Valor |
|---|---:|
| Decodificacion (`--fast --spin-us 2000`, KV FP32) | 9,77 tok/s (102,3 ms/tok) |
| Decodificacion (`--async-reap`, bit-exacta vs KV FP32) | 9,92 tok/s (100,8 ms/tok) |
| Decodificacion (`--kv-dtype int8`) | 10,14 tok/s (98,7 ms/tok) |
| Huella en NPU | 3,35 GiB (56 grafos, carga de 2,18-2,26 s) |
| WikiText-2 KL / top-1 (4.088 filas) | 0,0382 / 91,3 % |
| Chat KL / top-1 (315 filas) | 0,0485 / 92,1 % |
| Comprobacion de razonamiento en silicio real (7 items, EN/KO) | 6/7 (el septimo se corto por limite de tiempo; FP32: 6/7) |

Las metricas de KL y top-1 se midieron en firmware 2.8.1 con `dx_open_llm` v0.5.0. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- NPU: DEEPX DX-M1, con 3,35 GiB de DRAM de NPU ocupados por los 56 grafos residentes; no se requiere intercambio de bancos.
- Host: Ubuntu 26.04 x86-64 con soporte AVX2/FMA y `curl`; el autor emplea un Ryzen 5 9600X como host de referencia.
- Interfaz: tarjeta M.2 con PCIe 3.0 x4.
- Software: `dx-open-runtime` v0.7.4 con `dxm1-open`, mas `uv` 0.14.0 y `huggingface-hub` para la descarga.
- VRAM en GPU dedicada: no aplica a esta build; los grafos DXNN son específicos de la NPU DX-M1. Para el modelo base en GPU no se proporcionan requisitos.
- Despliegue: `dx_open_llm --pack model/pack --graphs model/graphs --ids prompt.ids --ctx ... --max-new ... --output out`. No se indica soporte de vLLM, llama.cpp, Ollama ni TGI para esta build.
- Latencia y rendimiento: 9,77-10,14 tokens/s de decodificación (98,7-102,3 ms/token) según la configuración de KV y reaping.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Plataforma | Rendimiento publicado |
|---|---|---|---|---|---|
| Qwen3-4B-Thinking-2507-DEEPX (esta ficha) | 4,0B (3,6B sin embeddings) | 262.144 nativos en el base; 2.176 en el ejemplo de NPU | Apache 2.0 | NPU DEEPX DX-M1 | ~10 tok/s, KL 0,0382 WikiText-2 |
| Qwen/Qwen3-4B-Thinking-2507 (base) | 4,0B (3,6B sin embeddings) | 262.144 nativos | Apache 2.0 | GPU/CPU (PyTorch) | No disponible en la informacion proporcionada |
| Qwen3-4B-Thinking (generacion anterior) | 4,0B | No disponible | Apache 2.0 | GPU/CPU | Inferior en razonamiento según la model card del 2507 |

No se dispone de datos de rendimiento equiparables para otras alternativas de borde en NPU del mismo fabricante ni para el modelo base en GPU, por lo que la comparativa cuantitativa se limita a lo indicado.

## Limitaciones y advertencias

- Sesgos: no documentados en la model card; el modelo base hereda los sesgos de su dataset de entrenamiento, cuya composición no se detalla.
- Alucinación: es un modelo de 4B con razonamiento forzado; puede generar cadenas de razonamiento plausibles pero incorrectas, especialmente en dominios no cubiertos. La model card del base recomienda su uso en tareas de razonamiento complejas y advierte de una longitud de pensamiento mayor.
- Contexto en esta build: aunque el base soporta 262.144 tokens, los grafos compilados se demuestran con `--ctx 2176`; no se indica el máximo real alcanzable por la NPU ni el coste de aumentarlo.
- Idiomas: no hay una lista oficial de idiomas soportados; las pruebas solo cubren inglés y coreano.
- Modo pensamiento obligatorio: no existe modo instruct sin thinking; las respuestas incluyen razonamiento antes del resultado, con mayor consumo de tokens y latencia.
- Coste de la cuantización: la divergencia KL de 0,0382 y la coincidencia top-1 de 91,3 % implican que aproximadamente uno de cada once tokens difiere respecto a FP32; en tareas sensibles conviene validar la salida.
- Rango de licencia: Apache 2.0 permite uso comercial con atribución y aviso de cambios; el repositorio incluye LICENSE y NOTICE, y se recomienda revisarlos.
- Marcas: proyecto comunitario independiente no afiliado ni patrocinado por DEEPX Co., Ltd.; DX-M1 y DEEPX son marcas de dicha empresa.
- Producción: la librería `dxrt` y los grafos son específicos de la NPU DX-M1; no hay portabilidad directa a GPU ni a CPU sin recompilar el modelo base.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-Thinking-2507-DEEPX
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Thinking-2507
- Revisión del modelo base referenciada: https://huggingface.co/Qwen/Qwen3-4B-Thinking-2507/tree/768f209d9ea81521153ed38c47d515654e938aea
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/qwen3-4b-thinking-2507-deepx/
- Runtime abierto: https://github.com/XylolabsInc/dx-open-runtime
- Script de instalacion del runtime: https://raw.githubusercontent.com/XylolabsInc/dx-open-runtime/v0.7.4/scripts/install.sh
- Repositorio de la herramienta de cuantizacion del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog de Qwen3: https://qwenlm.github.io/blog/qwen3/
- Repositorio de Qwen3: https://github.com/QwenLM/Qwen3
- Documentacion de Qwen: https://qwen.readthedocs.io/en/latest/
- Chat de Qwen: https://chat.qwen.ai/
- Paper referenciado en las etiquetas: https://arxiv.org/abs/2505.09388
