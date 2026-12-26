# Xylolabs/Hy-MT3-1.8B-GGUF

## Resumen

Hy-MT3-1.8B-GGUF es la version cuantizada en formato GGUF del modelo de traduccion automatica tencent/Hy-MT3-1.8B, publicada por Xylolabs para su uso con llama.cpp en CUDA, Metal o CPU. El modelo base cuenta con 1.791.080.448 parametros y esta orientado a traduccion multilingue, con soporte para un centenar de idiomas que incluyen chino, ingles, espanol, aleman, frances, japones, coreano, arabe, hindi y lenguas de bajos recursos como camboyano, birmano, tibetano o cebuano.

La relevancia de esta publicacion radica en que permite ejecutar un modelo de traduccion de 1.8B parametros en hardware de consumo gracias a las cuantizaciones de 0,50 GB a 1,91 GB, con evaluaciones de degradacion (KL frente a BF16 y chrF++ sobre WMT24++) publicadas para cada nivel de cuantizacion. El repositorio acumula 22.099 descargas y esta bajo licencia Apache 2.0.

La ficha se centra en la version GGUF; los datos del modelo base que no aparecen en la model card se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base hy-MT3; la model card no detalla la arquitectura) |
| Parametros totales | 1.791.080.448 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (el ejemplo de llama-server usa `-c 8192`) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_NL, IQ4_XS, Q3_K_M, IQ3_M, IQ3_S, Q2_K, IQ3_XXS, IQ2_M, IQ2_S, IQ2_XS, IQ2_XXS, IQ1_M, IQ1_S |
| Idiomas soportados | 100 idiomas, entre ellos zh, en, es, de, fr, it, pt, ja, ko, ru, ar, hi, vi, th, id, tr, nl, pl, uk, he, fa, ur y lenguas de bajos recursos (km, my, bo, yue, ceb, war, etc.) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La model card de esta publicacion no describe la arquitectura del modelo base ni los datos de entrenamiento (numero de tokens, composicion del corpus, uso de RLHF o DPO). Tampoco se documenta ninguna innovacion tecnica especifica del base, salvo la logica de traduccion instruida que se deduce de los ejemplos de prompt.

Lo que si se documenta es el proceso de cuantizacion: los archivos GGUF se generaron con `imatrix`, y en la entrada de changelog del 2026-12-07 se indica que Q4_K_S y Q4_K_M se reconstruyeron con OBS/GPTQ. La model card especifica que el EOS es el token 120020 (end-of-turn) y que se recomienda llama.cpp en el commit `5a09582d80600fb5b0a8966e870061bddc8a3732` o posterior.

## Capacidades

- Traduccion automatica multilingue en aproximadamente 100 idiomas, incluyendo pares con lenguas de bajos recursos.
- Traduccion instruida: el modelo acepta instrucciones del tipo "Translate the following text into Korean. Note that you should only output the translated result without any additional explanation:", es decir, respeta instrucciones de idioma y formato de salida.
- Salida restringida a la traduccion sin explicaciones adicionales cuando se le pide.
- Modo conversacional (etiqueta `conversational` en el repositorio) con plantilla Jinja (`--jinja`).
- Compatible con endpoints (etiqueta `endpoints_compatible`).
- No se documentan capacidades de vision, audio, tool calling ni razonamiento multi-paso en la informacion disponible.

## Casos de uso

- Localizacion de documentacion tecnica: traducir manuales y README de chino o ingles a espanol usando la cuantizacion Q5_K_M (1,30 GB) con chrF++ de 41,76, casi identico al Q8_0 (41,80), en una estacion de trabajo sin GPU dedicada.
- Traduccion en tiempo real dentro de una aplicacion de escritorio: integrar `llama-server` con `-ngl 99` y el modelo Q4_K_M (1,13 GB) para ofrecer traduccion de mensajes en un cliente de chat, con latencia baja gracias al tamano reducido del modelo.
- Procesamiento por lotes en servidores sin GPU: usar `llama-completion` con la cuantizacion Q8_0 (1,91 GB) en CPU para traducir grandes volumenes de texto donde la fidelidad frente al BF16 es prioritaria (KL de 0,001531 en WikiText-2).
- Soporte multilingue para comunidades de bajos recursos: traducir contenido hacia y desde km, my, bo, ceb, war, sd o yi, idiomas cubiertos por el modelo y poco atendidos por otros sistemas comerciales.
- Traduccion embebida en dispositivos con poca memoria: desplegar IQ3_XXS (0,77 GB), que la propia model card recomienda frente a Q2_K por tener un tamano similar y una degradacion mucho menor (KL de 0,369566 frente a 0,616055 en WikiText-2).
- Evaluacion comparativa de cuantizaciones: emplear los datos publicados de KL y chrF++ para elegir el nivel de cuantizacion optimo segun restricciones de memoria y calidad, por ejemplo Q6_K (1,47 GB) si se requiere KL inferior a 0,01.
- Traduccion de subtitulos o conversaciones: con prompts que fuerzan salida solo traducida, el modelo evita anadir explicaciones, util para pipelines que consumen la salida directamente.

## Benchmarks y rendimiento

