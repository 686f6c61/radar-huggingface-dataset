# vamskrish/shamverse-harmonics-native

## Resumen
ShamVerse Harmonics Native es un repositorio de investigacion publicado por el usuario vamskrish en Hugging Face, orientado a la generacion simbolica y al modelado estadistico de musica, no a la generacion de audio final ni a la produccion de texto. El repositorio agrupa varios experimentos independientes bajo la marca ShamVerse Resonance: desde un predictor de alturas a cuatro voces ("Resonance-Q") hasta un generador simbolico de bateria ("Resonance") y un modelo procedural de audio condicionado por clases. Todos los modelos descritos se inicializan de forma aleatoria y se entrenan desde cero con volumenes pequenos de datos simbolicos (partituras OpenScore en CC0 y el Groove MIDI Dataset en CC BY 4.0).

La pieza principal es Resonance-Q, un experimento de prediccion de pitch a cuatro voces con dos Transformers de 908.800 y 2.961.408 parametros, entrenados 2.000 actualizaciones cada uno sobre 4.040.528 eventos no padding por rama. Sobre 315.093 eventos escritos finales, el modelo ancho alcanzo NLL 1,7845, PPL 5,9567 y top-1 del 46,80%, pero la mejora frente a la variante compacta fue del 2,88%, por debajo de la puerta de avance fijada en el 10%; por ello el autor lo clasifica como investigacion y no como sistema listo para uso. El repositorio tiene 0 descargas y 0 likes y un tamano de 0,0 GB, lo que indica que no publica pesos entrenados.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Resonance-Q, dos variantes) y GRU causal de dos capas condicionada por clases (modelo procedural de audio); un Transformer condicional de 411.291 parametros para bateria simbolica |
| Parametros totales | 908.800 (Resonance-Q compacto) y 2.961.408 (Resonance-Q ancho); 411.291 (modelo de bateria); tamano del GRU no disponible |
| Parametros activos | No aplica: no es MoE |
| Longitud de contexto | En evaluacion se usa B4 L256 (lote 4, longitud 256 eventos); contexto maximo de entrenamiento no disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo musical; no procesa lenguaje natural) |
| Licencia | No disponible |
| Formato de pesos | No disponible: no se publican pesos, solo notebooks deshabilitados, agregados JSON y documentos tecnicos |

## Arquitectura y entrenamiento
Resonance-Q emplea dos Transformers inicializados aleatoriamente, entrenados 2.000 actualizaciones cada uno con la misma exposicion de 4.040.528 eventos no padding por rama. Los datos provienen de particiones de partituras OpenScore disjuntas por compositor, admitidas el 22 de diciembre de 2026: 129 partituras reales, 32 grupos de compositores, 1.180.426 eventos con altura y 1.362.887 eventos tipados repartidos en particiones fit/desarrollo/test final no tocado, con 11/11 puertas de procedencia, cobertura y fuga superadas. La tarea es de maxima verosimilitud simbolica condicionada por partitura, no generacion autoregresiva ni sintesis de audio.

Los otros componentes del repositorio son experimentos separados. El modelo de bateria es un Transformer condicional de 411.291 parametros que predice siguiente golpe, velocidad y microtiming a partir del groove anterior, entrenado con el Groove MIDI Dataset (CC BY 4.0, Gillick et al., ICML 2019), con 3.728/551/658 ventanas elegibles de dos compases procedentes de 358/49/76 actuaciones de split oficial disjunto. El modelo procedural de audio es una GRU causal de dos capas condicionada por clases que aprende espectrogramas log-mel de siguiente trama y realimenta sus predicciones, seguido de reconstruccion iterativa de fase; sus dos etiquetas son tonos inventados, no prompts de texto ni instrumentos reconocidos. Ademas se documenta un parser racional de notacion polifonica que coincidio en 107.914/107.914 eventos escritos con altura frente a music21 9.7.1, incluyendo 5.923 eventos de tresillo, 912 de grace, 6.046 miembros de acorde y 446 backups.

