# Tom2701/gpTommy-32k

## Resumen

gpTommy-32k es un tokenizador y vocabulario BPE para italiano desarrollado por Thomas Seri (Sentinel), publicado en Hugging Face bajo el identificador Tom2701/gpTommy-32k. No se trata de un modelo de lenguaje con pesos entrenados, sino de un componente de tokenizacion: un vocabulario de 32.768 piezas (de ahi el sufijo "32k", que hace referencia al tamano del vocabulario y no a la longitud de contexto) y el codigo Python necesario para codificar y decodificar texto. Su proposito es ofrecer una tokenizacion sin perdida para el italiano, de modo que cualquier texto codificado y decodificado vuelva a ser identico al original.

La version 4, actualizada el 18 de noviembre de 2026, sustituye a la version 2 y cambia los identificadores de los tokens, por lo que un modelo entrenado con la version anterior debe seguir usandose con aquella. La innovacion principal es el tratamiento explicito de mayusculas mediante marcas separadas (una para inicial mayuscula, otra para palabra completa en mayusculas, etc.), lo que permite que "Il" e "il" compartan la misma pieza base, ademas de piezas dedicadas a espacios, saltos de linea e indentacion utiles para codigo. El vocabulario reserva los ID 0-31 para roles de chat y tokens especiales, y los ID 64-319 para los 256 bytes UTF-8, garantizando cobertura de cualquier caracter.

La relevancia actual del proyecto radica en la mejora de eficiencia medida en caracteres por pieza: en textos legislativos italianos de EUR-Lex alcanza 5,25 caracteres por pieza frente a 3,89 de la version 2 y 2,93 de GPT-2, lo que supone un 26% menos de piezas que la version 2 y un 44% menos que GPT-2 para el mismo texto. La licencia es no comercial con restricciones eticas (gptommy-non-commercial-v2), lo que limita su adopcion en productos comerciales sin acuerdo previo con el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizador BPE (byte pair encoding) con vocabulario de 32.768 piezas; no es un modelo neuronal |
| Parametros totales | No aplica (no es un modelo de lenguaje con pesos) |
| Parametros activos | No aplica |
| Longitud de contexto | No aplica (el "32k" del nombre se refiere al vocabulario, no al contexto) |
| Tipos de cuantizacion | No aplica |
| Idiomas soportados | Italiano (principal); el vocabulario cubre cualquier texto mediante los 256 bytes UTF-8 de reserva |
| Licencia | gptommy-non-commercial-v2 (uso no comercial con restricciones eticas; licencia comercial bajo contacto) |
| Formato de pesos | No aplica; se distribuyen `gptommy_v4.py`, `gpTommy_v4_IT_vocab_by_id.txt`, `vocab.json` y `MANIFEST.json` |

## Arquitectura y entrenamiento

El componente es un tokenizador BPE escrito desde cero por el autor, sin copiar vocabularios de terceros. El vocabulario se organiza en tramos con proposito definido: ID 0-31 para roles de chat y especiales (`<|eos|>` = 2, `<|pad|>` = 3, `<|unk|>` = 4); ID 32-63 para marcas de mayuscula, ataque, espacios, saltos de linea e indentacion; ID 64-319 para los 256 bytes UTF-8; ID 320-626 para caracteres individuales; ID 627-1.051 para elisiones y piezas fijas (`▁l'`, `▁dell'`, `▁qu'`); y ID 1.052-32.767 para 31.716 piezas aprendidas. Los primeros 1.052 ID son identicos en todos los vocabularios gpTommy v4 (ingles, frances, espanol, aleman).

Los datos de construccion del vocabulario italiano proceden en un 90% de textos italianos de FineWeb-2 (ODC-By 1.0), Wikipedia y Wikisource en italiano (CC BY-SA 3.0 / GFDL), y en un 10% de codigo de codeparrot/github-code-clean con licencias permisivas (MIT, Apache-2.0, BSD-2-Clause, BSD-3-Clause, ISC, CC0-1.0, Unlicense). La innovacion tecnica destacable es el esquema de mayusculas sin perdida: un signo para la inicial mayuscula, otro para palabra completa en mayusculas, otro para trazos en mayuscula y otro para mayusculas internas en nombres como `HTTPServer`, de modo que "Il" e "il" comparten pieza base. Ademas, el espacio se integra dentro de la pieza (`▁motore`), la puntuacion y los apostrofos se adhieren automaticamente, y la decodificacion es exacta (`decode(encode(texto)) == texto`).

