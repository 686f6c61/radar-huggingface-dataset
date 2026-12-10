# Richopera/phrolova-en-rvc-v2

## Resumen

Phrolova (弗洛洛) English Voice — RVC v2 es un modelo de conversion de voz (voice-to-voice) entrenado con Applio sobre los pesos preentrenados oficiales de RVC v2. Convierte una grabacion vocal existente, canto o habla, en el timbre de la voz inglesa de Phrolova, personaje de *Wuthering Waves* interpretado por Rae Lim. No es un modelo de texto a voz: no genera audio desde texto, sino que transforma la identidad vocal de una pista ya existente.

El modelo emplea la arquitectura RVC v2 a 40 kHz con vocoder HiFi-GAN, extraccion de tono mediante RMVPE y caracteristicas de contenido con ContentVec. Se entreno durante 200 epocas (34.600 pasos, batch de 8) sobre unas 47,8 minutos de audio ingles recopilado por jugadores, segmentado en aproximadamente 1.382 fragmentos, con un coste de unas 2,3 horas en una NVIDIA RTX 4090D.

Es relevante para quienes trabajan en doblaje, covers musicales o preservacion de personajes de videojuegos, y sirve como ejemplo de flujo de trabajo completo de Applio con checkpoints intermedios y un indice de recuperacion de caracteristicas de gran tamano (446 MB, 141.327 frames). Su licencia propia, no estandar, restringe el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RVC v2 · 40 kHz · HiFi-GAN (voz a voz) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de audio, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles (entrenado sobre habla en ingles) |
| Licencia | Richopera Voice Model License v2.0 (uso personal no comercial) |
| Formato de pesos | `.pth` (20 checkpoints de 55 MB) + `.index` (446 MB) |
| Tamano del repositorio | 1,5 GB |
| Frecuencia de muestreo | 40.000 Hz |
| Extractor de tono | RMVPE |
| Caracteristicas de contenido | ContentVec |
| Software de entrenamiento | Applio |
| Modelo base | IAHispano/Applio (finetune) |

## Arquitectura y entrenamiento

RVC v2 es una arquitectura de conversion de voz que separa el contenido linguistico del timbre del hablante. ContentVec extrae caracteristicas de contenido independientes del hablante, RMVPE estima el contorno de tono (F0) y un decoder con vocoder HiFi-GAN sintetiza la onda a 40 kHz aplicando el timbre objetivo. El modelo se apoya en los pesos preentrenados oficiales de RVC v2 y se ajusto fino con Applio.

El entrenamiento uso 733 archivos fuente de audio ingles de alta calidad (unos 47,8 minutos) que, tras el troceado automatico, dieron lugar a unas 1.382 segmentos. Se filtraron las grabaciones con reverberacion excesiva. La ejecucion fue de 200 epocas y 34.600 pasos con batch de 8, finalizando con un `loss_gen` de 26,621. Se publican 20 checkpoints (uno cada 10 epocas) mas un indice de recuperacion de caracteristicas de 141.327 frames compartido por todos ellos. No se menciona RLHF, DPO ni tecnicas de decodificacion especulativa, ya que no aplican a este tipo de modelo.

## Capacidades

- Conversion de voz a voz (audio-to-audio): transforma el timbre de una grabacion vocal manteniendo el contenido y la interpretacion original.
- Conversion de canto: aplica el timbre objetivo sobre pistas vocales aisladas de canciones.
- Conversion de habla: cambia la identidad vocal de locuciones habladas en ingles.
- Extraccion de tono robusta con RMVPE, adecuada para material musical con vibrato y notas sostenidas (con limitaciones).
- Control de tono por semitonos y de la relacion de busqueda de caracteristicas (Search Feature Ratio) en tiempo de inferencia.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo puramente de audio.
- No soporta texto a voz ni vision; para TTS del mismo personaje el autor remite a su modelo GPT-SoVITS.

## Casos de uso

