# Younicorn/punctuation_fullstop_truecase_romance-ONNX

## Resumen

`punctuation_fullstop_truecase_romance-ONNX` es una distribucion en formato ONNX del modelo `1-800-BAD-CODE/punctuation_fullstop_truecase_romance`, un modelo de restauracion de puntuacion, insercion de puntos finales y truecasing (recuperacion de mayusculas) especializado en lenguas romanicas. El repositorio lo publica el usuario Younicorn y no entrena un modelo nuevo: convierte los pesos del modelo base a grafos ONNX en multiples precisiones para su despliegue en produccion.

La relevancia de esta ficha no esta en el modelo linguistico subyacente, sino en el empaquetado: reune en un unico repositorio todas las precisiones (fp16, fp8, int16, mxfp4, q4f16, q8, q8f16) con pesos externos, de modo que cualquier programa compatible con ONNX Runtime (Python, C++, C#, transformers.js) puede cargarlas directamente. El tamano del repo es de 0,4 GB y los grafos individuales van de 36 MB a 87 MB.

El modelo resuelve una tarea concreta de preprocesado y postprocesado de texto: dado un texto sin puntuacion o en minusculas (tipico de transcripciones ASR, subtitulos o texto normalizado), devuelve el texto con puntuacion, puntos finales y mayusculas restauradas. Esta orientado a idiomas romanicos, aunque la model card no detalla la lista exacta de lenguas cubiertas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de puntuacion y truecasing para lenguas romanicas; la model card no especifica la arquitectura interna) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, fp8 (E4M3, W8A8), int16 (A16W8), mxfp4 (4-bit float, bloques de 32), q4f16, q8 (int8 dinamico), q8f16 |
| Idiomas soportados | lenguas romanicas (lista concreta no disponible) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (grafos `.onnx` con pesos externos en ficheros `*.onnx_data`) |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo base `1-800-BAD-CODE/punctuation_fullstop_truecase_romance`. Por el nombre y la tarea, se trata de un modelo de etiquetado de tokenes orientado a tres subtareas combinadas: insercion de signos de puntuacion, insercion de puntos finales y truecasing. No se dispone de datos sobre el numero de parametros, la composicion del dataset de entrenamiento, el numero de tokens vistos ni si se aplicaron tecnicas de RLHF o DPO.

La aportacion tecnica de este repositorio es la conversion a ONNX en siete precisiones distintas, generadas a partir de grafos float32 de referencia que no se publican. La model card indica que las variantes que perdian calidad fueron descartadas y no se listan. Cada grafo se acompana de sus pesos externos en ficheros `*.onnx_data`, lo que permite cargarlos directamente con ONNX Runtime sin pasos de conversion adicionales. Las mediciones de calidad, velocidad y VRAM se realizaron en una NVIDIA RTX 4070 Ti (12 GB) con ONNX Runtime 1.29 y CUDA, salvo las precisiones marcadas como CPU-only.

## Capacidades

- Restauracion de puntuacion en texto sin signos (comas, puntos, signos de interrogacion y exclamacion, segun la tarea del modelo base).
- Insercion de puntos finales en flujos de texto continuo.
- Truecasing: recuperacion de mayusculas en nombres propios e inicios de frase a partir de texto en minusculas.
- Procesamiento por lotes de alta velocidad en GPU (hasta 3178,4 items/s con la variante mxfp4).
- Ejecucion en CPU con la variante q8 (209,5 items/s), adecuada para entornos sin acelerador.
- Ejecucion en WebGPU y wasm (variantes fp16, q4f16 y q8f16), lo que habilita su uso en navegador via transformers.js.
- Ejecucion en NPU con la variante int16.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento; el modelo es exclusivamente de procesado de texto para puntuacion y truecasing.

## Casos de uso

- Postprocesado de transcripciones ASR: las salidas de reconocimiento de voz suelen carecer de puntuacion y mayusculas; este modelo las restaura antes de mostrarlas al usuario o de almacenarlas, con la variante fp16 o q8f16 en GPU para lotes grandes.
- Normalizacion de subtitulos y textos para TTS: antes de sintetizar voz conviene insertar pausas y puntuacion; el modelo permite generar texto puntuado a partir de guiones en minusculas, y la variante q8 en CPU cubre pipelines sin GPU.
- Limpieza de corpus para entrenamiento: textos extraidos de foros, chats o OCR llegan sin puntuacion; el modelo puede preprocesar millones de lineas por hora en GPU (mas de 3000 items/s en mxfp4) para preparar datasets.
- Enriquecimiento de textos en buscadores y motores de recuperacion: la puntuacion y el truecasing mejoran la segmentacion en frases y la calidad de los indices; el modelo se integra como paso previo en el pipeline de indexacion.
- Procesado en navegador: con las variantes fp16, q4f16 o q8f16 sobre WebGPU o wasm, se puede puntuar texto en el cliente sin enviar datos a un servidor, util en editores o correctores web.
- Despliegue en dispositivos de borde o NPU: la variante int16 esta pensada para NPU y permite ejecutar la puntuacion en hardware de bajo consumo, por ejemplo en dispositivos de transcripcion en tiempo real.
- Servicio de API ligero: al ocupar entre 299 MB y 725 MB de VRAM segun la precision, se pueden servir muchas instancias en una sola GPU para atender peticiones concurrentes de puntuacion.

