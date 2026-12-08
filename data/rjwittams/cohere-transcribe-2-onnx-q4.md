# rjwittams/cohere-transcribe-2-onnx-q4

## Resumen

Cohere Transcribe 2.0 ONNX q4 es una conversión del modelo de reconocimiento automático del habla CohereLabs/cohere-transcribe-2.0 (2,15 mil millones de parámetros) a formato ONNX y cuantización de 4 bits, realizada por el desarrollador rjwittams. El objetivo no es otro que ejecutar el modelo íntegramente en el navegador mediante WebGPU (con WebAssembly como alternativa) a través de ONNX Runtime Web, de modo que el audio del usuario nunca abandona su dispositivo. Se trata, por tanto, de una conversión de pesos y no de un ajuste fino: los pesos originales son de Cohere y mantienen la licencia Apache 2.0.

El paquete separa el modelo en varios grafos ONNX: un codificador que transforma características log-mel en las claves y valores de atención cruzada del decodificador, un decodificador de un solo paso de decodificación voraz, y una cabeza CTC con límites de palabra para generar marcas de tiempo. Los pesos se cuantizan con MatMulNBits de 4 bits (asimétrico, bloque 32 en el codificador y bloque 64 en el decodificador), con activaciones en fp32 o fp16 según la variante.

La relevancia de esta ficha es doble: por un lado, demuestra que un modelo ASR de más de 2 mil millones de parámetros puede comprimirse hasta unos 1,27 GB de descarga para WebGPU y ejecutarse a unas 22 veces el tiempo real en un MacBook con chip M4 y Chrome; por otro, ofrece una alternativa de privacidad total para transcripción en cliente, sin depender de APIs externas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder para ASR, exportado a grafos ONNX con operadores contrib de ONNX Runtime (GroupQueryAttention, MultiHeadAttention, MatMulNBits) |
| Parametros totales | 2,15 mil millones (modelo base CohereLabs/cohere-transcribe-2.0) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits MatMulNBits asimétrico (bloque 32 en codificador, bloque 64 en decodificador); activaciones fp32 y fp16 |
| Idiomas soportados | no disponible en la información proporcionada (la evaluación menciona 14 idiomas en FLEURS) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (encoder.onnx, encoder-fp16.onnx, decoder.onnx, align.onnx) más decoder.bin/decoder.json para el decodificador WebGPU escrito a mano |

## Arquitectura y entrenamiento

El modelo base es un transformer encoder-decoder orientado a reconocimiento automático del habla. La conversión distribuye el trabajo en cuatro grafos: el codificador convierte características log-mel en claves y valores de atención cruzada; el decodificador implementa un único paso de decodificación voraz construido con operadores contrib de ONNX Runtime; la cabeza align.onnx contiene las cabezas CTC y de límites de palabra para marcas de tiempo; y el par decoder.bin/decoder.json reproduce los mismos pesos del decodificador en un formato pensado para el decodificador WebGPU escrito a mano en Earshot.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo original. La conversión en sí no introduce entrenamiento: es un proceso de exportación, cuantización y verificación ejecutado mediante scripts del repositorio Earshot (export_onnx.py, build_decoder.py, quantize.py, fuse_rmsnorm.py, export_webgpu.py, externalize.py, manifest.py). La innovación técnica destacable es la cuantización de 4 bits con MatMulNBits y la separación en grafos que permite ejecutar el modelo en WebGPU con shader-f16 o en WebAssembly como alternativa.

## Capacidades

- Reconocimiento automático del habla (ASR) con decodificación voraz sobre características log-mel.
- Generación de marcas de tiempo a nivel de palabra mediante las cabezas CTC y de límites de palabra del grafo align.onnx.
- Ejecución en navegador con WebGPU (preferente) y WebAssembly como alternativa, usando ONNX Runtime Web.
- Procesamiento local: el audio no sale del dispositivo del usuario.
- Variante con activaciones fp16 para GPUs con soporte de shader-f16 en WebGPU.
- Evaluación multilingüe reportada sobre 14 idiomas en el conjunto FLEURS.
- No se documentan capacidades de tool calling, agentes, visión ni audio más allá del propio ASR.

## Casos de uso

