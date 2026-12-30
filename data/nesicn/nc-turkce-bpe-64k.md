# nesicn/nc-turkce-bpe-64k

## Resumen

nc-turkce-bpe-64k es un tokenizador BPE de nivel de byte entrenado desde cero para turco por el usuario nesicn, con un vocabulario de 64.000 tokens. No es un modelo generativo, sino el componente de tokenizacion que se acopla a un modelo de lenguaje para codificar y decodificar texto en turco de forma reversible y sin tokens desconocidos.

Su rasgo diferencial es el entrenamiento en dos fases: los primeros 36.000 tokens se aprendieron sobre palabras pre-segmentadas en fronteras morfologicas mediante Zemberek, de modo que esas fusiones nunca cruzan la frontera entre raiz y sufijo. Esta decision responde al caracter aglutinante del turco, donde un tokenizador BPE convencional fragmenta palabras largas en unidades arbitrarias y penaliza la eficiencia de codificacion.

Se distribuye en formato estandar de la libreria transformers (tokenizer.json) y con licencia Apache-2.0, e incluye pre-tokenizacion consciente del apostrofo turco (Ankara'da se separa como Ankara y 'da). Ha sido entrenado con 1.416 MB de texto turco de 768.761 documentos procedentes de once corpus publicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizador BPE de nivel de byte (byte-level BPE), libreria tokenizers 0.23.3 |
| Parametros totales | No aplica (no es un modelo neuronal) |
| Parametros activos | No aplica |
| Longitud de contexto | No aplica (el tokenizador no tiene ventana de contexto) |
| Tipos de cuantizacion | No aplica |
| Idiomas soportados | Turco (tr) |
| Licencia | Apache-2.0 |
| Formato de pesos | tokenizer.json (SAH-256 f1b6004d7a279fc11e1eb97b59ada580add684f1f62e629ae7b9938808b5c450) |

Datos adicionales del vocabulario: 64.000 tokens en total, compuestos por 64 tokenos especiales, 256 tokens de byte y 63.680 fusiones. min_frequency=2. Normalizador solo NFC. Pre-tokenizacion con `Split` y `ByteLevel(add_prefix_space=False, use_regex=False)`. Decoder ByteLevel.

## Arquitectura y entrenamiento

Tokenizador BPE de nivel de byte entrenado en dos fases. En la primera, las 1.000.000 palabras mas frecuentes del corpus se analizaron morfologicamente con Zemberek y se fragmentaron en las fronteras raiz-sufijo comunes a todos los analisis; sobre esos fragmentos se aprendio BPE hasta 36.000 tokens, con la restriccion de que las fusiones no cruzasen dichas fronteras. En la segunda fase se empleo el corpus completo sin segmentar y se completo el vocabulario hasta 64.000 tokens con BPE estandar. El resultado es una unica lista ordenada de fusiones, compatible con tokenizer.json sin codigo personalizado. El punto de corte (24.000, 36.000 o 48.000) se eligio con una regla fijada de antemano y solo sobre el conjunto de desarrollo.

El corpus de entrenamiento asciende a 768.761 documentos y 1.416 MB de texto crudo, con la siguiente composicion: foros (ForumSohbetleri) 29,5 %; web (fineweb-2 tur_Latn) 15,6 %; prensa (Havadis) 10,5 %; Wikipedia (temiz-Wiki) 10,5 %; web (Cosmos-Turkish-Corpus-v1.0) 10,4 %; academico (AkademikDerlem) 8,3 %; Eksi Sozluk 5,3 %; literario y blogs (OzenliDerlem) 5,3 %; legal (legal_nli_TR_V1) 2,1 %; criticas de cine 1,9 %; y comentarios de clientes (MusteriYorumlari) con la parte restante.

Elementos de diseno destacables: normalizacion unicamente NFC, sin conversion a minusculas (se preservan las distinciones I/ı e İ/i) y sin NFKC para evitar perdidas; codificacion de digitos en grupos de hasta tres cifras (2026 se convierte en 202 · 6); adhesion del espacio previo a los numeros y de los saltos de linea posteriores a la puntuacion; y tokenos especiales ChatML ya reservados (im_start, im_end), ademas de endoftext, startoftext, pad y mask. El modelo no anade BOS ni EOS automaticamente.

