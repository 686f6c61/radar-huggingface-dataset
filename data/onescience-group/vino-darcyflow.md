# OneScience-Group/VINO-DarcyFlow

## Resumen

VINO-DarcyFlow es un paquete de reproduccion del experimento de flujo de Darcy en malla de 64 x 64 presentado en el articulo "Variational Physics-informed Neural Operator" (arXiv:2411.06587). No es un modelo de lenguaje: es un operador neuronal fisicamente informado que aprende a predecir el campo de presion a partir del campo de permeabilidad en una ecuacion en derivadas parciales (EDP) eliptica, usando un objetivo de energia variacional en lugar de etiquetas supervisadas para actualizar los pesos.

El modelo lo publica el grupo OneScience en Hugging Face y esta pensado como referencia reproducible para la comunidad de dinamica de fluidos computacional y operadores neuronales. Su interes reside en que demuestra el paradigma de entrenamiento sin etiquetas (physics-informed) aplicado a un problema clasico de medio poroso, con un error relativo L2 en test del 1,109766 % en el checkpoint incluido, frente al 0,93 % reportado en el articulo.

El repositorio contiene unicamente los pesos (`weight/best_model.pt`, epoca 435) y los scripts de inferencia, evaluacion y entrenamiento; el dataset original (`darcy2d_s64.pt`) debe descargarse aparte desde el directorio de los autores o desde ModelScope. El tamano del repo es de 0,0 GB, lo que sugiere pesos de pocos megabytes, coherente con un operador de baja capacidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Operador neuronal fisicamente informado (variational physics-informed neural operator) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (no es un modelo de lenguaje; entrada 64 x 64 de permeabilidad) |
| Tipos de cuantizacion | no disponible (pesos en PyTorch `.pt`, sin versiones GGUF/ONNX publicadas) |
| Idiomas soportados | en (documentacion); el modelo no procesa lenguaje |
| Licencia | other (licencia personalizada; consultar terminos del repo) |
| Formato de pesos | PyTorch serializado (`.pt`) |

## Arquitectura y entrenamiento

VINO-DarcyFlow implementa un operador neuronal que mapea el campo de permeabilidad de entrada a un campo de presion de salida sobre una malla de 64 x 64, resolviendo la ecuacion de Darcy. La innovacion central es el uso de un objetivo de energia variacional: la funcion de perdida se construye a partir del principio variacional de la EDP, de modo que las etiquetas de entrenamiento no se emplean para actualizar el modelo. Esto lo situa en la familia de metodos physics-informed, pero con formulacion variacional en lugar de perdida residual puntual.

El entrenamiento documentado comprende 500 epocas sobre una particion de 1000 muestras de entrenamiento y 100 de test (segun `config/config.yaml`). El checkpoint incluido corresponde a la epoca 435, con SHA256 `e9b47a201bc03cc9362b4803706b6529426b8fc889ce9f185b8fec52cf9c51f8`. No se detalla en la informacion disponible el numero de tokens (no aplica), la composicion del dataset mas alla de la fuente `darcy2d_s64.pt`, ni si hubo tecnicas de refinamiento posteriores.

## Capacidades

- Prediccion de campos de presion a partir de campos de permeabilidad en problemas de flujo de Darcy 2D sobre malla de 64 x 64.
- Aprendizaje sin etiquetas: el modelo se entrena con un objetivo de energia variacional derivado de la EDP, no con pares entrada-salida supervisados.
- Reproduccion de un experimento publicado, con scripts de inferencia (`scripts/inference.py`), evaluacion (`scripts/result.py`) y entrenamiento completo (`scripts/train.py`).
- Ejecucion en GPU y DCU para el reentrenamiento de 500 epocas.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision ni audio: es un modelo de EDP, no un modelo generativo de proposito general.
- Capacidades multilingues: no aplica; la documentacion esta en ingles y chino, pero el modelo no procesa texto.

## Casos de uso

