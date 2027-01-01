# prabhuswamiji/verchol-tamil-tokenizer

## Resumen

VerChol (வேர்ச்சொல்) es un tokenizador para tamil desarrollado por Prabhu Raja (usuario `prabhuswamiji` en Hugging Face) que segmenta palabras en unidades linguisticamente significativas (raiz + sufijos, despues silabas, despues caracteres) mediante un diccionario de raices, un catalogo de sufijos y reglas de sandhi, en lugar de estadisticas de pares de bytes como BPE. Resuelve el problema de la segmentacion en lenguas aglutinantes, donde los tokenizadores subword convencionales fragmentan las palabras de forma poco consistente con la morfologia.

El modelo corresponde al snapshot v0.9.2, publicado como codigo de investigacion "as-is", y acompana al articulo "VerChol: Grammar-First Tokenization for Agglutinative Languages" (arXiv:2603.05883, marzo de 2026). No es un modelo de lenguaje: es un componente de tokenizacion con tuberia de cuatro niveles (morfologia, silabas, caracteres), diccionario de 2.055 raices y 266 patrones de sufijos. Su relevancia actual es metodologica: propone una alternativa gramatical a BPE para lenguas con alta aglutinacion, aunque el propio autor advierte de que esta version no es la que respalda las cifras del articulo y de que su ida y vuelta encode/decode es con perdida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizador basado en reglas y morfologia (tuberia de 4 niveles: raiz+sufijo, silaba, caracter), no es una red neuronal |
| Parametros totales | No aplica (no es un modelo neuronal); diccionario de 2.055 raices y 266 patrones de sufijos |
| Parametros activos | No aplica |
| Longitud de contexto | No aplica |
| Tipos de cuantizacion | No aplica |
| Idiomas soportados | Tamil (ta) unicamente |
| Licencia | MIT |
| Formato de pesos | No disponible; el repositorio contiene codigo Python y ficheros JSON (`tamil_roots.json`, `tamil_roots_expanded.json`, vocabulario funcional) |

## Arquitectura y entrenamiento

VerChol no entrena pesos neuronales. Su "arquitectura" es una tuberia determinista de cuatro niveles que combina un diccionario de raices tamil (`tamil_roots.json` y `tamil_roots_expanded.json`), un catalogo de sufijos, reglas de sandhi y formas especiales, y un silabificador de tamil. La segmentacion prioriza unidades morfologicamente validas (raiz + sufijos) antes de recurrir a silabas o caracteres, de modo que palabras aglutinantes largas se descomponen en piezas coherentes con la gramatica en lugar de en fragmentos estadisticos.

El paquete incluye `tok.train(list_of_texts)` para construir el vocabulario de identificadores enteros a partir de un corpus y, a partir de ahi, `tok.encode()` y `tok.decode()`. El script `verify_v092.py` ejecuta 115 comprobaciones sobre segmentacion, cobertura y fertilidad usando un corpus de muestra de 60 textos breves en 12 dominios. Las cifras del articulo (1,86 tokens/palabra con un vocabulario de 32.991 tokens sobre 483.313 palabras unicas de Wikipedia en tamil con frecuencia >= 3, frente a 2,85 de SentencePiece BPE con 16K y 3,52 de un tokenizador BPE indico de 68K) corresponden a una version posterior con 3.640 raices y un wrapper `PreTrainedTokenizer`, que no esta incluida en este repositorio.

## Capacidades

- Segmentacion morfologica de palabras tamil en raiz y sufijos, con respaldo en silabas y caracteres.
- Tokenizacion con identificadores enteros tras construir el vocabulario mediante `tok.train()`.
- Deteccion de formas especiales y aplicacion de reglas de sandhi en la fase morfologica.
- Silabificacion de tamil integrada en la tuberia.
- Ejecucion de una bateria de autoverificacion (`verify_v092.py`) con 115 comprobaciones.
- No soporta tool calling, agentes, razonamiento multi-paso, vision, audio ni generacion de texto: no es un modelo generativo.
- Solo tamil; no hay implementacion para turco, finlandes, coreano ni otras lenguas aglutinantes mencionadas en el articulo.

## Casos de uso

