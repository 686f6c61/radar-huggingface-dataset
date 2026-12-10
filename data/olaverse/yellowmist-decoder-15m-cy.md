# olaverse/YellowMIST-Decoder-15M-CY

## Resumen

YellowMIST-Decoder-15M-CY es un modelo de lenguaje base de tipo decoder causal, extremadamente compacto, desarrollado por Olaverse Labs dentro de la familia YellowMIST. Con 15,1 millones de parámetros y un peso de 61 MB en fp32, está disenado especificamente para tareas de generacion en dispositivo (on-device): traduccion, autocompletado, sugerencia de siguiente palabra y reescritura de textos cortos. Esta variante cubre 55 lenguas de escritura cirilica, desde el ruso y el ucraniano hasta idiomas minoritarios como el abjasio, el avar o el chuvasio.

El modelo emplea la arquitectura Dew en su preset `dew-1-hybrid`, una combinacion hibrida de capas Gated DeltaNet (memoria de tamano fijo que procesa el texto de izquierda a derecha) y capas de atencion convencional, con bloques feed-forward SwiGLU densos. El contexto de entrenamiento es de 512 tokens y el tokenizador BPE maneja un vocabulario de 16.384 tokens, con una etiqueta de idioma obligatoria al inicio de cada texto.

Su relevancia radica en dos factores: por un lado, demuestra que es posible entrenar modelos utiles para lenguas de bajos recursos con presupuestos minimos (4.100 millones de tokens de entrenamiento); por otro, su diseno hibrido reduce el coste computacional en inferencia, lo que lo hace viable en dispositivos con recursos muy limitados. No es un modelo de chat ni de instrucciones: es una base para fine-tuning.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dew preset `dew-1-hybrid`: 4 capas Gated DeltaNet + 2 capas de atencion, feed-forward SwiGLU denso (patron GGAGGA) |
| Parametros totales | 15.147.112 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, fp32 por defecto) |
| Idiomas soportados | 55 lenguas de escritura cirilica (abk, abq, ady, agx, alt, ava, azj, bak, bel, bul, bxr, che, chu, chv, crh, dar, gag, inh, kaa, kaz, kbd, khk, kir, kjh, koi, kpv, krc, kum, lbe, lez, mdf, mhr, mkd, mrj, myv, nog, orv, oss, rmy, ron, rue, rus, sah, srp, tab, tat, tgk, tuk, tyv, udm, uig, ukr, uzn, xal, yrk) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

La arquitectura Dew en su preset `dew-1-hybrid` combina cuatro capas Gated DeltaNet con dos capas de atencion, siguiendo el patron GGAGGA. Las capas Gated DeltaNet, basadas en el trabajo de Yang, Kautz y Hatamizadeh (2024) sobre Gated Delta Networks, implementan una memoria de tamano fijo que se actualiza secuencialmente al leer el texto, lo que reduce la complejidad frente a la atencion cuadratica tradicional. Cada capa incluye un bloque feed-forward SwiGLU denso. El tamano oculto es de 320 dimensiones y el contexto de entrenamiento de 512 tokens. El tokenizador es un BPE de 16.384 tokens entrenado sobre el texto del grupo linguistico, con un token de etiqueta por idioma (`<|lang:xxx_Xxxx|>`) que debe preceder al texto.

El entrenamiento utilizo 4.100 millones de tokens de texto web y de chat del corpus YellowMIST, con filtrado de licencias. Se realizaron 63.144 pasos con lotes de 128 secuencias de 512 tokens. Las lenguas con menos recursos se repitieron como maximo cuatro veces para evitar sobreajuste. El objetivo es puramente de siguiente token; no se menciona RLHF ni DPO. El entrenamiento empleo los kernels de flash-linear-attention en GPU.

## Capacidades

- Generacion de texto autoregresiva: predice el siguiente token a partir del texto previo, con soporte para completado y continuacion.
- Modelo base multilingue: cubre 55 lenguas cirilicas mediante etiquetas de idioma explicitas.
- Sugerencia de siguiente palabra: capacidad medida en la model card (keystrokes saved), adecuada para teclados predictivos.
- Traduccion y reescritura: puede fine-tunearse para traduccion entre lenguas cirilicas o desde/hacia otras lenguas.
- Completado de texto corto: disenado para fragmentos de hasta 512 tokens.
- No soporta tool calling ni function calling de forma nativa.
- No soporta agentes ni razonamiento multi-paso.
- No dispone de modo thinking, vision ni audio.
- No es un modelo de instrucciones ni de chat; requiere fine-tuning para tareas concretas.

