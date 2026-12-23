# south-estonian-nlp/south-estonian-langid-context

## Resumen

`South Estonian language identification with context` es un clasificador de idioma desarrollado por el colectivo `south-estonian-nlp`, orientado a etiquetar las frases de un documento identificando variedades del estonio meridional (Võro, Seto, Mulgi, Tartu, Lutsi, Leivu, Kraasna y estonio meridional antiguo) junto con el estonio estándar y otros trece idiomas. Su rasgo diferencial es que, además de la frase objetivo, lee hasta 150 caracteres de contexto anterior y posterior, lo que permite desambiguar frases cortas que aisladas serían indistinguibles entre Võro, Seto o Mulgi.

El modelo ocupa 3,6 MB y está diseñado para ejecutarse en el navegador sin dependencias, lo que lo hace adecuado para pipelines ligeros de etiquetado lingüístico en corpus dialectales. Se entrenó desde cero con una arquitectura propia de convoluciones sobre representaciones de palabras basadas en piezas de caracteres con hashing, no sobre un transformer preentrenado. La licencia Apache-2.0 facilita su integración en proyectos comerciales y de investigación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red neuronal propia: promedio de piezas de caracteres con hashing por palabra, seguido de dos convoluciones sobre las palabras; clasificación a nivel de frase con contexto |
| Parámetros totales | no disponible (tamaño del artefacto: 3,6 MB) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | hasta 150 caracteres antes y 150 después de la frase objetivo |
| Tipos de cuantización | no disponible (modelo binario propio `model.bin`, sin cuantización estándar) |
| Idiomas soportados | et, vro (Võro), seto, mulgi, tartu, lutsi, leivu, kraasna, old_south_estonian, en, fi, de, ru, ar, zh, es, lv, lt, no, fr, sv, uk, hu, other |
| Licencia | Apache-2.0 |
| Formato de pesos | `model.bin` (binario propio) + `config.json`, con runtime JavaScript `langid.js` |

## Arquitectura y entrenamiento

El modelo se entrenó desde cero. Cada palabra se representa como el promedio de sus piezas de caracteres sometidas a hashing; sobre esa secuencia de vectores de palabra se aplican dos convoluciones. Las palabras de la frase objetivo se marcan de forma explícita y la etiqueta se calcula a partir de ellas y de las palabras del contexto circundante (hasta 150 caracteres por lado). No se emplea un transformer preentrenado ni mecanismos de atención; el diseño prioriza el tamaño mínimo y la ejecución en navegador.

Los datos de entrenamiento provienen de periódicos, Wikipedia, folclore y colecciones dialectales y de diccionarios para el estonio meridional, con etiquetas generadas por un modelo de lenguaje y conservadas tal cual. El estonio estándar se tomó del Estonian National Corpus y los demás idiomas de Tatoeba (CC BY 2.0 FR). Se excluyeron las fuentes marcadas como no comerciales; muchas fuentes del estonio meridional no tienen licencia declarada y el corpus dialectal está marcado para uso de investigación. El modelo no distribuye texto de entrenamiento.

## Capacidades

- Identificación de idioma a nivel de frase para 23 etiquetas más `other`.
- Distinción fina entre variedades del estonio meridional: Võro, Seto, Mulgi, Tartu, Lutsi, Leivu, Kraasna y estonio meridional antiguo.
- Clasificación sensible al contexto: usa hasta 150 caracteres previos y posteriores para desambiguar frases cortas.
- Devuelve una lista ordenada de etiquetas con probabilidades (`ranked`) y tramos identificados (`spans`).
- Ejecución en navegador sin dependencias mediante `langid.js` y `model.bin`.
- No dispone de etiqueta para texto mixto ni para texto no lingüístico.
- No soporta tool calling, agentes ni razonamiento multi-paso (es un clasificador, no un modelo generativo).

## Casos de uso

