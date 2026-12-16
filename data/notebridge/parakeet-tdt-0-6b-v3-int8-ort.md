# NoteBridge/parakeet-tdt-0.6b-v3-int8-ort

## Resumen

NoteBridge/parakeet-tdt-0.6b-v3-int8-ort es una distribucion cuantizada a int8 y empaquetada en formato ORT (ONNX Runtime) del modelo de reconocimiento automatico del habla NVIDIA Parakeet TDT 0.6B v3. Lo publica el proyecto NoteBridge para su aplicacion Android de notas de voz, que transcribe grabaciones integramente en el dispositivo sin enviar audio ni texto a servidores externos.

El modelo es un transductor TDT (Token-and-Duration Transducer) de aproximadamente 0,6 mil millones de parametros que cubre 25 idiomas europeos, incluido el espanol, con entrada de audio mono a 16 kHz y 128 bins mel. La aportacion concreta de esta variante es la conversion del encoder a formato ORT con optimizacion "basic" en ONNX Runtime 1.32.0, lo que permite mapear el fichero desde almacenamiento en lugar de cargar unos 650 MB en memoria; segun la model card, esto habilita la ejecucion en telefonos con 2 GB de RAM.

Es relevante para desarrolladores moviles y de sistemas embebidos que necesiten ASR multilingue offline con huella de memoria reducida, y como ejemplo de flujo de cuantizacion y conversion de modelos NeMo a ONNX/ORT mantenido por la comunidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transductor TDT (Token-and-Duration Transducer) con encoder, decoder y joiner; 128 bins mel |
| Parametros totales | Aproximadamente 0,6 mil millones (segun el nombre del modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de ASR; no se especifica ventana de audio maxima) |
| Tipos de cuantizacion | int8 |
| Idiomas soportados | 25: bg, hr, cs, da, nl, en, et, fi, fr, de, el, hu, it, lv, lt, mt, pl, pt, ro, sk, sl, es, sv, ru, uk |
| Licencia | CC BY 4.0 |
| Formato de pesos | ORT (`encoder.int8.ort`) y ONNX (`decoder.int8.onnx`, `joiner.int8.onnx`), mas `tokens.txt` |
| Tamano del repositorio | 0,7 GB |
| Entrada de audio | 16 kHz mono |
| Runtime requerido | ONNX Runtime 1.32.0 o superior |

## Arquitectura y entrenamiento

El modelo base es NVIDIA Parakeet TDT 0.6B v3, un transductor TDT compuesto por tres redes: encoder, decoder y joiner. El decoder predice tokens y el joiner emite simultaneamente el token y su duracion, lo que permite saltar varios frames por paso de decodificacion y reduce el coste frente a un CTC o un transductor clasico. La entrada se representa con 128 bins mel a 16 kHz.

Esta variante no reentrena ni modifica los pesos: el encoder int8 publicado por el proyecto sherpa-onnx (`csukuangfj/sherpa-onnx-nemo-parakeet-tdt-0.6b-v3-int8`) se convierte a formato ORT con ONNX Runtime 1.32.0 y nivel de optimizacion de grafo "basic". Segun la model card, las transcripciones son identicas a las del fichero original. El decoder, el joiner y `tokens.txt` se copian sin cambios del repositorio de sherpa-onnx. No se documentan en la informacion disponible detalles sobre el dataset de entrenamiento, el numero de tokens vistos ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Reconocimiento automatico del habla (ASR) offline en 25 idiomas europeos, con espanol incluido.
- Transcripcion de audio mono a 16 kHz con 128 bins mel.
- Decodificacion TDT con prediccion conjunta de token y duracion.
- Ejecucion en dispositivo mediante ONNX Runtime, con soporte de memory mapping del encoder.
- Compatibilidad con el flujo de decodificacion de sherpa-onnx para el modelo int8 equivalente.
- No se documentan capacidades de traduccion, diarizacion de hablantes, puntuacion, marcas de tiempo a nivel de palabra ni tool calling en la informacion disponible.

## Casos de uso

