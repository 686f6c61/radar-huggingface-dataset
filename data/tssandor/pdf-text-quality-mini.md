# tssandor/pdf-text-quality-mini

## Resumen

`pdf-text-quality-mini` es un clasificador de texto multilingüe desarrollado por MerahModels (usuario `tssandor`) cuyo objetivo es decidir si el texto extraído de una página PDF es utilizable tal cual o si, por el contrario, está corrupto y debe enviarse a un motor de OCR o a un modelo visión-lenguaje. El problema que resuelve es muy concreto y frecuente en pipelines de document parsing y RAG: muchas páginas devuelven texto no vacío pero ilegible (codificaciones de fuente desplazadas, nombres de glifos crudos, cajas de reemplazo, OCR degradado), y ejecutar OCR sobre todas las páginas resulta caro e innecesario.

El modelo se construye sobre `jhu-clsp/mmBERT-small`, un encoder ModernBERT multilingüe, y se ha podado hasta 10 capas, dando un total de 117.629.954 parámetros. Devuelve dos etiquetas (`CLEAN` o `GARBLED`) junto con una probabilidad calibrada `p_garbled`, lo que permite ajustar el umbral según el coste relativo de falsos positivos y falsos negativos en producción.

Su relevancia actual radica en que está pensado para ejecutarse en CPU en milisegundos, se distribuye también como ONNX int8 y es compatible con `transformers.js`, lo que lo hace apto tanto para backends Python como para aplicaciones JavaScript/TypeScript. La licencia MIT facilita su integración en productos comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT / mmBERT-small, podado a 10 capas) |
| Parametros totales | 117.629.954 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 256 tokens por defecto (se reporta tambien evaluacion a 512 tokens); el modelo base mmBERT soporta contextos mayores, valor exacto no disponible |
| Tipos de cuantizacion | int8 (ONNX quantized), fp32 (ONNX y pesos PyTorch) |
| Idiomas soportados | 26 idiomas: en, de, fr, es, it, pt, nl, pl, hu, id, tr, vi, cs, sv, fi, ro, ru, uk, el, ar, he, hi, th, zh, ja, ko |
| Licencia | MIT |
| Formato de pesos | safetensors, ONNX (fp32 e int8), tokenizer.json |

## Arquitectura y entrenamiento

El modelo es un encoder tipo ModernBERT multilingüe (mmBERT-small) podado de capas hasta quedarse en 10, con una cabeza de clasificación binaria para la tarea de calidad de texto PDF. Utiliza un tokenizador con byte-fallback, lo que le permite preservar caracteres que otros tokenizadores descartan silenciosamente: el carácter de reemplazo U+FFFD, símbolos del Área de Uso Privado y anomalías de espaciado. Esta decisión de diseño es clave, porque precisamente esas señales son las que distinguen un texto corrupto de uno limpio.

El autor indica que los datos de entrenamiento provienen de corpus abiertos: `wikimedia/wikipedia`, `common-pile/comma_v0.1_training_dataset`, `PleIAs/common_corpus` y `codeparrot/github-code-clean`. Existe un modelo interno `mmBERT-base` que se usó únicamente como profesor de destilación y no se ha publicado. No se detallan en la información disponible el número exacto de tokens de entrenamiento, la composición precisa del dataset sintético de páginas corruptas ni si se aplicaron técnicas de RLHF o DPO (poco habituales en un clasificador de este tipo). Sí se documenta una calibración de temperatura (valor 1.6661) para producir probabilidades ajustadas.

## Capacidades

- Clasificación binaria de calidad de texto extraído de PDF: `CLEAN` (0) o `GARBLED` (1).
- Salida de probabilidad calibrada `p_garbled` para ajustar el umbral de decisión.
- Detección de codificaciones de fuente desplazadas (por ejemplo, `3URGXFW 6SHFLILFDWLRQ`).
- Detección de nombres de glifos crudos (`/C50/C72/C6f`) y cajas de reemplazo (`����`).
- Detección de OCR histórico degradado, columnas pegadas, espaciado explotado y letras sobreimpresas.
- Robustez ante páginas limpias técnicamente difíciles: fragmentos de código, tablas financieras, listas de números de referencia y texto CJK vertical.
- Soporte multilingüe en 26 idiomas y 10 sistemas de escritura.
- Ejecución en CPU sin GPU, con variantes ONNX int8 y fp32.
- Compatibilidad con `transformers.js` para uso en JavaScript/TypeScript.
- No es un modelo generativo: no soporta tool calling, agentes ni razonamiento multi-paso.

## Casos de uso

