# Xylolabs/Mistral-7B-v0.3-Tenstorrent-Tensix-BFP4

## Resumen

Mistral-7B-v0.3-Tenstorrent-Tensix-BFP4 es una distribucion cuantizada del modelo base mistralai/Mistral-7B-v0.3, preparada por Xylolabs para su ejecucion sobre aceleradores Tenstorrent Tensix (arquitecturas Wormhole y Blackhole). No se trata de un modelo nuevo, sino de un artefacto de pesos optimizado para hardware NPU: los tensores de atencion y MLP se almacenan en formato block-floating-point bfloat4_b y el resto en bf16, empaquetados como tiles nativos de Tensix.

El objetivo es permitir inferencia de un transformer de 7.000 millones de parametros en silicio especializado de bajo consumo, evitando GPUs convencionales. La cuantizacion BFP4 reduce el peso empaquetado a 4,466 GB, lo que facilita su despliegue en placas como TT-QuietBox 2 con un unico chip Blackhole.

La relevancia actual radica en la creciente diversidad de aceleradores para IA open source y en la necesidad de formatos de pesos adaptados a cada backend. Este repositorio demuestra un flujo completo de cuantizacion GPTQ orientada a tiles Tensix, con metricas de divergencia KL frente a bf16 y benchmarks de prefill y decodificacion sobre hardware real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Mistral-7B-v0.3) |
| Parametros totales | no disponible (recuento sin verificar; no inferir tamano de pesos) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | BFP4 (bfloat4_b en atencion y MLP, resto bf16) y BFP8 (bfloat8_b en atencion y MLP, resto bf16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados como tiles Tensix (tensix_pack.json, quant4.json); desempacables a bf16 |

## Arquitectura y entrenamiento

El modelo subyacente es Mistral-7B-v0.3, un transformer decoder-only de la familia Mistral. Esta distribucion no reentrena el modelo: aplica cuantizacion post-entrenamiento del tipo GPTQ con block floating point (BFP) sobre las capas de atencion y MLP, manteniendo el resto en bf16. Los pesos resultantes se almacenan como tiles Tensix, el formato nativo de los NPU de Tenstorrent, y se cargan mediante tensix-runner o se descomprimen a bf16 con la herramienta tensix_bfp.packed del repositorio tensix-bfp-gptq.

La innovacion tecnica principal es el empaquetado en tiles con bloque flotante de 4 y 8 bits, que permite ejecutar el modelo en silicio Tensix con perdida de calidad controlada. La model card reporta una KL media frente a bf16 de 0,01882 para BFP4 y 0,00040 para BFP8, medidas sobre 8.184 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano). No se detallan datos de entrenamiento adicionales ni procesos de RLHF o DPO, ya que se heredan del modelo base.

## Capacidades

- Generacion de texto autoregresiva en modo decoder-only, heredada de Mistral-7B-v0.3.
- Razonamiento y respuesta a instrucciones segun las capacidades del modelo base.
- Generacion de codigo y matematicas en la medida en que lo soporte Mistral-7B-v0.3.
- Inferencia optimizada en NPU Tenstorrent Wormhole y Blackhole mediante tensix-runner.
- Desempacado a bf16 para su uso con Transformers en GPU/CPU convencionales.
- Soporte de decodificacion trazada (traced decode) en Blackhole segun la model card.
- No se documentan capacidades de vision, audio, tool calling ni modo thinking en la informacion disponible.

## Casos de uso

- Inferencia en hardware Tenstorrent: desplegar Mistral-7B-v0.3 sobre placas Wormhole o Blackhole usando tensix-runner, aprovechando el bajo consumo (65,6 W en decodificacion sobre Blackhole) para entornos con restricciones energeticas.
- Servicio de generacion de texto en el borde: el peso empaquetado BFP4 de 4,466 GB permite alojar el modelo en dispositivos con memoria limitada y sin GPU dedicada.
- Prototipado de pipelines de IA en silicio especializado: validar flujos de cuantizacion BFP y su impacto en calidad (KL frente a bf16) antes de migrar modelos mayores.
- Investigacion en cuantizacion: comparar BFP4 y BFP8 sobre el mismo modelo base usando las metricas KL publicadas y los scripts de tensix-bfp-gptq.
- Evaluacion de latencia en NPU: medir prefill (4.698 tok/s en pp512) y decodificacion (30,8 tok/s en tg128) para dimensionar servicios interactivos.
- Conversión a bf16 para pipelines existentes: desempacar los tiles Tensix y reutilizar el checkpoint con Transformers en infraestructura GPU convencional.
- Docencia y experimentacion con aceleradores alternativos: estudiar el empaquetado en tiles y el block floating point como caso practico de optimizacion hardware-aware.

