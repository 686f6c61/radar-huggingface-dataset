# RCaz/glacier-msg-short

## Resumen

GLACIER es un modelo de aprendizaje profundo para la prediccion de espectros de masas en tandem (MS/MS) a partir de la estructura molecular. Lo desarrolla el grupo de investigacion de Connor Coley (MIT, repositorio `coleygroup/ms-pred`), y este checkpoint concreto (`RCaz/glacier-msg-short`) es una reproduccion a escala de "smoke test" entrenada durante solo 2 epocas sobre el split de simulacion de MassSpecGym, no el modelo completo del articulo. El problema que aborda es central en proteomica y metabolomica: dado un compuesto quimico, predecir su espectro de fragmentacion para permitir la anotacion y el re-ranking de candidatos en busquedas de libreria.

La arquitectura combina un backbone Graphormer de 5 capas y 256 dimensiones ocultas sobre el grafo molecular, un detector de fragmentos estilo DETR con puntos de ruptura y seleccion top-k mediante LinSATNet, y un decodificador de intensidades con atencion enmascarada de 4 capas sobre 150.000 bins con resolucion de 0,01 Da. El modelo predice directamente la intensidad de cada pico del espectro, supervisado por la similitud coseno espectral tipo MAGMa mas una perdida de fragmentos.

Es relevante ahora porque MassSpecGym se ha consolidado como benchmark de referencia para prediccion de espectros y re-ranking, y este checkpoint demuestra que el pipeline completo (preprocesado, entrenamiento y prediccion) es reproducible en hardware modesto (una unica A10G de 24 GB). No obstante, sus resultados estan muy por debajo del modelo del articulo: similitud coseno media de 0,209 frente a los modelos completos, que alcanzan un Top-1 de retrieval del 69,7-70,0 % en MassSpecGym.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Graphormer (5 capas, hidden 256) + detector de fragmentos DETR con LinSATNet top-k + decodificador de intensidades con atencion enmascarada (4 capas) sobre 150.000 bins a 0,01 Da |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (no es un modelo de lenguaje; la entrada es un grafo molecular) |
| Tipos de cuantizacion | no disponible (checkpoint PyTorch Lightning en precision de entrenamiento) |
| Idiomas soportados | no aplica (modelo cientifico, sin capacidades linguisticas) |
| Licencia | MIT |
| Formato de pesos | PyTorch Lightning checkpoint (`best.ckpt`) |

## Arquitectura y entrenamiento

El modelo sigue la configuracion `configs/glacier/joint_train_msg.yaml` del repositorio `ms-pred`. El backbone Graphormer procesa el grafo molecular y genera representaciones de atomos y enlaces; sobre ellas, un detector de fragmentos de inspiracion DETR identifica puntos de ruptura y selecciona las k fragmentaciones mas probables mediante LinSATNet; finalmente, un decodificador de atencion enmascarada de 4 capas distribuye la intensidad sobre 150.000 bins espectrales con resolucion de 0,01 Da. La funcion de perdida combina una perdida de intensidad supervisada por similitud MAGMa y una perdida de fragmentos, con un esquema de calentamiento y decaimiento del peso MAGMa (warmup de 2.500 pasos, multiplicacion por 0,9 cada 2.500 pasos).

El entrenamiento se realizo sobre el dataset `RCaz/glacier-msg-preproc`, con 118.776 espectros ([M+H]+, Orbitrap/QTOF) y el split oficial por folds. Se uso una unica GPU A10G de 24 GB, batch de 32, learning rate 4e-4 con decaimiento 0,9, warmup de 2.000 pasos y semilla 1, completando unas 6.200 iteraciones en 34 minutos a ~3,05 iteraciones por segundo, con un pico de 11,2 GB de VRAM. El articulo original entrena 200 epocas con parada temprana a partir de la 20; este checkpoint solo cubre 2 epocas, por lo que no reproduce los resultados del paper.

## Capacidades

- Prediccion de espectros MS/MS de fragmentacion a partir de la estructura molecular (grafo).
- Generacion de intensidades por bin espectral (150.000 bins a 0,01 Da) y de fragmentos con sus puntos de ruptura.
- Salida en formato de espectro binarizado (`--binned-out`) apta para comparacion por similitud coseno.
- Soporte de evaluacion sobre el split de test de MassSpecGym (`--subset-datasets test_only`).
- Integracion con el pipeline `ms-pred` para prediccion por lotes.
- No dispone de tool calling, agentes, capacidades multilingues ni generacion de texto: es un modelo cientifico especializado.

## Casos de uso

