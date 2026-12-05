# OneScience-Group/vRBA

## Resumen

vRBA (variational residual-based attention) es un paquete de codigo y pesos que reproduce el experimento de aprendizaje de operadores para dinamica de burbujas presentado en un articulo cientifico publicado en Nature. No es un modelo de lenguaje: es un modelo neuronal de operadores fisicos que aprende a predecir la evolucion de presion y radio de una burbuja a partir de senales de sensores. Lo desarrolla OneScience-Group y se distribuye bajo licencia Apache 2.0 con pesos en formato PyTorch (.pth).

El modelo combina una representacion latente de 100 dimensiones con atencion basada en residuos variacionales (vRBA), aplicada sobre 200 sensores de entrada, anchura 100 y cuatro capas ocultas. Resuelve el problema de aproximar el operador que mapea condiciones iniciales y forzamientos a la respuesta dinamica de la burbuja, un caso de estudio clasico en PINNs y aprendizaje de operadores.

Es relevante ahora porque proporciona una reproduccion completa y verificable de un experimento publicado, con codigo de entrenamiento, inferencia, visualizacion, configuracion, resultados y checkpoint seleccionado. Su utilidad principal es como referencia reproducible en aprendizaje cientifico automatico (SciML), no como modelo generativo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de operadores con atencion basada en residuos variacionales (vRBA); 4 capas ocultas, anchura 100, latente de 100 dimensiones |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada de 200 sensores y 1.000 pasos temporales |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (documentacion); el modelo no procesa lenguaje |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch checkpoint (`weight/best_model.pth`) |

## Arquitectura y entrenamiento

El modelo es una red neuronal de operadores que procesa 200 senales de sensores y produce una representacion latente de 100 dimensiones mediante cuatro capas ocultas de anchura 100. La innovacion principal es la atencion basada en residuos variacionales (vRBA), que pondera las contribuciones de los residuos fisicos durante el aprendizaje, en la linea de las PINNs (physics-informed neural networks) y del aprendizaje de operadores.

El entrenamiento completo abarco 10.000 epocas y 160.000 actualizaciones del optimizador, sin parada temprana; el mejor checkpoint se selecciono en la epoca 9.971. Se usaron 1.000 de las 1.500 trayectorias publicas, divididas en 800/100/100 (entrenamiento/validacion/prueba). Los datos (`res_1000.npz`) contienen `del_p` y `R` con forma [1500, 1000] en float64 y un vector temporal `t` de 1.000 elementos. No se documenta el uso de RLHF ni de DPO, algo esperable al no tratarse de un modelo de lenguaje.

## Capacidades

- Prediccion de la dinamica de burbujas: estima presion y radio a lo largo del tiempo a partir de senales de sensores.
- Aprendizaje de operadores fisicos: aproxima el mapeo entre condiciones de entrada y respuesta dinamica.
- Inferencia sobre trayectorias: procesa series temporales de 1.000 pasos con 200 sensores.
- Entrenamiento reproducible: incluye scripts de entrenamiento, inferencia y visualizacion, ademas de configuracion (`config/config.yaml`).
- Evaluacion cuantitativa: incorpora metricas y visualizaciones en `results/`.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues ni de generacion de texto, vision o audio.

## Casos de uso

- Reproduccion de resultados cientificos: ejecutar `scripts/inference.py` y `scripts/result.py` para verificar las metricas reportadas sobre las 100 trayectorias de prueba.
- Investigacion en SciML: usar el modelo como linea base para comparar variantes de atencion basada en residuos en problemas de dinamica de fluidos.
- Desarrollo de PINNs y aprendizaje de operadores: reutilizar el codigo y la configuracion para adaptar el modelo a otros dominios fisicos con estructura similar.
- Validacion de pipelines de entrenamiento: el paquete incluye entrenamiento completo (10.000 epocas, 160.000 actualizaciones) util para probar infraestructura en nodos GPU/DCU.
- Docencia y formacion: ejemplo completo y reproducible de un flujo de trabajo de aprendizaje cientifico, desde datos hasta visualizacion.
- Benchmarking interno: comparar el error relativo L2 del modelo frente a implementaciones propias sobre el mismo conjunto de datos publico.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Error relativo L2 medio (radio fisico, 100 trayectorias de prueba) | 0,000834989 |
| Error relativo L2 medio (escala normalizada) | 0,0477183 |
| Referencia del articulo (Tabla 3, vRBA exponencial) | 0,00516 |

La model card advierte que la division de datos y el protocolo de agregacion no estan completamente alineados con los del articulo, por lo que no se establece una equivalencia exacta de precision. El checkpoint incluido proviene de una ejecucion completada; otra ejecucion puede diferir.

## Requisitos de hardware

- VRAM estimada: no disponible; el modelo es pequeno (4 capas, anchura 100) y probablemente quepa en GPUs de consumo, pero no se publican cifras.
- GPU recomendadas: no disponible; la model card menciona nodos de computo con GPU/DCU y una build compatible de PyTorch.
- Compatibilidad con GPU de consumo: probable por el tamano reducido, aunque no confirmada en la documentacion.
- Opciones de despliegue: PyTorch nativo mediante los scripts incluidos; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponible.
- Entorno de entrenamiento: nodos GPU/DCU con Slurm; los scripts especificos del cluster requieren adaptacion fuera de el.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vRBA (este) | Operador neuronal con atencion vRBA | no disponible | 200 sensores, 1.000 pasos | Apache 2.0 | Hugging Face, ModelScope |
| Variantes PINN de dinamica de burbujas (NABLA-SciML) | PINN / aprendizaje de operadores | no disponible | no disponible | no disponible | GitHub (jdtoscano94/NABLA-SciML) |
| Otras variantes de vRBA del articulo | Operador con atencion basada en residuos | no disponible | no disponible | no disponible | Articulo Nature |

La comparacion cuantitativa con alternativas no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de dominio especifico: solo aborda dinamica de burbujas; no es un modelo de lenguaje ni de proposito general.
- Riesgo de extrapolacion: el rendimiento fuera del regimen de datos de entrenamiento no esta documentado.
- Dependencia de datos externos: la inferencia requiere descargar el dataset `OneScience/vRBA-Bubble` de ModelScope.
- Protocolo de evaluacion no alineado con el articulo: las metricas reportadas no son directamente comparables con la Tabla 3 del paper.
- Variabilidad entre ejecuciones: el checkpoint incluido corresponde a una unica ejecucion; otra puede dar resultados distintos.
- Licencia: el codigo es Apache 2.0, pero los terminos de redistribucion del dataset no deben inferirse de la licencia del codigo.
- Scripts de cluster: los scripts Slurm, si existen, requieren adaptacion fuera del entorno original.
- Sin datos publicados sobre sesgos, alucinacion o limitaciones idiomaticas, al no ser un modelo generativo.

## Enlaces

- Hugging Face: https://huggingface.co/OneScience-Group/vRBA
- Dataset en ModelScope: https://www.modelscope.cn/datasets/OneScience/vRBA-Bubble
- Articulo (DOI): https://doi.org/10.1038/s44387-026-00084-4
- Repositorio de datos y codigo original (NABLA-SciML): https://github.com/jdtoscano94/NABLA-SciML/tree/main/vRBA_variational_residual_based_attention_PINNs_Operator_learning
