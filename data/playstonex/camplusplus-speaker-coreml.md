# playstonex/CamPlusPlus-Speaker-CoreML

## Resumen

CamPlusPlus-Speaker-CoreML es una conversion a CoreML del modelo de embeddings de hablante CAM++ (Context-Aware Masking++), desarrollado originalmente por el Alibaba DAMO Academy dentro del proyecto 3D-Speaker. El modelo no genera texto ni audio: su funcion es transformar una senal de audio en un vector de 192 dimensiones que representa la identidad vocal del hablante. Esta representacion se utiliza como condicionante en sistemas de clonacion de voz, verificacion de hablante y diarizacion.

La relevancia de esta version concreta reside en su formato: un `.mlmodelc` compilado en FP16 de aproximadamente 14 MB que se ejecuta de forma nativa en Apple Silicon, incluyendo la Neural Engine, sin depender de ONNX Runtime ni de frameworks de Python. Esto lo hace adecuado para aplicaciones Swift en macOS e iOS que necesiten extraer embeddings de hablante en local y con baja latencia.

El modelo es un D-TDNN (Densely-connected Time Delay Neural Network) de 6,9 millones de parametros con enmascaramiento consciente de contexto y pooling multigranularidad. Acepta caracteristicas log-mel de 80 dimensiones de longitud variable (entre 10 y 3000 frames) y produce un embedding L2-normalizable. Esta pensado para integrarse en pipelines de sintesis de voz como CosyVoice3, donde el embedding condiciona la voz generada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | D-TDNN (Densely-connected Time Delay Neural Network) con context-aware masking y pooling multigranularidad |
| Parametros totales | 6,9 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada de audio de 10 a 3000 frames log-mel (longitud variable) |
| Tipos de cuantizacion | FP16 (unico formato publicado, compilado en CoreML) |
| Idiomas soportados | zh, en (segun metadatos; el modelo opera sobre acustica, no sobre texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | CoreML `.mlmodelc` compilado (FP16, ~14 MB) |
| Dimension de entrada | `[1, T, 80]` log-mel, T entre 10 y 3000 |
| Dimension de salida | `[1, 192]` embedding de hablante |
| Frecuencia de muestreo de referencia | 16 kHz |
| Repositorio | 0,0 GB (pesos no alojados en el repo de Hugging Face) |

## Arquitectura y entrenamiento

La arquitectura es una D-TDNN, una variante de red neuronal con retardo temporal y conexiones densas entre capas, disenada especificamente para tareas de reconocimiento y verificacion de hablante. Incorpora dos mecanismos destacables: context-aware masking, que aprende a enmascarar regiones del espectrograma para forzar al modelo a centrarse en rasgos discriminativos de la identidad vocal, y pooling multigranularidad, que agrega informacion a distintas escalas temporales para construir un embedding robusto ante variaciones de duracion y contenido linguistico.

Los detalles de entrenamiento (numero de tokens o horas de audio, composicion del dataset, uso de funciones de perdida como AAM-softmax) no estan disponibles en la informacion proporcionada. El checkpoint original es `iic/speech_campplus_sv_zh-cn_16k-common` de ModelScope, integrado en el proyecto 3D-Speaker. La conversion a CoreML se realizo mediante la cadena ONNX → onnx2torch → torch.jit.trace → coremltools, con un unico parche de operador (`ReduceProd` sustituido por `ReduceSum` en el stats pooling, matematicamente equivalente al operar sobre un tensor de un solo elemento). La verificacion reporta una diferencia maxima de 0,015 frente al ONNX original, atribuible a la precision FP16.

## Capacidades

- Extraccion de embeddings de hablante de 192 dimensiones a partir de audio a 16 kHz.
- Procesamiento de audio de longitud variable (10 a 3000 frames log-mel), lo que cubre desde fragmentos muy cortos hasta clips de varios minutos.
- Condicionamiento de modelos de clonacion de voz (integracion verificada con CosyVoice3).
- Verificacion e identificacion de hablante mediante comparacion de embeddings (similitud coseno tras normalizacion L2).
- Diarizacion de hablantes en combinacion con un algoritmo de clustering externo.
- Ejecucion nativa en Apple Silicon con aceleracion por Neural Engine.
- No soporta tool calling, function calling, agentes ni generacion de texto: es un extractor de caracteristicas, no un modelo generativo.

## Casos de uso

- Clonacion de voz en aplicaciones Swift: se extrae el embedding del audio de referencia y se pasa como condicionante a CosyVoice3 para sintetizar voz con el timbre del hablante, todo en local sobre Apple Silicon.
- Verificacion de identidad por voz en apps de iOS o macOS: se compara el embedding de una muestra entrante con el embedding de referencia del usuario mediante similitud coseno, con umbral calibrado segun el caso.
- Diarizacion de reuniones en local: se extraen embeddings por segmento y se agrupan con k-means o spectral clustering para etiquetar quien habla en cada momento sin enviar audio a la nube.
- Personalizacion de asistentes de voz: el embedding permite mantener una voz consistente del usuario o de un personaje a lo largo de una sesion de sintesis.
- Preprocesado de datasets de audio: extraccion masiva de embeddings para construir indices de similitud vocal o detectar duplicados de hablante en corpus de entrenamiento.
- Filtrado de calidad en pipelines de grabacion: deteccion de cambios de hablante inesperados o de segmentos que no corresponden al locutor previsto en una sesion de locucion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada es la fidelidad de la conversion: diferencia maxima de 0,015 entre la salida CoreML FP16 y el ONNX original, medida sobre el embedding de salida.

## Requisitos de hardware

- VRAM: no aplica; el modelo corre en Apple Silicon y no requiere GPU discreta.
- Huella en disco: aproximadamente 14 MB para el `.mlmodelc` compilado en FP16.
- Hardware recomendado: cualquier chip Apple Silicon (serie M1 o posterior); se beneficia de la Neural Engine para reducir consumo y latencia.
- Cabe holgadamente en cualquier dispositivo Apple moderno, incluidos iPhone y iPad con Neural Engine.
- Opciones de despliegue: CoreML de forma nativa (Swift, Objective-C) mediante el framework CoreML; el ONNX original puede ejecutarse con ONNX Runtime si se necesita portabilidad fuera del ecosistema Apple.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Dimension de embedding | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| CamPlusPlus-Speaker-CoreML | 6,9 M | 192 | CoreML FP16 | Apache-2.0 | Conversion especifica para Apple Silicon |
| CAM++ original (3D-Speaker) | 6,9 M | 192 | ONNX / PyTorch | Apache-2.0 | Checkpoint de referencia en ModelScope |
| ECAPA-TDNN (SpeechBrain) | ~20 M (segun variante) | 192 | PyTorch | Apache-2.0 | Alternativa clasica en verificacion de hablante; datos de variantes no verificados aqui |
| WavLM-based speaker models | Variable (grande) | 256 o superior | PyTorch | Variable | Mayor coste computacional; no disponible en detalle en la informacion proporcionada |

La comparativa con ECAPA-TDNN y modelos basados en WavLM se ofrece como referencia de categoria; los datos concretos de esas alternativas no proceden de la informacion proporcionada y deben verificarse en sus respectivas model cards.

## Limitaciones y advertencias

- El modelo solo extrae embeddings; no realiza clasificacion, verificacion ni diarizacion por si mismo. Requiere logica externa (umbrales, clustering) para esas tareas.
- La calidad del embedding depende de la calidad del audio y del preprocesado log-mel; ruido, reverberacion o codecs agresivos degradan la discriminacion.
- El checkpoint original esta entrenado principalmente con hablantes de mandarin; el rendimiento en otras lenguas y acentos no esta documentado en la informacion disponible.
- La conversion FP16 introduce una desviacion de hasta 0,015 respecto al ONNX, lo que puede afectar a umbrales muy ajustados en verificacion.
- Existe un unico artefacto publicado (CoreML FP16); no hay variantes INT8 ni FP32 para comparar.
- El repositorio de Hugging Face figura con 0,0 GB, por lo que los pesos pueden no estar alojados alli; conviene verificar la disponibilidad real antes de integrarlo.
- Licencia Apache-2.0 permite uso comercial, pero debe conservarse el aviso de licencia y atribucion al proyecto 3D-Speaker original.
- Riesgo de uso indebido en suplantacion de identidad: la clonacion de voz derivada de estos embeddings debe acompanarse de consentimiento explicito y medidas de deteccion de sintesis.

## Enlaces

- Hugging Face: https://huggingface.co/playstonex/CamPlusPlus-Speaker-CoreML
- Paper CAM++: https://arxiv.org/abs/2303.00332
- Repositorio 3D-Speaker: https://github.com/modelscope/3D-Speaker
- CosyVoice: https://github.com/FunAudioLLM/CosyVoice
- Checkpoint CosyVoice3 en Hugging Face: https://huggingface.co/FunAudioLLM/Fun-CosyVoice3-0.5B-2512
- Repositorio speech-swift: https://github.com/soniqo/speech-swift
- Guia de embeddings de hablante: https://soniqo.audio/guides/embed-speaker
- Documentacion: https://soniqo.audio
