# nephrael/dicktator-models

## Resumen

DickTator models es un export ONNX cuantizado del modelo DictaBERT tiny joint, desarrollado originalmente por DICTA (Israel) y reempaquetado por el usuario nephrael para su uso dentro de la aplicacion de diccionario hebreo-ruso DickTator en Android. No es un modelo generativo ni un LLM conversacional: es un encoder tipo BERT de proposito especifico que realiza lematizacion y etiquetado gramatical (POS tagging) en hebreo, seleccionando el lema correcto de cada palabra en funcion del contexto de la frase.

El modelo base, dicta-il/dictabert-tiny-joint, es una variante compacta de la familia DictaBERT entrenada para tareas de parsing morfologico en hebreo. Este export elimina las cabeceras de sintaxis, NER y prefijos, conserva unicamente las cabeceras de lema y POS, mueve la seleccion top-k del vocabulario dentro del grafo ONNX y cuantiza los pesos a uint8, reduciendo el artefacto a unos 86 MB.

Su relevancia es practica: demuestra como comprimir y empaquetar un modelo linguistico especializado para inferencia en dispositivos moviles con ONNX Runtime, manteniendo un 98,7 % de coincidencia de lema con la version fp32 en el conjunto de prueba reportado por el autor. Es una pieza de infraestructura para aplicaciones de procesamiento del hebreo, no un modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo BERT (DictaBERT tiny), con cabeceras de lema y POS |
| Parametros totales | no disponible (repo de 0,1 GB; artefacto ONNX de 86 214 356 bytes) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | uint8 dinamica, por canal, en operaciones MatMul y Gather |
| Idiomas soportados | hebreo (he) |
| Licencia | CC BY 4.0 |
| Formato de pesos | ONNX (dictabert-tiny-lex-q8.onnx) + tokenizer.json |

## Arquitectura y entrenamiento

El modelo base es un transformer encoder de tipo BERT en su variante "tiny" de la familia DictaBERT, entrenada por DICTA para tareas conjuntas de analisis morfologico del hebreo. La cabecera de lematizacion opera sobre el vocabulario y la de POS produce 16 clases en el orden Universal Dependencies: DET, NOUN, VERB, CCONJ, ADP, PRON, PUNCT, ADJ, ADV, SCONJ, NUM, PROPN, AUX, X, INTJ, SYM. Las lecturas de ambas salidas deben tomarse en el primer wordpiece de cada palabra.

Este export concreto elimina las cabeceras de sintaxis, NER y prefijos del modelo original, integra la seleccion top-k del vocabulario dentro del grafo y cuantiza los pesos a uint8. No se dispone de informacion sobre el volumen de tokens de entrenamiento ni sobre el uso de RLHF o DPO; se trata de un modelo supervisado de etiquetado, no de un modelo alineado por preferencias. La referencia academica del modelo base es Shmidman et al., "MRL Parsing Without Tears: The Case of Hebrew", 2024.

## Capacidades

- Lematizacion contextual en hebreo: selecciona el lema correcto de cada palabra a partir de la frase completa, no de forma aislada.
- Etiquetado POS segun el inventario Universal Dependencies de 16 clases.
- Salida de los 8 ids de vocabulario con mayor puntuacion por wordpiece para la cabecera de lema (lex_ids), lo que permite posprocesar candidatos.
- Inferencia por lotes con entradas input_ids y attention_mask de tipo int64 [batch, seq].
- Ejecucion en ONNX Runtime, apta para Android y otros entornos con soporte ONNX.
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision, audio, tool calling ni agentes; es un modelo discriminativo de etiquetado.
- Capacidad multilingue limitada al hebreo.

## Casos de uso