- Analisis morfologico y linguistica computacional del tamil: usar `tokenize()` para obtener raiz y sufijos de cada palabra y estudiar patrones de aglutinacion en corpus academicos.
- Preprocesamiento experimental de corpus tamil: construir el vocabulario con `tok.train()` sobre un corpus propio y medir la fertilidad (tokens/palabra) para comparar con BPE o SentencePiece en un estudio interno.
- Ensenanza de tamil como lengua extranjera: descomponer palabras largas en sus componentes gramaticales para generar materiales didacticos que muestren raiz y sufijos por separado.
- Busqueda y coincidencia morfologica: normalizar consultas separando raiz y sufijos para agrupar variantes flexionadas de una misma palabra en un indice de busqueda.
- Verificacion de hipotesis de investigacion: reproducir las comprobaciones de `verify_v092.py` (segmentacion, cobertura, fertilidad) sobre el corpus de muestra de 12 dominios antes de adoptar el enfoque en un proyecto mayor.
- Prototipado de tokenizadores para lenguas aglutinantes: reutilizar la tuberia de cuatro niveles como base para adaptar el enfoque a otras lenguas, siempre que se anada el diccionario de raices y el catalogo de sufijos correspondientes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible en el repositorio; los datos de abajo son metricas de autoverificacion del snapshot v0.9.2, no un benchmark externo.

| Metrica | v0.9.2 (snapshot del repositorio) |
|---|---|
| Autopruebas superadas | 115 / 115 |
| Raices en el diccionario | 2.055 |
| Patrones de sufijos | 266 |
| Fertilidad en la muestra de 60 textos y 12 dominios | 1,54 tokens/palabra |
| Palabras divididas en 3 o mas tokens en la muestra | 0 |

Datos del articulo (version posterior, no incluida en este repositorio):

| Tokenizador | Fertilidad (tokens/palabra) | Vocabulario | Corpus |
|---|---|---|---|
| VerChol (version del articulo) | 1,86 | 32.991 tokens | 483.313 palabras unicas de Wikipedia en tamil (freq >= 3) |
| SentencePiece BPE | 2,85 | 16K | mismo corpus |
| BPE indico | 3,52 | 68K | mismo corpus |

## Requisitos de hardware

- No requiere GPU: es codigo Python basado en reglas y diccionarios JSON; la inferencia es CPU-only.
- Memoria RAM estimada: del orden de decenas o centenas de megabytes para cargar el diccionario de raices y el catalogo de sufijos; no se han publicado cifras exactas.
- GPU recomendadas: no aplica.
- Cabe en cualquier equipo, incluidos portatiles de gama baja y entornos sin acelerador.
- Despliegue: instalacion local con `pip install -e .` tras clonar el repositorio; no dispone de servidores de inferencia como vLLM, TGI, llama.cpp u Ollama porque no es un modelo de pesos.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Tokenizador | Tipo | Vocabulario | Fertilidad publicada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VerChol v0.9.2 | Reglas + morfologia | Construido con `tok.train()`; el articulo usa 32.991 | 1,54 en muestra de 60 textos; 1,86 en la version del articulo | MIT | Hugging Face (`prabhuswamiji/verchol-tamil-tokenizer`) |
| SentencePiece BPE | Subword estadistico | 16K | 2,85 (dato del articulo de VerChol) | No disponible en la informacion | Bibliotecas estandar de SentencePiece |
| BPE indico | Subword estadistico | 68K | 3,52 (dato del articulo de VerChol) | No disponible en la informacion | No disponible en la informacion |

## Limitaciones y advertencias

- Ida y vuelta con perdida: `decode(encode(text))` no siempre devuelve la entrada; las consonantes de sandhi que elimina la fase morfologica (por ejemplo, la `க்` duplicada en `படித்துக்கொண்டிருக்கிறேன்`) no se restauran, y los caracteres fuera del vocabulario entrenado se convierten en `<unk>`. El autor indica que debe corregirse antes de usar el tokenizador en un LLM.
- Algunas segmentaciones dejan un signo de vocal dependiente al inicio de un token (por ejemplo `ேன்`).
- Solo tamil: no hay implementacion para turco, finlandes, coreano ni otras lenguas aglutinantes descritas en el articulo.
- Es codigo de investigacion en fase temprana (v0.9.2), publicado tal cual; el autor no lo considera listo para produccion como tokenizador de LLM.
- Las cifras de fertilidad del repositorio se obtienen sobre 60 textos y deben tratarse como comprobaciones de sanidad, no como benchmark.
- La version que respalda los numeros del articulo (3.640 raices y wrapper `PreTrainedTokenizer`) no esta en el repositorio.
- Licencia MIT: permite uso comercial y modificaciones, pero al ser codigo experimental la fiabilidad en produccion no esta garantizada por el autor.
- Riesgo de alucinacion y sesgos: no aplica al no ser un modelo generativo; los sesgos potenciales vendrian de la cobertura del diccionario de raices y del catalogo de sufijos, que no se ha medido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/prabhuswamiji/verchol-tamil-tokenizer
- Articulo (arXiv): https://arxiv.org/abs/2603.05883
- Repositorio del modelo (clonado desde Hugging Face): https://huggingface.co/prabhuswamiji/verchol-tamil-tokenizer
