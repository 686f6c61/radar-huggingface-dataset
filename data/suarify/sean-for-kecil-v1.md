# Suarify/sean-for-kecil-v1

## Resumen

sean-for-kecil-v1 es un modelo de sintesis de voz (text-to-speech) de un solo hablante, desarrollado por Suarify para Bahasa Melayu de Malasia. Se distribuye como un modelo ONNX ligero que forma parte del ecosistema Kecil TTS, junto con un modulo de G2P (grafema a fonema) especifico para malayo, normalizador de texto y lexicones. El modelo se ha entrenado mediante destilacion desde Chatterbox, usando 1.140 clips con la etiqueta de idioma "ms" y una voz aprobada por el propietario.

La relevancia del modelo es acotada: se trata de material candidato a publicacion (release candidate) con un unico hablante, orientado a aplicaciones que necesiten sintesis de voz en malayo con un peso muy reducido (34,8 MB en fp32, 8,49 MB en int8). No es un modelo multilingue ni un sistema TTS generalista; su utilidad se limita al idioma malayo y a la voz concreta autorizada por el propietario.

La arquitectura subyacente no se detalla en la model card mas alla de la referencia a Kokoro/Paradee en la seccion de licencia y a Chatterbox como profesor en la destilacion. El contexto, el numero de parametros y la composicion exacta del dataset de entrenamiento no estan disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (referencias a Kokoro/Paradee y distilacion desde Chatterbox) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no de texto) |
| Tipos de cuantizacion | fp32 (raw), int8 (raw) |
| Idiomas soportados | malayo de Malasia (ms) |
| Licencia | other / custom (revisar terminos de Kokoro/Paradee) |
| Formato de pesos | ONNX (model.onnx, model_int8.onnx) |

## Arquitectura y entrenamiento

El modelo se distribuye como grafo ONNX para inferencia con onnxruntime, acompanado de un paquete `kecil_tts/` que incluye G2P para malayo, normalizador de texto, lexicones y el codigo de inferencia. La sintesis se realiza a 24 kHz mono en formato WAV. No se especifica la arquitectura interna (transformer, difusion, VITS, etc.) ni el numero de parametros; la model card solo menciona referencias a Kokoro/Paradee en el apartado de licencia.

El entrenamiento se basa en destilacion desde Chatterbox: se generaron 1.140 clips con `language_id="ms"` usando un prompt de voz aprobado por el propietario, sin etapa adicional de ChatterboxVC. Se aceptaron 1.114 filas. El decodificador se entreno durante 12.000 pasos, mientras que el componente de texto alcanzo su mejor paso en 4.000 y se entreno hasta 8.000. No se detalla el volumen de tokens, la composicion del dataset ni si hubo RLHF o DPO (no aplica habitualmente en TTS). La innovacion principal es el empaquetado ligero en ONNX con G2P especifico para malayo y la posibilidad de ejecutar en CPU.

## Capacidades

- Sintesis de voz de un solo hablante en malayo de Malasia (Bahasa Melayu).
- Conversion de texto a audio a 24 kHz mono en WAV.
- Normalizacion de texto y G2P especifico para malayo incluidos en el paquete.
- Inferencia via ONNX Runtime, con variante int8 para reducir tamano.
- No soporta tool calling ni function calling (no es un modelo de lenguaje).
- No soporta agentes ni razonamiento multi-paso.
- No es multilingue: solo malayo.
- No incluye vision ni audio de entrada; es exclusivamente texto a voz.
- No se documenta un modo de razonamiento ni etiquetas think.

## Casos de uso

