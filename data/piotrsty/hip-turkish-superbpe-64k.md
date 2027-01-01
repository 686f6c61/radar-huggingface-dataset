# PiotrSty/HIP-turkish-superbpe-64k

## Resumen

HIP-turkish-superbpe-64k es un tokenizador de turco basado en SuperBPE, una variante de dos etapas de byte-level BPE que incorpora merges "cross-word" (fragmentos que cruzan palabras) denominados superwords. Lo desarrolla PiotrSty (firmado como Styla, Piotr) y se publica en Hugging Face bajo licencia Apache-2.0 con la libreria `tokenizers`.

El tokenizador resuelve un problema concreto: la tokenizacion eficiente del turco, una lengua aglutinante con palabras muy largas y sufijacion productiva que penaliza los tokenizadores genericos. Con un vocabulario de 63.488 entradas logra una fertility de 1,5494 y 5,356 bytes/token sobre la validacion `allenai/c4` en turco (4.000 lineas, 112.180 palabras), por encima de alternativas como Bilge-9B 144k (1,6347), TURNA 32k (1,7268) y o200k de GPT-4o (2,3610), y por debajo de su hermano HIP-turkish-superbpe-128k (1,3775).

Es relevante porque demuestra que un vocabulario de 64k con merges entre palabras puede acercarse al rendimiento de vocabularios de 128k con menos entradas de embedding, un compromiso util para modelos turcos con presupuesto de parametros ajustado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizador byte-level BPE en dos etapas (SuperBPE) con merges cross-word |
| Parametros totales | No aplica (tokenizador; 63.488 entradas de vocabulario, 63.269 merges mas alfabeto de bytes) |
| Parametros activos | No aplica |
| Longitud de contexto | No disponible (depende del modelo que lo use) |
| Tipos de cuantizacion | No aplica |
| Idiomas soportados | Turco (tr) |
| Licencia | Apache-2.0 |
| Formato de pesos | `tokenizer.json` (libreria `tokenizers`), compatible con `PreTrainedTokenizerFast` de `transformers` |

## Arquitectura y entrenamiento

El tokenizador sigue la receta SuperBPE en dos etapas. La etapa 1 es un byte-level BPE convencional con `normalizer: null` y `byte_fallback=true`, pretokenizador Split + ByteLevel y un vocabulario base de 51.200 entradas, identico al empleado en HIP-turkish-128k. La etapa 2 aprende 12.288 merges cross-word mediante un BPE a nivel de caracter sobre el flujo de tokens de la etapa 1, restringido a bloques de superword con un maximo de 8 tokens y 32 caracteres, entrenados con simbolos placeholder. Los merges resultantes capturan piezas multi-palabra (fragmentos del tipo `<word> <word>`) sobre el vocabulario base.

Los datos de entrenamiento provienen de `train_mix_200M.txt`: 100 millones de caracteres de Wikipedia en turco (instantanea del 2023-11-01) mas 100 millones de caracteres de `allenai/c4` en turco. No hay fase de RLHF ni DPO, al tratarse de un componente de tokenizacion. La perdida de exactitud es nula: al ser byte-level BPE con `byte_fallback=true`, el tokenizador es 100% lossless, verificado con 200 de 200 documentos aleatorios de validacion en ida y vuelta, casos limite (emoji, codigo, numeros, NFD, cadenas vacias, tabuladores y saltos de linea) y bytes latinos-1 en bruto. La penalizacion en eficiencia sobre entrada ya normalizada en NFD es del +51,0% (frente a +49,2% de HIP-turkish-128k-v1 y +71,2% de Bilge); sigue siendo lossless, solo afecta a la eficiencia.

## Capacidades

- Tokenizacion y detokenizacion exactas (ida y vuelta sin perdida) para texto turco.
- Segmentacion de palabras aglutinantes largas: el tokenizador codifica la palabra de prueba `Çekoslovakyalılaştıramadıklarımızdanmışsınız` en 8 tokens.
- Merges cross-word que reducen el numero de tokens en texto continuo, mejorando la relacion bytes/token en corpus reales.
- Cobertura a nivel de byte: maneja emoji, codigo, numeros, tabuladores, saltos de linea y bytes arbitrarios sin caracteres fuera de vocabulario.
- Compatibilidad directa con la API de `tokenizers` (`Tokenizer.from_file`, `encode`, `decode`) y con `PreTrainedTokenizerFast` de `transformers`.
- No es un modelo generativo: no tiene tool calling, agentes, razonamiento multi-paso, vision ni audio.

## Casos de uso

- Entrenamiento de modelos de lenguaje en turco con vocabulario contenido: usar este tokenizador fija 63.488 embeddings de entrada y salida, lo que reduce el coste de la capa de embedding frente a vocabularios de 128k o 200k en modelos pequenos y medianos.
- Ajuste fino de modelos turcos existentes con presupuesto de VRAM limitado: permite reentrenar el embedding y la LM head con menos memoria, manteniendo una fertility competitiva (1,5494 frente a 1,6347 de Bilge-9B 144k).
- Investigacion en tokenizacion comparada: sirve como punto de referencia de un modelo de 64k con SuperBPE para comparar frente a BPE clasico, TURNA o tokenizadores multilingues como el o200k de GPT-4o.
- Pipeline de preprocesado para corpus turcos: la naturaleza lossless permite tokenizar y detokenizar documentos de Wikipedia o web sin corrupcion, util en tareas de indexacion, deduplicacion o analisis de corpus.
- Sistemas de recuperacion y busqueda sobre texto turco: la tokenizacion byte-level garantiza cobertura total de cualquier consulta, incluidos caracteres turcos especiales (ç, ğ, ı, İ, ö, ş, ü) y simbolos.
- Clasificacion y etiquetado de texto en turco: la alta relacion bytes/token (5,356) reduce la longitud de las secuencias y, por tanto, el coste computacional en modelos encoder pequeenos.

