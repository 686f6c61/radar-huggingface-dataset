# Suarify/kecil-tts-firdaus-v0.1

## Resumen

Kecil-TTS Firdaus v0.1 es un modelo de síntesis de voz (text-to-speech) en bahasa melayu (Malasia) con voz masculina, desarrollado por Suarify. Se trata de un modelo extremadamente compacto: 7,9 millones de parámetros y un único archivo ONNX de 8,47 MB con pesos cuantizados a int8, lo que permite ejecutarlo íntegramente en el navegador mediante transformers.js (WebGPU o WASM) o en un solo hilo de CPU en Python, sin conexión a red ni coste de servidor.

El modelo deriva del checkpoint Paradee-8M-v1.3 de Sahil Mahendrakar y se construyó con la receta Path-B de Yati v0.5: 1.281 clips de Yati convertidos con ChatterboxVC a la referencia de voz `am_fenrir`, normalizados en sonoridad, y posteriormente entrenados el lado de texto, el decodificador y una etapa adversarial corta partiendo de los pesos de Yati v0.5. La salida es mono a 24 kHz.

Su relevancia es doble: por un lado, demuestra que es viable desplegar TTS neuronal multilingüe en el cliente con un peso inferior a 10 MB; por otro, el propio autor advierte de que es una versión temprana y tosca, con calidad medida (UTMOS 1,843) por debajo de sus modelos hermanos. Es un modelo para experimentación e integración en producto, no para producción de audio de alta fidelidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TTS neuronal derivada de Paradee-8M (decodificador con cabeza de texto, decodificador acústico y cabeza log-F0); no se detalla la topología interna exacta |
| Parametros totales | 7,9 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada `input_ids` int64 `[1,T]`; no se publica límite de tokens) |
| Tipos de cuantizacion | int8 (archivo `onnx/model_quantized.onnx`); se menciona un checkpoint no-GAN alternativo |
| Idiomas soportados | Bahasa Melayu (Malasia), código `ms` |
| Licencia | CC BY 4.0 (pesos y código); `lexicon_e.json` derivado de Wiktionary bajo CC BY-SA 4.0 |
| Formato de pesos | ONNX (transformers.js); wheel de Python `kecil_tts-0.1.0-py3-none-any.whl` |
| Frecuencia de muestreo | 24 kHz mono |
| Entradas | `input_ids` (int64 `[1,T]`) y `speed` (float32 `[1]`) |
| Tamano del archivo | 8,47 MB (int8) |

## Arquitectura y entrenamiento

El modelo sigue la receta Path-B descrita en Yati v0.5. Se parte del checkpoint Paradee-8M-v1.3 (Sahil Mahendrakar) y se entrena el lado de texto, el decodificador y una etapa adversarial corta a partir de los pesos de Yati v0.5. Los datos de entrenamiento son 1.281 clips de Yati convertidos una sola vez con ChatterboxVC a la referencia de voz `am_fenrir` y normalizados en sonoridad. El identificador interno de entrenamiento es `fenrir`.

La innovación técnica principal no está en la arquitectura sino en el empaquetado: un único archivo ONNX cuantizado a int8 con cero operaciones en float64 y parcheado para WebGPU, lo que permite inferencia totalmente offline en el navegador o en una sola hebra de CPU. La cabeza log-F0 se recentró correctamente al rango de tono masculino (unos 122 Hz frente a los 200 Hz de Yati), lo que confirma que el comportamiento es del modelo y no un fallo de configuración. No se publican detalles sobre el número total de tokens de entrenamiento ni sobre el uso de RLHF o DPO.

## Capacidades

- Síntesis de voz a partir de texto en bahasa melayu con voz masculina.
- Control de velocidad mediante la entrada `speed` (float32).
- Ejecución en navegador con transformers.js, tanto en WebGPU como en WASM.
- Ejecución en Python con onnxruntime en un solo hilo de CPU.
- Funcionamiento totalmente offline: ningún dato sale del dispositivo.
- Salida de audio mono a 24 kHz.
- No soporta tool calling, function calling, agentes, visión, audio de entrada ni modo de razonamiento; es exclusivamente un modelo TTS.
- Capacidad multilingüe limitada al malayo; no se documentan otros idiomas.

## Casos de uso

