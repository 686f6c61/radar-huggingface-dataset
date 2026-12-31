# PiotrSty/HIP-turkish-128k

## Resumen

HIP-turkish-128k es un tokenizador byte-level BPE para turco desarrollado por PiotrSty (Piotr Styla), publicado en Hugging Face bajo licencia Apache-2.0. No es un modelo generativo con pesos entrenados, sino un componente de preprocesamiento: un vocabulario de 128.068 entradas (128.000 base mas 68 merges adicionales alineados con cadenas de sufijos morfologicos) destinado a ser usado como pieza de un LM turco. Su problema objetivo es la alta aglutinacion del turco, que penaliza a los tokenizadores multilingues genericos: la palabra `Çekoslovakyalılaştıramadıklarımızdanmışsınız` se codifica en 6 tokens, frente a 18 con el tokenizador o200k de GPT-4o.

La version v2 anade 68 merges agrupados por armonia vocalica que cubren cadenas flexivas (evidencial + persona, progresivo + persona, pasado + persona con alomorfos d/t, futuro, necesitativo, plural + posesivo + caso). El resultado es una fertilidad de 1,4443 tokens por palabra sobre la validacion turca de `allenai/c4` (112.180 palabras) y 5,746 bytes por token, con ida y vuelta exacta del 100 % verificada.

Es relevante ahora porque los tokenizadores subword son un cuello de botella infravalorado en lenguas aglutinantes: una reduccion de fertilidad de ~1,73 (TURNA 32k) a 1,44 se traduce en menos tokens procesados por documento, menor coste de inferencia y menor degradacion de la ventana de contexto efectiva. El proyecto va acompanado de variantes SuperBPE (1,3775 de fertilidad) y de scripts de entrenamiento y evaluacion abiertos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Byte-level BPE con `byte_fallback=true` y `normalizer: null` |
| Parametros totales | No aplica (tokenizador, no modelo neuronal) |
| Parametros activos | No aplica |
| Longitud de contexto | No aplica (la ventana de contexto la fija el modelo que use el tokenizador); el sufijo del nombre, 128k, referencia el tamano de vocabulario, no la ventana |
| Tipos de cuantizacion | No aplica |
| Idiomas soportados | Turco (`tr`) |
| Licencia | Apache-2.0 |
| Formato de pesos | `tokenizer.json` (formato de la libreria `tokenizers`), mas `tokenizer_config.json`; consumible con `PreTrainedTokenizerFast` |

Detalles adicionales: vocabulario de 128.068 entradas (128.000 base de v1 + 68 merges morfologicos); sobre el vocabulario de v1 no se modifico ningun merge existente, los nuevos se anaden al final para mantener la compatibilidad con embeddings ya entrenados.

## Arquitectura y entrenamiento

El tokenizador se entrena con Byte Pair Encoding a nivel de byte sobre datos abiertos: turco de `allenai/c4` y la Wikipedia turca con fecha de volcado 20231101. La configuracion es deliberadamente minimalista: `byte_fallback=true` garantiza cobertura de cualquier secuencia UTF-8 y `normalizer: null` evita la normalizacion Unicode, lo que permite una ida y vuelta exacta del 100 %, verificada sobre 200 documentos aleatorios de validacion mas casos limite (emoji, codigo, numeros, NFD y bytes crudos).

La innovacion de la v2 no procede de un reentrenamiento, sino de la extension del vocabulario con 68 merges seleccionados por criterio linguistico y ordenados por armonia vocalica: cadenas de sufijos flexionados como `larımızdan`, `lerimizden`, `larınızdan`, patrones de evidencial mas persona, progresivo, pasado con alomorfos d/t, futuro, necesitativo y combinaciones plural + posesivo + caso. Todos los merges nuevos se apendizan sin alterar los existentes, de modo que un modelo entrenado con el vocabulario de v1 puede adoptar la v2 conservando los embeddings previos. La construccion se documenta en el script `build_v2.py` y la evaluacion en `benchmark_tr2.py` y `train_mix.py`.

El compromiso conocido es la penalizacion en entrada ya descompuesta en NFD: un 49,2 % de perdida de eficiencia frente a un 71 % en Bilge y un 39 % en BERTurk. Es una perdida de eficiencia, no de fidelidad: la codificacion sigue siendo reversible.

## Capacidades

