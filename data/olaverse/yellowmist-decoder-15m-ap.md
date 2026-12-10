# olaverse/YellowMIST-Decoder-15M-AP

## Resumen

YellowMIST-Decoder-15M-AP es un modelo de lenguaje base de tipo decoder-only, extremadamente compacto (15,1 millones de parametros), desarrollado por olaverse como parte de la familia YellowMIST. Se trata de un modelo causal de generacion de texto disenado especificamente para tareas en dispositivo (on-device): traduccion, autocompletado, sugerencia de siguiente palabra y reescritura de textos cortos. Esta variante cubre el grupo Asia-Pacifico en escritura latina, con 111 idiomas etiquetados.

El modelo emplea una arquitectura hibrida denominada Dew (preset `dew-1-hybrid`), que combina capas de Gated DeltaNet (un mecanismo de memoria de tamano fijo que procesa el texto de izquierda a derecha) con capas de atencion tradicional, intercaladas con bloques feed-forward SwiGLU densos. Con 6 capas, tamano oculto de 320 y un contexto de entrenamiento de 512 tokens, el modelo esta pensado para ser ajustado (fine-tuned) y desplegado en entornos con recursos muy limitados.

Es relevante por su enfoque en eficiencia extrema y cobertura multilingue de lenguas de bajos recursos del Pacifico asiatico, un nicho escasamente atendido por los modelos comerciales. No es un modelo de chat ni de instrucciones: es una base para fine-tuning. Su licencia Apache 2.0 permite uso comercial sin restricciones significativas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dew (hibrida: Gated DeltaNet + atencion), preset `dew-1-hybrid`, 6 capas (4 Gated DeltaNet + 2 atencion), SwiGLU denso |
| Parametros totales | 15.147.112 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (entrenamiento) |
| Tipos de cuantizacion | no disponible (repo en safetensors fp32; 61 MB en fp32) |
| Idiomas soportados | 111 idiomas del grupo Asia-Pacifico en escritura latina (ace, ami, ape, asm, ban, bbc, bcl, ben, bew, bgp, bis, bjn, bru, bts, btx, cbk, ceb, cfm, cha, chk, cmn, cnh, ctd, dtp, eng, fij, fil, gil, gom, guj, hak, haw, hif, hil, hin, hmo, hmr, hnj, hui, iba, ilo, ind, ium, jav, jpn, jra, kaa, kac, kan, kha, kos, kpg, krj, lus, mad, mah, mak, mal, mar, meo, meu, min, mjw, mni, mps, mri, mui, mww, nan, nia, njo, npi, nrm, ory, pag, pam, pan, pau, pck, pon, ppk, rar, raw, rhg, rug, san, smo, sun, szy, tah, tam, tay, tcz, tel, tet, ton, tpi, trv, tsg, tuc, uig, urd, uzn, vap, vie, war, yap, zha, zom, zsm, zyb) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo usa la arquitectura Dew en su preset `dew-1-hybrid`, con un patron de capas `GGAGGA`: cuatro capas causales de Gated DeltaNet y dos capas de atencion, cada una con un bloque feed-forward SwiGLU denso. La capa Gated DeltaNet procede del trabajo de Yang, Kautz y Hatamizadeh, "Gated Delta Networks: Improving Mamba2 with Delta Rule" (2024), y el entrenamiento utiliza los kernels de flash-linear-attention en GPU. El tamano oculto es de 320 y el contexto de entrenamiento de 512 tokens. El primer token de cada texto es una etiqueta de idioma con formato de etiqueta lang.

El entrenamiento se realizo con objetivo de siguiente token sobre el corpus YellowMIST (texto web y de chat, con filtrado de licencias), totalizando 3.700 millones de tokens en 55.898 pasos de 128 x 512 tokens. Las lenguas minoritarias se repiten como maximo 4 veces y el ingles se limita a un cuarto del texto de entrenamiento. No se menciona RLHF ni DPO; es un modelo base puro. El tokenizer es un BPE de 16.384 tokens entrenado sobre el texto del grupo.

## Capacidades

- Generacion de texto causal (next-token prediction) como modelo base.
- Autocompletado y sugerencia de siguiente palabra en 111 idiomas del Pacifico asiatico.
- Traduccion y reescritura de textos cortos tras fine-tuning.
- Soporte multilingue con etiqueta de idioma explicita al inicio del texto.
- Capacidad de ajuste fino para tareas especificas de generacion en dispositivo.
- No soporta tool calling ni function calling de forma nativa.
- No soporta agentes ni razonamiento multi-paso de forma nativa.
- No tiene modo thinking, vision ni audio.
- No es un modelo de chat ni de instrucciones.

## Casos de uso

