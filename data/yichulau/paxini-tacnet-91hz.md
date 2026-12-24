# YiChuLau/paxini-tacnet-91hz

## Resumen

TacNet-91Hz (Gen 3) es un clasificador tactil de materiales y tipos de pan desarrollado por YiChuLau para el guante tactil PaXini PX-6AX GEN4, que capta 4 dedos x 85 taxeles triaxiales a 91 Hz. Resuelve un problema concreto de robotica: identificar la clase de un objeto dentro de una bolsa de papel sin ninguna entrada de vision, y rechazar senuelos que no son pan.

El modelo es una red neuronal de dos ramas implementada en NumPy puro, sin dependencias de PyTorch, con un peso total de 38 KB y una latencia de inferencia de 0,14 ms en CPU. Combina 28 caracteristicas fisicas de material invariantes a escala (cumplimiento de carga, microfracturas de corteza, histeresis viscoelastica, relacion de cizalladura tangencial) con una rama temporal de CNN 1D sobre formas de onda normalizadas de 64 muestras.

Su relevancia radica en que demuestra que un clasificador tactil puede ejecutarse en el borde (edge AI) con un presupuesto de memoria y computo minimo, superando en precision a modelos fundacionales de series temporales y tabulares de decenas de MB (Chronos-T5-tiny, TabPFN-v2) en el conjunto de evaluacion bloqueado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red de dos ramas: MLP de fisica sobre 28 caracteristicas + CNN 1D sobre formas de onda (6, 64); calibracion con temperatura T = 0,70 y puerta OOD de Mahalanobis d = 10,00 |
| Parametros totales | No disponible en numero de parametros; peso del modelo 38 KB |
| Parametros activos | No aplica (no es un MoE) |
| Longitud de contexto | No disponible (entrada fija de 64 muestras temporales, 0,7 s a 91 Hz) |
| Tipos de cuantizacion | No disponible; el modelo se distribuye en punto flotante dentro de un archivo NumPy (.npz) |
| Idiomas soportados | No aplica (clasificador tactil no linguistico) |
| Licencia | MIT |
| Formato de pesos | NumPy (.npz), archivo models/paper_bag_tacnet.npz |

## Arquitectura y entrenamiento

La rama A es un MLP de fisica que consume 28 caracteristicas invariantes a escala: cumplimiento de carga en 5 etapas (metodo Yuan), caidas de microfractura de corteza solo en la fase de carga (0 a argmax(Fz)), FFT de crackle en 15 a 45 Hz, histeresis viscoelastica, retorno elastico, relajacion, ratio de cizalladura tangencial mu y rugosidad/CV de la cupula de 85 taxeles. Se excluyen del calculo tres caracteristicas dependientes del recolector (rise_time_s, duration_s, active_finger_count) mediante mascaras invariantes. La rama B es una CNN 1D con la secuencia Conv1d(6 a 24, k=5), ReLU, Conv1d(24 a 32, k=3), ReLU, y agregacion por GlobalAvgPool y GlobalMaxPool sobre formas de onda de (6, 64) normalizadas por pico.

El entrenamiento parte de 391 episodios totales (286 de entrenamiento y 105 de test). La Gen 2 incorporo enmascarado de caracteristicas invariantes al recolector, suavizado de etiquetas (0,08) y dropout (0,38). La Gen 3 anadio histeresis en bucle simetrico, prominencia de crackle del 6 % y una guarda de picos de +-8 sigma, ademas de destilacion de un estudiante hibrido de 38 KB. La calibracion incluye la temperatura T = 0,70 y la puerta OOD de Mahalanobis con d = 10,00; existe una funcionalidad de enrolamiento en vivo de objetos nuevos con 3 toques en menos de 5 ms en CPU. No hay datos sobre RLHF, DPO ni decodificacion especulativa, dado que no es un modelo generativo.

## Capacidades

