# Younicorn/bert-base-multilingual-cased-ner-hrl-ONNX

## Resumen
`bert-base-multilingual-cased-ner-hrl-ONNX` es una publicacion de grafos ONNX cuantizados del modelo `Xenova/bert-base-multilingual-cased-ner-hrl`, un BERT base multilingue con cabecera de clasificacion de tokens para reconocimiento de entidades nombradas (NER), derivado a su vez del modelo original `Davlan/bert-base-multilingual-cased-ner-hrl`. El autor de esta conversion es el usuario de Hugging Face Younicorn, que publica todas las precisiones en un unico repositorio bajo la convencion `onnx/{componente}_{precision}.onnx` con pesos externos (`*.onnx_data`).

La relevancia de esta ficha es de despliegue, no de investigacion: el modelo base es un BERT multilingue de 12 capas y aproximadamente 177 millones de parametros, con ventana de 512 tokens, y esta version ofrece cinco grafos ONNX (fp16, q8f16, fp8, int16 y q4f16) que reducen el tamano del artefacto de 355 MB a 178 MB y permiten ejecucion en GPU, CPU, WebGPU, WASM, NPU y TensorRT. El repositorio ocupa 1,7 GB en total y acumula 93 descargas en el momento de redactar esta ficha.

La licencia AFL-3.0 heredada del modelo base impone obligaciones de reciprocidad que cualquier equipo debe revisar antes de integrar el modelo en producto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (transformer encoder) base, cased, multilingue, con cabecera de token classification (NER) |
| Parametros totales | No disponible en la informacion proporcionada; el modelo base BERT base multilingue ronda los 177 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada; el modelo base BERT admitido es de 512 tokens |
| Tipos de cuantizacion | fp16, q8f16 (8 bits de pesos, computo fp16), fp8 (E4M3 W8A8), int16 (activaciones int16, pesos int8, A16W8), q4f16 (4 bits de pesos, computo fp16) |
| Idiomas soportados | No disponible en la informacion proporcionada (el campo `language` de la model card contiene valores no linguisticos: "ner" y "hrl") |
| Licencia | AFL-3.0 |
| Formato de pesos | ONNX (`*.onnx` mas pesos externos `*.onnx_data`) |

## Arquitectura y entrenamiento
El artefacto no entrena ningun modelo nuevo: empaqueta grafos ONNX equivalentes a `Xenova/bert-base-multilingual-cased-ner-hrl`, que a su vez es la exportacion del modelo original `Davlan/bert-base-multilingual-cased-ner-hrl`. La arquitectura subyacente es un encoder BERT base multilingue con tokenizacion cased y una capa de clasificacion secuencial que etiqueta tokens, tarea típica de reconocimiento de entidades nombradas.

No se han publicado en la informacion disponible datos sobre el corpus de entrenamiento, el numero de tokens, la composicion del dataset ni el uso de RLHF o DPO. La unica informacion tecnica relevante procede del proceso de conversion: el autor genero grafos en varias precisiones y descarto las variantes que perdian calidad o no aportaban ganancias. Los grafos float32, referencia a partir de la cual se construyen los demas, no se publican. La fidelidad medida respecto a float32 (similitud coseno de salidas sobre entradas reales) es de 1,000 en todas las precisiones publicadas, es decir, identica.

## Capacidades
- Clasificacion de tokens orientada a reconocimiento de entidades nombradas (NER) en texto.
- Generacion de secuencias de etiquetas por token, adecuada para extraer personas, organizaciones, localizaciones y similares segun el esquema del modelo base.
- Capacidad multilingue heredada del BERT base multilingue cased; el conjunto exacto de idiomas no esta documentado en el repositorio.
- Ejecucion en entornos web mediante ONNX Runtime WebGPU y WASM (se requiere `onnxruntime-web` 1.30 o superior para el proveedor WebGPU actual; la importacion generica `onnxruntime-web` mantiene un proveedor WebGPU antiguo que falla con las capas de 8 bits `q8f16` y da salidas incorrectas en algunos grafos `fp16`).
- Ejecucion en NPU, CPU y WebNN con la variante `int16`.
- Ejecucion acelerada con TensorRT y CUDA con la variante `fp8`.
- No soporta tool calling, agentes, vision, audio ni modo de razonamiento: es un modelo discriminativo de etiquetado de tokens.