## Benchmarks y rendimiento

La model card proporciona metricas de calidad (punct_f1 sobre fleurs-fr) y de rendimiento por precision, medidas en una RTX 4070 Ti con ONNX Runtime 1.29. La metrica de calidad es la propia de la tarea; en este caso, mayor es mejor.

| Precision | Tamano | Calidad (punct_f1, fleurs-fr) | Velocidad (items/s) | VRAM | Ejecuta en |
|---|---|---|---|---|---|
| fp16 | 72 MB | 81,18 % | 2688,7 | 333 MB | GPU, WebGPU |
| fp8 | 36 MB | 81,49 % | 2957,0 | 299 MB | CUDA, TensorRT |
| int16 | 87 MB | 81,20 % | 108,8 | 725 MB | NPU |
| mxfp4 | 44 MB | 83,34 % | 3178,4 | 333 MB | TensorRT (GPUs FP4), compiladores |
| q4f16 | 44 MB | 82,14 % | 3057,3 | 307 MB | GPU, WebGPU |
| q8 | 36 MB | 81,65 % | 209,5 | 657 MB | CPU |
| q8f16 | 54 MB | 81,25 % | 3102,8 | 315 MB | GPU, wasm |

No se han publicado resultados de benchmarks comparativos con otros modelos de puntuacion en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 299 MB (fp8) y 725 MB (int16), pasando por 307-333 MB en las variantes de GPU (fp16, mxfp4, q4f16, q8f16) y 657 MB en q8 para CPU.
- GPU recomendadas: cualquier GPU con soporte CUDA para fp16, q8f16 y q4f16; TensorRT y GPUs con soporte FP4 para mxfp4 y fp8; WebGPU para fp16 y q4f16 en navegador.
- Cabe holgadamente en cualquier GPU de consumo: la medicion de referencia se hizo en una RTX 4070 Ti de 12 GB, pero el consumo real es inferior a 1 GB en todas las variantes.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, JavaScript), transformers.js, TensorRT y ejecucion en NPU para int16. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: hasta 3178,4 items/s en mxfp4, 3102,8 items/s en q8f16 y 3057,3 items/s en q4f16 sobre la RTX 4070 Ti; 209,5 items/s en CPU con q8 y 108,8 items/s en NPU con int16.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables de puntuacion y truecasing en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible. Como referencia cualitativa, el propio modelo base `1-800-BAD-CODE/punctuation_fullstop_truecase_romance` es la alternativa directa en formato PyTorch, mientras que este repositorio aporta las mismas capacidades en ONNX con siete precisiones y pesos externos. Cualquier comparacion con otros sistemas de puntuacion requeriria datos que no se han facilitado.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos, pero al tratarse de un modelo entrenado sobre corpus de lenguas romanicas, es probable que herede los sesgos de esos datos; no hay informacion para cuantificarlo.
- Riesgo de alucinacion en la tarea: el modelo puede insertar puntuacion incorrecta o mayusculas erroneas en textos ambiguos, especialmente en nombres propios poco frecuentes o en fronteras de frase mal definidas.
- La lista exacta de idiomas romanicos soportados no esta disponible; la unica metrica publicada es sobre frances (fleurs-fr), por lo que el rendimiento en otras lenguas romanicas no esta verificado en la informacion disponible.
- La longitud de contexto no esta documentada, lo que impide conocer el tamano maximo de entrada por llamada; para textos largos habra que segmentar.
- Licencia apache-2.0, que permite uso comercial, pero se hereda del modelo base; conviene revisar las condiciones del modelo original por si el autor anadio restricciones adicionales no reflejadas en esta ficha.
- Los grafos float32 de referencia no se publican, de modo que no es posible reproducir la conversion ni verificar la fidelidad de las variantes frente al original.
- Algunas variantes (fp8, mxfp4) requieren TensorRT o GPUs con soporte FP4, y la variante int16 esta pensada para NPU; no todas las precisiones son portables a cualquier entorno.
- El repositorio tiene cero descargas y cero likes en el momento de la consulta, por lo que no hay evidencia de uso en produccion ni validacion comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/punctuation_fullstop_truecase_romance-ONNX
- Modelo base: https://huggingface.co/1-800-BAD-CODE/punctuation_fullstop_truecase_romance
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
