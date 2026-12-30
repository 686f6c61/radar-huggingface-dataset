# Strive-ai/strive-ewe-xlmr-hybrid-tokenizer

## Resumen

Strive-Ewe Hybrid Tokenizer (Yawo) es un tokenizador especializado en ewe (ɛʋɛgbɛ) desarrollado por Strive AI en Lomé (Togo) para la familia de modelos Yawo. No es un modelo generativo: es un componente de tokenizacion que mantiene el formato de configuracion de XLM-RoBERTa (`XLMRobertaTokenizer`) y una cobertura compatible con frances, pero con un vocabulario Unigram de 208.278 tokens entrenado con mas de un millon de frases en ewe.

El problema que resuelve es la fragmentacion excesiva del ewe en el tokenizador original de XLM-RoBERTa Base, que parte palabras y caracteres especiales del idioma en numerosos subtokens. Segun las mediciones internas del equipo, la fertility baja de 2,202 a 1,157 y el modelo codifica alrededor de un 90 % mas de texto en ewe dentro de la misma ventana de 512 tokens.

Es relevante para quienes trabajan con lenguas africanas de bajos recursos: un tokenizador adaptado reduce el coste computacional, mejora la longitud efectiva de contexto y facilita el trabajo ling\u00fcistico con caracteres especificos del ewe (ɖ, ɛ, ƒ, ɣ, ɦ, ŋ, ɔ, ʋ) y marcas tonales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizador Unigram (SentencePiece), configurado como `XLMRobertaTokenizer`; no es un modelo neuronal |
| Parametros totales | No aplica (solo vocabulario y reglas de segmentacion; no hay pesos neuronales) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (longitud maxima declarada) |
| Tipos de cuantizacion | No aplica (no es un modelo de pesos) |
| Idiomas soportados | Ewe (`ee`), frances (`fr`) |
| Licencia | MIT (campo de metadatos); la model card indica que la licencia de publicacion del tokenizador no esta finalizada y remite a Strive AI para uso comercial |
| Formato de pesos | No aplica; se distribuye como `tokenizer.json` (13,3 MB) y `tokenizer_config.json` |

Datos adicionales: tamano de vocabulario 208.278 tokens, de los cuales 180.363 no estan en XLM-RoBERTa Base y 27.915 son compartidos con el. Tokens especiales: `s`, `pad`, `s`, `unk`, `mask` (se citan en la model card como las etiquetas estandar de XLM-RoBERTa). Modelo base de referencia: `FacebookAI/xlm-roberta-base`. Version v1.0 (marzo de 2026). Tamano del repositorio informado: 0,0 GB (redondeo de descarga).

## Arquitectura y entrenamiento

Es un tokenizador de tipo Unigram, entrenado con `train_new_from_iterator` de la libreria `tokenizers` y exportado con configuracion compatible con `XLMRobertaTokenizer`. La normalizacion es una secuencia basada en NFKC con prefijo de espacio (`add_prefix_space: true`). El vocabulario se amplia respecto a XLM-RoBERTa Base: de los 208.278 tokens, 180.363 son nuevos y 27.915 proceden del vocabulario original, lo que permite conservar cierta compatibilidad con ingles/frances y con la configuracion del modelo base.

Los datos de entrenamiento son mas de un millon de frases en ewe procedentes de NLLB-200, de la Biblia y de un conjunto de instrucciones propio de Strive. El equipo reporta que los caracteres especificos del ewe y las marcas tonales estan presentes en el vocabulario final. No se describe uso de RLHF ni de DPO, algo que no aplica a un tokenizador. La unica metrica tecnica reportada es la fertility score sobre ewe: 2,202 para XLM-RoBERTa Base frente a 1,157 para Strive-Ewe Hybrid (47,45 % de mejora). En el ejemplo publicado, la frase "Akpe ene kple alafa atɔ̃ nye alafa eve blata-atɔ̃." se codifica en 12 tokens frente a 23 de XLM-RoBERTa Base.

## Capacidades

- Segmentacion de texto en ewe con menor fragmentacion de palabras (fertility 1,157 frente a 2,202).
- Cobertura de los caracteres propios del ewe: ɖ, ɛ, ƒ, ɣ, ɦ, ŋ, ɔ, ʋ, ademas de marcas tonales.
- Compatibilidad con texto mixto ewe-frances en un mismo vocabulario.
- Compatibilidad de formato con `XLMRobertaTokenizer`, lo que permite sustituir el tokenizador en pipelines basados en XLM-RoBERTa.
- Carga directa con `transformers.AutoTokenizer` y con `tokenizers.Tokenizer.from_file`, usando `tokenizer.json`.
- Soporte de los tokens especiales estandar de XLM-RoBERTa: `s`, `pad`, `s`, `unk`, `mask`.
- No ofrece generacion de texto, razonamiento, codigo, vision, tool calling ni capacidad de agentes: es exclusivamente un tokenizador.

## Casos de uso

