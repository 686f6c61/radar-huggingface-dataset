# zhagaramlabs/kuyil-20m

## Resumen

Kuyil 20M (குயில், "cuco" en tamil) es un modelo de síntesis de voz (text-to-speech) en tamil desarrollado por Zhagaram Labs, un laboratorio sin ánimo de lucro centrado en IA para tamil. Con 21.834.845 parámetros en safetensors (22.651.402 contando el vocoder), resuelve el problema de la síntesis de voz en tamil de forma extremadamente ligera: sintetiza a un factor de tiempo real de 0,056 (18-22 veces más rápido que el tiempo real) en un solo hilo de CPU, vocoder incluido.

La arquitectura sigue la receta de PiVo-1.4M readaptada para tamil: un codificador de texto con predictor de duración y un decodificador causal que predice 20 características FARGAN cada 10 ms, más el vocoder FARGAN de PiVo. Se entrenó sobre el corpus IndicTTS Tamil del IIT Madras (8.876 enunciados, 23,0 h, dos voces: femenina y masculina).

Es relevante ahora porque ofrece una calidad de inteligibilidad que iguala o supera a las grabaciones originales (2,6 % de error de carácter frente a 2,7 % de las grabaciones, medido con IndicConformer-600M) con un coste computacional mínimo, lo que lo hace viable en teléfonos, lectores de pantalla y agentes de voz. El modelo forma parte de una familia de tres tamaños (1,4M, 5M y 20M).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder de texto + predictor de duración + decoder causal (predice 20 features FARGAN cada 10 ms) + vocoder FARGAN |
| Parametros totales | 21.834.845 (safetensors); 22.651.402 con vocoder |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible; `max_token_frames`: 200, ventana de 64 |
| Tipos de cuantizacion | no disponible (se distribuye en safetensors y ONNX) |
| Idiomas soportados | tamil (ta), ingles (en, palabras en alfabeto latino) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors, ONNX |

Configuración interna: vocab 128, 2 voces, width 384, ff_width 1024, 8 cabezas, 4 cabezas KV, 10 capas de texto, 6 capas de decoder, kernel 5, duration_width 256, feature_dim 20, dropout 0,1. Salida de audio a 16 kHz.

## Arquitectura y entrenamiento

El modelo reutiliza la receta de PiVo-1.4M reconstruida para tamil. Un codificador de texto y un predictor de duración generan representaciones a nivel de fonema; un decodificador causal predice 20 características acústicas FARGAN cada 10 ms, que el vocoder FARGAN de PiVo (incluido en el directorio `pivo/`) convierte en audio. El frontend de texto (`frontend.py`) mapea las letras tamil a 74 fonemas, aplica alofonía de oclusivas del tamil hablado y consonantes geminadas; el inglés en alfabeto latino pasa por CMUdict mapeado a fonemas tamil, y los números y cantidades en ₹ se leen como se pronuncian.

Los datos provienen de IndicTTS Tamil del IIT Madras, vía el espejo SPRINGLab/IndicTTS_Tamil: 9.437 frases de una hablante femenina y un hablante masculino. Tras recorte de bordes y división deduplicada por texto normalizado (0 % de solapamiento entre train, val y test), se empaquetaron 8.876 enunciados (23,0 h): 8.559 de entrenamiento, 149 de validación y 168 de test. Los tiempos de fonema se obtuvieron con Montreal Forced Aligner 3.4.3, entrenado sobre el conjunto de fonemas tamil propio solo con el split de entrenamiento. El entrenamiento usó pérdida smooth-L1 sobre características normalizadas más 0,1 × error cuadrático sobre log-duraciones, batch 8, learning rate 3e-4, 90 épocas en una H100 (3 semillas en paralelo por tamaño). Los pesos publicados corresponden a la época 10, la de menor pérdida de validación (0,2011). No se aplicó el refinamiento adversarial de PiVo.

## Capacidades

- Síntesis de voz en tamil a partir de texto en escritura tamil.
- Pronunciación de palabras inglesas en alfabeto latino mediante CMUdict mapeado a fonemas tamil.
- Lectura de números y cantidades en rupias (₹) tal como se pronuncian.
- Dos voces: femenina y masculina, ambas grabadas por hablantes reales del corpus IndicTTS.
- Salida de audio a 16 kHz como array de NumPy en la API de Python.
- Síntesis muy rápida: factor de tiempo real de 0,056 (18-22× tiempo real) en un hilo de CPU Apple Silicon, vocoder incluido.
- No soporta tool calling, agentes, razonamiento multi-paso ni visión; es exclusivamente TTS.

## Casos de uso

