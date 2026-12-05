# OptimaMT/ko-en

## Resumen
OptimaMT/ko-en es un modelo de traduccion automatica coreano-ingles publicado por OptimaMT, un proyecto que redistribuye versiones optimizadas de los modelos OPUS-MT de la Universidad de Helsinki en formato ONNX para su uso con Transformers.js. Se trata de una copia directa de Xenova/opus-mt-ko-en (revision `d9fa1ac60082`) en la que unicamente se ha reconstruido el decodificador fusionado cuantizado, aplicando el modo rapido de ONNX Runtime (`disable_quant_qdq = 1`) y moviendo la proyeccion de salida fuera de sus dos ramas. El resto de archivos son identicos byte a byte al original.

El modelo resuelve traduccion de texto coreano a ingles con una arquitectura Marian (transformer encoder-decoder) y un vocabulario de 65.001 tokens. Su relevancia practica esta en el consumo de memoria: tras la carga, el modelo pasa de 545 a 291 MiB en Linux (-47 %) y de 520 a 265 MiB en Windows (-49 %), manteniendo exactamente los mismos tokens de salida que el original. Segun el autor, el modo rapido de ONNX Runtime ofrece entre 2,3 y 2,5 veces mas velocidad.

El repo ocupa 0,1 GB y esta pensado para inferencia en navegador o en aplicaciones de escritorio. De hecho, el autor indica que estos modelos se usan en produccion en OpenCircle, un traductor de pantalla de escritorio para Windows y Linux desde la version v0.1.4. La licencia es CC BY 4.0, heredada de los pesos OPUS-MT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Marian (transformer encoder-decoder) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | ONNX cuantizado (q8 en el ejemplo de uso); `disable_quant_qdq = 1` como opcion de sesion |
| Idiomas soportados | coreano (ko) y ingles (en) |
| Licencia | CC BY 4.0 |
| Formato de pesos | ONNX (`onnx/decoder_model_merged_quantized.onnx` y resto de archivos del export original) |
| Vocabulario | 65.001 tokens |
| Tamano del repo | 0,1 GB |
| Libreria | transformers.js |
| Modelo base | Xenova/opus-mt-ko-en (revision `d9fa1ac60082`) |

## Arquitectura y entrenamiento
La arquitectura es Marian, el sistema de traduccion neuronal de OPUS-MT basado en transformer encoder-decoder. No se dispone de informacion sobre el numero de parametros, el volumen de tokens de entrenamiento ni la composicion del dataset en la informacion proporcionada; esos datos corresponden al modelo original de Helsinki-NLP y no se detallan en esta ficha.

La innovacion tecnica de esta version no esta en el entrenamiento, sino en la exportacion e inferencia. Se ha reconstruido unicamente el decodificador fusionado cuantizado aplicando el modo rapido de ONNX Runtime (`disable_quant_qdq = 1`) y se ha movido la proyeccion de salida del decodificador fuera de sus dos ramas, un cambio exclusivamente de grafo. El resultado es una reduccion de memoria de entre el 47 % y el 49 % con `disable_quant_qdq = 1` y de entre el 16 % y el 22 % con los valores por defecto de ONNX Runtime, sin alterar los tokens generados. No se menciona RLHF, DPO ni decodificacion especulativa.

## Capacidades
- Traduccion de texto de coreano a ingles, unica tarea del pipeline `translation`.
- Generacion determinista con decodificacion greedy segun la evaluacion publicada.
- Inferencia en navegador y en aplicaciones de escritorio mediante Transformers.js y ONNX Runtime.
- Ejecucion en CPU: los resultados se obtuvieron con ONNX Runtime 1.31.1 en CPU con 4 hilos.
- Soporte de cuantizacion q8 en el ejemplo de uso de Transformers.js.
- No soporta tool calling, agentes, vision, audio ni modo de razonamiento.
- Capacidad multilingue limitada al par ko-en.

## Casos de uso
- Traduccion de pantalla en escritorio: integrado en OpenCircle para Windows y Linux, el modelo traduce texto capturado de la pantalla en tiempo real; su bajo consumo (265-291 MiB tras la carga) lo hace adecuado para ejecutarse en segundo plano en equipos de usuario final.
- Traduccion en navegador sin backend: con Transformers.js y `dtype: "q8"` se puede desplegar un traductor ko-en completamente en el cliente, sin enviar texto a un servidor, lo que reduce costes y mejora la privacidad.
- Localizacion de contenido coreano: traduccion de documentacion, articulos o subtitulos de coreano a ingles en pipelines por lotes, con la ventaja de que los tokens de salida son identicos al modelo original de Xenova.
- Preprocesado para pipelines de NLP: traduccion previa de texto coreano a ingles para alimentar modelos de analisis de sentimiento, clasificacion o busqueda que solo esten disponibles en ingles.
- Herramientas de accesibilidad: traduccion de interfaces o mensajes de aplicaciones coreanas para usuarios angloparlantes dentro de una aplicacion de escritorio ligera.
- Prototipado rapido de sistemas de traduccion: al ser un drop-in de Xenova/opus-mt-ko-en con la misma salida, sirve para comparar consumo de memoria y latencia frente al original sin cambiar el codigo de integracion.

