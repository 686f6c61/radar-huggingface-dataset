# thalovant/thalovant-wakeword

## Resumen

Thalovant-wakeword es un modelo de deteccion de palabra de activacion (wake word) para el termino "Thalovant", desarrollado por Thalovant para su satelite de voz, sus aplicaciones moviles y el ecosistema OpenVoiceOS. No es un modelo de lenguaje generativo: es un clasificador de audio que recibe flujos de caracteristicas acusticas y emite una puntuacion de deteccion. Su interes reside en que resuelve un problema practico de ingenieria: la deteccion fiable de una palabra clave en condiciones acusticas adversas (voz baja, lejania, ruido de fondo) con latencia muy reducida y una tasa de falsos positivos controlada.

Tecnicamente, el paquete v7 consta de dos grafos ONNX. El primero, `thalovant.onnx` (2,2 MB), agrega cinco cabeceras GRU con estado que comparten la misma entrada de caracteristicas y promedian sus logits calibrados. El segundo, `wakehubert_int8_stream_gain.onnx` (1,4 MB), es una compilacion en int8 del grafo de streaming de TigreGotico/wakehubert-tiny con una etapa de ganancia de entrada que normaliza el volumen de las voces bajas sin alterar el audio ya suficientemente alto.

La relevancia de esta version (v7) frente a la anterior (v5) esta en la mejora del recall en audio debil: segun la model card, pasa del 63 % al 98 % en un hablante a -48 dBFS y del 31 % al 99,6 % en susurros sinteticos a -50 dBFS, manteniendo los falsos positivos en 0,10 por hora sobre 271 horas de audio negativo. La licencia es propietaria y restringe el uso comercial y la redistribucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cinco cabeceras GRU con estado, promediadas en un unico grafo ONNX; featurizer derivado de wakehubert-tiny en int8 con ganancia de entrada |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (procesa bloques de caracteristicas de 80 ms en streaming) |
| Tipos de cuantizacion | int8 en el featurizer (`wakehubert_int8_stream_gain.onnx`); el grafo de cabeceras se distribuye en ONNX sin cuantizacion declarada |
| Idiomas soportados | fr, en, es, pt, it, de, nl, pl, ro |
| Licencia | Thalovant Wake Word Licence 1.0 (propietaria; solo uso personal no comercial, sin redistribucion) |
| Formato de pesos | ONNX |
| Tamano de los ficheros | 2,2 MB (`thalovant.onnx`) y 1,4 MB (`wakehubert_int8_stream_gain.onnx`) |
| Umbral por defecto | 0,5 |
| Latencia mediana (fin de palabra a deteccion) | 14 ms |
| Tasa de falsos positivos (umbral 0,5) | 0,10 por hora sobre 271 h de audio negativo |
| Modelo base | TigreGotico/wakehubert-tiny |

## Arquitectura y entrenamiento

El modelo es un detector de palabra clave basado en HuBERT. La cadena de procesamiento consta de un featurizer (la compilacion int8 de wakehubert-tiny, con licencia Apache-2.0 en su origen) que transforma el audio en flujos de caracteristicas, y de cinco cabeceras GRU con estado que consumen cada bloque de 80 ms una sola vez y mantienen su propia memoria del flujo. La puntuacion final es la media de los cinco logits calibrados. El caracter stateful permite que el satelite reinicie la memoria con dos segundos de silencio al arrancar y tras cada respuesta, de modo que la palabra se detecta de inmediato.

La innovacion principal de v7 es la ganancia de entrada situada delante del featurizer. Esta etapa solo amplifica audio: una voz baja se acerca al nivel para el que se calibro el featurizer y el audio ya suficientemente alto pasa sin modificar, bit a bit. Segun la model card, el entrenamiento se realizo detras de esa ganancia, con palabras de activacion susurradas y palabras dichas en habitaciones silenciosas, lo que explica la mejora de recall en condiciones de baja relacion senal-ruido. No se especifican en la informacion disponible el numero de tokens de audio, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO (no aplicables a un clasificador de este tipo).

## Capacidades

