# veripazari/saglik-bpe-tokenizer

## Resumen

`saglik-bpe-tokenizer` es un tokenizador de tipo Byte-Level BPE entrenado desde cero para textos sanitarios en turco. Lo desarrolló originalmente la usuaria `senemde` y lo ha archivado la plataforma VeriPazarı conservando la documentación y la licencia originales. No es un modelo de lenguaje generativo, sino el componente de tokenización que se sitúa delante de un modelo: convierte texto en secuencias de identificadores. Su relevancia radica en que demuestra cómo un vocabulario especializado y de tamaño reducido puede representar el turco sanitario con mucha menos fragmentación que un tokenizador multilingüe genérico.

El turco es una lengua aglutinante y con armonía vocálica, lo que provoca que los tokenizadores multilingües generalistas fragmenten las palabras en muchos subtokens. Este tokenizador, entrenado sobre un corpus de artículos de Wikipedia en turco centrados en salud (diabetes, nutrición, enfermedades infecciosas, cardiopatías, vitaminas), consigue una fertilidad (tokens por palabra) de entre 1,17 y 1,44 en las frases de ejemplo publicadas, frente a los aproximadamente 2,67 del tokenizador de `bert-base-multilingual-cased` para la misma frase.

El vocabulario es de 8.000 entradas, con normalización NFKC y tokens especiales tipo BERT más `<|endoftext|>`. Está pensado como pieza de un pipeline de preprocesado para modelos sanitarios en turco, no como modelo autónomo, y su uso previsto es educativo y de experimentación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Byte-Level BPE (estilo GPT-2) |
| Parametros totales | no disponible (no es un modelo neuronal; es un tokenizador) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no aplica a un tokenizador) |
| Tipos de cuantizacion | no disponible (no aplica) |
| Idiomas soportados | Turco (tr) |
| Licencia | MIT (corpus de entrenamiento derivado de Wikipedia, CC BY-SA) |
| Formato de pesos | ficheros de tokenizador de `transformers` (vocab y merges; no safetensors ni GGUF) |

## Arquitectura y entrenamiento

El tokenizador implementa Byte-Level BPE, el mismo esquema que utiliza GPT-2: parte de una representación a nivel de byte y aplica fusiones (merges) aprendidas de forma iterativa hasta alcanzar el vocabulario objetivo de 8.000 tokens. Incorpora un normalizador NFKC y define los tokens especiales `[UNK]`, `[PAD]`, `[CLS]`, `[SEP]`, `[MASK]` y `<|endoftext|>`, lo que lo hace compatible tanto con esquemas tipo BERT como con esquemas causales.

El corpus de entrenamiento se recopiló mediante la API oficial de MediaWiki a partir de categorías sanitarias de la Wikipedia en turco: diabetes, nutrición, enfermedades infecciosas, enfermedades cardíacas y vitaminas, entre otras. No se documenta el número exacto de tokens de entrenamiento ni el tamaño del vocabulario inicial. No hay fases de RLHF, DPO ni ajuste instructivo, ya que no se trata de un modelo generativo. La innovación principal es la especialización de dominio: al limitar el vocabulario a 8.000 entradas y entrenarlo sobre un subconjunto temático, se maximiza la compresión de términos médicos turcos frecuentes.

## Capacidades

- Tokenización de texto turco con normalización NFKC.
- Segmentación eficiente de terminología sanitaria: la fertilidad publicada oscila entre 1,17 y 1,44 tokens por palabra en frases de ejemplo.
- Compatibilidad con la librería `transformers` mediante `AutoTokenizer`.
- Soporte de tokens especiales para tareas de clasificación (`[CLS]`, `[SEP]`, `[MASK]`) y para modelado causal (`<|endoftext|>`).
- No soporta generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes ni capacidades multilingües más allá del turco.
- No dispone de modo de razonamiento ni de etiquetas think.

## Casos de uso

- Preprocesado de corpus clínicos en turco: se usaría como primer eslabón de un pipeline que alimente un modelo de clasificación de documentos médicos (informes, historiales), reduciendo la longitud de las secuencias frente a tokenizadores multilingües y, con ello, el coste computacional.
- Entrenamiento de modelos de lenguaje de dominio sanitario en turco: al comprimir mejor el vocabulario médico, permite ventanas efectivas mayores con el mismo límite de tokens y acelera el preentrenamiento sobre corpus especializados.
- Sistemas de recuperación de información (RAG) sobre literatura médica turca: la tokenización más compacta mejora la relación señal-ruido en índices invertidos y en la comparación de embeddings de pasajes.
- Clasificación de especialidades médicas: con los tokens `[CLS]` y `[SEP]` puede integrarse en arquitecturas tipo BERT para etiquetar artículos o consultas por área (cardiología, endocrinología, nutrición).
- Anonimización y análisis de textos clínicos: al tokenizar de forma consistente términos y sufijos turcos, facilita tareas de reconocimiento de entidades y de normalización terminológica.
- Investigación lingüística sobre morfología turca: sirve como banco de pruebas para medir fertilidad y comparar estrategias de vocabulario en lenguas aglutinantes.
- Docencia y experimentación: el propio autor lo plantea como trabajo académico, útil para demostrar el impacto del vocabulario en la eficiencia de tokenización.

