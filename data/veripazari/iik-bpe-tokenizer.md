# veripazari/iik-bpe-tokenizer

## Resumen

El İİK Hukuk BPE Tokenizer es un tokenizador byte-level BPE entrenado desde cero sobre textos de derecho concursal y de ejecución turco (İcra ve İflâs Kanunu, İİK). Lo desarrolla originalmente Mustafa2735 en el contexto de un trabajo académico y lo archiva la plataforma VeriPazarı bajo la cuenta veripazari en Hugging Face, preservando la documentación y metadatos originales. No es un modelo de lenguaje: es un artefacto de tokenización que debe acompañar a un modelo entrenado específicamente para ese vocabulario.

Su relevancia es acotada pero concreta: el dominio jurídico turco contiene terminología muy específica (menfi tespit, müruruzaman, haciz, taşınmaz) que los tokenizadores generalistas fragmentan en muchos subtokens. Este tokenizador, con un vocabulario de 8.000 entradas entrenado sobre unos 41 MB de corpus legal, compacta esos términos en pocos tokens, lo que reduce la longitud efectiva de las secuencias y abarata el entrenamiento e inferencia de modelos legales en turco.

Al ser byte-level, no produce tokens de desconocido para ningún carácter, incluidos los caracteres turcos ş, ğ, ı, ö, ü, ç. Está pensado como componente de un pipeline mayor, no como solución autónoma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizador byte-level BPE (estilo GPT-2/RoBERTa) |
| Parametros totales | no disponible (no es un modelo neuronal) |
| Parametros activos | no aplica |
| Longitud de contexto | no disponible (depende del modelo que lo use) |
| Tipos de cuantizacion | no aplica |
| Idiomas soportados | Turco (dominio jurídico: derecho de ejecución y concurso) |
| Licencia | MIT |
| Formato de pesos | tokenizer.json / ficheros de la librería `tokenizers` (no safetensors ni GGUF) |
| Tamano de vocabulario | 8.000 tokens |
| Normalizacion | NFC (para İ/ı turcas) |
| Tokens especiales | `<unk>`, `<pad>`, `<bos>`, `<eos>` |
| Corpus de entrenamiento | ~41 MB de textos de derecho concursal y de ejecución turco |

## Arquitectura y entrenamiento

Se trata de un tokenizador byte-level BPE, el mismo esquema que emplean GPT-2 y RoBERTa: en lugar de operar sobre caracteres Unicode, opera sobre la representación en bytes, de modo que cualquier secuencia de bytes es representable y no existe el token de desconocido. El vocabulario se fija en 8.000 entradas y se aplica normalización NFC para tratar correctamente las variantes turcas de la i con punto y sin punto.

El entrenamiento se realizó con la librería `tokenizers` de Hugging Face sobre un corpus de aproximadamente 41 MB de literatura jurídica de ejecución y concurso. El autor indica que el corpus fuente no se publica por derechos de autor y que solo se distribuye el artefacto entrenado (reglas de fusión y vocabulario). El proceso se basa en el script `train_hf_tokenizer.py` del repositorio malibayram/single_letter_transformers. No se documenta uso de RLHF, DPO ni ninguna etapa de ajuste, algo que no aplica a un tokenizador.

## Capacidades

- Segmentación de texto jurídico turco en subtokens con vocabulario cerrado de 8.000 entradas.
- Cobertura completa de caracteres turcos y símbolos gracias a la base byte-level, sin tokens de desconocido.
- Compactación de terminología legal: según la model card, la frase `menfi tespit davası ve müruruzaman` se codifica en 9 tokens y `Alacaklı, borçlu hakkında haciz yoluyla ilamsız takip başlattı.` en 11 tokens.
- Aprendizaje no supervisado de términos como `alacaklı`, `taşınmaz`, `tasarruf`, `zamanaşımı` y `müdürlüğü` como unidades frecuentes.
- Normalización NFC para las formas turcas de la i.
- No ofrece generación de texto, razonamiento, código, matemáticas, visión, tool calling ni capacidades de agente: es exclusivamente un componente de preprocesado.

## Casos de uso

