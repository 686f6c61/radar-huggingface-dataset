# pwn-all/pwnger-translator

## Resumen

`pwnger-translator` es un repositorio de modelos de traduccion neuronal de tipo seq2seq (arquitectura Marian/Bergamot) que recopila, sin modificaciones, las parejas de modelos de Firefox Translations de Mozilla bajo licencia MPL-2.0. Lo publica el proyecto Pwnger, que descarga el par de idiomas solicitado desde este repositorio y ejecuta la traduccion en el propio dispositivo del usuario.

El repositorio cubre direcciones bidireccionales entre el ingles y 59 idiomas, con ficheros por direccion de entre 22 y 38 MB (modelo, lexico y vocabulario SentencePiece). El peso total del repo es de 3,8 GB. No es un modelo generativo de proposito general: esta disenado para traduccion automatica de texto con latencia baja y inferencia local mediante el runtime de Bergamot.

Su relevancia radica en que permite despliegues privados y sin red para traduccion multilingue abundantemente cubierta, con un consumo de recursos muy reducido. Es una alternativa adecuada cuando no se requiere un LLM generativo y se busca un sistema de traduccion determinista, compacto y auditable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Seq2seq transformer (Marian, formato Bergamot) |
| Parametros totales | no disponible (fichas individuales de 22 a 38 MB por direccion; recuento exacto no publicado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los ficheros `.bin` van en el formato empaquetado de Bergamot) |
| Idiomas soportados | 59: af, ar, az, be, bg, bn, bs, ca, cs, da, de, el, en, es, et, eu, fa, fi, fr, gl, gu, he, hi, hr, hu, id, is, it, ja, kn, ko, lt, lv, ml, mr, ms, mt, nb, nl, nn, pl, pt, ro, ru, sk, sl, sq, sr, sv, ta, te, th, tl, tr, ug, uk, ur, vi, zh |
| Licencia | mpl-2.0 |
| Formato de pesos | `.bin` (modelo y lexico de Bergamot) + `.spm` (vocabulario SentencePiece) por direccion |

## Arquitectura y entrenamiento

La tarjeta identifica los modelos como modelos de Firefox Translations de Mozilla, con las etiquetas `translation`, `bergamot` y `marian`. Se trata de redes encoder-decoder transformer de tipo Marian, empaquetadas para el runtime de inferencia de Bergamot. Cada par de idiomas se distribuye en tres ficheros independientes: el modelo neuronal (`.bin`), un lexico o glosador (`.bin`) y el vocabulario SentencePiece (`.spm`).

No hay informacion en la tarjeta sobre volumen de tokens de entrenamiento, composicion del dataset, tecnicas de alineacion (incluyendo quality estimation), fine-tuning ni procesos de RLHF/DPO. El proyecto Pwnger incorpora las sumas SHA-256 y los tamanos de cada fichero en su codigo (fichero `languages.txt`), de modo que la descarga y su integridad se verifican antes de la instalacion local.

## Capacidades

- Traduccion automatica neuronal bidireccional entre el ingles y 59 idiomas, con pares independientes por direccion.
- Procesamiento completamente local: el runtime ejecuta la inferencia en el dispositivo sin conexion.
- Uso de SentencePiece para la tokenizacion y de un lexico auxiliar para la sustituicion de segmentos cortos.
- No dispone de capacidades generativas abiertas (no hay chat, razonamiento, codigo, tool calling ni agentes).
- No incluye modo de razonamiento ni etiquetas think.
- No soporta entrada multimodal (voz, imagen) en este repositorio.
- Soporte multilingue amplio entre los 59 idiomas listados; la cobertura se organiza por pares idioma origen-ingles e ingles-idioma destino.

## Casos de uso

