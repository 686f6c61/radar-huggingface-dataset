# Xylolabs/Llama-3.2-3B-Instruct-DEEPX

## Resumen

Llama-3.2-3B-Instruct-DEEPX es un empaquetado en formato DXNN v9 de 8 bits del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por Xylolabs el 14 de diciembre de 2026. No cambia los pesos por una nueva arquitectura ni introduce datos de entrenamiento propios: es una cuantizacion y conversion del checkpoint oficial de Meta (commit `0cb88a4f764b`) para ejecutarse sobre la NPU de borde DEEPX DX-M1 mediante el runtime dx-open-runtime.

El modelo original es un transformer decoder-only denso de 3.200 millones de parametros, orientado a instrucciones y con ventana de contexto de 128.000 tokens, disenado para despliegue en dispositivos con poca memoria. La utilidad de esta variante concreta es reducir la huella a 3,09 GiB de memoria NPU y ofrecer un camino de despliegue reproducible en Ubuntu x86-64 con un chip de consumo moderado, sin GPU.

Es relevante para desarrolladores que quieran ejecutar un LLM conversacional en hardware de bajo consumo: la ficha del autor publica metricas concretas de latencia, throughput y fidelidad frente al modelo de 8 bits original (KL de 0,00132 sobre WikiText-2 y 98,63 % de coincidencia top-1). El proyecto es una comunidad independiente y no esta afiliado a DEEPX. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (base: Llama 3.2 3B Instruct); grafo convertido a DXNN v9, 8 bits |
| Parametros totales | 3.200 millones (heredados del modelo base) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Modelo base: 128.000 tokens; las metricas publicadas usan contexto 512 |
| Tipos de cuantizacion | Solo INT8 (pack DXNN v9) |
| Idiomas soportados | No disponible en la model card (el modelo base de Meta declara 8 idiomas) |
| Licencia | Llama 3.2 Community License, con Llama 3.2 Acceptable Use Policy |
| Formato de pesos | DXNN (pack de graphs y tokenizer); no se distribuye en safetensors ni GGUF |
| Biblioteca | dxrt (dx-open-runtime) |
| Hardware objetivo | DEEPX DX-M1 (NPU de borde) |
| Tamano del repositorio | 6,9 GB |

## Arquitectura y entrenamiento

El modelo subyacente es Llama-3.2-3B-Instruct, un transformer decoder-only denso con normalizacion RMSNorm, RoPE por capas y atencion causal, afinado para seguir instrucciones con plantilla de chat basada en etiquetas de cabecera (`start_header_id`, `end_header_id`, `eot_id`). La model card no describe el proceso de entrenamiento: ni datos de preentrenamiento, ni numero de tokens, ni detalles de RLHF o DPO.

Sobre esa base, Xylolabs no entrena sino que convierte la red a un grafo DXNN v9 cuantizado a 8 bits para el compilador y runtime de DEEPX. El pack contiene graficos de prompt (prefill) con anchos configurables —la ultima revision habilita grafos de 64 filas, ampliando los de 16 filas— y una ruta de decodificacion token a token. La inferencia se invoca vía `dx_open_llm`, con opciones `--prefill`, `--ctx`, `--max-new`, `--fast`, `--spin-us`, `--fast-math` y `--threads`, y usa `tokenizer.json` del propio pack para construir las secuencias de entrada. No se documentan innovaciones tecnicas adicionales como decodificacion especulativa, atencion lineal ni mecanismos tipo mixture-of-experts.

## Capacidades