## Capacidades

- Tokenizacion sin perdida de texto en italiano: cualquier cadena se codifica y decodifica de forma identica al original.
- Cobertura universal de caracteres mediante 256 piezas de reserva para bytes UTF-8.
- Manejo explicito de mayusculas, espacios, saltos de linea e indentacion como piezas separadas.
- Piezas dedicadas a elisiones y contracciones italianas (`▁l'`, `▁dell'`, `▁qu'`), frecuentes en prosa y legislacion.
- Reserva de ID 0-31 para roles de chat y tokens especiales, con proteccion frente a inyeccion de tokens especiales desde texto normal.
- Funcion `tokenizer_fingerprint` para verificar la integridad del vocabulario.
- Implementacion en Python que solo requiere la biblioteca estandar (probado con Python 3.9).
- No incluye generacion de texto, razonamiento, codigo, matematicas, vision, tool calling ni capacidades de agente: es exclusivamente un tokenizador.

## Casos de uso

- Entrenamiento de modelos de lenguaje en italiano: el vocabulario ofrece mayor compresion que GPT-2 en textos italianos (5,25 frente a 2,93 caracteres por pieza en leyes UE), lo que reduce el numero de tokens necesarios y el coste de entrenamiento e inferencia para la misma cantidad de texto.
- Procesamiento de documentacion legal europea: las piezas fijas para elisiones y la compresion medida sobre textos de EUR-Lex lo hacen adecuado para pipelines que ingieren legislacion italiana con alta densidad de contracciones.
- Preprocesado de corpus mixtos texto-codigo: el 10% del vocabulario se entreno con codigo de licencias permisivas y las piezas de indentacion y saltos de linea facilitan el tratamiento de repositorios en pipelines de analisis estatico.
- Sistemas de chat con roles estructurados: los ID 0-31 reservados para roles permiten marcar system, user y assistant sin que el texto del usuario pueda producir accidentalmente un token especial, lo que mitiga inyeccion de roles.
- Tokenizacion de textos multilingues con foco italiano: aunque el vocabulario esta optimizado para italiano, los 256 bytes UTF-8 de reserva garantizan que textos en otros idiomas se codifiquen sin perdida, util en corpus mixtos.
- Verificacion de integridad en produccion: `tokenizer_fingerprint` y `MANIFEST.json` con huellas SHA-256 permiten auditar que el vocabulario desplegado coincide con el versionado, util en entornos regulados.
- Migracion controlada de modelos existentes: la disponibilidad de la version 2 en el tag `v2.0.0` permite mantener modelos antiguos y migrar de forma planificada a la version 4.

## Benchmarks y rendimiento

Los datos publicados miden caracteres por pieza (mayor es mejor) sobre textos de leyes UE de EUR-Lex y 177 documentos italianos no publicos, excluidos de los datos de construccion del vocabulario:

| Idioma y textos | gpTommy v4 | gpTommy v2 | GPT-2 |
|---|---:|---:|---:|
| Italiano, leyes UE | 5,25 | 3,89 | 2,93 |
| Italiano, 177 documentos | 4,32 | 3,32 | 2,75 |
| Ingles, leyes UE | 5,02 | 4,14 (141 no exactos) | 5,29 |
| Frances, leyes UE | 4,88 | 3,58 (50 no exactos) | 3,01 |
| Espanol, leyes UE | 4,89 | 3,94 | 2,99 |
| Aleman, leyes UE | 4,46 | 3,29 (145 no exactos) | 2,58 |

En italiano legislativo, gpTommy v4 usa un 26% menos de piezas que la version 2 y un 44% menos que GPT-2 (que tiene 50.257 piezas). En ingles, GPT-2 sigue ligeramente por delante porque incorpora piezas ya en mayusculas, mientras gpTommy emplea una marca separada. La version 2 no reproducia exactamente parte de los textos en ingles, frances y aleman, y esos textos se excluyen de su conteo. No se han publicado resultados de benchmarks de modelos de lenguaje en la informacion disponible.