## Casos de uso

- Teclados predictivos en dispositivos moviles: el modelo sugiere la siguiente palabra en tiempo real con una ventana de 512 tokens y 15M de parametros, lo que permite ejecucion en CPU sin GPU dedicada. La model card reporta tasas de ahorro de pulsaciones de hasta el 19,6 % en lenguas como el karachayo.
- Traduccion automatica de lenguas cirilicas minoritarias: fine-tuneando con pares de frases (origen, separador, destino) y calculando la perdida solo en la salida, el modelo puede servir para traduccion de idiomas con pocos recursos como el udmurtio o el mari.
- Autocompletado en editores de texto para lenguas cirilicas: integrado como modelo local, completa frases cortas en ruso, ucraniano o bielorruso con latencia minima.
- Reescritura de textos breves: fine-tuning para simplificacion o correccion de frases cortas en entornos sin conectividad.
- Procesamiento de texto en el borde (edge computing): al ocupar 61 MB en fp32, puede desplegarse en dispositivos IoT o navegadores para tareas de generacion basica.
- Investigacion en lenguas de bajos recursos: sirve como punto de partida para experimentos de fine-tuning con presupuestos minimos en las 55 lenguas cubiertas.
- Generacion de texto sintetico para aumento de datos: puede producir muestras adicionales en lenguas minoritarias para entrenar modelos mayores.

## Benchmarks y rendimiento

La model card reporta bits por caracter (bits per character) sobre documentos reservados de hosts web no vistos durante el entrenamiento. La mediana es de 1,758 bits por caracter sobre 38 lenguas. Se incluye tambien la metrica de keystrokes saved (porcentaje de pulsaciones ahorradas) en la tarea de sugerencia de siguiente palabra.

| Idioma | Bits por caracter | Keystrokes saved % | Tokens de entrenamiento |
|---|---|---|---|
| rus_Cyrl | 1,409 | 2,8 | 244M |
| ukr_Cyrl | 1,545 | 3,5 | 223M |
| bul_Cyrl | 1,454 | 2,8 | 225M |
| srp_Cyrl | 1,611 | 2,2 | 237M |
| kaz_Cyrl | 1,363 | 5,4 | 212M |
| mkd_Cyrl | 1,488 | 2,2 | 208M |
| bel_Cyrl | 1,594 | 2,5 | 238M |
| khk_Cyrl | 1,443 | 3,6 | 206M |
| tgk_Cyrl | 1,431 | 6,7 | 208M |
| uzn_Cyrl | 1,259 | 7,6 | 181M |
| kir_Cyrl | 1,320 | 2,3 | 210M |
| tat_Cyrl | 1,352 | 1,2 | 203M |
| bak_Cyrl | 1,463 | 2,9 | 206M |
| kaa_Cyrl | 1,444 | 2,0 | 188M |
| sah_Cyrl | 1,468 | 2,1 | 217M |
| udm_Cyrl | 1,758 | 2,9 | 86M |
| che_Cyrl | 1,950 | 0,5 | 66M |
| rue_Cyrl | 2,391 | 0,8 | 117M |
| mhr_Cyrl | 2,024 | 0,9 | 93M |
| oss_Cyrl | 1,963 | 1,7 | 43M |
| tyv_Cyrl | 1,611 | 5,7 | 56M |
| chv_Cyrl | 1,758 | 3,0 | 96M |
| bxr_Cyrl | 1,974 | 0,4 | 38M |
| ava_Cyrl | 1,559 | 2,5 | 25M |
| kbd_Cyrl | 2,380 | 0,4 | 36M |
| lez_Cyrl | 1,908 | 1,0 | 28M |
| myv_Cyrl | 1,673 | 2,6 | 25M |
| ady_Cyrl | 1,802 | 3,1 | 11M |
| kpv_Cyrl | 2,030 | 1,3 | 25M |
| inh_Cyrl | 1,822 | 4,9 | 18M |
| krc_Cyrl | 2,043 | 19,6 | 20M |
| kum_Cyrl | no disponible | 1,6 | 4M |
| mrj_Cyrl | 1,840 | 2,2 | 19M |
| lbe_Cyrl | no disponible | no disponible | 2M |
| crh_Cyrl | 1,810 | 1,7 | 12M |
| alt_Cyrl | 1,834 | 2,9 | 4M |
| ron_Cyrl | no disponible | no disponible | 10M |
| abk_Cyrl | 2,479 | 1,3 | 8M |
| mdf_Cyrl | no disponible | no disponible | 6M |
| orv_Cyrl | 2,138 | 1,6 | 11M |
| nog_Cyrl | no disponible | no disponible | 2M |
| azj_Cyrl | no disponible | no disponible | 5M |
| abq_Cyrl | 2,850 | 0,4 | 1M |
| dar_Cyrl | no disponible | no disponible | 1M |
| xal_Cyrl | no disponible | 1,2 | 4M |
| kjh_Cyrl | 2,512 | 0,4 | 2M |
| koi_Cyrl | no disponible | no disponible | 3M |
| yrk_Cyrl | no disponible | no disponible | 0M |
| tab_Cyrl | no disponible | no disponible | 1M |
| tuk_Cyrl | no disponible | no disponible | 1M |
| agx_Cyrl | no disponible | no disponible | 2M |
| chu_Cyrl | no disponible | 0,8 | 3M |
| gag_Cyrl | no disponible | no disponible | 0M |
| rmy_Cyrl | no disponible | no disponible | 1M |

