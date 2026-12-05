# OptimaMT/it-es

## Resumen

OptimaMT/it-es es una conversión a ONNX del modelo de traducción automática Xenova/opus-mt-it-es, que a su vez es una exportación del modelo OPUS-MT it→es de la Universidad de Helsinki. El modelo traduce texto de italiano a español y está empaquetado específicamente para su uso con transformers.js y ONNX Runtime, lo que permite ejecutarlo en entornos JavaScript (navegador o Node.js) sin necesidad de infraestructura Python. La innovación de esta versión concreta es la reconstrucción del decoder fusionado cuantizado con el modo rápido de ONNX Runtime (`disable_quant_qdq = 1`), que reduce el consumo de memoria entre un 46 % y un 49 % en Linux y Windows respectivamente, manteniendo exactamente las mismas traducciones que el original.

Se trata de un modelo Marian de traducción neuronal con 59.031 tokens de vocabulario, distribuido bajo licencia CC BY 4.0. El repositorio ocupa 0,1 GB y solo se ha reconstruido el fichero `onnx/decoder_model_merged_quantized.onnx`; el resto de ficheros son idénticos byte a byte al original. Es relevante para desarrolladores que necesitan traducción italiano-español de baja latencia y bajo consumo de memoria en aplicaciones de escritorio o web, como demuestra su uso en producción en la aplicación OpenCircle.

La calidad se ha validado sobre FLORES-200 devtest (1.012 frases) con un BLEU de 21,72 y un chrF de 51,17 en decodificación greedy, idénticos a los del modelo base. No es un modelo generativo de propósito general: es un traductor especializado, pequeño y optimizado para inferencia en CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Marian, OPUS-MT) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | ONNX cuantizado (q8); decoder fusionado cuantizado con modo rápido de ONNX Runtime |
| Idiomas soportados | italiano (it), español (es) |
| Licencia | CC BY 4.0 |
| Formato de pesos | ONNX (transformers.js) |
| Vocabulario | 59.031 tokens |
| Tamano del repositorio | 0,1 GB |
| Modelo base | Xenova/opus-mt-it-es (revision 0eba27fe6da2) |
| Modelo original | Helsinki-NLP/opus-mt-it-es |

## Arquitectura y entrenamiento

El modelo es un transformer encoder-decoder de la familia Marian, el mismo que emplea OPUS-MT de la Universidad de Helsinki para traducción automática neuronal. La arquitectura es la original de OPUS-MT; esta ficha no introduce cambios en los pesos ni en el entrenamiento. Los datos de entrenamiento (número de tokens, composición del corpus, uso de RLHF o DPO) no están disponibles en la información proporcionada.

La única modificación técnica respecto al modelo base es de grafo: se reconstruyó el decoder fusionado cuantizado moviendo la proyección de salida fuera de sus dos ramas y activando el modo rápido de ONNX Runtime (`disable_quant_qdq = 1`). Esto no altera los pesos ni los tokens generados —el autor confirma tokens idénticos— pero reduce el consumo de memoria tras la carga de 501 a 271 MiB en Linux (−46 %) y de 478 a 246 MiB en Windows (−49 %), y acelera la inferencia entre 2,3 y 2,5 veces según el autor. Con los valores por defecto de ONNX Runtime la reducción es menor (−21 % en Linux, −15 % en Windows). La validación se realizó con ONNX Runtime 1.31.1 en CPU con 4 hilos.

## Capacidades

- Traducción automática de italiano a español, tarea única del modelo.
- Generación de texto condicionada a la tarea de traducción (text2text-generation).
- Ejecución en navegador y en Node.js mediante transformers.js.
- Inferencia en CPU con ONNX Runtime, sin necesidad de GPU.
- Integración en aplicaciones de escritorio (usado en producción por OpenCircle en Windows y Linux).
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No dispone de modo thinking, visión ni audio.
- Multilingüe únicamente en el par it→es; no traduce otros pares.

## Casos de uso

