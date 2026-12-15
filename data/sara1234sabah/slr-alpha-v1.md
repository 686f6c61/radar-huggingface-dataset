# sara1234sabah/slr-alpha-v1

## Resumen

slr-alpha-v1 es un modelo experimental de reconocimiento de lenguaje de signos en arabe (KArSL) desarrollado por el usuario sara1234sabah. No es un modelo de lenguaje generativo, sino un clasificador de secuencias de landmarks que identifica 10 verbos concretos del lenguaje de signos arabe: eat, drink, sleep, wake up, hear, silence, inhale, rise, descend y open. El modelo parte de una solucion ganadora del concurso Google ISLR Kaggle 2023 (ASL, 250 signos, licencia MIT), reconstruida en Keras y ajustada sobre datos de KArSL.

La entrada del modelo son secuencias de landmarks extraidas con MediaPipe Holistic 0.10.21, con una forma de tensor (frames, 543, 3) que cubre rostro (468 puntos), mano izquierda (21), pose (33) y mano derecha (21). El modelo fue fine-tuneado sobre 10 verbos de KArSL y posteriormente personalizado online con 42 muestras en directo de un unico usuario (version de cabeza live_v042.npz).

Es relevante como ejemplo de pipeline completo de vision por computador aplicada a lengua de signos: extraccion de landmarks con MediaPipe, clasificacion temporal en Keras y adaptacion online a un usuario concreto. Su alcance es muy limitado (10 signos, un usuario, tres signatarios de KArSL) y debe tratarse como prototipo de investigacion, no como sistema listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Clasificador temporal en Keras sobre landmarks de MediaPipe Holistic (no es un LLM; arquitectura interna exacta no disponible) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (secuencia de frames variable; forma de entrada (T, 543, 3)) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Lenguaje de signos arabe (KArSL); el modelo base se preentreno en ASL |
| Licencia | MIT |
| Formato de pesos | Keras H5 (model.weights.h5) y NPZ para la version de cabeza (live_v042.npz) |
| Libreria | mediapipe |
| Tamano del repositorio | 0.0 GB (segun Hugging Face) |
| Pipeline de Hugging Face | no disponible |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

El modelo se construye a partir de una solucion ganadora del concurso Google ISLR Kaggle 2023 (primer puesto, autor hoyso48, licencia MIT, 250 signos de ASL). Esa solucion se reconstruyo en Keras y sus pesos se copiaron desde el fichero TFLite publico, con una diferencia maxima de salida de 0.0019 sobre 20 videos. Sobre esa base se realizo un fine-tuning con 10 verbos de KArSL y, posteriormente, una actualizacion online de la ultima capa con 42 signos en directo de un unico usuario (version de cabeza live_v042.npz).

La entrada se obtiene con MediaPipe Holistic 0.10.21 (solutions.holistic, refine_face_landmarks=False, model_complexity=1, confianzas minimas 0.5). Cada video se convierte en un array (frames, 543, 3) con la distribucion face 468 | left hand 21 | pose 33 | right hand 21, con coordenadas x, y, z normalizadas y NaN cuando una parte no se detecta. Los frames no se espejan. El entrenamiento se realizo solo en CPU. En la model card se describe un protocolo de evaluacion en cuatro etapas (stage 3 = features congeladas del ensemble de Google mas una cabeza pequena; stage 4 = submodelo fine-tuneado), con una referencia BiLSTM previa que no se reentreno.

## Capacidades

- Clasificacion de 10 verbos de lenguaje de signos arabe: eat, drink, sleep, wake up, hear, silence, inhale, rise, descend y open.
- Procesamiento de secuencias de landmarks corporales y de manos extraidas con MediaPipe Holistic.
- Personalizacion online de la ultima capa con unas pocas muestras de un usuario concreto (42 signos en directo en la version live_v042.npz).
- No es un modelo generativo: no produce texto, no hace razonamiento, no soporta tool calling ni agentes.
- No tiene capacidades multilingues: solo lenguaje de signos arabe (KArSL) con 10 signos, aunque el preentrenamiento sea en ASL.
- No dispone de modo de vision generativo ni de audio; la vision se limita a la extraccion de landmarks previa con MediaPipe.

## Casos de uso

- Prototipo de reconocimiento de vocabulario cerrado en lengua de signos arabe: el modelo clasifica 10 verbos concretos a partir de landmarks extraidos con MediaPipe, util como base para demos academicas de reconocimiento aislado de signos.
- Investigacion en adaptacion online a usuario: la actualizacion de la ultima capa con 42 muestras en directo permite estudiar tecnicas de personalizacion con muy pocos datos, un problema habitual en lengua de signos por la variabilidad entre signatarios.
- Educacion y accesibilidad en entornos controlados: con 10 verbos (comer, beber, dormir, despertar, oir, silencio, inhalar, subir, bajar, abrir) se pueden construir ejercicios interactivos de vocabulario basico en lengua de signos arabe.
- Base para comparativas de arquitecturas: el repositorio incluye resultados de un protocolo con stage 3, stage 4 y una referencia BiLSTM, lo que permite reproducir y comparar enfoques de clasificacion temporal sobre KArSL.
- Benchmark de pipelines de landmarks: sirve para validar el flujo MediaPipe Holistic 0.10.21 -> array (T, 543, 3) -> clasificador Keras en entornos CPU, ya que todo el entrenamiento se hizo en CPU.
- Punto de partida para ampliar vocabulario: al estar bajo licencia MIT y con codigo de preprocesado y modelo incluido (preprocessing.py, model.py), puede reutilizarse como base para fine-tuning con mas signos o con otros usuarios.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre KArSL (10 verbos, 3 signatarios, 1487 videos). Stage 3 = features congeladas del ensemble de Google mas cabeza pequena; Stage 4 = submodelo fine-tuneado; BiLSTM = modelo de referencia anterior, no reentrenado.

