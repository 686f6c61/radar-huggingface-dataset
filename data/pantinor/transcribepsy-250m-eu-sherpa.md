# pantinor/transcribepsy-250m-eu-sherpa

## Resumen

TranscribePsy-250M-EU en formato sherpa-onnx es una exportación no oficial del modelo de reconocimiento automático del habla (ASR) qvac/TranscribePsy-250M-EU, desarrollado originalmente por Tether AI Research bajo licencia Apache-2.0. Se trata de un modelo NeMo fastconformer con decodificador TDT (transducer) de 254 millones de parámetros, destilado a partir de parakeet-tdt-0.6b-v3 y entrenado para cubrir 25 lenguas de la Unión Europea. Esta versión concreta la publica el usuario pantinor y su valor diferencial es que integra los adaptadores de idioma CAFE del modelo original directamente en el grafo del encoder, de modo que los 24 idiomas no ingleses funcionan a través de un único paquete `nemo_transducer` de sherpa-onnx.

El paquete se distribuye en cuantización int8 dinámica con un tamaño de 270 MB para el encoder, 9 MB para el decoder y 6 MB para el joiner, lo que lo hace apto para inferencia en CPU y despliegue en dispositivos de gama media. Su relevancia actual radica en que permite transcripción multilingüe europea en local, sin GPU ni servicios en la nube, mediante el ecosistema sherpa-onnx y aplicaciones compatibles como Anti-Vocale.

No obstante, se trata de una exportación experimental y el propio autor advierte de que debe validarse sobre audio propio antes de confiar en ella. Los resultados medidos con FLEURS muestran un comportamiento desigual por idioma: competitivo en italiano y alemán, claramente inferior en francés e inglés respecto a whisper-small.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NeMo fastconformer con decodificador TDT (transducer), destilado de parakeet-tdt-0.6b-v3 |
| Parametros totales | 254M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 dinamica (encoder 270 MB, decoder 9 MB, joiner 6 MB) |
| Idiomas soportados | 25 lenguas de la UE (ingles mas 24 no inglesas mediante adaptadores CAFE) |
| Licencia | no disponible en el repo de exportacion; el modelo base es Apache-2.0 |
| Formato de pesos | ONNX (paquete sherpa-onnx `nemo_transducer` con encoder, decoder, joiner y tokens) |

## Arquitectura y entrenamiento

El modelo base es un fastconformer de NeMo con decodificador TDT, una variante de transducer que predice directamente la duración de los tokens de salida, lo que reduce el coste de decodificación frente a los transducers clásicos. Con 254M de parámetros, se obtuvo por destilación a partir de parakeet-tdt-0.6b-v3, un modelo considerablemente mayor, lo que explica su tamaño compacto manteniendo una cobertura de 25 idiomas europeos.

La innovación clave de esta exportación es la integración de los adaptadores de idioma CAFE del modelo original dentro del grafo del encoder. En lugar de gestionar adaptadores separados por idioma, el export los pliega en el encoder ONNX, de forma que un único paquete sherpa-onnx cubre las 24 lenguas no inglesas. El paquete incluye ficheros de encoder, decoder, joiner y tokens, con sumas de verificación sha256 fijadas en `entry.json` y `SHA256SUMS`. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o ajuste supervisado en la información proporcionada.

## Capacidades

- Reconocimiento automático del habla (transcripción de audio a texto) en 25 lenguas de la Unión Europea.
- Decodificación transducer TDT con predicción de duración, orientada a eficiencia en CPU.
- Cobertura multilingüe mediante adaptadores CAFE integrados en el encoder, sin necesidad de seleccionar un paquete distinto por idioma.
- Inferencia en local y en dispositivo (on-device), sin dependencia de servicios en la nube.
- Integración con el ecosistema sherpa-onnx, incluida la importación mediante URL de entrada (`entry.json`) en aplicaciones compatibles como Anti-Vocale.
- No se documentan capacidades de tool calling, agentes, visión, audio generativo ni modo de razonamiento; el modelo es exclusivamente ASR.

## Casos de uso

- Transcripción de reuniones y notas de voz en italiano o alemán: el modelo obtiene 7,1 y 10,4 de WER en FLEURS respectivamente, superando o igualando a whisper-small, por lo que es adecuado para dictado y actas en esos idiomas.
- Subtitulado local de contenido audiovisual europeo: al cubrir 25 lenguas de la UE con un único paquete, permite generar subtítulos en varios idiomas desde una sola instalación de sherpa-onnx.
- Aplicaciones de accesibilidad en escritorio: con RTF de aproximadamente 0,016 en CPU de portátiles de la serie M, la transcripción en tiempo real es viable sin GPU.
- Procesamiento por lotes de archivos de audio en servidores sin GPU: la cuantización int8 y el tamaño total de unos 285 MB permiten ejecutar la transcripción en CPU de forma económica.
- Integración en herramientas de escritorio tipo Anti-Vocale: el paquete se importa desde la URL de `entry.json` en Ajustes, Modelos, lo que facilita su distribución a usuarios finales.
- Transcripción multilingüe de atención al cliente en centros de contacto europeos, siempre que se validen previamente los idiomas con mayor tasa de error, como el francés.