- Tokenizacion y detokenizacion byte-level reversible al 100 % para turco.
- Cobertura total de bytes mediante `byte_fallback`: no hay tokens desconocidos para emoji, codigo, simbolos matematicos ni bytes arbitrarios.
- Segmentacion morfologicamente alineada de sufijos turcos, con reduccion especifica del numero de tokens en palabras largas y aglutinadas.
- Evaluacion reproducible de eficiencia: fertilidad (1,4443 tokens/palabra sobre `allenai/c4` turco) y bytes por token (5,746).
- Integracion directa con la libreria `tokenizers` (`Tokenizer.from_file`) y con `transformers` mediante `PreTrainedTokenizerFast`.
- No dispone de capacidades de generacion, razonamiento, codigo, tool calling, agentes, vision ni audio: es exclusivamente un tokenizador.
- No es compatible con multiples idiomas: la evaluacion y el entrenamiento se han realizado solo sobre turco.

## Casos de uso

- Entrenamiento de modelos de lenguaje en turco: usar HIP-turkish-128k como vocabulario base reduce el numero de tokens que el modelo debe procesar por documento frente a tokenizadores multilingues como o200k (fertilidad 2,3610 frente a 1,4443), lo que mejora el aprovechamiento de la ventana de contexto y la eficiencia de entrenamiento.
- Reduccion de coste de inferencia en produccion: al codificar cada documento en menos tokens, decrece el coste por peticion en proveedores de GPU con precio por token, sin tocar el modelo.
- Normalizacion y canonizacion de corpus turcos: la reversibilidad exacta permite tokenizar y detokenizar documentos para pipelines de indexacion, deduplicacion o preprocesado sin perdida de informacion.
- Investigacion en morfologia computacional: el vocabulario de 128.068 entradas con merges agrupados por armonia vocalica sirve para estudiar segmentacion morfologica y comparar estrategias BPE frente a SuperBPE.
- Analisis comparativo de tokenizadores: el repositorio incluye scripts de benchmark y resultados en JSON, utiles para reproducir la tabla de fertilidad y bytes/token sobre un corpus de validacion propio.
- Ajuste fino de modelos existentes con vocabulario ampliado: los merges de la v2 se apendizan sin modificar los existentes, por lo que se puede inicializar con los embeddings de v1 y reservar vectores nuevos solo para los 68 tokens anadidos.
- Tratamiento de texto ruidoso y codigo incrustado: gracias a `byte_fallback` y `normalizer: null`, el tokenizador procesa emoji, codigo, numeros y bytes crudos sin errores de vocabulario.

## Benchmarks y rendimiento

| Tokenizador | Fertilidad ↓ (`c4-tr` val) | Bytes/token ↑ | Palabra famosa (tokens) ↓ |
|---|---:|---:|---:|
| HIP-turkish-128k (v2) | 1,4443 | 5,746 | 6 |
| HIP-turkish-128k (v1) | 1,4445 | 5,745 | 8 |
| BERTurk 128k | 1,5058 | 5,511 | 8 |
| NC-128k | 1,5226 | 5,450 | 9 |
| Bilge-9B 144k | 1,6347 | 5,077 | 10 |
| TURNA 32k | 1,7268 | 4,806 | 10 |
| o200k (GPT-4o) | 2,3610 | 3,515 | 18 |

Metodologia: 4.000 lineas de la division de validacion turca de `allenai/c4`, 112.180 palabras; fertilidad definida como tokens/palabra (menor es mejor); bytes/token contados en UTF-8 antes de la tokenizacion (mayor es mejor). La palabra de prueba es `Çekoslovakyalılaştıramadıklarımızdanmışsınız`, que en v2 se descompone como `Çekoslovak · yal · ılaştır · amadık · larımızdan · mışsınız`. No se han publicado resultados de benchmarks de modelos de lenguaje (MMLU, HumanEval, GSM8K y similares) en la informacion disponible, porque el artefacto no es un modelo con pesos.

## Requisitos de hardware

