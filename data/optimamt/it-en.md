# OptimaMT/it-en

## Resumen

OptimaMT/it-en es una reexportación optimizada del modelo de traducción automática italiano-inglés Xenova/opus-mt-it-en, que a su vez deriva del modelo OPUS-MT de la Universidad de Helsinki. Lo desarrolla el proyecto OptimaMT, cuyo objetivo es reducir el coste de memoria y mejorar la velocidad de inferencia de los modelos OPUS-MT en formato ONNX sin alterar las traducciones producidas. El modelo se distribuye como un "drop-in copy": mismos pesos, mismos tokens de salida, pero con un decodificador fusionado reconstruido para aprovechar el modo rápido de ONNX Runtime.

La relevancia de esta ficha radica en su enfoque práctico: no se trata de un modelo nuevo entrenado desde cero, sino de una optimización de despliegue que reduce el consumo de memoria en aproximadamente un 50 % (de 648 a 333 MiB en Linux) manteniendo exactamente las mismas salidas que el original. Está pensado para aplicaciones de traducción en el borde (desktop, navegador, entornos con poca RAM) donde cada megabyte cuenta.

Arquitectura Marian (transformer encoder-decoder) con vocabulario de 80.379 tokens, licencia CC BY 4.0 y formato ONNX cuantizado, empaquetado para la librería transformers.js. Forma parte de una colección de 51 pares de idiomas bajo el mismo esquema de nombres `OptimaMT/<src>-<tgt>`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Marian (transformer encoder-decoder, text2text-generation) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | ONNX quantized (q8); decodificador fusionado con `disable_quant_qdq = 1` |
| Idiomas soportados | italiano (it) → inglés (en) |
| Licencia | CC BY 4.0 |
| Formato de pesos | ONNX (`onnx/decoder_model_merged_quantized.onnx` reconstruido; resto de ficheros idénticos al original) |

## Arquitectura y entrenamiento

El modelo es un Marian de traducción automática neuronal, la arquitectura estándar de la familia OPUS-MT de Helsinki-NLP. Consta de un encoder y un decoder transformer con atención estándar; el vocabulario compartido tiene 80.379 tokens. No se ha realizado ningún entrenamiento adicional en esta versión: los pesos son idénticos a los de Xenova/opus-mt-it-en en la revisión `fd0b89b9c052`, que a su vez proviene de Helsinki-NLP/opus-mt-it-en.

La innovación técnica de esta ficha no está en el entrenamiento sino en la optimización del grafo ONNX. El único fichero reconstruido es `decoder_model_merged_quantized.onnx`: la proyección de salida del decodificador se ha movido fuera de sus dos ramas (cambio únicamente de grafo) y se activa el modo rápido de ONNX Runtime mediante `disable_quant_qdq = 1`. Según la model card, esto produce una aceleración de 2,3–2,5× y reduce el uso de memoria aproximadamente a la mitad, manteniendo salidas idénticas token a token. No se documentan datos de entrenamiento (número de tokens, composición del corpus, RLHF/DPO) en la información disponible.

## Capacidades

- Traducción de texto italiano a inglés, en modo texto a texto.
- Generación determinista (greedy) con salidas idénticas al modelo original Xenova/opus-mt-it-en.
- Inferencia en navegador y en Node.js mediante transformers.js.
- Inferencia en Python mediante onnxruntime, sentencepiece y numpy.
- Ejecución en CPU con 4 hilos (resultados reportados en Linux y Windows en VM).
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No dispone de modo thinking, visión ni audio.
- Capacidad multilingüe limitada al par it→en.

## Casos de uso

- Traducción integrada en aplicaciones de escritorio: OpenCircle, un traductor de pantalla para Windows y Linux, distribuye estos modelos desde la versión v0.1.4; el bajo consumo de memoria (333 MiB tras la carga en Linux) permite mantenerlo residente junto a la aplicación principal.
- Traducción en el navegador sin backend: al cargarse vía transformers.js con `dtype: "q8"`, el modelo puede ejecutarse en el cliente y evitar enviar texto del usuario a un servidor, lo que resulta adecuado para contenido sensible.
- Preprocesado de corpus italiano en pipelines de NLP: traducción por lotes de documentos italianos a inglés antes de alimentar sistemas de búsqueda, resumen o clasificación en inglés.
- Traducción de subtítulos y transcripciones: el modelo procesa frases cortas de forma rápida en CPU, lo que encaja en flujos de subtitulado donde la latencia por segmento es crítica.
- Localización de interfaces y documentación técnica: traducción de cadenas de UI y textos de ayuda del italiano al inglés en herramientas de desarrollo, con despliegue local sin dependencia de APIs externas.
- Servicio de traducción en entornos con recursos limitados: contenedores pequeños, dispositivos de borde o máquinas virtuales sin GPU, donde el ahorro de ~300 MiB frente al modelo original es determinante.
- Traducción asistida en herramientas de atención al cliente: conversión de mensajes de usuarios italianos a inglés para agentes o sistemas que operan principalmente en inglés, con la ventaja de que las salidas son idénticas a las del modelo OPUS-MT de referencia.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| FLORES-200 devtest (1.012 frases) | BLEU 29,6 · chrF 59,75 (greedy) |
| Memoria tras carga, Linux (`disable_quant_qdq = 1`) | 648 → 333 MiB (−49 %) |
| Memoria tras carga, Windows (`disable_quant_qdq = 1`) | 626 → 311 MiB (−50 %) |
| Memoria tras carga, Linux (defaults ONNX Runtime) | 255 → 216 MiB (−15 %) |
| Memoria tras carga, Windows (defaults ONNX Runtime) | 231 → 195 MiB (−16 %) |
| Aceleración reportada | 2,3–2,5× |
| Tokens idénticos al original | sí |

