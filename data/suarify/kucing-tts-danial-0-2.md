# Suarify/kucing-tts-danial-0.2

## Resumen

Kucing TTS: Danial es un modelo de síntesis de voz (text-to-speech) en malayo desarrollado por Suarify, diseñado para funcionar con un único archivo ONNX cuantizado de apenas 8,46 MB. Forma parte de la serie Kucing TTS, donde cada voz se distribuye como un archivo independiente, y está pensado para ejecutarse tanto en navegador (WebGPU o WASM) como en Node.js o Python sobre un único hilo de CPU.

El modelo emplea una arquitectura compacta de decodificador source-filter para voz en malayo, con un front end de G2P (grafema a fonema) basado en reglas propio del proyecto. La voz Danial es una voz masculina dentro del rango masculino natural, con salida a 24 kHz en formato float32. Su relevancia radica en su extrema ligereza y en la posibilidad de despliegue en entornos sin GPU, lo que facilita integrar TTS en aplicaciones web o dispositivos con recursos limitados.

El modelo se publica bajo licencia Apache 2.0 y no cuenta con métricas de calidad publicadas (CER, UTMOS ni pruebas de escucha humana), por lo que el propio autor recomienda tratarlo como calidad no verificada antes de llevarlo a producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decodificador source-filter compacto con front end G2P basado en reglas |
| Parametros totales | Aproximadamente 7,9 M (7.795.388 pesos int8) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (procesa texto por fragmentos; el chunking puede alterar el ritmo) |
| Tipos de cuantizacion | int8 en pesos, constantes fp16, bases DFT generadas |
| Idiomas soportados | Malayo (ms) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (archivo `onnx/model_quantized.onnx`, 8.461.467 bytes / 8,07 MiB) |

## Arquitectura y entrenamiento

El modelo es un decodificador source-filter compacto orientado a voz en malayo. El texto de entrada pasa por un front end G2P basado en reglas que convierte grafemas en fonemas antes de la síntesis. La exportación utiliza F0 del lado del texto sin escalar, en el rango masculino natural. El grafo ONNX está diseñado para ser seguro en WebGPU: no contiene operaciones float64 y los límites de slice int64 están acotados. La versión 0.2 mantiene los pesos de la 0.1 sin cambios y solo actualiza el grafo.

No se dispone de información sobre el número de tokens, la composición del dataset de entrenamiento ni si se emplearon técnicas de RLHF o DPO. El repositorio completo ocupa aproximadamente 8,7 MB e incluye G2P, configuración y código de inferencia. La inferencia se realiza con ONNX Runtime y el modelo se distribuye como una única voz por archivo.

## Capacidades

- Síntesis de voz (text-to-speech) en malayo a partir de texto, con salida float32 a 24 kHz.
- Voz masculina (Danial) dentro del rango masculino natural.
- Ejecución en navegador mediante WebGPU o WASM.
- Ejecución en Node.js y Python sobre un único hilo de CPU con ONNX Runtime.
- Front end G2P basado en reglas para la conversión de texto malayo a fonemas.
- Fragmentación automática de textos largos (chunking), con posible cambio de ritmo.
- No se documentan capacidades de tool calling, agentes, visión, audio de entrada ni modo de razonamiento.

## Casos de uso

- Integración de TTS en aplicaciones web: el modelo puede ejecutarse en el navegador con WebGPU o WASM sin servidor backend, lo que permite leer en voz alta contenido dinámico en malayo con una latencia de unos 4,4x tiempo real en WASM.
- Sistemas de accesibilidad en malayo: lectura de textos de interfaz, notificaciones o artículos para usuarios con discapacidad visual, aprovechando el tamaño reducido (8,46 MB) y la ejecución en un solo hilo de CPU.
- Asistentes de voz en dispositivos con recursos limitados: al caber en un único hilo de CPU con unos 24x tiempo real en ONNX Runtime, es adecuado para Raspberry Pi, cajas set-top o dispositivos IoT que necesiten síntesis local sin GPU.
- Generación de avisos y mensajes automatizados: anuncios de transporte, recordatorios o mensajes de atención al cliente en malayo, donde la calidad no crítica permite usar una voz sintética ligera.
- Prototipado rápido de pipelines de voz: al distribuirse como un único archivo ONNX con código de inferencia incluido, permite montar demos de TTS en Node.js o Python en minutos.
- Aplicaciones educativas de aprendizaje de malayo: reproducción de frases y vocabulario en malayo con una voz masculina, indicando que el audio es sintético.
- Integración en pipelines de generación de contenido: narración de textos breves en malayo para vídeos o podcasts de bajo presupuesto, siempre que se advierta que la voz es sintética.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (CER, UTMOS ni pruebas de escucha humana) en la información disponible. El autor indica explícitamente que no se ha medido CER para Danial y que la calidad debe considerarse no verificada.

