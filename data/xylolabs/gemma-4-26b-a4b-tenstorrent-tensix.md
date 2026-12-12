# Xylolabs/gemma-4-26B-A4B-Tenstorrent-Tensix

## Resumen

Gemma 4 26B-A4B es un modelo multimodal de Google (image-text-to-text) publicado en 2026, y esta ficha concreta es una cuantizacion del mismo realizada por Xylolabs para aceleradores Tenstorrent Tensix (Wormhole y Blackhole). El modelo base emplea una arquitectura de mezcla de expertos (MoE) con 26 mil millones de parametros totales y 4 mil millones activos por token, segun se deduce de la nomenclatura A4B. Esta version no es un checkpoint en formato convencional, sino un conjunto de pesos empaquetados como tiles de TT-NN para ejecutarse directamente sobre hardware de Tenstorrent mediante la herramienta tensix-runner.

La relevancia de esta publicacion es doble. Por un lado, demuestra la viabilidad de ejecutar un modelo MoE multimodal de 26B en un acelerador no-GPU con cuantizacion de bloque en coma flotante (block floating point, BFP) a 4 y 8 bits, con perdidas de calidad medidas en KL respecto a BF16. Por otro, ofrece dos variantes empaquetadas (BFP4 y BFP8) con tamanos de 17,9 GB y 30,2 GB respectivamente, lo que reduce sustancialmente los requisitos de memoria frente al checkpoint original. El modelo se distribuye bajo licencia Apache 2.0, igual que el modelo base.

Es importante subrayar que esta ficha describe una cuantizacion especifica para hardware Tenstorrent, no el modelo original de Google. Para uso en GPU convencionales conviene acudir al checkpoint base google/gemma-4-26B-A4B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), multimodal image-text-to-text |
| Parametros totales | 26 mil millones (segun nomenclatura del modelo base) |
| Parametros activos | 4 mil millones (segun nomenclatura A4B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP4 (bfloat4_b) y BFP8 (bfloat8_b) con block floating point; resto de capas en bf16 |
| Idiomas soportados | no disponible en la model card (la evaluacion KL cubre ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | Tiles Tensix empaquetados (tensix_pack.json, quant4.json); no safetensors estandar pese al tag del repo; convertible a bf16 mediante tensix_bfp.packed |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos y capacidad multimodal (procesa imagen y texto para generar texto). La cuantizacion de Xylolabs aplica block floating point a las capas de atencion, a las capas MLP y a los expertos enrutados, manteniendo el resto de pesos en bf16. Los pesos se almacenan como tiles de TT-NN (formato nativo de los aceleradores Tensix) y se cargan con tensix-runner o se descomprimen a un checkpoint bf16 para su uso con Transformers.

El proceso de cuantizacion se apoya en la herramienta tensix-bfp-gptq del mismo autor, que aplica una variante de GPTQ adaptada a BFP. La calidad se mide como divergencia KL media frente a BF16 sobre 8.184 posiciones de texto en ingles (WikiText-2 test) y coreano (Wikipedia en coreano), con un limite de KL media de 1,5 veces la referencia Q4_K_M. Los resultados reportados son KL media de 0,04541 para BFP4 y 0,00268 para BFP8. No se detallan en la informacion disponible los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO).

## Capacidades

- Generacion de texto y razonamiento sobre entradas de texto (verificado en hardware Blackhole).
- Procesamiento de imagen y texto (pipeline image-text-to-text), aunque la torre de vision no se ejecuta aun en el dispositivo Tenstorrent segun la model card.
- Razonamiento multi-paso y conversacion multi-turno (heredado del modelo base, no detallado en la card).
- Capacidades multilingues (la evaluacion KL incluye ingles y coreano; el resto de idiomas no se detalla).
- No se documenta en la informacion disponible soporte explicito de tool calling, function calling ni modo thinking para esta cuantizacion.

## Casos de uso

- Inferencia en aceleradores Tenstorrent: el caso principal es ejecutar el modelo sobre Wormhole o Blackhole usando tensix-runner, aprovechando la cuantizacion BFP4 para reducir el espacio a 17,9 GB y habilitar despliegues en placas TT-QuietBox 2.
- Despliegue en entornos con restricciones de memoria: la variante BFP4 empaquetada ocupa 17,9 GB frente a los 30,2 GB de BFP8, lo que permite alojar el modelo en configuraciones de memoria mas ajustadas manteniendo una KL media de 0,045.
- Evaluacion de calidad de cuantizacion: investigadores pueden comparar BFP4 y BFP8 contra BF16 usando las metricas KL publicadas y las pruebas de paridad (PCC >= 0,99997 en capas 0, 15 y 29) para validar pipelines de cuantizacion.
- Investigacion en hardware no-GPU: sirve como banco de pruebas para estudiar el rendimiento de modelos MoE multimodales en NPUs Tensix, con metricas de prefill (1.719 tok/s en pp512) y decode (19,0 tok/s en tg128) sobre Blackhole.
- Generacion de texto en produccion sobre Blackhole: con 297,9 ms hasta el primer token para un prompt de 512 tokens y decode sostenido de 17,7 tok/s a profundidad 4096, es adecuado para cargas de texto interactivas en hardware Tensix.
- Conversion a bf16 para pipelines estandar: mediante tensix_bfp.packed se puede descomprimir la cuantizacion a un checkpoint bf16 y reutilizarlo con Transformers en GPU, sirviendo como paso intermedio en flujos de investigacion.

## Benchmarks y rendimiento

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2, un chip de placa p300c, batch 1, decode eager sin MTP, relojes de fabrica, media de 3 ejecuciones):

