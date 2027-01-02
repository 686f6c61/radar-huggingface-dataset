# Saystroke/gigaam-v3-e2e-rnnt-gguf

## Resumen
GigaAM v3 E2E-RNN-T es un modelo de reconocimiento automático del habla (ASR) en ruso distribuido en formato GGUF por Saystroke, una redistribución sin cambios de la conversión de Handy Computer del original ai-sage/GigaAM-v3. Emplea una arquitectura end-to-end basada en RNN-T (Recurrent Neural Network Transducer) con unas 223 millones de parámetros, y está pensado para transcribir audio en ruso con marcas de tiempo tras la grabación.

La ficha corresponde a una cuantización Q8_0 en GGUF de 273,7 MB, ejecutable con el motor transcribe.cpp de forma local. Su relevancia está en que ofrece un modelo ASR ruso compacto, con licencia MIT y despliegue sencillo en equipos de sobremesa, integrable en aplicaciones de transcripción (por ejemplo, la app Saystroke) sin depender de servicios en la nube.

Los datos disponibles son escasos: el autor no publica detalles sobre la composición del dataset de entrenamiento, el número de tokens procesados ni si se aplicaron técnicas de ajuste como RLHF o DPO. La única métrica pública reproducida (no verificada por Saystroke) es un WER del 5,36 % en FLEURS ruso.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | End-to-end RNN-T (transducer) |
| Parametros totales | 223M (metadatos del Hub: 222.518.657) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0 (GGUF) |
| Idiomas soportados | Ruso (ru) |
| Licencia | MIT |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento
El modelo sigue una arquitectura end-to-end RNN-T, un transducer que combina un encoder acústico, un predictor y una red de combinación para decodificar la secuencia de salida sin necesidad de un modelo de lenguaje externo ni de alineamiento forzado. Con 223 millones de parámetros, es un modelo compacto orientado a transcripción offline con marcas de tiempo.

Los datos de entrenamiento (volumen de audio, horas o tokens, composición del corpus, técnicas de ajuste posteriores como RLHF o DPO) no están disponibles en la información proporcionada. Esta versión es una cuantización Q8_0 derivada de ai-sage/GigaAM-v3, convertida a GGUF por Handy Computer y redistribuida sin cambios por Saystroke para el motor transcribe.cpp.

## Capacidades
- Transcripción de voz a texto en ruso, en modo «después de grabar» (offline).
- Generación de marcas de tiempo (timestamps) en la salida.
- Reconocimiento de idioma limitado al ruso (código `ru`).
- Ejecución local con el motor transcribe.cpp sobre archivos GGUF.
- Integración directa en la aplicación Saystroke desde su catálogo de modelos.
- No se documentan capacidades de traducción, diarización de hablantes, tool calling, agentes, visión ni audio multilingüe.

## Casos de uso
- Transcripción de notas de voz en ruso: el usuario graba audio en su dispositivo y el modelo genera el texto con marcas de tiempo, ejecutándose en local sin enviar datos a la nube.
- Educación y apuntes: transcripción de clases o conferencias en ruso para luego buscar y editar el contenido textual.
- Accesibilidad: subtitulado diferido de grabaciones en ruso para personas con discapacidad auditiva, aprovechando las marcas de tiempo para sincronizar.
- Periodismo y entrevistas: pasar grabaciones de entrevistas en ruso a texto para su posterior análisis o publicación.
- Documentación legal o sanitaria: transcripción de grabaciones internas en ruso con trazabilidad temporal, manteniendo los datos en el equipo local por motivos de privacidad.
- Integración en apps de escritorio: aplicaciones como Saystroke pueden invocar el GGUF a través de transcribe.cpp para ofrecer dictado por voz sin coste de API ni conexión externa.
- Investigación en ASR ruso: uso como referencia o línea base en experimentos con modelos compactos y cuantizados.

## Benchmarks y rendimiento

| Evaluacion | Word error rate (WER) |
|---|---:|
| FLEURS · ru | 5,36 % |

La cifra procede de mediciones upstream enlazadas en el README original (conversión de Handy Computer), no reproducidas por Saystroke. No se publican resultados para otros bancos (MMLU, HumanEval, GSM8K, etc.), por lo que no hay más datos de rendimiento disponibles.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explícita; el archivo Q8_0 ocupa 273,7 MB en disco, por lo que cabe en cualquier GPU consumer y en equipos solo-CPU, con memoria adicional para el motor y los búferes de audio.
- GPU recomendadas: no hay recomendaciones publicadas por el autor. Dado su tamaño, cualquier GPU consumer moderna (por ejemplo RTX 3060 o superior) es sobrada.
- Cabe en GPU consumer: sí, en prácticamente todas las GPU consumer y también en ejecución por CPU.
- Opciones de despliegue: transcribe.cpp (motor indicado en la model card) y, como GGUF genérico, previsiblemente soporte en otros runtimes compatibles con GGUF, aunque no se documentan en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la información disponible. La única referencia directa es ai-sage/GigaAM-v3, del cual este GGUF es una cuantización Q8_0 sin cambios en los pesos más allá del propio proceso de cuantización.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Saystroke/gigaam-v3-e2e-rnnt-gguf (esta ficha) | 223M | No disponible | MIT | GGUF Q8_0 |
| ai-sage/GigaAM-v3 (original) | 223M | No disponible | No disponible en la informacion | No disponible en la informacion |
| Handy Computer GGUF (fuente de esta conversión) | 223M | No disponible | No disponible en la informacion | GGUF Q8_0 |

## Limitaciones y advertencias
- Solo reconoce ruso (`ru`); otras lenguas quedan fuera de su alcance declarado.
- El WER de FLEURS rusóno ha sido reproducido independientemente por Saystroke; conviene validarlo en el corpus propio.
- No se documentan el dataset de entrenamiento ni el proceso de ajuste, lo que impide auditar sesgos o cobertura dialectal.
- Riesgo de alucinación o de transcripciones erróneas en audio con ruido, solapamiento de voces o acentos no representados en el entrenamiento; no hay métricas públicas al respecto.
- Licencia MIT declarada en la ficha del GGUF, pero el README advierte de que el modelo original (ai-sage/GigaAM-v3) tiene su propia licencia, distinta de la de la aplicación Saystroke; conviene verificar las condiciones del modelo base antes de uso comercial.
- Modelo muy reciente (creado en 2027-01-01), sin descargas ni likes registrados; no hay evidencia de uso en producción.
- Longitud de contexto y tamaño máximo de audio no documentados.

## Enlaces
- Repositorio GGUF en Hugging Face: https://huggingface.co/Saystroke/gigaam-v3-e2e-rnnt-gguf
- Archivo descargable: https://huggingface.co/Saystroke/gigaam-v3-e2e-rnnt-gguf/resolve/main/gigaam-v3-e2e-rnnt-Q8_0.gguf?download=true
- Licencia: https://huggingface.co/Saystroke/gigaam-v3-e2e-rnnt-gguf/blob/main/LICENSE
- Créditos: https://huggingface.co/Saystroke/gigaam-v3-e2e-rnnt-gguf/blob/main/NOTICE
- Perfil del autor: https://huggingface.co/Saystroke
- Catálogo de modelos de voz de Saystroke: https://huggingface.co/Saystroke/speech-models
- Modelo base original: https://huggingface.co/ai-sage/GigaAM-v3
- Conversión GGUF de Handy Computer (mediciones upstream): https://huggingface.co/handy-computer/gigaam-v3-e2e-rnnt-gguf/blob/f719d70812344f4d0fb8c11c0887b190501a7465/README.md