- Validacion de solvers de flujo en medios porosos: usar el modelo como referencia rapida para comparar campos de presion frente a un solver numerico clasico en mallas 64 x 64, aprovechando su error L2 cercano al 1 %.
- Prototipado de operadores neuronales physics-informed: servir de base reproducible para investigadores que quieran extender el paradigma variacional a otras EDPs, reutilizando los scripts de entrenamiento y la configuracion 1000/100.
- Generacion de datos sinteticos de presion: dado un banco de permeabilidades, producir campos de presion aproximados para aumentar datasets de entrenamiento de otros modelos, con la cautela de que el error no es despreciable.
- Benchmarking de metodos sin etiquetas: comparar el rendimiento de VINO frente a PINNs clasicos o Fourier Neural Operators en el mismo problema de Darcy, usando la misma particion y metrica de L2 relativo.
- Educacion y docencia: ilustrar en un curso de ML cientifico como se formula una perdida variacional y como se evalua un operador neuronal con `scripts/result.py`.
- Reproducibilidad y auditoria: verificar el checkpoint publicado mediante su SHA256 y reproducir la curva de entrenamiento registrada en `results/`, util en revisiones de articulos o replicas.

## Benchmarks y rendimiento

| Metrica | VINO-DarcyFlow (checkpoint epoca 435) | Paper (arXiv:2411.06587) |
|---|---|---|
| Error relativo L2 medio en test | 1,109766 % | 0,93 % |

Nota: el mejor epoch se selecciono usando el mismo conjunto de test, por lo que el 1,109766 % no constituye una estimacion independiente. No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de lenguaje, que no aplican a este modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision; el repo ocupa 0,0 GB y los pesos son un unico `.pt`, por lo que cabe holgadamente en cualquier GPU consumer con 4 GB o mas.
- GPU recomendadas: cualquier GPU NVIDIA o DCU con soporte PyTorch; el entrenamiento de 500 epocas se documenta para GPU/DCU, sin modelo concreto especificado.
- Cabe en GPU consumer: si, previsiblemente en GTX 1650, RTX 3050, RTX 4060 y superiores, dado el reducido tamano del checkpoint.
- Opciones de despliegue: scripts Python nativos con PyTorch (`scripts/inference.py`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| VINO-DarcyFlow | Operador neuronal variacional | no disponible | malla 64 x 64 | L2 test 1,11 % (checkpoint), 0,93 % (paper) | other | Hugging Face, ModelScope (datos) |
| PINN clasico para Darcy | Red neuronal physics-informed | no disponible | malla 64 x 64 | no disponible | variable | multiple |
| Fourier Neural Operator (FNO) | Operador neuronal espectral | no disponible | malla 64 x 64 | no disponible | variable | multiple |

No se dispone en la informacion proporcionada de cifras comparativas de PINN o FNO sobre esta misma particion, por lo que la comparacion cuantitativa queda como no disponible.

## Limitaciones y advertencias

- El resultado de 1,109766 % se obtuvo seleccionando el mejor epoch sobre el mismo conjunto de test; no es una estimacion independiente y probablemente este optimista.
- El modelo esta especializado en un unico problema (Darcy 2D, malla 64 x 64) y no generaliza a otras EDPs, geometrias o resoluciones sin reentrenamiento.
- El dataset no se incluye en el repositorio de Hugging Face; hay que descargarlo de la fuente original o de ModelScope, y su licencia es independiente de la del modelo.
- Los pesos son PyTorch serializados (`.pt`); cargar datos serializados solo desde fuentes de confianza por riesgo de ejecucion de codigo.
- La licencia "other" exige revisar los terminos concretos antes de cualquier uso comercial; no se detalla si se permite uso comercial.
- No es un modelo de lenguaje: no debe evaluarse con benchmarks de texto ni usarse para tareas de NLP.
- El error L2 cercano al 1 % puede ser insuficiente para aplicaciones de ingenieria que requieran alta precision; conviene validar contra un solver numerico en el caso de uso concreto.
- No se documentan sesgos, riesgos de alucinacion ni limitaciones de idioma en el sentido habitual, al no tratarse de un modelo generativo de texto.

## Enlaces

- Hugging Face: https://huggingface.co/OneScience-Group/VINO-DarcyFlow
- Paper: https://arxiv.org/abs/2411.06587
- Datos originales (autores): https://seafile.cloud.uni-hannover.de/d/4341006631ab427b8270/
- Copia del dataset en ModelScope: https://www.modelscope.cn/datasets/OneScience/VINO-Darcy
