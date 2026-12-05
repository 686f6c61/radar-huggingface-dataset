# OneScience-Group/RONOM

## Resumen

RONOM es un modelo de aprendizaje cientifico orientado a la resolucion de ecuaciones en derivadas parciales (PDE), concretamente a la generalizacion de entrada en la ecuacion de Burgers viscosa unidimensional. Lo desarrolla OneScience-Group como paquete reproducible del experimento descrito en el articulo arXiv:2507.12814. No es un modelo de lenguaje: combina un codificador convolucional de orden reducido, un Neural ODE en espacio latente y un decodificador, con integracion RK4 de paso fijo.

El modelo trabaja sobre mallas de 33 puntos espaciales y 11 puntos temporales, con cuatro canales latentes. Se entrena sobre 1.000 trayectorias simuladas de la ecuacion de Burgers (600 de entrenamiento, 200 de validacion y 200 de test) y su objetivo es predecir la evolucion temporal del campo a partir de una condicion de entrada, evaluando la capacidad de generalizacion ante condiciones no vistas.

Es relevante para investigadores en dinamica de fluidos computacional y surrogate modeling que necesiten un punto de partida reproducible y ligero (checkpoint de 0,0 GB, formato PyTorch) para experimentar con modelos de orden reducido combinados con Neural ODEs. El paquete incluye codigo, configuracion, scripts de entrenamiento, inferencia y visualizacion, resultados registrados y el checkpoint seleccionado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador convolucional de orden reducido + Neural ODE en espacio latente + decodificador (integracion RK4 de paso fijo) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana fija de 33 puntos espaciales x 11 puntos temporales |
| Tipos de cuantizacion | no disponible (checkpoint en precision nativa PyTorch) |
| Idiomas soportados | en (solo metadatos y documentacion; el modelo no procesa lenguaje) |
| Licencia | apache-2.0 |
| Formato de pesos | .pth (PyTorch, `weight/best_model.pth`) |

## Arquitectura y entrenamiento

RONOM sigue un esquema de modelado de orden reducido para PDEs: un codificador convolucional comprime el campo de entrada a un espacio latente de cuatro canales, un Neural ODE evoluciona ese estado latente en el tiempo mediante integracion RK4 de paso fijo y un decodificador reconstruye el campo fisico en la malla de salida. La configuracion del experimento fija 33 puntos espaciales, 11 puntos temporales y cuatro canales latentes.

El entrenamiento se realizo durante 5.000 epocas sobre las primeras 600 trayectorias del dataset Burgers.mat (1.000 trayectorias en total, formato float64, entrada [1000,1025] y salida [1000,101,1025]). Las 200 trayectorias siguientes se usaron para validacion y las 200 finales como test independiente. No se documenta en la informacion disponible el uso de RLHF, DPO ni tecnicas de alineacion, algo esperable al no tratarse de un modelo generativo de lenguaje.

## Capacidades

- Prediccion de la evolucion temporal de la ecuacion de Burgers viscosa 1D sobre una malla fija de 33 x 11 puntos.
- Generalizacion a condiciones de entrada no vistas dentro del regimen del experimento.
- Modelado de orden reducido en espacio latente con dinamica continua via Neural ODE.
- Integracion temporal determinista con RK4 de paso fijo.
- Entrenamiento e inferencia reproducibles mediante scripts incluidos (`scripts/train.py`, `scripts/inference.py`, `scripts/result.py`).
- Visualizacion de resultados y metricas registradas en `results/`.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues: no es un modelo de lenguaje.

## Casos de uso

- Investigacion en surrogate modeling de PDEs: usar el checkpoint y los scripts como linea base reproducible para comparar variantes de codificadores, dimensión latente o integradores temporales en la ecuacion de Burgers.
- Validacion de tecnicas de orden reducido: el paquete permite aislar el efecto del Neural ODE latente frente a alternativas como autoencoders puramente convolucionales o modelos puramente fisicos.
- Docencia y formacion: el experimento es lo bastante pequeno (33 x 11 puntos, 1.000 trayectorias) para ejecutarse en un nodo con GPU/DCU modesto y servir como ejemplo didactico de pipelines scientific machine learning.
- Reproducibilidad de articulos: el paquete incluye configuracion, resultados y checkpoint, lo que facilita verificar las cifras del articulo (RMSE de test 0,00170540 frente a 0,00134 reportado).
- Prototipado de control y asimilacion de datos: la dinamica latente aprendida puede emplearse como emulador rapido de la PDE en bucles de optimizacion o estimacion de estado donde una simulacion numerica completa seria demasiado costosa.
- Benchmarking de infraestructura cientifica: sirve para validar entornos PyTorch en clusters GPU/DCU y flujos de descarga de datasets via ModelScope antes de escalar a experimentos mayores.

## Benchmarks y rendimiento

| Metrica | RONOM (checkpoint publicado) | Articulo (tabla 1(a)) | Diferencia |
|---|---|---|---|
| RMSE medio en test | 0,00170540 | 0,00134 | +27,3% |
| Error L2 relativo medio | 0,00986709 | no disponible | no disponible |

No se han publicado en la informacion disponible resultados de benchmarks tipo MMLU, HumanEval o GSM8K, que no aplican a este modelo.

## Requisitos de hardware

- VRAM estimada: no disponible; el checkpoint ocupa 0,0 GB y la malla de entrada es de 33 x 11 puntos, por lo que la huella es muy reducida y probablemente inferior a 1 GB en inferencia.
- GPU recomendadas: cualquier GPU o DCU con soporte para la build de PyTorch utilizada; el autor menciona nodos GPU/DCU asignados para reentrenamiento, sin especificar modelos.
- Cabe en GPU de consumo: si, previsiblemente en cualquier GPU consumer moderna con PyTorch compatible, dado el tamano del modelo y de la malla.
- Opciones de despliegue: scripts PyTorch nativos (`scripts/inference.py`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos sobre modelos comparables de surrogate modeling de PDEs (parametros, contexto, rendimiento o licencia) para construir una comparativa fiable. Se indica por tanto: no disponible.

## Limitaciones y advertencias

- Ambito restringido: solo resuelve la ecuacion de Burgers viscosa 1D en la configuracion del experimento (33 puntos espaciales, 11 temporales); no es un solver general de PDEs.
- Rendimiento inferior al del articulo: el RMSE de test es un 27,3% superior al reportado (0,00170540 frente a 0,00134), por lo que debe tomarse como reproduccion aproximada y no como cifra de referencia.
- Variabilidad entre ejecuciones: el autor advierte que el checkpoint procede de una ejecucion concreta y otra ejecucion puede diferir.
- Dependencia de dataset externo: la inferencia y el reentrenamiento requieren descargar Burgers.mat desde ModelScope o Zenodo; el repositorio de Hugging Face no incluye los datos.
- Licencia: el codigo y el modelo usan apache-2.0, pero los terminos de redistribucion del dataset no deben inferirse de la licencia del codigo.
- Sin soporte de lenguaje: no debe emplearse para tareas de NLP, agentes, tool calling ni generacion de texto.
- Sin documentacion sobre sesgos, alucinacion o robustez fuera del regimen de entrenamiento; la extrapolacion a condiciones fisicas distintas de las del dataset no esta validada en la informacion disponible.
- Los scripts Slurm especificos del cluster original requieren adaptacion fuera de el.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OneScience-Group/RONOM
- Articulo: https://arxiv.org/abs/2507.12814
- Dataset en ModelScope: https://www.modelscope.cn/datasets/OneScience/RONOM-Burgers
- Dataset original en Zenodo: https://zenodo.org/records/21451819
