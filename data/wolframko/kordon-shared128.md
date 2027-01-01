# wolframko/Kordon-Shared128

## Resumen

Kordon-Shared128 es una cabeza de etiquetado de secuencias (token classification) para deteccion de PII y secretos, desarrollada por Roman Khomutov (Winvestor, DSTU) y Artem Parshin (DSTU) dentro de la familia Kordon. El modelo no es un transformer completo: es una cabeza ligera compuesta por una BiGRU y un CRF con esquema BIOES que opera sobre los vectores de late-interaction de 128 dimensiones y normalizados L2 que exponen los encoders `perplexity-ai/pplx-embed-v2-late-0.6b` y `perplexity-ai/pplx-embed-v2-late-9b`.

La relevancia de este diseno esta en la portabilidad: la misma cabeza de 3,9 MB, entrenada unicamente sobre las salidas del encoder congelado de 0,6B, puede alimentarse directamente con el encoder de 9B sin reentrenar pesos (0 pasos de gradiente), obteniendo 95,58% de Macro AnyF1 con los sesgos originales del decodificador y 95,80% tras recalibrar el decodificador sobre validacion de 9B. Frente al 96,83% que alcanza con el encoder nativo de 0,6B, el coste de transferir a 9B es de aproximadamente 1 punto porcentual de Macro AnyF1.

El modelo se entrena sobre `wolframko/Kordon-Corpus-159K`, un corpus de 167.230 documentos en ruso e ingles con 18 clases de PII y secretos y 73 etiquetas BIOES, y se publica bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabeza BiGRU + CRF BIOES sobre vectores de late-interaction L2-normalizados de 128 dimensiones (encoder congelado) |
| Parametros totales | Cabeza de 3,9 MB; no se declara el numero de parametros del encoder base |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (depende de la ventana del encoder `pplx-embed-v2-late`) |
| Tipos de cuantizacion | No disponible para la cabeza; el proyecto Kordon reporta Q4/Q8 para otros modelos de la familia |
| Idiomas soportados | Ruso (ru) e ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | No disponible en la informacion proporcionada |

## Arquitectura y entrenamiento

Kordon-Shared128 separa el encoder de la cabeza de clasificacion. El encoder (`pplx-embed-v2-late-0.6b` o `pplx-embed-v2-late-9b`) se mantiene congelado y produce por token un vector de late-interaction de 128 dimensiones normalizado en L2. Sobre esa secuencia de vectores actua una BiGRU seguida de un CRF con esquema de etiquetado BIOES, con 73 etiquetas correspondientes a 18 clases de PII y secretos.

La cabeza se entreno exclusivamente con las salidas del encoder de 0,6B congelado. El experimento de transferencia a 9B consistio en sustituir el encoder por `pplx-embed-v2-late-9b` manteniendo fijos tanto los pesos de la cabeza como los del encoder (0 pasos de gradiente). Con los sesgos originales del decodificador el resultado fue de 95,58% de Macro AnyF1; una recalibracion del decodificador sobre salidas de validacion del 9B elevo la cifra a 95,80%. No se reporta uso de RLHF, DPO ni ajuste por preferencias en esta cabeza.

## Capacidades

- Deteccion de informacion personal identificable (PII) a nivel de token con etiquetado BIOES sobre 18 clases y 73 etiquetas.
- Deteccion de secretos y credenciales, evaluada en el holdout eGemma Secrets.
- Transferencia zero-shot entre encoders: la misma cabeza funciona con encoders de 0,6B y 9B sin reentrenamiento.
- Procesamiento de documentos en ruso e ingles.
- Salida estructurada mediante CRF, lo que impone coherencia en las secuencias de etiquetas BIOES.
- Integracion en pipelines de token classification (pipeline `token-classification` de Hugging Face).
- No se declara soporte de tool calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Redaccion y anonimizacion de documentos antes de enviarlos a un LLM externo: la cabeza marca spans de PII y secretos token a token, lo que permite enmascararlos de forma selectiva y reversible antes de la inferencia.
- Cumplimiento normativo en pipelines de datos: clasificacion de documentos empresariales como sensibles o limpios usando las metricas Leak y CleanFPR reportadas por el autor, adecuada para auditorias de tratamiento de datos personales.
- Deteccion de credenciales en repositorios y logs: el holdout eGemma Secrets evalua especificamente secretos, con 97,6% de AnyF1 al usar el encoder de 9B.
- Enrutado de documentos en atencion al cliente: separar tickets que contienen datos personales de los que no, para dirigirlos a flujos con controles de privacidad reforzados.
- Extraccion de entidades nombradas en corpus rusos e ingleses: el modelo mantiene 99,8% de AnyF1 en CastelStudio RU con el encoder nativo de 0,6B, lo que lo hace util para NER en dominios regulados en ruso.
- Reutilizacion de infraestructura de embeddings: al compartir la misma cabeza entre encoders de 0,6B y 9B, un equipo puede empezar con el encoder pequeno y migrar al grande sin reentrenar la cabeza, solo recalibrando el decodificador.
- Investigacion en transferencia entre encoders: la pareja de resultados 96,83% (0,6B) frente a 95,80% (9B recalibrado) sirve como referencia reproducible de degradacion por cambio de encoder.