## Benchmarks y rendimiento

Datos de la model card sobre `allenai/c4` `tr` validation (primeras 4.000 lineas, 112.180 palabras). La fertility y bytes/token son metricas del tokenizador, no de un modelo evaluado en tareas downstream; la columna "famous word" indica el numero de tokens que consume la palabra de prueba `Çekoslovakyalılaştıramadıklarımızdanmışsınız`.

| Tokenizador | Vocabulario | Fertility (menor es mejor) | Bytes/token (mayor es mejor) | Famous word |
|---|---:|---:|---:|---:|
| HIP-turkish-128k (v2) | 128.068 | 1,4443 | 5,746 | 6 |
| HIP-turkish-128k (v1) | 128.000 | 1,4445 | 5,745 | 8 |
| BERTurk 128k | 128.000 | 1,5058 | 5,511 | 8 |
| NC-128k | 128.000 | 1,5226 | 5,450 | 9 |
| HIP-turkish-superbpe-64k | 63.488 | 1,5494 | 5,356 | 8 |
| Bilge-9B 144k | 144.000 | 1,6347 | 5,077 | 10 |
| TURNA 32k | 32.000 | 1,7268 | 4,806 | 10 |
| o200k (GPT-4o) | 200.019 | 2,3610 | 3,515 | 18 |

No se han publicado resultados de benchmarks downstream (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, al tratarse de un tokenizador y no de un modelo de lenguaje.

## Requisitos de hardware

- VRAM para inferencia: no aplica por si solo; el tokenizador es una operacion de CPU y no requiere GPU.
- Memoria del proceso: `tokenizer.json` contiene 63.488 entradas, con un consumo tipico de decenas de MB en RAM, muy por debajo de un tokenizador de 128k o 200k.
- GPU recomendadas: ninguna especifica; cualquier CPU sirve, y en despliegues con modelo la GPU la marca el modelo de lenguaje que lo utilice.
- Cabe en cualquier consumer GPU porque no necesita GPU; el limite lo fija el modelo al que se asocie.
- Opciones de despliegue: la libreria `tokenizers` (Rust) y `transformers` mediante `PreTrainedTokenizerFast`; tambien es consumible en pipelines de vLLM o TGI cuando se integra en un modelo con ese vocabulario, aunque esas herramientas exigen un checkpoint completo, no solo el tokenizador.
- Latencia y throughput: no disponible en la informacion proporcionada; el coste de la etapa 2 (merges superword) anade trabajo respecto a un BPE simple, pero el autor no publica mediciones de velocidad.

## Comparativa con modelos similares

| Tokenizador | Vocabulario | Fertility (c4-tr) | Bytes/token | Licencia | Modelo asociado |
|---|---:|---:|---:|---|---|
| HIP-turkish-superbpe-64k | 63.488 | 1,5494 | 5,356 | Apache-2.0 | No (solo tokenizador) |
| HIP-turkish-superbpe-128k | 128.000 (familia 128k) | 1,3775 | No disponible | Apache-2.0 | No (solo tokenizador) |
| HIP-turkish-128k (v2) | 128.068 | 1,4443 | 5,746 | No disponible | No (solo tokenizador) |
| BERTurk 128k | 128.000 | 1,5058 | 5,511 | No disponible | Si (BERTurk) |
| Bilge-9B 144k | 144.000 | 1,6347 | 5,077 | No disponible | Si (Bilge-9B) |
| TURNA 32k | 32.000 | 1,7268 | 4,806 | No disponible | Si (TURNA) |
| o200k (GPT-4o) | 200.019 | 2,3610 | 3,515 | Propietaria | Si (GPT-4o) |

## Limitaciones y advertencias

- Disenado exclusivamente para turco: no hay evaluacion en otros idiomas y la fertility en lenguas no turcas no se ha medido.
- La penalizacion de eficiencia en entrada NFD es del +51,0%: si el pipeline normaliza a NFD antes de tokenizar, el numero de tokens puede crecer de forma notable (sin perdida de informacion).
- La ganancia de los merges cross-word depende del dominio: se entrenaron con Wikipedia y C4 en turco, por lo que en jerga tecnica, codigo o texto muy especializado el beneficio puede reducirse.
- Riesgo de alucinacion: no aplica directamente, al no ser un modelo generativo, pero la calidad de los merges condiciona la representacion que ve el modelo que lo use.
- Restricciones de licencia: Apache-2.0 permite uso comercial; al redistribuir hay que conservar el fichero `NOTICE` y la atribucion. Los datos de entrenamiento mantienen sus licencias propias, atribuidas en `NOTICE`; el tokenizador contiene estadisticas aprendidas (pesos de merge), no texto fuente reproducido.
- En produccion conviene validar el round-trip con el propio corpus antes de desplegar, aunque el autor reporta 200/200 documentos sin perdida.
- La etapa 2 requiere formacion especifica: no es un tokenizador BPE estandar y las herramientas que asumen vocabularios BPE puros pueden necesitar adaptaciones.

## Enlaces

- Hugging Face: https://huggingface.co/PiotrSty/HIP-turkish-superbpe-64k
- Tokenizador hermano de 128k: https://huggingface.co/PiotrSty/HIP-turkish-superbpe-128k
- DOI: https://doi.org/10.57967/hf/12897
- Fabryka AI (proyecto Slayer y benchmarks de tokenizadores): https://fabryka.ai/
- Dataset de evaluacion: https://huggingface.co/datasets/allenai/c4
