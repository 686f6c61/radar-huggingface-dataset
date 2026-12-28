# Suarify/kucing-tts-omar-0.2

## Resumen

Kucing TTS: Omar es un modelo de sintesis de voz (text-to-speech) en malayo desarrollado por Suarify. Se trata de una voz masculina dentro de la serie Kucing TTS, disenada como un modelo compacto que se distribuye como un unico archivo ONNX por voz y puede ejecutarse tanto en navegador (WebGPU o WASM) como en Node.js y Python sobre un solo hilo de CPU.

El modelo emplea un decodificador compacto de tipo source-filter para voz en malayo, con un front-end G2P (grafema a fonema) basado en reglas. Con aproximadamente 7,9 millones de pesos en int8 y un archivo de 8,46 MB, su proposito es ofrecer TTS ligero y desplegable en entornos con recursos muy limitados, sin necesidad de GPU dedicada.

Su relevancia actual reside en su huella minima y su portabilidad: el repositorio completo ocupa unos 8,7 MB incluyendo G2P, configuracion y codigo de inferencia, y el modelo corre a unas 24 veces el tiempo real en un hilo de CPU con ONNX Runtime y unas 4,4 veces en navegador sobre WASM. La version 0.2 mantiene los pesos de la 0.1 pero introduce un grafo seguro para WebGPU (sin operaciones float64 y con limites de slice int64 acotados).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decodificador compacto source-filter para voz en malayo con front-end G2P basado en reglas |
| Parametros totales | Aproximadamente 7,9 M (7.795.388 pesos int8) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Int8 (pesos), fp16 (constantes) |
| Idiomas soportados | Malayo (ms) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (archivo unico `onnx/model_quantized.onnx`, 8.456.811 bytes) |

## Arquitectura y entrenamiento

El modelo utiliza un decodificador compacto de tipo source-filter orientado a sintesis de voz en malayo. El texto de entrada se procesa mediante un G2P basado en reglas propio del proyecto, que convierte el texto malayo en representaciones foneticas antes de la sintesis. Los pesos se cuantizan a int8, mientras que las constantes se almacenan en fp16 y las bases DFT se generan en tiempo de ejecucion.

No se dispone de informacion sobre el volumen de datos de entrenamiento, la composicion del dataset ni sobre el uso de tecnicas de ajuste como RLHF o DPO. La version 0.2 no modifica los pesos respecto a la 0.1: el cambio se centra en un grafo compatible con WebGPU, eliminando operaciones float64 y acotando los limites de slice en int64.

## Capacidades

- Sintesis de voz en malayo a partir de texto, con salida en float32 a 24 kHz.
- Voz masculina especifica ("Omar") dentro de la serie Kucing TTS.
- Ejecucion en navegador mediante WebGPU o WASM.
- Ejecucion en Node.js y Python sobre un solo hilo de CPU con ONNX Runtime.
- Integracion mediante API Python (`kucing`) y paquete JavaScript (`@suarify/kucing-tts`).
- Gestion de texto largo mediante troceado (chunking).
- No dispone de soporte documentado de tool calling, agentes, vision ni audio de entrada.

## Casos de uso

- Locucion ligera en aplicaciones web: el modelo puede ejecutarse directamente en el navegador con WebGPU o WASM, sin backend de inferencia, adecuado para sitios que necesitan leer texto en malayo sin enviar datos a un servidor.
- Asistentes de voz en dispositivos con recursos limitados: al correr sobre un hilo de CPU a aproximadamente 24 veces el tiempo real, es viable en Raspberry Pi o moviles para leer respuestas de texto en malayo.
- Generacion de avisos y mensajes automatizados en malayo: su huella de 8,7 MB permite empaquetarlo dentro de aplicaciones de mensajeria o sistemas de notificacion que convierten texto en audio localmente.
- Contenido de accesibilidad: lectura de articulos o notificaciones en malayo para personas con discapacidad visual, ejecutandose en el cliente sin dependencias de nube.
- Prototipado de interfaces conversacionales en malayo: la API de Python y JS facilita la iteracion rapida en entornos de desarrollo sin infraestructura de GPU.
- Generacion de pistas de audio sintetizadas para pruebas: al ser un modelo pequeno y portable, sirve para poblar entornos de test con audio malayo generado de forma determinista y local.

## Benchmarks y rendimiento

| Metrica | Valor | Notas |
|---|---|---|
| CER medio | 16,78 % | Medido con ASR large-v3 sobre 40 frases malayas reservadas, solo voz Omar |
| CER mediana | 12,60 % | Misma evaluacion |
| Velocidad en CPU | Aproximadamente 24x tiempo real | Un hilo de CPU con ONNX Runtime; medido en la voz Elena, no por voz separada |
| Velocidad en navegador | Aproximadamente 4,4x tiempo real | WASM; medido en la voz Elena |
| UTMOS | No medido | No disponible |
| Prueba de escucha humana | No realizada | No disponible |

El CER (no WER) se obtiene mediante transcripcion ASR, que el autor advierte que es un proxy imperfecto de la calidad percibida y tiende a transcribir con menor fiabilidad tonos masculinos bajos. No hay resultados comparativos con otros modelos TTS publicados en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica en sentido estricto; el modelo es de 8,46 MB en int8 y esta pensado para CPU y navegador.
- GPU recomendadas: ninguna requerida; WebGPU opcional en navegador.
- Cabe en GPU consumer y tambien en CPU; disenado explicitamente para ejecutarse sobre un solo hilo de CPU.
- Opciones de despliegue: ONNX Runtime (Python y Node.js), navegador via WebGPU o WASM, y paquete `@suarify/kucing-tts`.
- Latencia y throughput estimados: aproximadamente 24 veces el tiempo real en un hilo de CPU con ONNX Runtime; aproximadamente 4,4 veces en navegador sobre WASM (mediciones en la voz Elena, no por voz separada).
- No se documentan requisitos de memoria RAM especificos.

## Comparativa con modelos similares

No se han identificado en la informacion disponible modelos comparables con datos verificables de parametros, contexto, rendimiento y licencia para esta misma categoria (TTS malayo compacto en ONNX). No disponible.

## Limitaciones y advertencias

- Calidad no de nivel estudio: el propio autor indica que no es studio quality.
- Errores foneticos: nombres, siglas y prestamos del ingles pueden pronunciarse mal debido al G2P basado en reglas.
- No hay puntuacion publicada de code-switching (cambio de idioma); la entrada esta orientada al malayo.
- El troceado de texto largo puede alterar el ritmo de la locucion.
- El CER medido depende de transcripcion ASR, no de escucha humana; no se han realizado pruebas perceptuales (UTMOS ni panel humano).
- Advertencia de etiquetado: al ser voz sintetica, el autor pide indicar que la locucion es generada.
- Licencia Apache 2.0, sin garantias: el modelo y sus salidas se ofrecen AS IS, y Suarify no ofrece cobertura de garantia ni responsabilidad por su uso.
- Sesgos conocidos: no documentados en la informacion disponible.
- Riesgo de alucinacion en el sentido de errores de pronunciacion o prosodia impredecibles en texto fuera del dominio del G2P; no aplica al sentido de generacion de contenido factual.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Suarify/kucing-tts-omar-0.2
- Demo en navegador: https://huggingface.co/spaces/Suarify/kucing-tts-web