## Capacidades

- Codificacion y decodificacion sin perdidas de texto turco en Unicode NFC, sin generar tokenos de desconocido.
- Segmentacion morfologicamente informada para los primeros 36.000 tokens del vocabulario, evitando fusiones que cruzan fronteras de raiz y sufijo.
- Pre-tokenizacion consciente del apostrofo turco: Ankara'da se divide en Ankara y 'da.
- Separacion controlada de cifras (grupos de hasta tres digitos) y de espacios y saltos de linea.
- Vocabulario con tokenos especiales para ChatML, enmascaramiento y relleno, listo para enlazarse con modelos conversacionales.
- Compatibilidad con las librerias transformers (Python) y @huggingface/transformers (JavaScript).
- No incluye cabecera de modelo neuronal ni pipeline de generacion: no realiza generacion de texto, razonamiento, codigo, vision, tool calling ni capacidades de agente por si mismo.

## Casos de uso

- Entrenamiento de modelos de lenguaje en turco: sirve como tokenizador base para modelos desde cero, aprovechando la reduccion de fragmentacion en palabras aglutinantes para disminuir la longitud media de las secuencias y el coste computacional de entrenamiento.
- Sustitucion del tokenizador en modelos ya entrenados en turco: la tokenizacion es estandar y exportable a tokenizer.json, de modo que puede usarse en pipelines de fine-tuning que necesiten un vocabulario adaptado al turco.
- Analisis morfologico asistido: al mantener intactas las fronteras raiz-sufijo en las primeras 36.000 unidades, la segmentacion resultante facilita tareas auxiliares como extraccion de raices o analisis de terminaciones en comparacion con BPE convencional.
- Clasificacion de textos turcos (moderacion, analisis de sentimiento, deteccion de discurso de odio): se utiliza como capa de preprocesado para modelos encoder clasificadores; el corpus incluye dominios de foro, prensa y ofensas (offenseval2020_tr), adecuados para esos fines.
- Busqueda y recuperacion con indice invertido: la codificacion en grupos de cifras y la preservacion de la puntuacion y de los apostrofos reducen la dispersion de terminos en consultas legales, academicas y periodisticas.
- Sistemas conversacionales: los tokenos ChatML reservados permiten delimitar turnos de usuario y asistente al construir prompts para modelos de chat turcos.
- Procesado de corpus masivos: con 1,4 GB de texto turco de entrada, el tokenizador se integra en pipelines de tokenizacion offline para generar datasets de entrenamiento pre-tokenizados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica medida comparativa de eficiencia de segmentacion que aporta la model card es una tabla ilustrativa de tokenizacion:

| Palabra | nc-turkce-bpe-64k | nc-turkce-bpe-32k |
|---|---|---|
| Albümün | Albümün | Albüm · ün |
| hücresel | hücresel | hücre · sel |
| üniversitesinde | üniversite · sinde | üniversite · sinde |
| Türkiyeye | Türkiyeye | Türkiye · ye |
| evlerimizden | ev · lerimizden | ev · lerimizden |
| Ankara'da | Ankara · 'da | Ankara · 'da |
| 1923'te | 192 · 3 · 'te | 192 · 3 · 'te |
| Cumhurbaşkanlığı | Cumhurbaşkanlığı | Cumhurbaşkanlığı |
| gerçekleştirilmiştir | gerçekleştirilmiştir | gerçekleştirilmiştir |
| öğretmenlerimize | öğretmen · lerimize | öğretmen · lerimize |

## Requisitos de hardware

- VRAM de inferencia: practicamente nula. Un tokenizador BPE de 64.000 entradas ocupa del orden de pocos megas en memoria y se ejecuta en CPU.
- GPU recomendadas: no requiere GPU; funciona en cualquier CPU moderna. El coste dominante es la cantidad de texto a tokenizar.
- Cabe en cualquier equipo, incluido portatil sin acelerador.
- Opciones de despliegue: libreria transformers (Python), @huggingface/transformers (JavaScript), y lectura directa de tokenizer.json desde la libreria tokenizers de Hugging Face o desde implementaciones compatibles.
- Latencia y throughput: no se han publicado valores. En la practica dependera del backend de tokenizacion (Rust de tokenizers frente a implementaciones en Python) y del volumen de texto; no hay cifras oficiales disponibles.

