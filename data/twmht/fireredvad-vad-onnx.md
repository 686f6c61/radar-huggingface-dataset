# twmht/FireRedVAD-VAD-onnx

## Resumen

FireRedVAD-VAD-onnx es una exportación no oficial a formato ONNX del modelo de detección de actividad de voz (VAD) no streaming que forma parte del repositorio FireRedTeam/FireRedVAD. Lo publica el usuario twmht y su propósito es permitir la inferencia del detector de voz sin depender de PyTorch, usando únicamente ONNX Runtime. El modelo original lo desarrolla el equipo FireRedTeam y se distribuye bajo licencia Apache-2.0, que se mantiene en esta conversión.

Se trata de un modelo muy compacto: 0,59 millones de parámetros y 2,4 MB en float32 (1,2 MB en float16). No es un modelo de lenguaje, sino un clasificador binario a nivel de trama que recibe características log-mel de 80 bins estilo Kaldi y devuelve, para cada trama de 10 ms, la probabilidad de que haya voz. Su relevancia práctica está en que permite integrar un VAD de calidad en pipelines de audio en producción con un coste computacional mínimo y sin ataduras al ecosistema PyTorch.

La exportación cubre únicamente el VAD no streaming; los componentes streaming (`Stream-VAD/`) y de detección de eventos acústicos (`AED/`) del modelo original no se han exportado. El autor verifica que las salidas son numéricamente equivalentes al modelo PyTorch original (diferencia máxima de 7,2e-7 en probabilidades) y que los segmentos de voz finales coinciden en 9 de 9 ficheros de prueba.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal para clasificacion de tramas (VAD no streaming); arquitectura interna no detallada en la informacion disponible |
| Parametros totales | 0,59 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; procesa la entrada completa por lotes, con troceado a 30000 tramas (300 s) en el codigo original |
| Tipos de cuantizacion | float32 (original) y float16 (pesos redondeados; entrada y salida siguen en float32) |
| Idiomas soportados | zh, en (etiquetas de idioma del repositorio; el VAD es acustico, no linguistico) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (opset 17); incluye `cmvn.ark` con estadisticas de normalizacion |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna de la red (capas, tipo de bloque o diseño concreto). Lo que si se especifica es la interfaz: la entrada `feat` es un tensor float32 de forma `[batch, T, 80]` correspondiente al filtro log-mel de 80 bins estilo Kaldi (ventana de 25 ms, desplazamiento de 10 ms, sin dither, `snip_edges=True`, muestras en escala int16), normalizado con las estadisticas de `cmvn.ark`. La salida `probs` es un tensor float32 de forma `[batch, T, 1]` con la probabilidad de voz por trama de 10 ms, ya pasada por sigmoide. Tanto `batch` como `T` son dinamicos.

El modelo no es streaming: ve toda la entrada de una vez. El codigo original trocea entradas de mas de 30000 tramas (300 s) en fragmentos, y el ejemplo de esta exportacion hace lo mismo. Las probabilidades deben convertirse en segmentos mediante un post-procesador (suavizado, umbral y longitudes minimas); los valores por defecto del original son ventana de suavizado 5, umbral 0,4, voz minima 20 tramas, silencio minimo 20 tramas y voz maxima 2000 tramas. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens o el uso de RLHF/DPO en la informacion proporcionada.

## Capacidades

- Deteccion de actividad de voz a nivel de trama con resolucion de 10 ms (probabilidad por trama).
- Segmentacion de audio en intervalos de voz y silencio mediante post-procesado configurable (umbral, suavizado, duraciones minimas y maximas).
- Procesamiento por lotes con longitud variable (`batch` y `T` dinamicos).
- Manejo de audios largos mediante troceado interno a 300 s.
- Inferencia sin PyTorch: solo requiere ONNX Runtime (CPU o CUDA).
- Variante float16 para reducir el tamano del modelo a la mitad manteniendo entrada y salida en float32.
- Extraccion de caracteristicas en GPU opcional (`gpu_fbank.py` y `fireredvad_gpu.py` con IO binding de ONNX Runtime CUDA).
- No incluye tool calling, agentes, razonamiento multi-paso ni capacidades multimodales; es un componente acustico especializado.

## Casos de uso

- Preprocesado de pipelines ASR: eliminar silencios antes de enviar audio a un modelo de reconocimiento de voz, reduciendo coste y latencia del decodificador. El VAD marca con precision las tramas de voz con un umbral configurable.
- Segmentacion de reuniones y transcripciones: dividir grabaciones largas en intervalos de habla para alimentar un sistema de diarizacion o de resumen, aprovechando el troceado automatico a 300 s.
- Deteccion de voz en dispositivos de borde: con 2,4 MB en float32 y 1,2 MB en float16, cabe en sistemas embebidos y microcontroladores con ONNX Runtime, sin necesidad de GPU.
- Filtrado de audio en atencion al cliente: descartar llamadas o fragmentos sin habla antes de procesarlos con modelos mayores, ahorrando computo en plataformas de analitica de llamadas.
- Control de grabacion activado por voz: activar la captura solo cuando se detecta habla, reduciendo almacenamiento y ancho de banda en sistemas de vigilancia o notas de voz.
- Evaluacion de calidad de audio y datasets: medir la proporcion de voz frente a silencio en corpus de entrenamiento o en grabaciones de campo antes de etiquetarlas.
- Aceleracion en GPU para lotes grandes: con `fireredvad_gpu.py` las caracteristicas se calculan y se consumen en la GPU sin copiarlas a CPU, util para procesar horas de audio en servidores con CUDA.