| Metrica | Valor |
|---|---|
| CER | No medido |
| UTMOS | No medido |
| Prueba de escucha humana | No realizada |
| Velocidad en CPU (ONNX Runtime, 1 hilo) | Aproximadamente 24x tiempo real (medido en Elena, no por voz) |
| Velocidad en navegador (WASM) | Aproximadamente 4,4x tiempo real (medido en Elena, no por voz) |
| Velocidad en WebGPU | No disponible |

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo está diseñado para ejecutarse en CPU o en navegador sin GPU dedicada. El archivo ONNX ocupa 8,46 MB (8,07 MiB) y el repositorio completo unos 8,7 MB.
- GPU recomendadas: no se requiere GPU. En navegador puede acelerarse con WebGPU, aunque no se documentan requisitos específicos de GPU.
- Compatibilidad con GPU de consumo: irrelevante, ya que el modelo cabe en CPU y en memoria de cualquier dispositivo.
- Opciones de despliegue: ONNX Runtime en Python y Node.js (un hilo de CPU), navegador con WebGPU o WASM mediante `@suarify/kucing-tts`, y la librería `kucing` en Python (`Kucing.from_pretrained`).
- Latencia y throughput estimados: aproximadamente 24x tiempo real en un hilo de CPU con ONNX Runtime y aproximadamente 4,4x tiempo real en navegador con WASM (mediciones realizadas sobre la voz Elena, no específicas de Danial). No hay datos de latencia en WebGPU.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. El modelo pertenece a la serie Kucing TTS de Suarify, donde otras voces (como Elena, mencionada en las mediciones de velocidad) comparten arquitectura y formato, pero no se han aportado datos comparativos de parámetros, contexto, rendimiento o licencia de esas voces ni de alternativas externas.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kucing TTS: Danial | ~7,9 M | No disponible | Sin métricas de calidad publicadas | Apache 2.0 | Hugging Face (Suarify/kucing-tts-danial-0.2) |
| Alternativas | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Calidad no verificada: no se ha medido CER, UTMOS ni realizado prueba de escucha humana; el autor recomienda escuchar el resultado antes de llevarlo a producción.
- No es calidad de estudio: la síntesis es compacta y no alcanza calidad profesional.
- Pronunciación de nombres propios, acrónimos y préstamos del inglés: el G2P basado en reglas puede pronunciarlos incorrectamente. No hay puntuación publicada de code-switching.
- Chunking de textos largos: la fragmentación automática puede alterar el ritmo de la locución.
- Idioma único: solo soporta malayo (ms); no se documentan otros idiomas.
- Sesgos: no se documentan sesgos conocidos, aunque al ser una voz sintética masculina concreta su cobertura de estilos y registros es limitada.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero sí existe riesgo de pronunciación errónea en entradas fuera del dominio del G2P.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución según los términos del archivo LICENSE y NOTICE del repositorio.
- Obligación de transparencia: el autor solicita indicar explícitamente que la voz es sintética cuando se utilice.
- Mediciones de velocidad no específicas: los datos de 24x y 4,4x tiempo real se midieron sobre la voz Elena, no sobre Danial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Suarify/kucing-tts-danial-0.2
- Demo en navegador: https://huggingface.co/spaces/Suarify/kucing-tts-web
- Repositorio del modelo (archivos LICENSE y NOTICE incluidos): https://huggingface.co/Suarify/kucing-tts-danial-0.2/tree/main
