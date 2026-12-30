# tamtonaquib/clapsense

## Resumen

ClapSense es un modelo ONNX de analisis acustico de salas desarrollado por tamtonaquib. Estima el tiempo de reverberacion (RT60 en las bandas de 500 Hz, 1 kHz y 2 kHz, ademas de la media de banda media), clasifica la escala aproximada de la sala en 5 clases, el estilo de superficie en 4 clases y calcula la relacion senal-ruido del palmoteo a partir de una unica grabacion de palmada o chasquido de hasta 4 segundos a 16 kHz mono.

Tecnicamente es un ensamblado de 3 redes multitarea del mismo diseno, cada una de 1.326.703 parametros (15,97 MB en ONNX FP32), combinando 4 bloques convolucionales 2D, un GRU bidireccional de 2 capas y cinco cabezas de salida. El modelo esta pensado para ejecucion en CPU (laptops, Spaces, dispositivos edge), lo que lo hace util para exploracion rapida de acustica de salas, comparacion de habitaciones y pruebas de calidad de microfono.

Su relevancia actual radica en que ofrece una alternativa ligera y de codigo abierto (Apache-2.0) a los metodos clasicos de DSP basados en Schroeder T30, que en las pruebas del propio autor solo tienen exito en el 58% de los clips sinteticos, frente al 100% de cobertura del ensamblado con un MAE de 0,022 s en esos mismos clips.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensamblado de 3 redes CNN 2D + BiGRU multitarea (4 bloques conv 32/64/128/192 con BatchNorm y SiLU, pooling en frecuencia, GRU bidireccional de 2 capas con 96 unidades ocultas, pooling por atencion/media/max, MLP compartido y 5 cabezas) |
| Parametros totales | 1.326.703 por miembro del ensamblado (3 miembros) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4 segundos de audio a 16 kHz mono (251 tramas log-mel) |
| Tipos de cuantizacion | no disponible (se distribuye en ONNX FP32) |
| Idiomas soportados | no disponible (modelo de audio, no linguistico) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (FP32, 15,97 MB por miembro); script auxiliar `clapsense.py` y receta de caracteristicas en `clapsense.json` |

## Arquitectura y entrenamiento

La red procesa espectrogramas log-mel de 64 bins (n_fft 1024, hop 256, 251 tramas, normalizacion por pico, dB recortado a -80 dB y dividido por 20). Cuatro bloques convolucionales con 32, 64, 128 y 192 canales aplican BatchNorm y activacion SiLU, seguidos de pooling en frecuencia. La secuencia resultante pasa por un GRU bidireccional de 2 capas con 96 unidades ocultas, se agrega mediante atencion, media y max pooling, y alimenta un MLP compartido con cinco cabezas multitarea: RT60 por bandas y media, escala de sala, estilo de superficie y SNR. El ensamblado promedia 3 semillas en espacio log-RT60 y en espacio de probabilidades.

El entrenamiento se realizo sobre 48.000 salas/clips sinteticos, con 4.000 de validacion y 4.000 de test. Los datos sinteticos se generaron con pyroomacoustics (metodo de fuentes imagen) a partir de 46 tablas de absorcion de materiales, dimensiones aleatorias en cinco clases de escala, fuentes sinteticas de palmada/chasquido/golpe/pop, ruido coloreado, zumbido, ecualizacion de microfono de telefono, saturacion suave y ganancia aleatoria. Las etiquetas de RT60 provienen del T30 de banda media de Schroeder medido sobre cada RIR, junto con la clase de escala, la clase de superficie basada en absorcion y la SNR conocida. Se uso AdamW, 32 epocas por semilla, schedule coseno, SpecAugment y pesos EMA. La evaluacion con datos reales emplea RIRs medidos de MIT IR Survey (268 salas) y OpenAIR (21 salas), nunca vistos en entrenamiento, convolucionados con palmadas sinteticas.

