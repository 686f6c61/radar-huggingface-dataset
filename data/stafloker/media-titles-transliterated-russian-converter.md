# StafLoker/media-titles-transliterated-russian-converter

## Resumen

`media-titles-transliterated-russian-converter` es un modelo de transliteración de latín a cirílico desarrollado por el usuario StafLoker, diseñado para reconstruir títulos rusos escritos en letras latinas (por ejemplo, nombres de releases de medios como `Bolshaya farma` o `Podslushano v Rybinske`) y devolverlos en cirílico correcto (`Большая фарма`, `Подслушано в Рыбинске`). No es una red neuronal: es una tabla de costes de n-gramas de caracteres (hasta orden 7) con 195.762 entradas, un tamaño de 298 KB y sin dependencias externas para la conversión.

El modelo resuelve un problema concreto del ecosistema JFMO (Jellyfin Format Media Organizer): los títulos rusos de películas y series llegan en transliteraciones heterogéneas (pasaporte, escena, ISO) y hay que normalizarlos para organizar la biblioteca multimèdia. El autor lo plantea como un conversor complementario al detector de títulos rusos transliterados del mismo proyecto, ya que no identifica el idioma por sí mismo.

Su relevancia actual radica en la eficiencia: consigue un 94,8 % de títulos exactos en el conjunto de test con un artefacto de menos de 300 KB y un coste de inferencia de unos 0,1 ms por título en Python sobre Apple silicon, lo que lo hace viable en entornos domésticos y pipelines ligeros sin GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tabla de costes de n-gramas de caracteres (hasta orden 7), con stupid backoff y busqueda beam de ancho 4 |
| Parametros totales | No es una red neuronal; 195.762 entradas en la tabla de costes |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible (opera por palabra, con contexto de hasta 6 letras anteriores en los n-gramas) |
| Tipos de cuantizacion | No aplica (artefacto de 298 KB sin pesos cuantizables) |
| Idiomas soportados | Ruso (entrada transliterada en latín, salida en cirílico) |
| Licencia | other |
| Formato de pesos | No disponible (ficheros propios del repositorio bajo `weights/`, cargados por un `Converter` en `tools/converter.py`) |

## Arquitectura y entrenamiento

El modelo no es un transformer ni una red neuronal: consiste en una única tabla de costes de n-gramas de caracteres hasta orden 7. Para convertir una palabra latina, se recorre letra a letra manteniendo las 4 opciones de inicio cirílico más baratas en cada posición (beam de ancho 4) y se devuelve la palabra de menor coste; los empates se resuelven por orden alfabético. El coste de una letra dado el contexto de las 6 letras anteriores se consulta en la tabla; si el n-grama no existe, se elimina la primera letra a un coste de 4 (stupid backoff). Cada coste se calcula como `-ln(probabilidad) / 0.25`, redondeado.

El entrenamiento se realizó sobre los títulos rusos del split de train del dataset `StafLoker/media-titles-ru-en` (195.959 títulos). Se contaron palabras en cirílico por ocurrencia, tratando `ё` como `е`. El orden (4 a 7), la poda (0 a 25) y el ancho de beam (1 a 32) se eligieron sobre el split de validación; se podaron los n-gramas cuyo coste era aproximadamente el que daría el backoff y se seleccionó el fichero más pequeño dentro de 1 punto del mejor resultado de títulos exactos. El repositorio incluye gráficos de precisión frente a tamaño y de precisión y tiempo frente a ancho de beam.

## Capacidades

- Transliteración de latín a cirílico de palabras y títulos rusos cortos, con reconstrucción de lecturas ambiguas (`sh` como ш o como с+х, signo blando normalmente no escrito).
- Conservación de mayúsculas, dígitos, puntuación y guiones.
- Tratamiento de numerales romanos: `I`, `V` y `X` mayúsculas se mantienen, salvo una `I` o `V` suelta seguida de otra palabra, que se interpreta como и o в (`Voyna I Mir`).
- Conversión sin dependencias externas en el paso de transliteración (solo `huggingface_hub` para descargar el repositorio).
- No incluye detección de idioma: requiere que la entrada sea efectivamente un título ruso transliterado (por ejemplo, filtrado previamente con el detector del mismo autor).
- No soporta tool calling, agentes, razonamiento multi paso, visión, audio ni modo de pensamiento.

## Casos de uso

