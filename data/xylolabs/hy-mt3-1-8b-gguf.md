# Xylolabs/Hy-MT3-1.8B-GGUF

## Resumen

Hy-MT3-1.8B-GGUF es la version cuantizada en formato GGUF del modelo de traduccion automatica tencent/Hy-MT3-1.8B, publicada por Xylolabs. Se trata de un modelo especializado en traduccion multilingue con 1.791.080.448 parametros, disenado para ejecutarse con llama.cpp en CUDA, Metal o CPU, lo que permite desplegarlo en hardware modesto, incluidos equipos de consumo.

El modelo cubre mas de 100 idiomas, entre ellos espanol, ingles, chino, aleman, frances, japones, coreano, arabe, hindi, ruso y una larga lista de lenguas de baja representacion como camboyano, birmano, malayo, gujarati, urdu, tailandes, tibetano, mongol, yiddish, cebuano, waray, etc. La cuantizacion con tecnicas como imatrix y distintos niveles de precision (desde Q8_0 hasta Q3_K_M) permite ajustar el equilibrio entre tamano en disco y fidelidad respecto al modelo BF16 original.

Su relevancia actual radica en que ofrece una alternativa de traduccion local, sin dependencia de APIs externas, con licencia Apache 2.0 y una ficha de benchmarks que documenta la degradacion de calidad (KL y chrF++) por nivel de cuantizacion. El repo ocupa 16,9 GB e incluye los distintos ficheros GGUF y sidecars de imatrix.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base tencent/Hy-MT3-1.8B; formato GGUF para llama.cpp) |
| Parametros totales | 1.791.080.448 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (el ejemplo de uso emplea -c 8192, pero no se confirma como contexto maximo) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_M (con imatrix) |
| Idiomas soportados | mas de 100 (zh, it, km, en, de, my, fr, vi, fa, pt, ms, gu, es, id, ur, ja, tl, te, tr, hi, mr, ru, he, ar, pl, bn, ko, cs, ta, th, nl, uk, bo, mn, yue, kk, ug, el, cy, si, ro, ca, pa, hu, gl, sd, bg, eu, as, sr, af, or, hr, lb, kn, sk, mt, ml, sl, eo, sa, sq, yi, lo, mk, hy, jv, be, ka, su, lt, az, ceb, lv, uz, war, et, ky, sw, fi, tk, am, sv, tg, so, da, tt, mg, nb, ba, ht, nn, ku, is, ckb, ga, ps, gd, ne) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |
| Tamano del repo | 16,9 GB (todos los ficheros) |
| Tamano por cuantizacion | Q8_0: 1,91 GB; Q6_K: 1,47 GB; Q5_K_M: 1,30 GB; Q4_K_M: 1,13 GB; Q4_K_S: 1,08 GB; IQ4_XS: 1,03 GB; Q3_K_M: 0,95 GB |
| EOS | token 120020 (end-of-turn) |
| Sidecar | Hy-MT3-1.8B.imatrix (4,81 MB) |
| Version minima de llama.cpp | commit 5a09582d80600fb5b0a8966e870061bddc8a3732 o superior |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base tencent/Hy-MT3-1.8B en la informacion proporcionada: no se especifica si es un transformer denso, MoE, SSM o hibrido, ni el numero de capas, dimensiones de atencion o mecanismo de atencion. Tampoco se documentan los datos de entrenamiento (numero de tokens, composicion del corpus, uso de RLHF/DPO o tecnicas de alineacion).

Lo que si se documenta es el proceso de cuantizacion aplicado por Xylolabs: se generan ficheros GGUF con distintos niveles de precision (Q8_0 hasta Q3_K_M), empleando un fichero imatrix (Hy-MT3-1.8B.imatrix, 4,81 MB) para guiar la cuantizacion y minimizar la perdida de calidad en capas sensibles. El modelo esta etiquetado como "conversational" y "endpoints_compatible", lo que sugiere soporte para plantillas de chat con --jinja en llama.cpp.

## Capacidades

- Traduccion automatica multilingue en mas de 100 idiomas, incluyendo pares directos entre lenguas de alta y baja representacion.
- Instrucciones de traduccion en lenguaje natural: el modelo acepta prompts como "Translate the following text into Korean..." y devuelve unicamente la traduccion.
- Modo conversacional (tag "conversational") con plantilla de chat compatible con --jinja.
- Compatibilidad con endpoints (tag "endpoints_compatible"), lo que facilita su integracion en servidores de inferencia.
- Ejecucion en llama.cpp con soporte CUDA, Metal y CPU.
- Decodificacion determinista con temperatura 0 recomendada en los ejemplos.
- No se documentan capacidades de vision, audio, tool calling, agentes o razonamiento multi-paso.

## Casos de uso

- Traduccion local en aplicaciones de escritorio: el modelo puede integrarse via llama.cpp en herramientas de traduccion offline para usuarios que necesitan procesar texto sensible sin enviarlo a APIs externas, gracias a su tamano reducido (1,13 GB en Q4_K_M) y soporte CPU/Metal/CUDA.
- Traduccion de documentacion tecnica multilingue: con soporte para mas de 100 idiomas y prompts de instruccion directa, se puede usar en pipelines de localizacion para traducir READMEs, manuales y cadenas de interfaz entre idiomas como espanol, ingles, chino, japones o aleman.
- Atencion al cliente multilingue en entornos con requisitos de privacidad: al ejecutarse en local, permite traducir conversaciones de soporte en tiempo real sin exponer datos a terceros, usando el modo conversacional con --jinja.
- Traduccion de contenido para comunidades de baja representacion: el modelo cubre idiomas como camboyano, birmano, cebuano, waray, tibetano o yiddish, lo que lo hace util para proyectos de preservacion linguistica o traduccion de contenidos comunitarios.
- Prototipado rapido de sistemas de traduccion en investigacion: la disponibilidad de siete niveles de cuantizacion con metricas KL y chrF++ documentadas permite a investigadores seleccionar el punto de equilibrio entre recursos y calidad para experimentos reproducibles.
- Despliegue en servidores de inferencia ligeros: con llama-server y --jinja, el modelo puede servir peticiones de traduccion en entornos con GPU modesta o solo CPU, integrándose en microservicios de traduccion bajo licencia Apache 2.0.
- Traduccion por lotes en pipelines de datos: para corpus de entrenamiento o datasets multilingues, el modelo puede procesar lotes con temperatura 0 y ventana de 8192 tokens (segun el ejemplo de uso), manteniendo consistencia en las traducciones.

