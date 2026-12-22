# Xylolabs/Hy-MT3-7B-GGUF

## Resumen

Hy-MT3-7B-GGUF es la version cuantizada en formato GGUF del modelo de traduccion automatica tencent/Hy-MT3-7B, publicada por Xylolabs. El modelo base lo desarrolla Tencent y esta especializado en traduccion neuronal multilingue, con soporte declarado para mas de 90 idiomas que abarcan desde lenguas mayoritarias (ingles, chino, espanol, frances, aleman) hasta idiomas de bajos recursos (khmer, birmano, tibetano, cebuano, waray, etc.).

La relevancia de esta publicacion reside en que ofrece el modelo listo para ejecutarse con llama.cpp sobre CUDA, Metal o CPU, con un abanico amplio de cuantizaciones (desde Q8_0 de 7,98 GB hasta IQ1_S de 1,85 GB) y una matriz de evaluacion detallada que reporta divergencia KL frente a la referencia BF16 y puntuaciones chrF++ en 200 segmentos WMT24++ por direccion. Esto permite elegir el compromiso entre tamano y calidad de traduccion de forma empirica, sin necesidad de reentrenar ni de disponer de GPU de datacenter.

El modelo tiene 7.504.568.320 parametros (aproximadamente 7,5B) y licencia Apache 2.0, lo que facilita su uso comercial y su integracion en pipelines de traduccion on-premise o en entornos con restricciones de privacidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 7.504.568.320 (aproximadamente 7,5B) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible (el ejemplo de ejecucion usa `-c 8192`) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_NL, IQ4_XS, Q3_K_M, IQ3_M, IQ3_S, IQ3_XXS, Q2_K, IQ2_M, IQ2_S, IQ2_XS, IQ2_XXS, IQ1_M, IQ1_S |
| Idiomas soportados | Mas de 90: zh, it, km, en, de, my, fr, vi, fa, pt, ms, gu, es, id, ur, ja, tl, te, tr, hi, mr, ru, he, ar, pl, bn, ko, cs, ta, th, nl, uk, bo, mn, yue, kk, ug, el, cy, si, ro, ca, pa, hu, gl, sd, bg, eu, as, sr, af, or, hr, lb, kn, sk, mt, ml, sl, eo, sa, sq, yi, lo, mk, hy, jv, be, ka, su, lt, az, ceb, lv, uz, war, et, ky, sw, fi, tk, am, sv, tg, so, da, tt, mg, nb, ba, ht, nn, ku, is, ckb, ga, ps, gd, ne |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con sidecar imatrix de 10,07 MB) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base tencent/Hy-MT3-7B (tipo de transformer, atencion, capas, etc.). Se trata de un modelo de traduccion con 7,5B de parametros, etiquetado en el Hub con el pipeline `translation` y con la marca `conversational`, lo que indica que admite formato de conversacion por turnos ademas de la traduccion directa.