## Benchmarks y rendimiento

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2, un chip de placa p300c, batch 1, decodificacion trazada, relojes de fabrica, media de 3 ejecuciones con tensix-runner 580d273 sobre TT-NN 0.83.0):

| Metrica | BFP8 |
|---|---|
| Prefill pp512 (tok/s) | 4.698 |
| Primer token con prompt de 512 tokens (ms) | 109,0 |
| Decodificacion tg128 (tok/s) | 30,8 |
| Decodificacion a profundidad 4096 (tok/s) | 29,2 |
| Potencia en decodificacion (W) | 65,6 |

Calidad de cuantizacion (KL media frente a bf16 sobre 8.184 posiciones de ingles y coreano):

| Formato | Tamano empaquetado (GB) | KL media |
|---|---|---|
| BFP4 | 4,466 | 0,01882 |
| BFP8 | 7,956 | 0,00040 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Tenstorrent Tensix, familias Wormhole y Blackhole (probado en TT-QuietBox 2 con chip Blackhole de placa p300c).
- Memoria: el peso empaquetado BFP4 ocupa 4,466 GB y el BFP8 7,956 GB; la memoria total necesaria depende del runtime y de la cache de KV, no disponible en la informacion.
- GPU consumer: no aplica directamente; para uso en GPU hay que desempacar a bf16 con tensix_bfp.packed y disponer de VRAM suficiente para un modelo de 7B en bf16 (no se especifica cifra en la informacion).
- Despliegue: tensix-runner (version e4361257 o posterior) para NPU; Transformers tras el desempacado a bf16.
- Rendimiento observado: 4.698 tok/s de prefill y 30,8 tok/s de decodificacion en Blackhole con BFP8, con 65,6 W de consumo en decodificacion.
- No se documentan opciones para vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Xylolabs Mistral-7B-v0.3-Tenstorrent-Tensix-BFP4 | no disponible (base 7B) | no disponible | BFP4/BFP8 empaquetado Tensix | Apache 2.0 | NPU Tenstorrent |
| mistralai/Mistral-7B-v0.3 | 7B | no disponible en la informacion | safetensors bf16 | Apache 2.0 | GPU/CPU |
| Otras cuantizaciones de Mistral-7B (p. ej. GPTQ, AWQ, GGUF) | 7B | no disponible | 4-8 bits | Apache 2.0 | GPU/CPU |

La comparativa se limita al modelo base y a cuantizaciones convencionales; no se dispone de datos de rendimiento de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo especializado en hardware Tenstorrent: no se ejecuta directamente en GPU o CPU sin desempacar a bf16.
- Perdida de calidad en BFP4: KL media de 0,01882 frente a bf16, muy superior a la de BFP8 (0,00040); evaluar el impacto en tareas sensibles.
- Requiere tensix-runner e4361257 o posterior; versiones anteriores no cargan los tiles empaquetados.
- Los benchmarks de rendimiento solo cubren Blackhole con BFP8; no hay datos publicados para BFP4 ni para Wormhole.
- Idiomas soportados no documentados; la evaluacion de KL solo cubre ingles y coreano.
- Riesgo de alucinacion y sesgos heredados de Mistral-7B-v0.3, no mitigados por la cuantizacion.
- Licencia Apache 2.0 permite uso comercial, pero las modificaciones deben documentarse segun el aviso NOTICE.
- El recuento de parametros no esta verificado; no inferir tamano de pesos ni VRAM a partir de el.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Mistral-7B-v0.3-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/mistralai/Mistral-7B-v0.3
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks completos: https://huggingface.co/Xylolabs/Mistral-7B-v0.3-Tenstorrent-Tensix-BFP4/blob/main/BENCHMARKS.md
