# OneScience-Group/SirenFNO

## Resumen

SirenFNO es un operador neuronal (neural operator) desarrollado por OneScience-Group que resuelve la ecuacion de Darcy bidimensional en mallas de 32x32. El modelo aprende un mapeo directo entre el campo de permeabilidad (entrada) y el campo de presion (salida), lo que lo convierte en un surrogate fisico para simulacion de flujo en medios porosos. No es un modelo de lenguaje: es un modelo cientifico de proposito especifico entrenado para aproximar la solucion de una EDP.

La arquitectura combina una representacion de Fourier neuronal con activaciones sinusoidales (SIREN), con cuatro bloques espectrales y anchura de 32 canales. Se entreno durante 500 epocas sobre 1.000 muestras del dataset de Darcy 32x32 publicado por el equipo NeuralOperator en Zenodo. El checkpoint alcanza un error relativo L2 medio por muestra de 0,04524468 sobre 200 campos de test, frente al 0,0351 reportado en el paper original, lo que supone una desviacion de aproximadamente el 28,9%.

Su relevancia es metodologica: reproduce el experimento de la tabla 2 del paper SirenFNO (IJCAI 2026) y publica pesos, scripts de inferencia y de entrenamiento bajo licencia Apache 2.0. Resulta util para investigadores que quieran validar la reproducibilidad de operadores neuronales espectrales o reutilizar el pipeline con el paquete `onescience`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Operador neuronal espectral con activaciones SIREN (FNO + SIREN), 4 bloques espectrales |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de EDP, no de secuencias) |
| Tipos de cuantizacion | no disponible (pesos en precision nativa float32/PyTorch) |
| Idiomas soportados | no aplica (modelo numerico, no linguistico) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`.pth`, checkpoint `weight/best_model.pth`) |

## Arquitectura y entrenamiento

SirenFNO es un operador neuronal de Fourier con activaciones sinusoidales. El modelo procesa el campo de entrada (permeabilidad en malla 32x32) mediante cuatro bloques espectrales de anchura 32, aplicando transformadas de Fourier para capturar modos de baja y alta frecuencia y combinando con una rama local. La incorporacion de activaciones SIREN (seno) busca mejorar la representacion de funciones de alta frecuencia, un punto debil clasico de los FNO estandar. El modelo mapea directamente permeabilidad a presion, sin bucle iterativo de solver.

El entrenamiento se realizo durante 500 epocas sobre 1.000 muestras del dataset de Darcy 32x32. Los tensores originales proceden del equipo NeuralOperator (Zenodo, registro 12784353) y estan replicados en el dataset ModelScope `OneScience/SirenFNO-Darcy32`. Los ficheros contienen tensores float32 `x` (permeabilidad) e `y` (presion) en rejilla 32x32. No se documenta el numero de tokens (no aplica), la composicion exacta del dataset mas alla de las 1.000 muestras de entrenamiento, ni si hubo ajuste fino adicional. La model card advierte que la definicion de la funcion de perdida y algunos detalles de implementacion no especificados pueden diferir del paper, por lo que la comparacion con el resultado publicado no es estrictamente equivalente.

## Capacidades

- Aproximacion de la solucion de la ecuacion de Darcy 2D en mallas de 32x32: mapea permeabilidad a presion en una unica pasada.
- Surrogate fisico para simulacion de flujo en medios porosos, sin resolver la EDP numericamente.
- Inferencia sobre lotes de campos de entrada mediante `scripts/inference.py`, con verificacion de hash SHA256 de los datos contra el checkpoint.
- Entrenamiento reproducible desde cero con `scripts/train.py` (500 epocas, configuracion YAML).
- Generacion de informes y graficas de resultados con `scripts/result.py` (Matplotlib).
- Soporte de ejecucion en GPU y en aceleradores DCU mediante los extras `onescience[cfd-gpu]` y `onescience[cfd-dcu]`.
- No soporta tool calling, agentes, razonamiento multi-paso, vision, audio ni capacidades multilingues: es un modelo numerico de proposito especifico.

## Casos de uso

