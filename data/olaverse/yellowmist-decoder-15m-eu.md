# olaverse/YellowMIST-Decoder-15M-EU

## Resumen

YellowMIST-Decoder-15M-EU es un modelo de lenguaje base de tipo decoder causal, extremadamente pequeno (15,1 millones de parametros), desarrollado por olaverse como parte de la familia YellowMIST. Cada variante de la familia cubre un grupo de escritura o region; esta en concreto cubre Europa en escritura latina, con 120 idiomas declarados. No es un modelo de chat ni de instrucciones: es una base disenada para fine-tuning en tareas de generacion en dispositivo (traduccion, completado, sugerencia de siguiente palabra, reescritura de textos cortos).

La arquitectura es la innovacion principal: el preset `dew-1-hybrid` del framework Dew combina 4 capas causales Gated DeltaNet (memoria de tamano fijo que lee el texto de izquierda a derecha, basada en el trabajo de Yang, Kautz y Hatamizadeh sobre Gated Delta Networks) con 2 capas de atencion, en un patron `GGAGGA`, y un bloque feed-forward SwiGLU denso en cada capa. El tamano oculto es 320 y el contexto de entrenamiento es de solo 512 tokens.

Es relevante por su enfoque en eficiencia extrema y cobertura multilingue amplia: con 61 MB en fp32 y un tokenizer BPE de 16.384 tokens, apunta a despliegues en dispositivo con recursos minimos, incluyendo lenguas minoritarias europeas (asturiano, gallego, friulano, sardos, romanche, sami, etc.) que rara vez aparecen en modelos de mayor tamano. La licencia Apache 2.0 facilita su reutilizacion comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dew preset `dew-1-hybrid`: hibrida de 4 capas Gated DeltaNet + 2 capas de atencion (patron `GGAGGA`), feed-forward SwiGLU denso por capa |
| Parametros totales | 15.147.112 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; 61 MB en fp32) |
| Idiomas soportados | 120 idiomas europeos en escritura latina (als, ast, cat, deu, spa, fra, ita, por, pol, nld, tur, ces, swe, ron, nob, hun, dan, fin, slk, lit, bos, slv, lvs, azj, hrv, isl, glg, eus, lat, cym, gle, nno, epo, mlt, fry, ltz, kmr, gla, fao, tuk, cos, srp, ell, gsw, ast, oci, bre, gmh, nds, sme, roh, hsb, bar, tat, nap, crh, lim, srd, fur, arg, lmo, kiu, zea, diq, vec, ltg, non, wln, pms, rmy, scn, sco, fro, mwl, vro, szl, csb, ido, rmn, rus, eml, pfl, lad, gos, cor, rom, y otros) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo usa el preset `dew-1-hybrid` del framework Dew: 6 capas en total, con 4 capas causales Gated DeltaNet y 2 capas de atencion intercaladas en patron `GGAGGA`. Las capas Gated DeltaNet implementan una memoria de tamano fijo que procesa el texto secuencialmente de izquierda a derecha, una variante de las redes Mamba2 con regla delta propuesta por Yang, Kautz y Hatamizadeh (2024). Cada capa incluye un bloque feed-forward SwiGLU denso. El tamano oculto es 320 y el contexto de entrenamiento es de 512 tokens. El entrenamiento utiliza los kernels de flash-linear-attention sobre GPU. El primer token de cada texto es una etiqueta de idioma con el formato `<|lang:xxx_Xxxx|>`.

El objetivo de entrenamiento es prediccion del siguiente token. Los datos provienen del corpus YellowMIST (texto web y de chat con filtrado de licencias), con 5.300 millones de tokens de entrenamiento repartidos en 81.633 pasos de 128 × 512 tokens. Las lenguas pequenas se repiten como maximo 4 veces y el ingles se limita a un cuarto del texto de entrenamiento, una decision de mezcla que prioriza la cobertura multilingue frente al rendimiento en ingles. El tokenizer es un BPE de 16.384 tokens entrenado especificamente sobre el texto de este grupo linguistico.