## Benchmarks y rendimiento

Los únicos datos publicados son métricas de fertilidad sobre frases de ejemplo, no benchmarks de modelos (MMLU, HumanEval, GSM8K, etc.).

| Frase (turco) | Palabras | Tokens | Fertilidad |
|---|---|---|---|
| "Diyabet, kan şekerinin sürekli yüksek seyrettiği kronik bir hastalıktır." | 9 | 13 | 1,44 |
| "Sağlıklı beslenme ve düzenli fiziksel aktivite hastalıkların önlenmesinde önemlidir." | 9 | 11 | 1,22 |
| "Gestasyonel diyabet gebelik sırasında ortaya çıkabilir." | 6 | 7 | 1,17 |

Comparativa directa publicada para la primera frase: este tokenizador produce 13 tokens frente a los 24 de `bert-base-multilingual-cased`, es decir, aproximadamente la mitad.

No se han publicado resultados de benchmarks de modelos en la información disponible.

## Requisitos de hardware

- VRAM para inferencia: despreciable; un tokenizador BPE de 8.000 entradas ocupa del orden de megabytes en memoria y se ejecuta en CPU.
- GPU recomendadas: no requiere GPU; cualquier CPU sirve. En pipelines completos, la GPU necesaria vendrá determinada por el modelo que consuma estos tokens.
- Cabe en cualquier GPU de consumo e incluso en entornos sin GPU.
- Opciones de despliegue: `transformers` (`AutoTokenizer`), y puede exportarse a formatos compatibles con `tokenizers` de Hugging Face; no aplica `vLLM`, `llama.cpp`, `Ollama` ni `TGI` como servidor de modelo, aunque puede integrarse en ellos como tokenizador de un modelo mayor.
- Latencia y throughput: no publicados; para un vocabulario de este tamaño la tokenización es de microsegundos a milisegundos por frase en CPU.

## Comparativa con modelos similares

| Tokenizador | Tipo | Vocabulario | Idioma/dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `saglik-bpe-tokenizer` | Byte-Level BPE | 8.000 | Turco sanitario | MIT | Hugging Face |
| `bert-base-multilingual-cased` (tokenizador) | WordPiece | ~119.000 | 104 idiomas, generalista | Apache 2.0 | Hugging Face |
| `dbmdz/bert-base-turkish-cased` (tokenizador) | WordPiece | ~32.000 | Turco generalista | MIT | Hugging Face |

La comparación relevante es de eficiencia de tokenización, no de rendimiento en tareas: el tokenizador especializado reduce a la mitad el número de tokens frente a mBERT en las frases medidas, a costa de un vocabulario mucho menor y de una cobertura limitada fuera del dominio sanitario. No se dispone de datos comparativos frente a otros tokenizadores turcos especializados.

## Limitaciones y advertencias

- Corpus de entrenamiento pequeño y restringido a categorías sanitarias de Wikipedia; fuera de salud (derecho, finanzas) la eficiencia cae y la fertilidad puede empeorar.
- Vocabulario de solo 8.000 entradas: insuficiente para preentrenar un modelo de lenguaje a gran escala; el propio autor recomienda un corpus y vocabulario mayores para ese fin.
- Cobertura limitada a turco; no es multilingüe.
- Riesgo de sesgo derivado del corpus: la Wikipedia turca no representa de forma equilibrada todos los registros clínicos ni la terminología coloquial de pacientes.
- No es un modelo generativo: no produce texto, por lo que no hay riesgo de alucinación en sentido estricto, pero un modelo que lo use heredará los sesgos del corpus de tokenización.
- Licencia MIT para el código y el tokenizador; el corpus subyacente es CC BY-SA, lo que puede exigir atribución si se redistribuye el vocabulario derivado en determinados contextos.
- El repositorio es un archivo de un tercero (VeriPazarı) y no el original; conviene verificar la vigencia del enlace original antes de usarlo en producción.
- Sin mantenimiento documentado ni métricas de evaluación más allá de las tres frases de ejemplo; no hay garantías de calidad en dominios no vistos.

## Enlaces

- Hugging Face (archivo): https://huggingface.co/veripazari/saglik-bpe-tokenizer
- Repositorio original: https://huggingface.co/senemde/saglik-bpe-tokenizer
- Plataforma que lo aloja: https://veripazari.com.tr
- Documentación de `transformers` sobre tokenizadores: https://huggingface.co/docs/transformers/main_classes/tokenizer
- Referencia del esquema Byte-Level BPE (GPT-2): https://huggingface.co/docs/transformers/model_doc/gpt2
- Corpus de origen (Wikipedia en turco, CC BY-SA): https://tr.wikipedia.org
