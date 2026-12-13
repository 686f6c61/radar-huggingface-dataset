# waxsum8/shloka-tokenizer

## Resumen

Shloka tokenizer es un tokenizador byte-level BPE de 48.000 tokens disenado especificamente para hindi, telugu e ingles. Lo desarrolla el autor independiente waxsum8 en el contexto del proyecto Shloka LLM, cuyo codigo fuente esta publicado en GitHub. No es un modelo de lenguaje, sino el componente de tokenizacion que alimentaria a un futuro modelo generativo orientado a lenguas indicas, y su relevancia radica en que corrige ineficiencias graves de los tokenizadores generalistas sobre escrituras brahmicas.

El problema que aborda es la baja eficiencia de los tokenizadores multilingues comerciales sobre hindi y, sobre todo, telugu: segun la evaluacion del autor, GPT-4 necesita 12,94 tokens por palabra en telugu y Llama 3 la misma cifra, frente a 1,79 del tokenizador Shloka. Esto se traduce directamente en ventanas de contexto mas cortas, mayor coste de inferencia y peor calidad en tareas de generacion para esos idiomas.

El vocabulario es de 48.000 tokens, con normalizacion previa obligatoria por idioma, preservacion de ZWJ y ZWNJ, y tratamiento especial de signos vocalicos y virama para evitar que el split byte-level los fragmente. Se distribuye con licencia Apache 2.0 y un repositorio de peso despreciable (0,0 GB), ya que solo contiene los artefactos del tokenizador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizador byte-level BPE |
| Parametros totales | no disponible (no es un modelo neural; 48.000 tokens de vocabulario) |
| Parametros activos | no aplica |
| Longitud de contexto | no aplica (tokenizador) |
| Tipos de cuantizacion | no aplica |
| Idiomas soportados | hindi (hi), telugu (te), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | tokenizer.json (libreria tokenizers de Hugging Face) mas script normalize.py |

## Arquitectura y entrenamiento

Se trata de un tokenizador byte-level BPE con un vocabulario de 48.000 tokens. Frente al split byte-level por defecto, el diseno agrupa las palabras conservando juntos los signos vocalicos y el virama antes de aplicar BPE, lo que evita la fragmentacion tipica de las escrituras devanagari y telugu. Los digitos se separan en grupos de hasta tres caracteres, y se preservan los caracteres de ancho cero ZWJ y ZWNJ, relevantes para la correcta representacion de ciertas secuencias en hindi. El tokenizador define los tokens especiales `<pad>`, `<bos>`, `<eos>`, `<|user|>` y `<|assistant|>`, lo que sugiere un uso previsto en plantillas de conversacion.

El entrenamiento se realizo exclusivamente sobre Wikipedia (`wikimedia/wikipedia`, version 20231101) tras un proceso de normalizacion por idioma. El corpus comprende 51.521 articulos en hindi (99,5 millones de caracteres), 30.118 en telugu (99,4 millones de caracteres) y 18.109 en ingles (49,8 millones de caracteres). No se documenta el uso de datos adicionales, ni tecnicas de aumento de datos, ni un proceso de ajuste del vocabulario mas alla del entrenamiento BPE estandar.

## Capacidades

- Segmentacion de texto en hindi, telugu e ingles con tasas de fertilidad significativamente mejores que los tokenizadores de modelos frontera.
- Normalizacion previa obligatoria mediante la funcion `normalize_text`, que acepta el codigo de idioma (`hi`, `te`, `en`) para adaptar el tratamiento del texto.
- Preservacion de signos vocalicos y virama como unidades coherentes, lo que reduce la fragmentacion de palabras indias.
- Manejo correcto de ZWJ y ZWNJ, necesarios para secuencias de control de ancho cero en hindi.
- Agrupacion de digitos en bloques de hasta tres caracteres.
- Tokens especiales de chat (`<|user|>`, `<|assistant|>`) ademas de los estructurales (`<pad>`, `<bos>`, `<eos>`).
- Integracion directa con la libreria `tokenizers` de Hugging Face y con `huggingface_hub` para la descarga del snapshot.
- No ofrece generacion de texto, razonamiento, codigo, vision ni tool calling: es exclusivamente un componente de tokenizacion.

## Casos de uso

- Entrenamiento de un LLM indico: el tokenizador sirve como capa de entrada para un modelo generativo en hindi y telugu, reduciendo la longitud de las secuencias y, con ello, el coste de atencion y el consumo de contexto durante el preentrenamiento.
- Reduccion de costes de inferencia en produccion: con una fertilidad de 1,79 tokens por palabra en telugu frente a 12,94 de Llama 3, un mismo texto ocupa aproximadamente siete veces menos tokens, lo que abarata el servicio en APIs propias.
- Ampliacion efectiva de la ventana de contexto: al comprimir el texto indio, un modelo con una ventana fija puede procesar documentos mas largos en hindi y telugu sin cambiar su arquitectura.
- Procesamiento de articulos enciclopedicos: dado que se entreno sobre Wikipedia, es adecuado para indexar, resumir o buscar en corpus enciclopedicos en los tres idiomas, con una tokenizacion alineada con ese dominio.
- Sistemas de traduccion automatica hi/te/en: al compartir un unico vocabulario equilibrado entre los tres idiomas, facilita la construccion de modelos multilingues con presupuesto de tokens homogeneo.
- Pipeline de analisis linguistico o etiquetado morfologico: la preservacion de virama y signos vocalicos permite trabajar con unidades ortograficas coherentes antes de aplicar modelos posteriores.
- Chat conversacional multilingue: los tokens `<|user|>` y `<|assistant|>` permiten construir plantillas de dialogo directamente sobre la salida del tokenizador.