## Capacidades

- Generacion de texto autoregresiva como modelo base; no esta afinado para instrucciones ni para chat.
- Prediccion del siguiente token, adecuada para completado y sugerencia de siguiente palabra.
- Traduccion y reescritura de textos cortos tras fine-tuning.
- Capacidades multilingues amplias: 120 idiomas europeos de escritura latina, con etiqueta de idioma explicita por token.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades especiales (vision, audio, modo thinking): no disponible.
- Razonamiento y matematicas: no documentadas como capacidades del modelo.

## Casos de uso

- Sugerencia de siguiente palabra en teclados moviles: el modelo esta disenado exactamente para esta tarea; la model card reporta entre 0,3 % y 10,1 % de pulsaciones ahorradas segun idioma en la tarea de ejemplo, y el fine-tuning con umbral por idioma mejora esa cifra. Su tamano de 61 MB en fp32 permite ejecucion local en el dispositivo.
- Completado de texto en editores y campos de formulario: con contexto de 512 tokens y arquitectura hibrida de coste lineal, puede generar continuaciones cortas con latencia baja en CPU o GPU integrada.
- Traduccion de frases cortas entre lenguas europeas minoritarias: tras fine-tuning supervisado, cubre pares como asturiano-castellano, gallego-portugues o friulano-italiano, idiomas con poca representacion en modelos mayores.
- Normalizacion y reescritura de textos breves: reescritura de titulares, descripciones de producto o mensajes cortos en lenguas regionales, con el modelo base como punto de partida para un ajuste especifico.
- Correccion ortografica y de estilo en lenguas de bajos recursos: el modelo puede afinarse para detectar y corregir errores en idiomas como romanche, sami o sorbio, donde no existen correctores comerciales.
- Investigacion sobre arquitecturas hibridas eficientes: sirve como banco de pruebas a pequena escala para estudiar el comportamiento de Gated DeltaNet frente a atencion pura en tareas de modelado de lenguaje multilingue.
- Prototipado de asistentes de escritura en dispositivos sin conexion: con 15,1 M de parametros y licencia Apache 2.0, es viable integrarlo en aplicaciones de escritorio o moviles que no pueden enviar datos a la nube.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estandar (MMLU, HumanEval, GSM8K). En su lugar reporta bits por caracter en documentos reservados de dominios web no vistos durante el entrenamiento, una metrica independiente del tokenizer que permite comparar modelos con vocabularios distintos. La mediana es de 1,863 bits por caracter sobre 110 idiomas.

