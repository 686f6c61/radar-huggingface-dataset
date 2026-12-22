# veripazari/tokenizers

## Resumen

`veripazari/tokenizers` no es un modelo de lenguaje, sino un repositorio de tokenizadores BPE entrenados específicamente para turco. El autor original es azadyasar y VeriPazarı lo archiva y documenta en turco para la comunidad. Incluye tokenizadores entrenados sobre dos corpus: la parte turca de OSCAR (aproximadamente 30 GB de texto bruto) y una colección de más de 4000 libros (aproximadamente 5 GB).

El repositorio se organiza en dos variantes (`cased` y `lowercased`) y dos frameworks: SentencePiece (prefijo `sp_`) y YouTokenToMe (prefijo `yttm`). Los modelos SentencePiece se entrenaron sobre un subconjunto muestreado de frases, mientras que los modelos YTTM se entrenaron sobre el corpus completo (187 millones de frases) sin muestreo. El tamaño del repositorio en Hugging Face es de 0.0 GB, lo que sugiere que los artefactos pueden no estar efectivamente alojados o son de tamaño despreciable.

Es relevante porque los tokenizadores específicos para turco son un componente crítico en pipelines de PLN turco (traducción automática, modelos de lenguaje, análisis morfológico), dado que el turco es una lengua aglutinante con alta productividad morfológica que los tokenizadores genéricos multilingües suelen segmentar de forma ineficiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizador BPE (SentencePiece y YouTokenToMe) |
| Parametros totales | No aplica (no es un modelo neuronal) |
| Parametros activos | No aplica |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No aplica |
| Idiomas soportados | Turco (tr) |
| Licencia | Apache 2.0 |
| Formato de pesos | Ficheros `.model` de SentencePiece y YTTM; ficheros de vocabulario (`*_vocab`) en texto plano |

## Arquitectura y entrenamiento

Se trata de tokenizadores BPE (Byte Pair Encoding) sin componente neuronal. El repositorio ofrece dos implementaciones:

- **SentencePiece** (`sp_bpe_(lower)<vocab_size>_<sentence_size>`): entrenados sobre un número limitado de frases (`sentence_size`, por ejemplo 50M) del corpus. Incluye un fichero adicional `*_vocab` con todos los tokens en texto plano. El ejemplo de la model card usa `sp_bpe_lower40k_50M.model`, es decir, vocabulario de 40 000 tokens, entrenado sobre 50 millones de frases, en variante lowercased.
- **YouTokenToMe** (`yttm_*`): entrenados sobre el corpus completo (187 millones de frases) sin muestreo. El ejemplo usa `yttm_lower50K.model` (vocabulario de 50 000 tokens, lowercased).

Los corpus de entrenamiento son la parte turca de OSCAR (aproximadamente 30 GB de texto bruto) y más de 4000 libros (aproximadamente 5 GB). No se indica en la información disponible si hubo normalización Unicode adicional, filtrado de calidad ni deduplicación. La model card referencia dos artículos: el paper original de BPE para traducción automática (Sennrich et al., 2015) y BPE-Dropout (Provilkov et al., 2019), lo que sugiere que la implementación puede emplear subword regularization, aunque no se detalla.

## Capacidades

- Segmentación de texto turco en subpalabras (BPE) y conversión a identificadores enteros.
- Soporte de dos modos de caja: `cased` (sensible a mayúsculas) y `lowercased` (texto normalizado a minúsculas antes de la tokenización).
- Compatibilidad con dos frameworks ampliamente usados en PLN: SentencePiece y YouTokenToMe.
- Exportación de vocabulario en texto plano para inspección y depuración.
- No es un modelo generativo: no produce texto, no razona, no soporta tool calling ni agentes.
- Capacidad multilingüe: limitada al turco; no se declaran otros idiomas.

## Casos de uso