## Benchmarks y rendimiento

Resultados de `zeroshot_06b_to_9b.json`. Cada columna de holdout muestra AnyF1 / Leak / CleanFPR en porcentaje. AnyF1 computa spans solapados; Leak es la proporcion de documentos sensibles con al menos una anotacion no detectada; CleanFPR es la proporcion de documentos limpios con al menos una falsa alarma segun la politica de etiquetado de cada dataset.

| Encoder congelado | Pasos de gradiente en destino | CastelStudio RU | eGemma Secrets | Hivetrace | RedMadRobot | Macro AnyF1 |
|---|---:|---|---|---|---|---:|
| `pplx-embed-v2-late-0.6b` | Nativo | 99,8 / 0,9 / 2,5 | 96,3 / 3,5 / 1,3 | 96,0 / 6,9 / 4,8 | 95,2 / 4,8 / 12,3 | 96,83% |
| `pplx-embed-v2-late-9b` | 0 (calibracion en destino) | 98,9 / 6,8 / 12,5 | 97,6 / 2,8 / 1,3 | 94,0 / 11,3 / 3,4 | 92,7 / 10,7 / 15,1 | 95,80% |

Discrepancia documentada por el propio autor: el resumen de la release indica `PERSON_FULL` 93% → 96% (+3,0 pp) y `PERSON_PARTIAL` 91% → 94% (+3,0 pp), mientras que la tabla por categorias del paper para RedMadRobot reporta 93,4% → 95,5% y 91,2% → 91,9% respectivamente. El autor senala que la diferencia en nombres parciales es demasiado grande para explicarse por redondeo.

## Requisitos de hardware

- La cabeza ocupa 3,9 MB, por lo que su coste de memoria es despreciable frente al del encoder.
- El requisito dominante es el encoder: `pplx-embed-v2-late-0.6b` para el modo nativo y `pplx-embed-v2-late-9b` para el modo transferido. No se proporcionan cifras de VRAM para estos encoders en la informacion disponible.
- En la familia Kordon, el modelo relacionado `Kordon-Probe-12M` (misma idea con cabeza de 12,5 MB) reporta 372 MiB en CPU con cuantizacion Q4 y 0 VRAM, con latencias de 26,8 a 59,7 ms por documento a tamano de lote ocho sobre CPU con AVX2; sirve como referencia del orden de magnitud del componente de clasificacion.
- Opciones de despliegue: no se detallan en la model card para este modelo concreto; el pipeline declarado es `token-classification` de Hugging Face, y la familia Kordon incluye variantes desplegables en CPU.
- Latencia y throughput especificos de Kordon-Shared128: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Tamano | Macro AnyF1 en 4 holdouts | Despliegue o rol |
|---|---|---|---|---|
| `Kordon-Probe-12M` | `pplx-0.6b` congelado, BiGRU de 2 capas + CRF | Cabeza de 12,5 MB, 372 MiB en CPU Q4 | 97,80% BF16, 97,55% CPU Q4 | GPU compartida o CPU AVX2 (0 VRAM, 26,8–59,7 ms/doc con lote de ocho) |
| `Kordon-0.6B-Full` | Qwen3.5 Hybrid de 12 capas afinado completo + CRF | 239M parametros activos, 480 MiB Q8, 366 MiB Q4 | 97,70% BF16, 97,28% CPU Q8 | GPU o CPU; Q4 en CPU, 22,3 ms a 32 tokens y 2.023 tok/s a 128 tokens |
| `Kordon-Shared128` | BiGRU y CRF sobre vectores late-interaction de 128 dimensiones congelados y normalizados L2 | Cabeza de 3,9 MB | 96,83% con 0,6B, 95,58% con 9B y sesgos de origen, 95,80% con 9B tras calibrar | Mismos pesos de cabeza para 0,6B y 9B |
| `Kordon-MoE-GRPO` | MoE disperso, 50M parametros activos, GRPO a nivel de documento | 1.016 MiB en CPU `Q4_0` | 97,03% en solitario, 97,10% con regex | CPU (0 VRAM); en 500 documentos empresariales, 31 predicciones de v5 y 56 de v5.1 sin respaldo de consenso |
| `Kordon-Teacher-9B` | `pplx-9b` Hybrid, LoRA `r=64` y BIOES-CRF | Adaptador de 307 MB | 97,73% (100,0% en CastelStudio RU, 1,90% de CleanFPR macro) | Miembro de `Kordon-3Ens` con peso 0,45 |
| `Kordon-Teacher-BGE` | `BAAI/bge-m3` (XLM-R, 568M) y BIOES-CRF | 1.083 MB | 97,90% (94,9% en RedMadRobot) | Miembro de `Kordon-3Ens` con peso 0,30 |

