# Team-AER/cantis-subband-lbm-4.52m

## Resumen
Cantis Subband LBM 4.52M es un procesador de audio experimentacional orientado a superresolucion y extension de ancho de banda en musica estereo a 48 kHz. Lo publica el usuario Team-AER en Hugging Face y estima las frecuencias ausentes (objetivo de 20 kHz) en material que ha sufrido un corte de agudos. Se plantea como una implementacion independiente que amplia el procesador Cantis de 1.76M y se inspira en el articulo AudioLBM (arXiv:2509.17609).

El modelo combina un puente latente de siete bloques con una red que predice la envolvente de agudos directamente a partir de fotogramas cercanos. Ambas redes comparten una representacion de entrada de 128 bandas y emplean las frecuencias bajas observadas para reconstruir la senal estereo. El conjunto suma 4.522.818 parametros, con dos estimadores de envolvente de 1.086.017 parametros cada uno.

Es relevante por su enfoque compacto y su metodo de evaluacion por escucha ciega A/B/X con un oyente de IA, ademas de por el detalle poco habitual en la ficha sobre construccion del dataset, muestreo por grupos y criterios de seleccion de checkpoints. Su pipeline es audio-to-audio y puede ejecutarse localmente en Apple silicon.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Procesador de audio por subbandas: puente latente de siete bloques + redes de prediccion de envolvente de agudos; codec congelado previo; representacion de entrada de 128 bandas |
| Parametros totales | 4.522.818 |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (procesa fragmentos de audio; uso en inferencia por ventanas) |
| Tipos de cuantizacion | No disponible (pesos en safetensors/PyTorch; no se documentan cuantizaciones) |
| Idiomas soportados | No disponible (modelo de audio sin componente de lenguaje) |
| Licencia | No disponible |
| Formato de pesos | PyTorch, safetensors |

## Arquitectura y entrenamiento
La arquitectura consta de un codec congelado que opera sobre una representacion de 128 bandas, un puente latente de siete bloques y dos estimadores de envolvente de agudos (1.086.017 parametros cada uno). La red de envolvente ignora dos bandas por debajo del cutoff para no aprender la transicion artificial del filtro paso bajo. La etapa de sintesis usa dos copias desplazadas del espectro observado para formar la banda ausente, limita la salida frente a la energia adyacente y suaviza el cruce. La mezcla final combina 70% prediccion directa y 30% del puente en amplitud logaritmica con una compensacion de 0.75 dB. No se recupera la fase original de las frecuencias perdidas.

Los datos de entrenamiento finales incluyen 300 grabaciones de 89 lanzamientos y 31 grupos de artistas, con 5.320 extractos no solapados de ocho segundos (11 h 49 min 20 s en total). Se agruparon alias conocidos, se cribo el material por clipping, silencio y caida abrupta de agudos y se eliminaron segmentos decodificados identicos. Las grabaciones estan marcadas como CC0 o Public Domain Mark e incluyen piano y voz naturalmente oscuros, musica electronica, teatro musical, rock, folk y arreglos orquestales. La validacion uso 35 pistas de 10 lanzamientos adicionales y el test, 61 pistas de 12 lanzamientos mas. El grupo dominante previo concentraba el 47.1% de la duracion de entrenamiento; el muestreo visita todos los extractos y limita la probabilidad de muestreo aleatorio por grupo al 11%, quedando el grupo mayor en el 15.9% de las extracciones finales del puente y el 14.2% de las de envolvente.

El entrenamiento se hizo en Apple silicon en tres pasadas consecutivas con 23.000 actualizaciones del puente y 36.000 de la envolvente; los pasos seleccionados del puente fueron 8.000, 8.000 y 5.000, y los de la envolvente 10.000, 6.000 y 4.000. La seleccion de pesos se hizo por error de banda ausente en extractos de validacion. Un sweep de validacion favorecio la mezcla 70/30 en amplitud logaritmica con 0.75 dB de compensacion. Un segundo estimador de envolvente se entreno con 6.000 actualizaciones adicionales con ecualizacion aleatoria de agudos y solo contribuye en fotogramas brillantes cuando el cutoff de entrada es inferior a 15.5 kHz; por si solo empeoro el error de validacion de 4.116 a 4.218 dB en pasajes brillantes, de modo que se combina con las estimaciones originales. El total es de 65.000 actualizaciones del optimizador entre componentes. No se documenta RLHF ni DPO.

## Capacidades
- Estimacion de frecuencias ausentes en musica estereo de 48 kHz con objetivo de 20 kHz.
- Restauracion de agudos con cutoff conocido (rango soportado de 8 a 20 kHz) o deteccion automatica.
- Omision automatica del procesado cuando estima que el material ya alcanza 20 kHz.
- Salida en WAV de 24 bits o FLAC.
- Entrada de audio estereo a 48 kHz; pipeline audio-to-audio.
- Ejecucion local tras instalar dependencias, con consumo de memoria escalado con la duracion de la pista.
- Comprobaciones offline mediante el script `test_model.py`.
- No disponible: soporte de tool calling, generacion de texto, vision, audio de entrada con transcripcion o capacidades de agentes (es un procesador de audio, no un modelo de lenguaje).

