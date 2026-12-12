# ryusei-46/cohere-transcribe-2-ONNX

## Resumen

Cohere Transcribe 2 ONNX es una exportación y cuantización del modelo de reconocimiento automático del habla CohereLabs/cohere-transcribe-2.0, desarrollado originalmente por Cohere. El trabajo de exportación lo firma el usuario ryusei-46 y su objetivo es hacer viable la inferencia del modelo en el navegador mediante ONNX Runtime Web con aceleración WebGPU, sin necesidad de servidores ni GPU dedicadas en el cliente.

El modelo base es un sistema ASR de aproximadamente 2.000 millones de parámetros con licencia Apache 2.0, capaz de transcribir audio en 14 idiomas (árabe, alemán, griego, inglés, español, francés, italiano, japonés, coreano, neerlandés, polaco, portugués, vietnamita y chino). Esta versión ONNX añade salidas auxiliares en el encoder (claves y valores de cross-attention de las 8 capas del decoder, más el log-softmax de la cabeza CTC de timestamps) que permiten decodificación greedy con caché KV explícita y alineamiento forzado CTC de palabras directamente en el navegador.

Su relevancia radica en que demuestra que un modelo ASR de 2B puede ejecutarse en un navegador con cuantización de 4 bits y activaciones fp32 (sin requerir shader-f16), manteniendo una degradación de precisión inferior a 0,3 puntos porcentuales respecto al modelo original en las pruebas publicadas sobre FLEURS. El repositorio tiene 1,4 GB y está pensado como evaluación para una herramienta de transcripción web.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (ASR) exportado a ONNX; encoder con convoluciones y atención, decoder autorregresivo con cross-attention |
| Parametros totales | ~2B (modelo base Cohere Transcribe 2.0) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Segmentos de audio de hasta 35 segundos (el processor original divide audio de más de 30 s) |
| Tipos de cuantizacion | 4 bits en pesos MatMul (MatMulNBits, bloque 32, simétrico); activaciones fp32 |
| Idiomas soportados | ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh (14 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (encoder_q4.onnx, decoder_q4.onnx); tokenizer y configs en JSON |

## Arquitectura y entrenamiento

El modelo base es un sistema ASR encoder-decoder de tipo transformer. El encoder procesa características log-mel (16 kHz, n_fft 512, ventana 400 con Hann simétrico, hop 160, preénfasis 0.97, 128 bandas slaney, log(x + 2^-24) y normalización por media y desviación estándar insesgada) y produce representaciones que alimentan un decoder autorregresivo con cross-attention de 8 capas. El decoder genera tokens de transcripción con un prompt de contexto que incluye etiquetas especiales de inicio, control de puntuación y verbatim, y código de idioma.

Esta exportación ONNX no reentrena pesos: parte de los pesos bf16 originales, los lee como fp32 con transformers 5.28.0.dev0 y los exporta con torch.onnx.export (TorchScript, opset 17). Las modificaciones incluyen: (1) el encoder devuelve además las claves y valores de cross-attention de las 8 capas del decoder y el log-softmax de la cabeza CTC de timestamps de palabra (sin la cabeza de límites de palabra); (2) el decoder se exporta como grafo con entradas y salidas de caché KV de self-attention, devolviendo solo los logits de la última posición; (3) las convoluciones pointwise (kernel 1) del encoder y la cabeza de timestamps se reescriben como MatMul para poder cuantizarlas; (4) cuantización de pesos MatMul a 4 bits con onnxruntime 1.23.2. La decodificación es greedy hasta el token de fin de texto, con alineamiento forzado CTC para timestamps de palabra.

## Capacidades

- Transcripción de voz a texto en 14 idiomas, con detección guiada por código de idioma en el prompt.
- Generación de timestamps a nivel de palabra mediante alineamiento forzado CTC sobre la cabeza de timestamps del encoder.
- Decodificación autorregresiva con caché KV explícita, adecuada para ejecución incremental en el navegador.
- Procesamiento de segmentos de audio de hasta 35 segundos por pasada.
- Ejecución en navegador mediante ONNX Runtime Web con WebGPU, sin requerir shader-f16.
- Soporte de puntuación y modo verbatim a través de etiquetas de control en el prompt.
- No se documentan capacidades de tool calling, agentes, visión ni audio más allá de la transcripción.

## Casos de uso

- Transcripción en el navegador sin servidor: la herramienta transcriber.tools.ryusei.io integra esta exportación para transcribir audio localmente con WebGPU, evitando enviar datos a un backend y reduciendo costes de infraestructura.
- Subtitulado con timestamps de palabra: la salida CTC de timestamps permite generar subtítulos sincronizados a nivel de palabra en aplicaciones web de edición de vídeo o accesibilidad.
- Dictado y notas de voz en aplicaciones web: el modelo puede transcribir grabaciones cortas (hasta 35 s por segmento) en el cliente, con soporte para 14 idiomas y sin dependencia de red una vez cargado el modelo.
- Investigación en ASR multilingüe: sirve como referencia reproducible de un modelo de 2B en formato ONNX con métricas FLEURS por idioma, útil para comparar cuantizaciones y backends (WebGPU frente a CPU).
- Evaluación de cuantización 4 bits en producción: el repositorio documenta la degradación (≤0,3 puntos) frente al modelo fp32, lo que permite decidir si la cuantización es aceptable para un despliegue concreto.
- Procesamiento por lotes en CPU con ONNX Runtime: para los idiomas europeos, la model card reporta mediciones en CPU con ONNX Runtime, lo que habilita pipelines de transcripción en servidores sin GPU.
- Integración en herramientas de accesibilidad: transcripción en tiempo casi real de reuniones o clases en el navegador, con selección de idioma entre los 14 soportados.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre FLEURS (100 utterances por idioma; CER para ja, ko y zh; WER para el resto; normalización de Whisper):

| Forma | ja | en | es | ko | zh | fr | pt | it | de | nl | pl |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Modelo original (PyTorch fp32, CPU) | 3,1 | 3,6 | 2,8 | 3,8 | 7,6 | 4,9 | 3,4 | 2,1 | 3,9 | 4,5 | 5,1 |
| Esta exportación q4 (5 idiomas en WebGPU Radeon 780M; 6 europeos en ONNX Runtime CPU) | 3,1 | 3,8 | 3,0 | 4,0 | 7,5 | 4,8 | 3,7 | 2,0 | 4,1 | 4,7 | 5,4 |

La diferencia entre q4 y el original es de 0,3 puntos o menos; en los 5 idiomas medidos en WebGPU la diferencia es de 0,2 puntos o menos, y frente a la misma q4 en CPU la diferencia es de 0,1 puntos o menos (medición del 2026-12-09). No se publican benchmarks de otros conjuntos (MMLU, HumanEval, GSM8K) por tratarse de un modelo ASR.

## Requisitos de hardware

- VRAM estimada: el encoder q4 ocupa 1.266.173.818 bytes y el decoder q4 151.314.544 bytes; con activaciones fp32 el consumo es superior al tamaño de pesos, aunque no se publica una cifra exacta de VRAM.
- GPU recomendadas: la model card cita una Radeon 780M (GPU integrada) para las pruebas WebGPU; no se especifican A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: sí, al menos en iGPU como la Radeon 780M; no se documentan requisitos mínimos formales.
- Opciones de despliegue: ONNX Runtime Web con WebGPU en navegador; ONNX Runtime en CPU para servidores; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este formato ASR).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto/duración | Idiomas | Licencia | Formato/despliegue |
|---|---|---|---|---|---|
| Cohere Transcribe 2 ONNX (esta ficha) | ~2B | segmentos de hasta 35 s | 14 | Apache 2.0 | ONNX, WebGPU/CPU |
| CohereLabs/cohere-transcribe-2.0 (original) | ~2B | segmentos de hasta 30 s (processor) | 14 | Apache 2.0 | safetensors (bf16), PyTorch |
| ryusei-46/cohere-transcribe-2-nano-ONNX | no disponible | no disponible | no disponible | Apache 2.0 (según repo) | ONNX |

