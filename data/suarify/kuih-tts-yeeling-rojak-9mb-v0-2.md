# Suarify/kuih-tts-yeeling-rojak-9mb-v0.2

## Resumen

Kuih TTS yeeling v0.2 es un modelo de sintesis de voz (text-to-speech) de codigo abierto desarrollado por Suarify, publicado en Hugging Face bajo licencia Apache-2.0. Se trata de un modelo compacto en formato ONNX int8 de aproximadamente 9 MB que genera audio mono a 24 kHz a partir de texto, con soporte para un registro multilingue tipo "rojak" que mezcla ingles, bahasa malasio (BM) y chino mandarin (ZH). Su proposito es ofrecer una solucion TTS ligerisima y ejecutable en CPU sin GPU, orientada a aplicaciones con recursos muy limitados.

Tecnicamente es un estudiante Paradee-8M destilado de Kokoro-82M-v1.1-zh, afinado sobre grabaciones reales de la voz "Crystal". La version v0.2 reentrena la etapa de sonido del estudiante con audio real (3,7 h) en lugar de copiar el audio del profesor, lo que reduce la turbidez percibida y mejora las metricas de fluctuacion de trama (de 6,7/8,8/11,0 dB en v0.1 a 3,4/1,6/3,2 dB en v0.2 a 40/80/120 Hz). Su relevancia reside en el rendimiento: aproximadamente 18-27 veces tiempo real en un solo hilo de CPU con solo 9 MB de pesos.

La version v0.2 tiene fecha de creacion 2026-12-20 y ultima actualizacion 2026-12-26; el repositorio aparece con 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Estudiante Paradee-8M destilado de Kokoro-82M-v1.1-zh, con etapa de sonido entrenada adversarialmente; formato de inferencia ONNX |
| Parametros totales | No disponible de forma explicita (el nombre del estudiante "Paradee-8M" sugiere aproximadamente 8 M de parametros, pero el dato no esta confirmado en la model card) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible; `input_ids` int64 con forma [1, T], donde T es la longitud de la secuencia de tokens de entrada, sin limite publicado |
| Tipos de cuantizacion | ONNX int8 (pesos int8, con una MatMul mantenida en fp16) |
| Idiomas soportados | Ingles (EN), bahasa malasio (BM) y chino mandarin (ZH), con registro "rojak" (mezcla de idiomas); no se detalla lista oficial de idiomas en la model card |
| Licencia | Apache-2.0 (uso comercial y no comercial permitido), con posibles condiciones de licencias upstream declaradas (por ejemplo, CC BY-SA 4.0 para lexicones, CC BY 4.0 para fuentes cantonas) |
| Formato de pesos | ONNX (archivo de aproximadamente 9,27 MB) |

## Arquitectura y entrenamiento

Kuih TTS yeeling v0.2 es el resultado de una destilacion: un estudiante Paradee-8M entrenado a partir de Kokoro-82M-v1.1-zh, que actua como profesor. A partir del profesor el estudiante aprende palabras, timing, pitch y acento, mientras que la etapa de sonido (sound stage) se entrena de forma adversarial con grabaciones reales de la voz Crystal en lugar de replicar el audio del profesor. Este cambio metodologico respecto a v0.1 elimina gran parte de la turbidez, ya que dicha turbidez provenia del decodificador del profesor.

El entrenamiento utiliza 3,7 h de grabaciones reales de Crystal y aproximadamente 90 minutos de GPU. La entrada del modelo es `input_ids` int64 con forma [1,T] tras la "local layer", usando el vocabulario de Kokoro v1.1, junto con un parametro `speed` float32 [1]. La salida es audio mono a 24 kHz. El modelo se distribuye en ONNX cuantizado en int8 (con una MatMul en fp16) y funciona con `onnxruntime`, `soundfile`, `numpy`, `misaki==0.9.4`, `jieba` y `pypinyin`.

## Capacidades

- Sintesis de voz (text-to-speech) a partir de texto, con salida mono a 24 kHz.
- Soporte de registro multilingue "rojak" con mezcla de frases en ingles, bahasa malasio y chino mandarin dentro de una misma locucion.
- Control de velocidad mediante el parametro `speed` float32.
- Inferencia en CPU con un unico hilo a aproximadamente 18-27 veces tiempo real.
- Sintesis de locuciones de prueba con codigos de voz incluidos en el repositorio (muestras L1, M2, N1-N5, X2, X6, Z1).
- No dispone de soporte de tool calling, agentes, razonamiento multi-paso, vision, audio de entrada ni modo de pensamiento, al ser un modelo especificamente orientado a TTS.

## Casos de uso

