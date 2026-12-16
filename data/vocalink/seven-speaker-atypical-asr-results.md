# VocaLink/seven-speaker-atypical-asr-results

## Resumen

VocaLink/seven-speaker-atypical-asr-results no es un modelo descargable, sino un informe de investigacion publicado en Hugging Face que documenta un estudio de personalizacion de sistemas ASR (reconocimiento automatico del habla) para habla atipica en mandarin. El estudio evalua si cinco minutos de grabaciones personales bastan para adaptar un modelo compartido de reconocimiento del habla a usuarios concretos, comparando Whisper y Parakeet como motores base.

El resultado principal es que, partiendo de una inicializacion compartida entrenada con habla atipica de otros hablantes, la personalizacion con cinco minutos reduce el CER medio de Whisper del 78,15 % al 54,38 %, con mejora en los siete hablantes del estudio. El repositorio contiene unicamente resultados agregados de desarrollo: no incluye pesos, adaptadores, muestras de audio ni transcripciones.

Su relevancia radica en el enfoque metodologico: validacion cruzada con hablantes retenidos (tres folds), comparacion pareada entre inicializacion original y compartida, y transparencia sobre las limitaciones del cohorte (siete hablantes, prompts mayoritariamente vistos en entrenamiento).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica: informe de investigacion sobre motores ASR Whisper y Parakeet (arquitecturas no detalladas en la model card) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Chino mandarin (zh) |
| Licencia | No disponible |
| Formato de pesos | No se distribuyen pesos; el repositorio contiene solo documentacion e imagenes (tamano 0,0 GB) |

## Arquitectura y entrenamiento

El estudio no entrena un modelo nuevo desde cero, sino que evalua protocolos de personalizacion sobre dos motores ASR existentes: Whisper y Parakeet. Para cada motor se comparan dos rutas: partir del modelo preentrenado original o partir de una version previamente adaptada con habla atipica de otros hablantes (inicializacion compartida). Ambas rutas usan las mismas grabaciones del hablante objetivo, la misma receta de personalizacion y los mismos enunciados de evaluacion.

La metodologia emplea tres folds con hablantes retenidos: cada hablante objetivo queda excluido de la etapa de entrenamiento compartido de su fold y aporta despues cinco o quince minutos para personalizacion. Tambien se entrenaron y recargaron modelos compartidos con los siete hablantes, pero las puntuaciones publicadas provienen de los folds retenidos; la evaluacion independiente de los modelos de siete hablantes sigue pendiente. No se detallan en la model card hiperparametros, numero de tokens de entrenamiento ni tecnicas de RLHF/DPO.

## Capacidades

- El repositorio no contiene un modelo ejecutable; no ofrece capacidades de inferencia.
- Documenta resultados de reconocimiento del habla para habla atipica en mandarin con Whisper y Parakeet.
- Personalizacion con pocos datos: cinco o quince minutos de audio del hablante objetivo.
- Evaluacion con metrica CER (character error rate) y conteo de coincidencias exactas por enunciado.
- Analisis pareado de aciertos nuevos y regresiones (enunciados antes correctos que pasan a tener errores).
- Documentacion bilingue: informe en ingles (README.en.md) y resumen en chino, con figuras explicativas en ambos idiomas.
- No se documenta soporte de tool calling, agentes, vision, audio generativo ni modo de razonamiento.

## Casos de uso

- Investigacion en ASR personalizado: el informe sirve como referencia metodologica para disenar estudios de adaptacion a hablantes con habla atipica, con protocolo de folds retenidos y comparacion pareada de inicializaciones.
- Diseno de productos de accesibilidad: los datos de CER (78,15 % a 54,38 % con cinco minutos) permiten calibrar expectativas sobre personalizacion con pocos datos antes de invertir en un piloto.
- Planificacion de recogida de datos: el estudio compara presupuestos de cinco y quince minutos, util para decidir cuanto audio pedir a un usuario en un flujo de onboarding.
- Evaluacion de motores ASR: la comparacion Whisper frente a Parakeet en el mismo protocolo ayuda a elegir motor base para aplicaciones de habla atipica en mandarin.
- Definicion de metricas de calidad: el informe muestra que la mejora media de CER puede coexistir con regresiones en enunciados frecuentes (5 de 62 aciertos previos pasaron a ser incorrectos en Whisper con cinco minutos), lo que orienta el diseno de pruebas de regresion.
- Revision de riesgos antes de despliegue: los hallazgos sobre texto generado en comprobaciones de silencio y el reducido cohorte (siete hablantes) son utiles para definir pruebas de aceptacion en sistemas de transcripcion para usuarios con habla atipica.

