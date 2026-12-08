# orcarouter/Hy-MT3-30B-A3B-abliterated

## Resumen

Hy-MT3-30B-A3B-abliterated es una variante "abliterated" (con las direcciones de rechazo eliminadas mediante edición de pesos) del modelo de traducción Hy-MT3-30B-A3B desarrollado originalmente por Tencent. El modelo base es un transformer con arquitectura de mezcla de expertos (MoE) de 30.064.725.888 parámetros totales, especializado en traducción automática multilingüe y publicado bajo licencia Apache 2.0. Esta versión concreta la publica el usuario orcarouter en Hugging Face con acceso restringido (gated).

El problema que resuelve es la traducción automática de alta calidad entre un conjunto muy amplio de idiomas (más de 90 códigos ISO listados en las etiquetas, incluyendo lenguas de bajos recursos como cingalés, jemer, birmano, guyaratí, telugu, kannada, malabar, entre otras). Al tratarse de una variante abliterated, el modelo ha sido modificado para eliminar los mecanismos de rechazo, lo que lo orienta a usos de red teaming y evaluación de seguridad más que a despliegues de producción convencionales.

La relevancia actual radica en que combina una arquitectura MoE eficiente en cómputo con cobertura lingüística extensa, y su naturaleza abliterated lo convierte en una pieza útil para investigadores de seguridad que necesitan evaluar comportamientos sin filtros de rechazo. El repositorio ocupa 60,1 GB y se distribuye en formato safetensors para la librería transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), familia hy_v3 |
| Parametros totales | 30.064.725.888 |
| Parametros activos | no disponible (el sufijo A3B sugiere ~3B activos, pero no se confirma en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo se lista safetensors en el repo) |
| Idiomas soportados | mas de 90 codigos ISO: zh, en, es, fr, de, it, pt, ru, ja, ko, ar, hi, bn, ta, te, mr, gu, kn, ml, pa, ur, ne, si, km, my, th, vi, id, ms, tl, fa, he, tr, pl, cs, sk, sl, hr, sr, bg, uk, be, mk, el, cy, ga, gd, is, nb, nn, sv, da, fi, et, lv, lt, hu, ro, ca, gl, eu, sq, mt, lb, af, sw, am, so, yi, ps, ku, ckb, hy, ka, az, kk, ky, uz, tk, tg, mn, bo, ug, lo, sa, eo, jv, su, ceb, war, mg, ht, ba, tt, sd, or, as, yue y otros |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo base Hy-MT3-30B-A3B emplea una arquitectura de mezcla de expertos (MoE) dentro de la familia hy_v3, con 30.064.725.888 parámetros totales. El sufijo "A3B" del nombre sugiere aproximadamente 3.000 millones de parámetros activos por token, lo que explicaría la eficiencia computacional típica de los diseños MoE, aunque este dato no se confirma explícitamente en la información disponible. Está especializado en traducción automática y se distribuye para la librería transformers con el pipeline de translation.

No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base. La variante abliterated implica una modificación post-entrenamiento consistente en la proyección de las direcciones de rechazo fuera de los pesos del modelo, técnica habitual en la comunidad de investigación de seguridad para eliminar comportamientos de negativa sin reentrenar. Esta operación altera el comportamiento conversacional del modelo y debe tenerse en cuenta en cualquier evaluación.

## Capacidades

