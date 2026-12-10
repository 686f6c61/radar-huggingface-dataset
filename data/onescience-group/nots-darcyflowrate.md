# OneScience-Group/NOTS-DarcyFlowRate

## Resumen

NOTS-DarcyFlowRate es un paquete de reproduccion experimental publicado por OneScience-Group que implementa el experimento de caudales de Darcy descrito en el articulo "Thompson Sampling in Function Spaces via Neural Operators" (arXiv:2506.21894). No se trata de un modelo de lenguaje, sino de un operador neuronal (neural operator) entrenado como sustituto (surrogate) de un solver de flujo en medios porosos: recibe un campo de permeabilidad en rejilla de 16x16 y predice el campo de presion correspondiente, que despues se utiliza para seleccionar secuencialmente puntos de evaluacion mediante muestreo de Thompson con un objetivo de flujo total negativo.

El interes del artefacto es doble. Por un lado, documenta de forma transparente un intento de reproduccion con resultados divergentes respecto al articulo original: el regret medio final obtenido es 0.289031 +/- 0.016963 frente al 0.012 +/- 0.001 reportado en la tabla 1 del paper, y el error relativo L2 medio del campo de presion en test es 0.339917. Por otro lado, sirve como ejemplo de empaquetado reproducible de experimentos de operadores neuronales, incluyendo hashes SHA256 de los checkpoints, scripts de entrenamiento e inferencia y separacion explicita entre datos, pesos y metricas.

El modelo se distribuye como un checkpoint PyTorch (`weight/best_model.pt`) acompanado de scripts, no como pesos en formato safetensors ni GGUF, y no esta pensado para inferencia de texto ni para tareas generativas. Su alcance es acotado: inferencia sustituta de Darcy sobre rejillas 16x16 y estudio de optimizacion secuencial con operadores neuronales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Operador neuronal (neural operator) para mapeo campo de permeabilidad a campo de presion; variante FNO segun el tag `nots_darcy_fno`; detalles de capas no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada fija de rejilla 16x16 |
| Tipos de cuantizacion | no disponible; checkpoint en punto flotante PyTorch (`.pt`) |
| Idiomas soportados | en (solo documentacion; el modelo no procesa lenguaje) |
| Licencia | other (licencia personalizada; ver limitaciones) |
| Formato de pesos | PyTorch (`weight/best_model.pt`); no se ofrece safetensors ni GGUF |

## Arquitectura y entrenamiento

La model card identifica el artefacto con el tag `nots_darcy_fno`, lo que apunta a un operador neuronal de tipo Fourier (FNO) que aprende un mapeo entre funciones definidas sobre una rejilla 16x16: de permeabilidad a presion. El modelo se entrena de forma supervisada sobre pares de tensores Darcy, con 1.000 pares de entrenamiento (`darcy_train_16.pt`) y 50 pares de test (`darcy_test_16.pt`), procedentes del repositorio de los autores de NOTS y originalmente de NeuralOperator bajo licencia MIT. No se especifican en la informacion disponible el numero de capas, modos espectrales, canales ocultos ni el numero de tokens o muestras de entrenamiento mas alla de los pares citados.

El paquete reproduce el protocolo de muestreo de Thompson en espacios de funciones: diez semillas independientes con 300 consultas cada una, ejecutadas en un nodo DCU con PyTorch. El checkpoint publicado modifica unicamente la huella de configuracion para hacer portables las rutas de datos y salida; los tensores de parametros son identicos a la ejecucion original (SHA256 original `2cf139f9cf75a01064fe54b5e8ba0d4e58a4b76a39aa7cf924320acbee4336b2`, publicado `dac0b15574242acabd25d5bc52b7a415ec72e1d55411433402affe61876131f7`). No se documentan innovaciones adicionales como decodificacion especulativa, atencion lineal ni mecanismos hibridos, porque el modelo no es un transformer de lenguaje.

## Capacidades

- Prediccion de campos de presion sobre rejillas de permeabilidad de 16x16 como sustituto de simulacion de flujo de Darcy.
- Evaluacion de objetivos de flujo total (negativo) para seleccion secuencial de puntos.
- Soporte del protocolo de muestreo de Thompson en espacios de funciones mediante operadores neuronales, segun el articulo de referencia.
- Ejecucion de pipelines de entrenamiento e inferencia con scripts incluidos (`scripts/train.py`, `scripts/inference.py`, `scripts/result.py`).
- Calculo de regret acumulado y metricas de error relativo L2 sobre el conjunto de test.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso en lenguaje, vision, audio ni generacion de texto.
- Capacidades multilingues: no aplica; el modelo no procesa lenguaje natural.

## Casos de uso

