# StafLoker/media-titles-transliterated-russian-detector

## Resumen

`media-titles-transliterated-russian-detector` es un clasificador de texto desarrollado por StafLoker que determina si un titulo corto escrito en letras latinas corresponde a ruso transliterado o a ingles. No es una red neuronal: consiste en dos tablas de recuentos de n-gramas de caracteres (orden 2 a 4) con suavizado add-alpha, una por idioma, y la decision se toma comparando las puntuaciones logarítmicas medias por caracter de ambas tablas.

El modelo resuelve un problema muy concreto de organizacion de bibliotecas multimedia: releases con titulos rusos romanizados (`Horoshij`, `Khoroshiy`, `Horoshii`) que conviven con titulos en ingles (`The Accountant`) y que los metadatos automaticos confunden. Se integra en JFMO (jellyfin-format-media-organizer) para renombrar y clasificar ficheros.

Su relevancia practica esta en la eficiencia: 695.445 entradas, 1,5 MB de pesos, cero dependencias para puntuar y una accuracy declarada del 98,92% en el split de test del dataset `StafLoker/media-titles-ru-en` con ortografia de pasaporte. Es un modelo publicado el 28 de diciembre de 2026, con 0 descargas y 0 likes en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tablas de recuentos de n-gramas de caracteres (contexto de 4 caracteres, orden 2 a 4); sin red neuronal |
| Parametros totales | No aplica en el sentido habitual: 695.445 entradas de recuento en dos tablas (ruso e ingles), 1,5 MB en disco |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No aplica: ventana fija de 4 caracteres previos por caracter evaluado |
| Tipos de cuantizacion | No disponible (los pesos son enteros varint sin signo comprimidos con gzip, no cuantizacion de red) |
| Idiomas soportados | ruso (transliterado a alfabeto latino) e ingles |
| Licencia | other (la licencia restringe el uso a no comercial segun el dataset de origen) |
| Formato de pesos | `weights/ru.bin.gz` y `weights/en.bin.gz`, secuencias de varints sin signo (longitud de contexto, contexto, numero de entradas y pares caracter/recuento) |

## Arquitectura y entrenamiento

El modelo es un clasificador generativo de n-gramas de caracteres sin componente neuronal. Para puntuar un titulo se pasa a minusculas, se anteponen 4 espacios y se anade 1 espacio al final; para cada caracter se calcula `log((count + 0.1) / (total + 0.1 * 100))` con el contexto de los 4 caracteres anteriores y se promedia la puntuacion. Gana el idioma con la puntuacion media mas alta. El suavizado es add-alpha con alpha 0.1 sobre un alfabeto de 100 simbolos. El metodo `margin()` devuelve la diferencia de puntuaciones (un valor negativo como -2.53 indica ingles).

El entrenamiento se realizo sobre el split de train del dataset `StafLoker/media-titles-ru-en` (392.050 titulos). Cada titulo ruso se escribio de tres formas distintas para cubrir variantes de transliteracion: `ja`/`ya`, `sch`/`shch` y `j`/`y`. Los hiperparametros se eligieron en validacion barriendo orden de 2 a 4, alpha de 0.01 a 1 y recuento minimo de 1 a 3. No hay fase de RLHF, DPO ni ajuste por instrucciones: el "entrenamiento" es un conteo de frecuencias.

## Capacidades

- Clasificacion binaria ruso transliterado frente a ingles para titulos cortos de medios.
- Puntuacion por margen (`margin()`), que expone la confianza de la decision y permite aplicar umbrales.
- Robustez ante tres convenciones de transliteracion (ISO, pasaporte y "scene", habitual en nombres de releases).
- Funcionamiento sin dependencias en tiempo de puntuacion, apto para entornos embebidos.
- No soporta generacion de texto, razonamiento, codigo, matematicas ni vision.
- No soporta tool calling, function calling ni flujos de agentes.
- No dispone de modo thinking, audio ni capacidades multimodales.
- Cobertura linguistica limitada a ruso transliterado e ingles; cualquier otro idioma queda fuera del ambito declarado.

## Casos de uso

