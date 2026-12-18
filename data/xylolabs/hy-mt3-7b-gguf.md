# Xylolabs/Hy-MT3-7B-GGUF

## Resumen

Hy-MT3-7B-GGUF es la version cuantizada en formato GGUF del modelo de traduccion automatica tencent/Hy-MT3-7B, publicada por Xylolabs. Se trata de un modelo de 7.504.568.320 parametros (7,5B) especializado en traduccion multilingue, disenado para ejecutarse en llama.cpp sobre CUDA, Metal o CPU, lo que permite desplegarlo en hardware de consumo y entornos sin GPU dedicada.

El modelo cubre un conjunto muy amplio de idiomas (mas de 100, incluyendo chino, ingles, espanol, arabe, hindi, coreano, japones y lenguas de bajos recursos como cebuano, waray o yiddish) y se distribuye bajo licencia Apache 2.0. Su relevancia actual radica en que ofrece una alternativa abierta y ejecutable localmente para pipelines de traduccion, con cuantizaciones calibradas mediante imatrix y con metricas de fidelidad (KL frente a BF16 y chrF++ sobre WMT24++) publicadas para cada nivel de cuantizacion.

La ficha se centra en la version GGUF de Xylolabs; los datos de arquitectura interna y entrenamiento del modelo base no estan detallados en la informacion disponible y se indican como no disponibles cuando corresponde.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base tencent/Hy-MT3-7B; familia transformer, detalles no especificados) |
| Parametros totales | 7.504.568.320 (7,5B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (el ejemplo de ejecucion usa -c 8192) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_M, Q2_K |
| Idiomas soportados | mas de 100: zh, it, km, en, de, my, fr, vi, fa, pt, ms, gu, es, id, ur, ja, tl, te, tr, hi, mr, ru, he, ar, pl, bn, ko, cs, ta, th, nl, uk, bo, mn, yue, kk, ug, el, cy, si, ro, ca, pa, hu, gl, sd, bg, eu, as, sr, af, or, hr, lb, kn, sk, mt, ml, sl, eo, sa, sq, yi, lo, mk, hy, jv, be, ka, su, lt, az, ceb, lv, uz, war, et, ky, sw, fi, tk, am, sv, tg, so, da, tt, mg, nb, ba, ht, nn, ku, is, ckb, ga, ps, gd, ne |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), con sidecar imatrix (Hy-MT3-7B.imatrix, 10,07 MB) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base tencent/Hy-MT3-7B en la documentacion proporcionada: no se especifica si emplea atencion estandar, atencion lineal u otra variante, ni el numero de capas, dimensiones o cabezas de atencion. Tampoco se documentan el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF, DPO u otras fases de alineacion.

Lo que si esta documentado es el proceso de cuantizacion realizado por Xylolabs: las cuantizaciones GGUF se generan con calibracion mediante imatrix (sidecar `Hy-MT3-7B.imatrix`), y se publican metricas de fidelidad frente al modelo BF16 original (divergencia KL sobre WikiText-2, chat y texto held-out, en bloques de 512 tokens con reparto 40/20/20) junto con chrF++ sobre 200 segmentos de WMT24++ por direccion. El EOS es el token 127960 (end-of-turn) y se recomienda llama.cpp en el commit `5a09582d80600fb5b0a8966e870061bddc8a3732` o posterior.

## Capacidades

- Traduccion automatica multilingue entre mas de 100 idiomas, con especial cobertura de pares que incluyen chino, ingles y lenguas de bajos recursos.
- Generacion de texto conversacional (el tag `conversational` y el pipeline `translation` estan declarados en el repo).
- Instrucciones de traduccion en lenguaje natural con control de formato de salida (el ejemplo de la model card pide explicitamente "only output the translated result without any additional explanation").
- Ejecucion local en llama.cpp sobre CUDA, Metal o CPU, con soporte de plantilla Jinja (`--jinja`).
- Compatible con endpoints (tag `endpoints_compatible`).
- No se documentan capacidades de vision, audio, tool calling ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Traduccion de documentacion tecnica en pipelines de CI/CD: el modelo puede invocarse desde `llama-server` o `llama-completion` para traducir ficheros Markdown o cadenas de recursos antes de publicar, con temperatura 0 para salidas deterministas y control de formato mediante instrucciones explicitas.
- Localizacion de interfaces de producto: con mas de 100 idiomas soportados y cuantizaciones de 3-8 GB, puede desplegarse en un servidor modesto para traducir cadenas de UI en lote, manteniendo coherencia terminologica mediante prompts con glosarios.
- Atencion al cliente multilingue: el modelo puede gestionar conversaciones multi-turno en el idioma del usuario y traducir a un idioma interno para su procesamiento, reduciendo la dependencia de APIs externas de traduccion.
- Traduccion de contenido editorial y articulos: la metrica chrF++ sobre WMT24++ (43,4-43,8 segun cuantizacion) permite estimar la calidad esperada; la cuantizacion Q8_0 minimiza la perdida de fidelidad (KL 0,0038 en WikiText-2) para textos sensibles.
- Procesamiento de datos multilingues en investigacion: util para normalizar o traducir corpus de lenguas de bajos recursos (cebuano, waray, yiddish, gaélico, etc.) en entornos sin acceso a GPU de gran capacidad.
- Despliegue en dispositivos edge o sin GPU: al ejecutarse en CPU via llama.cpp, es adecuado para aplicaciones de escritorio, servidores sin acelerador o entornos con restricciones de memoria, usando Q4_K_M (4,62 GB) o Q3_K_M (3,79 GB).
- Traduccion en tiempo real de mensajes de chat o correo: la latencia de llama.cpp con `-ngl 99` en GPU de consumo permite integrar el modelo en flujos de mensajeria con requisitos de baja latencia.

