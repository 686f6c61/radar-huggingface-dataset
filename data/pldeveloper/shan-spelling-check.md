# pldeveloper/shan-spelling-check

## Resumen

Shan spelling check es un corrector ortografico para texto en shan (codigo de idioma `shn`), escrito en el bloque Unicode shan (U+1000–U+109F). Lo publica el usuario de Hugging Face `pldeveloper` y no es una red neuronal: combina la generacion de candidatos de SymSpell con un modelo de lenguaje de n-gramas de silabas KenLM y una busqueda en haz (beam search) sobre rutas de candidatos. El modelo resuelve un problema concreto: detectar y corregir erratas a nivel de silaba en shan, un idioma con muy pocos recursos y sin correctores ortograficos practicos.

El repositorio se publica en dos variantes: `final/`, un modelo de lenguaje de aproximadamente 272 MB entrenado con todas las frases disponibles de Wikipedia en shan, diccionarios, noticias y novelas, y `final_small/`, una version podada con cuantizacion de 8 bits de unos 16 MB pensada para despliegues con poca memoria. Ademas incluye el codigo fuente (`src/corrector.py` y `src/myseg.py`) para tokenizacion de silabas, normalizacion Unicode y correccion por CLI o API de Python.

El modelo de lenguaje se entreno sobre 9.260.584 tokens de silabas y el modelo `final` ocupa unos 0,3 GB en total en el repositorio. Esta publicado con 0 descargas y 0 likes en el momento de la consulta y sin licencia declarada, lo que condiciona su uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es una red neuronal: corrector basado en SymSpell (generacion de candidatos) y KenLM (modelo de lenguaje de n-gramas de silabas) con decodificacion por beam search |
| Parametros totales | no disponible (no aplica a SymSpell + KenLM) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de n-gramas de silabas, no se especifica el orden del modelo) |
| Tipos de cuantizacion | Version `final`: sin cuantizar (~272 MB). Version `final_small`: poda `0 0 1` y cuantizacion de 8 bits (~16 MB) |
| Idiomas soportados | Shan (`shn`), escritura shan en el bloque Unicode U+1000–U+109F |
| Licencia | no disponible |
| Formato de pesos | KenLM (`lm.bin`), lexico en texto (`syllable_freq.txt`) y parametros en JSON (`params.json`); no se distribuye en safetensors ni GGUF |

## Arquitectura y entrenamiento

El sistema no emplea un transformer ni pesos neuronales. Su arquitectura tiene dos fases: primero intersecta el texto en silabas con la libreria propia `myseg.py` (normalizacion Unicode shan, tokenizador de silabas y divisor de frases); despues genera candidatos de correccion con SymSpell (`max_dist_known=2`, `max_dist_oov=2`) empleando una distancia de edicion ponderada especifica para shan. En la segunda fase puntua las rutas de candidatos con un modelo de lenguaje KenLM a nivel de silaba y una penalizacion de canal ruidoso (alpha=4,5; beta=2,5; oov_beta=0,5; rare_freq=700; rare_beta=1,6) mediante busqueda en haz con `beam=8`. Las silabas conocidas pero poco atestiguadas se tratan como de baja confianza para poder corregir errores que producen palabras reales.

Los datos de entrenamiento incluyen el volcado de Wikipedia en shan (`shn_txt`), 19 ficheros de diccionarios shan en la raiz y cinco datasets de Hugging Face de noticias y novelas en shan: `NorHsangPha/shan-news-shanhumanrights_org`, `NorHsangPha/shan-news-shannews_org`, `NorHsangPha/shan-news-taifreedom_com`, `NorHsangPha/shan-news-ssppssa_org` y `NorHsangPha/shan-novel-tainovel_com`. El lexico de correccion combina silabas de Wikipedia, noticias y novelas mas silabas presentes solo en el diccionario atestiguadas al menos 50 veces. El modelo KenLM se entreno sobre 9.260.584 tokens de silabas. No se menciona RLHF, DPO ni ajuste por preferencias humanas (no aplica a este tipo de modelo). Como funcionalidad adicional, la API permite pasar el documento completo en el parametro `document=` para activar una proteccion de nombres repetidos en documentos largos.

## Capacidades

- Correccion ortografica de texto en shan a nivel de silaba, con normalizacion Unicode previa (bloque U+1000–U+109F).
- Segmentacion de texto shan en silabas y division en frases mediante `myseg.py`.
- Generacion de candidatos de correccion con distancia de edicion ponderada adaptada a la escritura shan.
- Decodificacion por beam search con modelo de lenguaje de n-gramas y penalizacion de canal ruidoso.
- Correccion de silabas poco atestiguadas que forman palabras reales (tratamiento de falsos positivos por frecuencia).
- Proteccion de nombres repetidos en documentos largos mediante el parametro `document=`.
- Salida de la lista de cambios realizados en cada correccion (`return_changes=True` en Python y traza `original -> replacement` por `stderr` en CLI).
- Entrada por argumentos de linea de comandos o por `stdin` (tuberias).
- No dispone de capacidades de generacion libre, razonamiento, codigo, matematicas, vision ni tool calling: solo corrige texto existente.
- Solo soporta shan (`shn`); no se declaran otros idiomas.

## Casos de uso

