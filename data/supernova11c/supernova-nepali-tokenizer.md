# Supernova11c/Supernova-Nepali-Tokenizer

## Resumen

Supernova-Nepali-Tokenizer es un tokenizador Byte-Level BPE especializado en nepalí y escritura devanagari, desarrollado por Supernova11c dentro del proyecto Supernova. No es un modelo de lenguaje completo, sino el componente de tokenización que permite a un LLM procesar texto nepalí de forma eficiente. Su relevancia radica en que los tokenizadores genéricos, como el de GPT-2, fragmentan gravemente el devanagari: el autor reporta 8,21 tokens por palabra frente a los 3,79 de este tokenizador, lo que supone una mejora de compresión de 2,2x y, en la práctica, más contenido útil dentro de la misma ventana de contexto.

El tokenizador emplea un pre-tokenizador con una expresión regular específica para devanagari que mantiene unidos los grupos consonánticos y las matras como unidades atómicas, junto con normalización NFC y un fallback a nivel de byte que garantiza cero tokens desconocidos. El vocabulario está saturado en 2.637 tokens de alta frecuencia, lo que reduce el coste de la matriz de embeddings en cualquier modelo que lo adopte.

La model card indica que existe una versión posterior, Supernova-Nepali-Tokenizer-V3, por lo que este repositorio debe considerarse una iteración previa. La licencia es MIT y los idiomas declarados son nepalí e inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Byte-Level BPE (tokenizador, `model_type: gpt2`) |
| Parametros totales | no disponible (no es un modelo de parametros; tokenizador) |
| Parametros activos | no aplica |
| Longitud de contexto | no disponible (depende del modelo que lo use; `model_max_length` no publicado) |
| Tipos de cuantizacion | no aplica (tokenizador) |
| Idiomas soportados | nepalí (ne), inglés (en) |
| Licencia | MIT |
| Formato de pesos | ficheros de tokenizador de Hugging Face (`tokenizer.json`, `vocab.json`, `merges.txt`; no confirmado en la informacion disponible) |

Datos adicionales del tokenizador: tamano de vocabulario 2.637, normalizador NFC, pre-tokenizador ByteLevel mas regex de cohesion para devanagari, y tokens especiales `[PAD]`, `[UNK]`, `[BOS]`, `[EOS]`.

## Arquitectura y entrenamiento

Se trata de un tokenizador Byte-Level BPE, no de un transformer. La innovacion principal es el pre-tokenizador: una expresion regular disenada para el devanagari que agrupa consonantes con sus matras y clusters consonanticos antes de aplicar las fusiones BPE, evitando que estos se partan en fragmentos sin significado linguistico. La normalizacion NFC unifica representaciones Unicode equivalentes del nepalí, lo que estabiliza el conteo de tokens entre fuentes de texto distintas.

El fallback a nivel de byte garantiza que cualquier caracter Unicode, incluidos emojis, simbolos y conjunciones raras, sea representable sin producir tokens desconocidos. El vocabulario se limita deliberadamente a unos 2.637 tokens de alta frecuencia para maximizar la eficiencia de embeddings. La model card no detalla el corpus de entrenamiento del tokenizador ni el numero de tokens usados para construir las fusiones; las cifras de evaluacion se obtuvieron sobre el dataset `Supernova-teraillm`, cuyo contenido y tamano no se especifican.

## Capacidades

- Tokenizacion de texto nepalí en escritura devanagari con cohesion linguistica de clusters y matras.
- Tokenizacion de texto en ingles y de contenido mixto nepalí-ingles.
- Cobertura total de Unicode sin tokens desconocidos gracias al fallback de byte.
- Manejo de emojis, simbolos, puntuacion, numeros, espacios multiples y saltos de linea.
- Compresion de aproximadamente 3,79 tokens por palabra en nepalí, frente a 8,21 del tokenizador de GPT-2.
- Compatibilidad con la libreria `transformers` mediante `AutoTokenizer`.
- No incluye generacion de texto, razonamiento, codigo, vision, tool calling ni capacidades de agente: es exclusivamente un componente de tokenizacion.

## Casos de uso

- Entrenamiento de LLMs en nepalí: sustituir el tokenizador por defecto de un modelo base por este reduce el numero de tokens por documento, lo que permite entrenar con secuencias mas largas o con menor coste computacional por muestra.
- Ajuste fino de modelos existentes: alinear el vocabulario al nepalí antes de un fine-tuning mejora la utilizacion efectiva de la ventana de contexto y reduce el desperdicio en tokens fragmentados.
- Ampliacion de vocabulario en modelos multilingues: los 2.637 tokens de alta frecuencia constituyen un conjunto compacto y de bajo coste para anadir un vocabulario nepalí a un modelo ya entrenado.
- Preprocesado de corpus nepalíes: pipelines de limpieza, deduplicacion y analisis de frecuencia que se benefician de una tokenizacion estable y determinista.
- Busqueda y recuperacion (RAG) sobre documentos en nepalí: un conteo de tokens mas bajo y consistente mejora el troceado de documentos y el ajuste de los limites de contexto en el indexado.
- Sistemas de bajo recursos: la model card declara procesamiento en CPU sin GPU y con huella de memoria minima, adecuado para entornos embebidos o servidores sin acelerador.
- Evaluacion comparativa de tokenizadores: referencia para medir la eficiencia de compresion en devanagari frente a tokenizadores genericos.

