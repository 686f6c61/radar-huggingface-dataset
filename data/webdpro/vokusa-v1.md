# webdpro/Vokusa-v1

## Resumen

Vokusa v1 es un modelo de síntesis de voz (text-to-speech) en inglés desarrollado por WebDPro Solutions. Se trata de un modelo extremadamente compacto: 1.346.182 parámetros en formato ONNX, con pesos cuantizados a int8 de tan solo 1,48 MB, diseñado para ejecutarse en CPU convencional o directamente en el navegador sin GPU ni servidor.

El modelo se entrenó mediante destilación a partir de un modelo de voz de mayor tamaño, lo que le permite mantener una inteligibilidad alta (3,5 % de palabras erróneas según un reconocedor automático) con un coste computacional mínimo. En una sola hebra de CPU alcanza 155× tiempo real en un Apple M5, con una mediana de 33 ms por frase.

Su relevancia radica en el nicho edge-AI: ofrece TTS local y privado (el texto no sale del dispositivo) con licencia Apache 2.0, lo que facilita su integración en aplicaciones web, dispositivos embebidos y pipelines sin dependencia de servicios en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo neuronal de TTS exportado a ONNX) |
| Parametros totales | 1.346.182 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (procesa una frase por pasada) |
| Tipos de cuantizacion | int8 y fp32 |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`vokusa_int8.onnx`, `vokusa_fp32.onnx`) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna (tipo de red, mecanismo de atención ni representación acústica). Lo que sí se especifica es que el modelo se entrenó por destilación: aprendió a partir de voz sintetizada por un modelo open source de mayor tamaño. La voz resultante es sintética y no se empleó ninguna grabación de una persona real en el entrenamiento.

El pipeline de inferencia consume `input_ids` (int64, secuencia de tokens que empieza y termina en 0), un `voice` (int64) y un `speed` (float32), y produce un `waveform` float32 a 24 kHz. El repositorio incluye un léxico de pronunciación (`lexicon_us.gz`) y un vocabulario de fonemas (`vocab.json`); las palabras ausentes del diccionario se pronostican a partir de su ortografía. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO.

## Capacidades

- Síntesis de voz en inglés a partir de texto, con salida de audio float32 a 24 kHz.
- Control de velocidad mediante el parámetro `speed`.
- Voz única disponible en esta versión: `heart` (mujer estadounidense).
- Generación frase a frase con API de streaming (`tts.stream`), que permite reproducir cada frase en cuanto está lista.
- Ejecución en CPU sin GPU y en navegador mediante ONNX Runtime.
- Inferencia local con privacidad: el texto no abandona el dispositivo.
- No se documentan capacidades de tool calling, agentes, visión, audio de entrada ni razonamiento multi-paso.

## Casos de uso

- Lectura de contenido web en el navegador: el modelo puede ejecutarse íntegramente en el cliente con ONNX Runtime, permitiendo leer artículos o notificaciones sin enviar el texto a un servidor y sin coste de infraestructura.
- Asistentes de voz embebidos en dispositivos: con 1,48 MB en int8 y 33 ms de mediana por frase en CPU, encaja en dispositivos con recursos limitados (Raspberry Pi, wearables, electrodomésticos conectados) donde no cabe un modelo TTS mayor.
- Accesibilidad en aplicaciones móviles y de escritorio: generación de avisos y mensajes hablados para usuarios con discapacidad visual, con la ventaja de que el procesamiento es offline.
- Sistemas de aviso en tiempo real: su velocidad de 155× tiempo real en una hebra permite encolar avisos cortos (alarmas, alertas de monitorización) y reproducirlos con latencia de decenas de milisegundos.
- Prototipado y demos de producto: el espacio en Hugging Face y la API de Python permiten integrar voz en demos sin depender de APIs de pago ni de claves externas.
- Generación de audio para entornos de pruebas: creación de locuciones sintéticas de frases cortas para tests de interfaz, simulaciones o datos de audio de baja criticidad, con la advertencia de indicar que la voz es sintética.
- Kioscos y terminales sin conexión: puntos de información en entornos con red restringida que necesitan leer mensajes en inglés sin servidor central.

## Benchmarks y rendimiento

Mediciones publicadas por el autor sobre 300 frases en inglés no usadas en entrenamiento:

| Metrica | INT8 | fp32 |
|---|---|---|
| Tamano de fichero | 1,48 MB | 5,45 MB |
| Palabras erróneas por reconocedor (WER) | 3,5 % | 3,4 % |
| Naturalidad automática (UTMOS, 1 a 5) | 4,29 | 4,30 |
| Velocidad en una hebra de CPU | 155× tiempo real | 148× tiempo real |
| Tiempo por frase, mediana | 33 ms | 35 ms |
| Tiempo por frase, percentil 95 | 67 ms | 69 ms |

El modelo mayor del que deriva Vokusa obtiene 4,50 de naturalidad y 3,0 % de WER en las mismas frases. Las mediciones de velocidad se realizaron en un Apple M5; en teléfonos y equipos antiguos los tiempos serán mayores. Las puntuaciones son automáticas y no se ha realizado una prueba de escucha con personas.

## Requisitos de hardware

- VRAM: 0 GB; la inferencia es en CPU (también puede ejecutarse en GPU vía ONNX Runtime, pero no es necesaria).
- Tamaño en disco: 1,48 MB (int8) o 5,45 MB (fp32), más el léxico de 1,5 MB y, en navegador, un runtime de unos 15 MB antes de compresión.
- GPU recomendadas: no aplica; cualquier CPU moderna es suficiente.
- Cabe en cualquier GPU de consumo, pero no se requiere ninguna.
- Opciones de despliegue: ONNX Runtime (Python, C++, JS/Web), ejecución en navegador mediante el espacio de Hugging Face; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 33 ms de mediana por frase y 155× tiempo real en una hebra de Apple M5 (int8); percentil 95 de 67 ms.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada. Como referencia cualitativa, el propio autor indica que el modelo mayor del que se destiló Vokusa obtiene 4,50 de UTMOS frente a 4,29 y 3,0 % de WER frente a 3,5 %, a cambio de un tamaño y unos requisitos de cómputo muy superiores. No se dispone de comparaciones con otros modelos TTS de tamaño reducido.

## Limitaciones y advertencias

- Solo inglés y una única voz (`heart`) en esta versión.
- La prosodia puede resultar más plana que la de una persona, especialmente en frases largas o con carga emocional.
- Nombres propios, palabras poco frecuentes y abreviaturas inusuales pueden pronunciarse mal; las palabras fuera del diccionario se estiman por ortografía.
- Genera audio frase a frase: no hay streaming dentro de una frase.
- UTMOS es una métrica automática; no hay validación con oyentes humanos.
- La voz es sintética y procede de destilación de otro modelo: conviene avisar a los oyentes de que es voz sintética y no usarla para engañar.
- Licencia Apache 2.0: permite uso comercial, pero deben respetarse los créditos de terceros recogidos en el fichero NOTICE.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta; el ecosistema y el soporte de la comunidad son mínimos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/webdpro/Vokusa-v1
- Demo en navegador: https://huggingface.co/spaces/webdpro/Vokusa
- Fichero de créditos de terceros: https://huggingface.co/webdpro/Vokusa-v1/blob/main/NOTICE