## Benchmarks y rendimiento

La model card proporciona metricas de fidelidad respecto al modelo BF16 (KL divergence en WikiText-2, chat y texto reservado, con 40/20/20 chunks de 512 tokens) y calidad de traduccion (chrF++ sobre 200 segmentos de WMT24++ por direccion):

| Cuantizacion | Tamano | WikiText-2 KL | Chat KL | Held-out KL | chrF++ |
|---|---:|---:|---:|---:|---:|
| Xylolabs Q8_0 | 1,91 GB | 0,001531 | 0,001249 | 0,001884 | 41,80 |
| Xylolabs Q6_K | 1,47 GB | 0,005641 | 0,004730 | 0,006545 | 41,73 |
| Xylolabs Q5_K_M | 1,30 GB | 0,015369 | 0,012669 | 0,021031 | 41,76 |
| Xylolabs Q4_K_M | 1,13 GB | 0,032111 | 0,031628 | 0,042670 | 41,58 |
| Xylolabs Q4_K_S | 1,08 GB | 0,037508 | 0,036105 | 0,047985 | 41,59 |
| Xylolabs IQ4_XS | 1,03 GB | 0,052421 | 0,045714 | 0,061127 | 41,35 |
| Xylolabs Q3_K_M | 0,95 GB | 0,171603 | 0,149093 | 0,250698 | 40,27 |

Se observa que hasta Q4_K_M la degradacion en chrF++ es inferior a 0,25 puntos respecto a Q8_0, mientras que Q3_K_M muestra una caida notable (1,53 puntos) y un aumento marcado de la KL. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, BLEU, COMET) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,0 GB (Q3_K_M) a 2,0 GB (Q8_0), mas overhead de contexto. Con -c 8192 el consumo adicional de KV cache depende de la arquitectura interna, no documentada.
- GPU recomendadas: cualquier GPU con al menos 2-3 GB de VRAM libre, incluidas GTX 1650, RTX 3050, RTX 4060, RTX 4090, A100 o H100. El modelo es lo suficientemente pequeno para caber en practicamente cualquier GPU consumer moderna.
- Cabe en GPU consumer: si, en todas las GPU consumer con 2 GB o mas de VRAM; tambien puede ejecutarse integramente en CPU.
- Opciones de despliegue: llama.cpp (llama-server, llama-completion), con soporte CUDA, Metal y CPU. No se documenta compatibilidad con vLLM, Ollama o TGI en la informacion proporcionada.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- Nota: el ejemplo de la model card usa --ngl 99 para descargar todas las capas en GPU.

## Comparativa con modelos similares

No se dispone de datos comparativos con otros modelos de traduccion en la informacion proporcionada. Como referencia estructural, el modelo base es tencent/Hy-MT3-1.8B (licencia Apache 2.0, mas de 100 idiomas), y esta version GGUF mantiene la misma licencia y cobertura linguistica con pesos cuantizados para llama.cpp. No se han documentado alternativas comparables (por ejemplo, NLLB, M2M-100 o SeamlessM4T) en la informacion disponible, por lo que no se puede establecer una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- La cuantizacion introduce perdida de calidad: Q3_K_M muestra un aumento significativo de la KL (0,17-0,25) y una caida de chrF++ de mas de 1,5 puntos respecto a Q8_0; para produccion se recomienda Q4_K_M o superior.
- No se documenta la arquitectura interna ni el contexto maximo real del modelo base; el ejemplo usa -c 8192, pero no se confirma como limite.
- No se dispone de informacion sobre sesgos linguisticos, calidad por par de idiomas ni comportamiento en dominios especializados (medico, legal, tecnico).
- Riesgo de alucinacion en traduccion: no se documentan evaluaciones de fidelidad semantica (COMET, BLEU) ni tasas de error en segmentos largos o ambiguos.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar LICENSE.txt y NOTICE del repositorio.
- El modelo esta etiquetado como "conversational"; no se documenta si el modo chat degrada la calidad de traduccion respecto al modo instruccion puro.
- Requiere una version especifica de llama.cpp (commit 5a09582d80600fb5b0a8966e870061bddc8a3732 o superior) y el token EOS 120020 para un funcionamiento correcto.
- No se documentan capacidades de tool calling, agentes, vision ni audio; no debe asumirse su disponibilidad.
- El repo ocupa 16,9 GB por incluir todos los niveles de cuantizacion; descargar solo el fichero deseado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Hy-MT3-1.8B-GGUF
- Modelo base: https://huggingface.co/tencent/Hy-MT3-1.8B
- Benchmarks detallados: https://huggingface.co/Xylolabs/Hy-MT3-1.8B-GGUF/blob/main/BENCHMARKS.md
- Repositorio de herramientas de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Licencia: https://huggingface.co/Xylolabs/Hy-MT3-1.8B-GGUF/blob/main/LICENSE.txt