## Benchmarks y rendimiento

La model card reporta una evaluacion de fertilidad (tokens por palabra, menor es mejor) y caracteres por token, medida sobre articulos de Wikipedia reservados para test. No se han publicado resultados de benchmarks de modelos de lenguaje (MMLU, HumanEval, GSM8K) porque no es un modelo generativo.

| Tokenizador | Hindi (fert./car.) | Telugu (fert./car.) | Ingles (fert./car.) |
|---|---|---|---|
| shloka-48k | 1,45 / 3,78 | 1,79 / 4,34 | 1,60 / 3,90 |
| gpt-4 | 5,27 / 1,04 | 12,94 / 0,60 | 1,43 / 4,35 |
| gpt-4o | 1,83 / 3,00 | 3,30 / 2,35 | 1,41 / 4,43 |
| llama-3 | 2,84 / 1,93 | 12,94 / 0,60 | 1,43 / 4,36 |
| gemma-3 | 1,58 / 3,48 | 3,11 / 2,50 | 1,47 / 4,26 |

Shloka es el mejor en hindi y telugu en fertilidad, y queda ligeramente por detras de GPT-4, GPT-4o, Llama 3 y Gemma 3 en ingles (1,60 frente a 1,41-1,47), un intercambio esperable al priorizar las lenguas indicas.

## Requisitos de hardware

- VRAM para inferencia: no aplica; el tokenizador se ejecuta en CPU y su huella en memoria es de unos pocos megabytes (vocabulario de 48.000 tokens).
- GPU recomendadas: no aplica para el tokenizador en si; la GPU dependera del modelo de lenguaje que lo utilice.
- Compatibilidad con GPU de consumo: irrelevante para el tokenizador; funciona en cualquier maquina, incluidos entornos sin GPU.
- Opciones de despliegue: libreria `tokenizers` de Hugging Face, descarga via `huggingface_hub.snapshot_download`, e integracion en pipelines de entrenamiento (por ejemplo, con `datasets` y frameworks de preentrenamiento). No se documenta soporte nativo para vLLM, llama.cpp, Ollama o TGI, que dependen de los modelos, no de tokenizadores aislados.
- Latencia y throughput: no disponibles en la informacion proporcionada; al ser BPE sobre CPU, la latencia por documento es del orden de microsegundos a milisegundos segun longitud.

## Comparativa con modelos similares

| Tokenizador | Vocabulario | Idiomas | Fertilidad telugu | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| shloka-48k | 48.000 | hi, te, en | 1,79 | Apache 2.0 | Hugging Face |
| gpt-4 (tokenizador) | no disponible | multilingue | 12,94 | propietaria | solo via API |
| gpt-4o (tokenizador) | no disponible | multilingue | 3,30 | propietaria | solo via API |
| llama-3 (tokenizador) | 128.000 | multilingue | 12,94 | licencia Llama 3 | Hugging Face |
| gemma-3 (tokenizador) | no disponible | multilingue | 3,11 | licencia Gemma | Hugging Face |

La comparacion se limita a la eficiencia de tokenizacion, unico eje medido en la informacion disponible; no hay datos de calidad downstream para ninguno de ellos en este contexto.

## Limitaciones y advertencias

- Entrenado exclusivamente sobre Wikipedia: el texto informal, coloquial, oral o con mezcla de idiomas (code-mixing) puede tokenizarse con menor eficiencia.
- Las URL no se eliminaron del corpus y consumen muchos tokens, lo que penaliza documentos con enlaces.
- Parte del marcado wiki permanece en el texto de entrenamiento, lo que puede sesgar la distribucion de tokens hacia ese formato.
- Cobertura limitada a tres idiomas (hindi, telugu, ingles); no soporta otras lenguas indicas ni escrituras adicionales.
- Requiere normalizacion previa obligatoria con `normalize_text`; omitirla puede degradar la tokenizacion respecto a las cifras reportadas.
- El rendimiento en ingles es ligeramente inferior al de tokenizadores generalistas, por lo que en cargas predominantemente inglesas no aporta ventaja.
- No hay evidencia publicada de su uso en un modelo entrenado de extremo a extremo; las cifras de fertilidad no garantizan mejor calidad generativa.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte; el repositorio tiene 0 descargas y 0 likes, sin validacion de la comunidad.
- No se documentan sesgos especificos del tokenizador, aunque al derivarse de Wikipedia hereda los sesgos de cobertura de esa fuente.

## Enlaces

- Hugging Face: https://huggingface.co/waxsum8/shloka-tokenizer
- Codigo fuente: https://github.com/saivarunk/shloka-llm
- Dataset de entrenamiento: https://huggingface.co/datasets/wikimedia/wikipedia
- Logo del proyecto: https://huggingface.co/waxsum8/shloka-tokenizer/resolve/main/shloka-logo.png