No se han publicado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB en fp32 (61 MB de pesos), lo que permite ejecucion en CPU sin GPU.
- GPU recomendadas: cualquier GPU consumer, incluida una GTX 1050 o integradas; no requiere A100 ni H100.
- Cabe en cualquier GPU consumer y en dispositivos moviles de gama baja.
- Opciones de despliegue: transformers con el paquete `dew` (incluido en el repo o via `pip install dew-lm`), y potencialmente llama.cpp u Ollama si se generan pesos GGUF (no confirmado en la informacion disponible).
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| YellowMIST-Decoder-15M-CY | 15,1M | 512 | 55 cirilicos | Apache-2.0 | Base on-device, hibrido DeltaNet |
| SmolLM-135M | 135M | 2.048 | Ingles principalmente | Apache-2.0 | Base/instrucciones |
| Qwen2.5-0.5B | 494M | 32.768 | Multilingue amplio | Apache-2.0 | Base/instrucciones |
| TinyLlama-1.1B | 1,1B | 2.048 | Ingles principalmente | Apache-2.0 | Base/chat |

La comparativa directa es limitada: YellowMIST es dos ordenes de magnitud menor que los modelos citados y esta especializado en lenguas cirilicas de bajos recursos, un nicho que los modelos generalistas no cubren bien. No se dispone de benchmarks comunes para comparar rendimiento de forma directa.

## Limitaciones y advertencias

- Es un modelo base, no un producto final: requiere fine-tuning para cualquier tarea concreta.
- Con 15M de parametros compartidos entre 55 lenguas, el rendimiento es muy desigual: las lenguas con mas datos (ruso, ucraniano, bielorruso) funcionan mucho mejor que las de pocos recursos (abjasio, gagauzo, rumano cirilico).
- Riesgo elevado de alucinacion y de generacion incoherente en lenguas con menos de 10M de tokens de entrenamiento.
- Contexto maximo de 512 tokens: no apto para documentos largos ni conversaciones multi-turno extensas.
- No soporta instrucciones ni chat de forma nativa; no dispone de plantilla de chat.
- La etiqueta de idioma es obligatoria al inicio del texto; omitirla degrada la calidad de generacion.
- Licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantias sobre calidad ni sesgos.
- No se han publicado evaluaciones de sesgo, toxicidad ni seguridad.
- El tokenizador y la arquitectura requieren el paquete `dew`; no es compatible con transformers estandar sin el.

## Enlaces

- [Hugging Face: olaverse/YellowMIST-Decoder-15M-CY](https://huggingface.co/olaverse/YellowMIST-Decoder-15M-CY)
- [Repositorio Dew en GitHub](https://github.com/Olaverse-Labs/dew)
- [Paper Gated Delta Networks: Improving Mamba2 with Delta Rule (arXiv:2412.06464)](https://arxiv.org/abs/2412.06464)
- [flash-linear-attention en GitHub](https://github.com/fla-org/flash-linear-attention)
- [Paquete dew-lm en PyPI](https://pypi.org/project/dew-lm/)