- Generacion de texto conversacional en formato instruct siguiendo la plantilla de chat de Llama 3.2.
- Razonamiento ligero, redaccion y respuesta a preguntas de conocimiento general (el autor reporta 26 respuestas correctas sobre 33 en su bateria de prueba).
- Codigo y matematicas a nivel basico propio del modelo base de 3B; no hay datos especificos publicados para este empaquetado.
- Multilingue limitado, heredado del modelo base; la model card de esta variante no declara idiomas.
- Ejecucion en NPU DX-M1 con ruta de prefill separada de la de decodificacion y ancho de filas configurable.
- Sin vision, sin audio, sin modo de razonamiento extendido adicional (no se mencionan etiquetas think) y sin soporte documentado de tool calling ni de agentes; la plantilla de chat es compatible con roles sistema/usuario/asistente.
- Integracion con `hf download`, `tokenizers<1` y la CLI `dx_open_llm` del runtime.

## Casos de uso

- Asistente conversacional embebido en un dispositivo de borde con NPU DX-M1: el pack ocupa 3,09 GiB de memoria NPU y funciona con un runtime ligero sin GPU, lo que permite respuestas locales sin conexion.
- Chat de soporte en caja (kiosco, terminal en tienda, dispositivo industrial): el modelo responde en castellano y otros idiomas del base, con latencia de decodificacion de 87,79 ms/token que resulta aceptable para interacciones cortas en texto.
- Generacion de borradores de correo, anuncios o documentacion interna: peticiones de escritura de hasta un par de centenas de tokens encajan en la ventana de 512 tokens usada en las metricas y en la capacidad de generacion del modelo.
- Clasificacion y etiquetado ligero mediante prompts: resumen de tickets, extraccion de categorias y reformulacion de frases cortas en un flujo de preprocesado local antes de enviar datos a la nube.
- Prototipado academico e investigacion sobre cuantizacion y despliegue en NPU: el pack incluye ficheros de benchmark y manifiesto de archivos, lo que facilita reproducir latencias y fidelidad (KL/top-1) frente al modelo de 8 bits.
- Punto de partida para agentes de codigo sobre hardware de bajo coste: aunque el modelo no documenta tool calling, la tarjeta incluye un prompt reproducible para automatizar la descarga y la ejecucion con agentes.
- Validacion de pipelines de cuantizacion antes de llevar un 3B a produccion en DX-M1: se puede comparar el pack contra la referencia y decidir si el formato 8 bits de DXNN es adecuado.

## Benchmarks y rendimiento

Datos publicados por el autor, medidos sobre DX-M1 a contexto 512, con 128 tokens de prompt y 128 tokens de generacion greedy, mediana de cuatro ejecuciones por ancho, con fecha 27 de diciembre de 2026:

| Metrica | Valor |
|---|---:|
| Primer token | 967,1 ms (1.303,7 ms con 16 filas) |
| Decodificacion | 11,39 tok/s (87,79 ms/token) |
| Memoria NPU | 3,09 GiB |
| WikiText-2 KL / top-1 | 0,00132 / 98,63 % |
| Chat KL / top-1 | 0,00230 / 99,38 % |
| Respuestas correctas | 26/33 |