- VRAM para inferencia: no procede; un tokenizador BPE de 128.068 entradas con `tokenizer.json` ocupa del orden de megabytes y se ejecuta en CPU, no en GPU.
- GPU recomendadas: ninguna; la ejecucion es en CPU y la velocidad de codificacion, del orden de miles de palabras por segundo por nucleo, es la esperada de implementaciones Rust de la libreria `tokenizers` (dato exacto de latencia no disponible).
- Cabe en cualquier entorno, incluidos portatiles sin GPU, contenedores pequenos y entornos serverless.
- Opciones de despliegue: `tokenizers` (Rust/Python), `transformers` con `PreTrainedTokenizerFast`, y conversiones a formatos compatibles con servidores de inferencia (vLLM, TGI, llama.cpp, Ollama) cuando se use dentro de un modelo que los soporte; no hay conversiones publicadas mas alla de `tokenizer.json`.
- La memoria necesaria la determina el modelo que consuma el tokenizador, con especial atencion a los embeddings: un vocabulario de 128.068 entradas implica matrices de embedding y de proyeccion de salida de 128.068 filas.

## Comparativa con modelos similares

| Tokenizador | Vocabulario | Fertilidad (`c4-tr`) | Bytes/token | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| HIP-turkish-128k (v2) | 128.068 | 1,4443 | 5,746 | Apache-2.0 | Hugging Face |
| HIP-turkish-superbpe-128k | 128.000 | 1,3775 | no disponible | Apache-2.0 | Hugging Face |
| HIP-turkish-superbpe-64k | 64.000 | 1,5494 | no disponible | Apache-2.0 | Hugging Face |
| BERTurk 128k | ~128.000 | 1,5058 | 5,511 | no disponible en la informacion | Hugging Face |
| Bilge-9B 144k | ~144.000 | 1,6347 | 5,077 | no disponible en la informacion | Hugging Face |
| o200k (GPT-4o) | no disponible | 2,3610 | 3,515 | propietaria | uso cerrado |

HIP-turkish-128k se situa entre las variantes SuperBPE propias (mejor fertilidad pero vocabulario distinto) y BERTurk 128k (1,5058), con mejor rendimiento que NC-128k y que los tokenizadores integrados en modelos como Bilge-9B y TURNA 32k. Frente a o200k, la ventaja es de 0,92 tokens por palabra, lo que en un documento de 112.180 palabras supone del orden de 100.000 tokens menos.

## Limitaciones y advertencias

- Solo cubre turco: no hay evaluacion de fertilidad ni garantias de comportamiento optimo en otros idiomas, incluidos textos code-switched.
- No es un modelo: no genera texto, no razona y no puede sustituir a un LM; utilizarlo como si fuera un modelo en produccion seria un error de categoria.
- El compromiso en NFD es real: si el corpus de entrada ya llega descompuesto en Unicode (por ejemplo, desde determinadas tuberias de normalizacion), la eficiencia cae un 49,2 %, aunque la codificacion sigue siendo reversible.
- El beneficio de fertilidad no se convierte automaticamente en calidad: un vocabulario mas adecuado reduce tokens por documento, pero la calidad final depende del modelo que lo use y de su entrenamiento.
- Al ser un extension del vocabulario de v1, los tokens nuevos (68) no tienen embeddings preentrenados en modelos existentes; usarlo dentro de un modelo requiere inicializar o ajustar esas filas.
- La licencia Apache-2.0 exige conservar el fichero `NOTICE` y la atribucion al redistribuir.
- El repositorio indica que los datos de entrenamiento derivan de fuentes abiertas (`allenai/c4` turco y Wikipedia turca de 20231101); no se han publicado analisis de sesgo ni de calidad linguistica de los textos.
- Popularidad y adopcion practica muy bajas en la fecha de publicacion (0 descargas y 1 like), sin bateria de pruebas independiente mas alla de las reportadas por el autor.
- Al margen del aviso de NFD, no se han publicado resultados de benchmarks en la informacion disponible para verificar su comportamiento en modelos entrenados reales.

## Enlaces

- Hugging Face: https://huggingface.co/PiotrSty/HIP-turkish-128k
- Variante SuperBPE 128k: https://huggingface.co/PiotrSty/HIP-turkish-superbpe-128k
- Variante SuperBPE 64k: https://huggingface.co/PiotrSty/HIP-turkish-superbpe-64k
- DOI: https://doi.org/10.57967/hf/12896
- Fabryka AI (proyecto Slayer y benchmarks de tokenizadores): https://fabryka.ai/
- Corpus de evaluacion y entrenamiento: `allenai/c4` (turco) y Wikipedia turca 20231101