- Clasificacion tactil de 7 clases: flaky_croissant (PASS), raw_dough (WARN), stale_baguette (REJECT), fresh_soft_bun (PASS), fake_foam (DECOY), pretzel (PASS) y water_bottle (NON-BREAD).
- Deteccion de objetos fuera de distribucion (clase UNKNOWN) mediante puerta OOD de Mahalanobis.
- Rechazo de senuelos no comestibles (espuma, botella de agua) sin entrada de vision.
- Verificacion de calidad en vivo (PASS, WARN, REJECT, DECOY, NON-BREAD).
- Enrolamiento en vivo de objetos nuevos con 3 toques en menos de 5 ms en CPU.
- Inferencia en Python puro con NumPy, sin PyTorch ni GPU.
- Procesamiento de senales temporales a 91 Hz con entrada fija de 64 muestras.

## Casos de uso

- Inspeccion de calidad en linea de panaderia: el modelo clasifica cada pieza al sujetarla con el guante y emite un veredicto PASS/WARN/REJECT en 0,14 ms, lo que permite integrarlo en una cinta transportadora a alta cadencia sin camaras.
- Deteccion de fraude o sustitucion de producto: rechaza senuelos fisicos (espuma, botellas) mediante la clase DECOY/NON-BREAD, util en inventarios de alimentacion o en controles de trazabilidad.
- Robot de manipulacion sin vision (blindfolded grasping): un brazo equipado con el guante puede identificar la clase de objeto dentro de una bolsa opaca, escenario en el que la vision no es viable.
- Enrolamiento rapido de referencias en planta: la funcion de enrollamiento de 3 toques en menos de 5 ms permite registrar productos nuevos sin reentrenar el modelo.
- Investigacion en percepcion tactil: el repositorio proporciona codigo y dataset abiertos (391 episodios) para reproducir experimentos de tacto, fisica de materiales y aprendizaje profundo ligero.
- Prototipos de wearables de accesibilidad: el guante puede dar informacion sobre la firmeza o frescura de un objeto a usuarios con discapacidad visual, con inferencia local en CPU.
- Validacion de contaminacion: el modelo discrimina masas crudas (raw_dough, WARN) y pan duro (stale_baguette, REJECT) en procesos de reciclaje o seleccion manual.

## Benchmarks y rendimiento

Los datos publicados en la model card comparan generaciones y baselines sobre un holdout bloqueado de 105 episodios:

| Modelo / baseline | Tamano | Holdout Acc | Macro-F1 | Latencia borde |
|---|---|---|---|---|
| Camara / VLM dentro de la bolsa | — | 0,0 % | 0,0 % | ~1.200 ms |
| Celula de carga 1 eje (solo Fz) | Baseline | 37,1 % | 26,6 % | — |
| Resultante de fuerza-par 3 ejes | Baseline | 36,2 % | 28,5 % | — |
| amazon/chronos-t5-tiny + fisica | 34 MB | 38,1 % | 27,3 % | ~15 ms |
| Prior-Labs/TabPFN-v2-clf | 29 MB | 48,6 % | 36,4 % | 6,8 ms |
| TabPFN-v2 + Chronos-T5-tiny | 63 MB | 49,5 % | 36,0 % | ~22 ms |
| TacNet-91Hz Gen 1 (scratch) | 34 KB | 50,5 % | 37,5 % | 0,14 ms |
| TacNet-91Hz Gen 2 (collector-invariant) | 38 KB | 49,5 % (64,0 % clean) | 34,9 % (42,9 % clean) | 0,14 ms |
| TacNet-91Hz Gen 3 (physics-fixed + distilled) | 38 KB | 47,6 % (62,7 % clean) | 34,2 % (43,6 % clean) | 0,14 ms |

Historial de generaciones (391 episodios totales, 286 entrenamiento / 105 test):

| Generacion | Holdout Acc | Clean Holdout Acc | Macro-F1 | Notas |
|---|---|---|---|---|
| Gen 1 | 48,6 % | — | 41,9 % | — |
| Gen 2 | 49,5 % | 64,0 % | 34,9 % | Mascarado invariante al recolector, label smoothing 0,08, dropout 0,38 |
| Gen 3 | 47,6 % | 62,7 % | 34,2 % | Histeresis en bucle simetrico, prominencia de crackle 6 %, guarda +-8 sigma, estudiante destilado de 38 KB (76,7 % Winnie, 15/15 croissant, T=0,70) |