## Capacidades
- Prediccion de pitch a cuatro voces condicionada por partitura simbolica (Resonance-Q).
- Prediccion de siguiente paso de bateria con control de genero y tempo y linea base estadistica de estilo/posicion solo con datos de entrenamiento.
- Generacion de espectrogramas log-mel procedimentales con reconstruccion iterativa de fase para obtener una forma de onda finita.
- Analisis y parseo racional de notacion musical polifonica con coincidencia exacta frente a music21 9.7.1.
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision, tool calling, function calling ni agentes.
- No es un modelo multimodal ni de lenguaje natural; no hay capacidades multilingues.
- No dispone de modo de razonamiento extendido ni de etiquetas think.

## Casos de uso
- Verificacion de parsers de notacion musical: el parser racional sirvio para validar 107.914 eventos escritos con altura frente a music21 9.7.1, incluyendo tresillos, grace notas y acordes; es util como referencia en pipelines de digitalizacion de partituras.
- Investigacion sobre modelado simbolico autoregresivo de cuatro voces: Resonance-Q permite estudiar hasta que punto un Transformer pequeno supera a una linea base estadistica en verosimilitud de pitch dado un contexto de partitura.
- Estudio de patologias de entrenamiento a pequena escala: la comparacion compacto frente a ancho con puerta del 10% documentada sirve como protocolo replicable de admision de modelos y control de fugas por compositor.
- Prototipado de generacion simbolica de bateria: el Transformer de 411.291 parametros y el conjunto Groove MIDI permiten experimentar con prediccion de golpes, velocidades y microtiming en ventanas de dos compases.
- Benchmarking de throughput en hardware modesto: el autor midio 149.632 posiciones de evento por segundo en la variante ancha y 207.168 en la compacta con B4 L256 y T4 full-forward sincronizado, dato util para calibrar presupuestos de computo en investigacion.
- Docencia y reproduccion de experimentos: los agregados JSON, protocolos y notebooks deshabilitados describen un flujo completo de admision de datos, entrenamiento y evaluacion independiente que se puede replicar con el Groove MIDI Dataset o partituras CC0.
- Generacion procedural de audio de juguete: la GRU condicionada por clases con reconstruccion iterativa de fase permite explorar sintesis espectral sin dependencias de modelos generativos grandes.
- Auditoria de corpus musicales: el protocolo de Resonance-L documento 198 obras compatibles con notacion a partir de 1.065 entradas cualificadas, con particiones disjuntas por compositor.

## Benchmarks y rendimiento
| Metrica | Resonance-Q ancho | Resonance-Q compacto | Mejor control estadistico |
|---|---|---|---|
| NLL | 1,7845 | 1,8374 | 2,6967 |
| PPL | 5,9567 | 6,2802 | 14,8308 |
| Top-1 | 46,80% | no disponible | no disponible |

Los resultados se miden sobre 315.093 eventos escritos finales procedentes de 19 obras y ocho grupos de compositores. La mejora del modelo ancho frente al compacto fue del 2,88%, por debajo de la puerta bloqueada de >=10%, aunque todos los limites inferiores emparejados resultaron positivos. En throughput, con B4 L256 y full-forward sincronizado en T4, se obtuvieron 149.632 posiciones de evento por segundo en la variante ancha y 207.168 en la compacta; el autor subraya que esto no es generacion autoregresiva ni servicio de produccion. El parser racional obtuvo 107.914/107.914 coincidencias frente a music21 9.7.1 en ocho cuartetos CC0 de OpenScore, con 6/6 puertas superadas. Para el modelo de bateria y la GRU procedural no se han publicado resultados numericos en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: no disponible de forma explicita; con 0,9-3,0 millones de parametros los modelos simbolicos caben en cualquier GPU consumer, aunque el repositorio no publica pesos ni scripts de inferencia.
- GPU recomendadas: el autor uso GPU T4 en Kaggle para el entrenamiento (registros 386381007 y 386403475) y para la medicion de throughput.
- Cabe en GPU consumer: si, por tamano, aunque no hay artefactos listos para ejecutar.
- Opciones de despliegue: no disponibles; el repositorio solo publica notebooks deshabilitados. No se anuncian integraciones con vLLM, llama.cpp, Ollama o TGI, y el autor indica explicitamente que no se ha activado ningun endpoint.
- Latencia y throughput: 149.632 y 207.168 posiciones de evento por segundo en Resonance-Q (ancho y compacto) con B4 L256 en T4 full-forward sincronizado; latencia no reportada.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ShamVerse Harmonics Native (Resonance-Q) | 0,91 M y 2,96 M | L256 en evaluacion | NLL 1,7845 / PPL 5,9567 / top-1 46,80% | no disponible | sin pesos publicados |
| Control estadistico del propio autor | no aplica | no aplica | NLL 2,6967 / PPL 14,8308 | no disponible | interno |
| Modelos de referencia en generacion simbolica de musica (p. ej. Investigacion de Music Transformer) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de comparativas externas publicadas en la informacion proporcionada; el unico contraste cuantitativo es frente al control estadistico y a la variante compacta del propio autor. Tampoco hay datos para comparar con generadores de audio como MusicLM o MusicGen porque este repositorio no contiene un modelo texto-a-musica.