## Benchmarks y rendimiento
Los unicos datos publicados corresponden a la evaluacion en FLORES-200 devtest (1.012 frases) con decodificacion greedy, que segun el autor produce las mismas traducciones que el modelo original.

| Metrica | Valor |
|---|---|
| BLEU (FLORES-200 devtest, greedy) | 19,22 |
| chrF (FLORES-200 devtest, greedy) | 48,81 |
| Memoria tras carga, Linux, `disable_quant_qdq = 1` | 545 → 291 MiB (-47 %) |
| Memoria tras carga, Windows, `disable_quant_qdq = 1` | 520 → 265 MiB (-49 %) |
| Memoria tras carga, Linux, valores por defecto | 291 → 228 MiB (-22 %) |
| Memoria tras carga, Windows, valores por defecto | 200 → 169 MiB (-16 %) |
| Tokens identicos al original | si |
| Aceleracion del modo rapido | 2,3-2,5× |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de razonamiento en la informacion disponible, ya que el modelo solo realiza traduccion.

## Requisitos de hardware
- VRAM/RAM estimada: entre 169 y 291 MiB tras la carga segun plataforma y configuracion de ONNX Runtime; el repo completo ocupa 0,1 GB.
- GPU recomendadas: no requiere GPU; los resultados publicados son de ejecucion en CPU con 4 hilos.
- Cabe en cualquier GPU de consumo e incluso en entornos sin GPU dedicada, dado su reducido consumo de memoria.
- Opciones de despliegue: Transformers.js (`@huggingface/transformers`) con ONNX Runtime, y el script `translate.py` basado en onnxruntime, sentencepiece y numpy. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se publican cifras absolutas de latencia o tokens por segundo; solo la aceleracion relativa de 2,3-2,5× del modo rapido frente a los valores por defecto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| OptimaMT/ko-en | no disponible | no disponible | ko, en | CC BY 4.0 | ONNX | Version optimizada en memoria del export de Xenova |
| Xenova/opus-mt-ko-en | no disponible | no disponible | ko, en | CC BY 4.0 | ONNX | Modelo base; misma salida, mayor consumo de memoria |
| Helsinki-NLP/opus-mt-ko-en | no disponible | no disponible | ko, en | CC BY 4.0 | safetensors/PyTorch | Pesos originales de OPUS-MT; requiere conversion a ONNX para Transformers.js |

No se dispone de datos de parametros ni de contexto para ninguno de los tres modelos en la informacion proporcionada.

## Limitaciones y advertencias
- Solo traduce de coreano a ingles; no cubre la direccion inversa ni otros pares idiomaticos.
- No se dispone de informacion sobre sesgos, dominio de entrenamiento ni cobertura terminologica; al heredar los pesos de OPUS-MT, arrastra las limitaciones del modelo original.
- Riesgo de alucinacion y de traducciones literales en textos especializados, dominios tecnicos o lenguaje coloquial, sin datos publicados que lo cuantifiquen.
- Longitud de contexto no documentada; no se recomienda para documentos largos sin fragmentacion previa.
- La licencia CC BY 4.0 permite uso comercial con atribucion; es necesario citar a OPUS-MT (Universidad de Helsinki) y respetar los creditos del export de Xenova.
- El rendimiento publicado (BLEU 19,22, chrF 48,81) es moderado y corresponde a un unico conjunto de evaluacion; conviene validar en el dominio concreto antes de produccion.
- La optimizacion depende de la opcion `disable_quant_qdq = 1` de ONNX Runtime; con los valores por defecto la reduccion de memoria es menor (16-22 %).

## Enlaces
- Hugging Face: https://huggingface.co/OptimaMT/ko-en
- Modelo base en Hugging Face: https://huggingface.co/Xenova/opus-mt-ko-en
- Pesos originales OPUS-MT: https://huggingface.co/Helsinki-NLP/opus-mt-ko-en
- Repositorio del proyecto: https://github.com/AmerAlreyahi/OptimaMT
- Informe metodologico: https://github.com/AmerAlreyahi/OptimaMT/blob/main/REPORT.md
- Script de traduccion en Python: https://github.com/AmerAlreyahi/OptimaMT/blob/main/scripts/translate.py
- Resultados interactivos: https://huggingface.co/spaces/OptimaMT/results
- Coleccion con los 51 pares: https://huggingface.co/collections/OptimaMT/optimamt-lighter-opus-mt-onnx-models-6af228dc9cd91f015e56e869
- Aplicacion OpenCircle: https://github.com/AmerAlreyahi/OpenCircle
