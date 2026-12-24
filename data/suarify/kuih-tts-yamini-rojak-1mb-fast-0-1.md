# Suarify/kuih-tts-yamini-rojak-1mb-fast-0.1

## Resumen

Yamini · Rojak · Kuih TTS 1MB Fast 0.1 es un modelo de texto a voz (text-to-speech) publicado por el autor Suarify bajo el identificador `Suarify/kuih-tts-yamini-rojak-1mb-fast-0.1`. Se distribuye como un grafo ONNX de tan solo 987 449 bytes, con salida de audio mono a 24 kHz, y esta orientado a la sintesis de voz en singlish, manglish, malayo, mandarin y texto mezclado entre esos idiomas. El modelo se presenta como una version optimizada ("Fast") de la version base `Suarify/kuih-tts-yamini-rojak-1mb-v0.1`.

El objetivo del proyecto es ofrecer un motor de voz extremadamente compacto (por debajo de 1 MB solo para el grafo de pesos) que pueda ejecutarse en entornos con recursos muy limitados, manteniendo las voces del modelo original. La version Fast 0.1 conserva los pesos del hablante y aplica simplificaciones en el grafo: sustituye el banco armonico explicito por una suma de forma cerrada, precalcula la normalizacion de solapamiento y simplifica la interpolacion del limitador.

Su relevancia actual reside en el nicho de TTS ultraligero multilingue para el sudeste asiatico, una combinacion poco cubierta por los modelos TTS convencionales. No obstante, el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, no declara licencia y el propio autor advierte que las comprobaciones realizadas no establecen exactitud de pronunciacion ni equivalencia perceptiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de texto a voz serializada como grafo ONNX; no se detalla la topologia interna (no disponible) |
| Parametros totales | No disponible (el fichero ONNX ocupa 987 449 bytes, pero no se indica el numero de parametros) |
| Parametros activos | No aplica (no se describe como MoE) |
| Longitud de contexto | No disponible (no es un modelo de contexto; genera audio a partir de texto) |
| Tipos de cuantizacion | No disponible; se distribuye un unico grafo ONNX de precision no especificada |
| Idiomas soportados | Ingles (en), malayo (ms), mandarin (zh); con variantes singlish y manglish y texto mezclado |
| Licencia | No disponible |
| Formato de pesos | ONNX (`kuih-tts-yamini-rojak-1mb-fast-0.1.onnx`) |
| Frecuencia de muestreo de salida | 24 kHz, mono |
| Tamano del repositorio | 0.0 GB (el grafo pesa menos de 1 MB; el runtime y los recursos de pronunciacion requieren almacenamiento adicional) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo mas alla de su serializacion como grafo ONNX y de su origen en `Suarify/kuih-tts-yamini-rojak-1mb-v0.1`. La model card indica que la version Fast 0.1 retiene los pesos del hablante del modelo base y modifica el grafo: reemplaza el banco armonico explicito por una suma de forma cerrada, precalcula la normalizacion de solapamiento y simplifica la interpolacion del limitador. Estas optimizaciones buscan reducir el coste computacional y el tamano del grafo sin reentrenar.

En cuanto al entrenamiento, no se detallan el numero de tokens, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO; todos esos datos son "no disponible". El autor aclara que el numero de version "Fast" es independiente de la version de entrenamiento del modelo base. El pipeline incluye un script `synth.py` que requiere `requirements.txt` y el modelo de spaCy `en_core_web_sm`, y expone parametros de control de pitch (en semitonos), rango de variacion de pitch y velocidad.

## Capacidades

- Sintesis de texto a voz en singlish, manglish, malayo, mandarin y texto mezclado entre estos idiomas.
- Salida de audio mono a 24 kHz.
- Control de prosodia basico mediante parametros de pitch (en semitonos), rango de tono y velocidad de lectura.
- Ejecucion local mediante ONNX Runtime a traves del script `synth.py` incluido en el repositorio.
- Demo en navegador con manejo de streaming independiente del flujo local (segun la model card).
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multimodal, vision ni audio de entrada.

## Casos de uso