- Traducción de pantalla en tiempo real: el modelo se integra en aplicaciones de escritorio como OpenCircle para traducir texto en pantalla del italiano al español con bajo consumo de memoria (271 MiB en Linux con modo rápido), adecuado para equipos sin GPU.
- Traducción en el navegador: al ejecutarse con transformers.js y ONNX, puede desplegarse del lado del cliente sin enviar texto a un servidor, útil para privacidad en herramientas web de traducción.
- Localización de documentación técnica: traducción por lotes de manuales y guías del italiano al español en pipelines automatizados, con BLEU 21,72 sobre FLORES-200 como referencia de calidad.
- Atención al cliente en italiano: traducción de mensajes entrantes de usuarios italianos a español para agentes hispanohablantes, con inferencia en CPU de baja latencia.
- Subtitulado y transcripción: traducción de subtítulos o transcripciones italianas a español en herramientas de accesibilidad, aprovechando el bajo coste de memoria.
- Procesamiento de correo electrónico: traducción automática de correos comerciales entre socios italianos y equipos españoles dentro de un flujo de trabajo interno.
- Aplicaciones móviles o de escritorio con recursos limitados: el tamaño de 0,1 GB y la ejecución en CPU permiten embeberlo en clientes ligeros sin servidor dedicado.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado |
|---|---|---|
| FLORES-200 devtest (1.012 frases) | BLEU (greedy) | 21,72 |
| FLORES-200 devtest (1.012 frases) | chrF (greedy) | 51,17 |
| Memoria tras carga, Linux, modo rápido | MiB | 501 → 271 (−46 %) |
| Memoria tras carga, Windows, modo rápido | MiB | 478 → 246 (−49 %) |
| Memoria tras carga, Linux, valores por defecto | MiB | 269 → 211 (−21 %) |
| Memoria tras carga, Windows, valores por defecto | MiB | 190 → 161 (−15 %) |
| Velocidad de inferencia | factor | 2,3–2,5× más rápido (modo rápido) |

Las traducciones son idénticas a las del modelo original. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que no aplican a un modelo de traducción especializado.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; ejecución en CPU. Consumo de memoria RAM tras la carga entre 161 y 271 MiB según plataforma y configuración.
- GPU recomendadas: no aplica; el modelo está optimizado para CPU.
- Cabe en cualquier GPU consumer, pero no es necesario usarla.
- Opciones de despliegue: transformers.js con ONNX Runtime (navegador y Node.js), y script Python con onnxruntime, sentencepiece y numpy (`translate.py`).
- Latencia y throughput: el autor reporta una aceleración de 2,3–2,5× con el modo rápido frente a la configuración por defecto, medida con ONNX Runtime 1.31.1 en CPU con 4 hilos. No se proporcionan valores absolutos de latencia o throughput.
- Requiere ONNX Runtime 1.31.1 o compatible para aprovechar `disable_quant_qdq = 1`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (FLORES-200) | Licencia | Formato |
|---|---|---|---|---|---|
| OptimaMT/it-es | no disponible | no disponible | BLEU 21,72 / chrF 51,17 | CC BY 4.0 | ONNX (transformers.js) |
| Xenova/opus-mt-it-es | no disponible | no disponible | misma salida que OptimaMT/it-es | CC BY 4.0 | ONNX |
| Helsinki-NLP/opus-mt-it-es | no disponible | no disponible | no disponible en esta ficha | CC BY 4.0 | PyTorch (safetensors/bin) |

La diferencia principal frente a Xenova/opus-mt-it-es es el consumo de memoria y la velocidad: OptimaMT reduce la memoria entre un 46 % y un 49 % con el modo rápido. Frente al original de Helsinki-NLP, OptimaMT ofrece el mismo contenido traducido en formato ONNX listo para transformers.js. No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Modelo especializado exclusivamente en traducción it→es; no sirve para otras tareas ni pares de idiomas.
- Riesgo de alucinación y errores de traducción inherentes a un modelo Marian de tamaño reducido, especialmente en textos técnicos, jerga o dominios especializados.
- No se han publicado datos sobre sesgos; al derivar de OPUS-MT, puede heredar sesgos de los corpus de entrenamiento originales.
- Longitud de contexto no documentada; textos largos pueden requerir segmentación.
- La licencia CC BY 4.0 permite uso comercial con atribución; es obligatorio citar a los autores originales (Universidad de Helsinki) y mantener la atribución.
- El rendimiento óptimo (2,3–2,5× y menor memoria) depende de activar `disable_quant_qdq = 1` en ONNX Runtime 1.31.1; con la configuración por defecto la mejora es menor.
- Solo se ha reconstruido el decoder fusionado cuantizado; el resto de ficheros son idénticos al original, por lo que cualquier limitación del modelo base se mantiene.
- Validación realizada en CPU con 4 hilos; el rendimiento en otros entornos puede variar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OptimaMT/it-es
- Modelo base (Xenova): https://huggingface.co/Xenova/opus-mt-it-es
- Modelo original (Helsinki-NLP): https://huggingface.co/Helsinki-NLP/opus-mt-it-es
- Repositorio OptimaMT: https://github.com/AmerAlreyahi/OptimaMT
- Colección de los 51 pares: https://huggingface.co/collections/OptimaMT/optimamt-lighter-opus-mt-onnx-models-6af228dc9cd91f015e56e869
- Informe técnico (REPORT.md): https://github.com/AmerAlreyahi/OptimaMT/blob/main/REPORT.md
- Resultados interactivos: https://huggingface.co/spaces/OptimaMT/results
- Script de traducción en Python: https://github.com/AmerAlreyahi/OptimaMT/blob/main/scripts/translate.py
- Aplicación OpenCircle: https://github.com/AmerAlreyahi/OpenCircle