El proceso de cuantizacion emplea una matriz de importancia (imatrix) de 10,07 MB, lo que sugiere una cuantizacion guiada por importancia de pesos para preservar mejor la calidad en los niveles bajos de bits. El token EOS es 127960 (fin de turno), dato relevante para la configuracion de llama.cpp. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Traduccion automatica multilingue en mas de 90 idiomas, incluyendo pares con idiomas de bajos recursos (khmer, birmano, tibetano, cebuano, waray, etc.).
- Formato conversacional (tag `conversational`), con soporte de plantilla de chat via `--jinja` en llama.cpp.
- Ejecucion en llama.cpp sobre CUDA, Metal y CPU.
- Modo de cuantizacion con imatrix para preservar calidad a baja precision.
- No se documentan en la informacion disponible capacidades de tool calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Traduccion de documentacion tecnica multilingue: el modelo puede traducir manuales y guias entre los mas de 90 idiomas soportados, con la ventaja de que las cuantizaciones Q4_K_M (4,62 GB) o Q5_K_M (5,37 GB) mantienen chrF++ practicamente identico al Q8_0 (43,83 frente a 43,69), lo que permite desplegarlo en servidores modestos sin perdida apreciable de calidad.
- Localizacion de contenido web y aplicaciones: integrable en un pipeline que reciba texto por lotes y lo traduzca a multiples idiomas de destino, usando llama-server con `-c 8192` para manejar parrafos largos o documentos de varias paginas.
- Traduccion on-premise con requisitos de privacidad: al ejecutarse en llama.cpp sobre CPU o GPU local, permite procesar textos sensibles (legal, sanitario, interno) sin enviar datos a servicios en la nube.
- Atencion al cliente multilingue: el formato conversacional y el soporte de decenas de idiomas permiten construir un asistente que traduzca consultas entrantes y respuestas salientes en tiempo real, manteniendo el contexto de la conversacion en la ventana configurada.
- Traduccion de idiomas de bajos recursos: el modelo cubre lenguas como khmer, birmano, tibetano, cebuano, waray, yiddish, luxemburgues o gaélico escoces, escenarios donde los modelos comerciales suelen tener cobertura limitada o inexistente.
- Evaluacion y seleccion de cuantizacion en produccion: la matriz de KL y chrF++ publicada permite escoger el archivo GGUF segun el presupuesto de VRAM (por ejemplo, IQ3_M de 3,56 GB para entornos muy limitados o Q6_K de 6,16 GB cuando la fidelidad al BF16 es prioritaria).
- Traduccion de subtitulos y transcripciones: con 200 segmentos WMT24++ evaluados por direccion, el modelo esta orientado a segmentos cortos tipicos de subtitulado, y la baja latencia de un 7,5B cuantizado en GPU consumer lo hace apto para procesamiento por lotes.

## Benchmarks y rendimiento

Los datos publicados en la model card corresponden a divergencia KL frente a la referencia BF16 (WikiText-2, chat y texto reservado) y chrF++ en 200 segmentos WMT24++ por direccion:

| Quant | Tamano | Wiki KL | Chat KL | Held KL | chrF++ |
|---|---:|---:|---:|---:|---:|
| Q8_0 | 7,98 GB | 0,0038 | 0,0029 | 0,0063 | 43,69 |
| Q6_K | 6,16 GB | 0,0086 | 0,0050 | 0,0117 | 43,74 |
| Q5_K_M | 5,37 GB | 0,0170 | 0,0095 | 0,0238 | 43,79 |
| Q4_K_M | 4,62 GB | 0,0420 | 0,0337 | 0,0589 | 43,83 |
| Q4_K_S | 4,40 GB | 0,0440 | 0,0372 | 0,0623 | 43,77 |
| IQ4_NL | 4,38 GB | 0,0755 | 0,0530 | 0,1164 | no disponible |
| IQ4_XS | 4,17 GB | 0,0791 | 0,0512 | 0,1161 | 43,73 |
| Q3_K_M | 3,79 GB | 0,1847 | 0,1125 | 0,2345 | 43,81 |
| IQ3_M | 3,56 GB | 0,2041 | 0,1263 | 0,2563 | no disponible |
| IQ3_S | 3,46 GB | 0,2213 | 0,1347 | 0,2717 | no disponible |
| IQ3_XXS | 3,05 GB | 0,3480 | 0,2131 | 0,4119 | no disponible |
| Q2_K | 3,01 GB | 0,5510 | 0,2967 | 0,5647 | 43,42 |
| IQ2_M | 2,72 GB | 0,4831 | 0,3268 | 0,6151 | no disponible |
| IQ2_S | 2,53 GB | 0,6146 | 0,4031 | 0,7840 | no disponible |
| IQ2_XS | 2,43 GB | 0,6973 | 0,4531 | 0,8205 | no disponible |
| IQ2_XXS | 2,23 GB | 0,8900 | 0,5556 | 0,9683 | no disponible |
| IQ1_M | 1,99 GB | 1,3377 | 0,9020 | 1,4929 | no disponible |
| IQ1_S | 1,85 GB | 1,6111 | 1,0598 | 1,6886 | no disponible |

