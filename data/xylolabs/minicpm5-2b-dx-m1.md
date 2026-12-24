# Xylolabs/MiniCPM5-2B-DX-M1

## Resumen

MiniCPM5-2B-DX-M1 es una version cuantizada y empaquetada en grafos DXNN de openbmb/MiniCPM5-2B, preparada por Xylolabs para ejecutarse en la NPU de borde DEEPX DX-M1 mediante el runtime dx-open-runtime. El modelo base tiene 2.000 millones de parametros y este repositorio distribuye los grafos de prompt y de decodificacion en precisiones de 6 y 8 bits (W6/W8), junto con un pack de host que contiene el tokenizer y los componentes que se ejecutan en CPU.

El paquete no es un checkpoint convencional de transformers: contiene 143 grafos de decodificacion y 168 grafos de prompt que procesan 16 tokens por llamada, mientras que el host se encarga de embeddings, normalizaciones, atencion, muestreo y, en la capa 7 y en los grafos de prompt, de los 8 mayores valores de entrada de `down` por token. Esta division permite ejecutar un LLM de 2B en una NPU de bajo consumo con un rendimiento medido de 17,9 tokens/s en decodificacion.

Es relevante para desarrolladores que trabajan en inferencia en el borde con hardware DEEPX, porque demuestra un flujo completo de despliegue (descarga, compilacion del runtime en Rust y ejecucion) con metricas de fidelidad frente a FP32 y una memoria de NPU de 3,08 GiB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer del modelo base openbmb/MiniCPM5-2B (sin detallar en la informacion disponible); empaquetado como grafos DXNN para NPU DX-M1 |
| Parametros totales | 2B (segun el nombre del modelo base; no se detalla en la model card) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 1.024 tokens en los benchmarks (`--ctx 1024`); la tabla RoPE cubre 8.192 posiciones |
| Tipos de cuantizacion | W6 y W8 (grafos DXNN de 6 y 8 bits) |
| Idiomas soportados | no disponibles (los tests de respuesta incluyen EN/KO) |
| Licencia | Apache 2.0 |
| Formato de pesos | Grafos DXNN (`graphs/`, `prefill_s16/`) y pack de host (`pack/`); no se distribuyen safetensors ni GGUF |

## Arquitectura y entrenamiento

El repositorio no entrena un modelo nuevo: cuantiza openbmb/MiniCPM5-2B (commit `42433e90dad9`) y lo compila en grafos DXNN para la NPU DX-M1. La ejecucion es hibrida: la NPU ejecuta las proyecciones pesadas en W6/W8 y el host (CPU) calcula embeddings, normas, atencion, muestreo y, en la capa 7 y en los grafos de prompt, los 8 mayores valores de entrada de `down` de cada token. Hay 143 grafos de decodificacion y 168 grafos de prompt, estos ultimos con un tamanio de bloque de 16 tokens por llamada.

Los datos de entrenamiento del modelo base no se detallan en la informacion disponible. Tampoco se documenta si el modelo base uso RLHF, DPO u otra etapa de alineamiento. La innovacion tecnica del paquete es la division de trabajo NPU/host y la cuantizacion W6/W8 con verificacion de fidelidad frente a PyTorch FP32 (KL y top-1 sobre WikiText-2 y sobre un conjunto de chat).

## Capacidades

- Generacion de texto autoregresiva con decodificacion greedy (los benchmarks usan 128 tokens greedy).
- Razonamiento con modo "thinking" activable y desactivable; se evaluo con y sin thinking.
- Capacidad multilingue parcial: las pruebas de respuesta incluyen ingles y coreano (EN/KO).
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni matematica especifica en la informacion disponible.
- Ejecucion en NPU de borde DX-M1 con runtime dx-open-runtime (Rust) y driver dxm1-open.

## Casos de uso

- Asistente conversacional local en dispositivos con NPU DX-M1: el paquete permite ejecutar un LLM de 2B con 1.024 tokens de contexto en un modulo M.2 de bajo consumo, util para interfaces de voz o texto sin conexion a la nube.
- Generacion de respuestas en aplicaciones de borde con restricciones de energia: 17,9 tokens/s y 3,08 GiB de memoria de NPU encajan en equipos industriales o embebidos donde no hay GPU.
- Clasificacion y resumen de documentos cortos en el dispositivo: con 8.192 posiciones en la tabla RoPE y contexto configurable, se pueden procesar notas o correos breves localmente.
- Prototipado de pipelines de IA en el borde para investigacion: el repositorio incluye el tokenizer y el codigo de compilacion del runtime, lo que facilita reproducir los benchmarks y medir fidelidad frente a FP32.
- Evaluacion de cuantizacion W6/W8 en hardware DEEPX: los datos de KL y top-1 permiten comparar el impacto de la cuantizacion antes de desplegar en produccion.
- Integracion en sistemas de automatizacion con requisitos de privacidad: al ejecutarse en local, evita enviar datos sensibles a servicios externos.
- Educacion y demostraciones de inferencia en NPU: el flujo de uso con `hf download`, compilacion de `dx_open_llm` y ejecucion con `--ids prompt.ids` sirve como ejemplo practico de despliegue.

## Benchmarks y rendimiento