- Organizacion de bibliotecas multimedia (Jellyfin y similares): JFMO usa el detector para decidir si un titulo de fichero debe tratarse como ruso romanizado antes de renombrarlo o asignarle metadatos; el margen permite marcar casos dudosos para revision manual.
- Clasificacion previa al scraping de metadatos: en un pipeline de agregacion de fichas de peliculas o series, el detector separa los titulos romanizados de los ingleses para consultar la API correcta y reducir falsos positivos en las busquedas.
- Limpieza de catalogos heredados: sobre un listado de miles de titulos sin idioma declarado, puntuar cada entrada con `margin()` y reordenar por confianza para corregir etiquetas en lotes.
- Normalizacion de nombres de release: los grupos de escena escriben los titulos rusos de forma heterogenea; el modelo reconoce igual de bien `Horoshij`, `Khoroshiy` y `Horoshii` y puede alimentar una regla de conversion a una ortografia canonica.
- Filtrado en buscadores o indices: para un indice sobre titulos de medios, etiquetar automaticamente las entradas rusas romanizadas y ofrecer facetas de idioma sin coste de inferencia apreciable (1,5 MB, sin GPU).
- Deteccion de idioma en formularios o titulares muy cortos: donde los detectores estadisticos basados en palabras fallan por falta de tokens, un modelo de n-gramas de caracteres con contexto de 4 caracteres mantiene la precision en cadenas de pocos caracteres.
- Validacion de datos en procesos ETL: comprobar que las etiquetas de idioma de un dataset de titulos coinciden con el contenido antes de cargarlo en un almacen.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index y en la model card (no verificados por terceros). En todos los casos se evalua sobre el mismo conjunto de titulos de test de `StafLoker/media-titles-ru-en`, escribiendo los rusos en latin de tres maneras distintas.

| Metrica | n-gram v1 | n-gram v2 (este modelo) |
|---|---|---|
| Test, ortografia ISO (`Horoshij`) | 97,90% | 99,05% |
| Test, ortografia de pasaporte (`Khoroshiy`) | 96,54% | 98,92% |
| Test, ortografia de escena (`Horoshii`) | 95,78% | 98,84% |

El valor registrado en el model-index para el split de test con ortografia de pasaporte es accuracy 0,9892 (98,92%). Segun la model card, en el split de test y en las tres ortografias, la precision y el recall estan entre 98,7% y 99,4% para ambos idiomas. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) por no ser aplicables a esta tarea.

## Requisitos de hardware

- VRAM estimada para inferencia: practicamente nula; no requiere GPU. El conjunto de pesos ocupa 1,5 MB comprimido y se carga en memoria RAM.
- GPU recomendadas: no aplica; el modelo puede ejecutarse en CPU.
- Cabe en cualquier GPU consumer (RTX 4090, RTX 3060, incluso iGPU) y en dispositivos sin GPU.
- Opciones de despliegue: importacion directa del modulo `tools/detector.py` tras `snapshot_download` de `huggingface_hub`; no se declara soporte para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo transformer con pesos en safetensors o GGUF.
- Latencia y throughput estimados: no disponibles. Al ser un recorrido de caracteres con dos busquedas en tabla por caracter, la latencia por titulo es del orden de microsegundos en CPU, pero el autor no publica mediciones.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables publicados en la informacion proporcionada. La unica referencia interna es la version anterior del propio detector (n-gram v1), que puede verse en la tabla de benchmarks. Frente a detectores de idioma generalistas (fastText, CLD3, langdetect) no hay comparaciones declaradas por el autor.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| media-titles-transliterated-russian-detector (n-gram v2) | 695.445 entradas, 1,5 MB | 4 caracteres | 98,92% en test con ortografia de pasaporte (autor) | other, uso no comercial | Hugging Face |
| n-gram v1 (JFMO anterior) | no disponible | 4 caracteres | 96,54% en test con ortografia de pasaporte (autor) | no disponible | GitHub de JFMO |
| Otros detectores de idioma | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Titulos muy cortos y palabras compartidas o ambiguas entre ambos idiomas (`Loki`, `Solaris`) siguen siendo indistinguibles para el modelo.
- El split de test es mas facil que los datos reales: las filas en las que un modelo fallaba fueron revisadas y las etiquetadas erroneamente se eliminaron, por lo que el 98,92% puede sobreestimar la precision en produccion.
- La licencia `other` remite al dataset `StafLoker/media-titles-ru-en`, cuyo uso es no comercial; cualquier uso comercial del detector queda sujeto a esa restriccion.
- Solo cubre ruso transliterado e ingles; entradas en otros idiomas o ruso en cirilico no estan contempladas.
- La decision depende de un umbral implicito (empate a puntuaciones); en margenes cercanos a cero la clasificacion es inestable y conviene derivar a revision.
- La model card no documenta sesgos demograficos ni realiza una evaluacion de robustez frente a entradas adversarias o ruido tipografico.
- El model-index marca los resultados como no verificados (`verified: false`): son cifras declaradas por el autor.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe evidencia de uso en produccion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/StafLoker/media-titles-transliterated-russian-detector
- Dataset de entrenamiento: https://huggingface.co/datasets/StafLoker/media-titles-ru-en
- JFMO (jellyfin-format-media-organizer): https://github.com/StafLoker/jellyfin-format-media-organizer
- Modelo anterior de JFMO (n-gram v1): https://github.com/StafLoker/jellyfin-format-media-organizer/tree/v3.0.1/src/jfmo/transliteration/models
- Dataset anterior en Kaggle (media-transliterated v1): https://www.kaggle.com/datasets/stafloker/media-transliterated
- Perfil del autor: https://stafloker.name
- Perfil de GitHub del autor: https://github.com/StafLoker