## Limitaciones y advertencias
- Los resultados de Resonance-Q no superan la puerta de avance del 10% fijada por el autor: 2,88% de mejora frente a la variante compacta.
- Se trata de modelos inicializados aleatoriamente y entrenados desde cero con 2.000 actualizaciones y datasets pequenos; el riesgo de sobreajuste y de resultados no generalizables es alto.
- No se publican pesos, tablas de conteo ni corpus bruto, por lo que no es posible reproducir la inferencia a partir del repositorio.
- El propio autor advierte de que los resultados son verosimilitud simbolica condicionada por partitura, no audio, ni composicion musical completa, ni alineacion.
- El modelo procedural de audio tiene solo dos etiquetas inventadas, no responde a prompts de texto ni reconoce instrumentos, generos o artistas.
- La licencia no esta declarada; el repo se presenta como research-only y no se autoriza explicitamente su uso comercial.
- El proyecto Resonance-L no llego a entrenar: 5/11 puertas de datos superadas y fallo en los seis conteos minimos de obras y eventos.
- El throughput de 149.632-207.168 posiciones de evento por segundo corresponde a full-forward sincronizado, no a generacion autoregresiva, por lo que no debe extrapolarse a latencia de servicio real.
- En el split oficial del Groove MIDI Dataset los baterias no son necesariamente disjuntos entre particiones.
- No hay endpoint activado ni informacion de idiomas; el proyecto no procesa texto natural.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/vamskrish/shamverse-harmonics-native
- Dataset fit-dev v1: https://www.kaggle.com/datasets/vams2krish/resonance-q-fit-dev-v1
- Dataset de test final separado: https://www.kaggle.com/datasets/vams2krish/resonance-q-final-test-v1
- Notebook de entrenamiento (privado, deshabilitado): https://www.kaggle.com/code/vams2krish/shamverse-resonance-q-native-pitch-pretraining?scriptVersionId=386381007
- Notebook de evaluacion final independiente (privado, deshabilitado): https://www.kaggle.com/code/vams2krish/shamverse-resonance-q-independent-final-evaluation?scriptVersionId=386403475
- Groove MIDI Dataset: https://magenta.tensorflow.org/datasets/groove
- Documentos citados en la model card: RESONANCE-Q-TECHNICAL-SUPPLEMENT.pdf, RESONANCE-Q-TECHNICAL-SUPPLEMENT.tex, RESONANCE-Q-RESULTS.md, RESONANCE-Q-ARCHITECTURE.svg, RESONANCE-Q-FINAL-RESULTS.svg, RESONANCE-Q-DEVELOPMENT-RESULTS.svg, RESONANCE-Q-PRETRAINING-AGGREGATE.json, RESONANCE-Q-FINAL-AGGREGATE.json, RESONANCE-Q-PRETRAINING-DISABLED.ipynb, RESONANCE-Q-FINAL-EVAL-DISABLED.ipynb, RESONANCE-Q-MODEL-ADMISSION-RESULTS.md, RESONANCE-Q-MODEL-VERIFICATION.json, RESONANCE-Q-PRETRAINING-PROTOCOL.md, RESONANCE-RATIONAL-RESULTS.md, RESONANCE-RATIONAL-PARSER.py, RESONANCE-RATIONAL-PROTOCOL.md, RESONANCE-RATIONAL-RESULTS.json, RESONANCE-Q-MODEL-ADMISSION-PROTOCOL.md, RESONANCE-LIEDER-ADMISSION-RESULTS.md, RESONANCE-LIEDER-PROTOCOL.md, RESONANCE-LIEDER-ADMISSION.json, RESONANCE-LIEDER-ADMISSION.py (todos referenciados por nombre en la model card, sin URL absoluta disponible).