- Lectura de textos cortos en malayo o mandarin en aplicaciones de bajo consumo: el grafo de menos de 1 MB permite integrar TTS en clientes ligeros, moviles o dispositivos embebidos donde no cabe un modelo TTS convencional.
- Generacion de avisos de voz para interlocutores que mezclan malayo, ingles y mandarin (contexto singapurense o malasio): el modelo esta entrenado explicitamente para texto mixto y variantes singlish y manglish.
- Prototipado rapido de interfaces conversacionales: al ejecutarse en local con ONNX Runtime y un script de Python, permite iterar sobre locuciones sin depender de APIs externas de TTS.
- Accesibilidad en aplicaciones web con soporte de streaming en navegador: la demo del repositorio gestiona el streaming por separado, lo que facilita la reproduccion progresiva de audio en el cliente.
- Pruebas de doblaje o locucion con ajuste de pitch y velocidad: los parametros de semitonos, rango y velocidad permiten variar la entonacion y el ritmo para adaptar la locucion a distintos formatos.
- Evaluacion comparativa de modelos TTS compactos: el repositorio incluye un fichero `comparison.wav` con cuatro pares de audios (fuente compacta primero, Fast despues) y un `validation.json` con transcripciones y hashes, util como banco de pruebas para validar cambios en el grafo.
- Generacion de locuciones para contenidos multilingues de bajo presupuesto: la combinacion de malayo, mandarin e ingles con code-switching reduce la necesidad de mantener varios motores TTS separados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Las unicas metricas reportadas por el autor son de validacion tecnica: 60 comprobaciones de sintesis produjeron salida finita, no silenciosa y por debajo del nivel maximo; las duraciones de las demos coincidieron con las de la fuente compacta. El autor advierte explicitamente que estas comprobaciones no establecen exactitud de pronunciacion, equivalencia perceptiva ni velocidad especifica por dispositivo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el grafo ONNX pesa 987 449 bytes, pero el runtime ONNX y los recursos de pronunciacion anaden consumo no cuantificado en la model card.
- GPU recomendadas: no disponible. Por el tamano del grafo, el modelo esta disenado para ejecucion en CPU o en GPU de gama baja, pero el autor no especifica recomendaciones.
- Compatibilidad con GPU de consumo: presumiblemente si en cualquier GPU de consumo actual (RTX 4090, RTX 3060, etc.) e incluso en CPU, dado el tamano inferior a 1 MB del grafo; el autor no confirma cifras concretas.
- Opciones de despliegue: ONNX Runtime (libreria declarada `onnx`), script local `synth.py` con `requirements.txt` y `en_core_web_sm` de spaCy; demo en navegador con streaming. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo TTS ONNX.
- Latencia y throughput estimados: no disponible. El autor indica que las comprobaciones no establecen velocidad especifica por dispositivo.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (TTS ultraligero con soporte de singlish, manglish, malayo y mandarin).

Como referencia interna del propio proyecto, el modelo se basa en `Suarify/kuih-tts-yamini-rojak-1mb-v0.1`, que seria la version previa a las optimizaciones del grafo Fast; no se dispone de datos de rendimiento comparativo entre ambas versiones mas alla de la comparacion de audios incluida en `samples/comparison.wav`.

## Limitaciones y advertencias

- Licencia no declarada: no se especifican los terminos de uso, por lo que no se puede confirmar el permiso para uso comercial o redistribucion.
- Advertencia explicita del autor: las comprobaciones de validacion no establecen exactitud de pronunciacion, equivalencia perceptiva ni velocidad especifica por dispositivo.
- Sin benchmarks publicados: no hay datos de calidad subjetiva (MOS), inteligibilidad ni comparativas objetivas con otros motores TTS.
- Riesgo de alucinacion y errores de pronunciacion: al ser un modelo TTS, los fallos se manifiestan como pronunciaciones incorrectas, prosodia inadecuada o artefactos, especialmente en texto mixto entre ingles, malayo y mandarin.
- Dependencia de recursos adicionales: el runtime ONNX y los recursos de pronunciacion requieren almacenamiento extra no incluido en el grafo de 987 449 bytes; el repositorio completo debe descargarse para ejecutar `synth.py`.
- Requisito de spaCy: el script de sintesis necesita `en_core_web_sm`, lo que anade una dependencia externa al despliegue.
- Cobertura linguistica limitada: solo se declaran en, ms y zh (con singlish y manglish); no hay soporte documentado para castellano ni otras lenguas.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta, sin evidencia de uso en produccion ni comunidad activa.
- Sin datos de sesgos: no se documenta la composicion del dataset de entrenamiento, por lo que no se pueden evaluar sesgos demograficos o linguisticos.

## Enlaces

- Hugging Face: https://huggingface.co/Suarify/kuih-tts-yamini-rojak-1mb-fast-0.1
- Modelo base: https://huggingface.co/Suarify/kuih-tts-yamini-rojak-1mb-v0.1/tree/e4f5a05df6e1b40992c374f52210f4d57a4f7cda
- Grafo ONNX: https://huggingface.co/Suarify/kuih-tts-yamini-rojak-1mb-fast-0.1/blob/main/kuih-tts-yamini-rojak-1mb-fast-0.1.onnx
- Vista previa de audio: https://huggingface.co/Suarify/kuih-tts-yamini-rojak-1mb-fast-0.1/blob/main/samples/preview.wav
- Comparativa de cuatro pares: https://huggingface.co/Suarify/kuih-tts-yamini-rojak-1mb-fast-0.1/blob/main/samples/comparison.wav
- Validacion: https://huggingface.co/Suarify/kuih-tts-yamini-rojak-1mb-fast-0.1/blob/main/validation.json
