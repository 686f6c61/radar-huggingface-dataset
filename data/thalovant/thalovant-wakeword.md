# thalovant/thalovant-wakeword

## Resumen

Thalovant Wakeword es un modelo de deteccion de palabra de activacion (wake word) especializado en la palabra "Thalovant", desarrollado por Thalovant para su satelite de voz y para OpenVoiceOS. Se distribuye en formato ONNX y esta construido sobre el modelo base TigreGotico/wakehubert-tiny, un modelo compacto basado en HuBERT para clasificacion de audio. El modelo resuelve el problema de detectar una palabra clave concreta en entornos reales ruidosos, con hablantes lejanos o que susurran, manteniendo una tasa de falsos positivos muy baja.

La version v7 combina cinco cabezas GRU con estado promediadas en un unico grafo (thalovant.onnx, 2,2 MB) junto con un featurizer de streaming cuantizado en int8 con ganancia de entrada incorporada (wakehubert_int8_stream_gain.onnx, 1,4 MB). El modelo soporta nueve idiomas (frances, ingles, espanol, portugues, italiano, aleman, neerlandes, polaco y rumano), con pronunciaciones adaptadas a cada idioma. Es relevante ahora porque mejora sustancialmente la deteccion en condiciones dificiles respecto a versiones anteriores: 91,0 % de palabras detectadas de media en 18 condiciones frente al 81,4 % de v5, con una tasa de falsos positivos de 0,10 por hora.

La licencia es propietaria (Thalovant Wake Word Licence 1.0): permite uso personal no comercial, pero prohibe el uso comercial y la redistribucion sin permiso escrito de Thalovant.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cinco cabezas GRU con estado promediadas sobre features de wakehubert-tiny; featurizer HuBERT int8 con ganancia de entrada |
| Parametros totales | No disponible (el repo ocupa 0,0 GB; thalovant.onnx pesa 2,2 MB y el featurizer 1,4 MB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (clasificacion de audio por bloques de 80 ms con estado recurrente) |
| Tipos de cuantizacion | int8 (featurizer wakehubert_int8_stream_gain.onnx); el resto en ONNX |
| Idiomas soportados | Frances, ingles, espanol, portugues, italiano, aleman, neerlandes, polaco, rumano |
| Licencia | thalovant-wake-word-1.0 (propietaria, uso personal no comercial) |
| Formato de pesos | ONNX (y tflite segun tags) |

## Arquitectura y entrenamiento

El modelo se compone de dos piezas. La primera, `thalovant.onnx`, contiene cinco cabezas GRU con estado promediadas en un solo grafo: cada cabeza lee cada bloque de features de 80 ms una sola vez y mantiene su propia memoria del flujo de audio, y la puntuacion final es la media de sus cinco logits calibrados. La segunda, `wakehubert_int8_stream_gain.onnx`, es una compilacion de Thalovant del grafo de streaming de TigreGotico/wakehubert-tiny (int8, Apache-2.0 en su origen) con una ganancia de entrada antepuesta que solo amplifica audio: una voz baja se acerca al nivel para el que se calibro el featurizer, y el audio ya suficientemente alto pasa sin cambios bit a bit.

El entrenamiento de v7 se centro en la deteccion en condiciones dificiles: palabras susurradas y palabras dichas en habitaciones silenciosas, detras de la ganancia. Respecto a v5, la recuperacion paso de seguir el volumen del audio a seguir el ruido. Los datos concretos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF/DPO) no estan disponibles en la informacion proporcionada. El umbral por defecto es 0,5, que equivale a 0,10 falsos despertares por hora sobre las 271 horas de audio negativo de validacion.

## Capacidades

- Deteccion de la palabra de activacion "Thalovant" en audio en streaming, con procesamiento por bloques de 80 ms y estado recurrente.
- Deteccion robusta en condiciones dificiles: hablante lejano (89 %), ruido a 0 dB SNR (81 %), voz baja a -48 dBFS (98 %) y susurros sinteticos a -50 dBFS (99,6 %).
- Soporte multilingue con pronunciaciones adaptadas por idioma: frances "ta-lo-VAN"; espanol, italiano, aleman, neerlandes, polaco y portugues "ta-lo-VANT"; ingles "THAL-o-vant" o "TAL-uh-vunt".
- Baja latencia: mediana de 14 ms desde el final de la palabra hasta la deteccion.
- Baja tasa de falsos positivos: 0,10 por hora sobre 271 h de habla, peliculas y musica.
- Integracion con el satelite thalovant-voice (0.12.53 o posterior) y con OpenVoiceOS mediante el plugin ovos-ww-plugin-wakeforge.
- No dispone de generacion de texto, razonamiento, codigo, vision ni tool calling: es exclusivamente un clasificador de audio.

## Casos de uso