- Traducción automática multilingüe entre más de 90 idiomas, incluyendo lenguas de bajos recursos y variedades regionales.
- Generación de texto conversacional derivada del modelo base.
- Cobertura de idiomas de script no latino: chino, árabe, hebreo, tailandés, jemer, birmano, cingalés, tamil, telugu, kannada, malabar, guyaratí, entre otros.
- Comportamiento sin rechazo (uncensored) como consecuencia de la abliteración, orientado a red teaming y evaluación de seguridad.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo de razonamiento (thinking mode), visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Traducción de documentación técnica multilingüe: el modelo puede traducir manuales y guías entre los más de 90 idiomas soportados, aprovechando su especialización en traducción y su arquitectura MoE para mantener un coste computacional contenido por token.
- Localización de productos para mercados de bajos recursos: útil para idiomas como cingalés, jemer o birmano, donde los modelos generalistas suelen tener un rendimiento inferior, gracias a la cobertura lingüística explícita del modelo.
- Evaluación de seguridad y red teaming: al ser una variante abliterated, permite a investigadores estudiar respuestas sin los mecanismos de rechazo del modelo base y comparar comportamientos frente a la versión original.
- Investigación sobre alineación y edición de pesos: sirve como caso de estudio de cómo la proyección de direcciones de rechazo afecta a las capacidades de traducción y generación, comparando con tencent/Hy-MT3-30B-A3B.
- Traducción de conversaciones multi-turno en atención al cliente: para idiomas cubiertos, puede gestionar diálogos de soporte en varios idiomas, aunque la longitud de contexto no está confirmada y debe validarse antes de producción.
- Generación de corpus paralelos para entrenamiento: puede emplearse para producir pares de traducción en idiomas minoritarios que alimenten otros sistemas de traducción o evaluaciones automáticas.
- Análisis de contenido multilingüe en investigación: para procesar y traducir grandes volúmenes de texto en decenas de idiomas dentro de pipelines de NLP.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp16/bf16): aproximadamente 60 GB solo para pesos, más memoria para activaciones y caché KV; se requiere al menos una GPU de 80 GB (A100 80GB, H100 80GB) o varias GPU para un despliegue cómodo.
- El repositorio ocupa 60,1 GB en safetensors, lo que confirma la necesidad de hardware de clase servidor para pesos sin cuantizar.
- GPU recomendadas: A100 80GB, H100 80GB, o configuraciones multi-GPU. No se dispone de datos de cuantización publicados en el repo, por lo que no se puede confirmar si cabe en GPU de consumo como RTX 4090 (24 GB) sin cuantizar.
- Opciones de despliegue: transformers (librería declarada); vLLM, llama.cpp, Ollama o TGI no están confirmados en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| orcarouter/Hy-MT3-30B-A3B-abliterated | 30.064.725.888 | no disponible | apache-2.0 | gated en Hugging Face | Variante abliterated del modelo de Tencent |
| tencent/Hy-MT3-30B-A3B | 30.064.725.888 (mismo base) | no disponible | apache-2.0 | Hugging Face | Modelo base original, con rechazos intactos |
| Otros modelos de traducción MoE de tamano similar | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion |

## Limitaciones y advertencias

- La abliteración elimina los mecanismos de rechazo del modelo base, lo que puede producir contenido inapropiado, ofensivo o inseguro; no es adecuado para despliegues de producción orientados al público sin filtros adicionales.
- Riesgo de alucinación y de traducciones incorrectas, especialmente en idiomas de bajos recursos donde los datos de entrenamiento suelen ser escasos.
- La longitud de contexto no está confirmada, lo que limita la planificación de despliegues con documentos largos.
- El acceso es restringido (gated): requiere aceptar condiciones en Hugging Face antes de descargar los pesos.
- El modelo tiene solo 47 descargas y 2 likes en el momento de la consulta, lo que indica una validación comunitaria muy limitada; conviene evaluar su calidad de forma independiente.
- Aunque la licencia es Apache 2.0, la modificación abliterated puede afectar a la idoneidad para uso comercial en aplicaciones sensibles; se recomienda revisar las condiciones del modelo base de Tencent.
- No se dispone de información sobre sesgos específicos, datos de entrenamiento ni evaluaciones de seguridad publicadas para esta variante.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/orcarouter/Hy-MT3-30B-A3B-abliterated
- Modelo base: https://huggingface.co/tencent/Hy-MT3-30B-A3B