## Benchmarks y rendimiento

Los unicos datos publicados en la model card son de eficiencia de tokenizacion sobre el dataset `Supernova-teraillm`:

| Tokenizador | Tokens por palabra | Eficiencia relativa |
|---|---|---|
| Supernova-Nepali (Ultra) | 3,79 | 2,20x mejor |
| GPT-2 (estandar) | 8,21 | Baseline |

La model card tambien declara cifras de rendimiento en CPU para el pipeline de procesamiento de texto (1.237.070.359+ caracteres por segundo, en Google Colab Free Tier), pero no se aporta metodologia detallada ni se distingue claramente entre deteccion de idioma y tokenizacion, por lo que deben tomarse con cautela. No se han publicado resultados de benchmarks de modelos de lenguaje (MMLU, HumanEval, GSM8K) en la informacion disponible, ya que no es un modelo generativo.

## Requisitos de hardware

- VRAM: no aplica; el tokenizador no requiere GPU.
- GPU recomendadas: ninguna; la model card indica ejecucion en CPU estandar.
- GPU de consumo: irrelevante para este componente; el modelo que lo utilice determinara los requisitos.
- Despliegue: `transformers` (`AutoTokenizer`), con integracion en pipelines de tokenizacion de vLLM, TGI o llama.cpp siempre que el modelo asociado se entrene con este vocabulario.
- Latencia y throughput: la model card declara procesamiento en CPU sin aceleracion, con huella de memoria muy baja; no se publican cifras de latencia por peticion.
- Nota practica: al cargar el tokenizador conviene usar `clean_up_tokenization_spaces=False` para evitar advertencias y corrupcion en la decodificacion BPE, tal como indica la model card.

## Comparativa con modelos similares

| Tokenizador | Tipo | Vocabulario | Idiomas | Licencia | Tokens por palabra (nepalí) |
|---|---|---|---|---|---|
| Supernova-Nepali-Tokenizer | Byte-Level BPE con regex devanagari | 2.637 | ne, en | MIT | 3,79 |
| GPT-2 (estandar) | Byte-Level BPE | 50.257 | en (principalmente) | MIT | 8,21 |
| Supernova-Nepali-Tokenizer-V3 | Byte-Level BPE (version posterior) | no disponible | ne, en | no disponible | no disponible |
| Tokenizadores multilingues genericos (p. ej. mBERT, XLM-R) | SentencePiece / BPE | 100k+ | multilingue | variable | no disponible |

La comparativa se limita a la eficiencia de compresion en nepalí, unico eje con datos publicados. No se dispone de comparaciones con tokenizadores especializados en devanagari de otros proyectos en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto ni responde a instrucciones; solo tokeniza.
- Existe una version posterior (V3) que el autor referencia como `new_version`; conviene evaluar esa iteracion antes de adoptar esta.
- El vocabulario de 2.637 tokens es muy reducido: si se usa con un modelo preentrenado con otro vocabulario, sera necesario reentrenar embeddings o ampliar el vocabulario, lo que invalida el uso directo.
- La evaluacion de eficiencia se realizo sobre un unico dataset (`Supernova-teraillm`) cuyo contenido no se detalla; los 3,79 tokens por palabra pueden no generalizar a otros dominios (tecnico, juridico, informal).
- El soporte de ingles esta declarado, pero no se publican metricas de compresion para ese idioma.
- Las cifras de rendimiento en CPU de la model card no incluyen una metodologia reproducible y deben tratarse como orientativas.
- Riesgo de sesgo y alucinacion: no aplica al tokenizador en si, pero cualquier modelo entrenado con el heredara los sesgos del corpus utilizado.
- Licencia MIT: permite uso comercial y modificacion con atribucion; no se identifican restricciones adicionales en la informacion disponible.
- La fecha de creacion del repositorio (2026-08-15) y la de actualizacion (2026-10-18) figuran en los metadatos; verificar la vigencia del repositorio antes de integrarlo en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Supernova11c/Supernova-Nepali-Tokenizer
- Version posterior referenciada: https://huggingface.co/Supernova11c/Supernova-Nepali-Tokenizer-V3
- Dataset de evaluacion referenciado en la model card: `Supernova-teraillm` (no se proporciona URL)
- Repositorio o paper del proyecto Supernova: no disponible en la informacion proporcionada
