# Xylolabs/Qwen3-1.7B-DX-M1

## Resumen

Qwen3-1.7B-DX-M1 (publicado como Qwen3-1.7B-DEEPX) es una version cuantizada a 6 bits del modelo Qwen/Qwen3-1.7B de Alibaba, empaquetada en grafos DXNN para la NPU DEEPX DX-M1 y distribuida por Xylolabs. No es un modelo nuevo: es una compilacion optimizada del checkpoint original (commit `70d244cc86cc`) para ejecutar las proyecciones lineales y la LM head sobre la NPU, dejando en el host las embeddings, normalizaciones, RoPE, atencion sobre la cache KV y el muestreo.

La relevancia de esta ficha radica en que permite ejecutar un transformer de 1.700 millones de parametros en una NPU de borde de bajo consumo a unos 24 tokens por segundo en decodificacion, con una huella de grafos de 1,21 GiB en 6 bits. Es un caso de estudio de cuantizacion post-entrenamiento agresiva (W6, con variantes W5.5 y W5.0) orientada a hardware especifico, con perdida de calidad medida frente a FP32.

El proyecto es independiente de DEEPX Co., Ltd. y se distribuye bajo Apache 2.0 heredando la licencia del modelo base. El repositorio ocupa 7,0 GB e incluye el runtime dx-open-runtime y el pack de tokenizer.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), exportado a grafos DXNN para NPU DX-M1 |
| Parametros totales | 1,7 mil millones (modelo base Qwen/Qwen3-1.7B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens en el ejemplo de ejecucion publicado; no se especifica el maximo soportado por el runtime |
| Tipos de cuantizacion | W6 (build principal, 1,21 GiB); variantes W5.5 (1,11 GiB) y W5.0 (1,01 GiB) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Grafos DXNN (.dxnn) con pack de tokenizer; runtime dxrt / dx-open-runtime v0.7.2 |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only de 1,7 mil millones de parametros de la familia Qwen3, disenado para razonamiento y generacion de texto. El trabajo de Xylolabs consiste en cuantizacion post-entrenamiento de tipo GPTQ (repositorio tensix-bfp-gptq) a precision mixta de 6 bits y particionado de la inferencia entre NPU y host: la NPU DX-M1 ejecuta las proyecciones y la LM head, y la CPU ejecuta embeddings, normas, RoPE, la atencion sobre la cache KV y el muestreo.

Se publican tres builds con distinta precision y estrategia de prefill: el build principal incluye grafos de prefill dedicados (`prefill_s16`, 1,32 GiB adicionales) que reducen el tiempo hasta el primer token a 0,64 s, mientras que las variantes `t5.5/` y `t5/` procesan el prompt token a token y tardan 4,5 s en el primer token. No se informa del numero de tokens de entrenamiento ni de si hubo RLHF o DPO: esos detalles corresponden a la documentacion del modelo base Qwen/Qwen3-1.7B y no estan en la informacion disponible.

## Capacidades

- Generacion de texto autorregresiva con cache KV gestionada en el host.
- Razonamiento y capacidades conversacionales heredadas de Qwen3-1.7B, con etiquetas think si el modelo base las emplea (no verificable en la informacion disponible).
- Ejecucion en NPU de borde (DEEPX DX-M1), con soporte de prefill en bloque (prefill_s16) para reducir el primer token.
- Decodificacion codiciosa (greedy) documentada en los benchmarks; el muestreo se realiza en el host.
- Prefill y decodificacion configurables (contexto, tokens nuevos, hilos de CPU, spin-wait).
- Tool calling, function calling, agentes e idiomas: no disponible en la informacion proporcionada.

## Casos de uso

- Asistentes embebidos en dispositivos con NPU DX-M1: el modelo se ejecuta con 1,21 GiB de grafos y ~24 tokens/s, adecuado para interfaces de voz o texto de baja latencia en hardware sin GPU.
- Generacion de texto en entornos industriales sin GPU dedicada: la partition NPU/host permite usar solo una M.2 DX-M1 y una CPU x86-64 con AVX2/FMA.
- Prototipos de chatbot local con contexto de 1024 tokens: suficiente para dialogos cortos, resumenes o respuestas guiadas en dispositivos de borde.
- Evaluacion de cuantizacion para investigadores: los ficheros BENCHMARKS.md y las variantes W6/W5.5/W5.0 permiten medir el compromiso entre memoria, velocidad y calidad (KL y top-1 frente a FP32).
- Canal de soporte de baja capacidad con respuestas deterministas: la decodificacion greedy y el prefill en bloque dan respuestas reproducibles con primera respuesta en 0,64 s.
- Educacion y experimentacion con runtimes de NPU: el quickstart de dx-open-runtime v0.7.2 permite levantar el modelo con unos pocos comandos en Ubuntu 26.04 x86-64.

## Benchmarks y rendimiento

Mediciones publicadas por el autor: DX-M1 M.2 (PCIe 3.0 x4), Ryzen 5 9600X, `dxm1-open 3.2.2`, prompt de 128 tokens, 128 tokens greedy, media de 3 ejecuciones desde <=70 °C, firmware 2.8.1. Precision medida en firmware 2.7.6 contra FP32 en 4.088 filas de WikiText-2 y 317 filas de chat, token a token.

| Metrica | Build principal | t5.5/ | t5/ |
|---|---:|---:|---:|
| Decodificacion | 23,9 tok/s (41,8 ms) | 24,3 tok/s (41,1 ms) | 24,5 tok/s (40,8 ms) |
| Primer token | 0,64 s | 4,5 s | 4,5 s |
| WikiText-2 KL / top-1 | 0,044 / 90,8 % | 0,059 / 89,3 % | 0,081 / 88,0 % |
| Chat KL / top-1 | 0,033 / 95,0 % | 0,089 / 92,4 % | 0,107 / 87,7 % |
| Respuestas (BF16: 29/33) | 29/33 | 26/33 | 25/33 |
| Grafos de decodificacion | 1,21 GiB, 6 bits | 1,11 GiB, 5,5 bits | 1,01 GiB, 5,0 bits |

El build principal anota 30/33 si se incluyen sus grafos de prefill (1,32 GiB adicionales). No se publican resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- NPU DEEPX DX-M1 (M.2, PCIe 3.0 x4) como dispositivo de ejecucion de proyecciones y LM head.
- Host x86-64 con Ubuntu 26.04, AVX2/FMA y curl; driver `dxm1-open` version 3.2.2, firmware 2.8.1 (2.7.6 para precision).
- Memoria de tarjeta/NPU: 1,21 GiB de grafos en el build principal (1,32 GiB extra con grafos de prefill) o geopend 1,11 / 1,01 GiB en las variantes t5.5 y t5.
- CPU recomendada: Ryzen 5 9600X o equivalente; 6 hilos en el ejemplo de ejecucion.
- GPU: no aplica, el runtime dx-open-runtime esta orientado a la NPU DX-M1; no se documenta ejecucion en GPU consumer.
- Despliegue: dx-open-runtime v0.7.2 (binario `dx_open_llm`), instalacion via script oficial y descarga con huggingface-hub; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Rendimiento: ~24 tokens/s en decodificacion, 0,64 s hasta el primer token con grafos de prefill en el build principal.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-1.7B-DX-M1 (esta ficha) | 1,7B, W6 | 1024 en el ejemplo | 23,9 tok/s en evaluacion DX-M1; top-1 WikiText-2 90,8 % vs FP32 | Apache 2.0 | Hugging Face, requiere DX-M1 |
| Qwen/Qwen3-1.7B (base) | 1,7B, BF16 | no confirmado en esta ficha | 29/33 respuestas en el mismo conjunto de prueba | Apache 2.0 | Hugging Face, requiere GPU/CPU |
| Variantes W5.5 / W5.0 del proyecto | 1,7B, W5.5 / W5.0 | 1024 en el ejemplo | 24,3 / 24,5 tok/s; top-1 89,3 % / 88,0 % | Apache 2.0 | Incluidas en el repo |
| Alternativas de 1-2B para NPU de borde | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo solo se distribuye como grafos DXNN especificos de la NPU DX-M1: no es portable a GPU o NPU de otros fabricantes.
- La atencion sobre la cache KV, las normas, RoPE y el muestreo se ejecutan en el host, por lo que el rendimiento real depende de la CPU del sistema.
- La cuantizacion a 6 bits (y especialmente W5.5/W5.0) introduce deriva medible: la KL frente a FP32 sube de 0,044 a 0,081 en WikiText-2 y el top-1 cae de 90,8 % a 88,0 %, con menos respuestas correctas (29 frente a 26 y 25 de 33).
- El ejemplo publicado usa contexto de 1024 tokens y 128 tokens nuevos; no se documenta el maximo de contexto del runtime.
- Riesgo de alucinacion y sesgos: no disponible en la informacion proporcionada; son los del modelo base Qwen3-1.7B.
- El proyecto es no oficial respecto a DEEPX Co., Ltd. y no cuenta con respaldo de la marca.
- No se documenta soporte de tool calling, agentes ni multilingueismo en esta version.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-1.7B-DX-M1
- Modelo base Qwen/Qwen3-1.7B: https://huggingface.co/Qwen/Qwen3-1.7B/tree/70d244cc86ccca08cf5af4e1e306ecf908b1ad5e
- Guia de ejecucion Model Zoo: https://modelzoo.xylolabs.com/m/qwen3-1.7b-deepx/
- Repositorio dx-open-suite: https://github.com/XylolabsInc/dx-open-suite
- Runtime dx-open-runtime: https://github.com/XylolabsInc/dx-open-runtime
- Proyecto tensix-bfp-gptq: https://raw.githubusercontent.com/XylolabsInc/tensix-bfp-gptq/main/assets/xylolabs-lockup.svg
- Script de instalacion: https://raw.githubusercontent.com/XylolabsInc/dx-open-runtime/v0.7.2/scripts/install.sh
- Instalador de uv: https://astral.sh/uv/0.14.0/install.sh