- Lectores de pantalla en tamil: el modelo sintetiza texto a velocidad 18-22× tiempo real en un solo hilo de CPU, por lo que puede integrarse en aplicaciones de accesibilidad sin GPU ni servidor dedicado.
- Agentes de voz en teléfonos: con 22,6M de parámetros y formato ONNX, cabe en dispositivos móviles y permite respuestas habladas en tamil con latencia mínima.
- Audiolibros y contenido literario en tamil: entrenado sobre lectura literaria de estudio, es adecuado para narrar textos formales con prosodia de lectura.
- Anuncios y avisos automatizados: la lectura correcta de números y cantidades en ₹ lo hace apto para mensajes de precios, saldos o avisos financieros.
- Localización de interfaces: convertir cadenas de UI y notificaciones al tamil hablado, mezclando términos ingleses en alfabeto latino que el frontend resuelve.
- Prototipado de investigación en TTS de bajos recursos: al ser un modelo diminuto con código abierto y receta documentada, sirve como base para experimentar con otros idiomas o voces.
- Sistemas de información públicos: kioscos o líneas telefónicas que necesiten locución tamil pregrabada de forma dinámica.

## Benchmarks y rendimiento

Evaluación sobre 168 frases estrictamente no vistas de IndicTTS (0 % de solapamiento de texto normalizado con entrenamiento; MFA entrenado solo con el split de entrenamiento), transcritas con IndicConformer-600M y comparadas con las grabaciones originales.

| Audio | Error de carácter | Error de palabra |
|---|---|---|
| Grabaciones originales | 2,7 % | 17,2 % |
| Kuyil 20M (v1.1, run `20m-s42`) | 2,6 % | 16,0 % |

Los tres tamaños de la familia igualan o superan a las grabaciones originales en inteligibilidad medida por reconocimiento automático. La naturalidad percibida por hablantes nativos aún no se ha evaluado. Factor de tiempo real: 0,056 en un hilo de CPU Apple Silicon.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; con 22,6M de parámetros el modelo ocupa del orden de decenas de MB en FP32, por lo que la inferencia en CPU es el modo previsto.
- GPU recomendadas: no se especifican; el modelo está diseñado para CPU. Cualquier GPU consumer (RTX 3060 o superior) puede ejecutarlo con holgura.
- Cabe en cualquier GPU consumer e incluso en CPU de móvil; se distribuye también en ONNX.
- Opciones de despliegue: el repositorio oficial `github.com/zhagaramlabs/kuyil` (script `synth.py` y API Python `synth.load`), con soporte ONNX. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo TTS de este tipo).
- Latencia y throughput: factor de tiempo real 0,056 (18-22× tiempo real) en un hilo de CPU Apple Silicon, vocoder incluido. El autor menciona en la versión tamil unos 15× tiempo real.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Idiomas | Licencia | Calidad reportada |
|---|---|---|---|---|---|
| Kuyil 20M | 22,6M (con vocoder) | texto, max_token_frames 200 | ta, en (palabras) | CC BY 4.0 | CER 2,6 % en held-out IndicTTS |
| Kuyil 5M | no disponible | no disponible | ta, en | CC BY 4.0 | iguala o supera grabaciones (según autor) |
| Kuyil 1.4M | no disponible | no disponible | ta, en | CC BY 4.0 | iguala o supera grabaciones (según autor) |
| PiVo-1.4M | 1,4M | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de otros sistemas TTS tamil comparables en la información proporcionada.

## Limitaciones y advertencias

- Solo dos voces, ambas de lectura de estudio de tamil literario; el habla conversacional sonará leída.
- Tanglish: el frontend de texto lo maneja, pero el modelo nunca ha oído habla tanglish, por lo que la pronunciación puede ser imprecisa.
- La naturalidad no ha sido valorada por hablantes nativos; la métrica disponible es inteligibilidad automática, no calidad percibida.
- Las frases de evaluación son literarias y con compuestos largos, lo que eleva el error de palabra incluso en las grabaciones originales; el error de carácter es la medida más estable.
- Las voces pertenecen a dos personas reales grabadas para la base de datos TTS del IIT Madras; no deben usarse para suplantar a nadie y debe indicarse que el habla es sintética cuando proceda.
- Licencia CC BY 4.0: requiere atribución a Zhagaram Labs y a IndicTTS del IIT Madras, y conservar los avisos del archivo `NOTICE`.
- No se aplicó el refinamiento adversarial de PiVo, lo que puede afectar a la naturalidad frente a la receta original completa.
- Riesgo de alucinación no aplica en el sentido de texto generado, pero sí puede producir prosodia incorrecta en texto fuera del dominio de entrenamiento (literario).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zhagaramlabs/kuyil-20m
- Repositorio de código: https://github.com/zhagaramlabs/kuyil
- Web de Zhagaram Labs: https://zhagaramlabs.com
- Modelo hermano kuyil-1.4m: https://huggingface.co/zhagaramlabs/kuyil-1.4m
- Modelo hermano kuyil-5m: https://huggingface.co/zhagaramlabs/kuyil-5m
- Receta base PiVo-1.4M: https://huggingface.co/empero-ai/PiVo-1.4M
- Dataset IndicTTS Tamil (espejo): https://huggingface.co/datasets/SPRINGLab/IndicTTS_Tamil
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