## Benchmarks y rendimiento

El autor no re-ejecuto el benchmark original (FLEURS-VAD-102); la model card del modelo original reporta un F1 del 97,57 % para este VAD. Como las salidas son numericamente equivalentes, el autor indica que el resultado deberia mantenerse, pero no lo comprobo.

Verificacion numerica frente al modelo PyTorch original (torch 2.14.1 CPU, onnxruntime 1.23.2):

| Prueba | Resultado |
|---|---|
| Diferencia maxima de probabilidad en caracteristicas aleatorias (1 a 30000 tramas) | 7,2e-7 |
| Caracteristicas identicas bit a bit en 8 utterances (2-12 s) y un fichero de 299 s | si |
| Segmentos de voz finales identicos | 9 de 9 ficheros |

Rendimiento medido en CPU de portatil con 32 hilos (mediana de 2 a 15 ejecuciones, valores aproximados):

| Hilos | Audio | Modelo PyTorch | Modelo ONNX Runtime | Extraccion de caracteristicas | Extremo a extremo (PyTorch → ONNX Runtime) |
|---:|---|---:|---:|---:|---:|
| 1 | 60 s | 161 ms | 91 ms | 69 ms | 232 → 162 ms |
| 1 | 1 h | 9,9 s | 6,2 s | 4,2 s | 14,2 → 10,5 s |
| 4 | 60 s | 45 ms | 30 ms | 69 ms | 116 → 101 ms |
| 4 | 1 h | 3,7 s | 2,4 s | 4,4 s | 8,3 → 7,0 s |

El modelo solo es entre 1,25 y 2,2 veces mas rapido con ONNX Runtime; de extremo a extremo la mejora es de 1,1 a 1,5 veces porque la extraccion de caracteristicas Kaldi ocupa entre el 40 % y el 70 % del tiempo total y es monohilo. Mas de 4 hilos no aporta ganancia real por el tamano reducido del modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: practicamente despreciable; el modelo pesa 2,4 MB (float32) o 1,2 MB (float16). La memoria la dominan las caracteristicas de entrada y los buffers.
- GPU recomendadas: cualquier GPU con soporte CUDA para `onnxruntime-gpu`; el modelo es tan pequeno que el cuello de botella es la extraccion de caracteristicas, no la red.
- Cabe en cualquier GPU de consumo e incluso en CPU monohilo; no requiere GPU para funcionar.
- Opciones de despliegue: ONNX Runtime (CPU o CUDA), con scripts de ejemplo incluidos (`fireredvad_onnx.py`, `fireredvad_gpu.py`). No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: en CPU de 32 hilos, 91 ms para 60 s de audio con 1 hilo (solo modelo ONNX) y 30 ms con 4 hilos; extremo a extremo, 162 ms y 101 ms respectivamente. Para 1 hora de audio, 10,5 s y 7,0 s extremo a extremo.

## Comparativa con modelos similares

No se dispone de datos de otros modelos VAD en la informacion proporcionada para establecer una comparativa con cifras verificables. Como referencia cualitativa, el propio modelo original FireRedTeam/FireRedVAD (PyTorch) es la alternativa directa, con las mismas capacidades y resultados, pero requiriendo PyTorch; esta exportacion ONNX ofrece la misma numerica con menor dependencia y mayor velocidad de inferencia. Otras alternativas habituales del ecosistema (Silero VAD, WebRTC VAD) no aparecen en la informacion disponible, por lo que no se comparan con datos.

## Limitaciones y advertencias

- Exportacion no oficial: no esta publicada ni respaldada por FireRedTeam; el autor lo indica explicitamente.
- Solo incluye el VAD no streaming; no estan exportados el VAD streaming ni el detector de eventos acusticos del modelo original.
- No es streaming: requiere la entrada completa (o troceada a 300 s) antes de producir probabilidades, lo que anade latencia en aplicaciones en tiempo real.
- Las probabilidades requieren post-procesado (suavizado, umbral, duraciones minimas) para obtener segmentos; los valores por defecto pueden no ajustarse a todos los dominios.
- El benchmark F1 del 97,57 % no fue re-ejecutado por el autor de la exportacion; se hereda de la model card original sin verificacion independiente.
- La extraccion de caracteristicas Kaldi es monohilo y supone entre el 40 % y el 70 % del tiempo extremo a extremo, limitando la escalabilidad con hilos.
- La variante float16 redondea los pesos; entrada y salida permanecen en float32, por lo que no reduce el coste de las caracteristicas.
- `gpu_fbank.py` solo implementa los ajustes de FireRedVAD (16 kHz, 80 bins, 25/10 ms, dither 0, `snip_edges=True`, escala int16); no es un fbank Kaldi general.
- Riesgo de sesgo acustico segun el dominio de entrenamiento (idiomas, ruido, microfonos); la informacion disponible no detalla la composicion del dataset.
- Licencia Apache-2.0 permite uso comercial, pero al ser una exportacion no oficial conviene revisar los terminos del modelo base antes de desplegarlo en produccion.

## Enlaces

- Repositorio Hugging Face de esta exportacion: https://huggingface.co/twmht/FireRedVAD-VAD-onnx
- Modelo base: https://huggingface.co/FireRedTeam/FireRedVAD
- Paper referenciado en las etiquetas: arXiv:2603.10420 (no se dispone de URL directa en la informacion proporcionada)