- Transcripción de reuniones en el navegador: el modelo puede transcribir audio capturado por el micrófono o subido por el usuario sin enviar datos a un servidor, gracias a la ejecución local con WebGPU y a las marcas de tiempo por palabra.
- Subtitulado de vídeos en cliente: la cabeza CTC y de límites de palabra permite generar subtítulos sincronizados a nivel de palabra directamente en una aplicación web.
- Aplicaciones de accesibilidad: dictado por voz en herramientas web para usuarios con movilidad reducida, con la ventaja de que el audio permanece en el dispositivo.
- Herramientas de periodismo y entrevistas: transcripción de grabaciones sensibles en el propio portátil del periodista, evitando subir material confidencial a servicios en la nube.
- Prototipado rápido de interfaces de voz: integración en demos de Hugging Face Spaces (como Earshot) para probar ASR de 2,15 mil millones de parámetros sin infraestructura de servidor.
- Aplicaciones educativas y de investigación: transcripción de clases o corpus de audio en el navegador, con la posibilidad de desplegar el modelo en WebAssembly en equipos sin GPU dedicada.
- Evaluación comparativa de ASR en local: uso del paquete ONNX para medir latencia y precisión en distintos navegadores y GPUs sin depender de APIs externas.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Tasa de error de palabra (WER) en 28 clips FLEURS, 14 idiomas, verbatim, voraz | 16,63 % (referencias humanas) |
| WER de las salidas publicadas por Cohere en el mismo conjunto | 17,03 % |
| Divergencia respecto a las salidas de Cohere | 2,15 % |
| Tamano de descarga para WebGPU | aproximadamente 1,27 GB |
| Latencia en MacBook M4 con Chrome, clip de 25 s | aproximadamente 1,2 s (unas 22 veces el tiempo real) |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, dado que se trata de un modelo ASR.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el paquete completo ocupa 2,6 GB en el repositorio y la descarga para WebGPU es de aproximadamente 1,27 GB.
- GPU recomendadas: no se especifican modelos concretos; la evaluación se realizó en un MacBook con chip M4. Se requiere soporte de WebGPU en el navegador, con shader-f16 para la variante fp16.
- Cabe en GPU de consumo: sí, siempre que el navegador soporte WebGPU; la variante WebAssembly permite ejecución en CPU sin GPU dedicada.
- Opciones de despliegue: ONNX Runtime Web (navegador), ONNX Runtime nativo; los grafos usan operadores contrib, por lo que no funcionan en un runtime ONNX genérico. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: aproximadamente 1,2 s para un clip de 25 s en M4 con Chrome (unas 22 veces el tiempo real); no se dispone de más cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rjwittams/cohere-transcribe-2-onnx-q4 | 2,15 mil millones | no disponible | ONNX 4 bits | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| CohereLabs/cohere-transcribe-2.0 | 2,15 mil millones | no disponible | no disponible | Apache 2.0 | Hugging Face (modelo base) |
| Whisper large-v3 (referencia ASR) | no disponible en la información proporcionada | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la información proporcionada para comparar rendimiento con alternativas de forma rigurosa; la única comparación numérica disponible es la divergencia del 2,15 % respecto a las salidas del modelo base de Cohere.

## Limitaciones y advertencias

- Es una conversión cuantizada a 4 bits, no un ajuste fino: la precisión puede diferir de la del modelo original, con una divergencia medida del 2,15 % en el conjunto de evaluación.
- Los grafos dependen de operadores contrib de ONNX Runtime; no son portables a runtimes ONNX genéricos.
- Requiere WebGPU para un rendimiento adecuado; WebAssembly funciona como alternativa pero con menor velocidad.
- El tokenizador, los filtros mel y la construcción de prompts no forman parte del paquete: viven en la aplicación (Earshot), lo que complica la reutilización directa.
- No se documentan sesgos conocidos, riesgo de alucinación específico ni limitaciones de contexto o idioma más allá de los 14 idiomas evaluados en FLEURS.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base CohereLabs/cohere-transcribe-2.0.
- El repositorio no tiene descargas ni likes, por lo que no hay evidencia de uso en producción ni de mantenimiento continuado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rjwittams/cohere-transcribe-2-onnx-q4
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Demo Earshot en Hugging Face Spaces: https://huggingface.co/spaces/rjwittams/earshot
- Repositorio Earshot con los scripts de exportación y cuantización: https://github.com/rjwittams/earshot
