# RahmatullohToirov/uzbek-apostrophe-restorer

## Resumen

Uzbek Apostrophe Restorer es un modelo de correccion ortografica para uzbek en alfabeto latino, desarrollado por RahmatullohToirov y publicado en Hugging Face. Su tarea es insertar los signos de apostrofe que el uzbeko requiere (`ʻ`, U+02BB, tras las letras o y g; `ʼ`, U+02BC, en el resto de posiciones), que habitualmente se omiten al escribir en teclados o interfaces que no los incluyen. El modelo transforma, por ejemplo, `Oqish uchun toliq grant` en `Oʻqish uchun toʻliq grant`.

Se trata de un modelo muy pequeno (262.144 parametros segun los metadatos del Hub) pensado para ejecutarse en CPU con NumPy y Safetensors, con un peso de aproximadamente 1 MiB. No es un modelo generativo ni un transformer de gran escala: es un restaurador de marcas tipograficas que opera palabra a palabra, sin contexto de frase, y que se apoya en patrones de caracteres para proponer la posicion de los apostrofes. Su relevancia practica esta en la normalizacion de texto uzbeko para busqueda y recuperacion de informacion, donde la ausencia de estos signos degrada la coincidencia lexica.

El modelo se distribuye bajo licencia CC BY-SA 4.0 y esta especializado exclusivamente en uzbeko (codigo `uz`), entrenado a partir de datos de `wikimedia/wikipedia`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de patrones de caracteres con pesos en NumPy/Safetensors (no es un transformer; arquitectura exacta no disponible) |
| Parametros totales | 262.144 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica: procesa palabra a palabra, sin contexto de frase |
| Tipos de cuantizacion | No disponible (pesos nativos en safetensors, ~1 MiB) |
| Idiomas soportados | Uzbeko (`uz`) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | Safetensors (inferencia con NumPy) |

## Arquitectura y entrenamiento

El modelo no emplea una arquitectura transformer ni un modelo de lenguaje convencional. Segun la model card, se trata de un restaurador de marcas que examina patrones de caracteres dentro de cada palabra y decide donde insertar `ʻ` (U+02BB) y `ʼ` (U+02BC). Los pesos ocupan aproximadamente 1 MiB y la inferencia se realiza integramente en CPU mediante NumPy y Safetensors, sin envio de texto a ningun servidor.

El entrenamiento se realizo sobre datos derivados de `wikimedia/wikipedia`. El autor reporta un ajuste de 160 pasos y una comparacion entre un modelo "short" (patrones de hasta tres caracteres) y un modelo "full" (patrones mas largos). Los patrones mas largos mejoraron de forma sustancial la recuperacion en palabras no vistas: en la porcion de tokens no vistos de Uzbek-UT, el modelo completo alcanzo 75,6% de F1 frente al 63,9% del modelo limitado a tres caracteres (diferencia de 11,6 puntos porcentuales, intervalo de confianza del 95% de 6,0 a 17,4, con 5.000 muestras bootstrap). No se menciona uso de RLHF ni DPO.

El modelo aplica reglas de filtrado previas: omite palabras completamente en mayusculas, tokens que ya contienen una marca reconocida, palabras fuera del rango de 2 a 32 letras latinas basicas, y patrones simples de direcciones web y correos electronicos. Conserva las letras existentes, las mayusculas y los espacios.

## Capacidades

- Insercion de apostrofes uzbekos (`ʻ` tras o y g; `ʼ` en el resto de posiciones) en texto en alfabeto latino.
- Normalizacion ortografica de palabras individuales, sin analisis de contexto.
- Recuperacion de marcas en palabras no vistas durante el entrenamiento mediante patrones de caracteres.
- Preservacion de mayusculas, espaciado y letras originales.
- Filtrado automatico de tokens no elegibles (mayusculas completas, marcas ya presentes, longitudes fuera de rango, URLs y correos).
- Inferencia local en CPU sin dependencias de servidor.
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision, tool calling ni agentes.
- No identifica el idioma de entrada ni repara palabras parcialmente marcadas.
- No resuelve nombres ambiguos ni entradas multilingues.

