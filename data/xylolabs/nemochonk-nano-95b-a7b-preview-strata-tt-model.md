# Xylolabs/NemoChonk-Nano-95B-A7B-Preview-Strata-tt-model

## Resumen

NemoChonk-Nano-95B-A7B-Preview-Strata-tt-model es un paquete de despliegue publicado por Xylolabs que adapta el modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview (un Mixture of Experts de 95.000 millones de parámetros totales y 7.000 millones activos, con 40 bloques) para su ejecución sobre hardware Tenstorrent Blackhole, en concreto cuatro chips en configuracion P300x2 (TT-QuietBox 2, anillo 1x4). No contiene pesos propios: los carga desde el repositorio upstream de Mistral mediante el commit 9cd610c3f4de.

El problema que resuelve es la inferencia de un MoE de gran tamano en aceleradores Tensix mediante cuantizacion lossless en formato `bfloat8_b` con paralelismo experto EP4 y tensor paralelo TP4, usando el stack de software tt-strata/tensix-runner (revision de 2026-12-18), tensix-kernels y `ttnn==0.83.0`. Es relevante porque demuestra que un modelo de 95B con 7B activos puede servirse en un nodo de cuatro chips con 128 GB de GDDR6, manteniendo una fidelidad alta frente al modelo nativo MXFP4: KL media de 0,0061 y 96,4 % de coincidencia top-1 sobre 3.060 tokens.

El paquete es de nicho: solo texto, un unico usuario simultaneo (`max_num_seqs: 1`) y 4.224 tokens de contexto. Publicado el 17 de diciembre de 2026 y actualizado el 23 de diciembre de 2026, no registra descargas ni likes en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) transformer denso en tronco, 40 bloques; modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview |
| Parametros totales | 95.000 millones (95B) |
| Parametros activos | 7.000 millones (7B) |
| Longitud de contexto | 4.224 tokens (limite de despliegue declarado) |
| Tipos de cuantizacion | `bfloat8_b` lossless con EP4 y tronco en BF16; modelo nativo de referencia en MXFP4 |
| Idiomas soportados | No disponible (la model card no especifica idiomas; el paquete es text-only) |
| Licencia | Mistral 5 Ecosystem Open-Weight License (pesos upstream, 2026 - Mistral); scripts y configuracion del bundle en Apache-2.0 (Copyright 2026 Jiyong Youn, Xylolabs Inc.) |
| Formato de pesos | Store local `bfloat8_b` EP4 (~96 GB en NVMe); pesos cargados desde upstream, sin copias almacenadas en el repositorio |

## Arquitectura y entrenamiento

El modelo base es un Mixture of Experts de 95B parametros totales con 7B activos distribuidos en 40 bloques. La model card del paquete Strata no detalla la composicion del dataset de entrenamiento, el numero de tokens vistos ni si hubo fases de RLHF o DPO, por lo que esos datos figuran como no disponibles. Lo que si describe es la estrategia de inferencia: distribucion de expertos en paralelo EP4 combinada con tensor paralelo TP4 sobre cuatro chips Blackhole, con el tronco comun en BF16 y las capas de expertos cuantizadas a `bfloat8_b` sin perdida declarada (lossless).

La innovacion tecnica del paquete reside en el stack que permite esa ejecucion: tt-strata `tensix-runner`, tensix-kernels y `ttnn==0.83.0`, con commits fijados en `install.sh` y aprovisionamiento automatico de SFPI 7.96.0 si la cadena de herramientas del host difiere. La decodificacion se ejecuta en modo traced con MTP (multi-token prediction) desactivado, y la fidelidad frente al modelo nativo MXFP4 se validate con KL media de 0,0061 (0,0068 en WikiText, 0,0037 en texto reservado y 0,0078 en conversacion) sobre 3.060 tokens, con 96,4 % de coincidencia top-1 medida con una revision mas reciente de tt-strata que la instalada por `install.sh`.

## Capacidades

- Generacion de texto unicamente; la model card califica el despliegue como text-only.
- Razonamiento y generacion autoregresiva estandar de un MoE de 95B con 7B activos; no se documentan modos especiales como pensamiento extendido ni vision.
- Soporte de agentes y tool calling: no disponible en la informacion; la model card no lo menciona.
- Capacidades multilingues: no disponibles; no se enumeran idiomas soportados.
- API compatible con OpenAI: el despliegue supera `10/10` comprobaciones OpenAI segun la model card, lo que indica compatibilidad con endpoints de chat/completions.
- Prestaciones de servidor: TTFT de 0,93 s con ISL 512 y OSL 128 para un usuario, con 550,5 tok/s de prefilling y 26,1 tok/s de generacion a 169,7 W y 6,50 J/token.
- Decodificacion trazada (traced) y modo batch 1; no soporta concurrencia multiple.

## Casos de uso

- Prototipado de inferencia en hardware Tenstorrent: el paquete permite arrancar un MoE de 95B en un nodo TT-QuietBox 2 mediante `tt-model pull` y `tt-model serve`, util para validar kernels tensix y el stack tt-strata sin reimplementar la carga de pesos.
- Evaluacion de fidelidad de cuantizacion `bfloat8_b`: investigadores pueden reproducir las metricas KL (0,0061 media) y top-1 (96,4 %) frente al modelo MXFP4 nativo para estudiar la degradacion de cuantizacion en MoE de gran tamano.
- Generacion de texto interactiva para un unico usuario: con 4.224 tokens de contexto y 26,1 tok/s de generacion, es adecuado para asistencia conversacional monousuario en entornos de laboratorio.
- Demostraciones y publicaciones tecnicas: sirve como banco de pruebas reproducible (commits fijados, versiones de ttnn y SFPI pinned) para ilustrar despliegue en aceleradores abiertos.
- Desarrollo de aplicaciones contra una API OpenAI-compatible: las 10 comprobaciones OpenAI superadas permiten integrar el servidor con clientes existentes (SDKs de OpenAI, LangChain y similares) en pruebas internas.
- Analisis de eficiencia energetica: con 169,7 W totales y 6,50 J/token medidos a 4 Hz, permite comparar coste energetico por token entre Blackhole y GPUs convencionales.
- Evaluacion de rendimiento de prefill: con 550,5 tok/s a ISL 512, es util para estudiar el cuello de botella de prefill en paralelismo TP4+EP4.