| Metrica | BFP4 |
|---|---|
| Prefill pp512 (tok/s) | 1.719 |
| Primer token, prompt de 512 tokens (ms) | 297,9 |
| Decode tg128 (tok/s) | 19,0 |
| Decode a profundidad 4096 (tok/s) | 17,7 |
| Potencia en decode (W) | 45,6 |

Calidad de cuantizacion (KL media frente a BF16 sobre 8.184 posiciones, ingles y coreano):

| Formato | Tamano empaquetado (GB) | KL media vs BF16 |
|---|---|---|
| BFP4 | 17,926 | 0,04541 |
| BFP8 | 30,168 | 0,00268 |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) para este modelo.

## Requisitos de hardware

- Hardware objetivo: aceleradores Tenstorrent Tensix (Wormhole y Blackhole). No esta pensado para GPU convencionales en su formato empaquetado.
- Memoria: BFP4 requiere 17,9 GB de almacenamiento empaquetado; BFP8, 30,2 GB. El repo completo ocupa 44,0 GB.
- Placa de referencia: TT-QuietBox 2 con un chip Blackhole de una placa p300c; consumo de 45,6 W en decode.
- Software: tensix-runner version e4361257 o posterior, sobre TT-NN 0.83.0 (KMD 2.12.0, firmware 19.15.0).
- Despliegue alternativo: descompresion a bf16 con tensix_bfp.packed para usar con Transformers; en ese caso los requisitos de VRAM dependen del checkpoint bf16 resultante (no disponible el dato exacto).
- No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI para esta cuantizacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Hardware objetivo | Formato |
|---|---|---|---|---|---|
| Xylolabs gemma-4-26B-A4B-Tenstorrent-Tensix (BFP4/BFP8) | 26B totales / 4B activos | no disponible | Apache 2.0 | Tenstorrent Tensix | Tiles Tensix empaquetados |
| google/gemma-4-26B-A4B (modelo base) | 26B totales / 4B activos | no disponible | Apache 2.0 (segun esta card) | GPU/CPU convencionales | Safetensors (presumiblemente) |
| Cuantizaciones GGUF Q4_K_M del modelo base | 26B totales / 4B activos | no disponible | Apache 2.0 | CPU/GPU consumer | GGUF |

La comparativa se limita a variantes del mismo modelo base porque no se dispone de datos de rendimiento de modelos alternativos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La torre de vision no se ejecuta aun en el dispositivo Tenstorrent; solo se validan prompts de texto.
- El formato empaquetado solo es utilizable con tensix-runner y hardware Tensix; no es un checkpoint estandar cargable en Transformers sin descompresion previa.
- La cuantizacion BFP4 introduce una KL media de 0,045 frente a BF16, mayor que la de BFP8 (0,00268); para tareas sensibles a la precision conviene evaluar BFP8 o el modelo base.
- La evaluacion de calidad KL se limita a ingles y coreano; el comportamiento en otros idiomas no esta documentado.
- No se detallan sesgos conocidos, riesgo de alucinacion ni limitaciones de contexto en la informacion disponible.
- La licencia Apache 2.0 se hereda del modelo base; conviene verificar los terminos del modelo original de Google antes de uso comercial.
- El tag safetensors del repo no refleja el formato real de los pesos empaquetados (tiles Tensix); hay que tenerlo en cuenta en pipelines automatizados.
- Las carpetas descomprimidas (bfp4/, bfp8/) se eliminaron el 2026-12-12; solo quedan las empaquetadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/gemma-4-26B-A4B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Benchmarks completos: https://huggingface.co/Xylolabs/gemma-4-26B-A4B-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
- Paper Gemma 4 Technical Report: https://arxiv.org/abs/2607.02770
- Licencia: https://huggingface.co/Xylolabs/gemma-4-26B-A4B-Tenstorrent-Tensix/blob/main/LICENSE