- Avisos y locuciones dinamicas en aplicaciones web o movil: el modelo puede sintetizar mensajes cortos multiplengua (EN/BM/ZH) en el servidor o incluso en el cliente gracias a sus 9,27 MB y su ejecucion en CPU, reduciendo la necesidad de infraestructura GPU.
- Generacion de voz en dispositivos embebidos y edge: el consumo de un unico hilo de CPU a 18-27x tiempo real permite integrar TTS en Raspberry Pi, routers o dispositivos IoT sin acelerador dedicado.
- Atencion al cliente en contexto malasio o singapurense: el registro rojak refleja el uso real de frases mezcladas como "我帮你check一下，kalau boleh, I call you back later lah.", adecuado para mensajes predefinidos en centros de llamadas.
- Pruebas y prototipado de produccion audiovisual: los 9,27 MB y la licencia Apache-2.0 permiten generar narraciones provisionales y pruebas de doblaje a bajo coste antes de recurrir a un TTS comercial.
- Sistemas de lectura accesible (screen readers y lectores de textos): el modelo puede integrarse en aplicaciones de lectura en voz alta para articulos y notificaciones en tres idiomas con latencia reducida.
- Automatizacion de bots de mensajeria y asistencia por voz en escenarios educativos o de trafico urbano: permite emitir avisos en varios idiomas desde un unico modelo ligero, sin necesidad de cambiar de motor segun la lengua.
- Destilacion y estudio de tecnicas de compresion: por su tamano y su proceso de destilacion documentado, puede servir como referencia en investigacion sobre destilacion de modelos TTS y cuantizacion int8.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente aporta una metrica perceptiva interna: la fluctuacion de trama medida a 40/80/120 Hz se reduce de 6,7/8,8/11,0 dB en v0.1 a 3,4/1,6/3,2 dB en v0.2, lo que indica una mejora en calidad de sintesis percibida y medible por el autor.

Respecto al rendimiento de inferencia, la model card declara 18-27x tiempo real en un hilo de CPU, aunque no se especifica la CPU utilizada ni el tiempo de carga del modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica de forma estricta, ya que el modelo esta disenado para CPU; con 9,27 MB de pesos en int8, la memoria necesaria es minima (distinta de la memoria de trabajo de las dependencias como `onnxruntime`).
- GPU recomendadas: no disponibles; el modelo no especifica requisitos de GPU ni se distribuye con soporte optimizado para CUDA. Cualquier GPU con soporte ONNX Runtime podria ejecutarlo, pero el diseno es CPU-first.
- Cabe en GPU consumer: si, en cualquier GPU consumer con ONNX Runtime, aunque el caso de uso previsto es CPU.
- Opciones de despliegue: `onnxruntime` (segun las instrucciones del autor: `pip install onnxruntime soundfile numpy misaki==0.9.4 jieba pypinyin`, `python synth.py "texto" out.wav`). No se menciona soporte nativo de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: aproximadamente 18-27x tiempo real en un unico hilo de CPU; no se aportan tiempos absolutos de latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kuih TTS yeeling v0.2 | ~8 M (estudiante Paradee-8M) / 9,27 MB en int8 | No disponible | 18-27x tiempo real en 1 hilo de CPU; flutter 3,4/1,6/3,2 dB | Apache-2.0 | Hugging Face, ONNX |
| Kokoro-82M-v1.1-zh (profesor) | 82 M | No disponible | No disponible en esta ficha | No disponible en esta ficha | Referenciado por el autor |
| Kokoro-82M (variante base, referencia generica) | 82 M | No disponible | No disponible en esta ficha | No disponible en esta ficha | Referenciado por el autor |
| Paradee-8M | ~8 M | No disponible | No disponible en esta ficha | No disponible en esta ficha | Referenciado por el autor |

El modelo destaca por su tamano reducido (9,27 MB) y su ejecucion en CPU a velocidad superior al tiempo real. No se dispone en la informacion proporcionada de datos comparativos de calidad, benchmarks ni de los tamaños y contextos exactos de los modelos de referencia.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos, pero al estar entrenado sobre la voz unica de una persona (Crystal) y 3,7 h de audio, su cobertura de estilos y de timbres es limitada.
- Riesgo de alucinacion: como todo TTS, puede producir textos mal pronunciados o prosodia incorrecta, especialmente en idiomas o frases fuera del dominio de entrenamiento.
- Limitaciones de contexto o idioma: la model card reconoce que el tono 2 del mandarin no sube lo suficiente y que el pitch y el timing provienen todavia del lado de texto entrenado con el profesor, es decir, no se ha adaptado completamente a la voz real.
- Restricciones de licencia: el modelo se distribuye bajo Apache-2.0 (uso comercial y no comercial), pero la model card advierte que determinados componentes pueden estar sujetos a licencias upstream (por ejemplo CCC BY-SA 4.0 para lexicones o CC BY 4.0 para fuentes cantonas); los terminos completos figuran en `LICENSE` y `NOTICE` del repositorio GitHub `suarify/kuih-tts`.
- Caveat de produccion: el repositorio figura con 0 descargas y 0 likes y con tamano de 0,0 GB, lo que sugiere un estado muy inicial o problemas de subida; conviene verificar los archivos antes de desplegar. La version v0.2 se declara como estado "v0.2" sin estabilidad garantizada.
- No se especifica cobertura oficial de idiomas ni se declara soporte de otras lenguas distintas de EN, BM y ZH.
- El caso de mandarin tiene un defecto documentado en la curva tonal (tono 2), que puede degradar la inteligibilidad en contexto real.

## Enlaces

- Hugging Face: https://huggingface.co/Suarify/kuih-tts-yeeling-rojak-9mb-v0.2
- Repositorio GitHub: https://github.com/suarify/kuih-tts
- Muestras de audio: https://huggingface.co/Suarify/kuih-tts-yeeling-rojak-9mb-v0.2/resolve/main/samples/L1.wav (y el resto de muestras L1, M2, N1-N5, X2, X6, Z1 en la misma carpeta)