- Deteccion de la palabra de activacion "Thalovant" en audio en streaming, con variantes de pronunciacion entrenadas por idioma: "ta-lo-VAN" en frances, "ta-lo-VANT" en espanol, italiano, aleman, neerlandes, polaco y portugues, y "THAL-o-vant" o "TAL-uh-vunt" en ingles.
- Clasificacion de audio binaria (palabra detectada / no detectada) con umbral configurable, por defecto 0,5.
- Procesamiento stateful por bloques de 80 ms, adecuado para flujos continuos de microfono.
- Robustez frente a voz baja, lejania del microfono, ruido de fondo a 0 dB SNR y susurros.
- Latencia mediana de 14 ms desde el final de la palabra hasta la deteccion.
- Multilingue en nueve idiomas: frances, ingles, espanol, portugues, italiano, aleman, neerlandes, polaco y rumano.
- Integracion con el satelite thalovant-voice (desde 0.12.53) y con el plugin ovos-ww-plugin-wakeforge de OpenVoiceOS (solo cabeceras de ventana hasta la version 0.18.0a1).
- No soporta generacion de texto, razonamiento, codigo, vision, tool calling ni agentes; es exclusivamente un clasificador de audio.

## Casos de uso

- Activacion por voz de un asistente domotico: el modelo escucha el flujo del microfono y detecta "Thalovant" con 14 ms de latencia mediana, lo que permite que el asistente empiece a grabar la consulta casi sin pausa perceptible. Es adecuado por su bajo consumo (2,2 MB + 1,4 MB) y su tasa de falsos positivos de 0,10 por hora.
- Satelites de voz en entornos con television o musica de fondo: con 0,10 falsos positivos por hora en 271 h de audio negativo y 0,14/h en las 73 h mas cercanas a un salon con television, el detector evita activaciones no deseadas en escenarios de ruido domestico.
- Deteccion en habitaciones grandes o con el hablante lejos del microfono: el recall del 89 % en "el lado opuesto de una habitacion real" lo hace util para satelites montados en pared o techo, donde el usuario habla a varios metros.
- Uso en dispositivos de bajo consumo: los dos grafos ONNX suman 3,6 MB y el featurizer esta cuantizado a int8, lo que permite ejecucion en movil y en hardware embebido sin GPU dedicada.
- Aplicaciones moviles Android e iOS: las versiones 1.0.10 (Android) y 1.0.9 (iPhone) empaquetan ambos ficheros, de modo que el modelo puede integrarse en apps que necesiten activacion por voz en segundo plano.
- Asistentes multilingues en Europa: al cubrir nueve idiomas con pronunciaciones entrenadas, un mismo binario sirve para satelites desplegados en Francia, Espana, Italia, Alemania, Paises Bajos, Polonia, Portugal y Rumania sin reentrenamiento por idioma.
- Evaluacion y prototipado de sistemas de wake word en OpenVoiceOS: mediante `ovos-ww-plugin-wakeforge` y la configuracion de `mycroft.conf` documentada, se puede probar el detector en un asistente OVOS existente, aunque la version publicada del plugin solo carga cabeceras de ventana y requiere apuntar a v3.

## Benchmarks y rendimiento

La model card proporciona una comparacion directa entre v5 y v7 sobre el mismo audio reservado, cada version en su umbral por defecto:

| Metrica | v5 | v7 |
|---|---|---|
| Palabras encontradas, media de 18 condiciones | 81,4 % | 91,0 % |
| Hablante a -48 dBFS | 63 % | 98 % |
| Lado opuesto de una habitacion real | 71 % | 89 % |
| Ruido a 0 dB SNR | 70 % | 81 % |
| Palabra aislada a -50 dBFS | 71,6 % | 99,2 % |
| Palabra aislada a -62 dBFS | 26,8 % | 97,7 % |
| Susurros sinteticos a -50 dBFS | 31,0 % | 99,6 % |
| Falsos positivos por hora (271 h) | 0,12 | 0,10 |
| Latencia mediana fin de palabra a deteccion | 46 ms | 14 ms |