- Etiquetado de corpus dialectales: procesar documentos completos frase a frase para asignar a cada frase su variedad de estonio meridional, aprovechando el contexto para resolver frases cortas ambiguas.
- Normalización previa a traducción: detectar qué frases de un documento están en Võro, Seto o Mulgi antes de enrutarlas a un traductor o a un revisor humano especializado.
- Herramientas de documentación lingüística en el navegador: al ejecutarse sin dependencias y con 3,6 MB, puede integrarse en aplicaciones web de campo para anotar grabaciones transcritas sin backend.
- Filtrado de calidad en datasets multilingües: descartar o reclasificar frases mal etiquetadas en corpus que mezclan estonio estándar con variedades meridionales.
- Análisis de medios y prensa regional: clasificar artículos de periódicos del sur de Estonia para estudios sociolingüísticos o de presencia de variedades en medios.
- Enrutado en pipelines de PLN: decidir si una frase requiere un modelo específico de estonio meridional o puede procesarse con herramientas estándar de estonio.
- Investigación sobre dialectología computacional: obtener etiquetas automáticas con umbral de confianza (a partir del 80 % la precisión reportada es del 98,6 %) para preanotar corpus antes de revisión humana.

## Benchmarks y rendimiento

Evaluación sobre 748 frases etiquetadas manualmente procedentes de 43 documentos:

| Métrica | Con contexto | Sin contexto |
|---|---:|---:|
| Todas las lenguas | 91,7 % | 76,7 % |
| Estonio, Võro, Seto o Mulgi (541 frases) | 97,0 % | 80,4 % |

Datos adicionales reportados por el autor:

| Métrica | Valor |
|---|---:|
| Segunda ejecución de entrenamiento (con contexto) | 90,1 % |
| Cobertura con confianza ≥ 80 % (con contexto) | 78 % de las frases |
| Precisión en respuestas con confianza ≥ 80 % | 98,6 % |
| Frases en lengua distinta a la principal del documento (50 frases) | 72 % y 58 % en las dos ejecuciones |
| Frases de Tartu (casi todas de un documento) | aproximadamente la mitad correctas |

## Requisitos de hardware

- VRAM: no aplica; el modelo ocupa 3,6 MB y se ejecuta en CPU o en el navegador.
- GPU: no requiere GPU; funciona en cualquier dispositivo con un runtime JavaScript.
- Cabe en cualquier equipo, incluidos móviles y navegadores.
- Despliegue: runtime JavaScript propio (`langid.js` + `model.bin` + `config.json`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el autor solo indica que se ejecuta en el navegador sin dependencias.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de alternativas en la información proporcionada, por lo que la comparación cuantitativa no está disponible. Cualitativamente:

| Modelo | Enfoque | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| south-estonian-langid-context | Clasificador propio, 3,6 MB, en navegador | 150 caracteres antes y después | Apache-2.0 | Hugging Face |
| south-estonian-langid (mismo autor) | Clasificador para textos aislados sin contexto | Sin contexto | no disponible en la información | Hugging Face |
| Clasificadores de idioma genéricos (p. ej. fastText lid) | Identificación de idioma estándar | No específico de variedades meridionales | variable | no disponible en la información |

El modelo del mismo autor sin contexto es la alternativa directa para entradas aisladas, como texto enviado a un traductor.

## Limitaciones y advertencias

- Las frases que no están en la lengua principal de su documento son más difíciles: solo el 72 % y el 58 % de las 50 frases de ese tipo en el conjunto de prueba se clasificaron correctamente en las dos ejecuciones.
- Casi todas las frases de prueba de Tartu provienen de un único documento y aproximadamente la mitad se clasificaron bien.
- Lutsi, Leivu y Kraasna tienen poco texto y se confunden a menudo con variedades vecinas.
- El estonio meridional antiguo se entrenó solo con textos bíblicos antiguos.
- No existe etiqueta para texto mixto ni para texto no lingüístico.
- Las etiquetas de entrenamiento del estonio meridional fueron generadas por un modelo de lenguaje y se conservaron tal cual, sin revisión humana documentada.
- Parte de las fuentes de entrenamiento no tienen licencia declarada y el corpus dialectal está marcado para uso de investigación; el modelo no incluye texto, pero la procedencia de los datos debe considerarse en usos comerciales.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de errores de clasificación en frases cortas o ambiguas; se recomienda usar el umbral de confianza del 80 %.
- El repositorio figura con 0 descargas y 0 likes y un tamaño de 0,0 GB en los metadatos de Hugging Face, lo que sugiere que los artefactos pueden no estar publicados o que las métricas son recientes.

## Enlaces

- Hugging Face: https://huggingface.co/south-estonian-nlp/south-estonian-langid-context
- Modelo sin contexto del mismo autor: https://huggingface.co/south-estonian-nlp/south-estonian-langid
- Tatoeba (fuente de datos para otros idiomas): https://tatoeba.org
