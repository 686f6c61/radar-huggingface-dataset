# Xylolabs/Hy-MT3-30B-A3B-GGUF

## Resumen

Hy-MT3-30B-A3B-GGUF es la version cuantizada en formato GGUF del modelo de traduccion automatica Hy-MT3-30B-A3B, desarrollado originalmente por Tencent y empaquetado para llama.cpp por Xylolabs. Se trata de un modelo de arquitectura Mixture of Experts (MoE) con 30.064.725.888 parametros totales y aproximadamente 3.000 millones de parametros activos por token (de ahi la nomenclatura A3B), disenado especificamente para tareas de traduccion multilingue entre mas de 90 idiomas.

El modelo cubre un espectro linguistico inusualmente amplio, desde idiomas de alto recurso como ingles, chino, espanol o frances hasta lenguas de bajos recursos como tibetano, mongol, yiddisch, cebuano, waray o kurdo sorani. La relevancia de esta publicacion radica en que permite ejecutar un modelo de traduccion MoE de 30B en hardware de consumo o en servidores sin GPU de gama alta, gracias a la cuantizacion GGUF y a que solo se activan unos 3B parametros por token, lo que reduce drasticamente los requisitos de computo en inferencia.

La ficha se centra en la version GGUF publicada por Xylolabs, que incluye cuantizaciones desde Q2_K (12,10 GB) hasta Q8_0 (29,50 GB) con datos de divergencia KL y chrF++ publicados por el autor del empaquetado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformer (detalles internos no disponibles) |
| Parametros totales | 30.064.725.888 (30B) |
| Parametros activos | Aproximadamente 3B (indicado por el sufijo A3B; cifra exacta no disponible) |
| Longitud de contexto | No disponible en la informacion proporcionada (el ejemplo de llama-server usa `-c 8192`) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_M, Q2_K |
| Idiomas soportados | Mas de 90 idiomas, entre ellos zh, en, es, fr, de, it, pt, ja, ko, ru, ar, hi, vi, th, tr, nl, pl, uk, he, bn, ta, te, mr, gu, ur, km, my, tl, ms, id, fa, cs, el, cy, si, ro, ca, pa, hu, gl, sd, bg, eu, as, sr, af, or, hr, lb, kn, sk, mt, ml, sl, eo, sa, sq, yi, lo, mk, hy, jv, be, ka, su, lt, az, ceb, lv, uz, war, et, ky, sw, fi, tk, am, sv, tg, so, da, tt, mg, nb, ba, ht, nn, ku, is, ckb, ga, ps, gd, ne, bo, mn, yue, kk, ug |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |
| Tamano del repositorio | 157,4 GB (todas las cuantizaciones) |
| Pipeline | translation |
| Modelo base | tencent/Hy-MT3-30B-A3B |
| Token EOS de fin de turno | 120025 |
| Sidecar incluido | Hy-MT3-30B-A3B.imatrix (240,99 MB) |
| Version minima de llama.cpp | Commit 5a09582d80600fb5b0a8966e870061bddc8a3732 o superior |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura Mixture of Experts (MoE), segun indican las etiquetas del repositorio y la nomenclatura A3B (aproximadamente 3B parametros activos sobre 30B totales). Esta configuracion permite que cada token active solo una fraccion de los expertos, reduciendo el coste computacional por token respecto a un modelo denso de 30B, aunque el modelo completo debe residir en memoria.

No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni innovaciones tecnicas especificas del modelo base en la informacion proporcionada. El pipeline declarado es `translation`, y la model card del empaquetado GGUF incluye ejemplos de prompt orientados a traduccion directa con instrucciones del tipo "Translate the following text into Korean. Note that you should only output the translated result without any additional explanation". El empaquetado de Xylolabs emplea un fichero imatrix para la cuantizacion, lo que indica que las cuantizaciones se han calibrado con datos de importancia para preservar la calidad en tamanos reducidos.

## Capacidades

- Traduccion automatica multilingue entre mas de 90 idiomas, incluyendo pares con idiomas de bajos recursos (tibetano, mongol, yiddisch, cebuano, waray, kurdo sorani, gaélico escoces, nepalí, entre otros).
- Generacion de texto conversacional (etiqueta `conversational` en el repositorio).
- Instrucciones de traduccion con formato de prompt directo y salida controlada (solo el texto traducido, sin explicaciones adicionales).
- Compatibilidad con endpoints (`endpoints_compatible` en los tags).
- Ejecucion en llama.cpp sobre CUDA, Metal y CPU.
- Soporte de plantilla Jinja (`--jinja` en llama-server).
- No se ha documentado en la informacion disponible soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Traduccion de documentacion tecnica multilingue: el modelo puede traducir manuales, guias y articulos entre pares de idiomas poco frecuentes (por ejemplo, espanol a tibetano o ingles a cebuano) que los modelos comerciales generalistas suelen cubrir de forma deficiente, gracias a su cobertura de mas de 90 idiomas.
- Localizacion de productos para mercados emergentes: empresas que necesitan localizar interfaces, correos o material de marketing en idiomas como jemer, birmano, urdu o kurdo sorani pueden desplegar el modelo en local con llama.cpp y evitar costes por token de APIs externas.
- Traduccion en entornos con requisitos de privacidad: al ejecutarse en local mediante GGUF, el modelo permite traducir documentos sensibles (contratos, informes medicos, comunicaciones legales) sin enviar datos a servicios en la nube.
- Atencion al cliente multilingue: el modelo puede gestionar respuestas y traducciones en conversaciones con usuarios que hablan idiomas de bajos recursos, integrándose en un servidor llama-server con plantilla Jinja.
- Procesamiento por lotes de corpus multilingues: investigadores que necesitan traducir grandes volumenes de texto entre idiomas minoritarios pueden usar la cuantizacion Q4_K_M (18,98 GB) en una unica GPU de 24 GB o en CPU con alto rendimiento, con chrF++ estable en torno a 43,8 segun los datos del empaquetado.
- Traduccion en dispositivos con recursos limitados: la cuantizacion Q2_K (12,10 GB) o IQ4_XS (16,91 GB) permite desplegar el modelo en estaciones de trabajo con GPU de consumo, manteniendo un chrF++ de 43,33 y 43,80 respectivamente segun la tabla publicada.
- Traduccion de subtitulos y contenido audiovisual: el modelo puede traducir guiones y subtitulos entre pares de idiomas con requisitos de contexto moderado, usando el parametro `-c 8192` del ejemplo de llama-server.