- Organización de bibliotecas multimedia en Jellyfin: integrado en JFMO para normalizar títulos de películas y series que llegan en transliteración de escena o de pasaporte y devolverlos en cirílico antes de renombrar ficheros o carpetas.
- Normalización previa a la búsqueda en catálogos: convertir títulos latinos de releases a cirílico para consultar bases de datos o APIs de metadatos en ruso con la grafía correcta.
- Limpieza de metadatos en pipelines de ingestión: procesar lotes de nombres de fichero con un coste de unos 0,1 ms por título, lo que permite recorrer bibliotecas de decenas de miles de entradas en pocos segundos.
- Deduplicación de entradas: unificar variantes como `Khoroshiy`, `Horoshii` y `Horoshij` en una única forma cirílica antes de comparar títulos.
- Etiquetado y clasificación de contenido: generar etiquetas en cirílico para alimentar índices o sistemas de recomendación que operan sobre texto ruso.
- Despliegue en entornos sin GPU: al ocupar 298 KB y no requerir dependencias, puede ejecutarse en Raspberry Pi, contenedores mínimos o funciones serverless junto a servicios de gestión de medios.
- Herramientas de línea de comandos para usuarios: conversión interactiva o por lotes de listados de títulos exportados desde gestores de descargas.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el split de test del dataset `StafLoker/media-titles-ru-en`, con títulos rusos transliterados por regla según tres esquemas (pasaporte, escena e ISO, la columna del dataset). Los datos están marcados como no verificados (`verified: false`).

| Metrica (pasaporte y escena, media) | rules | dictionary + rules | n-gram |
|---|---|---|---|
| Títulos exactos | 58,8 % | 87,7 % | 94,8 % |
| Palabras exactas | 82,1 % | 95,4 % | 98,1 % |
| Palabras no vistas | 76,5 % | 76,2 % | 89,2 % |

| Títulos exactos por esquema | rules | dictionary + rules | n-gram |
|---|---|---|---|
| Test, pasaporte | 66,4 % | 89,5 % | 94,9 % |
| Test, escena | 51,1 % | 85,8 % | 94,6 % |
| Test, ISO (no ajustado) | 89,7 % | 92,0 % | 96,6 % |

El valor registrado en el `model-index` (accuracy 0,9494 en títulos exactos) coincide con el 94,9 % del esquema de pasaporte. `rules` asigna una lectura fija a cada fragmento latino; `dictionary + rules` busca primero la palabra en un diccionario de palabras de train con letras que las reglas no pueden adivinar; ambos segmentan los títulos igual que el conversor.

## Requisitos de hardware

- VRAM: no aplica; el modelo no usa GPU.
- GPU recomendadas: ninguna.
- Cabe en cualquier CPU, incluidos dispositivos de gama baja (Raspberry Pi, mini PC, contenedores).
- Opciones de despliegue: uso directo en Python mediante `huggingface_hub.snapshot_download` y la clase `Converter` del repositorio; no hay integración documentada con vLLM, llama.cpp, Ollama ni TGI.
- Latencia: aproximadamente 0,1 ms por título en Python sobre Apple silicon (según el autor).
- Throughput: no disponible de forma explícita; por el coste por título puede estimarse del orden de miles de títulos por segundo en un solo hilo, aunque no se publica una medición.

## Comparativa con modelos similares

No se dispone de modelos comparables documentados en la información proporcionada. Los enfoques alternativos descritos en la propia model card son `rules` (cada fragmento latino tiene una lectura fija) y `dictionary + rules` (búsqueda en diccionario de palabras de train con letras ambiguas más reglas), ambos evaluados en el mismo conjunto de test:

| Metodo | Títulos exactos (media pasaporte y escena) | Palabras exactas | Palabras no vistas |
|---|---|---|---|
| rules | 58,8 % | 82,1 % | 76,5 % |
| dictionary + rules | 87,7 % | 95,4 % | 76,2 % |
| n-gram (este modelo) | 94,8 % | 98,1 % | 89,2 % |

No disponible otros modelos de transliteración rusos comparables en la información suministrada.

## Limitaciones y advertencias

- El texto latino de la evaluación se genera por regla, no proviene de nombres reales de releases, que mezclan esquemas y omiten letras; las cifras corresponden a grafías limpias.
- Una palabra con dos lecturas válidas se decide sin mirar las palabras vecinas: `Moi` se convierte en «Мой», no en «Мои».
- La salida escribe `е` en lugar de `ё`.
- Una comilla de cierre inmediatamente posterior a una consonante se interpreta como signo blando.
- No detecta el idioma: si se le pasa un título que no es ruso transliterado, producirá una salida posiblemente incorrecta. Debe combinarse con el detector del mismo autor.
- Licencia marcada como `other` sin texto de términos en la información disponible: conviene revisar el repositorio antes de usarlo comercialmente.
- Cualquier uso con títulos en otros idiomas o transliteraciones no rusas está fuera del ámbito previsto.
- Los resultados de benchmarks son declarados por el autor y figuran como no verificados.

## Enlaces

- Repositorio de Hugging Face: https://huggingface.co/StafLoker/media-titles-transliterated-russian-converter
- Dataset de entrenamiento: https://huggingface.co/datasets/StafLoker/media-titles-ru-en
- Detector de títulos rusos transliterados: https://huggingface.co/StafLoker/media-titles-transliterated-russian-detector
- Proyecto JFMO: https://github.com/StafLoker/jellyfin-format-media-organizer
