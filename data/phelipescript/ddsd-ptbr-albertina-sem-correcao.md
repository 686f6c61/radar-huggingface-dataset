# phelipescript/ddsd-ptbr-albertina-sem-correcao

## Resumen

El modelo `phelipescript/ddsd-ptbr-albertina-sem-correcao` es un clasificador de texto en portugues de Brasil disenado para la tarea de deteccion de habla dirigida a dispositivos (device-directed speech detection, DDSD): distinguir si una frase va dirigida a un asistente de voz (clase DD) o es cualquier otra intervencion (clase NDD). Lo desarrolla el usuario de Hugging Face phelipescript como parte de un trabajo de fin de carrera, y se apoya en el encoder `PORTULAN/albertina-100m-portuguese-ptbr-encoder` de 139,2 millones de parametros reales.

La particularidad de esta variante es que se publica explicitamente como modelo de control, no como modelo de uso. Se entrena sobre la configuracion `sem_correcao` del corpus, en la que la longitud de la frase correlaciona con la etiqueta hasta el punto de que el tamano por si solo predice la clase con un AUC de 0,86. Su proposito es servir de referencia para medir, en el TCC del autor, cuanto del rendimiento aparente se debe a ese atajo espurio y cuanto a senal linguistica real.

Es relevante ahora porque documenta con numeros un problema clasico en la construccion de clasificadores de voz: el sesgo de longitud del enunciado. Frente al modelo corregido de la misma familia, este control cae del 98,0% al 92,0% de exactitud en el test sin atajo y dispara las falsas activaciones en transcripciones reales del 5,4% al 22,0%. La ficha, por tanto, debe leerse como una pieza metodologica reproducible, no como un componente listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (familia DeBERTa, base Albertina-100m) para clasificacion de secuencias |
| Parametros totales | 139.193.858 (139,2 M en los pesos; el "100m" del nombre base cuenta solo el codificador sin embeddings) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 128 tokens (max_length de entrenamiento y ejemplo de inferencia) |
| Tipos de cuantizacion | No disponible (el repo solo publica safetensors en fp32) |
| Idiomas soportados | Portugues de Brasil (pt) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Clases de salida | 2: DD (habla dirigida al dispositivo) y NDD (cualquier otra habla) |
| Umbral de decision | 0,49 (campo `config.decision_threshold`) |
| Tamano del repo | 0,6 GB |
| Libreria | transformers |
| Pipeline | text-classification |

## Arquitectura y entrenamiento

La arquitectura es un encoder transformer de la familia DeBERTa, heredado del modelo base Albertina-100m-portuguese-ptbr-encoder, con una cabeza de clasificacion de dos clases sobre la representacion del token de agregacion. El entrenamiento parte de ese checkpoint preentrenado y aplica un ajuste fino supervisado con la receta del autor: tasa de aprendizaje 2e-5, lote 32, hasta 4 epocas, secuencias de hasta 128 tokens, calentamiento del 10%, dropout 0,1, weight decay 0,01, planificador lineal y precision mixta en fp32. Se ejecuto sobre una Apple M5 con GPU via MPS y 16 GB de memoria unificada, con un tiempo total de 2 h 44 min, semilla unica 42 y parada temprana con paciencia 2. El checkpoint publicado es el paso 11.644 (epoca 4 de 4), el de mayor F1 macro en validacion.

Los datos proceden de la configuracion `sem_correcao` del corpus `phelipescript/ddsd-ptbr-corpus`: 93.144 frases de entrenamiento (46.573 DD y 46.571 NDD) y 11.664 de validacion (5.833 DD y 5.831 NDD), con balanceo 1:1 global en lugar de balanceo por tramos de longitud. Esa decision es precisamente la que introduce el atajo: al no estratificar por longitud, el tamano de la frase queda correlacionado con la etiqueta. El umbral de decision se selecciono maximizando el F1 macro sobre la validacion en una rejilla de 0,005 a 0,995 con paso 0,005, lo que dio 0,49. No se documenta RLHF ni DPO; es un ajuste fino supervisado convencional con normalizacion de texto fija (sin acentos, en minusculas, puntuacion y simbolos convertidos en espacio).

## Capacidades