- Covers musicales: extraer la pista vocal aislada con UVR o MSST y convertirla para obtener la misma interpretacion con la voz de Phrolova en ingles; el modelo esta pensado exactamente para este flujo.
- Doblaje de contenido de fans: sustituir la voz de un clip por la del personaje manteniendo la actuacion original, util para proyectos de doblaje no comercial.
- Modding de videojuegos: generar lineas de voz alternativas para mods de *Wuthering Waves* a partir de grabaciones de actores o del propio usuario.
- Creacion de contenido para redes: producir versiones con voz de personaje de fragmentos hablados o cantados, respetando la licencia no comercial.
- Prototipado de personajes: evaluar como suena una interpretacion concreta con un timbre determinado antes de contratar una grabacion definitiva.
- Investigacion en conversion de voz: usar los 20 checkpoints intermedios para estudiar la evolucion del entrenamiento y el efecto del indice de caracteristicas en la calidad final.
- Preservacion de archivo: conservar el timbre de una interpretacion vocal concreta aplicandolo a nuevas grabaciones del mismo contenido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta metricas de entrenamiento (200 epocas, 34.600 pasos, `loss_gen` final de 26,621) y estadisticas de tono del corpus (mediana de 194 Hz, con el 80% central entre 165 y 305 Hz). No hay ejemplos de audio publicados ni evaluaciones subjetivas verificadas por escucha.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; los modelos RVC v2 de este tamano suelen funcionar con pocos GB, pero el autor no publica cifras.
- GPU de entrenamiento empleada: NVIDIA RTX 4090D (24 GB), con unas 2,3 horas para 200 epocas (unos 42 segundos por epoca al final).
- Cabe en GPU de consumo: el entrenamiento se hizo en una RTX 4090D; la inferencia es previsiblemente viable en GPUs consumer, aunque no se confirma en la informacion.
- Despliegue: Applio (WebUI de inferencia). Se deben copiar los `.pth` y el `.index` a `logs/PhrolovaEN/` y refrescar modelos en la interfaz.
- Configuracion recomendada: RMVPE como extractor de tono, Search Feature Ratio inicial de 0,75 (rango 0,50–0,75), Formant Shifting desactivado y Split Audio activado para grabaciones largas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Frecuencia | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Richopera/phrolova-en-rvc-v2 | RVC v2, voz a voz | 40 kHz | Ingles | Richopera Voice Model License v2.0 (no comercial) | Hugging Face |
| Richopera/phrolova-rvc-v2 | RVC v2, voz a voz | no disponible | Chino | licencia del autor (no detallada aqui) | Hugging Face |
| Richopera/phrolova-en-gpt-sovits-v2proplus | GPT-SoVITS, texto a voz | no disponible | Ingles | licencia del autor (no detallada aqui) | Hugging Face |
| IAHispano/Applio (base) | Framework RVC | no disponible | multiidioma | no disponible | Hugging Face / GitHub |

La comparativa se limita a los modelos del mismo autor y al framework base, ya que no se dispone de datos de benchmarks ni de especificaciones de alternativas de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- Rango de tono restringido: el corpus de entrenamiento tiene una distribucion de tono baja y estrecha (mediana 194 Hz); las canciones con gran ambito melodico o desplazamientos descendentes grandes pueden sonar apagados.
- El dataset contiene habla, no canto: la calidad en notas sostenidas y agudos depende de los pesos base de RVC v2, no del ajuste fino.
- Sensibilidad a la calidad de entrada: la musica de fondo o la reverberacion introducen ruido y distorsionan el timbre objetivo; es imprescindible usar una pista vocal aislada y seca.
- Ornamentacion: las runs densas y el vibrato son dificiles para RVC; se recomienda empezar con baladas lentas.
- Pronunciacion: se espera que el ingles sea mas estable que el chino, pero el autor no lo ha verificado por escucha en este modelo.
- Sin ejemplos de audio publicados ni ajustes de tono por cancion verificados auditivamente; el valor de +4 semitonos para *City of Stars* es una estimacion estadistica, no un ajuste validado.
- Licencia restrictiva: solo permite uso personal no comercial y publicacion no comercial con atribucion; la redistribucion de pesos originales o derivados esta limitada. Revisar LICENSE_en.md antes de cualquier uso en produccion.
- Riesgo de uso indebido de la identidad vocal de la actriz Rae Lim y del personaje; implica consideraciones de derechos de imagen y de propiedad intelectual de Kuro Games.
- No es un modelo de texto: no puede usarse para generacion de texto, codigo, razonamiento ni agentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Richopera/phrolova-en-rvc-v2
- Modelo de voz china del mismo personaje: https://huggingface.co/Richopera/phrolova-rvc-v2
- Modelo TTS ingles GPT-SoVITS: https://huggingface.co/Richopera/phrolova-en-gpt-sovits-v2proplus
- Dataset de voz: https://huggingface.co/datasets/Richopera/Phrolova-en-voice
- Modelo base Applio: https://huggingface.co/IAHispano/Applio
- Repositorio Applio: https://github.com/IAHispano/Applio
- Web oficial de Wuthering Waves: https://wutheringwaves.kurogames.com/en/main/
- Licencia (ingles): LICENSE_en.md (en el repositorio del modelo)
- Licencia (chino): LICENSE.md (en el repositorio del modelo)
- DOI: 10.57967/hf/11762
