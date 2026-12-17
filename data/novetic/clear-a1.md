# novetic/clear-a1

## Resumen

Novetic Clear a1 es un modelo de eliminacion de ruido blanco para grabaciones cortas de digitos hablados, desarrollado por Novetic y publicado como version de investigacion 1.0. No es un modelo de lenguaje: es una red neuronal que estima una mascara espectral sobre audio mono de 16 bits PCM a 8 kHz y genera un nuevo fichero WAV con la señal procesada. El paquete se distribuye con codigo de inferencia local propio (`model.py`) y no ofrece pipeline de Transformers ni demo alojada.

El modelo se entreno sobre el Free Spoken Digit Dataset (grabaciones numeradas 5 a 49, 2.700 ejemplos) y se evaluo con 300 grabaciones reservadas (numeros 0 a 4) de los mismos seis hablantes. En la prueba sintetica original con ruido blanco a 0 dB, la relacion señal-ruido de la forma de onda mejoro en 300 de 300 clips, con una ganancia media de 8,43 dB y mediana de 8,24 dB. Con ruido rosa a +5 dB la ganancia media cayo a 1,31 dB, lo que acota su utilidad real.

Su relevancia es limitada y experimental: el entrenamiento se detuvo en el limite de 30 iteraciones antes de converger, no hay pruebas de escucha ni evaluacion en entornos reales, y el propio autor advierte de que puede distorsionar el habla. Es un artefacto de investigacion reproducible, no un componente listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal con estimacion de mascara espectral (detalles de capas no disponibles) |
| Parametros totales | 37.377 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada: WAV mono 16-bit PCM a 8 kHz) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (dominio restringido a digitos hablados) |
| Licencia | CC BY-SA 4.0 para los pesos; Apache 2.0 para el codigo |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La model card describe una red neuronal que estima una mascara espectral para audio mono de 16 bits PCM muestreado a 8 kHz y escribe el resultado en un fichero nuevo. No se detallan el numero de capas, el tipo de bloques (convolucionales, recurrentes o atencion) ni la funcion de perdida. El entrenamiento se realizo sobre el Free Spoken Digit Dataset (version fijada en el commit `26eb9aaf76e81b692f806f9140c2d2777410d7a1`), usando las grabaciones 5 a 49 para entrenar (2.700 ejemplos) y 0 a 4 para test (300 ejemplos), con los mismos seis hablantes en ambos conjuntos.

El entrenamiento se detuvo en el tope de 30 iteraciones antes de converger, lo que sugiere un ajuste incompleto. Las ejecuciones de referencia usaron dos hilos de OpenBLAS y OpenMP en CPU. El repositorio incluye `model.py`, `requirements.txt` y `evaluate.py` para reproducir el entrenamiento y la evaluacion; el entrenador verifica los datos y rechaza sobrescribir pesos existentes. No se menciona RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Reduccion de ruido blanco en grabaciones cortas de un solo digito hablado (WAV mono, 16-bit PCM, 8 kHz).
- Estimacion de mascara espectral y reconstruccion de la forma de onda en un fichero WAV de salida.
- Inferencia local mediante codigo Python propio (`predict("digit.wav", "cleaned.wav")`), sin servicio alojado ni clave de API.
- Evaluacion reproducible incluida (`evaluate.py`) sobre el archivo fuente del dataset.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision, audio generativo ni capacidades multilingues.
- No dispone de modo thinking ni de etiquetas think.

## Casos de uso

- Preprocesado de audio para experimentos de reconocimiento de digitos: el modelo puede aplicarse antes de un clasificador de digitos para reducir ruido blanco sintetico en corpus de laboratorio, siempre comparando con la señal original.
- Reproduccion de resultados de investigacion: `evaluate.py` permite replicar las cifras de ganancia de SNR sobre las 300 grabaciones reservadas del Free Spoken Digit Dataset.
- Docencia en procesado de señal: el paquete es pequeno (37.377 parametros) y se ejecuta en CPU con dos hilos, lo que facilita demostrar estimacion de mascaras espectrales en un aula.
- Generacion de datos aumentados controlados: aplicar el modelo a grabaciones limpias con ruido blanco anadido a 0 dB permite estudiar el efecto de la ganancia de SNR en pipelines posteriores.
- Pruebas de robustez de sistemas ASR: usar la salida del modelo como entrada alternativa para medir si la mejora de SNR se traduce o no en mejora de inteligibilidad, dado que el autor no lo garantiza.
- Integracion en prototipos de limpieza de voz en entornos de laboratorio con ruido blanco conocido, manteniendo siempre el audio original como referencia y sin asumir calidad en ruido real.

## Benchmarks y rendimiento

| Prueba | Ruido | SNR | Ganancia media | Ganancia mediana | Clips mejorados |
|---|---|---|---|---|---|
| Evaluacion original | Blanco sintetico | 0 dB | 8,43 dB | 8,24 dB | 300 de 300 |
| Evaluacion adicional | Blanco sintetico | +5 dB | 6,82 dB | no disponible | no disponible |
| Evaluacion adicional | Rosa sintetico | +5 dB | 1,31 dB | no disponible | no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) porque el modelo no es de lenguaje. No hay prueba de escucha ni evaluacion de inteligibilidad.

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo tiene 37.377 parametros y las ejecuciones de referencia se hicieron en CPU con dos hilos de OpenBLAS y OpenMP.
- GPU recomendadas: no disponible; no se menciona soporte GPU.
- Cabe en cualquier GPU consumer y en CPU convencional; el cuello de botella es el audio, no el modelo.
- Opciones de despliegue: inferencia local con Python 3.12, `python -m pip install -r requirements.txt` y `from model import predict; predict("digit.wav", "cleaned.wav")`. No hay soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de reduccion de ruido ni referencias a alternativas de la misma categoria.

## Limitaciones y advertencias

- El entrenamiento se detuvo en el tope de 30 iteraciones antes de converger; el modelo no esta completamente ajustado.
- El autor advierte de que el modelo puede distorsionar el habla; hay que conservar siempre el audio original.
- No se han evaluado entornos de grabacion reales; toda la evaluacion usa ruido sintetico.
- La ganancia cae de 8,43 dB con ruido blanco a 0 dB a 1,31 dB con ruido rosa a +5 dB, lo que indica baja generalizacion a otros espectros de ruido.
- Mejorar el error de la forma de onda no garantiza inteligibilidad; no hay prueba de escucha.
- Los mismos seis hablantes aparecen en entrenamiento y test, por lo que las cifras no miden generalizacion a hablantes nuevos.
- Dominio muy restringido: digitos hablados, audio mono 16-bit PCM a 8 kHz, grabaciones cortas.
- Licencia de pesos CC BY-SA 4.0: obliga a compartir bajo la misma licencia y a mantener los creditos del dataset al redistribuir; el codigo es Apache 2.0.
- No hay pipeline de Transformers ni demo alojada; la integracion exige copiar `model.py` y `requirements.txt`.
- No se han publicado datos de sesgo, idiomas soportados ni cuantizaciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/novetic/clear-a1
- Ficheros y versiones: https://huggingface.co/novetic/clear-a1/tree/main
- Notas de version: https://huggingface.co/novetic/clear-a1/blob/main/RELEASE_NOTES.md
- Free Spoken Digit Dataset (commit fijado): https://github.com/Jakobovski/free-spoken-digit-dataset/tree/26eb9aaf76e81b692f806f9140c2d2777410d7a1
- Descarga ZIP del dataset: https://codeload.github.com/Jakobovski/free-spoken-digit-dataset/zip/26eb9aaf76e81b692f806f9140c2d2777410d7a1
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