- Notas de voz en Android: la aplicacion NoteBridge carga `encoder.int8.ort` con memory mapping y transcribe grabaciones localmente; al no salir el audio del dispositivo, se evita el coste de red y los problemas de privacidad en grabaciones personales o confidenciales.
- Transcripcion en telefonos de gama baja: con las opciones `session.use_ort_model_bytes_directly=1`, `session.use_ort_model_bytes_for_initializers=1` y `session.disable_prepacking=1`, el encoder se lee desde almacenamiento y el modelo cabe en dispositivos con 2 GB de RAM.
- Actas y reuniones multilingues: al cubrir 25 idiomas europeos, un mismo binario puede transcribir reuniones en espanol, frances, aleman o polaco sin descargar un modelo por idioma.
- Subtitulado y postproduccion de audio en escritorio: el decoder y el joiner en ONNX permiten integrar el modelo en un pipeline con ONNX Runtime en Windows, Linux o macOS para generar transcripciones por lotes.
- Asistentes de voz sin conexion: la inferencia local con int8 reduce el consumo de memoria y permite dictado en entornos sin conectividad, como vehiculos, aviacion o zonas rurales.
- Prototipado de ASR en aplicaciones web o de servidor ligero: al estar en ONNX, el mismo grafo puede ejecutarse con ONNX Runtime en Node.js o en un contenedor pequeno antes de decidir un despliegue mayor.
- Evaluacion comparativa de cuantizacion: sirve como referencia para medir la perdida de calidad de int8 frente al modelo NVIDIA original en un conjunto de audio propio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo afirma que las transcripciones de esta variante son identicas a las del fichero int8 de sherpa-onnx del que procede; no incluye cifras de WER, latencia ni throughput.

## Requisitos de hardware

- VRAM/RAM: el encoder int8 ocupa 653.874.672 bytes (unos 624 MB); decoder y joiner suman aproximadamente 17 MB. Con memory mapping y las opciones indicadas, la model card afirma que funciona en telefonos con 2 GB de memoria.
- GPU recomendadas: no se especifican. El formato ORT esta pensado para CPU y aceleradores moviles mediante ONNX Runtime; no se documenta soporte CUDA, TensorRT ni Core ML en la informacion disponible.
- GPU de consumo: no disponible; el objetivo declarado es ejecucion en Android, no en tarjetas graficas de escritorio.
- Opciones de despliegue: ONNX Runtime 1.32.0 o superior (`onnxruntime-android` como ejemplo citado), con memory mapping del fichero ORT. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de ASR.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| NoteBridge/parakeet-tdt-0.6b-v3-int8-ort | ~0,6 B | No disponible; entrada 16 kHz mono | 25 europeos | CC BY 4.0 | ORT + ONNX int8 | Encoder en ORT para memory mapping en Android |
| nvidia/parakeet-tdt-0.6b-v3 | ~0,6 B | No disponible; entrada 16 kHz mono | 25 europeos | CC BY 4.0 | Pesos NeMo | Modelo base original de NVIDIA |
| csukuangfj/sherpa-onnx-nemo-parakeet-tdt-0.6b-v3-int8 | ~0,6 B | No disponible; entrada 16 kHz mono | 25 europeos | CC BY 4.0 | ONNX int8 | Exportacion y cuantizacion de referencia; mismo decoder, joiner y tokens |
| Whisper large-v3 (referencia de categoria) | ~1,55 B | Ventana de 30 s | Amplio multilingue | MIT | Multiples | No disponible en la informacion proporcionada para comparar cifras |

La comparativa se limita a los datos disponibles; no hay cifras de WER ni de latencia para contrastar el rendimiento relativo frente a Whisper u otros modelos de ASR.

## Limitaciones y advertencias

- Solo se documentan 25 idiomas europeos; no hay soporte declarado para otras lenguas.
- El audio debe ser mono a 16 kHz; no se describe el comportamiento con audio estereo, otras frecuencias de muestreo o ruido de fondo intenso.
- No se publican cifras de WER ni evaluaciones de sesgo; el riesgo de alucinacion en ASR (transcripciones plausibles pero incorrectas en silencios o ruido) no esta cuantificado en la informacion disponible.
- La licencia CC BY 4.0 permite uso comercial, pero exige atribucion a NVIDIA por el modelo base, al proyecto sherpa-onnx por la exportacion y cuantizacion, y a NoteBridge por la conversion a ORT.
- Requiere ONNX Runtime 1.32.0 o superior; versiones anteriores pueden no leer correctamente el formato ORT generado.
- El modelo se distribuye "as is", sin garantias de ningun tipo, segun la model card.
- No se documentan capacidades de diarizacion, puntuacion automatica ni marcas de tiempo; si se necesitan, deben resolverse con componentes adicionales.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion de la comunidad ni informes de incidencias publicos.

## Enlaces

- Hugging Face: https://huggingface.co/NoteBridge/parakeet-tdt-0.6b-v3-int8-ort
- Modelo base: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Exportacion ONNX int8 de sherpa-onnx: https://huggingface.co/csukuangfj/sherpa-onnx-nemo-parakeet-tdt-0.6b-v3-int8
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