No se dispone de datos de benchmarks de modelos alternativos en la información proporcionada para una comparación cuantitativa adicional.

## Limitaciones y advertencias

- No es una versión oficial de Cohere; es una exportación modificada y cuantizada, por lo que cualquier incidencia debe atribuirse al exportador, no al modelo original.
- La cuantización 4 bits introduce una degradación medible (hasta 0,3 puntos en FLEURS) que puede ampliarse en dominios distintos al de evaluación.
- Los segmentos de audio están limitados a 35 segundos; audios más largos requieren segmentación previa.
- Solo se incluye la cabeza CTC de timestamps de palabra, no la de límites de palabra, lo que limita el alineamiento a nivel de palabra.
- No se documentan sesgos específicos, pero al ser un modelo ASR multilingüe puede presentar diferencias de precisión entre idiomas (por ejemplo, chino con CER 7,5 frente a italiano con 2,0).
- Riesgo de alucinación en transcripciones con audio ruidoso o silencios; no se documenta mitigación específica.
- La licencia Apache 2.0 permite uso comercial, pero debe conservarse el aviso de licencia y reconocerse la modificación respecto al original.
- El repositorio tiene pocas descargas (73) y ningún like en el momento de la consulta, lo que sugiere validación comunitaria limitada.

## Enlaces

- Hugging Face: https://huggingface.co/ryusei-46/cohere-transcribe-2-ONNX
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Versión Nano: https://huggingface.co/ryusei-46/cohere-transcribe-2-nano-ONNX
- Herramienta de transcripción: https://transcriber.tools.ryusei.io/
- Documentación de ONNX Runtime Web: https://onnxruntime.ai/docs/tutorials/web/
