# OptimaMT/en-id

## Resumen

OptimaMT/en-id es un modelo de traduccion automatica ingles-indonesio derivado de Xenova/opus-mt-en-id, que a su vez es la exportacion ONNX del clasico OPUS-MT de la Universidad de Helsinki. Lo desarrolla el proyecto OptimaMT, cuyo objetivo es redistribuir los modelos OPUS-MT en formato ONNX con un decodificador fusionado mas ligero y rapido, manteniendo exactamente los mismos pesos y salidas. La arquitectura subyacente es Marian NMT, un transformer encoder-decoder de seq2seq para traduccion, con un vocabulario de 54.796 tokens.

El cambio respecto al original es puramente de grafo: se reconstruye unicamente el fichero `decoder_model_merged_quantized.onnx` moviendo la proyeccion de salida del decodificador fuera de sus dos ramas, lo que permite activar el modo rapido de ONNX Runtime (`disable_quant_qdq = 1`). Segun el autor, esto reduce el consumo de memoria tras la carga entre un 46 % y un 47 % en Linux y Windows respecto a la configuracion por defecto, y acelera la inferencia entre 2,3 y 2,5 veces, sin alterar ni un token de la traduccion resultante.

Es relevante para quien necesite traduccion EN-ID embebida en aplicaciones de escritorio o entornos con recursos limitados: el modelo ya se usa en produccion en OpenCircle, un traductor de pantalla para Windows y Linux desde su version 0.1.4. La licencia CC BY 4.0 permite uso comercial con atribucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Marian NMT (transformer encoder-decoder seq2seq) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | ONNX cuantizado (q8); fichero `decoder_model_merged_quantized.onnx` |
| Idiomas soportados | ingles (en) e indonesio (id) |
| Licencia | CC BY 4.0 |
| Formato de pesos | ONNX (transformers.js) |

## Arquitectura y entrenamiento

El modelo es un transformer encoder-decoder de traduccion basado en Marian, la implementacion usada por OPUS-MT de Helsinki-NLP. El vocabulario declarado es de 54.796 tokens, gestionado mediante SentencePiece. No se dispone de informacion sobre el numero de parametros, el volumen de tokens de entrenamiento ni la composicion del dataset en la informacion proporcionada; esos datos pertenecen al modelo original OPUS-MT y no se detallan aqui.

La innovacion tecnica de esta version es la reestructuracion del grafo ONNX del decodificador: la proyeccion de salida se saca de sus dos ramas, lo que habilita el modo rapido de ONNX Runtime. Segun la model card, con `disable_quant_qdq = 1` la memoria tras la carga pasa de 472 a 257 MiB en Linux (-46 %) y de 448 a 236 MiB en Windows (-47 %), mientras que con los valores por defecto de ONNX Runtime la reduccion es del 21 % y el 15 % respectivamente. El resto de ficheros del repositorio son identicos byte a byte al original de Xenova. No se menciona RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Traduccion de texto de ingles a indonesio, unica tarea del modelo (pipeline `translation`).
- Generacion seq2seq determinista con decodificacion greedy segun los resultados publicados.
- Inferencia en navegador y Node.js mediante transformers.js.
- Ejecucion en CPU con ONNX Runtime (probado con 1.31.1 y 4 hilos).
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No dispone de modo thinking, vision ni audio.
- Capacidad multilingue limitada exclusivamente al par en-id.

## Casos de uso

- Traduccion de pantalla en tiempo real: integrado en aplicaciones de escritorio como OpenCircle, traduce texto capturado de la pantalla de ingles a indonesio con bajo consumo de memoria (unos 257 MiB en Linux), adecuado para equipos sin GPU.
- Traduccion de documentacion tecnica: para equipos que mantienen manuales o guias en ingles y necesitan version en indonesio; el modelo procesa frases completas con calidad medida en FLORES-200 (BLEU 37,56).
- Localizacion de interfaces de usuario: traduccion de cadenas cortas de UI en pipelines de build, ejecutando el modelo en CPU dentro de CI sin necesidad de infraestructura GPU.
- Traduccion en el navegador: al estar en formato ONNX y ser compatible con transformers.js, permite traducir contenido del lado del cliente sin enviar texto a un servidor, lo que ayuda con la privacidad.
- Subtitulado y transcripcion: traduccion de subtitulos en ingles a indonesio en herramientas de postproduccion, aprovechando la velocidad mejorada (2,3-2,5x) para procesar lotes grandes.
- Traduccion de correo y mensajeria: integracion en clientes de correo o chats para usuarios indonesios que reciben comunicaciones en ingles, con latencia baja en CPU.
- Procesamiento por lotes de corpus: traduccion masiva de datasets en ingles a indonesio para entrenamiento o analisis, donde el menor uso de memoria permite ejecutar varias instancias en paralelo en el mismo servidor.

## Benchmarks y rendimiento