Observaciones: hasta Q3_K_M (3,79 GB) el chrF++ se mantiene por encima de 43,4, y el degradado de calidad se acelera notablemente por debajo de IQ2_XXS (KL superior a 0,8). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: desde aproximadamente 1,85 GB (IQ1_S) hasta 7,98 GB (Q8_0) solo para pesos; hay que sumar el espacio de la cache KV segun la longitud de contexto (el ejemplo usa `-c 8192`).
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para Q4_K_M o Q5_K_M; RTX 3060 12 GB, RTX 4070, RTX 4090, A100 o H100 ofrecen margen sobrado para contexto largo. El modelo es lo bastante pequeno para ejecutarse tambien en CPU.
- Cabe en GPU consumer: si, practicamente cualquier GPU consumer moderna con 8 GB o mas puede ejecutar Q4_K_M (4,62 GB) o Q5_K_M (5,37 GB) con contexto moderado; Q8_0 (7,98 GB) requiere 10-12 GB de VRAM para dejar espacio a la cache KV.
- Opciones de despliegue: llama.cpp (llama-server, llama-cli), con soporte CUDA, Metal y CPU; el repositorio es compatible con endpoints (tag `endpoints_compatible`) y con Ollama u otros frontends que consuman GGUF.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. Como referencia estructural, el propio modelo base tencent/Hy-MT3-7B (BF16, sin cuantizar) es la alternativa natural cuando se busca maxima fidelidad y se dispone de hardware suficiente; las cuantizaciones de esta ficha permiten reducir el requisito de VRAM de mas de 15 GB (BF16) a entre 2 y 8 GB.

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Hy-MT3-7B-GGUF | 7,5B | no disponible | Apache 2.0 | GGUF (18 cuantizaciones) | Hugging Face |
| tencent/Hy-MT3-7B | 7,5B | no disponible | Apache 2.0 | safetensors (BF16) | Hugging Face |
| Otros modelos de traduccion de ~7B | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No se documentan sesgos conocidos del modelo en la informacion disponible; al ser un modelo multilingue entrenado con datos web, es razonable esperar sesgos culturales y de dominio, pero no hay evidencia publicada en esta ficha.
- Riesgo de alucinacion: no se han publicado evaluaciones especificas de fidelidad en traduccion mas alla del chrF++; en cuantizaciones muy bajas (IQ2 y IQ1) la divergencia KL supera 0,5-1,6, lo que indica degradacion sustancial que puede manifestarse como omisiones o errores de traduccion.
- Limitaciones de contexto: no se especifica la longitud de contexto nativa del modelo; el ejemplo de ejecucion usa 8192 tokens, y no hay garantia documentada de que el modelo soporte ventanas mayores sin degradacion.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar `LICENSE.txt` y `NOTICE` del repositorio, que incluyen copyright de Jiyong Youn (hletrd) y Xylolabs Inc.
- Caveat importante para produccion: el token EOS es 127960 (fin de turno); si la plantilla de chat o el cliente no lo configuran correctamente, pueden aparecer generaciones truncadas o continuaciones no deseadas. Se recomienda usar `--jinja` en llama-server.
- El modelo esta etiquetado como `translation` y `conversational`; no hay evidencia de capacidades de razonamiento, codigo o tool calling, por lo que no deberia usarse fuera de tareas de traduccion o conversacion traducida sin validacion previa.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Xylolabs/Hy-MT3-7B-GGUF
- Modelo base: https://huggingface.co/tencent/Hy-MT3-7B
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/hy-mt3-7b-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Hy-MT3-7B-GGUF/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/Hy-MT3-7B-GGUF/blob/main/accuracy-by-size.csv