- Teclado predictivo en dispositivos moviles: el modelo sugiere la siguiente palabra en pausas entre palabras cuando supera un umbral de confianza, con un ahorro de pulsaciones medido entre el 0,2 % y el 127,5 % segun idioma, lo que lo hace adecuado para teclados de bajo consumo en lenguas del Pacifico.
- Autocompletado de frases en aplicaciones de mensajeria: con contexto de 512 tokens y 15 M de parametros, puede ejecutarse en el propio telefono para completar mensajes cortos sin conexion.
- Traduccion asistida de textos breves: tras fine-tuning, puede traducir entre lenguas del grupo Asia-Pacifico y el ingles, aprovechando la etiqueta de idioma para fijar la direccion.
- Reescritura de textos cortos en lenguas de bajos recursos: util para normalizar o reformular titulares y mensajes en idiomas como javanes, cebuano o ilocano.
- Investigacion linguistica: permite estudiar el comportamiento de arquitecturas hibridas Gated DeltaNet en lenguas con pocos datos, comparando bits por caracter entre idiomas.
- Prototipado rapido de modelos de lenguaje en entornos embebidos: su tamano de 61 MB en fp32 permite desplegarlo en microcontroladores o dispositivos con memoria limitada para experimentacion.
- Generacion de sugerencias en formularios y buscadores: puede predecir continuaciones de consultas cortas con baja latencia en el dispositivo.

## Benchmarks y rendimiento

Los resultados publicados se basan en bits por caracter (BPC) sobre documentos no vistos de hosts web no entrenados, una metrica independiente del tokenizer. La mediana es de 1,765 bits por caracter sobre 72 idiomas. La tabla siguiente recoge una seleccion representativa:

| Idioma | Bits por caracter | Pulsaciones ahorradas % | Tokens de entrenamiento |
|---|---|---|---|
| vie_Latn | 1,582 | 3,2 | 150 M |
| ind_Latn | 1,375 | 2,8 | 95 M |
| zsm_Latn | 1,338 | 5,8 | 107 M |
| fil_Latn | 1,364 | 3,0 | 132 M |
| uzn_Latn | 0,945 | 27,1 | 147 M |
| jav_Latn | 1,809 | 2,4 | 99 M |
| ceb_Latn | 1,224 | 3,4 | 105 M |
| sun_Latn | 1,431 | 5,0 | 98 M |
| hin_Latn | 1,384 | 4,6 | 107 M |
| mri_Latn | 1,373 | 1,9 | 110 M |
| haw_Latn | 1,332 | 2,7 | 112 M |
| ben_Latn | 1,843 | 127,5 | 49 M |
| rhg_Latn | 0,312 | 46,1 | 48 M |
| tam_Latn | 1,740 | 39,3 | 32 M |
| jpn_Latn | 1,075 | 40,3 | 8 M |
| pam_Latn | 0,799 | 52,5 | 9 M |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (61 MB de pesos mas activaciones y cache); en cuantizacion de 8 bits o 4 bits seria aun menor, aunque no se documentan tipos de cuantizacion.
- GPU recomendadas: cualquier GPU consumer moderna (GTX 1650, RTX 3060, RTX 4090) es mas que suficiente; tambien funciona en CPU.
- Cabe en cualquier GPU consumer e incluso en dispositivos moviles y microcontroladores.
- Opciones de despliegue: transformers (libreria nativa), llama.cpp y Ollama si se generan pesos GGUF (no incluidos en el repo), vLLM y TGI para despliegue en servidor.
- Latencia y throughput: no disponibles en la informacion proporcionada; por su tamano, la latencia esperada es muy baja en hardware moderno.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| YellowMIST-Decoder-15M-AP | 15,1 M | 512 | Apache 2.0 | Multilingue Asia-Pacifico, on-device |
| SmolLM-135M | 135 M | 2.048 | Apache 2.0 | Ingles, on-device |
| TinyLlama-1.1B | 1,1 B | 2.048 | Apache 2.0 | Ingles, proposito general |
| Qwen2.5-0.5B | 0,5 B | 32.768 | Apache 2.0 | Multilingue, proposito general |

YellowMIST-Decoder-15M-AP es aproximadamente 9 veces mas pequeno que SmolLM-135M y 33 veces mas pequeno que Qwen2.5-0.5B, pero cubre 111 idiomas del Pacifico asiatico que estos modelos apenas atienden. No se dispone de comparaciones directas de rendimiento en benchmarks estandar.

## Limitaciones y advertencias

- Es un modelo base, no un modelo de chat ni de instrucciones; requiere fine-tuning para tareas concretas.
- Contexto muy limitado (512 tokens), insuficiente para conversaciones largas o documentos extensos.
- Riesgo elevado de alucinacion y de generar texto incoherente en lenguas con pocos datos de entrenamiento (varios idiomas tienen menos de 1 M de tokens).
- Sesgos derivados del corpus web y de chat, con posible sobrerrepresentacion del ingles (limitado al 25 %) y de las lenguas con mas datos.
- Algunos idiomas muestran bits por caracter muy altos (por ejemplo, raw_Latn con 3,422 o asm_Latn con 3,079), lo que indica baja calidad de modelado.
- La licencia Apache 2.0 permite uso comercial, pero no se ofrecen garantias sobre el rendimiento en produccion.
- No soporta tool calling, agentes ni razonamiento multi-paso, lo que limita su uso en pipelines complejos.
- El tokenizer de 16.384 tokens puede no cubrir adecuadamente todas las variantes ortograficas de las lenguas minoritarias.

## Enlaces

- Hugging Face: https://huggingface.co/olaverse/YellowMIST-Decoder-15M-AP
- Repositorio Dew: https://github.com/Olaverse-Labs/dew
- Paper Gated Delta Networks: https://arxiv.org/abs/2412.06464
- Kernels flash-linear-attention: https://github.com/fla-org/flash-linear-attention
