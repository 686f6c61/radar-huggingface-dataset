# Tarkanozel/TurkTokenizer

## Resumen

TürkTokenizer es un tokenizador especializado en turco desarrollado por Tarkan Özel (Tarkanozel), distribuido en su versión v0.2.0-rc.2 como binario portable para Windows x64 escrito en Rust. No es un modelo de lenguaje generativo, sino una herramienta de segmentación y codificación morfológica: descompone las palabras turcas en raíz y sufijos según su función sintáctica en la oración, codifica esas decisiones como rasgos morfológicos y recurre a BPE basado en bytes para el resto de fragmentos. La propiedad clave es la reversibilidad sin pérdida: a partir de la secuencia de identificadores se reconstruye el texto original exacto, incluyendo espacios y puntuación.

La relevancia del proyecto reside en que el turco es una lengua aglutinante en la que una única palabra puede acumular varios morfemas, lo que degrada la eficiencia de los tokenizadores BPE genéricos empleados por los grandes modelos multilingües. TürkTokenizer conserva los 345.127 identificadores de token de la fase P21 y añade decisiones morfológicas contextuales mediante tres selectores (A1 genera candidatos de raíz y sufijos, A3 los ordena según contexto, A2 acepta la codificación morfológica o delega en BPE) combinados en 21 pasos de contexto.