- Enrutamiento selectivo a OCR en pipelines de document parsing: cada página extraída con `pypdf` o `pymupdf` se puntúa con el modelo; solo las marcadas como `GARBLED` se envían a Tesseract, OCRmyPDF o un VLM, reduciendo coste y latencia del pipeline completo.
- Ingesta de documentos para RAG: antes de trocear y vectorizar, el clasificador descarta o redirige páginas con texto corrupto, evitando que fragmentos ilegibles contaminen el índice vectorial y degraden la calidad de las respuestas.
- Procesamiento masivo de archivos históricos escaneados: el modelo distingue páginas con OCR ya aceptable de las que necesitan reprocesarse, permitiendo priorizar el reprocesado solo donde aporta valor.
- Aplicaciones web o de escritorio en JavaScript: gracias a la variante ONNX y a `transformers.js`, puede integrarse en un visor de PDF del navegador para advertir al usuario de que el texto de una página no es fiable.
- Control de calidad en digitalización de facturas y tablas financieras: el modelo está entrenado para no marcar como corruptas tablas numéricas y listas de referencias limpias, lo que reduce falsos positivos en documentos técnicos y contables.
- Filtrado previo en servidores sin GPU: al ejecutarse en CPU a unos 16 ms por página (66,6 páginas/s en modo por lotes), es viable en máquinas modestas o en contenedores sin acelerador.
- Clasificación de contenido multilingüe en 26 idiomas: útil en pipelines internacionales que mezclan documentos en árabe, japonés, coreano, hindi o griego junto con lenguas europeas.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index de la model card, sobre el conjunto `tssandor/pdf-text-quality-bench`. No están verificados de forma independiente (`verified: false`).

| Split | Metrica | Valor |
|---|---|---|
| test | F1 (int8@256, batch=1) | 0,9438 |
| test | ROC-AUC (int8@256, batch=1) | 0,9643 |
| dev | F1 (int8@256, batch=1) | 0,9399 |
| dev | ROC-AUC (int8@256, batch=1) | 0,9614 |

Datos adicionales aportados en la model card:

| Metrica | Valor |
|---|---|
| F1 a 512 tokens (test, segun model card) | 0,9888 |
| Latencia CPU | ~16 ms/pagina |
| Throughput por lotes | 66,6 paginas/s |
| Velocidad relativa frente a `pdf-text-quality-small` | ~2,1x mas rapido |
| Tamano de pesos int8 ONNX | 113,2 MiB |
| Tamano de tokenizer.json | 32,8 MiB |

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo está pensado para CPU. En GPU, el consumo sería marginal (pesos int8 de 113,2 MiB más activaciones de una secuencia de 256 tokens).
- GPU recomendadas: cualquiera con suficiente memoria para el runtime elegido; no es un caso de uso que justifique A100 ni H100. Una RTX 4090 o incluso una GPU integrada puede ejecutarlo, aunque la ventaja frente a CPU es pequeña.
- Cabe en cualquier GPU de consumo e incluso en entornos sin GPU dedicada.
- Opciones de despliegue: `onnxruntime` (CPUExecutionProvider), `transformers` con PyTorch, `@huggingface/transformers` (transformers.js), y por las etiquetas del repositorio, `text-embeddings-inference` y endpoints compatibles. No se documenta soporte específico para vLLM, llama.cpp u Ollama, que no son adecuados para un encoder clasificador.
- Latencia estimada: ~16 ms por página en CPU con int8 a 256 tokens; ~66,6 páginas/s en modo por lotes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | F1 (test, 256 tokens) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tssandor/pdf-text-quality-mini` | 117,6 M | 256 (evaluado tambien a 512) | 0,9438 | MIT | Hugging Face |
| `tssandor/pdf-text-quality-small` | no disponible | 256 | 0,9888 | MIT (segun repositorio del autor) | Hugging Face |
| `mmBERT-base` (profesor de destilacion) | no disponible | no disponible | no disponible | no publicado | No publicado |

La comparativa con alternativas de otros autores no está disponible en la información proporcionada. La diferencia principal entre `mini` y `small` es el compromiso velocidad/precisión: `mini` es unas 2,1 veces más rápido en CPU a costa de unos 4,5 puntos de F1 a 256 tokens.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto, no razona y no soporta tool calling ni agentes.
- Las páginas vacías o puramente de imagen no tienen capa de texto que clasificar; el autor recomienda enrutar deterministicamente a OCR las páginas con menos de ~30 caracteres antes de llamar al modelo.
- Los resultados de benchmarks son declarados por el autor y no están verificados de forma independiente.
- El rendimiento puede degradarse en dominios muy alejados de los corpus de entrenamiento (Wikipedia, Common Pile, Common Corpus, código de GitHub).
- Riesgo de falsos negativos: texto corrupto que el modelo marque como `CLEAN` pasará al pipeline sin OCR; conviene ajustar el umbral usando `p_garbled` según el coste del error.
- Riesgo de falsos positivos: texto limpio marcado como `GARBLED` incrementa el coste de OCR innecesario; el autor afirma haberlo testeado con código, tablas y CJK vertical, pero no se detallan tasas de error por dominio.
- La ventana de evaluación principal es de 256 tokens; páginas muy largas se truncan con una estrategia cabeza-cola (75 % inicial, 25 % final), lo que puede omitir contenido intermedio corrupto.
- Sesgos específicos del modelo no documentados en la información disponible; al entrenarse sobre corpus abiertos puede heredar sesgos de representación lingüística de esas fuentes.
- Licencia MIT: permite uso comercial y modificación, pero conviene conservar el aviso de copyright original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tssandor/pdf-text-quality-mini
- Modelo hermano (tier recomendado por defecto): https://huggingface.co/tssandor/pdf-text-quality-small
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Dataset de evaluacion: https://huggingface.co/datasets/tssandor/pdf-text-quality-bench
- Datasets de entrenamiento: https://huggingface.co/datasets/wikimedia/wikipedia, https://huggingface.co/datasets/common-pile/comma_v0.1_training_dataset, https://huggingface.co/datasets/PleIAs/common_corpus, https://huggingface.co/datasets/codeparrot/github-code-clean