| Idioma | Bits por caracter | Pulsaciones ahorradas % | Tokens de entrenamiento |
|---|---|---|---|
| deu_Latn | 1,448 | 1,1 | 70 M |
| spa_Latn | 1,537 | 3,6 | 73 M |
| fra_Latn | 1,576 | 3,7 | 70 M |
| ita_Latn | 1,146 | 1,7 | 70 M |
| por_Latn | 1,590 | 2,8 | 72 M |
| pol_Latn | 1,476 | 1,4 | 93 M |
| nld_Latn | 1,706 | 6,1 | 67 M |
| tur_Latn | 1,646 | 1,6 | 80 M |
| ces_Latn | 1,757 | 0,9 | 97 M |
| swe_Latn | 1,920 | 1,2 | 91 M |
| ron_Latn | 1,735 | 0,9 | 84 M |
| nob_Latn | 1,762 | 1,6 | 95 M |
| hun_Latn | 1,949 | 0,5 | 90 M |
| dan_Latn | 1,651 | 2,0 | 70 M |
| fin_Latn | 1,858 | 0,5 | 92 M |
| slk_Latn | 1,690 | 1,8 | 87 M |
| lit_Latn | 1,806 | 1,2 | 79 M |
| ekk_Latn | 1,818 | 0,7 | 85 M |
| bos_Latn | 1,763 | 2,2 | 90 M |
| slv_Latn | 1,684 | 1,5 | 78 M |
| cat_Latn | 1,531 | 1,5 | 65 M |
| lvs_Latn | 1,775 | 1,0 | 80 M |
| azj_Latn | 1,565 | 3,9 | 70 M |
| als_Latn | 1,557 | 1,0 | 76 M |
| hrv_Latn | 1,833 | 0,9 | 75 M |
| isl_Latn | 1,720 | 1,2 | 83 M |
| glg_Latn | 1,554 | 1,8 | 67 M |
| eus_Latn | 1,624 | 1,3 | 66 M |
| lat_Latn | 1,934 | 0,9 | 64 M |
| cym_Latn | 1,615 | 1,0 | 73 M |
| gle_Latn | 1,613 | 2,2 | 75 M |
| nno_Latn | 1,856 | 0,7 | 67 M |
| epo_Latn | 1,591 | 1,0 | 74 M |
| mlt_Latn | 1,623 | 2,0 | 70 M |
| fry_Latn | 1,741 | 2,2 | 63 M |
| ltz_Latn | 1,558 | 6,9 | 65 M |
| kmr_Latn | 1,820 | 0,9 | 78 M |
| gla_Latn | 1,386 | 3,0 | 66 M |
| fao_Latn | 1,829 | 1,6 | 64 M |
| tuk_Latn | 1,221 | 6,0 | 65 M |
| cos_Latn | 1,554 | 7,4 | 61 M |
| srp_Latn | 1,997 | 1,9 | 63 M |
| ell_Latn | 1,565 | 2,7 | 68 M |
| gsw_Latn | 2,285 | 8,9 | 70 M |
| ast_Latn | 2,025 | 2,8 | 59 M |
| oci_Latn | 1,676 | 1,8 | 63 M |
| bre_Latn | 1,898 | 4,2 | 69 M |
| gmh_Latn | 2,303 | 1,9 | 34 M |
| nds_Latn | 2,468 | 6,2 | 64 M |
| sme_Latn | 1,782 | 1,3 | 64 M |
| roh_Latn | 1,821 | 3,8 | 53 M |
| hsb_Latn | 1,981 | 2,1 | 37 M |
| bar_Latn | 2,416 | 0,4 | 46 M |
| tat_Latn | 1,757 | 0,9 | 36 M |
| nap_Latn | 2,247 | 2,0 | 52 M |
| crh_Latn | 1,857 | 1,1 | 71 M |
| lim_Latn | 1,898 | 0,3 | 63 M |
| srd_Latn | 1,753 | 0,9 | 63 M |
| fur_Latn | 1,831 | 0,7 | 49 M |
| arg_Latn | 1,755 | 2,3 | 37 M |
| lmo_Latn | 1,876 | 1,6 | 60 M |
| kiu_Latn | 1,963 | 5,6 | 39 M |
| zea_Latn | 2,183 | 1,7 | 30 M |
| diq_Latn | 2,316 | 4,2 | 38 M |
| vec_Latn | 1,986 | 1,2 | 68 M |
| ltg_Latn | 2,597 | 0,4 | 37 M |
| non_Latn | 2,166 | 0,8 | 24 M |
| wln_Latn | 2,116 | 0,9 | 31 M |
| pms_Latn | 1,972 | 0,9 | 20 M |
| rmy_Latn | 2,037 | 10,1 | 11 M |
| scn_Latn | 1,836 | 3,0 | 60 M |
| sco_Latn | 2,516 | 0,3 | 13 M |
| fro_Latn | 2,280 | 0,9 | 37 M |
| mwl_Latn | 1,705 | 2,9 | 22 M |
| vro_Latn | 2,029 | 2,6 | 24 M |
| szl_Latn | 2,005 | 0,4 | 54 M |
| csb_Latn | 2,156 | 1,7 | 23 M |
| ido_Latn | 1,773 | 1,3 | 15 M |
| rmn_Latn | 2,702 | 0,5 | 17 M |
| rus_Latn | 2,046 | 1,8 | 21 M |
| eml_Latn | 3,450 | 0,5 | 15 M |
| pfl_Latn | 2,391 | 0,5 | 17 M |
| lad_Latn | 1,937 | 0,5 | 19 M |
| gos_Latn | 2,058 | 0,5 | 18 M |
| cor_Latn | 2,478 | 6,6 | 10 M |