- Limpieza de corpus en shan: normalizar y corregir miles de frases de noticias o Wikipedia antes de entrenar modelos de lenguaje o sistemas de traduccion, aprovechando el modelo `final` y el procesado por `stdin` en tuberias.
- Edicion de contenido en linea: corregir articulos o noticias en shan en un CMS mediante la API de Python, con la lista de cambios devuelta por `return_changes=True` para que un revisor humano valide las sustituciones.
- Corrector ortografico integrado en editores: desplegar la variante `final_small` de 16 MB en un complemento de escritorio o servidor ligero donde el espacio de memoria es reducido y basta con latencia de milisegundos.
- Procesamiento de documentos largos: corregir novelas o informes completos pasando el texto en `document=` para activar la proteccion de nombres repetidos y evitar que se alteren nombres propios recurrentes.
- Preparacion de datos para OCR en shan: corregir errores de reconocimiento de caracteres en silabas, donde SymSpell cubre distancias de hasta 2 ediciones sobre el lexico atestiguado.
- Normalizacion de texto de usuario en aplicaciones de mensajeria o foros en shan, corrigiendo erratas antes de indexar o clasificar el texto.
- Sistema de sugerencias de correccion en busqueda: usar las rutas de candidatos y el lexico con frecuencias (`syllable_freq.txt`) para proponer alternativas a consultas mal escritas.

## Benchmarks y rendimiento

Precision de frase con errores sinteticos sobre conjuntos de retencion (`n=5000`, semilla de dev 13, semilla de test 99), evaluada con el modelo de dev:

| Conjunto de retencion | dev sent_acc | test sent_acc |
|---|---:|---:|
| Wikipedia | 0,768 | 0,768 |
| Dictionary | 0,800 | 0,800 |
| News | 0,834 | 0,843 |
| Novel | 0,860 | 0,861 |

Los conjuntos de retencion de novelas son pequenos (93 frases de dev y 79 de test elegibles), por lo que esas cifras tienen menos certeza. No se han publicado resultados de benchmarks en la informacion disponible para comparar con otros modelos de la misma categoria.

## Requisitos de hardware

- Inferencia en CPU: no se requiere GPU; el modelo KenLM y SymSpell se ejecutan en CPU. El repositorio ocupa 0,3 GB en disco con la variante `final` y aproximadamente 16 MB de modelo de lenguaje en `final_small`.
- VRAM estimada para inferencia: 0 GB (no usa GPU).
- GPU recomendadas: no aplica; no se documenta aceleracion por GPU.
- Cabe en GPU de consumidor: si, aunque no se aprovecha la GPU; basta CPU y memoria RAM suficiente para cargar el modelo (unos 272 MB de LM en `final`, unos 16 MB en `final_small`, mas el lexico).
- Opciones de despliegue: Python 3.12 con `symspellpy==6.10.2` y el paquete `kenlm` compilado; uso por CLI (`src/corrector.py`) o API de Python (`Corrector`). No se ofrece soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible (no se publican mediciones).

## Comparativa con modelos similares

No disponible. No se encontraron en la informacion proporcionada modelos comparables de correccion ortografica para shan con los que contrastar parametros, contexto, rendimiento, licencia y disponibilidad.

## Limitaciones y advertencias

- Licencia no declarada: no hay permiso explicito para uso comercial ni condiciones de redistribucion; debe consultarse al autor antes de integrarlo en produccion.
- No es un modelo generativo ni un LLM: no admite prompts, razonamiento, tool calling ni generacion de texto; solo corrige texto shan.
- El soporte se limita a shan (`shn`) en el bloque Unicode shan; el texto con otros scripts o idiomas no tiene cobertura.
- La evaluacion usa errores sinteticos; el rendimiento con erratas reales de usuarios puede diferir, y los datos de retencion de novelas son muy pequenos (93 y 79 frases).
- Las cifras de precision por frase (0,768–0,861) implican que entre el 14 % y el 23 % de las frases evaluadas no quedan perfectamente corregidas.
- La correccion a nivel de silaba puede alterar nombres propios o prestamos; la proteccion de nombres repetidos solo se activa si se pasa `document=`.
- Los parametros del decodificador estan fijados en `params.json` y calibrados sobre los datos del autor; pueden requerir ajustes en dominios muy distintos.
- Dependencia de una extension de KenLM compilada y de una version concreta de `symspellpy` (6.10.2) y Python 3.12; la instalacion en otros entornos implica compilar KenLM.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que la validacion comunitaria es practicamente inexistente.
- No se documenta el orden del modelo de n-gramas ni el tamanio exacto del vocabulario, lo que dificulta estimar la cobertura del lexico.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pldeveloper/shan-spelling-check
- Datasets citados en el entrenamiento:
  - https://huggingface.co/datasets/NorHsangPha/shan-news-shanhumanrights_org
  - https://huggingface.co/datasets/NorHsangPha/shan-news-shannews_org
  - https://huggingface.co/datasets/NorHsangPha/shan-news-taifreedom_com
  - https://huggingface.co/datasets/NorHsangPha/shan-news-ssppssa_org
  - https://huggingface.co/datasets/NorHsangPha/shan-novel-tainovel_com
- Librerias y componentes: https://pypi.org/project/symspellpy/ y https://github.com/kpu/kenlm
- No se proporcionaron papers, blogs, repositorios adicionales ni demos en la informacion disponible.