## Benchmarks y rendimiento

Resultados pareados de desarrollo publicados en la model card (menor CER es mejor; cada hablante contribuye por igual a la media):

| Motor | Audio personal | Hablantes con menor CER | CER medio | Coincidencias exactas | Nuevos aciertos / aciertos previos ahora con error |
|---|---:|---:|---:|---:|---:|
| Whisper | 5 min | 7/7 | 78,15 % → 54,38 % | 62 → 77 de 374 | 20 / 5 |
| Parakeet | 5 min | 6/7 | 86,72 % → 69,66 % | 8 → 24 de 374 | 16 / 0 |
| Whisper | 15 min | 5/6 | 60,70 % → 55,37 % | 50 → 59 de 338 | 16 / 7 |
| Parakeet | 15 min | 6/6 | 87,46 % → 71,41 % | 5 → 23 de 338 | 19 / 1 |

Las flechas indican el paso de inicializacion original a inicializacion compartida, ambas tras personalizacion. Las filas de cinco y quince minutos cubren grupos de hablantes y conjuntos de enunciados distintos, por lo que no permiten concluir si diez minutos adicionales ayudan a un hablante individual. En la condicion de cinco minutos, 269 de 374 prompts de evaluacion aparecieron solo en el entrenamiento compartido y solo 101 no tenian coincidencia exacta de prompt en ninguna etapa de entrenamiento; solo 35 eran enunciados largos.

## Requisitos de hardware

- No aplica para este repositorio: no contiene pesos ni codigo de inferencia.
- El coste de hardware dependera del motor ASR elegido (Whisper o Parakeet) y de su variante de tamano, no disponible en la informacion proporcionada.
- No se publican requisitos de VRAM, GPU recomendadas, opciones de despliegue (vLLM, llama.cpp, Ollama, TGI) ni latencias o throughput para este estudio.

## Comparativa con modelos similares

No disponible. El repositorio es un informe de resultados y no un modelo, por lo que no hay comparativa directa con modelos de la misma categoria. La model card compara internamente dos motores (Whisper y Parakeet) bajo el mismo protocolo, con los resultados recogidos en la seccion de benchmarks.

## Limitaciones y advertencias

- No se distribuyen modelos, adaptadores, muestras de audio ni transcripciones: el repositorio es solo documentacion de resultados agregados.
- Cohortes muy reducidas: siete hablantes en la condicion de cinco minutos y seis en la de quince; los resultados de desarrollo se usaron para elegir ajustes de entrenamiento y no establecen rendimiento en poblacion general.
- Sesgo de prompts: 269 de 374 prompts de evaluacion aparecieron en el entrenamiento compartido; solo 101 no tenian coincidencia exacta en ninguna etapa. El rendimiento en conversacion espontanea es desconocido.
- Regresiones: algunos enunciados previamente correctos pasaron a ser incorrectos (5 en Whisper con cinco minutos; 7 en Whisper con quince minutos).
- Fiabilidad: Whisper genero texto en una comprobacion de silencio; antes de desplegar habria que evaluar silencio, frases desconocidas y habla natural de hablantes independientes.
- La evaluacion independiente de los modelos compartidos de siete hablantes sigue pendiente.
- Licencia no disponible: no se especifican condiciones de uso, incluido uso comercial, para el contenido del repositorio.
- Idioma limitado al mandarin; no hay datos de otros idiomas.
- Las filas de cinco y quince minutos no son comparables entre si por cubrir grupos y conjuntos de enunciados distintos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/VocaLink/seven-speaker-atypical-asr-results
- Informe en ingles (README.en.md): https://huggingface.co/VocaLink/seven-speaker-atypical-asr-results/blob/main/README.en.md
- Figura explicativa en chino: https://huggingface.co/VocaLink/seven-speaker-atypical-asr-results/resolve/main/whisper-folds-zh.png
- Figura explicativa en ingles: https://huggingface.co/VocaLink/seven-speaker-atypical-asr-results/resolve/main/whisper-folds-en.png