No se han publicado resultados de benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en cualquier precision; 61 MB en fp32, aproximadamente 30 MB en fp16 y alrededor de 15 MB en int8. El cuello de botella es el contexto y el estado de las capas recurrentes, no los pesos.
- GPU recomendadas: cualquier GPU moderna sirve; el modelo es viable incluso en CPU. Para lotes grandes, una RTX 4090 o A100 permite throughput muy alto, pero no son necesarias.
- Cabe en GPU consumer: si, en cualquier GPU consumer de los ultimos diez anos, y tambien en CPU y en dispositivos moviles.
- Opciones de despliegue: transformers (libreria declarada), y por el formato safetensors, conversion a GGUF para llama.cpp u Ollama si se implementan los kernels de Gated DeltaNet; vLLM y TGI requeririan soporte de la arquitectura hibrida, no confirmado en la informacion disponible.
- Latencia y throughput estimados: no disponibles. La arquitectura hibrida con 4 capas de memoria lineal reduce el coste de contexto frente a atencion pura, pero no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Enfoque |
|---|---|---|---|---|---|
| YellowMIST-Decoder-15M-EU | 15,1 M | 512 | Hibrida Gated DeltaNet + atencion | Apache 2.0 | Base multilingue europea para dispositivo |
| SmolLM2-135M | 135 M | 8.192 | Transformer denso | Apache 2.0 | Base/instrucciones en ingles |
| Qwen2.5-0.5B | 494 M | 32.768 | Transformer denso | Apache 2.0 | Multilingue, instrucciones |
| TinyLlama-1.1B | 1,1 B | 2.048 | Transformer denso | Apache 2.0 | Base/chat en ingles |

La comparativa directa es dificil porque no hay benchmarks estandar publicados para YellowMIST. Frente a SmolLM2-135M y Qwen2.5-0.5B, la diferencia principal es la cobertura de lenguas minoritarias europeas y el tamano mucho menor, a costa de un contexto de solo 512 tokens y ausencia de afinado para instrucciones.

## Limitaciones y advertencias

- Es un modelo base: no sigue instrucciones ni mantiene conversaciones; usarlo directamente como chat produce resultados pobres.
- Contexto de solo 512 tokens, insuficiente para documentos largos o dialogos multi-turno extensos.
- Riesgo alto de alucinacion y de texto incoherente en generaciones largas por su capacidad limitada (15,1 M de parametros).
- Rendimiento desigual entre idiomas: los bits por caracter varian de 1,146 (italiano) a 3,450 (emiliano-romagnolo), y las lenguas con menos tokens de entrenamiento (sco, cor, rmy, eml) estan claramente peor cubiertas.
- El ingles esta limitado a un cuarto del entrenamiento, por lo que su rendimiento en ingles es inferior al de modelos de tamano similar centrados en esa lengua.
- No hay datos publicados sobre sesgos; al entrenarse con texto web, es probable que herede sesgos de ese corpus.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte.
- La arquitectura hibrida puede no ser compatible con todos los motores de inferencia (vLLM, TGI, llama.cpp) sin trabajo de adaptacion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta: no hay validacion de la comunidad ni casos de produccion documentados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/olaverse/YellowMIST-Decoder-15M-EU
- Framework Dew: https://github.com/Olaverse-Labs/dew
- Paper de Gated Delta Networks (Yang, Kautz, Hatamizadeh, 2024): https://arxiv.org/abs/2412.06464
- Kernels flash-linear-attention: https://github.com/fla-org/flash-linear-attention
