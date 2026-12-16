# XformAI-india/Moonshine-tiny-xrt

## Resumen

Moonshine-tiny-xrt es la conversion del modelo de reconocimiento automatico del habla Moonshine Tiny de Useful Sensors al formato `.xrt`, el runtime de inferencia on-device de XformAI. El paquete, publicado por XformAI-india, agrupa en un unico fichero los pesos cuantizados y el tokenizer, de modo que el modelo se puede ejecutar directamente en dispositivos moviles sin dependencias adicionales.

El modelo original esta disenado para transcripcion de voz en ingles (audio a texto) con un enfoque de baja latencia orientado a dispositivos con recursos limitados. Esta version no ha sido reentrenada: los pesos proceden directamente del checkpoint publicado por Useful Sensors y solo se han convertido y cuantizado a 16 y 8 bits por peso.

Su relevancia radica en que demuestra una via practica de despliegue de ASR en el borde (edge), con transcripciones identicas a las de `transformers` en la prueba reportada y tiempos de inferencia inferiores al segundo para 11 segundos de audio en un telefono de gama media. La licencia MIT facilita su integracion en productos comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: Moonshine Tiny, ASR) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | q16 (16 bits por peso) y q8 (8 bits por peso) |
| Idiomas soportados | ingles (audio de entrada en ingles, texto de salida) |
| Licencia | MIT |
| Formato de pesos | `.xrt` (single-file pack con tokenizer incluido) |

## Arquitectura y entrenamiento

No se dispone de detalles arquitectonicos en la informacion proporcionada. El modelo base es Moonshine Tiny de Useful Sensors (referenciado tambien como `moonshine-ai/moonshine-tiny` en los tags y `UsefulSensors/moonshine-tiny` en la model card), un modelo de reconocimiento automatico del habla para ingles. No se ha realizado ningun reentrenamiento ni ajuste fino: la conversion parte directamente del checkpoint publicado.

La innovacion tecnica de este paquete es el formato de empaquetado `.xrt` para el runtime XRT de XformAI, que integra pesos y tokenizer en un solo fichero. Se ofrecen dos variantes: `Moonshine-tiny-q16.xrt` (55 MB) y `Moonshine-tiny-q8.xrt` (38 MB). Segun la model card, en una grabacion de 11 segundos ambos paquetes producen exactamente la misma transcripcion que la libreria `transformers` (25 de 25 palabras). No se han generado anchos de cuantizacion menores.

## Capacidades

- Reconocimiento automatico del habla en ingles: entrada de audio a 16 kHz mono, salida de texto.
- Inferencia on-device mediante el runtime XRT, con ejecucion por linea de comandos (`xrt Moonshine-tiny-q8.xrt transcribe speech16k.wav --threads 4`).
- Empaquetado autocontenido: cada fichero `.xrt` incluye el modelo completo y su tokenizer.
- Ejecucion en CPU y GPU del dispositivo: en la prueba reportada la CPU es mas rapida (0,44-0,47 s frente a ~1,4 s en GPU).
- No se documentan capacidades de tool calling, agentes, vision, audio bidireccional ni modo de razonamiento.

## Casos de uso

- Transcripcion local en aplicaciones moviles: el paquete q8 de 38 MB se integra en apps Android/iOS para dictado o notas de voz sin enviar audio a la nube, con latencia inferior a 0,5 s para 11 s de audio en una MediaTek Dimensity 1200.
- Asistentes de voz offline: al ejecutarse en el dispositivo con el runtime XRT, permite comandos de voz en entornos sin conectividad o con requisitos de privacidad estrictos.
- Subtitulado y actas de reuniones en el borde: la transcripcion en ingles puede alimentar pipelines locales de resumen o indexacion sin salida de datos.
- Pruebas de integracion en CI: el fichero unico `.xrt` y la interfaz de linea de comandos facilitan tests de regresion de ASR (comparar transcripciones esperadas frente a las generadas).
- Prototipado de productos de voz en hardware embebido: el tamano reducido (38-55 MB) encaja en dispositivos con almacenamiento y memoria limitados donde no cabe un runtime de Python completo.
- Evaluacion comparativa de cuantizacion: las dos variantes q16 y q8 permiten medir el impacto de la cuantizacion en calidad y latencia sobre el mismo checkpoint base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada es la coincidencia de transcripcion con `transformers` (25 de 25 palabras en una grabacion de 11 s) y los tiempos de inferencia en una MediaTek Dimensity 1200 con cuatro hilos:

| Variante | Bits por peso | Tamano | 11 s de audio (CPU, 4 hilos) |
|---|---|---|---|
| Moonshine-tiny-q16.xrt | 16 | 55 MB | 0,47 s |
| Moonshine-tiny-q8.xrt | 8 | 38 MB | 0,44 s |

En la GPU del mismo telefono la transcripcion es la misma pero el tiempo sube a ~1,4 s, por lo que la CPU es la opcion por defecto.

## Requisitos de hardware

- VRAM/RAM estimada: no disponible de forma explicita; el fichero q8 ocupa 38 MB y el q16 55 MB, por lo que la huella de memoria es del orden de decenas de MB mas las estructuras del runtime.
- GPU recomendadas: no aplica en el sentido habitual; el modelo esta pensado para CPU movil. En la prueba reportada la GPU del telefono es mas lenta que la CPU.
- Cabe en cualquier GPU de consumo y en telefonos de gama media (probado en MediaTek Dimensity 1200).
- Opciones de despliegue: runtime XRT de XformAI mediante el comando `xrt`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 0,44-0,47 s para 11 s de audio en CPU de telefono con 4 hilos; no se proporcionan cifras de throughput agregado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Moonshine-tiny-xrt (este) | no disponible | no disponible | 25/25 palabras identicas a `transformers` en prueba de 11 s; 0,44-0,47 s en CPU movil | MIT | Hugging Face, formato `.xrt` |
| Moonshine Tiny (UsefulSensors/moonshine-tiny) | no disponible | no disponible | referencia base de la conversion | no disponible en la informacion | Hugging Face |
| Otras alternativas ASR on-device | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la informacion proporcionada para establecer una comparativa cuantitativa con modelos alternativos de la misma categoria.

## Limitaciones y advertencias

- Solo soporta audio en ingles; no se documentan otros idiomas.
- La cuantizacion a 8 bits puede degradar la calidad en condiciones de audio distintas a la prueba reportada; solo se verifico una grabacion de 11 s.
- No se han generado variantes con menos de 8 bits por peso.
- Depende del runtime XRT de XformAI; no es directamente utilizable con `transformers`, vLLM o llama.cpp sin reconvertir.
- No se documentan sesgos, tasas de alucinacion ni comportamiento con ruido, acentos o audio de baja calidad.
- La licencia MIT del paquete permite uso comercial, pero conviene verificar las condiciones del modelo base de Useful Sensors antes de distribuirlo en produccion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria del paquete.

## Enlaces

- Hugging Face: https://huggingface.co/XformAI-india/Moonshine-tiny-xrt
- Modelo base referenciado en la model card: https://huggingface.co/UsefulSensors/moonshine-tiny
- Modelo base referenciado en los tags: https://huggingface.co/moonshine-ai/moonshine-tiny