- Preprocesado de corpus en ewe para investigacion en lenguas africanas de bajos recursos: el tokenizador reduce el numero de subtokens por frase y facilita el analisis de frecuencias y la longitud real de las secuencias.
- Entrenamiento y ajuste de modelos de la familia Yawo: es el tokenizador previsto por Strive para sus propios modelos, de modo que el vocabulario coincide con el del pipeline de entrenamiento.
- Traduccion automatica ewe-frances: al compartir vocabulario compatible con frances y codificar ewe de forma compacta, se emplea en pipelines encoder-decoder bilingues que parten de arquitecturas XLM-R.
- Clasificacion de textos en ewe (por ejemplo, analisis de sentimiento o deteccion de temas): la reduccion de tokens por frase permite procesar lotes mayores dentro de la ventana de 512 tokens.
- Desarrollo de herramientas linguisticas: tokenizacion de frases de ejemplo para diccionarios, anotacion morfologica y construccion de conjuntos de datos anotados en ewe.
- Sistemas de busqueda o indizacion en ewe: al codificar las frases en menos tokens y sin partir caracteres especiales, se obtienen representaciones mas limpias para indexacion y coincidencia de terminos.
- Prototipado rapido de demos de NLP en ewe con la libreria `transformers`: basta cargar el tokenizador para integrarlo en notebooks o en servicios de inferencia basados en XLM-RoBERTa.

## Benchmarks y rendimiento

Unica metrica publicada por el autor, de medicion interna sobre ewe:

| Modelo | Fertility score en ewe (menor es mejor) |
|---|---|
| XLM-RoBERTa Base | 2,202 |
| Strive-Ewe Hybrid | 1,157 |

Mejora reportada: 47,45 % en fertility y aproximadamente un 90 % mas de texto en ewe dentro de la misma ventana de 512 tokens. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, lo cual es coherente con que se trate de un tokenizador y no de un modelo generativo.

## Requisitos de hardware

- VRAM para inferencia: practicamente nula. El unico artefacto es `tokenizer.json` de 13,3 MB, que se carga en memoria RAM y se ejecuta en CPU.
- GPU recomendadas: no se requiere GPU. Cualquier CPU es suficiente; en entornos de entrenamiento puede ejecutarse en CPU mientras la GPU se reserva para el modelo neuronal.
- Cabe en cualquier portatil, incluidos equipos de gama baja y placas como Raspberry Pi, dado el reducido tamano del fichero.
- Opciones de despliegue: `transformers` (`AutoTokenizer`), libreria `tokenizers` (`Tokenizer.from_file`), y entornos que acepten tokenizadores SentencePiece/Unigram. No se distribuye un fichero GGUF ni pesos, por lo que no aplica vLLM, llama.cpp, Ollama o TGI a nivel de tokenizador.
- Latencia y throughput: no se han publicado mediciones en la informacion disponible. El cuello de botella real sera el modelo que consuma el tokenizador, no el tokenizador en si.

## Comparativa con modelos similares

| Tokenizador | Vocabulario | Idiomas | Fertility en ewe | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Strive-Ewe Hybrid | 208.278 tokens (Unigram) | Ewe, frances | 1,157 (medicion interna de Strive) | MIT en metadatos; model card remite a Strive AI para uso comercial | Hugging Face: `Strive-ai/strive-ewe-xlmr-hybrid-tokenizer` |
| XLM-RoBERTa Base | 250.002 tokens (SentencePiece Unigram) | 100 idiomas, sin especializacion en ewe | 2,202 (medicion interna de Strive) | MIT | Hugging Face: `FacebookAI/xlm-roberta-base` |
| Tokenizador de NLLB-200 | No disponible en la informacion proporcionada | 200 idiomas | No disponible | No disponible | No disponible |

Los datos de otros tokenizadores especializados en ewe no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- La fertility score es una medicion interna de Strive y depende del corpus de evaluacion; la propia model card recomienda reevaluar con datos propios antes de extrapolar resultados.
- No esta evaluado para otras lenguas kwa (fon, twi, ga), para dialectos del ewe con ortografia no estandar ni para documentos que superen la ventana de 512 tokens.
- No es un modelo de lenguaje: no genera texto ni razona; cualquier expectativa de capacidades generativas aplica al modelo que lo use, no al tokenizador.
- Riesgo de licencia: los metadatos declaran MIT, pero la model card indica que la licencia de publicacion no esta finalizada y que los datos de entrenamiento incluyen NLLB-200 (CC-BY-NC-4.0). Esto puede condicionar el uso comercial; conviene contactar con Strive AI antes de integrarlo en produccion.
- Licencia heredada del modelo base: `FacebookAI/xlm-roberta-base` figura con licencia MIT, pero el formato y la compatibilidad no implican respaldo de Meta.
- Sesgos: al derivar el vocabulario de una mezcla de NLLB-200, la Biblia y un conjunto de instrucciones propio, la distribucion de dominios puede sobrerrepresentar texto religioso y traducciones; no hay analisis publicado de sesgos de genero o de cobertura dialectal.
- Sin madurez de uso: el repositorio tiene 0 descargas y 1 like en el momento de la consulta, y la version es v1.0 de marzo de 2026; no hay evidencia publica de validacion independiente.
- Compatibilidad parcial: comparte solo 27.915 de 208.278 tokens con XLM-RoBERTa Base, por lo que sustituir el tokenizador en un modelo XLM-R preentrenado sin reentrenamiento no es directo.

## Enlaces

- Hugging Face: https://huggingface.co/Strive-ai/strive-ewe-xlmr-hybrid-tokenizer
- Modelo base de referencia: https://huggingface.co/FacebookAI/xlm-roberta-base
- Libreria `tokenizers`: https://github.com/huggingface/tokenizers
- Paper de XLM-RoBERTa (Unsupervised Cross-lingual Representation Learning at Scale): https://arxiv.org/abs/1911.02116
- Paper de NLLB-200 (No Language Left Behind): https://arxiv.org/abs/2207.04672
- Citation BibTeX de la model card: `strive_ewe_tokenizer_2026`, autoria de Joël Elisée Adzonya y Strive AI Team, ano 2026.