- Lectura por voz en aplicaciones web offline: integrar el ONNX con transformers.js para que una web lea contenido en malayo sin enviar texto a un servidor, aprovechando los 8,47 MB del archivo y la ejecución en WebGPU.
- Asistentes de accesibilidad en dispositivos de bajos recursos: un único hilo de CPU basta para generar voz masculina en malayo, lo que permite incorporar TTS en terminales modestos o entornos sin GPU.
- Prototipado rápido de interfaces de voz: la wheel de Python y la API `KecilTTS.from_pretrained` permiten generar un WAV en pocas líneas para validar flujos de conversación antes de invertir en un modelo mayor.
- Sistemas de aviso y megafonía local: frases pregrabadas o dinámicas en malayo generadas en el propio dispositivo, sin coste de API (el autor indica coste RM 0).
- Investigación en TTS de muy bajo presupuesto: sirve como línea base reproducible para comparar recetas de destilación y cuantización sobre Paradee-8M, con métricas UTMOS y F0 publicadas.
- Aplicaciones educativas de aprendizaje de malayo: reproducción de frases de ejemplo con voz masculina y velocidad ajustable para ejercicios de escucha.
- Demos y pruebas de integración de transformers.js: caso de prueba de un pipeline TTS completo en el navegador con un solo archivo de pesos.

## Benchmarks y rendimiento

| Modelo | UTMOS media / p10 |
|---|---|
| Chatterbox teacher (techo) | 3,553 / 3,162 |
| Yati v0.5 | 2,275 / 1,793 |
| Nicole v0.1 | 2,180 / 1,765 |
| Firdaus v0.1 (este modelo) | 1,843 / 1,465 |
| Michael v0.3.1 | 1,813 / 1,445 |

Métricas de salud de F0 en filas reservadas: caída de sonoridad del 33 %, error V/UV del 36 % y ratio de span 10-90 de 2,35, frente al 18 % / 28 % / 3,35 de Yati. Un checkpoint no-GAN obtuvo UTMOS 1,27, por lo que se publica el checkpoint adversarial. No se ha publicado cifra de CER para este modelo.

## Requisitos de hardware

- VRAM estimada: prácticamente nula; el modelo ocupa 8,47 MB en int8 y cabe en cualquier GPU consumer, incluida una iGPU.
- GPU recomendadas: cualquiera con soporte WebGPU para la ruta de navegador; en Python basta CPU, sin necesidad de GPU dedicada.
- Cabe en GPU consumer: sí, en todas; también funciona en CPU de un solo hilo.
- Opciones de despliegue: transformers.js (WebGPU o WASM) en navegador, onnxruntime en Python mediante la wheel `kecil_tts`, y el archivo ONNX directamente con cualquier runtime compatible.
- Latencia y throughput: no se publican cifras concretas; el autor destaca el bajo coste (un hilo de CPU, sin servidor) pero no da medidas de tiempo real.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (UTMOS) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kecil-TTS Firdaus v0.1 | 7,9 M | no disponible | 1,843 / 1,465 | CC BY 4.0 | Hugging Face, ONNX |
| Kecil-TTS Yati v0.5 | no disponible | no disponible | 2,275 / 1,793 | no disponible en la informacion | Hugging Face |
| Kecil-TTS Nicole v0.1 | no disponible | no disponible | 2,180 / 1,765 | no disponible en la informacion | Hugging Face |
| Kecil-TTS Michael v0.3.1 | no disponible | no disponible | 1,813 / 1,445 | no disponible en la informacion | Hugging Face |
| Paradee-8M-v1.3 (base) | ~8 M | no disponible | no disponible | no disponible en la informacion | Hugging Face |

## Limitaciones y advertencias

- Calidad tosca reconocida por el autor: la prueba de escucha interna describe la voz como robótica y el UTMOS (1,843) queda por debajo de los demás modelos de la familia.
- Salud de F0 deficiente: caída de sonoridad del 33 % y error V/UV del 36 %, con posible inestabilidad en el tono.
- Sin cifra de CER publicada, por lo que no hay medida objetiva de inteligibilidad.
- Sesgos: al entrenarse sobre 1.281 clips de una única voz convertida, puede heredar características y limitaciones de ese corpus; no se documentan sesgos adicionales.
- Riesgo de alucinación acústica y artefactos en frases fuera del dominio de entrenamiento.
- Idioma limitado al malayo de Malasia; no se garantiza comportamiento en otros idiomas o variantes.
- Licencia CC BY 4.0 permite uso comercial con atribución, pero el léxico derivado de Wiktionary queda bajo CC BY-SA 4.0, lo que impone condiciones adicionales de compartición.
- Es voz sintética: el autor pide indicarlo explícitamente al usarla.
- No apta para producción de audio de alta fidelidad sin una evaluación previa; el propio autor la publica como versión temprana.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Suarify/kecil-tts-firdaus-v0.1
- Modelo base: https://huggingface.co/sahilmahendrakar/Paradee-8M-v1.3
- Receta de referencia Yati v0.5: https://huggingface.co/Suarify/kecil-tts-yati-v0.5.0
