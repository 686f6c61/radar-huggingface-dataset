# nutrientdocs/document-classification-v3

## Resumen

`document-classification-v3` es un clasificador de imagenes de documentos en modo zero-shot y vocabulario abierto, desarrollado por Nutrient (nutrientdocs). El modelo permite clasificar una pagina de documento contra cualquier conjunto de etiquetas definido en tiempo de inferencia, sin necesidad de reentrenamiento ni de una lista fija de clases: el usuario aporta una etiqueta y una descripcion corta por clase, y el modelo puntua la pagina contra ese conjunto. Resuelve el problema de la clasificacion documental flexible en entornos donde las categorias cambian con frecuencia (facturas, cartas, memorandos, formularios, articulos cientificos, curriculos).

A diferencia de los modelos open-vocabulary generalistas, entrenados sobre fotografias web, este modelo esta especializado en imagenes de documentos. Segun la model card, iguala o supera a un VLM frontera en la nube en las pistas visuales de tipo documental (DocLayNet y Forms) con coste por peticion nulo y ejecucion en una sola GPU. Su rendimiento es mas flojo en pistas que requieren leer texto fino de cabecera (Tobacco) y en tipos de documento no vistos durante el entrenamiento (OOD).

La relevancia actual del modelo radica en su enfoque: pesos comerciales no descargables, despliegue on-premise para que los documentos no salgan de la infraestructura del cliente, y puntuaciones por etiqueta calibradas e independientes que permiten umbralizar, devolver varias etiquetas o responder "ninguna de estas". La informacion disponible no detalla arquitectura, numero de parametros ni longitud de contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles; las cadenas de etiqueta en ingles son el objetivo principal) |
| Licencia | nutrient-commercial (licencia comercial Nutrient; pesos no descargables) |
| Formato de pesos | no disponible (los pesos no se distribuyen en Hugging Face) |

## Arquitectura y entrenamiento

La informacion proporcionada no especifica la arquitectura interna del modelo (transformer, hibrido, etc.), el numero de parametros ni la composicion del dataset de entrenamiento. La model card indica que se trata de un modelo especializado en imagenes de documentos, con ramas de imagen y texto (image + text branches) que se ejecutan en la medicion de latencia, y que el conjunto de entrenamiento no se redistribuye.

El modelo se evalua bajo un protocolo estricto sin entrenamiento ni calibracion sobre los datos del benchmark. La evaluacion se realiza sobre el dataset held-out `nutrientdocs/document-classification-benchmark` y emplea un scorer macro-F1 abierto y comun para todos los modelos, propios y de la nube. No se detalla si hubo RLHF, DPO ni otras tecnicas de alineacion, ni innovaciones como decodificacion especulativa o atencion lineal.

## Capacidades

- Clasificacion zero-shot de imagenes de documentos con vocabulario abierto: el llamante define las etiquetas y descripciones opcionales en tiempo de inferencia.
- Clasificacion multi-etiqueta con probabilidades independientes y calibradas por etiqueta; permite umbralizar, devolver varias etiquetas o responder "ninguna de estas".
- Soporte de documentos multipagina.
- OCR de pagina opcional para afinar distinciones finas en formularios y codigos fiscales.
- Coincidencia por concepto y no por cadena exacta: bajo redaccion sinonima nunca vista (OOV) obtiene 0,86 de macro-F1.
- Capacidades multilingues: limitadas al ingles en las cadenas de etiqueta; no se documentan otros idiomas.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas, vision general, tool calling ni agentes.

## Casos de uso

- Clasificacion de facturas y albaranes en un pipeline de cuentas por pagar: se definen etiquetas como "factura", "albaran" o "recibo" en tiempo de inferencia y el modelo puntua cada pagina, sin reentrenar cuando cambian las categorias.
- Triaje de correspondencia entrante: clasificar cartas, memorandos y correos en un buzon documental usando etiquetas configurables por el cliente; el modelo esta optimizado para imagenes de documentos y no para fotos web.
- Enrutado de formularios y documentos fiscales: con OCR de pagina opcional, el modelo afina distinciones finas entre tipos de formulario y codigos fiscales antes de enviar el documento al flujo correspondiente.
- Procesamiento de articulos cientificos y curriculos: separar tipos de pagina en repositorios documentales y bolsas de candidatos con un conjunto de etiquetas abierto y ajustable por proyecto.
- Despliegue on-premise en entornos regulados: al ejecutarse en una sola GPU y con pesos bajo licencia comercial, los documentos no abandonan la infraestructura del cliente, lo que encaja en flujos con requisitos de auditoria y privacidad.
- Deteccion de documentos fuera de catalogo: gracias a las puntuaciones independientes y umbralizables, el sistema puede responder "ninguna de estas" y derivar el documento a revision humana cuando ninguna etiqueta supera el umbral.
- Clasificacion a escala con coste por peticion nulo: con ~31,7 paginas/s en H100 (solo modelo, excluyendo OCR y renderizado de PDF), adecuado para lotes masivos donde una API en la nube resultaria costosa.