Mediciones publicadas por el autor en DX-M1 M.2 (PCIe 3.0 x4, firmware 2.8.1) con Ryzen 5 9600X, `dxm1-open 3.2.3` y `dx_open_llm` v0.5.0, sobre un prompt de 128 tokens de WikiText-2 y 128 tokens greedy, `--ctx 512`, mediana de 6 ejecuciones iniciadas a 51-52 °C. KL y top-1 se comparan contra PyTorch FP32; la precision y las respuestas se ejecutaron con `--ctx 1024`.

| Metrica | Valor |
|---|---:|
| Decodificacion | 17,9 tok/s (55,8 ms/tok) |
| Primer token con prompt de 128 tokens | 974 ms |
| WikiText-2 KL / top-1, token a token (4.088 filas) | 0,0082 / 94,6% |
| WikiText-2 KL / top-1, grafos de prompt | 0,0045 / 96,1% |
| Chat KL / top-1, token a token (301 filas) | 0,0136 / 97,0% |
| Chat KL / top-1, grafos de prompt | 0,0101 / 98,0% |
| Verificacion de respuestas, thinking off (33 items, EN/KO) | 25/33 (FP32: 25/33) |
| Verificacion de respuestas, thinking on (7 items, EN/KO) | 6/7 (FP32: 5/7) |
| Memoria de NPU | 3,08 GiB (311 grafos, 2,1 s de carga) |
| Descarga | 5,2 GB (1,6 GB para el host en `pack/`) |

No se publican resultados de benchmarks estandar como MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- NPU DEEPX DX-M1 (formato M.2, PCIe 3.0 x4 en las pruebas) con firmware 2.8.1 y driver dxm1-open.
- Memoria de NPU: 3,08 GiB para los 311 grafos; la carga tarda 2,1 s.
- CPU host: Ryzen 5 9600X en los benchmarks; el host ejecuta embeddings, normas, atencion, muestreo y parte de la capa 7.
- Almacenamiento: 5,2 GB de descarga, de los cuales 1,6 GB corresponden al pack de host.
- Sistema operativo: Linux (requerido por el driver dxm1-open).
- Runtime: dx-open-runtime v0.5.0 compilado con Cargo (Rust); se usa `dx_open_llm` con `--ctx`, `--max-new`, `--fast`, `--fast-math`, `--threads` y `--spin-us`.
- No es compatible con GPU consumer ni con despliegues estandar como vLLM, llama.cpp, Ollama o TGI, ya que el formato es DXNN y depende de la NPU DX-M1.
- Latencia y throughput medidos: 55,8 ms por token en decodificacion y 974 ms hasta el primer token con prompt de 128 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / destino | Licencia | Rendimiento publicado |
|---|---|---|---|---|---|
| MiniCPM5-2B-DX-M1 (este) | 2B | 1.024 en pruebas; RoPE hasta 8.192 | Grafos DXNN para NPU DX-M1 | Apache 2.0 | 17,9 tok/s en DX-M1; KL 0,0082 en WikiText-2 |
| openbmb/MiniCPM5-2B (base) | 2B | no disponible en esta ficha | Pesos originales para GPU/CPU | Apache 2.0 | no disponible en esta informacion |
| Otros LLM de 2B en formato GGUF | ~2B | variable | llama.cpp / CPU | variable | no disponible en esta informacion |

La comparativa con alternativas concretas no esta disponible en la informacion proporcionada; el unico punto de referencia directo es el modelo base openbmb/MiniCPM5-2B, del que este repositorio es una cuantizacion.

## Limitaciones y advertencias

- El paquete solo funciona en hardware DEEPX DX-M1 con el driver dxm1-open y Linux; no es portable a GPU ni a otros aceleradores.
- `pack/`, `graphs/` y `prefill_s16/` deben descargarse juntos en una carpeta vacia; no funcionan por separado.
- El contexto practico de los benchmarks es de 1.024 tokens (`--ctx 1024`) y la tabla RoPE cubre 8.192 posiciones; no se documenta el comportamiento mas alla de ese limite.
- La fidelidad frente a FP32 no es perfecta: top-1 del 94,6% token a token en WikiText-2 y KL de 0,0082; puede haber divergencias en generaciones largas.
- La verificacion de respuestas con thinking on es de 6/7 items, con una muestra muy reducida (7 items); no es una evaluacion exhaustiva.
- No se documentan sesgos, idiomas completos ni datos de entrenamiento del modelo base; la evaluacion multilingue se limita a EN/KO.
- La licencia Apache 2.0 proviene de openbmb/MiniCPM5-2B; debe revisarse el archivo NOTICE para atribuciones.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por DEEPX Co., Ltd.; DEEPX y DX-M1 son marcas registradas de DEEPX.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que la validacion por parte de la comunidad es inexistente.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/MiniCPM5-2B-DX-M1
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-2B/tree/42433e90dad95123ab87729fd7011e7110629556
- Runtime dx-open-runtime: https://github.com/XylolabsInc/dx-open-runtime
- Driver dxm1-open: https://github.com/XylolabsInc/dx-open-driver
- Repositorio de herramientas: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: BENCHMARKS.md (en el repositorio de Hugging Face)
- Licencia: LICENSE (en el repositorio de Hugging Face)
