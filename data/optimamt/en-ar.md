# OptimaMT/en-ar

## Resumen

OptimaMT/en-ar es un modelo de traduccion automatica ingles-arabe distribuido en formato ONNX para su uso con transformers.js y ONNX Runtime. No es un modelo entrenado desde cero: es una copia directa de Xenova/opus-mt-en-ar (revision `034a684356c1`), que a su vez es la exportacion ONNX del modelo OPUS-MT de la Universidad de Helsinki. La unica modificacion introducida por OptimaMT afecta al decoder fusionado, al que se le ha movido la proyeccion de salida fuera de sus dos ramas y se le ha aplicado el modo rapido de ONNX Runtime (`disable_quant_qdq = 1`).

El objetivo del proyecto es puramente de eficiencia en inferencia: reducir memoria y latencia sin alterar las traducciones producidas. Segun la model card, el modelo consume entre un 46 % y un 49 % menos de memoria tras la carga en Linux y Windows respectivamente, y es entre 2,3 y 2,5 veces mas rapido, manteniendo tokens de salida identicos a los del original. Forma parte de una coleccion de 51 pares de idiomas bajo el mismo enfoque.

Es relevante para desarrolladores que necesitan traduccion EN-AR embebida en aplicaciones de escritorio o entornos sin GPU, donde el ahorro de memoria y el rendimiento en CPU son criticos. El modelo se usa en produccion en OpenCircle, un traductor de pantalla de escritorio para Windows y Linux desde su version v0.1.4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Marian, OPUS-MT) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | ONNX quantized (q8 en el ejemplo de uso); decoder fusionado con `disable_quant_qdq = 1` |
| Idiomas soportados | en (ingles), ar (arabe) |
| Licencia | CC BY 4.0 |
| Formato de pesos | ONNX (`decoder_model_merged_quantized.onnx` reconstruido; resto de ficheros identicos al original) |
| Vocabulario | 62.802 tokens |
| Tamano del repo | 0,1 GB |
| Libreria | transformers.js (3.x) |
| Modelo base | Xenova/opus-mt-en-ar |

## Arquitectura y entrenamiento

La arquitectura subyacente es Marian, el sistema de traduccion neuronal de OPUS-MT desarrollado por la Universidad de Helsinki, con estructura transformer encoder-decoder y tokenizacion SentencePiece. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO; el modelo hereda el entrenamiento original de OPUS-MT y OptimaMT no ha reentrenado pesos.

La innovacion tecnica de esta version es exclusivamente de grafos y despliegue. Se ha reconstruido unicamente `onnx/decoder_model_merged_quantized.onnx`: la proyeccion de salida del decoder se ha sacado de sus dos ramas y se ha activado el modo rapido de ONNX Runtime mediante `disable_quant_qdq = 1`. El resto de ficheros son byte a byte los del export original. El resultado son los mismos pesos y los mismos tokens de salida, con menor consumo de memoria y mayor velocidad. Requiere anteponer el token de variante de destino `>>ara<<` al texto de entrada.

## Capacidades

- Traduccion de texto de ingles a arabe, unica tarea soportada por el pipeline `translation`.
- Generacion determinista en modo greedy, con salida identica a la del modelo base Xenova/opus-mt-en-ar.
- Ejecucion en CPU mediante ONNX Runtime, sin necesidad de GPU.
- Integracion en JavaScript/TypeScript via transformers.js 3.x y en Python via onnxruntime, sentencepiece y numpy.
- Uso en aplicaciones de escritorio (probado en OpenCircle para Windows y Linux).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision ni audio.
- Capacidad multilingue limitada estrictamente al par en-ar.

## Casos de uso

- Traduccion de pantalla en tiempo real: el modelo cabe en unos 282 MiB tras la carga en Linux y 256 MiB en Windows con `disable_quant_qdq = 1`, lo que permite integrarlo en utilidades de escritorio que traducen texto capturado de la pantalla sin penalizar la memoria del sistema. Es precisamente el uso que le da OpenCircle.
- Traduccion embebida en aplicaciones de escritorio Electron o Tauri: al distribuirse como ONNX de 0,1 GB y ejecutarse con transformers.js, puede empaquetarse dentro de la aplicacion sin depender de servicios externos ni de GPU.
- Preprocesado de contenido para pipelines de NLP: traduccion de documentos o textos en ingles a arabe antes de tareas posteriores de analisis, indexacion o busqueda en corpus arabes.
- Localizacion de interfaces y cadenas de aplicaciones: traduccion por lotes de textos cortos de UI en entornos con recursos limitados, aprovechando el bajo consumo de memoria y la velocidad en CPU.
- Traduccion en entornos sin conectividad o con requisitos de privacidad: al ejecutarse localmente, el texto no sale del dispositivo, lo que encaja en escenarios con datos sensibles.
- Prototipado y evaluacion de sistemas de traduccion: sirve como referencia ligera para comparar calidad y latencia frente a modelos mayores, con resultados reproducibles en FLORES-200 devtest.