- Clasificacion binaria de enunciados en portugues de Brasil: DD frente a NDD.
- Deteccion de habla dirigida a un asistente de voz a partir de una unica frase de hasta 128 tokens.
- Salida de probabilidad calibrada por softmax, con umbral de decision ajustado a 0,49 en lugar del argmax por defecto.
- Normalizacion de texto integrada en el flujo de inferencia (minusculas, sin diacriticos, puntuacion como separador).
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento agentico.
- No tiene modo thinking, vision ni audio; es un clasificador de texto puro.
- Multilingue limitado: solo portugues de Brasil; no se ha entrenado ni evaluado en otras lenguas.
- No genera texto: la cabeza de clasificacion devuelve dos logits.

## Casos de uso

- Reproduccion metodologica de un TCC: el modelo sirve para replicar la comparacion entre corpus con y sin correccion del sesgo de longitud, midiendo la diferencia de exactitud (92,01% frente a 98,00%) y de falsas activaciones (22,0% frente a 5,4%). Es su unico uso previsto por el autor.
- Auditoria de sesgos en datasets de voz: al ser un control entrenado sobre datos con atajo, permite cuantificar cuanto del rendimiento de un clasificador DDSD proviene de la longitud del enunciado y no del contenido lexico.
- Docencia en evaluacion de modelos: sirve como ejemplo practico de por que el balanceo global 1:1 no elimina la correlacion con variables confusoras, y de como un AUC de 0,86 en una variable trivial contamina el resultado final.
- Prueba de conceptos de deteccion de wake-word textual: con la normalizacion y el umbral adecuados puede clasificar frases cortas en portugues, aunque con una tasa de falsos positivos del 22,0% en conversacion espontanea que lo desaconseja fuera de laboratorio.
- Analisis de transcripciones CORAA, NURC-SP y TAGARELA: el modelo se uso para medir falsas activaciones por tramos de longitud (83,3% en frases de 2 palabras, 75,7% en 3, 50,0% en 4, 33,2% en 5), lo que ilustra el efecto del atajo en frases cortas.
- Referencia negativa en pipelines de evaluacion: puede integrarse en un banco de pruebas que compare clasificadores candidatos contra un control conocido, verificando que el modelo corregido supera sistematicamente al no corregido en el test sin atajo.
- No se recomienda su uso en produccion: el propio autor lo declara modelo de control y remite a `phelipescript/ddsd-ptbr-albertina` para cualquier despliegue real.

## Benchmarks y rendimiento

Test `com_correcao` (11.616 frases sin el atajo del tamano, ninguna presente en el entrenamiento de este modelo):

| Metrica | Este modelo (control) | Albertina con correccion |
|---|---|---|
| Exactitud | 92,01% | 98,00% |
| F1 macro | 0,9199 | 0,9800 |
| ROC-AUC | 0,9692 | 0,9971 |
| EER | 8,78% | 2,10% |

Test del propio corpus `sem_correcao` (11.630 frases, con el atajo del tamano): exactitud del 98,65%, valor inflado por la correlacion entre longitud y etiqueta.

Falsas activaciones en transcripciones reales (todas las frases son NDD, de modo que toda activacion es falsa):

| Corpus | Frases | Este modelo | Albertina con correccion |
|---|---|---|---|
| CORAA | 1.000 | 28,1% | 3,5% |
| NURC-SP | 1.000 | 16,2% | 5,3% |
| TAGARELA | 912 | 21,7% | 7,5% |
| Total | 2.912 | 22,0% | 5,4% |

Falsas activaciones por longitud de frase:

| Palabras | Frases | Este modelo | Albertina con correccion |
|---|---|---|---|
| 2 | 144 | 83,3% | 9,7% |
| 3 | 210 | 75,7% | 8,1% |
| 4 | 266 | 50,0% | 1,5% |
| 5 | 226 | 33,2% | 3,1% |

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,56 GB solo para pesos (139,2 M de parametros), mas activaciones y overhead del runtime; en la practica cabe en cualquier GPU con 2 GB o mas.
- En fp16 o bf16 el peso baja a unos 0,28 GB, aunque el repo no publica pesos en esos formatos.
- GPU recomendadas: cualquier GPU consumer moderna sirve; el autor entreno y ejecuto en una Apple M5 con 16 GB de memoria unificada via MPS. Tambien funciona en CPU sin problema por el reducido tamano.
- Cabe holgadamente en GPUs consumer: RTX 3060, RTX 4060, RTX 4090, e incluso en iGPU con memoria compartida.
- Opciones de despliegue: transformers con `AutoModelForSequenceClassification` y `AutoTokenizer` (flujo documentado); al ser un encoder DeBERTa, tambien es compatible con ONNX Runtime y con TGI, aunque no se documentan configuraciones especificas.
- Latencia y throughput: no disponibles en la informacion proporcionada. Por el tamano y la longitud maxima de 128 tokens, se espera un throughput alto en lote, pero no hay cifras publicadas.
- Requisito critico de integracion: aplicar la funcion `normalizar` del ejemplo y decidir con `config.decision_threshold` (0,49); el `pipeline("text-classification")` usa argmax, equivalente a un umbral de 0,5, y degrada el comportamiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Exactitud (test sin atajo) | Falsas activaciones (total) | Licencia | Uso previsto |
|---|---|---|---|---|---|---|
| phelipescript/ddsd-ptbr-albertina-sem-correcao (este) | 139,2 M | 128 tokens | 92,01% | 22,0% | MIT | Control, no uso |
| phelipescript/ddsd-ptbr-albertina | 139,2 M (misma base) | 128 tokens | 98,00% | 5,4% | MIT | Produccion |
| PORTULAN/albertina-100m-portuguese-ptbr-encoder | 139,2 M (encoder) | No disponible | No aplica (modelo base, sin cabeza de clasificacion) | No aplica | No disponible en la informacion | Preentrenamiento / ajuste fino |

La comparacion directa con el modelo corregido de la misma familia es la mas informativa: misma arquitectura, mismos hiperparametros y misma semilla, con la unica diferencia del corpus de entrenamiento. La brecha de 6 puntos de exactitud y de 16,6 puntos de falsas activaciones aisla el efecto del sesgo de longitud. No se dispone de otros clasificadores DDSD en portugues de Brasil en la informacion proporcionada para ampliar la comparativa.

## Limitaciones y advertencias

- Modelo de control declarado explicitamente como no apto para uso por el autor; la model card lo desaconseja y remite al modelo corregido.
- Sesgo de longitud severo: entrenado sobre un corpus en el que el tamano de la frase predice la etiqueta con AUC 0,86, lo que infla el rendimiento aparente y penaliza frases cortas.
- Falsas activaciones del 22,0% en conversacion espontanea real, con picos del 83,3% en frases de dos palabras; inaceptable en un asistente de voz en produccion.
- Riesgo de alucinacion no aplica en sentido generativo, pero si hay riesgo de clasificacion erronea sistematica por el atajo aprendido.
- Cobertura limitada a portugues de Brasil; no se ha evaluado en portugues europeo ni en otras lenguas.
- Ventana de contexto de solo 128 tokens: enunciados mas largos se truncan y pueden perder la senal relevante.
- Requiere normalizacion de texto obligatoria (sin acentos, minusculas, puntuacion como separador); omitirla altera la distribucion de entrada respecto al entrenamiento.
- Requiere decision por umbral 0,49, no por argmax; usar el pipeline por defecto cambia el punto de operacion.
- Licencia MIT permite uso comercial, pero el propio autor desaconseja el despliegue por los motivos anteriores.
- Entrenado con una unica semilla (42), sin intervalos de confianza ni validacion cruzada; la varianza entre semillas no esta caracterizada.
- No se publican pesos cuantizados ni versiones ONNX, lo que limita el despliegue en entornos con restricciones de tamano.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/phelipescript/ddsd-ptbr-albertina-sem-correcao
- Modelo corregido recomendado: https://huggingface.co/phelipescript/ddsd-ptbr-albertina
- Dataset del corpus: https://huggingface.co/datasets/phelipescript/ddsd-ptbr-corpus
- Modelo base Albertina: https://huggingface.co/PORTULAN/albertina-100m-portuguese-ptbr-encoder
- Registro de entrenamiento (referenciado en la model card): `treinamento.json` dentro del repositorio del modelo