- Preprocesado de corpus jurídicos turcos: usar el tokenizador para convertir sentencias, demandas y escritos de ejecución en secuencias de IDs antes de entrenar o ajustar un modelo legal, aprovechando que los términos del dominio ocupan menos tokens.
- Entrenamiento de modelos pequeños especializados: con un vocabulario de 8.000 entradas, la matriz de embeddings es reducida, lo que abarata el entrenamiento de modelos compactos para clasificación o extracción de información en el dominio İİK.
- Reducción de coste de inferencia en producción legal: al compactar términos frecuentes, las secuencias resultan más cortas y disminuye el número de tokens procesados por petición en servicios de consulta normativa.
- Sistemas de búsqueda y recuperación documental: indexar resoluciones y textos legales con este tokenizador para construir índices léxicos o híbridos ajustados al vocabulario jurídico turco.
- Anonimización y análisis estadístico de expedientes: tokenizar grandes volúmenes de textos de ejecución para medir frecuencias, detectar patrones y construir pipelines de NLP legal sin exponer el contenido original.
- Base para investigación académica en NLP jurídico turco: sirve como referencia reproducible para comparar estrategias de tokenización de dominio frente a tokenizadores generalistas en turco.
- Componente de pipelines de anonimización o etiquetado: al no producir tokens de desconocido, garantiza que ningún carácter del texto se pierda durante el procesado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta recuentos de tokens para dos frases de ejemplo, sin comparación contra otros tokenizadores ni métricas de compresión sobre un conjunto de evaluación.

## Requisitos de hardware

- VRAM: no aplica; el tokenizador es un artefacto de reglas y vocabulario que se ejecuta en CPU.
- GPU recomendadas: ninguna específica; cualquier CPU sirve para tokenizar.
- GPU de consumo: no requiere GPU.
- Opciones de despliegue: librería `tokenizers` de Hugging Face, `transformers` mediante `AutoTokenizer`, o cualquier runtime compatible con el formato tokenizer.json (por ejemplo, los tokenizadores de vLLM o TGI cuando se cargan junto al modelo correspondiente).
- Latencia y throughput: no disponibles de forma oficial; al ser byte-level BPE con vocabulario pequeño, el coste por tokenización es bajo y depende del tamaño del texto y del hardware de CPU.

## Comparativa con modelos similares

| Tokenizador | Tipo | Vocabulario | Idioma/dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| veripazari/iik-bpe-tokenizer | Byte-level BPE | 8.000 | Turco, derecho de ejecución y concurso | MIT | Hugging Face |
| Mustafa2735/iik-bpe-tokenizer | Byte-level BPE | 8.000 | Turco, derecho de ejecución y concurso | MIT | Hugging Face (origen) |
| Tokenizadores multilingües de uso general (p. ej. los de familias tipo Llama o GPT) | BPE/SentencePiece | 32.000-250.000 | Multilingüe | variables | Hugging Face |

La comparación con tokenizadores generalistas no puede cuantificarse con los datos disponibles: no hay métricas publicadas de compresión ni de cobertura sobre corpus legales turcos. La ventaja declarada es cualitativa: menor fragmentación de términos jurídicos turcos y ausencia de tokens de desconocido.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto ni responde preguntas; solo tokeniza.
- Vocabulario muy pequeño (8.000 entradas) y específico del dominio: fuera del derecho de ejecución y concurso turco su eficiencia de compresión puede degradarse frente a tokenizadores generalistas.
- Entrenado con un corpus de ~41 MB, tamaño reducido que puede limitar la cobertura de variantes terminológicas poco frecuentes.
- El corpus de entrenamiento no se publica por derechos de autor; no es posible auditar la composición exacta de los datos.
- Solo turco: no ofrece cobertura multilingüe.
- Al ser un artefacto archivado por un tercero (VeriPazarı) a partir del original de Mustafa2735, conviene verificar la correspondencia entre ambas versiones antes de usarlo en producción.
- Riesgo de sesgo derivado del corpus: si los textos legales presentan sesgos de estilo o de terminología, el vocabulario los refleja.
- No hay métricas de evaluación publicadas que permitan estimar su rendimiento frente a alternativas.

## Enlaces

- Hugging Face (archivo): https://huggingface.co/veripazari/iik-bpe-tokenizer
- Fuente original: https://huggingface.co/Mustafa2735/iik-bpe-tokenizer
- Plataforma que lo archiva: https://veripazari.com.tr
- Repositorio de referencia del script de entrenamiento: https://github.com/malibayram/single_letter_transformers
