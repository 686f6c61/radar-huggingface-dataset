# Suarify/kecil-tts-1m-yati

## Resumen

kecil-tts-1m-yati es un modelo de síntesis de voz (text-to-speech) en bahasa melayu (malasio) con voz femenina, desarrollado por Suarify. Su característica principal es el tamaño extremadamente reducido: el fichero ONNX cuantizado en int8 ocupa 983.073 bytes (menos de 1 MB) y contiene 690.342 parámetros en total. Se trata de un estudiante destilado de la voz Yati, con una arquitectura acústica transformer diminuta de forma "Chotu" más un vocoder fuente-filtro armónico, empaquetados en un único grafo ONNX.

El modelo está pensado para inferencia en el dispositivo: funciona en un solo hilo de CPU con onnxruntime y no requiere conexión a red ni servicios externos. La salida es audio mono a 24 kHz y la interfaz es compatible con los loaders de Kecil-TTS en Python y JavaScript (transformers.js). Es relevante para desarrolladores que necesitan TTS local, ligero y con licencia permisiva (CC BY 4.0) para aplicaciones en malayo, aunque con calidad de voz experimental y claramente limitada en naturalidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer acustico diminuto (forma "Chotu") + vocoder fuente-filtro armonico, en un unico grafo ONNX |
| Parametros totales | 690.342 (495.684 acusticos + 194.658 del vocoder) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | int8 (pesos cuantizados en el fichero `onnx/model_quantized.onnx`) |
| Idiomas soportados | Bahasa Melayu (Malasia), con palabras inglesas de uso comun en el habla malasia |
| Licencia | CC BY 4.0 |
| Formato de pesos | ONNX (unico grafo, `onnx/model_quantized.onnx`, 983.073 bytes) |

Datos adicionales de la model card: salida de audio a 24 kHz mono; entradas `input_ids` (int64 `[1,T]`, con 0-wrapping) y `speed` (float32 `[1]`); SHA256 del fichero `D4747D7BCDC46899F9A2684C47599C5B22491609FB6739D992A86DA7AB240A6F`; front end G2P malayo de Kecil bajo licencia Apache-2.0.

## Arquitectura y entrenamiento

El modelo combina un modelo acustico transformer de tamano muy reducido (arquitectura descrita como "Chotu-shaped") con un vocoder de fuente-filtro armonico, todo dentro de un unico grafo ONNX con pesos en int8. No se dispone de detalles sobre el numero de capas, dimensiones de atencion ni mecanismos de atencion concretos.

El entrenamiento se basa en destilacion a partir de voz sintetica del profesor Yati: filas originales del profesor mas filas de auto-destilacion de Yati, aproximadamente 277 minutos de audio. Los pesos publicados corresponden a la continuacion entrenada solo con datos del profesor (paso 2000), seleccionada sobre un conjunto conversacional reservado que nunca se uso en entrenamiento. No se menciona el uso de RLHF ni DPO.

## Capacidades

- Sintesis de voz (text-to-speech) en bahasa melayu con voz femenina.
- Salida de audio mono a 24 kHz.
- Control de velocidad mediante la entrada `speed`.
- Inferencia local en CPU con un solo hilo mediante onnxruntime, sin salida de datos del dispositivo.
- Compatibilidad directa con los loaders de Kecil-TTS en Python y JavaScript (transformers.js).
- Manejo de palabras inglesas de uso comun en el habla malasia (code-switching limitado).
- No dispone de tool calling, capacidades de agente, vision ni audio de entrada.

## Casos de uso

- Asistentes de voz locales en malayo: el modelo puede generar respuestas habladas en el dispositivo sin conexion, gracias a su tamano inferior a 1 MB y a la inferencia en un hilo de CPU.
- Sistemas embebidos y dispositivos con recursos muy limitados: al ocupar menos de 1 MB en disco y 690.342 parametros, cabe en microcontroladores o dispositivos IoT donde otros modelos TTS no caben.
- Aplicaciones web con transformers.js: la compatibilidad con el loader JavaScript permite integrar TTS en el navegador del cliente sin servidor de inferencia.
- Prototipado rapido de interfaces conversacionales en malayo: permite validar flujos de voz en fases tempranas con un coste de integracion minimo.
- Lectura de avisos cortos y frases prefijadas: el modelo rinde mejor en lineas cortas, por lo que es adecuado para mensajes breves de navegacion, alertas o confirmaciones.
- Privacidad en el procesamiento de voz: al no salir los datos del dispositivo, encaja en escenarios con requisitos de confidencialidad donde no se puede usar un servicio TTS en la nube.
- Generacion de audio sintetico para pruebas y desarrollo: util para generar muestras de voz en malayo en pipelines de test sin depender de APIs externas.

## Benchmarks y rendimiento

| Conjunto | Metrica | Parent v9 | kecil-tts-1m-yati |
|---|---|---|---|
| Conversacional no visto (50, nunca entrenado) | CER mediana (STT Tiny Malaysian) | 0.114 | 0.084 (ONNX) / 0.066 (PyTorch) |
| No visto (50) | Dinamica mel / banda HF | 0.173 / −29.2 dB | 0.196 / −27.5 dB |

La model card indica que, en escucha del propietario (escasa), el modelo suena mas claro que su padre v9 en lineas cortas evaluadas, pero la referencia del profesor sigue sonando mejor. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: practicamente nula; el modelo esta disenado para ejecutarse en CPU. El fichero ONNX pesa 983.073 bytes, por lo que la huella en memoria es minima.
- GPU recomendadas: no se requiere GPU; funciona en un solo hilo de CPU con onnxruntime.
- Cabe en cualquier GPU consumer y en dispositivos sin GPU (microcontroladores, Raspberry Pi, moviles).
- Opciones de despliegue: onnxruntime en Python, transformers.js en JavaScript/navegador, y los loaders de Kecil-TTS (paquete `kecil_tts` 0.5.0).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la informacion disponible. La unica referencia interna es el modelo padre "Parent v9" (Yati), frente al cual este modelo mejora la CER mediana en el conjunto conversacional no visto (0.084 ONNX / 0.066 PyTorch frente a 0.114), a costa de un empeoramiento en dinamica mel y banda HF.

## Limitaciones y advertencias

- La voz suena todavia algo robotica, especialmente en frases largas, donde el detalle se degrada a lo largo de la locucion.
- El code-switching con ingles es limitado y empeora la calidad.
- Es una voz experimental centrada en el tamano, no un reemplazo de naturalidad para Yati v0.5.
- Riesgo de alucinacion o artefactos en la sintesis no cuantificado en la informacion disponible.
- Licencia CC BY 4.0: permite uso comercial con atribucion; ademas se solicita divulgar que la voz es sintetica cuando se utilice.
- El front end G2P malayo de Kecil tiene licencia Apache-2.0 (ver NOTICE).
- El modelo solo soporta bahasa melayu (Malasia) con palabras inglesas comunes; no hay soporte multilingue general.
- La seleccion de pesos se hizo sobre un conjunto reservado, pero la evaluacion por escucha es escasa y del propio propietario.

## Enlaces

- Hugging Face: https://huggingface.co/Suarify/kecil-tts-1m-yati
- Paquete Python Kecil-TTS 0.5.0: https://huggingface.co/Suarify/kecil-tts-yati-v0.5.0/resolve/main/dist/kecil_tts-0.5.0-py3-none-any.whl