## Comparativa con modelos similares

| Modelo | Vocabulario | Enfoque morfologico | Licencia | Disponibilidad |
|---|---|---|---|---|
| nc-turkce-bpe-64k (nesicn) | 64.000 | Dos fases: 36.000 con fronteras raiz-sufijo via Zemberek | Apache-2.0 | Hugging Face |
| nc-turkce-bpe-32k (nesicn) | 32.000 | Misma receta y mismos datos que nc-64k | Apache-2.0 | Hugging Face |
| Tokenizadores BPE genericos de modelos multilingues | Variable (50.000-128.000) | Sin modelado morfologico especifico del turco | Depende del modelo | Hugging Face / otros |

La informacion disponible no permite comparar metricas cuantitativas de compresion o cobertura con otros tokenizadores turcos. La comparacion con nc-32k es la unica documentada por el autor, y los ejemplos de la tabla de segmentacion muestran que nc-64k fusiona palabras completas en mas casos (Albümün, hücresel, Türkiyeye).

## Limitaciones y advertencias

- No es un modelo generativo: no puede usarse para tareas de generacion, razonamiento ni clasificacion por si mismo; solo como capa de tokenizacion.
- Sesgos del corpus: la mezcla esta dominada por foros (29,5 %) y web (26,0 %), lo que puede sesgar el vocabulario hacia registros coloquiales e informales frente a otros dominios.
- Cobertura limitada a un idioma: solo turco; texto en otros idiomas se codificara a nivel de byte sin las optimizaciones morfologicas.
- Las fronteras morfologicas no se respetan mas alla de los primeros 36.000 tokens del vocabulario; las 28.000 fusiones restantes siguen BPE estandar y pueden cruzar fronteras.
- La licencia del dataset de criticas de cine (Kaggle) figura como CC0 segun la model card, pero el propio autor indica que no esta confirmada desde la pagina del dataset; conviene verificarlo antes de redistribuciones.
- Dependencia de un pre-tokenizador con expresiones regulares unicode; cambios de version en la libreria tokenizers o en el tratamiento de Unicode podrian alterar la segmentacion, aunque el tokenizer.json fija el comportamiento esperado.
- El tokenizador no anade BOS ni EOS; los prompts de modelos de chat deben gestionar esos tokenos explicitamente.
- Riesgo de alucinacion: no aplica por no generar texto, pero errores de tokenizacion en textos muy ruidosos o con caracteres atipicos pueden degradar el rendimiento aguas abajo.

## Enlaces

- Hugging Face: https://huggingface.co/nesicn/nc-turkce-bpe-64k
- Modelo hermano NC-32k: https://huggingface.co/nesicn/nc-turkce-bpe-32k
- Dataset: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Dataset: https://huggingface.co/datasets/ytu-ce-cosmos/Cosmos-Turkish-Corpus-v1.0
- Dataset: https://huggingface.co/datasets/turkish-nlp-suite/ForumSohbetleri
- Dataset: https://huggingface.co/datasets/turkish-nlp-suite/Havadis
- Dataset: https://huggingface.co/datasets/turkish-nlp-suite/temiz-Wiki
- Dataset: https://huggingface.co/datasets/turkish-nlp-suite/AkademikDerlem
- Dataset: https://huggingface.co/datasets/turkish-nlp-suite/OzenliDerlem
- Dataset: https://huggingface.co/datasets/turkish-nlp-suite/MusteriYorumlari
- Dataset: https://huggingface.co/datasets/ozertuu/eksiSozlukScrapy
- Dataset: https://huggingface.co/datasets/stefan-it/offenseval2020_tr
- Dataset: https://huggingface.co/datasets/Turkish-NLI/legal_nli_TR_V1
- Dataset (Kaggle): https://www.kaggle.com/datasets/mustfkeskin/turkish-movie-sentiment-analysis-dataset
