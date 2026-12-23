# south-estonian-nlp/south-estonian-langid

## Resumen

South Estonian langid es un modelo de identificacion de idioma desarrollado por el colectivo south-estonian-nlp, disenado especificamente para distinguir el estonio estandar de las variedades del estonio meridional (voro, seto, mulgi, tartu, lutsi, leivu, kraasna y estonio meridional antiguo) y de otras 15 lenguas. Con un peso de 3,6 MB, es un clasificador de texto ligero que devuelve un ranking de idiomas para un texto dado y marca que fragmentos corresponden a cada lengua.

El modelo resuelve un problema practico poco cubierto por los detectores de idioma convencionales: las variedades regionales del estonio meridional suelen confundirse con el estonio estandar o con lenguas vecinas como el finlandes o el letón. Al identificar estas variedades, permite enrutar textos hacia traductores o procesos adecuados, o advertir de que una variedad no tiene soporte.

Es relevante por su enfoque de despliegue extremadamente ligero: funciona en el navegador sin dependencias y esta publicado bajo licencia Apache-2.0, lo que facilita su integracion en pipelines de procesamiento linguistico de bajo coste.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal propia: embedding por promedio de piezas de caracteres hasheadas y dos convoluciones sobre palabras |
| Parametros totales | no disponible (peso del modelo: 3,6 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | et, vro, seto, mulgi, tartu, lutsi, leivu, kraasna, old_south_estonian, en, fi, de, ru, ar, zh, es, lv, lt, no, fr, sv, uk, hu, other |
| Licencia | Apache-2.0 |
| Formato de pesos | model.bin (binario propio) acompanado de config.json |

## Arquitectura y entrenamiento

El modelo se entreno desde cero. Cada palabra se representa como el promedio de sus piezas de caracteres hasheadas, y sobre la secuencia de palabras se aplican dos convoluciones. La salida es una distribucion de probabilidad sobre 24 etiquetas (23 lenguas o variedades mas la clase "other"), de la que se derivan tanto el ranking de idiomas como los tramos etiquetados del texto.

Los datos de entrenamiento proceden de periodicos, Wikipedia, folclore y colecciones dialectales y de diccionarios para el estonio meridional; el estonio estandar proviene del Estonian National Corpus, y las demas lenguas de Tatoeba (CC BY 2.0 FR). Las etiquetas de idioma de los textos del estonio meridional se generaron con un modelo de lenguaje, y a cada pasaje se le asigno la variedad de su documento. Se excluyeron las fuentes marcadas como no comerciales. El autor advierte de que muchas fuentes del estonio meridional no tienen licencia declarada y que el corpus dialectal esta marcado para uso de investigacion. El texto de entrenamiento no se distribuye con el modelo.

## Capacidades

- Identificacion de idioma con ranking de probabilidad por etiqueta.
- Deteccion de tramos o fragmentos multilingues dentro de un mismo texto (spans).
- Distincion especifica entre estonio estandar y variedades del estonio meridional: voro, seto, mulgi, tartu, lutsi, leivu, kraasna y estonio meridional antiguo.
- Clasificacion de 15 lenguas adicionales (entre ellas espanol, ingles, aleman, ruso, arabe, chino, finlandes, leton, lituano, noruego, frances, sueco, ucraniano y hungaro) mas la clase "other".
- Funcion auxiliar `choose(ranked)` que sugiere una accion para un traductor: usar el idioma, usar la variedad soportada mas cercana, preguntar a la persona o indicar que la lengua no esta soportada.
- Ejecucion en el navegador sin dependencias, con carga del binario mediante `fetch`.
- No dispone de generacion de texto, razonamiento, codigo, vision ni tool calling; es exclusivamente un clasificador.

## Casos de uso

- Enrutamiento de traduccion automatica: antes de enviar un texto a un traductor, el modelo identifica si esta en estonio estandar o en una variedad meridional, y `choose(ranked)` decide si se traduce con el modelo estandar, con la variedad mas cercana o si se debe consultar al usuario.
- Procesamiento de contenido dialectal en medios locales: redacciones y archivos de periodicos regionales pueden clasificar automaticamente articulos y detectar que fragmentos estan en voro o seto, lo que facilita la indexacion y el etiquetado linguistico.
- Preservacion y catalogacion de patrimonio oral: archivos de folclore y colecciones dialectales pueden etiquetarse por variedad de forma automatica, aprovechando que el modelo se entreno con ese tipo de fuentes.
- Moderacion y analisis de contenido multilingue en linea: al cubrir 23 etiquetas y detectar tramos, permite identificar el idioma de comentarios y publicaciones con mezcla de lenguas en plataformas de la region baltica.
- Clasificacion en el navegador para aplicaciones web sin backend: su tamano de 3,6 MB y la ausencia de dependencias permiten incrustarlo en una pagina para etiquetar formularios o textos introducidos por el usuario sin enviar datos a un servidor.
- Filtrado previo en corpus de investigacion: antes de entrenar o evaluar modelos linguisticos, se puede usar para separar el estonio estandar del meridional y evitar contaminacion cruzada entre conjuntos de datos.
- Deteccion de idioma en documentos administrativos o escolares: util para saber si un escrito esta en una variedad regional y activar el flujo de atencion adecuado.

## Benchmarks y rendimiento

| Prueba | Resultado |
|---|---|
| 748 frases etiquetadas manualmente, todas las etiquetas | 74,5% de acierto |
| Las 541 de ellas en estonio, voro, seto o mulgi | 79,9% de acierto |
| Las mismas 541, etiqueta correcta en el top 2 | 89,3% |
| 753 frases de FLORES en estonio, voro e ingles | 99,7% de acierto |
| 5.938 frases de Tatoeba en otras lenguas | 98,7% de acierto |
| Con confianza >= 80% (responde al 54% de las 541 frases) | 97% de acierto en esas respuestas |

## Requisitos de hardware

- VRAM estimada para inferencia: practicamente nula; el modelo pesa 3,6 MB y cabe en memoria de cualquier dispositivo, incluido un navegador.
- GPU recomendadas: no requiere GPU; funciona en CPU y en el navegador.
- Cabe en cualquier GPU de consumo e incluso en microcontroladores o entornos sin aceleracion.
- Opciones de despliegue: ejecucion directa en JavaScript en el navegador con `langid.js` y `model.bin`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo generativo.
- Latencia y throughput: no disponibles; por el tamano y la arquitectura convolucional ligera, se espera una latencia muy baja en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Tipo | Cobertura | Licencia | Disponibilidad |
|---|---|---|---|---|
| South Estonian langid | Clasificador ligero (3,6 MB), convolucional | 23 lenguas/variedades, con foco en estonio meridional | Apache-2.0 | Hugging Face, ejecucion en navegador |
| fastText lid.176 | Clasificador ligero | ~176 lenguas, sin variedades regionales finas | MIT (herramienta) | Publico |
| CLD3 (Chrome) | Clasificador ligero | ~100 lenguas, sin variedades regionales finas | Apache-2.0 | Integrado en Chromium |
| Detectores basados en modelos grandes (p. ej. XLM-R) | Transformer | Muchas lenguas, sin etiquetas de variedades del estonio meridional | Variable | Hugging Face |

La diferencia clave frente a los detectores generalistas es la cobertura explicita de variedades del estonio meridional (voro, seto, mulgi, tartu, lutsi, leivu, kraasna), que los modelos citados no distinguen. No se dispone de comparativas directas publicadas con esos modelos.

## Limitaciones y advertencias

- Las frases etiquetadas manualmente provienen de unos 50 documentos, por lo que diferencias de pocos puntos porcentuales no son fiables.
- Tartu, lutsi, leivu y kraasna se confunden a menudo con una variedad vecina debido a la escasez de texto disponible.
- El estonio meridional antiguo se entreno y evaluo unicamente con textos de biblias antiguas.
- Los textos muy cortos suelen ser ambiguos.
- Las etiquetas de idioma de los datos del estonio meridional se generaron con un modelo de lenguaje, lo que puede introducir ruido en el entrenamiento.
- Muchas fuentes del estonio meridional no tienen licencia declarada y el corpus dialectal esta marcado para uso de investigacion; el autor excluyo las fuentes no comerciales, pero conviene revisar el uso comercial de los datos subyacentes.
- El modelo no genera texto ni razona; cualquier uso fuera de clasificacion de idioma no es adecuado.
- No se documentan sesgos especificos, pero la distribucion de fuentes (periodicos, Wikipedia, folclore) puede sesgar el rendimiento hacia registros escritos formales.
- La licencia del modelo es Apache-2.0, pero la de los datos de entrenamiento (Tatoeba CC BY 2.0 FR y fuentes sin licencia declarada) debe considerarse por separado.

## Enlaces

- Hugging Face: https://huggingface.co/south-estonian-nlp/south-estonian-langid
- Tatoeba (fuente de datos para otras lenguas): https://tatoeba.org
- No se han encontrado otros enlaces relevantes en la busqueda web proporcionada.