- Lectura de textos en malayo para aplicaciones de accesibilidad: el modelo convierte articulos o mensajes en audio a 24 kHz con un peso de 34,8 MB, adecuado para integrarse en apps moviles o de escritorio sin GPU.
- Asistentes de voz embebidos en malayo: al ejecutarse con onnxruntime en CPU, puede desplegarse en dispositivos con recursos limitados para respuestas habladas de un unico hablante autorizado.
- Generacion de avisos y notificaciones habladas: util para sistemas de megafonia o notificaciones en malayo donde se requiere una voz concreta y no se necesita variabilidad de hablantes.
- Prototipado de interfaces conversacionales en malayo: el paquete incluye G2P y normalizador, lo que simplifica la integracion en pipelines de TTS para pruebas de concepto.
- Audiolibros o narracion de contenido corto en malayo: con la limitacion de que numeros, fechas y nombres pueden fallar, es adecuado para textos sencillos y revisados manualmente.
- Investigacion en destilacion de TTS: el modelo sirve como ejemplo de destilacion desde Chatterbox a un modelo ONNX ligero, util para estudiar compromisos entre tamano y calidad en lenguas de bajos recursos.
- Integracion en demos web via Hugging Face Spaces: existe un Space asociado que permite probar la sintesis sin infraestructura propia.

## Benchmarks y rendimiento

Evaluacion held-out con Scicom Tiny Malaysian STT (Transducer + CTC, sin Whisper), 60 filas:

| Metrica | CER | WER |
|---|---|---|
| Transducer E2E raw fp32 | 0,0583 | 0,1426 |
| CTC E2E raw fp32 | 0,0728 | 0,1864 |
| Transducer objetivo (target) | 0,0381 | 0,1108 |

No se han publicado resultados de benchmarks comparativos con otros modelos TTS en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica en la mayoria de despliegues; el modelo ONNX fp32 ocupa 34,8 MB y el int8 8,49 MB, por lo que cabe en memoria RAM de cualquier equipo.
- GPU recomendadas: no se especifican; el modelo esta pensado para inferencia en CPU con onnxruntime. Cualquier GPU compatible con ONNX Runtime (por ejemplo, RTX 4090, A100, H100) puede acelerar la inferencia, pero no se documentan requisitos.
- Cabe en cualquier GPU de consumo e incluso en dispositivos sin GPU.
- Opciones de despliegue: onnxruntime (Python), con script `infer.py` incluido; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a TTS).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| sean-for-kecil-v1 | no disponible | no aplica | ms | other/custom | ONNX |
| Kokoro | no disponible en la informacion | no aplica | multiple | revisar terminos | no disponible |
| Chatterbox | no disponible en la informacion | no aplica | multiple | revisar terminos | no disponible |

No se dispone de datos de rendimiento comparables entre estos modelos en la informacion proporcionada. La comparativa se limita a la referencia de que sean-for-kecil-v1 se destila desde Chatterbox y que su licencia remite a los terminos de Kokoro/Paradee.

## Limitaciones y advertencias

- Dificultades documentadas con numeros, fechas, nombres, terminos poco frecuentes y code-switching.
- Artefactos leves de tipo "word-tail", "watery" o roboticos en la salida de audio.
- La comprobacion de similitud de hablante (noVC) estaba pendiente en el momento de la publicacion.
- No es un modelo de Singlish ni Manglish; solo malayo de Malasia.
- No se ha reclamado una aceptacion universal de calidad; es material release candidate.
- Licencia "other/custom": es necesario revisar los terminos upstream de Kokoro/Paradee antes de reutilizar.
- Uso prohibido para suplantacion de identidad, fraude o clonacion de voz no consentida.
- Solo se entreno con la voz del propietario; no se clono audio de terceros.
- Riesgo de alucinacion no aplica en el sentido de texto, pero si en pronunciacion incorrecta de terminos no cubiertos por el lexico.
- El repositorio tiene 0 descargas y 0 likes, sin validacion externa de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Suarify/sean-for-kecil-v1
- Space: https://huggingface.co/spaces/Suarify/sean-for-kecil
- GitHub: https://github.com/dragonjump/sean-for-kecil
- Pages: https://dragonjump.github.io/sean-for-kecil/