## Capacidades

- Estimacion de RT60 en bandas de 500 Hz, 1 kHz, 2 kHz y media de banda.
- Clasificacion de escala de sala en 5 clases.
- Clasificacion de estilo de superficie en 4 clases.
- Estimacion de SNR palmada-ruido en dB.
- Intervalos de incertidumbre calibrados por conformal prediction (80%, 90%, 95%).
- Inferencia en CPU con onnxruntime y script autonomo `clapsense.py`.
- Entrada de audio flexible: palmada, chasquido, golpe o pop, con robustez declarada ante ruido (0-60 dB SNR), doble palmada y condiciones de grabacion variables.
- No dispone de capacidades de generacion de texto, vision ni tool calling; es un modelo de regresion/clasificacion de audio.

## Casos de uso

- Comparacion rapida de habitaciones o plantas de un edificio: grabar una palmada en cada estancia y obtener RT60 y escala aproximada para decidir tratamientos acusticos basicos.
- Pruebas de calidad de microfono y llamadas: estimar la SNR y la reverberacion percibida para detectar microfonos o entornos problemicos en pipelines de QA de audio.
- Docencia en acustica: mostrar curvas de decaimiento y relacionar RT60 con absorcion y volumen de forma interactiva en un portatil o Space.
- Demos en vivo con telefono o microfono de portatil: el modelo corre en CPU y en Spaces, permitiendo aplicaciones web ligeras sin GPU.
- Filtrado previo de grabaciones: descartar clips con reverberacion excesiva o SNR bajo antes de tareas de reconocimiento de voz o clasificacion de audio.
- Prototipado de sistemas de monitorizacion acustica en edge: integrar el ONNX en dispositivos con recursos limitados para alertar de cambios de reverberacion (por ejemplo, apertura de puertas o cambios de mobiliario).
- Validacion cruzada de herramientas DSP: usar el ensamblado como referencia aproximada frente a estimadores clasicos de Schroeder T30, especialmente en condiciones ruidosas donde estos fallan.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre test sintetico (4.000 clips):

| Metrica | Valor |
|---|---|
| RT60 MAE | 0,0280 s |
| RT60 mediana del error absoluto | 0,0146 s |
| RT60 R² | 0,9921 |
| RT60 MAE relativo (RT ≥ 0,15 s) | 4,16% |
| Precision de escala de sala | 85,0% |
| Precision de estilo de superficie | 85,7% |
| MAE de SNR de palmada | 2,02 dB |

Robustez de RT60 MAE segun SNR:

| SNR | MAE |
|---|---|
| 0-10 dB | 0,0531 s |
| 10-20 dB | 0,0285 s |
| 20-30 dB | 0,0233 s |
| 30-60 dB | 0,0202 s |

Evaluacion con RIRs reales (no vistos en entrenamiento):

| Dataset | Clips | MAE del modelo | Mediana AE | Pearson r | Baseline DSP clasico |
|---|---|---|---|---|---|
| MIT IR Survey (268 salas) | 1.072 | 0,0548 s | 0,0305 s | 0,958 | 0,4351 s sobre el 54,5% de clips con exito |
| OpenAIR (21 salas) | 84 | 0,1706 s | 0,0673 s | 0,938 | 0,3886 s sobre el 61,9% de clips con exito |

En condiciones tipicas de MIT: MAE 0,0438 s, mediana 0,0249 s, Pearson r 0,971. En OpenAIR frente a la tabla oficial de RT60: mediana AE 0,030 s, Spearman rho 0,942. Sobre 400 clips sinteticos de test, el baseline Schroeder T30 tuvo exito en el 58% con MAE 0,423 s, frente a MAE 0,022 s del ensamblado en esos mismos clips.

Cobertura de intervalos conformales calibrados en 4.000 clips de validacion:

| Cobertura objetivo | Cobertura empirica en test | Anchura mediana |
|---|---|---|
| 80% | 79,6% | 0,065 s |
| 90% | 89,8% | 0,096 s |
| 95% | 94,4% | 0,126 s |

## Requisitos de hardware

- VRAM/CPU: el ONNX FP32 ocupa 15,97 MB por miembro (aproximadamente 48 MB para el ensamblado completo). No requiere GPU; la inferencia esta disenada para CPU con onnxruntime.
- GPU recomendadas: no necesarias. Cualquier GPU consumer (por ejemplo, RTX 3060, RTX 4090) o incluso CPU moderna es suficiente; el modelo fue entrenado en una ejecucion breve en GPU efimera.
- Caben en GPU consumer: si, en practicamente cualquier GPU consumer, y tambien en portatiles y dispositivos edge por su tamano reducido.
- Opciones de despliegue: onnxruntime (Python), Spaces de Hugging Face, integracion directa en aplicaciones de escritorio o moviles. No se mencionan despliegues especificos con vLLM, llama.cpp ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles de forma explicita; el diseno de 1,3 M de parametros y 251 tramas sugiere inferencia en milisegundos a decimas de segundo en CPU, pero no se aportan mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ClapSense | 1.326.703 por miembro (3 miembros) | Audio 16 kHz mono, hasta 4 s | RT60 MAE 0,0280 s en test sintetico; 0,0548 s en MIT IR Survey | Apache-2.0 | Hugging Face, ONNX |
| Baseline DSP Schroeder T30 | No aplica (metodo clasico) | Audio | 54,5-58% de exito; MAE 0,3886-0,4351 s en clips exitosos | Depende de la implementacion | Bibliotecas de audio estandar |
| Modelos acusticos generales (por ejemplo, estimadores basados en redes profundas para RT60) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de otros modelos comparables directos en la informacion proporcionada mas alla del baseline DSP clasico. El autor compara principalmente frente a Schroeder T30.

## Limitaciones y advertencias

- No apto para mediciones calibradas ISO 3382, certificacion acustica ni identificacion exacta de volumen o materiales.
- Una unica palmada y un unico microfono no pueden separar de forma unica el tamano de la sala de la absorcion de las paredes: una sala pequena con azulejos y una grande con paredes amortiguadas pueden compartir RT60. La escala de sala y el estilo de superficie son clasificadores aproximados independientes.
- Rango fiable aproximado de 0,1 a 3,5 s; cabinas muy secas, exteriores y salas por encima de ~3,2 s quedan fuera de distribucion.
- La evaluacion con datos reales usa RIRs medidos convolucionados con palmadas sinteticas, no palmadas grabadas con telefonos en entornos reales; en grabaciones reales de telefonos el error puede ser mayor.
- Riesgo de alucinacion no aplicable como tal, pero si de predicciones erroneas en condiciones fuera de distribucion o clips con SNR bajo.
- Sesgos potenciales derivados del dataset sintetico (46 tablas de absorcion, fuentes sinteticas y modelos de ruido limitados) que pueden no cubrir toda la diversidad acustica y de microfonos reales.
- Restricciones de licencia: Apache-2.0 para el modelo y el codigo; los datasets usados solo para evaluacion (MIT IR Survey, OpenAIR) mantienen sus terminos originales.
- Para produccion, conviene tratar las salidas como estimaciones orientativas y acompanar los intervalos conformales calibrados (80/90/95%).

## Enlaces

- Hugging Face: https://huggingface.co/tamtonaquib/clapsense
- Demo Space: https://huggingface.co/spaces/tamtonaquib/clapsense-demo
- MIT IR Survey (Traer y McDermott, PNAS 2016): referencia citada en la model card, sin URL explicita en la informacion disponible
- OpenAIR (University of York Open Acoustic Impulse Response library): referencia citada en la model card, sin URL explicita en la informacion disponible
- Documento `results.md` y script `clapsense.py` dentro del repositorio de Hugging Face