## Benchmarks y rendimiento

Metricas publicadas por Xylolabs para cada cuantizacion (KL frente a BF16 en WikiText-2, chat y held-out; chrF++ en 200 segmentos WMT24++ por direccion):

| Cuantizacion | Tamano | WikiText-2 KL | Chat KL | Held-out KL | chrF++ |
|---|---:|---:|---:|---:|---:|
| Xylolabs Q8_0 | 7,98 GB | 0,003794 | 0,002879 | 0,006260 | 43,69 |
| Xylolabs Q6_K | 6,16 GB | 0,008636 | 0,004969 | 0,011686 | 43,74 |
| Xylolabs Q5_K_M | 5,37 GB | 0,017033 | 0,009475 | 0,023824 | 43,79 |
| Xylolabs Q4_K_M | 4,62 GB | 0,041989 | 0,033675 | 0,058861 | 43,83 |
| Xylolabs Q4_K_S | 4,40 GB | 0,043985 | 0,037175 | 0,062311 | 43,77 |
| Xylolabs IQ4_XS | 4,17 GB | 0,079126 | 0,051231 | 0,116065 | 43,73 |
| Xylolabs Q3_K_M | 3,79 GB | 0,184679 | 0,112487 | 0,234513 | 43,81 |
| Xylolabs Q2_K | 3,01 GB | 0,550986 | 0,296734 | 0,564730 | 43,42 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, BLEU/COMET) en la informacion disponible. El repositorio remite a `BENCHMARKS.md` para el detalle completo y comparativas con otras cuantizaciones.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 3 GB (Q2_K, 3,01 GB de fichero) y 8 GB (Q8_0, 7,98 GB), mas overhead de contexto (el ejemplo usa `-c 8192`).
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM para cuantizaciones bajas; RTX 3060/4060 (8-12 GB) permiten Q5_K_M o Q6_K con contexto amplio; RTX 4090, A100 o H100 no son necesarias pero aceleran el throughput.
- Cabe en GPU de consumo: si, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090, etc.; tambien en GPUs integradas o Apple Silicon con Metal.
- Opciones de despliegue: llama.cpp (`llama-server`, `llama-completion`), y por extension cualquier frontend compatible con GGUF (Ollama, LM Studio, kobold.cpp) aunque no se mencionan explicitamente en la model card.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Hy-MT3-7B-GGUF | 7,5B | no disponible | Traduccion multilingue (GGUF cuantizado) | Apache 2.0 | Hugging Face, llama.cpp |
| tencent/Hy-MT3-7B (base) | 7,5B | no disponible | Traduccion multilingue (BF16) | Apache 2.0 | Hugging Face |
| NLLB-200 (Meta) | 600M-54B | 512 tokens aprox. | Traduccion multilingue (200 idiomas) | CC-BY-NC (no comercial) | Hugging Face |
| M2M-100 (Meta) | 418M-10B | 1024 tokens aprox. | Traduccion multilingue (100 idiomas) | MIT | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada; la comparativa se limita a parametros, licencia y disponibilidad. Los datos de contexto de NLLB-200 y M2M-100 son aproximados y no provienen de la documentacion de este modelo.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al ser un modelo entrenado sobre datos web multilingues, es esperable sesgo de dominio y calidad desigual entre idiomas de altos y bajos recursos.
- Riesgo de alucinacion: no cuantificado en la documentacion; en tareas de traduccion, el riesgo se manifiesta como omisiones o adiciones de contenido, especialmente en cuantizaciones bajas (Q2_K muestra KL de 0,55 en WikiText-2, muy superior a Q8_0).
- Limitaciones de contexto o idioma: la longitud de contexto no esta documentada; el ejemplo de ejecucion usa 8192 tokens. La calidad por idioma no se detalla individualmente, solo la media chrF++ sobre WMT24++.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar `LICENSE.txt` y `NOTICE` del repositorio para obligaciones de atribucion.
- Caveats para produccion: se requiere llama.cpp en el commit `5a09582d80600fb5b0a8966e870061bddc8a3732` o posterior; el EOS es el token 127960 (end-of-turn); para traduccion determinista se recomienda `--temp 0`; las cuantizaciones por debajo de Q4_K_M degradan notablemente la fidelidad (KL de 0,18 en Q3_K_M y 0,55 en Q2_K).
- El modelo esta etiquetado como `conversational`, pero su pipeline declarado es `translation`; no se documentan garantias de calidad en tareas generativas fuera de traduccion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Xylolabs/Hy-MT3-7B-GGUF
- Modelo base: https://huggingface.co/tencent/Hy-MT3-7B
- Repositorio de herramientas de cuantizacion de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: `BENCHMARKS.md` en el repositorio GGUF
- Licencia: `LICENSE.txt` y `NOTICE` en el repositorio GGUF