Ademas, la model card indica que sin el featurizer con ganancia el modelo sigue superando a v5 pero pierde palabras bajas: 89,9 % en las 18 condiciones (frente a 91,0 %) y 83 % en hablante a -48 dBFS (frente a 98 %). No se han publicado resultados de benchmarks estandar de clasificacion de audio (por ejemplo, F1 sobre Speech Commands) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica en el sentido habitual; los dos grafos ONNX suman 3,6 MB y pueden ejecutarse en CPU.
- GPU recomendadas: no se especifican; por tamano y latencia (14 ms medianos), la inferencia en CPU es suficiente para un flujo de audio en tiempo real.
- Cabe en cualquier GPU de consumo y en hardware embebido; el featurizer esta cuantizado a int8.
- Opciones de despliegue: ONNX Runtime (formato nativo del modelo), integracion con thalovant-voice 0.12.53 o superior y con el plugin `ovos-ww-plugin-wakeforge` de OpenVoiceOS (solo cabeceras de ventana en la version publicada).
- Latencia y throughput: latencia mediana de 14 ms desde el final de la palabra hasta la deteccion; no se publican cifras de throughput en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros / tamano | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| thalovant/thalovant-wakeword (v7) | 3,6 MB en dos grafos ONNX | bloques de 80 ms en streaming | 91,0 % de recall medio en 18 condiciones; 0,10 falsos/h | Thalovant Wake Word Licence 1.0 (no comercial, sin redistribucion) | Hugging Face |
| TigreGotico/wakehubert-tiny | no disponible (modelo base del featurizer) | no disponible | no disponible en la informacion proporcionada | Apache-2.0 | Hugging Face |
| thalovant/thalovant-wakeword (v3) | no disponible | cabeceras de ventana | no disponible | Thalovant Wake Word Licence 1.0 | Hugging Face (tag `v3`) |
| thalovant/thalovant-wakeword (v5) | no disponible | cabeceras de ventana | 81,4 % de recall medio; 0,12 falsos/h | Thalovant Wake Word Licence 1.0 | no disponible en `main` |

No se dispone de datos sobre otros detectores de wake word comparables (por ejemplo, Porcupine o Snowboy) en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia propietaria: la Thalovant Wake Word Licence 1.0 permite descargar y ejecutar el modelo solo para uso personal y no comercial; prohibe expresamente el uso comercial y la redistribucion (re-subida, espejo, alojamiento o empaquetado en otro software o dispositivo) sin permiso escrito de Thalovant.
- El modelo esta entrenado exclusivamente para la palabra "Thalovant"; no detecta otras palabras clave ni admite personalizacion sin reentrenamiento.
- La deteccion depende del featurizer con ganancia para alcanzar su recall maximo; sin el, el recall en hablante a -48 dBFS cae del 98 % al 83 %.
- La model card advierte de que los susurros de la evaluacion son sinteticos; el rendimiento con susurros reales puede diferir.
- Riesgo de falsos positivos en entornos con television o peliculas: 0,14 por hora en las 73 h de audio mas cercanas a un salon con television, superior a la media global de 0,10.
- Compatibilidad limitada: el plugin publicado de OpenVoiceOS solo carga cabeceras de ventana y requiere apuntar a v3; los satelites anteriores a 0.12.6 no pueden cargar cabeceras con estado.
- No se documentan sesgos demograficos, de acento o de genero en la informacion disponible; el rendimiento por idioma se reporta de forma agregada.
- El umbral por defecto (0,5) esta calibrado sobre el audio de evaluacion de la model card; en dominios acusticos muy distintos puede requerir ajuste.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thalovant/thalovant-wakeword
- Licencia: https://huggingface.co/thalovant/thalovant-wakeword/blob/main/LICENSE.md
- Aviso del featurizer: https://huggingface.co/thalovant/thalovant-wakeword/blob/main/FEATURIZER_NOTICE.md
- Modelo base: https://huggingface.co/TigreGotico/wakehubert-tiny
- Plugin OpenVoiceOS en PyPI: https://pypi.org/project/ovos-ww-plugin-wakeforge/
- Sitio de Thalovant (licencias comerciales): https://thalovant.com