| Benchmark | Resultado |
|---|---|
| FLORES-200 devtest (1.012 frases), BLEU | 37,56 |
| FLORES-200 devtest (1.012 frases), chrF | 64,66 |
| Memoria tras carga, Linux, `disable_quant_qdq = 1` | 257 MiB (desde 472 MiB) |
| Memoria tras carga, Windows, `disable_quant_qdq = 1` | 236 MiB (desde 448 MiB) |
| Memoria tras carga, Linux, valores por defecto | 201 MiB (desde 254 MiB) |
| Memoria tras carga, Windows, valores por defecto | 154 MiB (desde 181 MiB) |
| Aceleracion declarada | 2,3-2,5x |
| Tokens identicos al original | si |

Las metricas de calidad (BLEU y chrF) son las mismas que las del modelo original, ya que las salidas son identicas token a token. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K) en la informacion disponible, algo esperable al tratarse de un modelo de traduccion.

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo esta pensado para inferencia en CPU. Memoria RAM tras la carga: 257 MiB en Linux y 236 MiB en Windows con `disable_quant_qdq = 1`; 201 MiB y 154 MiB con los valores por defecto de ONNX Runtime.
- GPU recomendadas: no aplica; no se documenta uso de GPU. Cualquier GPU compatible con ONNX Runtime serviria, pero no hay datos de rendimiento.
- Cabe en cualquier equipo consumer: el consumo de memoria es inferior a 300 MiB, por lo que funciona en portatiles modestos y en el navegador.
- Opciones de despliegue: transformers.js (navegador y Node.js) y ONNX Runtime en Python mediante `translate.py` (onnxruntime, sentencepiece, numpy). No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se publican cifras absolutas de latencia o tokens por segundo; solo la aceleracion relativa de 2,3-2,5x frente al original y las condiciones de prueba (ONNX Runtime 1.31.1, CPU, 4 hilos).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad EN-ID | Licencia | Formato |
|---|---|---|---|---|---|
| OptimaMT/en-id | no disponible | no disponible | BLEU 37,56 / chrF 64,66 en FLORES-200 | CC BY 4.0 | ONNX |
| Xenova/opus-mt-en-id (original) | no disponible | no disponible | Identica (mismos tokens) | CC BY 4.0 | ONNX |
| Helsinki-NLP/opus-mt-en-id | no disponible | no disponible | Base del anterior; sin metricas en esta informacion | CC BY 4.0 | PyTorch |

La ventaja de OptimaMT/en-id frente a Xenova/opus-mt-en-id es el menor consumo de memoria (hasta un 47 % menos) y la mayor velocidad con `disable_quant_qdq = 1`, sin perdida de calidad. Frente al OPUS-MT original en PyTorch, la version ONNX permite despliegue en navegador y CPU sin dependencias de framework de deep learning. No se dispone de datos de otros modelos de traduccion EN-ID en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo especializado exclusivamente en traduccion en-id; no sirve para otras tareas de generacion.
- Solo cubre el par ingles-indonesio; no traduce a otros idiomas.
- No se documentan sesgos especificos, pero al heredar los pesos de OPUS-MT puede reproducir sesgos presentes en los corpus de entrenamiento originales.
- Riesgo de alucinacion y de traducciones incorrectas en dominios especializados (terminologia tecnica, juridica o medica) no representados en el corpus de entrenamiento; no hay datos sobre su cobertura.
- La licencia CC BY 4.0 permite uso comercial siempre que se atribuya la autoria (Universidad de Helsinki y los autores de la exportacion ONNX).
- El rendimiento optimo requiere configurar `disable_quant_qdq = 1` en las opciones de sesion de ONNX Runtime; con los valores por defecto la mejora de memoria es menor.
- No se especifica la longitud maxima de secuencia de entrada; textos muy largos pueden requerir segmentacion.
- La fecha de creacion del repositorio (2026) y el bajo numero de descargas (210) sugieren un proyecto reciente con poca validacion externa.

## Enlaces

- Hugging Face: https://huggingface.co/OptimaMT/en-id
- Repositorio del proyecto OptimaMT: https://github.com/AmerAlreyahi/OptimaMT
- Informe metodologico: https://github.com/AmerAlreyahi/OptimaMT/blob/main/REPORT.md
- Script de traduccion en Python: https://github.com/AmerAlreyahi/OptimaMT/blob/main/scripts/translate.py
- Resultados interactivos: https://huggingface.co/spaces/OptimaMT/results
- Coleccion con los 51 pares: https://huggingface.co/collections/OptimaMT/optimamt-lighter-opus-mt-onnx-models-6af228dc9cd91f015e56e869
- Aplicacion OpenCircle: https://github.com/AmerAlreyahi/OpenCircle
- Modelo base ONNX: https://huggingface.co/Xenova/opus-mt-en-id
- OPUS-MT original: https://huggingface.co/Helsinki-NLP/opus-mt-en-id
