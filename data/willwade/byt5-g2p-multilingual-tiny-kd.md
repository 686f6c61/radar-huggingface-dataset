# willwade/byt5-g2p-multilingual-tiny-kd

## Resumen

byt5-g2p-multilingual-tiny-kd es un modelo de conversion grafema-fonema (G2P, *grapheme-to-phoneme*) basado en la arquitectura ByT5, desarrollado por willwade dentro del ecosistema VoiceGarden. Su funcion es transformar texto escrito en su representacion fonetica, una tarea fundamental en sintesis de voz (TTS), reconocimiento automatico del habla (ASR), sistemas de pronunciacion asistida y herramientas de aprendizaje de idiomas. El modelo forma parte de una familia de variantes tiny entrenadas sobre un corpus multilingue de 4,31 millones de pares en 151 idiomas.

Esta version concreta es un artefacto de comparacion: se trata de la variante destilada por conocimiento (*knowledge distillation*, KD) a partir de un profesor de 300M de parametros, no la variante recomendada. El autor la mantiene publicada como registro de la receta de entrenamiento, ya que los resultados muestran que el entrenamiento desde cero supera a la destilacion en la tarea G2P (69,3% frente a 66,2% en exactitud micro). El modelo tiene aproximadamente 17M de parametros y un tamano de repositorio de 0,2 GB.

La relevancia de este artefacto es doble: por un lado, documenta empiricamente el comportamiento de la destilacion en tareas G2P multilingues; por otro, sirve como referencia negativa para quien disene pipelines de entrenamiento de modelos fonetizadores ligeros. Para uso en produccion, el autor remite explicitamente a la variante entrenada desde cero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ByT5 (transformer encoder-decoder byte-level sobre T5) |
| Parametros totales | ~17M (variante tiny) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp32 en ONNX; QInt8 dinamico en ONNX (~4x mas pequeno) |
| Idiomas soportados | 151 idiomas (corpus v3), etiqueta `multilingual` |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors/PyTorch (HF), ONNX fp32, ONNX int8 |
| Tamano del repositorio | 0,2 GB (~70 MB de pesos HF) |
| Vocabulario fonetico | 1.672 simbolos foneticos, una convencion por idioma |
| Tarea | G2P (grafema a fonema) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura ByT5, una variante de T5 que opera directamente sobre bytes en lugar de tokens subword. Esto elimina la dependencia de un tokenizador y permite manejar alfabetos y sistemas de escritura diversos sin vocabulario predefinido, algo especialmente util en un modelo multilingue con 151 idiomas. La variante tiny ronda los 17M de parametros, lo que la situa en el rango de modelos desplegables en CPU.

El entrenamiento se realizo sobre el corpus v3 de VoiceGarden: 4,31 millones de pares grafema-fonema, 151 idiomas y 1.672 simbolos foneticos, con una unica convencion de transcripcion por idioma. Todos los datos de entrenamiento tienen licencias permisivas (CC BY-SA, BSD, MIT) y proceden del repositorio voicegarden-lexicons. En esta variante concreta se aplico destilacion de conocimiento desde un profesor de 300M de parametros. La innovacion metodologica documentada es la comparacion controlada entre entrenamiento desde cero y KD: en G2P el entrenamiento desde cero gana por unos 3 puntos, mientras que en la tarea inversa (P2G) el KD resulta superior, lo que sugiere que la direccion de la tarea influye en la eficacia de la destilacion.

## Capacidades

- Conversion grafema-fonema (G2P) multilingue en 151 idiomas con una convencion fonetica unica por idioma.
- Manejo de sistemas de escritura diversos gracias al enfoque byte-level de ByT5, sin tokenizador subword.
- Salida en un inventario de 1.672 simbolos foneticos.
- Inferencia en CPU y en entornos con recursos limitados por su tamano tiny (~17M de parametros).
- Exportacion a ONNX en fp32 y en QInt8 dinamico, apta para despliegue en produccion ligera.
- No dispone de tool calling, function calling, capacidades de agente, vision, audio ni modo de razonamiento extendido; es un modelo especializado en una unica tarea de transformacion secuencia a secuencia.
- No se documentan capacidades multilingues mas alla de la cobertura del corpus de entrenamiento ni comportamientos especiales adicionales.

## Casos de uso