## Benchmarks y rendimiento

La model card publica metricas de servicio y fidelidad, no benchmarks academicos estandar (MMLU, HumanEval, GSM8K u otros):

| Metrica | Valor | Condiciones |
|---|---|---|
| TTFT | 0,93 s | P300x2, ISL 512, OSL 128, 1 usuario |
| Prefill (pp) | 550,5 tok/s | 4 chips TP4+EP4 |
| Generacion (tg) | 26,1 tok/s | traced decode, MTP off |
| Consumo | 169,7 W | suma hwmon a 4 Hz, batch 1 |
| Eficiencia | 6,50 J/token | idem |
| Generacion (variante d4096) | 21,3 tok/s | 164,5 W, 24,96 GiB/chip |
| KL media vs MXFP4 nativo | 0,0061 | 3.060 tokens |
| Coincidencia top-1 | 96,4 % | idem |
| KL en WikiText | 0,0068 | idem |
| KL en texto reservado | 0,0037 | idem |
| KL en chat | 0,0078 | idem |
| Comprobaciones OpenAI | 10/10 | superadas |
| Tiempo de carga | ~55 s | con store ya empaquetado |

## Requisitos de hardware

- Hardware imprescindible: 4 chips Blackhole en anillo 1x4 (TT-QuietBox 2 con 4x p300c, 128 GB GDDR6, 180 W/chip); no funciona en GPUs convencionales ni en menos de 4 chips.
- Memoria del store: aproximadamente 96 GB en NVMe para el store `bfloat8_b` EP4 empaquetado en local (se empaqueta en el primer arranque salvo que se pase `--store`); la variante d4096 reporta 24,96 GiB por chip.
- Entorno: Linux x86_64, TT-KMD >= 2.11, `tt-model-manager`, SFPI 7.96.0 (aprovisionado en el venv si la cadena del host difiere) y `ttnn==0.83.0`.
- Despliegue: `tt-model pull`, `tt-model serve --port 20000`, `tt-model check` y `tt-model stop`; el ecosistema de tags menciona tambien vllm y tt-model-catalog/tt-model-cache, aunque el flujo documentado es tt-model.
- Tamano de lote: `max_num_seqs: 1`; no apto para servir tráfico concurrente.
- Latencia y throughput: 0,93 s de TTFT, 550,5 tok/s de prefill y 26,1 tok/s de generacion con un usuario; 6,50 J/token.
- Almacenamiento: ~55 s de carga una vez empaquetado el store.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-Strata-tt-model (este) | 95B totales / 7B activos, MoE | 4.224 tokens | 26,1 tok/s, 6,50 J/token, KL 0,0061 vs MXFP4 | Mistral 5 Ecosystem Open-Weight + Apache-2.0 en scripts | Hugging Face, 0 descargas, solo Blackhole 4 chips |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (base) | 95B totales / 7B activos, MoE | No disponible en la informacion | MXFP4 nativo, no disponible | Mistral 5 Ecosystem Open-Weight | Hugging Face (upstream) |
| Otros MoE de tamano comparable (p. ej. familias abiertas tipo Mixtral/DeepSeek) | No disponible en la informacion proporcionada | No disponible | No disponible | No disponible | No se han consultado datos verificables en esta busqueda |

## Limitaciones y advertencias

- Requiere exactamente cuatro chips Blackhole en anillo 1x4; no hay despliegue en GPU ni en configuraciones menores.
- Solo texto y un unico usuario (`max_num_seqs: 1`); no sirve para cargas concurrentes.
- Ventana de contexto muy reducida para un modelo de su clase: 4.224 tokens.
- Primer arranque exige empaquetar un store local de ~96 GB en NVMe; la carga posterior tarda ~55 s.
- La licencia de los pesos es la Mistral 5 Ecosystem Open-Weight License (no Apache-2.0 puro); el uso comercial esta sujeto a sus terminos, que no se detallan en la model card.
- Los scripts del bundle son Apache-2.0, pero se rigen por el copyright de Jiyong Youn y Xylolabs Inc.
- Las metricas de fidelidad KL se midieron con una revision mas reciente de tt-strata que la que instala `install.sh`, por lo que pueden no reproducirse exactamente con el entorno por defecto.
- No se documentan sesgos, comportamiento multilingue ni riesgo de alucinacion especifico; al ser depsliegue sobre un modelo base de terceros, hereda sus caveats.
- Proyecto comunitario independiente: no afiliado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- Sin descargas ni likes publicados; madurez y soporte comunitario muy limitados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-Strata-tt-model
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- tt-strata: https://github.com/XylolabsInc/tt-strata
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- tensix-bfp-gptq (activos y lockup): https://github.com/XylolabsInc/tensix-bfp-gptq
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- BENCHMARKS.md y LICENSE referenciados en el repositorio (rutas relativas a la raiz del repo de Hugging Face).