Condiciones: ONNX Runtime 1.31.1, CPU, 4 hilos (Linux; Windows en VM). No se han publicado comparativas con otros modelos de traducción en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo está pensado para CPU y no requiere GPU.
- Memoria RAM tras la carga: 333 MiB en Linux y 311 MiB en Windows con `disable_quant_qdq = 1`; 216/195 MiB con los valores por defecto de ONNX Runtime.
- GPU recomendadas: no disponible; el modelo se ejecuta en CPU con 4 hilos.
- Cabe en cualquier GPU de consumo e incluso en entornos sin GPU; el tamaño del repo es de 0,1 GB.
- Opciones de despliegue: transformers.js (`@huggingface/transformers`), onnxruntime en Python (con sentencepiece y numpy), y en general cualquier runtime compatible con ONNX.
- Latencia y throughput: no se reportan cifras absolutas; solo la aceleración relativa de 2,3–2,5× frente al original.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| OptimaMT/it-en | no disponible | no disponible | it→en | CC BY 4.0 | ONNX quantized | Decodificador fusionado, −50 % memoria, mismas salidas |
| Xenova/opus-mt-it-en | no disponible | no disponible | it→en | CC BY 4.0 | ONNX | Modelo base; sin la optimización de memoria |
| Helsinki-NLP/opus-mt-it-en | no disponible | no disponible | it→en | CC BY 4.0 | safetensors/PyTorch | Modelo original de la Universidad de Helsinki |

Los tres modelos comparten pesos y arquitectura Marian; la diferencia principal es el formato de distribución y las optimizaciones de despliegue. No se dispone de datos de benchmarks comparativos con otras familias de traducción en la información proporcionada.

## Limitaciones y advertencias

- Traducción unidireccional: solo it→en; no traduce en sentido inverso ni entre otros pares.
- Sesgos conocidos: no documentados en la información disponible; al heredar los pesos de OPUS-MT, arrastra los sesgos del corpus de entrenamiento original.
- Riesgo de alucinación: presente como en cualquier modelo de traducción neuronal, especialmente en frases ambiguas o dominios especializados.
- Limitaciones de contexto: la longitud máxima de contexto no está indicada; el modelo está pensado para frases y párrafos, no para documentos largos sin segmentación.
- Restricciones de licencia: CC BY 4.0 permite uso comercial con atribución; es necesario citar a OPUS-MT (Universidad de Helsinki), a Xenova y a OptimaMT.
- Caveat de producción: las salidas son idénticas al original solo si se usa la misma configuración (greedy, `disable_quant_qdq = 1`, revisión `fd0b89b9c052`); otros ajustes pueden alterar ligeramente el resultado.
- El modelo no incluye capacidades de tool calling, agentes ni multimodalidad; no debe plantearse para esas tareas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OptimaMT/it-en
- Colección OptimaMT (51 pares): https://huggingface.co/collections/OptimaMT/optimamt-lighter-opus-mt-onnx-models-6af228dc9cd91f015e56e869
- Repositorio del proyecto: https://github.com/AmerAlreyahi/OptimaMT
- Informe metodológico: https://github.com/AmerAlreyahi/OptimaMT/blob/main/REPORT.md
- Script de traducción en Python: https://github.com/AmerAlreyahi/OptimaMT/blob/main/scripts/translate.py
- Resultados interactivos: https://huggingface.co/spaces/OptimaMT/results
- OpenCircle (aplicación que lo usa en producción): https://github.com/AmerAlreyahi/OpenCircle
- Modelo base ONNX: https://huggingface.co/Xenova/opus-mt-it-en
- Modelo original OPUS-MT: https://huggingface.co/Helsinki-NLP/opus-mt-it-en