- Estudio de reproduccion de resultados: comparar el regret obtenido (0.289031 +/- 0.016963) con el del paper (0.012 +/- 0.001) para analizar discrepancias en protocolos de muestreo de Thompson con operadores neuronales.
- Benchmark de operadores neuronales: usar el checkpoint como referencia de error relativo L2 (0.339917) en tareas de regresion campo a campo sobre rejillas 16x16.
- Docencia e investigacion en optimizacion bayesiana en espacios de funciones: el paquete incluye datos, scripts y metricas para reproducir el flujo completo en un nodo GPU/DCU.
- Prototipado de sustitutos de simuladores de flujo: integrar el operador como aproximacion rapida del solver de Darcy en bucles de optimizacion donde la evaluacion exacta es costosa.
- Validacion de pipelines de entrenamiento reproducibles: los hashes SHA256 y la separacion entre checkpoint original y publicado permiten auditar la integridad del experimento.
- Base para extensiones a rejillas de mayor resolucion: el codigo y los datos 16x16 sirven de punto de partida para escalar el operador a mallas mas finas en estudios de medios porosos.

## Benchmarks y rendimiento

| Metrica | Resultado reproducido | Resultado del paper (tabla 1) |
|---|---|---|
| Regret medio final (10 ensayos, 300 consultas) | 0.289031 +/- 0.016963 | 0.012 +/- 0.001 |
| Error relativo L2 medio del campo de presion en test | 0.339917 | no disponible |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni benchmarks de lenguaje, ya que el modelo no es un modelo de lenguaje. La model card advierte explicitamente que el paquete es un intento de reproduccion documentado y no una afirmacion de precision equivalente al paper.

## Requisitos de hardware

- VRAM estimada: no disponible; el tamano del repositorio es de 0.0 GB y no se publican recuentos de parametros, por lo que no puede estimarse con rigor.
- GPU recomendadas: la ejecucion formal se realizo en un nodo DCU con PyTorch; no se especifican modelos concretos de GPU (A100, H100, RTX 4090) en la informacion disponible.
- GPU de consumo: no se confirma compatibilidad; la model card indica que no se reclama la ejecucion completa del pipeline en CPU.
- Opciones de despliegue: scripts PyTorch incluidos en el paquete; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NOTS-DarcyFlowRate | Operador neuronal (FNO) para Darcy 16x16 | no disponible | rejilla 16x16 | other | Hugging Face (28 descargas) |
| Implementacion original NOTS (csiro-funml/nots) | Operadores neuronales para muestreo de Thompson | no disponible | rejilla 16x16 | no disponible | GitHub |
| NeuralOperator (referencia de datos) | Libreria de operadores neuronales | no disponible | variable | MIT (datos) | GitHub |

No se dispone de datos de rendimiento comparables entre estas implementaciones en la informacion proporcionada; la unica comparacion cuantitativa posible es la del regret frente al paper original, ya recogida en la seccion de benchmarks.

## Limitaciones y advertencias

- Divergencia sustancial respecto al paper: el regret reproducido es aproximadamente 24 veces mayor que el reportado, lo que cuestiona el uso del checkpoint como referencia de precision.
- Error relativo L2 de 0.339917 en test, elevado para un sustituto de simulacion; no apto para aplicaciones de ingenieria que requieran alta fidelidad.
- Ambito muy restringido: solo rejillas 16x16 y flujo de Darcy; no generaliza a otras fisicas ni resoluciones sin reentrenamiento.
- No es un modelo de lenguaje: no admite prompts, tool calling, agentes ni generacion de texto; cualquier uso en esos terminos seria un error de aplicacion.
- Licencia "other" sin texto completo en la informacion disponible; es imprescindible revisar los terminos antes de cualquier uso comercial.
- El dataset no se aloja en Hugging Face; debe descargarse de ModelScope, lo que anade una dependencia externa al flujo de reproduccion.
- La ejecucion completa no esta validada en CPU; requiere nodo GPU/DCU asignado.
- El checkpoint publicado difiere del original solo en la huella de configuracion, pero las metricas archivadas corresponden al hash original; es necesario regenerar las metricas para el checkpoint publicado.
- Riesgo de alucinacion: no aplica en el sentido de lenguaje, pero si existe riesgo de extrapolacion incorrecta fuera de la distribucion de los 1.000 pares de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OneScience-Group/NOTS-DarcyFlowRate
- Paper: https://arxiv.org/abs/2506.21894
- Dataset en ModelScope: https://www.modelscope.cn/datasets/OneScience/NOTS-Darcy-16
- Repositorio de datos de los autores NOTS: https://github.com/csiro-funml/nots/tree/main/data
- Repositorio principal OneScience en GitHub: https://github.com/onescience-ai/OneScience
- Repositorio OneSkills en GitHub: https://github.com/onescience-ai/oneskills
- Repositorio principal OneScience en Gitee: https://gitee.com/onescience-ai/onescience
- Repositorio OneSkills en Gitee: https://gitee.com/onescience-ai/oneskills
