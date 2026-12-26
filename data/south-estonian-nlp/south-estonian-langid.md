# south-estonian-nlp/south-estonian-langid

## Resumen

South Estonian language identification es un clasificador de idioma de 3,6 MB desarrollado por el usuario south-estonian-nlp (autor de la cita: Leo-Martin Pala) que distingue el estonio de sus variedades del sur (Võro, Seto, Mulgi, entre otras) y de 14 idiomas adicionales. A diferencia de los detectores de idioma convencionales, que agrupan todo el estonio bajo una única etiqueta `et`, este modelo separa variedades regionales con poco volumen de texto y marca qué fragmento de la entrada corresponde a cada idioma.

El modelo es relevante porque el estonio del sur tiene pocos recursos y los traductores automáticos y sistemas de atención al público suelen asignarle la variedad estándar, degradando la calidad. El modelo está pensado para integrarse en flujos de decisión (la función `choose` indica si usar el idioma, la variedad más cercana, preguntar al usuario o declararlo no soportado) y se ejecuta en el navegador sin dependencias.

La arquitectura no está detallada en la model card: se describe únicamente como un modelo entrenado desde cero, con pesos en un fichero `model.bin` de 3,6 MB y configuración en `config.json`. El pipeline declarado en Hugging Face es `text-classification` y la licencia es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo entrenado desde cero; la model card no especifica transformer, CNN ni otra familia) |
| Parametros totales | No disponible (tamano del artefacto: 3,6 MB) |
| Parametros activos | No disponible (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (formato binario propio, `model.bin`; no se documentan cuantizaciones GGUF ni GPTQ) |
| Idiomas soportados | 24 etiquetas: et, vro, seto, mulgi, tartu, lutsi, leivu, kraasna, old_south_estonian, en, fi, de, ru, ar, zh, es, lv, lt, no, fr, sv, uk, hu y other |
| Licencia | Apache-2.0 |
| Formato de pesos | `model.bin` binario propio + `config.json`; no se ofrecen safetensors ni GGUF |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna: no indica si se trata de una red neuronal (transformer, CNN, clasificador lineal sobre n-gramas) ni el numero de capas, dimensiones o vocabulario. El unico dato estructural es el tamano del fichero de pesos (3,6 MB) y que la inferencia se realiza mediante una funcion `langid(model, config).identify(texto)` en JavaScript, lo que sugiere un modelo compacto ejecutable en el navegador, aunque la implementacion concreta no se documenta.

El entrenamiento se realizo desde cero con periodicos, Wikipedia, textos de folclore, dialectales y diccionarios, el Corpus Nacional del Estonio y Tatoeba (CC BY 2.0 FR). Las etiquetas de los textos en estonio del sur fueron asignadas por un modelo de lenguaje. Se excluyeron las fuentes no comerciales, pero muchos textos no tienen licencia declarada. No se menciona el numero de tokens de entrenamiento ni el uso de RLHF o DPO.

## Capacidades

- Identificacion de idioma con ranking de probabilidades por etiqueta (por ejemplo, `[['vro', 0.91], ['tartu', 0.05], ...]`).
- Deteccion de fragmentos multilingues dentro de un texto: devuelve `spans` con posiciones de inicio, fin y etiqueta de idioma.
- Distincion especifica entre estonio estandar (`et`) y variedades del sur: Võro (`vro`), Seto (`seto`), Mulgi (`mulgi`), Tartu (`tartu`), Lutsi (`lutsi`), Leivu (`leivu`), Kraasna (`kraasna`) y estonio del sur antiguo (`old_south_estonian`).
- Cobertura de 14 idiomas adicionales: en, fi, de, ru, ar, zh, es, lv, lt, no, fr, sv, uk, hu, mas una etiqueta `other` para el resto.
- Funcion de decision `choose(ranked)` orientada a pipelines de traduccion: usar el idioma, usar la variedad soportada mas cercana, preguntar al usuario o indicar que el idioma no esta soportado.
- Ejecucion en navegador sin dependencias externas: basta con cargar `model.bin` y `config.json`.
- No dispone de generacion de texto, razonamiento, codigo, tool calling ni capacidades de agente: es exclusivamente un clasificador.

## Casos de uso

- Enrutado de traduccion automatica: antes de invocar un motor de traduccion, el sistema identifica si la entrada es estonio estandar o una variedad del sur y aplica el modelo adecuado o la politica de fallback usando `choose`. Es adecuado porque el modelo separa variedades que los detectores convencionales confunden con `et`.
- Preprocesado de corpus linguisticos: clasificar documentos de archivo, periodicos regionales o folclore para etiquetar automaticamente el idioma por fragmento (`spans`) en un pipeline de indexacion o anotacion.
- Moderacion y segmentacion de contenido multilingue: detectar en un texto los tramos en otro idioma (ruso, finlandes, ingles, letón, etc.) para aplicar reglas por idioma o separar contenido antes de procesarlo.
- Atencion al usuario en servicios publicos de Estonia del sur: clasificar los mensajes entrantes para redirigirlos al traductor o al agente con la variedad correcta, dado que Tartu, Võro y Seto tienen comunidad de hablantes activa.
- Validacion de modelos y datasets: usar el detector como linea base para auditar si un corpus supuestamente en `et` contiene realmente muestras en variedades del sur, con umbral de confianza.
- Despliegue en cliente web: integrar el detector en una aplicacion de navegador (formularios, editores, chats) sin servidor, gracias al tamano de 3,6 MB y a la ausencia de dependencias.
- Investigacion sociolinguistica: medir la proporcion de variedades del sur en conjuntos de textos digitalizados y documentar la vitalidad de hablas minoritarias.

## Benchmarks y rendimiento

| Prueba | Resultado |
|---|---:|
| 748 frases etiquetadas por humanos, todas las etiquetas | 74,5% aciertos |
| Las 541 frases en estonio, Võro, Seto o Mulgi | 79,9% aciertos |
| Las mismas 541 frases, etiqueta correcta en el top 2 | 89,3% |
| 753 frases FLORES en estonio, Võro e ingles | 99,7% aciertos |
| 5.938 frases de Tatoeba en otros idiomas | 98,7% aciertos |
| Confianza >= 80% | responde en el 54% de las 541 frases; 97% de esas respuestas son correctas |

No se han publicado comparaciones con otros detectores de idioma (como fastText, CLD3 o los detectores de librerias de NLP) en la informacion disponible.

## Requisitos de hardware

- Inferencia en CPU: el artefacto pesa 3,6 MB y el modelo funciona en JavaScript en el navegador, por lo que cabe en cualquier dispositivo con un navegador moderno (movil incluido).
- VRAM estimada: no disponible con precision; por el tamano del fichero, inferior a 1 GB en cualquier caso. No requiere GPU.
- GPU recomendadas: no aplica; no se documentan aceleraciones GPU ni requisitos de CUDA.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI. La unica via descrita es la libreria JavaScript `langid.js` con `model.bin` y `config.json` obtenidos por `fetch`.
- Latencia y throughput: no disponibles en la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Variedades del estonio del sur | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| south-estonian-langid | No disponible (3,6 MB) | 24 etiquetas | Si (Võro, Seto, Mulgi, Tartu, Lutsi, Leivu, Kraasna, antiguo) | Apache-2.0 | Hugging Face, 50 descargas |
| Detectores genericos de idioma (fastText lid.176, CLD3) | No disponible en esta fuente | Cientos | No las separan de `et` | No disponible en esta fuente | No disponible en esta fuente |
| Modelos de identificacion de variedades del estonio | No disponible | No disponible | No disponible | No disponible | No disponible |

No se han encontrado en la informacion disponible modelos comparables especificos para variedades del estonio del sur; la busqueda web solo devolvio resultados sobre la palabra "south" en diccionarios y prensa.

## Limitaciones y advertencias

- Las frases etiquetadas por humanos proceden de unos 50 documentos, por lo que diferencias de pocos puntos porcentuales no son fiables.
- Tartu, Lutsi, Leivu y Kraasna se confunden a menudo con una variedad vecina por falta de textos.
- El estonio del sur antiguo solo se entreno y evaluo con textos biblicos antiguos; no se garantiza su comportamiento en otros registros.
- Los textos muy cortos son ambiguos con frecuencia; conviene aplicar el umbral de confianza y la funcion `choose` en vez de usar la etiqueta de mayor probabilidad sin filtro.
- Riesgo de sesgo por la asignacion de etiquetas mediante un modelo de lenguaje: las etiquetas de las variedades del sur no son anotaciones humanas.
- Muchos textos de entrenamiento no tienen licencia declarada; aunque se excluyeron fuentes no comerciales, la procedencia de parte del corpus queda sin especificar.
- Solo se distribuyen `model.bin` y `config.json`; no hay pesos en safetensors ni GGUF, lo que impide reutilizar el modelo en stacks de Python o entornos LLM estandares.
- La licencia Apache-2.0 permite uso comercial, pero el repositorio no detalla terminos adicionales para los datos (los textos no se redistribuyen).

## Enlaces

- Hugging Face: https://huggingface.co/south-estonian-nlp/south-estonian-langid
- Tatoeba (fuente de datos, CC BY 2.0 FR): https://tatoeba.org
- No se encontraron otros enlaces relevantes en la busqueda web (los resultados devueltos tratan sobre la palabra "south" en diccionarios y prensa, no sobre el modelo).