## Casos de uso
- Restauracion de archivos musicales con corte de agudos: se ejecuta el pipeline sobre WAV o FLAC de 48 kHz con `--cutoff` cuando se conoce el limite del filtro, y el modelo rellena la banda ausente hasta 20 kHz.
- Remasterizacion de catalogo digitalizado: las grabaciones con perdida historica de agudos se procesan por lotes en local (macOS/Apple silicon) aprovechando que la memoria escala con la duracion de la pista.
- Cadena previa de distribucion: como etapa opcional antes de codificacion final, se pueden exportar resultados de 24 bits en WAV o FLAC sin transcodificar a formatos con perdida.
- Investigacion en extension de ancho de banda: la implementacion es independiente y reproducible con `test_model.py`, util para replicar el articulo AudioLBM y comparar variantes sobre un corpus CC0.
- Evaluacion perceptual automatizada: sirve como banco de pruebas para disenos de escucha A/B/X con oyentes de IA en velocidad normal y media velocidad, tal como describe la model card.
- Procesado de material con voz y piano naturalmente oscuros: el entrenamiento incluyo pasajes con caida suave de agudos para que el modelo aprenda cuando no debe anadir brillo; puede aplicarse a tomas de concierto o grabaciones intimas.
- Integracion en herramientas de edicion local: al funcionar sin depender de servicios remotos y con requisitos de modelo reducidos (4.52M parametros), encaja en utilidades de escritorio para musica.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks numericos tipo MMLU, HumanEval o GSM8K; el modelo no es de lenguaje. La model card reporta una evaluacion de escucha ciega A/B/X con un oyente de IA, en clips cortos, emparejados en nivel, con guiones aleatorios por intento:

| Comparacion | Aciertos |
|---|---:|
| Procesador anterior en cuatro clips de validacion | 4/4 |
| Primer hibrido en los mismos cuatro clips | 2/4 |
| Portadora unica, Cantis | 15/20 |
| Portadora unica, lanzamientos adicionales reservados | 4/5 |
| Dos portadoras, lanzamientos adicionales reservados | 2/5 |
| Dos portadoras, velocidad normal | 8/20 |
| Dos portadoras, media velocidad | 9/20 |
| Dos portadoras, controles de 3.5 kHz | 4/4 |
| Dos portadoras, controles de 12 o 16 kHz | 1/4 |
| Dos portadoras, pasajes brillantes | 12/12 |
| Controles sin restaurar en esos pasajes | 8/12 |
| Procesador final, velocidad normal | 12/20 |
| Procesador final, pasajes brillantes a media velocidad | 7/12 |
| Ronda final, controles sin restaurar de 12 kHz a media velocidad | 6/12 |

El resultado final a velocidad normal fue 12/20 (p binomial unilateral = 0.252), compatible con adivinar al 50%. La ronda final solo incluyo pruebas con paso bajo de 12 kHz. Ademas, durante el entrenamiento, el segundo estimador de envolvente empeoro el error de validacion de 4.116 a 4.218 dB en pasajes brillantes, por lo que se mezcla con las estimaciones originales.

## Requisitos de hardware
- VRAM estimada: no disponible como cifra; con 4.522.818 parametros los pesos en precision de 32 bits rondan decenas de megabytes y la memoria domina por la duracion de la pista.
- GPU recomendadas: no se documentan; el entrenamiento se realizo en Apple silicon y la ejecucion descrita es local en macOS.
- GPU de consumo: no se proporciona lista de GPU compatibles; por tamano, la inferencia cabria en cualquier GPU de consumo moderna, aunque no se detalla el backend GPU.
- Despliegue: ejecucion local con `uv` y un entorno Python 3.11 con `requirements.txt`; descarga con Hugging Face CLI. No se mencionan vLLM, llama.cpp, Ollama ni TGI (el modelo no es de lenguaje).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/dominio | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cantis Subband LBM 4.52M | 4.522.818 | Audio estereo 48 kHz, extension hasta 20 kHz | 12/20 en escucha ciega a velocidad normal (p = 0.252) | No disponible | Hugging Face, PyTorch/safetensors |
| Cantis Subband LBM 1.76M | 1.76M | Audio estereo 48 kHz, mismo enfoque | No disponible | No disponible | Hugging Face |
| AudioLBM (linea de investigacion) | No disponible | Extension de ancho de banda de audio | No disponible | No disponible | Articulo arXiv:2509.17609 |

No se dispone de datos comparativos adicionales con otros modelos de extension de ancho de banda en la informacion proporcionada.

## Limitaciones y advertencias
- La fase original de las frecuencias ausentes no puede recuperarse: la reconstruccion es artificial.
- La evaluacion final no logra distinguir el procesado mejor que el azar (12/20, p = 0.252) y el oyente de IA solo acerto la mitad de los controles sin restaurar en pasajes brillantes, lo que limita la potencia de la prueba.
- La escucha ciega fue con un unico oyente de IA y clips cortos (1.4 s a media velocidad, 2.25 s a velocidad normal); el ancho de banda de reproduccion puede ocultar diferencias de agudos.
- Solapamiento de nombres de artistas entre particiones; el grupo dominante concentraba el 47.1% de la duracion de entrenamiento antes del remuestreo.
- La licencia no esta disponible, por lo que no puede confirmarse el uso comercial del modelo ni de los pesos.
- Es un modelo experimental (segun la propia model card) con 0 descargas y 0 likes en el momento de la consulta.
- No hay datos de sesgos, idiomas ni cuantizaciones documentados.
- Restriccion practica: entrada estereo a 48 kHz; el cutoff soportado va de 8 a 20 kHz.
- La memoria escala con la duracion de la pista, lo que limita el procesado de temas muy largos en equipos con poca RAM.
- El segundo estimador de envolvente se activa solo en fotogramas brillantes con cutoff inferior a 15.5 kHz y se mezcla con el original para no degradar pasajes brillantes.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Team-AER/cantis-subband-lbm-4.52m
- Procesador previo Cantis 1.76M: https://huggingface.co/Team-AER/cantis-subband-lbm-1.76m
- Articulo AudioLBM: https://arxiv.org/abs/2509.17609