El autor menciona ademas que DEEPX v0.4.3 alpha informa de 590 ms hasta el primer token en su PC. No se publican resultados de benchmarks publicos estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/NPU estimada: 3,09 GiB de memoria NPU en formato DXNN v9 de 8 bits; el pack descargado ocupa 6,9 GB en disco.
- Hardware recomendado: NPU DEEPX DX-M1 con runtime dx-open-runtime v0.7.2 (y el paquete `dxm1-open` del propio runtime).
- No cabe en GPU de consumo bajo el runtime dx-open-runtime: el runtime esta orientado a la NPU DX-M1 y no se documentan backends CUDA, ROCm ni Metal; para uso en consumer GPU habria que recurrir al checkpoint safetensors de meta-llama/Llama-3.2-3B-Instruct, que exige aproximadamente 6-7 GB de VRAM en 16 bits (o menos con cuantizaciones comunitarias GGUF/AWQ, no publicadas por el autor).
- Host de desarrollo: Ubuntu 26.04 x86-64 con AVX2/FMA, `curl`, `uv` 0.14.0, `huggingface-hub` y `tokenizers<1`; las ejecuciones de benchmark usan 6 hilos.
- Latencia y throughput: primer token en 967,1 ms; decodificacion a 87,79 ms/token (11,39 tok/s); con 16 filas de prompt el primer token sube a 1.303,7 ms.
- Despliegue: `dx_open_llm --pack ... --graphs ... --prefill --ids prompt.ids --ctx 512 --max-new 128 --fast --spin-us 250 --fast-math --threads 6`. No se ofrecen integraciones con vLLM, llama.cpp, Ollama ni TGI.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.2-3B-Instruct-DEEPX (este) | 3,2B denso, INT8 | 128.000 (base); 512 en pruebas | 967 ms al primer token, 11,39 tok/s en DX-M1; KL 0,00132 en WikiText-2 | Llama 3.2 Community | Repo HF de Xylolabs, runtime dx-open-runtime |
| Llama-3.2-3B-Instruct (base) | 3,2B denso, BF16 | 128.000 | No disponible para GPU en esta informacion | Llama 3.2 Community | meta-llama en Hugging Face |
| Modelos 3B de la misma familia (Llama 3.2 1B/3B en GGUF) | 1B/3B | 128.000 | No disponible | Llama 3.2 Community | Repos comunitarios |
| Otras variantes cuantizadas en 8 bits para NPU (Pytorch/AWQ/ExLlama) | 3,2B | 128.000 | No comparable en NPU DEEPX | Segun el modelo base | Repos comunitarios |

La diferencia clave frente al base no es calidad del modelo sino formato y destino: el pack DXNN esta compilado para DX-M1 y pierde portabilidad a GPU. No se publican comparativas directas del autor frente a otras cuantizaciones.

## Limitaciones y advertencias

- La cuantizacion INT8 introduce una perdida pequena pero medible: KL 0,00132 en WikiText-2 y 0,00230 en chat, con 98,63 % y 99,38 % de coincidencia top-1 respectivamente.
- La ventana efectiva comprobada en las metricas es de 512 tokens; no hay datos publicados de comportamiento con prompts largos ni de grafo de contexto extendido en este pack.
- 26 respuestas correctas de 33 en la bateria del autor: el modelo de 3B alucina y falla en preguntas factuales, por lo que no es fiable como fuente de conocimiento.
- No hay soporte documentado de tool calling, function calling, agentes multietapa ni vision/audio; no se menciona formato de pensamiento ni etiquetas think.
- Requiere hardware DEEPX DX-M1 y Ubuntu 26.04 x86-64 con AVX2/FMA: no es portable a GPU de consumo sin volver al checkpoint base.
- El pack tiene 6,9 GB en disco para 3,09 GiB de memoria NPU: el sobrecoste de empaquetado es relevante en dispositivos con almacenamiento ajustado.
- Licencia Llama 3.2 Community con su Acceptable Use Policy: el uso comercial esta sujeto a los terminos de Meta, y las modificaciones de empaquetado se rigen por el NOTICE del proyecto.
- Proyecto comunitario independiente, sin afiliacion ni respaldo de DEEPX Co., Ltd.; DEEPX y DX-M1 son marcas registradas de terceros.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta, y cambios recientes (grafos de 64 filas en la ultima revision): la estabilidad del runtime v0.7.2 debe validarse en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Llama-3.2-3B-Instruct-DEEPX
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct/tree/0cb88a4f764b/0cb88a4f764b
- Guia del Model Zoo: https://modelzoo.xylolabs.com/m/llama-3.2-3b-instruct-deepx/
- Repositorio dx-open-suite: https://github.com/XylolabsInc/dx-open-suite
- Repositorio dx-open-runtime: https://github.com/XylolabsInc/dx-open-runtime
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Script de instalacion del runtime: https://raw.githubusercontent.com/XylolabsInc/dx-open-runtime/v0.7.2/scripts/install.sh
- Licencia: LICENSE y USE_POLICY.md en el repositorio del modelo
- Politica de uso de Llama 3.2: https://www.llama.com/llama3_2/use-policy