- Sintesis de voz (TTS): el modelo genera la transcripcion fonetica que alimenta un sintetizador neuronal o concatenativo; su tamano tiny permite ejecutarlo en el mismo dispositivo que el sintetizador, incluso en movil.
- Reconocimiento automatico del habla (ASR): se usa como componente de lexico de pronunciacion para construir el diccionario fonetico que el decodificador del ASR necesita por idioma, aprovechando la cobertura de 151 lenguas.
- Sistemas de pronunciacion asistida: aplicaciones de aprendizaje de idiomas que muestran al usuario la transcripcion fonetica de una palabra o frase en cualquiera de los idiomas soportados, con inferencia en CPU y baja latencia.
- Normalizacion de lexicos foneticos: generacion y validacion automatica de diccionarios de pronunciacion para pipelines de TTS en produccion, donde el modelo rellena entradas faltantes de forma consistente con la convencion del idioma.
- Investigacion en destilacion de conocimiento: este artefacto sirve como referencia reproducible para estudiar por que el KD no supera al entrenamiento desde cero en G2P, util en trabajos de compresion de modelos.
- Despliegue en dispositivos de borde: la version ONNX QInt8 (~4x mas pequena que fp32) permite embeber el modelo en aplicaciones de escritorio o moviles sin GPU ni servidor.
- Prototipado rapido de herramientas linguisticas: al ser un modelo pequeno y con licencia Apache 2.0, se integra en scripts de procesamiento de corpus y en pipelines de investigacion sin coste de infraestructura.

## Benchmarks y rendimiento

| Modelo | Exactitud micro | Exactitud macro |
|---|---|---|
| tiny desde cero (recomendado) | 69,3% | 62,8% |
| tiny KD desde profesor 300M (este repo) | 66,2% | 56,7% |

Los datos proceden de la model card del autor sobre el corpus v3. No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, y ninguno de ellos seria aplicable a un modelo especializado en G2P.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para los ~70 MB de pesos; en torno a 0,2-0,3 GB con la version ONNX QInt8.
- GPU recomendadas: no requiere GPU; cualquier GPU consumer (GTX 1060, RTX 3060, RTX 4090) lo ejecuta con holgura, pero su uso tipico es en CPU.
- Cabe en cualquier GPU consumer e incluso en dispositivos de borde y moviles mediante ONNX.
- Opciones de despliegue: PyTorch nativo, ONNX Runtime (fp32 o QInt8), y potencialmente llama.cpp/Ollama no aplican por ser un modelo seq2seq de T5; vLLM y TGI no estan documentados para este artefacto.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo se espera latencia de milisegundos por palabra en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Exactitud micro | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| byt5-g2p-multilingual-tiny-kd (este) | ~17M | G2P | 66,2% | Apache 2.0 | HF, ONNX |
| byt5-g2p-multilingual-tiny | ~17M | G2P | 69,3% | Apache 2.0 | HF (recomendado por el autor) |
| byt5-p2g-multilingual-tiny | ~17M | P2G | no disponible | Apache 2.0 | HF |
| Profesor ByT5 300M | ~300M | G2P | no disponible | Apache 2.0 (ByT5 base) | HF |

La comparativa se limita a las variantes de la misma familia documentadas en la model card. No se dispone de datos de modelos G2P externos (por ejemplo, eSpeak NG o modelos G2P de terceros) en la informacion proporcionada.

## Limitaciones y advertencias

- El autor indica explicitamente que este no es el modelo tiny recomendado: la variante entrenada desde cero obtiene mejores resultados en G2P y deberia preferirse para produccion.
- La exactitud macro (56,7%) es notablemente inferior a la micro (66,2%), lo que sugiere un rendimiento desigual entre idiomas; los idiomas con menos datos en el corpus probablemente rindan peor.
- Riesgo de errores en palabras fuera del vocabulario o con grafias irregulares, inherente a cualquier modelo G2P; no se documentan tasas de alucinacion especificas.
- La convencion fonetica es unica por idioma, lo que limita la interoperabilidad directa con otros inventarios foneticos sin un mapeo previo.
- No se documentan sesgos especificos, pero la cobertura del corpus depende de lexicos con licencias permisivas, lo que puede infrarrepresentar variedades dialectales o idiomas con pocos recursos.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las licencias de los lexicos de origen (CC BY-SA, BSD, MIT) si se redistribuyen datos derivados.
- Es un artefacto de comparacion mantenido por el autor; no hay garantia de mantenimiento ni de actualizaciones futuras.
- No dispone de contexto largo documentado ni de capacidades generativas generales; su uso fuera de la tarea G2P no esta soportado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/willwade/byt5-g2p-multilingual-tiny-kd
- Variante recomendada (tiny desde cero): https://huggingface.co/willwade/byt5-g2p-multilingual-tiny
- Variante P2G tiny: https://huggingface.co/willwade/byt5-p2g-multilingual-tiny
- Repositorio de lexicos VoiceGarden: https://github.com/AACTools/voicegarden-lexicons
