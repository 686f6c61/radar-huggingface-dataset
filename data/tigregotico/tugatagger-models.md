# TigreGotico/tugatagger-models

## Resumen

Tugatagger-models es un repositorio de modelos ONNX para etiquetado gramatical (POS tagging) en portugués, desarrollado por TigreGotico como parte del proyecto de código abierto [tugatagger](https://github.com/TigreGotico/tugatagger). No se trata de un modelo de lenguaje generativo, sino de un clasificador de tokens que asigna etiquetas UPOS (Universal Part-of-Speech) a cada palabra de una frase en portugués. Cada modelo del repositorio se almacena en una rama independiente e incluye el grafo ONNX (`model.onnx`) junto con un fichero de metadatos (`tagger.json`) que describe etiquetas, especificación de características, datos de entrenamiento y métricas.

La implementación principal es `linearsvc-morph-v1-clean`, un clasificador LinearSVC sobre características hasheadas con una tabla de 2^18 entradas y 18 MB de peso. Existe además una variante compacta de 2,2 MB con tabla de 2^16 e pesos int16. Ambos modelos dependen del paquete `tugamorph` para la extracción de características morfológicas. El repositorio no contiene pesos en formato safetensors ni un transformer subyacente: son modelos lineales exportados a ONNX.

La relevancia de este modelo radica en su rendimiento competitivo frente a Stanza 1.15.1 en varios conjuntos de test en portugués, con un tamaño mucho menor (18 MB frente a cientos de MB de un modelo neuronal). Su licencia CC BY-SA 4.0 y su formato ONNX lo hacen adecuado para despliegues ligeros en producción, aunque las condiciones de los datos de entrenamiento imponen restricciones para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LinearSVC sobre características hasheadas (no transformer) |
| Parametros totales | No disponible (modelo lineal; tabla de 2^18 entradas en la variante principal) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (etiquetado token a token; sin ventana de contexto definida) |
| Tipos de cuantizacion | Pesos int16 en la variante `-2e16-int16`; variante principal sin cuantizar |
| Idiomas soportados | Portugués (pt) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | ONNX (`model.onnx`) + `tagger.json` |

## Arquitectura y entrenamiento

El modelo es un clasificador lineal del tipo LinearSVC entrenado sobre características hasheadas con una tabla de 2^18 entradas (variante principal) o 2^16 (variante compacta). No emplea una arquitectura transformer ni mecanismos de atención: se trata de un modelo de token-classification clásico que asigna una etiqueta UPOS a cada token a partir de un vector de características morfológicas extraído por `tugamorph`. La variante `linearsvc-morph-v1-clean` se exporta a ONNX para inferencia sin dependencia de frameworks de deep learning.

El entrenamiento se realizó sobre las particiones de train de UD Bosque, GSD, PetroGold, Porttinari, DANTEStocks, PortJur y Alienista (con licencias CC BY-SA 4.0 o CC BY 4.0), además de Mac-Morpho y Tycho Brahe. No se documenta el número exacto de tokens de entrenamiento ni si hubo fases de ajuste fino o RLHF (no aplica a un clasificador). La innovación principal es la eficiencia: un modelo de 18 MB que iguala o supera a Stanza en varios conjuntos de test, con una variante de 2,2 MB para entornos con restricciones de memoria.

## Capacidades

- Etiquetado UPOS token a token para portugués (sustantivo, verbo, adjetivo, etc.).
- Extracción de características morfológicas mediante `tugamorph` (variante morph-v1).
- Inferencia en formato ONNX, sin necesidad de GPU ni de frameworks de deep learning.
- Integración con la librería `tugatagger` mediante `TugaTagger(engine="onnx", ...)`.
- Dos variantes de tamaño: 18 MB (precisión máxima) y 2,2 MB (int16, entorno limitado).
- No soporta tool calling, agentes, razonamiento multi-paso ni generación de texto.
- No soporta visión, audio ni modo thinking.
- Capacidad multilingüe limitada al portugués (pt).

## Casos de uso

- Preprocesado lingüístico en pipelines de PLN: el modelo etiqueta cada token con su categoría gramatical para alimentar analizadores sintácticos, extractores de entidades o sistemas de búsqueda léxica, con un coste computacional mínimo gracias a su formato ONNX.
- Anotación de corpus en investigación: investigadores que necesiten etiquetar grandes volúmenes de texto en portugués pueden usar la variante de 18 MB para obtener anotaciones UPOS con precisión cercana a Stanza, sin depender de GPU.
- Despliegue en dispositivos edge o entornos con memoria limitada: la variante `-2e16-int16` de 2,2 MB cabe en microcontroladores o contenedores ligeros, permitiendo etiquetado POS en tiempo real sin infraestructura pesada.
- Enriquecimiento de motores de búsqueda y recuperación: añadir etiquetas POS a los documentos indexados permite filtrar por categoría gramatical (por ejemplo, buscar solo verbos o sustantivos) en sistemas de búsqueda en portugués.
- Corrección ortográfica y gramatical: el etiquetado UPOS sirve como señal para detectar errores de concordancia o usos incorrectos de categorías gramaticales en herramientas de revisión de texto en portugués.
- Análisis de sentimiento y minería de opiniones: las etiquetas POS ayudan a identificar adjetivos y adverbios relevantes en reseñas o redes sociales en portugués, como paso previo a clasificadores de sentimiento.
- Docencia y herramientas educativas: el modelo puede integrarse en aplicaciones que muestren la categoría gramatical de cada palabra en tiempo real, con la ventaja de su reducido tamaño para ejecutarse en el navegador o en dispositivos de bajo coste.

## Benchmarks y rendimiento

Precisión UPOS sobre tokens gold y texto crudo en conjuntos de test no vistos durante el entrenamiento, comparada con Stanza 1.15.1 (modelo `pt` por defecto, entrenado en Bosque):

| Conjunto de test | tugatagger (gold / raw) | Stanza (gold / raw) |
|---|---:|---:|
| PUD | 92,25 / 91,08 | 92,04 / 91,01 |
| Porttinari-Principe (pprincipe) | 95,29 / 95,10 | 95,15 / 94,57 |
| CINTIL | 94,61 / 94,15 | 94,18 / 93,85 |
| CORDIAL-SIN | 89,87 / no disponible | 87,85 / no disponible |
| Bosque (ambos entrenados en él) | 93,99 / 93,38 | 97,80 / 97,55 |

## Requisitos de hardware

- VRAM estimada para inferencia: 0 GB (modelo ONNX lineal, ejecutable en CPU).
- GPU recomendadas: no requiere GPU; funciona en cualquier CPU x86 o ARM.
- Cabe en cualquier GPU consumer y en dispositivos sin GPU; la variante de 2,2 MB cabe en microcontroladores.
- Opciones de despliegue: ONNX Runtime, librería `tugatagger` (engine="onnx"), integración en aplicaciones Python mediante el paquete `tugatagger`.
- Latencia y throughput: no disponibles en la información proporcionada; al ser un modelo lineal de 18 MB, se espera latencia de milisegundos por frase en CPU, pero no se aportan cifras concretas.

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño | Contexto | Precisión UPOS (PUD) | Licencia | Disponibilidad |
|---|---|---|---:|---:|---|---|
| tugatagger `linearsvc-morph-v1-clean` | LinearSVC + ONNX | 18 MB | No aplica | 92,25 / 91,08 | CC BY-SA 4.0 | Hugging Face (rama del repo) |
| tugatagger `linearsvc-morph-v1-clean-2e16-int16` | LinearSVC + ONNX (int16) | 2,2 MB | No aplica | No disponible | CC BY-SA 4.0 | Hugging Face (rama del repo) |
| Stanza 1.15.1 (pt) | Red neuronal (BiLSTM/transformer) | Cientos de MB | No aplica | 92,04 / 91,01 | Apache 2.0 | Stanford NLP |
| spaCy `pt_core_news` | CNN/transformer | ~50-500 MB | No aplica | No disponible en la información | MIT | spaCy |

## Limitaciones y advertencias

- Modelo auto-generado por Claude Opus 5.5 sin revisión humana; el autor advierte de que debe verificarse antes de usarlo en producción.
- Restricciones de licencia para uso comercial: los datos de entrenamiento incluyen Mac-Morpho y Tycho Brahe, con términos no comerciales o no verificados; es necesario revisar `tagger.json` y las condiciones de cada dataset antes de cualquier uso comercial.
- Solo soporta portugués; no es multilingüe.
- No es un modelo generativo: no produce texto, no razona y no soporta tool calling ni agentes.
- Riesgo de errores en categorías gramaticales ambiguas o en dominios muy alejados de los datos de entrenamiento (por ejemplo, CORDIAL-SIN muestra una caída a 89,87 frente a 95,29 en Porttinari).
- El rendimiento en Bosque es inferior al de Stanza (93,99 frente a 97,80), lo que sugiere que el modelo lineal no captura toda la complejidad sintáctica en ese dominio.
- Dependencia de `tugamorph` para la extracción de características; sin ese paquete, el modelo no puede usarse.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción ni comunidad establecida.

## Enlaces

- Hugging Face: https://huggingface.co/TigreGotico/tugatagger-models
- Repositorio del proyecto: https://github.com/TigreGotico/tugatagger
- Paquete `tugamorph`: no disponible (referenciado en la model card, sin URL directa)
- Paper o blog: no disponible en la información proporcionada.