## Benchmarks y rendimiento

Los datos publicados en la model card del empaquetado GGUF son metricas de calidad de cuantizacion (divergencia KL y chrF++), no benchmarks estandar de traduccion como WMT o FLORES:

| Cuantizacion | Tamano | WikiText-2 KL | Chat KL | Held-out KL | chrF++ |
|---|---:|---:|---:|---:|---:|
| Q8_0 | 29,50 GB | 0,042717 | 0,030018 | 0,066924 | 43,83 |
| Q6_K | 25,11 GB | 0,043942 | 0,032400 | 0,068222 | 44,00 |
| Q5_K_M | 21,96 GB | 0,048884 | 0,035770 | 0,099190 | 43,71 |
| Q4_K_M | 18,98 GB | 0,064053 | 0,044697 | 0,105201 | 43,81 |
| Q4_K_S | 17,25 GB | 0,074510 | 0,045868 | 0,111486 | 43,77 |
| IQ4_XS | 16,91 GB | 0,081084 | 0,048743 | 0,122981 | 43,80 |
| Q3_K_M | 15,33 GB | 0,130692 | 0,076324 | 0,168438 | 43,83 |
| Q2_K | 12,10 GB | 0,302520 | 0,177591 | 0,344441 | 43,33 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, WMT, FLORES) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente el tamano del fichero GGUF mas overhead. Q8_0 requiere unos 29,5 GB, Q4_K_M unos 19 GB, IQ4_XS unos 17 GB y Q2_K unos 12 GB.
- GPU recomendadas: para Q8_0 y Q6_K, GPU de 32-48 GB (A100 40GB, H100, RTX A6000). Para Q4_K_M, GPU de 24 GB (RTX 4090, RTX 3090, A10G). Para IQ4_XS y Q2_K, GPU de 16-24 GB (RTX 4080, RTX 4090, A10).
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) con Q4_K_M o inferior; en RTX 4080 o 4070 Ti (16 GB) con IQ4_XS o Q2_K.
- Opciones de despliegue: llama.cpp (llama-server, llama-completion) con soporte CUDA, Metal y CPU. El ejemplo de la model card usa `llama-server -m Hy-MT3-30B-A3B-Q4_K_M.gguf --jinja -ngl 99 -c 8192`.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Al ser un MoE con aproximadamente 3B parametros activos, el rendimiento por token deberia ser sustancialmente superior al de un modelo denso de 30B, pero no se han publicado cifras concretas.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de modelos comparables de la misma categoria (traduccion multilingue MoE de ~30B). A modo de referencia estructural:

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Hy-MT3-30B-A3B-GGUF (Xylolabs) | 30B totales / ~3B activos | No disponible | Mas de 90 | Apache 2.0 | GGUF |
| tencent/Hy-MT3-30B-A3B (base) | 30B totales / ~3B activos | No disponible | Mas de 90 | Apache 2.0 | Safetensors (presumible) |
| Alternativas de traduccion de ~30B | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- La informacion disponible no detalla sesgos conocidos del modelo base; al ser un modelo de traduccion, puede heredar sesgos de los corpus de entrenamiento en funcion del idioma y del dominio.
- Riesgo de alucinacion: como todo modelo generativo, puede producir traducciones fluidas pero incorrectas, especialmente en idiomas de bajos recursos o en textos tecnicos especializados. No se han publicado evaluaciones de fidelidad en dominios concretos.
- Limitaciones de contexto: la longitud de contexto del modelo base no esta documentada en la informacion proporcionada; el ejemplo de llama-server usa 8192 tokens, lo que sugiere que ese es un valor operativo razonable, pero no confirma el maximo.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion y avisos de licencia. El repositorio incluye `LICENSE.txt` y `NOTICE` que deben respetarse.
- Caveat de cuantizacion: las cuantizaciones agresivas (Q2_K, Q3_K_M) muestran un aumento notable de la divergencia KL (0,30 y 0,13 en WikiText-2 respectivamente) aunque el chrF++ se mantiene relativamente estable; para produccion se recomienda Q4_K_M o superior.
- Requiere una version reciente de llama.cpp (commit 5a09582d80600fb5b0a8966e870061bddc8a3732 o posterior) y el token EOS especifico 120025 para el fin de turno.
- El modelo esta orientado a traduccion; su uso como modelo conversacional general puede degradar la calidad de las traducciones si no se controla el formato del prompt.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Hy-MT3-30B-A3B-GGUF
- Modelo base: https://huggingface.co/tencent/Hy-MT3-30B-A3B
- Repositorio del empaquetador (Xylolabs tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: BENCHMARKS.md en el repositorio de Hugging Face
- Licencia: LICENSE.txt y NOTICE en el repositorio de Hugging Face