Datos de cuantizacion publicados en la model card (KL frente a BF16 en WikiText-2, chat y texto held-out con 40/20/20 fragmentos de 512 tokens; chrF++ sobre 200 segmentos WMT24++ por direccion):

| Cuantizacion | Tamano | WikiText-2 KL | Chat KL | Held-out KL | chrF++ |
|---|---:|---:|---:|---:|---:|
| Q8_0 | 1,91 GB | 0,001531 | 0,001249 | 0,001884 | 41,80 |
| Q6_K | 1,47 GB | 0,005641 | 0,004730 | 0,006545 | 41,73 |
| Q5_K_M | 1,30 GB | 0,015369 | 0,012669 | 0,021031 | 41,76 |
| Q4_K_M | 1,13 GB | 0,032111 | 0,031628 | 0,042670 | 41,58 |
| Q4_K_S | 1,08 GB | 0,037508 | 0,036105 | 0,047985 | 41,59 |
| IQ4_NL | 1,08 GB | 0,069767 | 0,054280 | 0,089145 | no disponible |
| IQ4_XS | 1,03 GB | 0,052421 | 0,045714 | 0,061127 | 41,35 |
| Q3_K_M | 0,95 GB | 0,171603 | 0,149093 | 0,250698 | 40,27 |
| IQ3_M | 0,90 GB | 0,191423 | 0,171274 | 0,257685 | no disponible |
| IQ3_S | 0,88 GB | 0,222353 | 0,193314 | 0,321920 | no disponible |
| Q2_K | 0,78 GB | 0,616055 | 0,629628 | 0,968391 | no disponible |
| IQ3_XXS | 0,77 GB | 0,369566 | 0,364140 | 0,579573 | no disponible |
| IQ2_M | 0,70 GB | 0,666131 | 0,636185 | 0,961079 | no disponible |
| IQ2_S | 0,66 GB | 0,973146 | 0,958109 | 1,444103 | no disponible |
| IQ2_XS | 0,63 GB | 1,230754 | 1,227353 | 1,791000 | no disponible |
| IQ2_XXS | 0,59 GB | 1,847222 | 1,676846 | 2,288720 | no disponible |
| IQ1_M | 0,54 GB | 3,300310 | 3,158844 | 3,571260 | no disponible |
| IQ1_S | 0,50 GB | 4,677690 | 4,163671 | 4,673470 | no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, BLEU/COMET sobre WMT) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente el tamano del archivo mas overhead de contexto; entre 0,5 GB (IQ1_S) y 1,9 GB (Q8_0) de pesos, con margen adicional para la ventana de contexto (el ejemplo oficial usa `-c 8192`).
- GPU recomendadas: cualquier GPU con al menos 2-3 GB de VRAM para Q8_0; el modelo esta pensado para ejecutarse con offload completo (`-ngl 99`) en CUDA o Metal.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna (RTX 3060 12 GB, RTX 4090, incluso iGPUs con memoria compartida para cuantizaciones bajas), y tambien en CPU.
- Opciones de despliegue: llama.cpp (`llama-server`, `llama-completion`) en CUDA, Metal o CPU; tambien es compatible con ecosistemas que cargan GGUF (Ollama, LM Studio, etc., aunque no se documentan explicitamente en la model card).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hy-MT3-1.8B-GGUF (esta version) | 1,79B | no disponible | GGUF (18 cuantizaciones, 0,50-1,91 GB) | Apache 2.0 | Hugging Face (22.099 descargas) |
| tencent/Hy-MT3-1.8B (base) | 1,79B | no disponible | safetensors | Apache 2.0 | Hugging Face |
| Otras alternativas de traduccion 1-2B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento ni especificaciones de modelos comparables alternativos en la informacion proporcionada.

## Limitaciones y advertencias

- No se documentan sesgos conocidos en la model card.
- Riesgo de alucinacion: no cuantificado; en cuantizaciones muy bajas (IQ2_XXS, IQ1_M, IQ1_S) la divergencia frente a BF16 es muy alta (KL > 1,6 en WikiText-2), lo que previsiblemente degrada la calidad de traduccion de forma severa.
- La model card recomienda explicitamente IQ3_XXS (0,77 GB) en lugar de Q2_K (0,78 GB) por la menor degradacion; las cuantizaciones por debajo de Q3_K_M muestran saltos grandes de KL.
- Limitaciones de contexto o idioma: la length de contexto del modelo base no esta documentada; el prompt oficial asume salida solo traducida y la plantilla Jinja debe cargarse con `--jinja`.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero deben revisarse `LICENSE.txt` y `NOTICE` del repositorio.
- Caveat para produccion: la model card exige llama.cpp en el commit `5a09582d80600fb5b0a8966e870061bddc8a3732` o posterior y el EOS token 120020; versiones antiguas pueden no manejar correctamente la plantilla o el token de fin.

## Enlaces

- Hugging Face (esta version): https://huggingface.co/Xylolabs/Hy-MT3-1.8B-GGUF
- Modelo base: https://huggingface.co/tencent/Hy-MT3-1.8B
- Guia de ejecucion Model Zoo: https://modelzoo.xylolabs.com/m/hy-mt3-1.8b-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio de assets/quantizacion de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: BENCHMARKS.md (dentro del repositorio de Hugging Face)