- Re-ranking de candidatos en busqueda de libreria: dado un espectro experimental y una lista de estructuras candidatas, GLACIER predice el espectro de cada una y permite reordenar por similitud coseno. Es el uso principal del modelo en MassSpecGym, aunque este checkpoint de 2 epocas no alcanza la calidad del modelo completo.
- Anotacion de compuestos desconocidos en metabolomica: prediccion de espectros para estructuras propuestas por un generador de candidatos, como paso previo a la validacion experimental.
- Validacion de pipelines de preprocesado: el checkpoint sirve para comprobar de extremo a extremo que el preprocesado, el entrenamiento y la prediccion funcionan antes de lanzar entrenamientos largos.
- Reproduccion de experimentos: al incluir `args.yaml` y `joint_train.log`, permite auditar la invocacion exacta y comparar contra nuevas configuraciones.
- Docencia y demostracion: el Space `RCaz/glacier-msg-demo` permite explorar 60 moleculas del fold de test con espectros reales y predichos lado a lado.
- Punto de partida para fine-tuning: el boton "Continue training" de la model card sugiere reanudar el entrenamiento hacia el calendario completo del articulo (200 epocas).
- Pruebas de infraestructura en hardware modesto: con 11,2 GB de pico en una A10G, sirve para dimensionar recursos antes de escalar.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| val_loss (epoca 0 → 1) | 0,617 → 0,564 |
| test_loss | 0,5655 |
| Similitud coseno espectral media en test (n=9.937) | 0,209 |
| Top-1 retrieval en MassSpecGym | no disponible para este checkpoint (el articulo reporta 69,7-70,0 % para el modelo completo) |

No se han publicado resultados de benchmarks completos de este checkpoint en la informacion disponible; los valores anteriores son de escala "smoke" y no comparables con el modelo del articulo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el entrenamiento uso un pico de 11,2 GB en una A10G de 24 GB, por lo que la inferencia cabe holgadamente en GPUs de 16 GB o mas.
- GPU recomendadas: A10G (usada en el entrenamiento), A100, H100 para lotes grandes; RTX 4090 y RTX 3090 son suficientes para inferencia.
- Cabe en GPU de consumo: si, previsiblemente en RTX 3090, RTX 4090 y GPUs con 16 GB o mas; no confirmado para 8-12 GB.
- Opciones de despliegue: scripts de `ms-pred` (`src/ms_pred/glacier/predict_inten_joint.py`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: ~3,05 iteraciones por segundo en entrenamiento con batch 32 en A10G; no se reporta latencia de inferencia.

## Comparativa con modelos similares

| Modelo | Tipo | Entrenamiento | Similitud coseno test | Top-1 retrieval | Licencia |
|---|---|---|---|---|---|
| GLACIER (este checkpoint) | Graphormer + DETR + decodificador | 2 epocas | 0,209 | no disponible | MIT |
| GLACIER (paper, modelo completo) | Graphormer + DETR + decodificador | 200 epocas con parada temprana | no disponible en la informacion | 69,7-70,0 % | MIT (codigo) |
| Otras alternativas (p. ej. ICEBERG, MassFormer) | no disponible en la informacion | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la informacion proporcionada para una comparativa cuantitativa con modelos de la misma categoria distintos de GLACIER.

## Limitaciones y advertencias

- Checkpoint de "smoke test": entrenado solo 2 epocas, no reproduce los resultados del articulo y no debe usarse en produccion cientifica.
- Similitud coseno media de 0,209, muy inferior a la de los modelos completos; el propio autor lo advierte.
- Entrenado unicamente sobre espectros [M+H]+ de Orbitrap/QTOF; puede degradarse en otros modos de ionizacion o instrumentos.
- No es un modelo de lenguaje: no genera texto, no soporta tool calling ni agentes, y no tiene capacidades multilingues.
- Riesgo de sobreajuste limitado por el corto entrenamiento, pero tambien de infraajuste severo; las predicciones son de baja fidelidad.
- Licencia MIT, permisiva para uso comercial, pero la calidad del checkpoint hace desaconsejable ese uso sin reentrenamiento.
- Depende del pipeline `ms-pred` y del dataset `RCaz/glacier-msg-preproc` para funcionar; no es autonomo.
- No se han publicado evaluaciones de sesgo ni de robustez fuera del split de test de MassSpecGym.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RCaz/glacier-msg-short
- Dataset de preprocesado: https://huggingface.co/datasets/glacier-msg-preproc
- Demo (Space): https://huggingface.co/spaces/RCaz/glacier-msg-demo
- Articulo: https://arxiv.org/abs/2606.29161
- Codigo: https://github.com/coleygroup/ms-pred