La distribución se ofrece como archivo comprimido de 30,44 MiB con ejecutable propio, datos y modelos; funciona sin conexión y no requiere Python ni compilador de Rust. No dispone de integración con `AutoTokenizer` de Transformers, por lo que se usa mediante su interfaz de línea de comandos (`encode`, `decode`, `analyze`, `verify`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizador híbrido: analizador morfológico (selectores A1, A3, A2 en 21 pasos de contexto) + BPE basado en bytes para segmentos no resueltos |
| Parametros totales | No aplica (no es una red neuronal con pesos entrenables clásicos); vocabulario de 345.127 identificadores de token heredado de P21 |
| Parametros activos | No aplica |
| Longitud de contexto | No disponible (herramienta de tokenización; la ventana de contexto la determina el modelo consumidor) |
| Tipos de cuantizacion | No aplica |
| Idiomas soportados | Turco (`tr`) |
| Licencia | `other`, denominada `turktokenizer-rc2`; código original bajo Apache-2.0, con componentes de datos y modelos sujetos a terceros (incluye materiales CC BY-SA y CC BY-NC-SA) |
| Formato de pesos | Binario ejecutable Rust portable para Windows x64 (ZIP de 30,44 MiB con carpetas `bin`, `data`, `models` y fichero SHA-256 de verificación) |

## Arquitectura y entrenamiento

El motor es un pipeline morfológico escrito en Rust. El selector **A1** produce las posibles descomposiciones de raíz y sufijos de cada palabra; **A3** las ordena según el contexto sintáctico de la oración; **A2** acepta y codifica la descomposición morfológica elegida o, si la confianza no es suficiente, deja esos bytes para que los procese el BPE de bytes. Los tres selectores y sus decisiones de aceptación se empaquetaron juntos en el binario RC2. El proceso de tokenización de identifica el rango como `MORPH` o `BPE`, consultable con el subcomando `analyze`.

El vocabulario fija los identificadores de raíz y sufijos desde la fase P21 (345.127 tokens). La fase P119 se dedicó a optimizar la eficiencia del motor Rust. El origen conceptual del proyecto es el artículo «Bilim Dili Türkçe», escrito por Tarkan Özel el 16.12.2015. La model card no proporciona cifras de composición del corpus de entrenamiento, ni detalla procesos de RLHF o DPO, al tratarse de una herramienta determinista de tokenización más que de un modelo entrenado con objetivos generativos.

## Capacidades

- Tokenización sin pérdida de texto turco: `decode(encode(texto))` devuelve el texto original carácter a carácter, incluyendo espacios y puntuación.
- Análisis morfológico contextual: distingue sufijos homógrafos según su función en la oración (por ejemplo, «bölümü» como posesivo en «Evin o bölümü aydınlık» frente a acusativo en «Bu bölümü seçin»).
- Modo mixto `MORPH` / `BPE`: las palabras analizables se codifican morfológicamente y el resto pasa a BPE de bytes.
- Inspección del rango de cada tramo mediante `analyze`.
- Verificación de integridad del paquete con `--verify` y hash SHA-256.
- Exportación de resultados en JSON (`encode` y `decode` devuelven objetos JSON con `ids` y `text`).
- Procesamiento por lotes documentado en el repositorio GitHub.
- Ejecución completamente offline y sin dependencias de Python ni de compilación.

No dispone de capacidades de generación, razonamiento, visión, tool calling, agentes ni multilingüismo fuera del turco.

## Casos de uso

- **Preprocesado de corpus turcos para LLM**: tokenizar noticias, documentos legales o texto académico con menos tokens que un BPE genérico; en la comparativa P609 con 512 noticias, RC2 produjo 10.463 tokens frente a 11.527 (un 9,23 % menos) en los inicios de noticia.
- **Análisis morfológico lingüístico**: usar `analyze` para obtener la segmentación raíz+sufijos en tareas de anotación, docencia o investigación en lingüística computacional turca.
- **Pipelines de búsqueda y recuperación (IR)**: gracias a la reversibilidad sin pérdida y al identificador fijo de raíces y sufijos, se pueden indexar documentos por lema y forma flexionada sin pérdida de información textual.
- **Aplicaciones offline en Windows**: el binario portable funciona sin red en estaciones de trabajo con Windows x64 sin dependencias de Python, útil en entornos con restricciones de instalación.
- **Integración con modelos Qwen**: la model card documenta comparativas sobre Qwen3 con los mismos identificadores BPE de Qwen, indicando que las características morfológicas y relaciones fijas seleccionadas por RC2 pueden añadirse como una rama adicional; en 3.600 preguntas sintéticas y tres semillas, la rama con RC2 acierta en 38 de 10.800 decisiones adicionales, mientras que la rama simple solo acertó en 114.
- **Evaluación comparativa de tokenizadores**: su API JSON y los scripts P609/P185 del repositorio permiten reproducir experimentos de pérdida en bits por byte y conteo de tokens frente a BPE plano.

## Benchmarks y rendimiento

Resultados publicados en la model card (experimento P609, tres semillas de entrenamiento):

| Medición | RC2 | BPE plano | Diferencia RC2 |
|---|---:|---:|---:|
| Continuación de 512 noticias (bits/byte, menor es mejor) | **3,7918** | 3,8219 | −0,0301 bits/byte (0,7875 % menor pérdida; IC 95 %: −0,0378 a −0,0227) |
| Inicios de noticia (número de tokens, menor es mejor) | **10.463** | 11.527 | −1.064 tokens (9,2305 % menos) |
| Preguntas Qwen3 (3.600 sintéticas, 3 semillas; precisión) | 98,8889 % | **99,5926 %** | −0,7037 puntos porcentuales |

En el desglose de 10.800 decisiones (3.600 preguntas × 3 semillas): 38 fueron acertadas solo por la rama RC2 y 114 solo por la rama BPE simple. La model card advierte explícitamente que los resultados se limitan a esas dos tareas y que los dos conjuntos de datos se habían empleado en experimentos anteriores. No se publican resultados en benchmarks estándar (MMLU, HumanEval, GSM8K) porque la herramienta no es un modelo generativo.

## Requisitos de hardware

- No requiere GPU: es un tokenizador CPU de un solo hilo o multihilo, con paquete de 30,44 MiB.
- Entorno probado: Windows x64 (prebuild Rust portable). El binario se ejecuta tras descomprimir el ZIP y conservar juntas las carpetas `bin`, `data` y `models`.
- No hay datos publicados de VRAM ni de velocidad de inferencia (throughput). La model card señala explícitamente que el número de tokens no determina por sí solo la velocidad de ejecución.
- Opciones de despliegue: línea de comandos (`turktokenizer.exe encode|decode|analyze|verify`) y procesamiento por lotes según el repositorio. No compatible con `transformers.AutoTokenizer` de Hugging Face; no consta integración con vLLM, llama.cpp, Ollama o TGI por no ser un modelo de lenguaje.
- Para integrarlo en pipelines Python sería necesario un envoltorio subprocess o recompilar el motor Rust, no documentado en la model card.

## Comparativa con modelos similares

| Herramienta | Tipo | Contexto / alcance | Licencia | Disponibilidad | Rendimiento en turco |
|---|---|---|---|---|---|
| **TürkTokenizer v0.2.0-rc.2** | Tokenizador morfológico + BPE bytes | Turco; 345.127 tokens del vocabulario P21 | `other` (`turktokenizer-rc2`); código Apache-2.0, datos con CC BY-SA y CC BY-NC-SA | Windows x64 offline, ZIP 30,44 MiB; GitHub/GH | 3,7918 bits/byte en continuación de noticias; −9,23 % tokens frente a BPE plano (P609) |
| BPE genérico de Qwen (referencia en la misma casa) | BPE | Turco, dentro de vocabulario multilingüe | Apache-2.0 | Biblioteca Qwen | 3,8219 bits/byte en el mismo test; mayor precisión en preguntas sintéticas (99,5926 % vs 98,8889 %) |
| Otros tokenizadores morfológicos turcos (por ejemplo, TRmorph) | Analizador morfológico | Turco | No disponible en esta ficha | Disponible en GitHub | No comparado en la model card |
| SentencePiece BPE para turco | BPE | Turco | Apache-2.0 | Python/C++ | No comparado en la model card |

No se dispone de comparativas oficiales con tokenizadores comerciales (por ejemplo, los integrados en Llama o Mistral) en la información publicada.

## Limitaciones y advertencias

- Es una **versión candidata rc.2**: la API y los datos pueden cambiar antes del lanzamiento estable.
- La versión publicada solo soporta Windows x64; no se publican binarios Linux o macOS.
- **Sin `AutoTokenizer`**: no se puede cargar con `transformers` de forma directa, lo que complica integrarla en pipelines Python estándar.
- El modo morfológico depende de la confianza del selector A2; cuando esta es insuficiente, los tokens caen a BPE y el beneficio morfológico se pierde.
- En preguntas fuera de distribución la comparativa P609 muestra una caída de 0,70 puntos porcentuales respecto al BPE simple; los autores restringen la validez de los resultados a los dos conjuntos evaluados.
- No hay cifras de latencia ni de throughput publicadas; el número de tokens no se traduce directamente en velocidad.
- **Licencia mixta**: proyecto bajo Apache-2.0, pero los componentes de datos y modelo incluyen terceros con CC BY-SA y CC BY-NC-SA; es necesario revisar `THIRD_PARTY_NOTICES.md` antes de un uso comercial.
- Solo soporta turco; no hay capacidades multilingües.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema y soporte limitados, sin garantías de mantenimiento.
- El tamaño (`0.0 GB` reportado por Hugging Face) indica que el ZIP de 30,44 MiB no está publicado como peso del repo, sino como artefacto de release del GitHub.

## Enlaces

- Hugging Face: https://huggingface.co/Tarkanozel/TurkTokenizer
- Descarga del ZIP (release v0.2.0-rc.2, Windows x64): https://huggingface.co/Tarkanozel/TurkTokenizer/resolve/v0.2.0-rc.2/TurkTokenizer-v0.2.0-rc.2-windows-x64-rust.zip
- SHA-256 del ZIP: https://huggingface.co/Tarkanozel/TurkTokenizer/resolve/v0.2.0-rc.2/TurkTokenizer-v0.2.0-rc.2-windows-x64-rust.zip.sha256
- Imagen de portada: https://huggingface.co/Tarkanozel/TurkTokenizer/resolve/main/assets/turktokenizer-rc2.png
- Repositorio GitHub: https://github.com/ozelturktarkan/TurkTokenizer
- Notas de versión v0.2.0-rc.2: https://github.com/ozelturktarkan/TurkTokenizer/releases/tag/v0.2.0-rc.2
- Ejemplos de procesamiento por lotes, JSON y compilación: https://github.com/ozelturktarkan/TurkTokenizer/blob/main/experiments/p607_bagimsiz_rust_rc2/rc2/README.md
- Resultados P609: https://github.com/ozelturktarkan/TurkTokenizer/blob/main/experiments/p609_rust_bpe/SONUC.md
- Metodología y tipos de pregunta P609 / P185: https://github.com/ozelturktarkan/TurkTokenizer/blob/main/experiments/p609_rust_bpe/README.md
- Artículo fundacional «Bilim Dili Türkçe» (PDF): https://github.com/ozelturktarkan/TurkTokenizer/blob/main/docs/Bilim-Dili-Turkce-Tarkan-Ozel.pdf
- Historia del proyecto: https://github.com/ozelturktarkan/TurkTokenizer/blob/main/docs/GELISIM.md
- Índice de experimentos: https://github.com/ozelturktarkan/TurkTokenizer/blob/main/experiments/README.md
- Código fuente del motor Rust: https://github.com/ozelturktarkan/TurkTokenizer/tree/main/experiments/p607_bagimsiz_rust_rc2/rc2/native/src/engine
- Licencia Apache-2.0: https://huggingface.co/Tarkanozel/TurkTokenizer/blob/main/LICENSE
- Avisos de terceros: https://huggingface.co/Tarkanozel/TurkTokenizer/blob/main/THIRD_PARTY_NOTICES.md
