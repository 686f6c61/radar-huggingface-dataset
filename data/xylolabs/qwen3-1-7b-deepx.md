# Xylolabs/Qwen3-1.7B-DEEPX

## Resumen

Qwen3-1.7B-DEEPX es una compilacion de grafos DXNN del modelo Qwen/Qwen3-1.7B de Alibaba, publicada por Xylolabs para ejecutar inferencia en el acelerador NPU DEEPX DX-M1 en dispositivos de borde. No es un modelo nuevo: reutiliza los pesos del Qwen3-1.7B original, cuantizados a W6 para la fase de decodificacion y a W8 para los grafos de prompt de 64 filas, y los empaqueta junto al tokenizador y los grafos de ejecucion en formato DXNN, consumible mediante la libreria `dxrt` y el binario `dx_open_llm` de `dx-open-runtime`.

El modelo base es un transformer denso de 1.700 millones de parametros de la familia Qwen3, con soporte de modo de razonamiento mediante etiquetas think. La aportacion de Xylolabs es el pipeline de cuantizacion (Tensix BFP-GPTQ) y la generacion de grafos optimizados para el NPU DX-M1, orientados a despliegues con poca memoria y sin GPU.

Es relevante ahora porque los NPU de borde de nueva generacion (DX-M1) permiten ejecutar LLM de 1-2 mil millones de parametros en hardware de bajo consumo con latencias de decodificacion cercanas a 42 ms por token. El paquete ocupa 7,0 GB en el repositorio y la propia model card limita la longitud de contexto util a 1.024 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3) compilado a grafos DXNN para NPU DEEPX DX-M1 |
| Parametros totales | 1,7 mil millones (base Qwen/Qwen3-1.7B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 1.024 tokens (limite indicado en la model card) |
| Tipos de cuantizacion | W6 en grafos de decode y W8 en grafos de prompt de 64 filas |
| Idiomas soportados | no disponible (heredados del modelo base Qwen3-1.7B; no detallados en la ficha) |
| Licencia | Apache-2.0 (heredada de Qwen/Qwen3-1.7B) |
| Formato de pesos | Grafos DXNN (libreria `dxrt`), con tokenizador en `pack/tokenizer.json`; no hay safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3-1.7B, un transformer decoder-only denso de la serie Qwen3. Xylolabs no ha reentrenado el modelo: ha aplicado su pipeline `tensix-bfp-gptq` para cuantizar los pesos a W6 (decodificacion) y W8 (prompt) y ha compilado ambos caminos a grafos DXNN para el NPU DX-M1. El paquete principal coloca los grafos de prompt de 64 filas junto a los grafos de decode en el directorio `graphs/`; existen variantes `t5/` y `t5.5/` con sus propios `pack` y `graphs`.

No hay informacion publica en la model card sobre el dataset de entrenamiento, el numero de tokens vistos, ni sobre fases de RLHF o DPO, puesto que esos datos corresponden al modelo base y no se detallan aqui. La innovacion tecnica principal del paquete es la generacion de grafos de prompt en bloque (64 filas) frente a la ejecucion token a token: segun los datos de la model card, los grafos de prompt mejoran la precisión respecto al camino token a token (KL de 0,0304 frente a 0,0444 en WikiText-2) y reducen la latencia hasta el primer token.

## Capacidades

- Generacion de texto autoregresiva sobre Qwen3-1.7B, con modo de razonamiento activado mediante etiquetas think.
- Razonamiento de varios pasos y matematicas basicas, heredados del modelo base.
- Generacion y comprension de codigo, en la medida en que lo soporta el modelo base.
- Conversacion multiturno dentro de la ventana de 1.024 tokens.
- Ejecucion en NPU de borde con grafos precompilados (prefill y decode) mediante `dx_open_llm`.
- Soporte multilingue no detallado en la ficha; depende de la cobertura de idiomas del Qwen3-1.7B original.
- No se documenta soporte de tool calling, function calling, vision ni audio en esta ficha.

## Casos de uso

- Asistente local en dispositivos de borde sin GPU: el paquete permite ejecutar un LLM de 1,7B en un NPU DX-M1 con 2,55 GiB de memoria NPU, adecuado para cajas, kioscos o equipos embebidos con pocos recursos.
- Clasificacion y extraccion de informacion en documentos cortos: con contexto de 1.024 tokens, el modelo sirve para resumir, etiquetar o extraer campos de correos, tickets y fichas de menos de un millar de tokens.
- Generacion de respuestas en asistentes de voz o chat de dispositivo: los 42 ms por token de decodificacion permiten respuestas percibidas como interactivas en un asistente de sala o automocion.
- Prototipado de agentes locales de bajo consumo: aunque la ficha no documenta tool calling, se puede envolver el modelo en un orquestador externo que gestione herramientas y use el NPU solo para el tramo generativo.
- Evaluacion de cuantizacion W6/W8 en hardware de borde: el paquete incluye metricas de KL y top-1 frente a BF16, util para equipos que comparan precision y latencia en NPU.
- Formacion y demos de despliegue en NPU: la guia de inicio rapido y el repositorio `dx-open-suite` permiten reproducir el flujo completo (descarga, tokenizacion, prefill y decode) en Ubuntu x86-64 con AVX2/FMA.

## Benchmarks y rendimiento

Rendimiento medido con 128 tokens de prompt y 128 tokens de salida, `dx-open-runtime` v0.7.4, 28 de diciembre de 2026:

| Filas de prompt | Primer token (ms) | Decode (ms/token) | Memoria NPU |
|---|---:|---:|---:|
| 64 | 415,2 | 42,07 | 2,55 GiB |

DEEPX v0.4.3 alpha reporta 373 ms hasta el primer token en un PC con Intel Core Ultra 7 265K, segun el enlace de la comunidad DEEPX.

Precision respecto al modelo base en BF16:

| Camino de precision | WikiText-2 KL / top-1 | Chat KL / top-1 |
|---|---:|---:|
| Token a token | 0,0444 / 90,75 % | 0,0333 / 94,95 % |
| Grafos de prompt (continuacion) | 0,0304 / 92,55 % | 0,0114 / 97,37 % |

Las respuestas greedy evaluadas dieron 30/33 aciertos con grafos de prompt, 29/33 token a token y 29/33 en BF16; las variantes `t5.5/` y `t5/` obtuvieron 26/33 y 25/33 respectivamente. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- NPU DEEPX DX-M1 como destino principal; la model card reporta 2,55 GiB de memoria NPU para el perfil de 64 filas de prompt.
- No requiere GPU: la ejecucion es en NPU mas CPU anfitriona; se ha validado en Ubuntu 26.04 x86-64 con instrucciones AVX2/FMA.
- Tampoco cabe plantearlo en GPU consumer: el formato de pesos es DXNN, no safetensors ni GGUF, por lo que no es directamente ejecutable en llama.cpp, Ollama, vLLM ni TGI.
- Despliegue mediante `dx-open-runtime` v0.7.4 (binario `dx_open_llm`), instalado con el script oficial; el paquete se descarga con `hf download` y ocupa 7,0 GB en el repositorio.
- Latencia de referencia: 415,2 ms hasta el primer token y 42,07 ms por token en el perfil de 64 filas de prompt con 128 tokens de salida; DEEPX reporta 373 ms hasta el primer token en un Core Ultra 7 265K.
- Se recomienda usar el directorio `pack/` y `graphs/` del paquete principal; para las variantes `t5/` y `t5.5/` hay que usar sus propios directorios y omitir `--prefill`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Ejecucion en NPU DX-M1 |
|---|---|---|---|---|---|
| Qwen3-1.7B-DEEPX (este) | 1,7B | 1.024 tokens | DXNN (W6/W8) | Apache-2.0 | Si, via `dx-open-runtime` |
| Qwen/Qwen3-1.7B (base) | 1,7B | Contexto nativo del Qwen3 (no detallado en esta ficha) | Safetensors BF16 | Apache-2.0 | No directa; requiere compilacion a DXNN |
| Variantes `t5/` y `t5.5/` de este mismo paquete | 1,7B | 1.024 tokens | DXNN | Apache-2.0 | Si, con menor precision (25/33 y 26/33) |

No se dispone de datos publicados en la model card sobre otros modelos de borde comparables en NPU DX-M1; la comparativa se limita al modelo base y las variantes del propio paquete.

## Limitaciones y advertencias

- Ventana de contexto muy reducida: 1.024 tokens, lo que descarta tareas de documento largo, RAG con muchos fragmentos o conversaciones extensas.
- Cuantizacion agresiva (W6 en decode): la precision cae frente a BF16 en algunas respuestas greedy (29/33 frente a 30/33 con grafos de prompt); conviene validar el caso de uso concreto.
- Dependencia fuerte de hardware y sistema: Ubuntu 26.04 x86-64 con AVX2/FMA, runtime `dx-open-runtime` v0.7.4 y NPU DX-M1; no hay caminos alternativos documentados.
- El paquete puede cambiar con frecuencia (changelog con actualizaciones el 27 y 28 de diciembre de 2026); hay que fijar version de runtime y volver a descargar si los grafos son antiguos.
- Licencia Apache-2.0 heredada de Qwen/Qwen3-1.7B; hay que revisar el fichero NOTICE para obligaciones de atribucion.
- Proyecto comunitario independiente: no esta afiliado ni respaldado por DEEPX Co., Ltd.; DEEPX y DX-M1 son marcas de DEEPX.
- No se documentan sesgos, idiomas soportados ni comportamiento de alucinacion en la ficha; hay que asumir los del Qwen3-1.7B base.
- El modelo no incluye tool calling ni agentes nativos en la documentacion; cualquier flujo de agentes debe orquestarse fuera.
- La model card incluye instrucciones de instalacion via `curl | bash`; en produccion conviene auditar los scripts y fijar versiones.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-1.7B-DEEPX
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Revision del modelo base usada como licencia: https://huggingface.co/Qwen/Qwen3-1.7B/tree/70d244cc86ccca08cf5af4e1e306ecf908b1ad5e
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/qwen3-1.7b-deepx/
- Repositorio dx-open-suite: https://github.com/XylolabsInc/dx-open-suite
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Script de instalacion de dx-open-runtime: https://raw.githubusercontent.com/XylolabsInc/dx-open-runtime/v0.7.4/scripts/install.sh
- Benchmark de DEEPX: https://community.deepx.ai/t/88