## Requisitos de hardware

- No requiere GPU: es un tokenizador en Python puro que solo usa la biblioteca estandar.
- VRAM estimada: 0 GB; el vocabulario de 32.768 piezas ocupa del orden de unos pocos MB en memoria.
- GPU recomendadas: no aplica; cualquier CPU sirve.
- Cabe en cualquier equipo, incluidos portatiles y entornos embebidos con Python 3.9 o superior.
- Opciones de despliegue: importacion directa del modulo `gptommy_v4` en Python; no hay integracion publicada con vLLM, llama.cpp, Ollama ni TGI, ya que estos requieren pesos de modelo, no solo un tokenizador.
- Latencia y throughput: no disponibles en la informacion proporcionada; al ser Python puro, se espera un rendimiento inferior al de tokenizadores implementados en Rust o C++, aunque no se han publicado cifras.

## Comparativa con modelos similares

| Tokenizador | Vocabulario | Italiano (leyes UE) | Licencia | Formato |
|---|---:|---:|---|---|
| gpTommy v4 (IT) | 32.768 | 5,25 car./pieza | No comercial (gptommy-non-commercial-v2) | Python + txt/json |
| gpTommy v2 (IT) | 32.768 | 3,89 car./pieza | No comercial | Python |
| GPT-2 | 50.257 | 2,93 car./pieza | MIT (pesos GPT-2) | BPE estandar |
| gpTommy v4 (EN/FR/ES/DE) | 32.768 | No aplica (otras lenguas) | No comercial | Python + txt/json |

La comparativa se limita a tokenizadores, dado que gpTommy-32k no es un modelo de lenguaje. Frente a GPT-2, gpTommy v4 mejora la compresion en italiano pero pierde en ingles; frente a su version 2, gana en todas las lenguas medidas y garantiza decodificacion exacta en todos los textos.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona y no ejecuta tareas de NLP por si mismo; solo tokeniza.
- Licencia no comercial con restricciones eticas (gptommy-non-commercial-v2); el uso comercial requiere acuerdo con el autor a traves de sentinelhub.eu.
- Los ID cambiaron entre la version 2 y la version 4: un modelo entrenado con la version 2 no funciona correctamente con el vocabulario v4, y viceversa.
- El rendimiento en ingles es inferior al de GPT-2 en caracteres por pieza, segun los datos del propio autor.
- La implementacion en Python puro puede ser mas lenta que tokenizadores compilados en pipelines de alto throughput; no se han publicado cifras de latencia.
- Parte de los textos de evaluacion italianos (177 documentos) no son publicos, por lo que la medicion no es completamente reproducible de forma externa.
- El repositorio registra 0 descargas y 0 likes en Hugging Face, y la libreria declarada es `custom_code`, lo que implica que no se integra de forma nativa con `transformers` sin adaptacion.
- No se dispone de informacion sobre sesgos, alucinacion o comportamiento en produccion, ya que el componente no genera contenido.

## Enlaces

- Hugging Face: https://huggingface.co/Tom2701/gpTommy-32k
- Tag de la version 2: https://huggingface.co/SentinelHub/gpTommy-32k/tree/v2.0.0
- Sitio del autor: https://www.sentinelhub.eu
- Version en ingles: https://huggingface.co/SentinelHub/gpTommy-32k-EN y https://github.com/Thomasseri/gpTommy-32k-EN
- Version en frances: https://huggingface.co/SentinelHub/gpTommy-32k-FR y https://github.com/Thomasseri/gpTommy-32k-FR
- Version en espanol: https://huggingface.co/SentinelHub/gpTommy-32k-ES y https://github.com/Thomasseri/gpTommy-32k-ES
- Version en aleman: https://huggingface.co/SentinelHub/gpTommy-32k-DE y https://github.com/Thomasseri/gpTommy-32k-DE
- Licencia: LICENSE.md (en el repositorio de Hugging Face)