- Diccionarios y apps de traduccion: integrado en la aplicacion DickTator para hebreo-ruso, el modelo elige el lema de cada palabra de una frase para ofrecer la entrada de diccionario correcta en lugar de una forma inflexionada.
- Analisis morfologico en pipelines de PLN para hebreo: preprocesamiento de corpus para indexacion, busqueda o anotacion linguistica con lema y POS por token.
- Enriquecimiento de textos para busqueda: normalizar consultas y documentos a formas lematizadas antes de indexar, mejorando la recuperacion sobre hebreo con alta flexibilidad morfologica.
- Herramientas educativas de aprendizaje de hebreo: mostrar a estudiantes el lema y la categoria gramatical de cada palabra de una frase para explicar la morfologia.
- Inferencia en dispositivo movil: al ser un ONNX uint8 de 86 MB, puede ejecutarse localmente en Android sin conexion, reduciendo coste de servidor y mejorando la privacidad.
- Etiquetado por lotes a gran escala: procesar corpus hebreos con ONNX Runtime en CPU para anotacion POS y lematizacion masiva con bajo coste computacional.
- Preprocesamiento para sistemas posteriores: generar lemas y POS como caracteristicas de entrada para modelos de traduccion automatica o de analisis sintactico especificos del hebreo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento reportado por el autor es que, en su conjunto de prueba, el modelo cuantizado selecciona el mismo lema que el modelo fp32 para el 98,7 % de las palabras.

| Metrica | Valor |
|---|---|
| Coincidencia de lema con fp32 (test del autor) | 98,7 % |
| MMLU, HumanEval, GSM8K u otros | no disponible |

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: el artefacto ONNX ocupa unos 86 MB; la huella en memoria es del orden de cientos de MB incluyendo runtime y tokenizer, apta para dispositivos moviles.
- GPU recomendadas: no requiere GPU; funciona en CPU. Cualquier GPU moderna (RTX 4090, A100, H100) puede ejecutarlo, pero esta sobredimensionada para esta tarea.
- Cabe en GPU consumer y en moviles Android: si, sin problema.
- Opciones de despliegue: ONNX Runtime (incluido en Android), onnxruntime-web, y entornos de servidor con ONNX Runtime en CPU o GPU.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo y la ausencia de decodificacion autorregresiva, cabe esperar latencias de milisegundos en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nephrael/dicktator-models (este) | Encoder ONNX uint8, lema + POS hebreo | no disponible (86 MB ONNX) | no disponible | CC BY 4.0 | Hugging Face |
| dicta-il/dictabert-tiny-joint | Encoder fp32, cabeceras multiples (lema, POS, sintaxis, NER) | no disponible | no disponible | CC BY 4.0 | Hugging Face |
| dicta-il/dictabert-large | Encoder BERT grande para hebreo | no disponible | no disponible | no disponible | Hugging Face |

La comparativa se limita a la familia DictaBERT porque no se dispone de datos de otros modelos comparables en la informacion proporcionada. Frente al modelo base, este export sacrifica las cabeceras de sintaxis, NER y prefijos a cambio de un tamano mucho menor y de la portabilidad a ONNX.

## Limitaciones y advertencias

- Modelo de proposito especifico: no genera texto ni responde preguntas; solo produce lemas y POS.
- Solo hebreo: no soporta otros idiomas.
- Al eliminar las cabeceras de sintaxis, NER y prefijos, no puede realizar esas tareas; si se necesitan, hay que usar el modelo base original.
- La cuantizacion uint8 introduce una discrepancia del 1,3 % en la seleccion de lema respecto a fp32; en produccion conviene validar sobre el dominio concreto.
- No hay informacion publicada sobre sesgos del modelo base ni sobre su comportamiento en registros no estandar (hebreo rabinico, slang, texto con ruido).
- Riesgo de errores en palabras ambiguas u oraciones muy largas; la longitud de contexto no esta documentada.
- La licencia CC BY 4.0 permite uso comercial con atribucion a DICTA y al autor del export; es obligatorio mantener la atribucion.
- El repositorio tiene 0 descargas y 0 likes, y fue creado en diciembre de 2026; no hay evidencia de mantenimiento continuo ni de comunidad que lo valide.
- El nombre del repositorio y del modelo ("dicktator") puede resultar inapropiado en algunos contextos; conviene tenerlo en cuenta al integrarlo en productos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nephrael/dicktator-models
- Modelo base: https://huggingface.co/dicta-il/dictabert-tiny-joint
- Revision del modelo base: 708026b7297ffde293f14a3a592f8cf649f12c38
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- Referencia academica: Shmidman et al., "MRL Parsing Without Tears: The Case of Hebrew", 2024 (enlace directo no disponible en la informacion proporcionada)