## Benchmarks y rendimiento

Evaluacion sobre FLORES-200 devtest (1.012 frases), decodificacion greedy, ONNX Runtime 1.31.1, CPU, 4 hilos:

| Metrica | Valor |
|---|---|
| BLEU | 22,03 |
| chrF | 54,14 |
| Tokens identicos al original | si |
| Memoria tras carga (Linux, `disable_quant_qdq = 1`) | 527 → 282 MiB (-46 %) |
| Memoria tras carga (Windows, `disable_quant_qdq = 1`) | 504 → 256 MiB (-49 %) |
| Memoria tras carga (Linux, defaults ONNX Runtime) | 282 → 220 MiB (-22 %) |
| Memoria tras carga (Windows, defaults ONNX Runtime) | 198 → 166 MiB (-16 %) |
| Aceleracion frente al original | 2,3–2,5× |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible; no aplican a un modelo de traduccion.

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo esta pensado para CPU.
- Memoria RAM: aproximadamente 282 MiB tras la carga en Linux y 256 MiB en Windows con `disable_quant_qdq = 1`; 220 MiB y 166 MiB respectivamente con los valores por defecto de ONNX Runtime.
- GPU recomendadas: no aplica; no se documenta uso en GPU.
- Cabe en cualquier equipo de consumo: el tamano del repo es de 0,1 GB y el consumo de memoria es inferior a 300 MiB.
- Opciones de despliegue: transformers.js 3.x (JavaScript/TypeScript) y onnxruntime con sentencepiece y numpy (Python). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato y arquitectura.
- Latencia y throughput: la model card indica una aceleracion de 2,3–2,5× frente al original en CPU con 4 hilos, pero no publica valores absolutos de latencia ni de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| OptimaMT/en-ar | no disponible | no disponible | en, ar | CC BY 4.0 | ONNX | Version optimizada en memoria y velocidad; BLEU 22,03 en FLORES-200 devtest |
| Xenova/opus-mt-en-ar | no disponible | no disponible | en, ar | CC BY 4.0 | ONNX | Export original del que deriva; mismas traducciones, mayor memoria y menor velocidad |
| Helsinki-NLP/opus-mt-en-ar | no disponible | no disponible | en, ar | CC BY 4.0 | safetensors/PyTorch | Modelo OPUS-MT original en formato PyTorch; requiere framework de inferencia distinto |

## Limitaciones y advertencias

- Solo traduce de ingles a arabe; no soporta otros pares ni direccion inversa.
- Requiere anteponer el token `>>ara<<` al texto de entrada; omitirlo puede degradar la traduccion.
- Es obligatorio usar transformers.js 3.x: la version 4.3.2 divide este token, segun advierte la model card, y el problema afecta tambien al export original.
- Riesgo de alucinacion y errores propios de un modelo Marian de tamano reducido, especialmente en frases largas, terminologia especializada o texto con ruido.
- No se han publicado analisis de sesgos en la informacion disponible; al heredar el entrenamiento de OPUS-MT, arrastra los sesgos de sus datos originales.
- La licencia CC BY 4.0 permite uso comercial con atribucion; es necesario citar a OPUS-MT (Universidad de Helsinki) y el export de Xenova.
- No dispone de contexto largo documentado ni de mecanismos de control de estilo, tono o terminologia.
- El rendimiento esta medido en CPU con 4 hilos; los valores de latencia pueden variar en otros entornos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OptimaMT/en-ar
- Modelo base en Hugging Face: https://huggingface.co/Xenova/opus-mt-en-ar
- OPUS-MT original (Helsinki-NLP): https://huggingface.co/Helsinki-NLP/opus-mt-en-ar
- Repositorio del proyecto OptimaMT: https://github.com/AmerAlreyahi/OptimaMT
- Informe metodologico (REPORT.md): https://github.com/AmerAlreyahi/OptimaMT/blob/main/REPORT.md
- Script de traduccion en Python: https://github.com/AmerAlreyahi/OptimaMT/blob/main/scripts/translate.py
- Coleccion de los 51 pares de idiomas: https://huggingface.co/collections/OptimaMT/optimamt-lighter-opus-mt-onnx-models-6af228dc9cd91f015e56e869
- Resultados interactivos: https://huggingface.co/spaces/OptimaMT/results
- OpenCircle (aplicacion que lo usa en produccion): https://github.com/AmerAlreyahi/OpenCircle