## Benchmarks y rendimiento

Resultados medidos por el autor con FLEURS sobre un conjunto propio de 40 clips, comparados con whisper-small:

| Idioma | TranscribePsy-250M-EU int8 (WER) | whisper-small (WER) | Referencia parakeet TDT (WER) |
|---|---|---|---|
| Italiano | 7,1 | 8,0 | 5,4 |
| Alemán | 10,4 | 11,0 | no disponible |
| Francés | 18,8 | 15,0 | no disponible |
| Inglés | 21,0 | 7,6 | no disponible |

Rendimiento medido: RTF de aproximadamente 0,016 en CPU de portátil de la serie M. El RTF en teléfonos no se ha probado. El autor señala que la cuantización int8 del encoder penaliza el francés en unos 5 puntos frente a fp32 y puede emitir tokens desconocidos en apóstrofos.

## Requisitos de hardware

- VRAM estimada: no aplica para inferencia en CPU; el paquete int8 ocupa unos 285 MB en disco y una huella de memoria similar en RAM.
- GPU recomendadas: no se documentan; el modelo está pensado para CPU mediante sherpa-onnx.
- Cabe en cualquier equipo de consumo: el tamaño reducido permite ejecutarlo en portátiles y presumiblemente en dispositivos móviles, aunque el RTF en teléfonos no está medido.
- Opciones de despliegue: sherpa-onnx (paquete `nemo_transducer`), aplicaciones compatibles como Anti-Vocale mediante importación de `entry.json`.
- Latencia y throughput: RTF de aproximadamente 0,016 en CPU de portátil de la serie M, lo que equivale a procesar unas 60 veces más rápido que tiempo real en ese hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | WER italiano (FLEURS) | Licencia | Formato |
|---|---|---|---|---|---|
| TranscribePsy-250M-EU int8 (esta exportacion) | 254M | 25 lenguas UE | 7,1 | no disponible en el repo; base Apache-2.0 | ONNX sherpa-onnx |
| whisper-small | no disponible | multilingue amplio | 8,0 | MIT (OpenAI) | varios, incluido GGUF/ONNX |
| parakeet-tdt-0.6b-v3 | 600M | multilingue | 5,4 | no disponible | NeMo |
| qvac/TranscribePsy-250M-EU (original) | 254M | 25 lenguas UE | no disponible (fp32) | Apache-2.0 | NeMo |

El modelo se sitúa entre whisper-small y parakeet-tdt-0.6b-v3 en italiano, pierde frente a whisper-small en francés e inglés, y ofrece una ventaja clara de despliegue en CPU gracias a su tamaño y a la integración en sherpa-onnx.

## Limitaciones y advertencias

- Exportación no oficial y experimental: el autor recomienda validar sobre audio propio antes de confiar en ella en producción.
- Rendimiento muy desigual por idioma: el inglés obtiene 21,0 de WER frente a 7,6 de whisper-small, y el francés 18,8 frente a 15,0; el propio autor aconseja usar un modelo dedicado para inglés.
- La cuantización int8 del encoder degrada el francés en unos 5 puntos respecto a fp32 y puede generar tokens desconocidos en apóstrofos.
- Los adaptadores CAFE sacrifican el rendimiento en inglés por diseño, por lo que no es un modelo adecuado como ASR generalista en inglés.
- El RTF en teléfonos no está medido, por lo que el rendimiento en dispositivos móviles es incierto.
- La licencia del repositorio de exportación no está indicada; la del modelo base es Apache-2.0, pero conviene verificar las condiciones antes de uso comercial.
- No se documentan sesgos específicos ni tasas de alucinación; en ASR, los errores se manifiestan como sustituciones y tokens desconocidos en lugar de texto inventado.
- Los benchmarks proceden de un conjunto propio de 40 clips, por lo que su representatividad es limitada.

## Enlaces

- Repositorio de la exportación: https://huggingface.co/pantinor/transcribepsy-250m-eu-sherpa
- Modelo base: https://huggingface.co/qvac/TranscribePsy-250M-EU
- sherpa-onnx: no disponible en la información proporcionada
- Anti-Vocale: no disponible en la información proporcionada