## Benchmarks y rendimiento

Macro-F1 zero-shot sobre el benchmark held-out, protocolo estricto sin entrenamiento ni calibracion sobre los datos de evaluacion:

| Benchmark (macro-F1) | document-classification-v3 | document-classification-v2 | mejor VLM en la nube |
|---|---:|---:|---:|
| DocLayNet (tipos de pagina) | 0,88 | 0,86 | 0,83 |
| Forms | 1,00 | 1,00 | 1,00 |
| Tobacco (tipos de documento) | 0,79 | 0,72 | 0,85 |
| OOD (tipos de documento no vistos) | 0,68 | 0,83 | no disponible |
| OOV (redaccion sinonima) | 0,86 | 0,79 | no disponible |

Latencia medida en H100 (solo modelo; ramas de imagen y texto, excluyendo OCR y renderizado de PDF): aproximadamente 31,7 paginas/s.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no se publican parametros ni tamanos de pesos).
- GPU recomendadas: la model card reporta latencia en H100; no se detallan otras GPU.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: despliegue on-premise bajo licencia comercial Nutrient; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI. Los pesos no son descargables desde Hugging Face.
- Latencia y throughput: aproximadamente 31,7 paginas/s en H100 (solo modelo).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Macro-F1 DocLayNet | Macro-F1 Tobacco | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| document-classification-v3 | no disponible | no disponible | 0,88 | 0,79 | nutrient-commercial | Comercial, pesos no descargables |
| document-classification-v2 | no disponible | no disponible | 0,86 | 0,72 | no disponible | Modelo interno previo de Nutrient |
| Mejor VLM en la nube (referencia) | no disponible | no disponible | 0,83 | 0,85 | propietaria | API en la nube |

La comparativa se limita a los modelos incluidos en la model card; no se dispone de datos de otros clasificadores zero-shot de documentos para ampliarla.

## Limitaciones y advertencias

- Optimizado para imagenes de documentos; su rendimiento en fotografias generales no esta documentado y probablemente sea inferior al de modelos open-vocabulary generalistas.
- Las cadenas de etiqueta en ingles son el objetivo principal; el soporte de otros idiomas no esta documentado.
- Peor rendimiento en pistas que exigen leer texto fino de cabecera (Tobacco: 0,79 frente a 0,85 del VLM en la nube); el modelo es un modelo de embeddings y no lee texto como un VLM grande.
- Caida notable en tipos de documento no vistos durante el entrenamiento (OOD: 0,68, frente a 0,83 de la version v2), lo que sugiere precaucion al desplegarlo fuera de la distribucion de entrenamiento.
- Las puntuaciones son probabilidades de coincidencia independientes por etiqueta, no un softmax sobre el conjunto; deben umbralizarse adecuadamente en produccion.
- Licencia comercial Nutrient: los pesos no son descargables en Hugging Face y el uso requiere contacto comercial; el conjunto de entrenamiento no se redistribuye.
- Riesgo de alucinacion y sesgos: no documentado en la informacion disponible.
- No se publican parametros, contexto, cuantizaciones ni formatos de pesos, lo que limita la planificacion de recursos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nutrientdocs/document-classification-v3
- Demo: https://huggingface.co/spaces/nutrientdocs/document-classification-demo
- Leaderboard: https://huggingface.co/spaces/nutrientdocs/document-classification-leaderboard
- Benchmark (dataset): https://huggingface.co/datasets/nutrientdocs/document-classification-benchmark
- Contacto comercial de Nutrient: https://www.nutrient.io/contact-sales/
- Sitio de Nutrient: https://nutrient.io/