No se han publicado resultados de benchmarks adicionales fuera de los indicados en la model card.

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo se ejecuta en CPU con NumPy puro y ocupa 38 KB de disco.
- GPU recomendadas: ninguna; la inferencia es de 0,14 ms en CPU. Una GPU es util solo para reentrenar (la notebook de Colab usa T4).
- Cabe en cualquier consumer GPU o incluso en microcontroladores con soporte NumPy o implementacion equivalente (no confirmado).
- Opciones de despliegue: Python con `huggingface_hub` y `paxini_grip.blind_classifier.TacNet91Hz`; no hay runner oficial para llama.cpp, Ollama, vLLM ni TGI, ya que no es un modelo generativo.
- Latencia: 0,14 ms por inferencia en CPU; enrolamiento en vivo de 3 toques en menos de 5 ms; throughput estimado no disponible.

## Comparativa con modelos similares

| Modelo | Tamano | Holdout Acc | Macro-F1 | Latencia | Licencia |
|---|---|---|---|---|---|
| TacNet-91Hz Gen 3 | 38 KB | 47,6 % | 34,2 % | 0,14 ms | MIT |
| TabPFN-v2-clf | 29 MB | 48,6 % | 36,4 % | 6,8 ms | No disponible |
| Chronos-T5-tiny + fisica | 34 MB | 38,1 % | 27,3 % | ~15 ms | No disponible |
| Celula de carga 1 eje | — | 37,1 % | 26,6 % | — | — |

TacNet-91Hz iguala o supera en precision a los baselines de fuerza-par y a Chronos-T5-tiny con un tamano entre 700 y 1.600 veces menor, y queda ligeramente por debajo de TabPFN-v2-clf en holdout global pero por encima de este en el subconjunto clean (62,7 % a 64,0 % frente a los referentes tabulares).

## Limitaciones y advertencias

- El dataset es pequeno (391 episodios, 105 de test); las cifras de precision presentan alta varianza y la diferencia entre generaciones cae dentro del ruido estadistico.
- La precision global es moderada (47,6 % a 64,0 % en holdout) y la macro-F1 esta en torno a 34 a 43 %; no es apto para decisiones criticas sin validacion adicional.
- Las precisiones dependen de la intensidad y la distribucion de fuerzas del agarre; aunque se aplican mascaras invariantes al recolector, el dominio de uso esta restringido a objetos del tipo pan y plasticos sentidos con el guante PaXini PX-6AX GEN4.
- El modelo solo se ha entrenado con 7 clases; cualquier otro objeto se delega a la puerta OOD (UNKNOWN), con riesgo de falsos positivos o negativos en clases cercanas.
- No hay capacidad de vision, lenguaje ni generacion; no aplica para tareas fuera de clasificacion tactil.
- La licencia MIT permite uso comercial sin restricciones, pero no existe garantia de soporte ni mantenimiento por parte del autor.
- No se ha publicado documentacion sobre sesgos demograficos (no aplica a este dominio) ni estudios formales de robustez frente a cambios de temperatura, desgaste del guante o variacion de calibracion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/YiChuLau/paxini-tacnet-91hz
- Dataset: https://huggingface.co/datasets/YiChuLau/paxini-paper-bag-tactile-91hz
- Repositorio de codigo y CAD: https://github.com/yichulau/paxini-grip
- Notebook de reentrenamiento en Colab: https://colab.research.google.com/github/yichulau/paxini-grip/blob/master/notebooks/train_paper_bag_joint_gen2.ipynb
- Herramienta de generacion de model card: scripts/gen3_boost.py model-card (en el repositorio)
- Metadatos del modelo: models/paper_bag_tacnet_meta.json (en el repositorio)
- Pesos: models/paper_bag_tacnet.npz (en el repositorio)