## Casos de uso

- Normalizacion de consultas de busqueda en uzbeko: antes de indexar o consultar un corpus, el modelo restaura los apostrofes omitidos, lo que mejora la coincidencia lexica. En el experimento del autor con 96 consultas sinteticas, reparo 69 de las 74 consultas alteradas y dejo intactas las 96 originales.
- Recuperacion de informacion con E5 multilingue: en el experimento con 72 pasajes y `multilingual-e5-small` int8, la reparacion elevo el nDCG@10 medio de 0,8004 (texto sin marcas) a 0,8332 (texto reparado) en pasajes en uzbeko latino, igualando el resultado del texto original.
- Limpieza de corpus para entrenamiento o analisis: permite homogeneizar texto uzbeko procedente de fuentes diversas antes de construir datasets o indices, reduciendo variantes ortograficas de una misma palabra.
- Preprocesado en pipelines de motores de busqueda: puede insertarse como paso previo a BM25 o a indices invertidos para aumentar el recall en consultas escritas sin apostrofes.
- Correccion asistida en interfaces de usuario: el autor propone mostrar la sugerencia junto a la consulta original, de modo que el usuario decida si acepta la normalizacion, especialmente en nombres propios, citas e identificadores.
- Procesamiento por lotes en entornos sin GPU: al ocupar ~1 MiB y ejecutarse con NumPy, es viable en servidores modestos, contenedores o entornos de CI para normalizar grandes volumenes de texto uzbeko.
- Deteccion de ambiguedades lexicas: el modelo distingue palabras que cambian de significado segun la marca, como `sher` ("leon") frente a `sheʼr` ("poema"), aunque la model card advierte que propone `sheʼr` en ambos contextos porque solo ve la palabra.

## Benchmarks y rendimiento

Resultados de recuperacion de marcas reportados por el autor (F1 sobre posiciones de marca; los tokens "unseen" son palabras cuya forma sin marcas no estaba en el vocabulario de ajuste):

| Test | Tokens elegibles | Diccionario F1 | Modelo short F1 | Modelo full F1 | Tokens unseen | Full F1 en unseen |
|---|---:|---:|---:|---:|---:|---:|
| Uzbek-UT | 4.964 | 83,5% | 79,8% | 92,7% | 1.168 | 75,6% |
| Uzbek-UzUDT | 1.693 | 80,4% | 80,9% | 90,7% | 493 | 74,1% |
| Uzbek-TueCL | 739 | 78,3% | 76,8% | 94,8% | 259 | 88,1% |

Metricas adicionales en Uzbek-UT: 648 de 674 marcas insertadas coincidieron con las 724 marcas de referencia, con precision del 96,1% y recall del 89,5%. En 4.266 tokens sin marca, 20 recibieron marcas no deseadas. Al ejecutar la interfaz completa sobre texto intacto, modifico 18 de 500 frases de Uzbek-UT, 19 de 201 de UzUDT y ninguna de 148 de TueCL.

Resultados de busqueda (nDCG@10 medio, con `multilingual-e5-small` int8 y 72 pasajes fijos):

| Idioma del pasaje E5 | Sin marcas | Diccionario | Modelo | Original | Diferencia modelo menos sin marcas (IC 95%) |
|---|---:|---:|---:|---:|---|
| Uzbeko latino | 0,8004 | 0,8249 | 0,8332 | 0,8332 | +0,0328 [+0,0127, +0,0559] |
| Ingles | 0,7579 | 0,7628 | 0,7563 | 0,7602 | −0,0016 [−0,0228, +0,0201] |