- Traduccion en el navegador sin red: integracion en un navegador o extension que descargue la pareja de ficheros correspondiente y traduzca paginas o selecciones de texto con el runtime Bergamot, manteniendo todo el proceso en el cliente.
- Privacidad en documentos sensibles: peritextos, correos o contratos que no pueden enviarse a un servicio en la nube, traducidos localmente con modelos de 22-38 MB por direccion.
- Aplicaciones de escritorio y herramientas de linea de comandos: utilidades que necesiten traducir texto de forma determinista y verificable, con comprobacion SHA-256 de modelos integrada en el propio programa.
- Traduccion offline en dispositivos con recursos limitados: portatiles, moviles o entornos embebidos donde no cabe un LLM y se requiere una huella de memoria reducida.
- Moderacion o indexacion multilingue: traduccion de contenidos de usuario a ingles antes de aplicar un pipeline de analisis o clasificacion.
- Publicacion de contenido multilingue: preparacion de versiones en varios idiomas de documentacion tecnica a partir del ingles, con control de licencias MPL-2.0.
- Sistemas de gestion documental: normalizacion de textos en 59 idiomas a un idioma pivot para su almacenamiento y busqueda.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: reducida, en el orden de los cientos de MB para una direccion (modelo de 22-38 MB), mas memoria de trabajo del runtime Bergamot; el repo completo ocupa 3,8 GB en disco.
- GPU: no requiere GPU dedicada; funciona en CPU y tambien en GPU consumer sin problemas por tamano.
- Cabe en cualquier GPU consumer (RTX 3050/4060 en adelante) y en versiones integradas, dado el reducido tamano por par de idiomas.
- Opciones de despliegue: runtime de Bergamot/Firefox Translations y las herramientas de Pwnger; no se documenta integrator oficial con vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|
| pwnger-translator | Marian/Bergamot seq2seq (copia de Firefox Translations) | 59 (bilingues con ingles) | MPL-2.0 | Hugging Face, GitHub (Pwnger) |
| Firefox Translations (Mozilla) | Marian/Bergamot seq2seq | Mismo conjunto de pares | MPL-2.0 | Repositorio original de Mozilla |
| NLLB-200 (Meta) | Seq2seq, 200 idiomas | 200 | CC-BY-NC 4.0 (no comercial) | Hugging Face |
| M2M-100 (Meta) | Seq2seq multilingue | 100 | MIT | Hugging Face |

La ventaja especifica de este repositorio frente a NLLB es la licencia MPL-2.0 (permitida para uso comercial) y la ligereza; NLLB cubre mas idiomas pero con pesos mucho mayores y una licencia no comercial.

## Limitaciones y advertencias

- No es un modelo generativo: no responde a instrucciones, no hace razonamiento ni tool calling, solo traduce texto.
- La cobertura se organiza por pares con el ingles; los pares directos entre dos idiomas no ingleses pueden requerir pivotar por el ingles.
- Al ser una copia sin cambios de los modelos de Mozilla, la calidad, sesgos y errores de traduccion heredan exactamente los del proyecto Firefox Translations.
- Riesgo de alucinacion limitado al dominio de traduccion, pero existen errores de traduccion (omisiones, terminologia, nombres propios) y el lexico auxiliar puede producir sustituciones inconsistentes.
- No hay informacion sobre longitud maxima de entrada; textos largos deberan segmentarse.
- La licencia MPL-2.0 es de fichero y permite uso comercial; requiere conservar avisos y cumplir condiciones de distribucion de modificaciones.
- Repositorio con 0 descargas y 0 likes en la fecha consultada; su mantenimiento y verificacion dependen del proyecto Pwnger.

## Enlaces

- [Hugging Face: pwn-all/pwnger-translator](https://huggingface.co/pwn-all/pwnger-translator)
- [Firefox Translations (Mozilla) en GitHub](https://github.com/mozilla/translations)
- [Pwnger en GitHub](https://github.com/Pwnger)
- [Listado de idiomas, tamanos y SHA-256 en Pwnger](https://github.com/Pwnger/core/blob/main/crates/translate/languages.txt)