- Validacion de reproducibilidad en investigacion: cargar el checkpoint y comparar el error L2 con el reportado en el paper SirenFNO (0,0351) para evaluar la sensibilidad a la definicion de perdida y a detalles de implementacion.
- Prototipado de surrogates para Darcy flow: usar el modelo como linea base al desarrollar operadores neuronales mas grandes o con mayor resolucion antes de escalar el entrenamiento.
- Generacion rapida de campos de presion en estudios de sensibilidad: dado un lote de campos de permeabilidad sinteticos, obtener presiones aproximadas en una pasada para explorar el espacio de parametros.
- Docencia y formacion en operadores neuronales: el pipeline completo (datos, config, entrenamiento, inferencia y evaluacion) sirve como ejemplo didactico de FNO con activaciones SIREN.
- Benchmark interno de infraestructura: medir throughput y latencia de inferencia en GPU o DCU con un modelo pequeno y bien acotado antes de desplegar modelos cientificos mayores.
- Integracion en pipelines de simulacion cientifica: sustituir el solver numerico de Darcy en bucles de optimizacion o diseno inverso donde se requieren muchas evaluaciones rapidas y se tolera un error relativo L2 en torno al 4,5%.
- Comparacion de arquitecturas: usar el checkpoint como referencia fija para contrastar variantes de FNO, PINN u otros surrogates sobre el mismo dataset de Darcy 32x32.

## Benchmarks y rendimiento

| Metrica | SirenFNO (este checkpoint) | SirenFNO (paper, tabla 2) | Desviacion |
|---|---|---|---|
| Error relativo L2 medio por muestra (200 campos de test) | 0,04524468 | 0,0351 | +28,9% aproximadamente |

No se han publicado en la informacion disponible otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) porque no aplican a este tipo de modelo. No se dispone de datos de latencia ni throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo es pequeno (4 bloques espectrales de anchura 32, repositorio de 0,0 GB), por lo que cabe holgadamente en cualquier GPU consumer moderna.
- GPU recomendadas: cualquier GPU con soporte PyTorch; la model card menciona GPU y aceleradores DCU. No se especifican modelos concretos (A100, H100, RTX 4090).
- Cabe en GPU consumer: si, dado el tamano reducido del checkpoint y de la malla 32x32; no se detalla la VRAM exacta.
- Opciones de despliegue: scripts propios de PyTorch (`scripts/inference.py`, `scripts/result.py`, `scripts/train.py`) con el paquete `onescience[cfd-gpu]` o `onescience[cfd-dcu]`, PyYAML y Matplotlib. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput estimados: no disponibles.
- Entorno: Python 3.11; en cluster, ejecutar el calculo en un nodo con acelerador asignado.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / malla | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| SirenFNO (este) | FNO + SIREN | no disponible | 32x32 | L2 rel. 0,0452 (checkpoint) / 0,0351 (paper) | Apache 2.0 | Hugging Face |
| FNO estandar (NeuralOperator) | Operador de Fourier | no disponible | 32x32 (mismo dataset) | no disponible en esta informacion | no disponible | Zenodo / repositorio NeuralOperator |
| Otros surrogates de Darcy 32x32 | PINN, DeepONet, etc. | no disponible | 32x32 | no disponible en esta informacion | no disponible | no disponible |

No se dispone de datos comparativos de rendimiento de alternativas en la informacion proporcionada; la comparacion con FNO estandar u otros surrogates requeriria ejecutar los mismos 200 campos de test bajo la misma metrica.

## Limitaciones y advertencias

- Ambito muy restringido: solo resuelve Darcy flow 2D en mallas de 32x32; no generaliza a otras EDP, geometrias ni resoluciones sin reentrenamiento.
- Brecha de reproducibilidad: el error L2 del checkpoint (0,0452) es aproximadamente un 28,9% superior al del paper (0,0351); la model card atribuye la diferencia a posibles discrepancias en la definicion de perdida y en detalles de implementacion no especificados.
- Dataset pequeno: entrenamiento con solo 1.000 muestras y 500 epocas, lo que limita la robustez fuera de la distribucion de los datos de Darcy 32x32.
- Sin datos de sesgo linguistico ni de alucinacion porque no es un modelo de lenguaje; el riesgo analogo es la extrapolacion incorrecta a campos de permeabilidad fuera del regimen de entrenamiento.
- Licencia Apache 2.0 para el codigo y los pesos, pero la model card advierte que los terminos de uso y redistribucion del dataset original deben consultarse en la fuente Zenodo.
- El repositorio no incluye los ficheros de datos; es necesario descargarlos por separado desde ModelScope o Zenodo.
- La inferencia verifica el hash SHA256 de los datos contra el checkpoint, lo que puede requerir ajustes si se usan datos distintos de los publicados.
- No hay informacion sobre cuantizacion, latencia ni throughput, por lo que no se puede garantizar un rendimiento de produccion concreto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OneScience-Group/SirenFNO
- Paper SirenFNO (IJCAI 2026): https://ijcai.org/proceedings/2026/0535.pdf
- Dataset original Darcy 32x32 (NeuralOperator, Zenodo): https://zenodo.org/records/12784353
- Dataset espejo en ModelScope: https://www.modelscope.cn/datasets/OneScience/SirenFNO-Darcy32