- **Preprocesado para modelos de lenguaje en turco**: usar el tokenizador SentencePiece o YTTM como capa de tokenización en un pipeline de entrenamiento o inferencia de un LLM entrenado desde cero para turco, aprovechando que el vocabulario está adaptado a la morfología aglutinante del idioma.
- **Traducción automática turco-castellano o turco-inglés**: emplear el tokenizador en el lado fuente de un sistema NMT para reducir la fragmentación de palabras derivadas y compuestas, mejorando la eficiencia de la secuencia y la calidad de la traducción.
- **Análisis morfológico y etiquetado**: usar la segmentación en subpalabras como entrada para modelos de POS tagging, NER o análisis morfológico, donde los sufijos turcos aportan información gramatical crítica.
- **Búsqueda y recuperación de información en turco**: indexar documentos turcos con el vocabulario BPE para construir índices invertidos o representaciones dispersas más compactas que con tokenización por palabras.
- **Clasificación de texto turco**: alimentar clasificadores de reseñas, noticias o redes sociales con secuencias tokenizadas de longitud controlada, aprovechando la reducción de vocabulario fuera de dominio.
- **Evaluación comparativa de tokenizadores**: usar los distintos tamaños de vocabulario (40K, 50K, etc.) y variantes cased/lowercased para medir el impacto de la tokenización en métricas downstream (perplejidad, BLEU, exactitud).
- **Investigación en subword regularization**: aplicar BPE-Dropout sobre estos tokenizadores para estudiar robustez y generalización en tareas turcas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; un tokenizador BPE es una estructura de datos en CPU y no requiere GPU.
- GPU recomendadas: no aplica.
- Cabe en cualquier CPU consumer; el consumo de memoria es del orden de megabytes según el tamaño del vocabulario.
- Opciones de despliegue: bibliotecas `sentencepiece` y `youtokentome` en Python; integración con `transformers` mediante wrappers personalizados o con `tokenizers` de Hugging Face si se convierten los ficheros.
- Latencia y throughput: no disponibles en la información proporcionada; en la práctica, la tokenización BPE en CPU alcanza cientos de miles de tokens por segundo por núcleo, pero no se aporta medición concreta.

## Comparativa con modelos similares

| Tokenizador | Idiomas | Frameworks | Vocabulario | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| veripazari/tokenizers | Turco | SentencePiece, YTTM | 40K–50K (según fichero) | Apache 2.0 | Hugging Face |
| Tokenizador multilingüe de mBERT / XLM-R | 100+ idiomas | SentencePiece | 119K–250K | MIT / Apache 2.0 | Hugging Face |
| Tokenizador turco de modelos como BERTurk | Turco | WordPiece / SentencePiece | 32K típico | MIT / Apache 2.0 | Hugging Face |

La ventaja de `veripazari/tokenizers` frente a tokenizadores multilingües es un vocabulario más pequeño y específico para turco, lo que reduce la fragmentación de palabras turcas y el número de tokens por frase. Frente a BERTurk, ofrece variantes cased y lowercased y dos frameworks, además de entrenamiento sobre corpus explícitos (OSCAR y libros). No se dispone de métricas comparativas publicadas.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto ni resuelve tareas de razonamiento; su uso es exclusivamente como componente de preprocesado.
- Entrenado únicamente sobre turco; su uso con otros idiomas degradará la segmentación.
- La model card no documenta filtrado de calidad, deduplicación ni normalización Unicode del corpus, por lo que pueden persistir sesgos y ruido propios de OSCAR.
- El tamaño del repositorio en Hugging Face figura como 0.0 GB, lo que puede indicar que los ficheros de modelo no están efectivamente alojados o que la metadata no refleja el contenido real; conviene verificar antes de usar en producción.
- La licencia Apache 2.0 permite uso comercial, pero el autor original es azadyasar y VeriPazarı actúa como archivo; se recomienda conservar atribución y revisar el repositorio original en GitHub.
- No se especifican hiperparámetros de entrenamiento (tamaño de vocabulario exacto por fichero, número de merges, política de caracteres especiales), lo que dificulta la reproducibilidad.
- No hay benchmarks publicados que permitan estimar el impacto de estos tokenizadores en tareas downstream.

## Enlaces

- Hugging Face: https://huggingface.co/veripazari/tokenizers
- Repositorio original en GitHub: https://github.com/azadyasar/tokenizers
- Plataforma VeriPazarı: https://veripazari.com.tr
- Corpus OSCAR: https://oscar-corpus.com/
- SentencePiece: https://github.com/google/sentencepiece
- YouTokenToMe: https://github.com/VKCOM/YouTokenToMe
- Paper BPE (Sennrich et al., 2015): https://arxiv.org/abs/1508.07909
- Paper BPE-Dropout (Provilkov et al., 2019): https://arxiv.org/abs/1910.13267
