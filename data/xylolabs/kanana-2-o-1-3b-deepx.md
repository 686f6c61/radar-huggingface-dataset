# Xylolabs/kanana-2-o-1.3b-DEEPX

## Resumen

kanana-2-o-1.3b-DEEPX es un paquete de cuantizacion INT8 en formato DXNN v9 publicado por Xylolabs a partir del modelo base kakaocorp/kanana-2-o-1.3b de Kakao. No es un modelo entrenado desde cero, sino una conversion del modelo omni-modal (texto, vision y audio) a grafos ejecutables sobre las NPU DEEPX DX-M1 mediante el runtime dx-open-runtime. El pack incluye el decodificador de texto coreano/ingles, la torre de vision y la torre de audio, repartidos en 431 grafos de NPU.

Su relevancia radica en que demuestra la ejecucion de un modelo multimodal de 1.3B parametros en hardware de borde de bajo consumo (tarjeta M.2 PCIe Gen3 x4) con un consumo de memoria residente de 1.212 GiB para decodificacion de texto, 0.100 GiB para vision y 0.107 GiB para audio. El proyecto es una iniciativa comunitaria independiente, sin afiliacion con DEEPX Co., Ltd.

El modelo esta pensado para despliegues en edge con NPU dedicada, no para servidores GPU, y su licencia es la Kanana Open License Agreement heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo multimodal omni-modal (texto + vision + audio) con decodificador transformer y torres de vision y audio; el modelo base es kanana-2-o-1.3b |
| Parametros totales | 1.3B (segun el nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | No especificada de forma oficial; los benchmarks usan contexto de 512 tokens con --ctx 512 |
| Tipos de cuantizacion | INT8 (DXNN v9); el modelo base se distribuye en BF16/FP32 para comparacion |
| Idiomas soportados | Coreano e ingles (segun la model card: "Korean/English text decoder") |
| Licencia | Kanana Open License Agreement (license: other) |
| Formato de pesos | DXNN v9 (grafos de NPU DEEPX); no safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base kakaocorp/kanana-2-o-1.3b es un modelo omni-modal de 1.3B parametros que combina un decodificador de texto con torres de vision y audio. La version DEEPX no aporta informacion sobre el entrenamiento del modelo base (numero de tokens, composicion del dataset, RLHF/DPO), por lo que estos datos no estan disponibles en la informacion proporcionada.

La innovacion tecnica de esta ficha es la conversion a 431 grafos de NPU DXNN v9 para el acelerador DEEPX DX-M1, ejecutables con dx-open-runtime. El pack separa las tres modalidades: decodificador de texto (1.212 GiB en decodificacion, 2.269 GiB con prefill), torre de vision (0.100 GiB) y torre de audio (0.107 GiB). La cuantizacion INT8 mantiene una fidelidad alta frente a FP32: KL de 0.00564 en WikiText-2 (94.52% top-1) y 0.00551 en un conjunto de 8 prompts de chat (93.95% top-1), con coseno de 0.989223 en vision y 0.999251 en audio.

## Capacidades

- Generacion de texto en coreano e ingles con decodificador cuantizado INT8.
- Procesamiento de imagen mediante torre de vision (evaluada con imagenes COCO).
- Procesamiento de audio y transcripcion voz-a-texto (evaluada con una locucion de LibriSpeech de 11.065 s, WER 0.00% frente a FP32).
- Razonamiento multimodal combinando texto, vision y audio en un mismo pipeline.
- Ejecucion en NPU de borde DEEPX DX-M1 con runtime dx-open-runtime.
- No se documenta soporte de tool calling, function calling, agentes ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Asistentes de voz en dispositivos de borde: el modelo puede transcribir audio (WER 0.00% en la prueba de LibriSpeech) y responder en texto coreano/ingles ejecutandose en una NPU DX-M1 de bajo consumo, adecuado para electrodomesticos o terminales industriales.
- Procesamiento de documentos con imagen en edge: la torre de vision (0.100 GiB) permite extraer informacion de imagenes COCO en el propio dispositivo sin enviar datos a la nube.
- Atencion al cliente en coreano/ingles: el decodificador de texto con 512 tokens de contexto y 19.12 tokens/s puede gestionar conversaciones multi-turno en entornos con NPU dedicada.
- Clasificacion y resumen multimodal en fabrica: combinando audio y vision en un mismo pack se pueden monitorizar lineas de produccion con inspeccion visual y alertas por voz.
- Traduccion y transcripcion en tiempo real en kioscos: el soporte coreano/ingles y la torre de audio permiten transcripcion y traduccion local con latencia controlada (TTFT de 840.68 ms).
- Prototipado de modelos omni-modales en hardware DEEPX: util para equipos que evaluan el rendimiento de DX-M1 antes de comprometerse con un despliegue mayor, gracias a los benchmarks publicados y al runtime abierto.

## Benchmarks y rendimiento

Medidos en una tarjeta DEEPX DX-M1 M.2 (PCIe Gen3 x4, firmware 2.7.6, host Ryzen 5 9600X) con dx-open-runtime sobre driver v2.7.0:

| Metrica | Valor |
|---|---|
| Memoria residente DX-M1 (texto, decodificacion) | 1.212 GiB |
| Memoria residente DX-M1 (texto, con prefill) | 2.269 GiB |
| Memoria residente DX-M1 (vision) | 0.100 GiB |
| Memoria residente DX-M1 (audio) | 0.107 GiB |
| TTFT texto | 840.68 ms |
| Velocidad de decodificacion de texto | 19.12 tokens/s |
| KL WikiText-2 vs FP32 | 0.00564 (94.52% top-1) |
| KL 8-prompt chat vs FP32 | 0.00551 (93.95% top-1) |
| Acierto greedy EN/KO (33 items) | 28/33 (igual que BF16) |
| Coseno vision vs FP32 (4 imagenes COCO) | 0.989223 |
| Coseno audio vs FP32 (139 tokens) | 0.999251 |
| WER audio-a-texto end-to-end | 0.00% (coincidencia exacta con FP32) |

No se han publicado resultados de benchmarks academicos estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- NPU objetivo: DEEPX DX-M1 en formato M.2 (PCIe Gen3 x4), firmware 2.7.6, driver v2.7.0.
- Memoria residente en DX-M1: 1.212 GiB para decodificacion de texto, 2.269 GiB con prefill, 0.100 GiB para vision y 0.107 GiB para audio.
- Host de referencia: Ryzen 5 9600X.
- No cabe en GPU consumer (RTX 4090, etc.) en formato DXNN; requiere el runtime dx-open-runtime y la NPU DX-M1.
- Opciones de despliegue: dx-open-runtime con los binarios dxm1_new_rt, kanana_vis_enc y kanana_aud_enc compilados contra el runtime. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: TTFT de 840.68 ms y 19.12 tokens/s en decodificacion de texto con contexto de 512 y 128 tokens nuevos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kanana-2-o-1.3b-DEEPX | 1.3B | 512 (en benchmarks) | DXNN v9 / NPU DX-M1 | Kanana Open License | Hugging Face (Xylolabs) |
| kakaocorp/kanana-2-o-1.3b | 1.3B | no disponible | BF16/FP32 / GPU | Kanana Open License | Hugging Face (Kakao) |
| Otros modelos omni-modales de ~1.3B | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base, ya que no se dispone de datos de alternativas equivalentes en la informacion proporcionada.

## Limitaciones y advertencias

- El pack esta restringido al hardware DEEPX DX-M1 y al runtime dx-open-runtime; no es portable a GPU ni a otros aceleradores sin reconversion.
- La licencia Kanana Open License Agreement puede imponer restricciones al uso comercial; es necesario revisar el archivo LICENSE y NOTICE antes de desplegar en produccion.
- Los benchmarks publicados cubren un conjunto reducido (33 items EN/KO, 4 imagenes COCO, una locucion de LibriSpeech), por lo que la generalizacion a otros dominios no esta verificada.
- El contexto documentado en los benchmarks es de 512 tokens; no se especifica la longitud maxima real del modelo base.
- Riesgo de alucinacion no evaluado en la informacion disponible.
- Sesgos conocidos no documentados.
- El proyecto es comunitario e independiente, sin soporte oficial de DEEPX Co., Ltd.; la fiabilidad del mantenimiento del runtime no esta garantizada.
- El modelo base solo declara soporte coreano/ingles, lo que limita su uso en castellano u otros idiomas.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/kanana-2-o-1.3b-DEEPX
- Modelo base: https://huggingface.co/kakaocorp/kanana-2-o-1.3b/tree/5112669c1f031c13c2e648c23fdaaa6e33ad88e3
- Runtime dx-open-runtime: https://github.com/XylolabsInc/dx-open-runtime
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks cruzados entre NPU: https://github.com/XylolabsInc/npu-benchmarks
- BENCHMARKS.md: https://huggingface.co/Xylolabs/kanana-2-o-1.3b-DEEPX/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/Xylolabs/kanana-2-o-1.3b-DEEPX/blob/main/LICENSE
- NOTICE: https://huggingface.co/Xylolabs/kanana-2-o-1.3b-DEEPX/blob/main/NOTICE