## Casos de uso
- Pipeline de extraccion de entidades en documentos empresariales multilingues: el modelo etiqueta tokens sobre paginas de facturas, contratos o correos y se integra con un orquestador que agrupa y normaliza las entidades. Su ventana de contexto heredada (512 tokens en BERT base) obliga a trocear documentos largos.
- Anonimizacion automatica de texto antes de enviarlo a servicios externos: detectar entidades personales y sustituirlas por marcadores en un paso previo, con latencia baja al ejecutarse en CPU o NPU mediante `int16`.
- Procesamiento de texto en el navegador con WebGPU o WASM: la disponibilidad de grafos `fp16`, `q8f16` y `q4f16` permite etiquetar entidades en cliente sin enviar datos al servidor, util para aplicaciones de privacidad reforzada.
- Enriquecimiento de corpus para busquedas y sistemas de recomendacion: extraer entidades de millones de documentos y almacenarlas como metadatos indexables. Con `q4f16` (233 MB) y `q8f16` (275 MB) se reduce el coste por instancia desplegada.
- Clasificacion de tickets de soporte: identificar clientes, productos y ubicaciones mencionados en tickets multilingues para enrutarlos a colas especializadas.
- Servicio de microetiquetado de entradas en aplicaciones moviles y de escritorio embebidas mediante ONNX Runtime con el proveedor CPU, NPU o WebNN.
- Ejecucion en produccion sobre GPU de datacenter con TensorRT: el grafo `fp8` alcanza 228,9 textos por segundo (ganancia sobre `fp16` medida en el procesador TensorRT) con 519 MB de memoria en proceso.

## Benchmarks y rendimiento

| Precision | Tamano | Plataformas | Calidad NER (dataset ner-fr, % de score) | Fidelidad vs float32 | Velocidad | Memoria |
|---|---|---|---|---|---|---|
| fp16 | 355 MB | GPU, CPU, WebGPU, WASM | 55,05 | 1,000 | 184,6 textos/s (GPU) | 623 MB |
| q8f16 | 275 MB | GPU, CPU, WebGPU, WASM | 55,06 | 1,000 | 167,9 textos/s (GPU) | 523 MB |
| fp8 | 178 MB | TensorRT, CUDA | 54,57 | 1,000 | 228,9 textos/s | 519 MB |
| int16 | 455 MB | NPU, CPU, WebNN, WASM | 55,11 | 1,000 | No medido en sus condiciones | No medido en sus condiciones |
| q4f16 | 233 MB | GPU, CPU, WebGPU, WASM | 54,31 | 1,000 | 220,3 textos/s (GPU) | 445 MB |

Las mediciones se realizaron en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29. La velocidad y memoria de `fp8` son la ganancia sobre `fp16` en TensorRT aplicada a la fila `fp16`. El tamano indicado es el que carga un programa: un decodificador fusionado o su pareja dividida, no ambos. Las celdas vacias de `int16` corresponden a precisiones no medidas en sus propias condiciones. La memoria es la del proceso bajo carga ligera; lotes mayores o el pool de memoria por defecto de ONNX Runtime consumen mas.

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks fuera del NER sobre `ner-fr` citado por el autor.