- Asistente de voz en el hogar: el modelo detecta la palabra "Thalovant" en streaming con 14 ms de latencia mediana, lo que permite activar el asistente de forma casi instantanea incluso con ruido de fondo o television encendida.
- Satelite de voz Thalovant: integracion directa en thalovant-voice 0.12.53 o posterior, donde v7 es la palabra integrada por defecto y el satelite descarga automaticamente el featurizer con ganancia.
- OpenVoiceOS: uso como hotword en mycroft.conf mediante el plugin ovos-ww-plugin-wakeforge, sustituyendo a "hey_mycroft" en instalaciones de codigo abierto.
- Aplicaciones moviles Android e iPhone: las apps de Thalovant (Android 1.0.10, iPhone 1.0.9) incluyen ambos archivos para activacion por voz en el telefono.
- Deteccion en entornos ruidosos: el modelo mantiene un 81 % de deteccion a 0 dB SNR, adecuado para cocinas, salones con television o espacios con musica de fondo.
- Hablantes lejanos o voces bajas: con un 89 % de deteccion al otro lado de una habitacion real y un 98 % para un hablante a -48 dBFS, es util en dispositivos colocados a distancia del usuario.
- Dispositivos embebidos: al ocupar 2,2 MB + 1,4 MB en ONNX int8, puede desplegarse en hardware con recursos limitados sin GPU dedicada.

## Benchmarks y rendimiento

| Metrica | v5 | v7 |
|---|---|---|
| Palabras detectadas, media de 18 condiciones | 81,4 % | 91,0 % |
| Hablante bajo (-48 dBFS) | 63 % | 98 % |
| Lado lejano de una habitacion real | 71 % | 89 % |
| Ruido a 0 dB SNR | 70 % | 81 % |
| Palabra sola a -50 dBFS / -62 dBFS | 71,6 % / 26,8 % | 99,2 % / 97,7 % |
| Susurros sinteticos a -50 dBFS | 31,0 % | 99,6 % |
| Falsos despertares por hora (271 h) | 0,12 | 0,10 |
| Latencia mediana fin de palabra a deteccion | 46 ms | 14 ms |

Umbral por defecto 0,5: 0,10 falsos despertares por hora sobre 271 h de audio negativo, y 0,14/h sobre las 73 h mas cercanas a un hogar con television (habla y peliculas de YouTube en frances e ingles).

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo es de 2,2 MB + 1,4 MB en ONNX int8 y funciona en CPU.
- GPU recomendadas: no requiere GPU; puede ejecutarse en CPU en dispositivos embebidos.
- Cabe en cualquier hardware consumer, incluidos telefonos moviles (Android e iPhone) y dispositivos de bajo consumo.
- Opciones de despliegue: runtime ONNX, thalovant-voice (satelite), plugin ovos-ww-plugin-wakeforge para OpenVoiceOS, y apps moviles de Thalovant.
- Latencia y throughput: 14 ms de mediana desde el final de la palabra hasta la deteccion; procesamiento por bloques de 80 ms.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| thalovant/thalovant-wakeword v7 | 2,2 MB + 1,4 MB (ONNX int8) | Streaming por bloques de 80 ms | 91,0 % deteccion media; 0,10 FA/h | Propietaria (no comercial) | Hugging Face, apps moviles, satelite |
| thalovant/thalovant-wakeword v5 | No disponible | Streaming | 81,4 % deteccion media; 0,12 FA/h | Propietaria | Tag v5 en el mismo repo |
| TigreGotico/wakehubert-tiny | No disponible | Streaming | No disponible | Apache-2.0 | Hugging Face (modelo base) |

No se dispone de datos de benchmarks de wakehubert-tiny ni de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia propietaria: prohibido el uso comercial y la redistribucion (re-subida, espejo, alojamiento o inclusion en otro software o dispositivo) sin permiso escrito de Thalovant.
- El modelo solo detecta la palabra "Thalovant"; no es un modelo de proposito general ni de generacion de texto.
- El plugin ovos-ww-plugin-wakeforge publicado solo carga cabezas de ventana: para OpenVoiceOS hay que apuntar a v3 (tag v3) hasta que se publique la ruta de GRU con estado.
- Los satelites thalovant-voice 0.10.0 a 0.12.5 no pueden cargar cabezas con estado: deben usar v3.
- Sin el featurizer con ganancia, el modelo pierde palabras bajas (89,9 % en las 18 condiciones frente al 91,0 %, y 83 % para hablante bajo frente al 98 %).
- Riesgo de falsos despertares: 0,10 por hora de media y 0,14/h en audio cercano a television; ajustar el umbral segun el entorno.
- La licencia del featurizer base es Apache-2.0 en su origen, pero la compilacion de Thalovant se distribuye bajo la licencia propietaria del repositorio.
- No se han publicado datos de sesgos ni de comportamiento en idiomas distintos de los nueve soportados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thalovant/thalovant-wakeword
- Licencia: https://huggingface.co/thalovant/thalovant-wakeword/blob/main/LICENSE.md
- Aviso del featurizer: https://huggingface.co/thalovant/thalovant-wakeword/blob/main/FEATURIZER_NOTICE.md
- Modelo base: https://huggingface.co/TigreGotico/wakehubert-tiny
- Plugin OpenVoiceOS: https://pypi.org/project/ovos-ww-plugin-wakeforge/
- Sitio de Thalovant (licencias comerciales): https://thalovant.com
- Archivo thalovant.onnx (tag v7): https://huggingface.co/thalovant/thalovant-wakeword/resolve/v7/thalovant.onnx
- Version v3 para OpenVoiceOS: https://huggingface.co/thalovant/thalovant-wakeword/resolve/v3/thalovant.onnx