## Limitaciones y advertencias

- La transferencia a 9B degrada el rendimiento en tres de los cuatro holdouts: Hivetrace baja de 96,0 a 94,0 de AnyF1 y RedMadRobot de 95,2 a 92,7; en RedMadRobot la proporcion de documentos sensibles con algun span no detectado sube de 4,8% a 10,7%.
- El CleanFPR en RedMadRobot es alto en ambos modos (12,3% con 0,6B y 15,1% con 9B), lo que implica falsas alarmas frecuentes sobre documentos limpios bajo la politica de etiquetado de ese dataset.
- El modelo solo cubre ruso e ingles; no hay soporte declarado para otras lenguas.
- El entrenamiento de la cabeza se hizo exclusivamente con salidas del encoder de 0,6B; el comportamiento con otros encoders distintos de los dos `pplx-embed-v2-late` no esta validado.
- Existe una discrepancia no resuelta entre las cifras por categoria del resumen de la release y las del paper para `PERSON_PARTIAL` en RedMadRobot (94% frente a 91,9%), que el autor reconoce que no se explica por redondeo.
- La model card no documenta sesgos demograficos ni tasas de alucinacion; al ser un modelo de etiquetado, el riesgo principal es de falsos negativos (fugas de PII) y falsos positivos (bloqueo de documentos limpios), no de generacion.
- Obligaciones de licencia: Apache-2.0, seccion 4(d), exige conservar `LICENSE` y `NOTICE` en redistribuciones y derivados; el autor solicita ademas atribucion a Roman Khomutov y Artem Parshin con enlace al repositorio en usos de investigacion, benchmarks, productos, articulos o videos.
- Los encoders base tienen licencia MIT (`pplx-embed-v2-late-0.6b` y `pplx-embed-v2-late-9b`), compatible con el uso comercial bajo Apache-2.0.
- El repositorio figura con 0 descargas y 0 likes en el momento de la consulta y un tamano de 0,0 GB, lo que sugiere que los pesos pueden no estar publicados o que el repo solo contiene la cabeza; conviene verificarlo antes de integrarlo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wolframko/Kordon-Shared128
- Dataset: https://huggingface.co/datasets/wolframko/Kordon-Corpus-159K
- Paper tecnico (PDF): https://huggingface.co/wolframko/Kordon-Probe-12M/blob/main/paper/kordon_paper.pdf
- Coleccion Kordon: https://huggingface.co/collections/wolframko/kordon-6b1957975888c954eca76f64
- Kordon-Probe-12M: https://huggingface.co/wolframko/Kordon-Probe-12M
- Kordon-0.6B-Full: https://huggingface.co/wolframko/Kordon-0.6B-Full
- Kordon-MoE-GRPO: https://huggingface.co/wolframko/Kordon-MoE-GRPO
- Kordon-Teacher-9B: https://huggingface.co/wolframko/Kordon-Teacher-9B
- Kordon-Teacher-BGE: https://huggingface.co/wolframko/Kordon-Teacher-BGE
- Encoder base 0.6B: https://huggingface.co/perplexity-ai/pplx-embed-v2-late-0.6b
- Encoder base 9B: https://huggingface.co/perplexity-ai/pplx-embed-v2-late-9b
- Perfil del autor: https://huggingface.co/wolframko
- Perfil del coautor: https://huggingface.co/apararti
- Winvestor: https://winvestor.ru/