## Requisitos de hardware
- VRAM estimada para inferencia: entre aproximadamente 445 MB y 623 MB de memoria de proceso segun la precision (`q4f16` la menor, `fp16` la mayor), en carga ligera.
- GPU recomendadas: el autor midio con una RTX 4070 Ti (12 GB); tambien funciona en GPU de datacenter con TensorRT y CUDA (`fp8`) y en GPU CUDA genericas para `fp16`/`q8f16`/`q4f16`.
- Cabe en GPU de consumo: si, y sobradamente; cualquier GPU con soporte CUDA y al menos 1 GB de VRAM libre puede ejecutar los grafos. Tambien se contempla ejecucion en NPU (variante `int16`).
- Opciones de despliegue: ONNX Runtime (Python, C++, C#), `onnxruntime-web` 1.30+ con WebGPU o WASM, WebNN, TensorRT, CUDA y transformers.js.
- Latencia y throughput estimados: 167,9 a 228,9 textos por segundo en GPU segun la precision (con ONNX Runtime 1.29 en una RTX 4070 Ti y un i7-8700K para las variantes de CPU).
- Tamanos de artefacto: entre 178 MB (`fp8`) y 455 MB (`int16`); el repositorio completo suma 1,7 GB.
- El uso en navegador requiere atencion: la importacion `onnxruntime-web` clasica no carga `q8f16` y produce salidas incorrectas en algunos grafos `fp16`; hay que importar `onnxruntime-web/webgpu` 1.30 o superior y crear la sesion con `executionProviders: ["webgpu"]`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especialidad | Licencia | Formato y disponibilidad |
|---|---|---|---|---|---|
| Younicorn/bert-base-multilingual-cased-ner-hrl-ONNX | No disponible | No disponible (BERT base, 512 tokens) | NER multilingue | AFL-3.0 | ONNX cuantizado en 5 precisiones, 1,7 GB de repo |
| Xenova/bert-base-multilingual-cased-ner-hrl | No disponible | 512 tokens (BERT base) | NER multilingue | AFL-3.0 | Modelo base del que derivan estos grafos |
| Davlan/bert-base-multilingual-cased-ner-hrl | No disponible | 512 tokens (BERT base) | NER multilingue | No disponible en la informacion | Repositorio original del modelo |

No disponible informacion adicional sobre benchmarks comparativos con alternativas como XLM-R o mBERT-ner de otros autores.

## Limitaciones y advertencias
- Sesgos: no se documentan, pero al ser un modelo NER entrenado sobre corpus etiquetados puede reproducir sesgos de anotacion en nombres propios, genero y geografia.
- Riesgo de alucinacion: no aplica estrictamente por ser un modelo discriminativo de etiquetado, pero puede producir falsos positivos o negativos en entidades no presentes en sus datos de entrenamiento, especialmente en dominios muy tecnicos.
- Limitaciones de contexto: no hay datos publicados en la ficha; el modelo base BERT base tiene una ventana de 512 tokens, por lo que documentos largos deben trocearse.
- Idiomas: el campo `language` de la model card contiene valores invalidos ("ner", "hrl"), por lo que no hay lista verificable de idiomas soportados; aunque el BERT base original es multilingue, no se cuantifica cobertura ni calidad por idioma.
- Licencia: AFL-3.0, con obligaciones de reciprocidad (compartir derivados, atribucion y otras clausulas); revisar compatibilidad con uso comercial antes de integrarla en producto cerrado.
- Caveats de produccion: la variante `q4f16` reduce la calidad de 55,05 a 54,31 (perdida de 0,74 puntos) y la `fp8` de 55,05 a 54,57; para maximizar calidad usar `fp16`, `q8f16` o `int16`.
- El grafo float32 de referencia no esta publicado, de modo que no es posible reproducir la fidelidad declarada por el autor a partir del repositorio.
- La variante `fp8` esta limitada a TensorRT y CUDA; no funciona en CPU ni navegador.
- En navegador, la importacion erronea de `onnxruntime-web` provoca silenciosamente salidas incorrectas en `fp16`.
- El repositorio acumula 0 likes y 93 descargas, con ultima actualizacion reciente: la comunidad no lo ha validado de forma extensiva, lo que aumenta el riesgo de problemas no documentados.

## Enlaces
- Repositorio ONNX: https://huggingface.co/Younicorn/bert-base-multilingual-cased-ner-hrl-ONNX
- Modelo base del que deriva la conversion: https://huggingface.co/Xenova/bert-base-multilingual-cased-ner-hrl
- Modelo original: https://huggingface.co/Davlan/bert-base-multilingual-cased-ner-hrl
- ONNX Runtime Web: https://www.npmjs.com/package/onnxruntime-web
- No se han encontrado papers, blogs ni demos adicionales en la informacion proporcionada.