El autor senala que trigram BM25 obtuvo 0,9588 en pasajes uzbekos incluso con marcas ausentes, y que los resultados en ingles no ofrecen evidencia clara para activar la correccion automatica.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; los pesos ocupan aproximadamente 1 MiB y la inferencia se ejecuta en CPU con NumPy.
- GPU recomendadas: no aplica; el modelo no esta disenado para aceleracion GPU.
- Cabe en cualquier equipo: cualquier CPU capaz de ejecutar Python 3.11 y NumPy.
- Opciones de despliegue: script local `restore.py` incluido en el repositorio, con dependencias en `requirements.txt`; descarga mediante la CLI de Hugging Face (`hf download`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Enfoque | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Uzbek Apostrophe Restorer | 262.144 | Restauracion de apostrofes por patrones de caracteres | Uzbeko | CC BY-SA 4.0 | Hugging Face |
| Diccionario de ortografia uzbeko (baseline del autor) | No aplica | Copia directa desde diccionario | Uzbeko | No disponible | Referencia interna del experimento |
| `multilingual-e5-small` int8 | No disponible | Modelo de embeddings multilingue (usado como recuperador en el experimento) | Multilingue | No disponible | Hugging Face (Xenova) |

No se han identificado en la informacion disponible otros modelos dedicados especificamente a la restauracion de apostrofes en uzbeko. El diccionario de ortografia y `multilingual-e5-small` no son alternativas equivalentes, sino componentes comparados o utilizados en los experimentos del autor.

## Limitaciones y advertencias

- El modelo procesa palabra a palabra y no dispone de contexto de frase, por lo que no puede desambiguar palabras como `sher` frente a `sheʼr`: propone `sheʼr` en ambos casos.
- No identifica el idioma de entrada; aplicar el modelo a texto que no sea uzbeko puede introducir marcas incorrectas.
- No repara palabras parcialmente marcadas ni resuelve nombres propios ambiguos.
- Omite palabras completamente en mayusculas, tokens con marcas ya reconocidas y palabras fuera de 2 a 32 letras latinas basicas.
- En texto intacto, introduce cambios no deseados: 18 de 500 frases en Uzbek-UT y 19 de 201 en UzUDT.
- En tokens sin marca, se observaron 20 inserciones no deseadas sobre 4.266 tokens en Uzbek-UT.
- El rendimiento en palabras no vistas es inferior al de palabras conocidas (75,6% F1 en Uzbek-UT frente al 92,7% global).
- Los resultados de busqueda en pasajes en ingles no muestran mejora significativa, e incluso ligeras perdidas; no hay evidencia clara para activar la correccion automatica en ese escenario.
- La licencia CC BY-SA 4.0 impone atribucion y compartir bajo la misma licencia; conviene revisar las implicaciones para uso comercial y productos derivados.
- El autor recomienda conservar el texto original, especialmente en nombres, citas, identificadores y entradas multilingues.
- La revision bilingue independiente de los juicios del piloto de recuperacion esta pendiente, y las eliminaciones simuladas pueden diferir de la escritura real.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, y el repositorio figura con un tamano de 0,0 GB en los metadatos del Hub.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RahmatullohToirov/uzbek-apostrophe-restorer
- Dataset de referencia: https://huggingface.co/datasets/wikimedia/wikipedia
- Dataset del piloto de recuperacion: https://huggingface.co/datasets/RahmatullohToirov/uzbek-english-scholarship-retrieval/tree/ac88f4cdad3aadd8d684d88f223e380abdb8a74b
- Modelo de embeddings usado en el experimento: https://huggingface.co/Xenova/multilingual-e5-small/tree/761b726dd34fb83930e26aab4e9ac3899aa1fa78
- Archivos referenciados en la model card (rutas relativas al repositorio): `PROTOCOL.md`, `spelling.json`, `transfer.json`, `LICENSE.md`, `REPRODUCE.md`, `diagnostics.json`, `transfer.tsv`, `repair.svg`, `restore.py`, `requirements.txt`.