| Protocolo | stage3_acc | stage4_acc | stage3_f1 | stage4_f1 | stage4_epochs | stage4_minutes | BiLSTM_reference |
|---|---|---|---|---|---|---|---|
| official | 94.17 +- 0.00 | 94.58 +- 0.59 | 94.02 +- 0.00 | 94.46 +- 0.61 | 21.7 | 24.2 | 96.11 +- 0.96 |
| LOSO_test01 | 68.40 +- 0.91 | 67.07 +- 0.09 | 66.81 +- 1.39 | 63.08 +- 0.23 | 25.0 | 22.3 | 63.67 |
| LOSO_test02 | 99.07 +- 0.09 | 99.21 +- 0.00 | 99.07 +- 0.09 | 99.21 +- 0.00 | 25.0 | 22.3 | 97.35 |
| LOSO_test03 | 97.72 +- 2.20 | 99.52 +- 0.10 | 97.38 +- 2.34 | 99.32 +- 0.13 | 25.0 | 21.9 | 94.55 |
| LOSO mean of 3 folds | 88.40 | 88.60 | no disponible | no disponible | no disponible | no disponible | 85.19 |

El modelo exportado (version de cabeza live_v042.npz) obtiene un 94.58 % en el split de test oficial de KArSL. En la sesion en directo con un usuario, la precision de test de KArSL se mantuvo entre el 93.33 % y el 94.58 %.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo se entreno solo en CPU y no se publican cifras de memoria.
- GPU recomendadas: no disponible; el entrenamiento se realizo integramente en CPU.
- Compatibilidad con GPU de consumo: no disponible; al ser un clasificador ligero sobre landmarks de MediaPipe, es previsible que funcione en CPU, pero no se documentan mediciones.
- Opciones de despliegue: ejecucion directa en Python con Keras y MediaPipe (build_slr_model('model.weights.h5') y predict(m, landmarks)); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles. Como referencia de coste de entrenamiento, stage 4 tarda entre 21.9 y 24.2 minutos en CPU segun el protocolo.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| slr-alpha-v1 | Clasificador de signos KArSL (10 verbos) | no disponible | Secuencia (T, 543, 3) | 94.58 % acc en test oficial KArSL | MIT | Hugging Face |
| BiLSTM_reference (referencia interna del mismo repo) | Clasificador temporal BiLSTM | no disponible | Secuencia de landmarks | 96.11 % acc en test oficial; 85.19 % media LOSO | no disponible | Referencia en la model card, no reentrenada |
| Solucion Google ISLR Kaggle 2023 (hoyso48) | Ensemble para ASL, 250 signos | no disponible | Secuencia de landmarks | 1er puesto del concurso (metrica exacta no disponible) | MIT | Publica (TFLite) |

No se dispone de comparativas con otros modelos de reconocimiento de lengua de signos arabe en la informacion proporcionada.

## Limitaciones y advertencias

- Alcance muy reducido: solo 10 verbos y un unico usuario en la personalizacion online; no es un modelo de lenguaje de signos general.
- Evaluacion con solo 3 signatarios de KArSL (1487 videos), lo que limita la generalizacion a otros signatarios.
- El modelo base se preentreno en ASL y se reutilizo para signos arabes, con el posible sesgo de dominio que ello implica.
- La precision en directo (69.0 % en el primer intento sobre 42 signos) no es una medida limpia: los signos se realizaron por bloques y la mayoria de errores fueron el primer signo de una palabra nueva predicho como la palabra anterior. Ademas, 'descend' y 'open' no se firmaron en directo.
- Solo se utiliza uno de los tres submodelos del ensemble original, lo que puede reducir el rendimiento frente al ensemble completo.
- Diferencia de version de MediaPipe: se uso 0.10.21 frente a la 0.9.0.1 empleada en los datos del concurso, lo que puede introducir desplazamientos en la distribucion de landmarks.
- Entrenamiento solo en CPU, sin datos de latencia, throughput ni requisitos de memoria publicados.
- Riesgo de alucinacion no aplica (no es generativo), pero si hay riesgo de falsos positivos al forzar la clasificacion entre las 10 clases cuando el signo realizado no pertenece a ninguna de ellas.
- Licencia MIT: permite uso comercial y modificacion, pero el modelo es experimental y no se ha validado en produccion.
- El repositorio aparece con 0.0 GB de tamano y 0 descargas, lo que sugiere que los pesos pueden no estar subidos o que el repo esta vacio en el momento de la consulta.

## Enlaces

- Hugging Face: https://huggingface.co/sara1234sabah/slr-alpha-v1
- Solucion de referencia Google ISLR Kaggle 2023 (hoyso48): no disponible como URL en la informacion proporcionada
- Paper o blog del autor: no disponible
- Repositorio de codigo adicional: no disponible (la model card menciona preprocessing.py y model.py dentro del propio repo)
