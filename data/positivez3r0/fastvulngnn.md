# PositiveZ3r0/FastVulnGNN

## Resumen

FastVulnGNN es una red neuronal sobre grafos (GNN) condicionada por aristas, con 69.315 parametros, disenada para la deteccion estatica de vulnerabilidades en codigo C/C++ a partir de grafos de propiedades de codigo (CPG, Code Property Graph) heterogeneos. Lo desarrolla el usuario PositiveZ3r0 como implementacion de la arquitectura propuesta por Elalfy et al. (2026) en la revista *Information*, y se distribuye como checkpoint de PyTorch junto con la definicion del modelo.

A diferencia de los modelos de lenguaje, no genera texto ni razona en lenguaje natural: es un clasificador binario a nivel de grafo que decide si una funcion o unidad de codigo representada como CPG contiene una vulnerabilidad. Su interes practico esta en el rendimiento: al sustituir `torch_scatter` por `index_add_` nativo de PyTorch, permite inferencia en CPU sin compilar extensiones C++, alcanzando unas 471 graficos por segundo.

El modelo se entrena sobre el dataset MegaVul de CPGs extraidos con Joern y esta pensado como componente de pipelines de analisis estatico de seguridad (SAST). Su tamano reducido y su licencia restrictiva ("other") condicionan su uso a prototipos, investigacion o integracion interna con revision de licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GNN condicionada por aristas (EdgeConditionedConv) de 3 capas con conexiones residuales y BatchNorm, readout multiescala (MeanPool \|\| MaxPool \|\| AttentionPool) y clasificador MLP de 2 capas (192 -> 64 -> 2) |
| Parametros totales | 69.315 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; limite de 3 a 2000 nodos por grafo CPG |
| Tipos de cuantizacion | no disponible (checkpoint `best_model.pt` en float32) |
| Idiomas soportados | codigo (C/C++) |
| Licencia | other |
| Formato de pesos | PyTorch (`best_model.pt`, state dict con metadatos) |

## Arquitectura y entrenamiento

La entrada es un Code Property Graph con nodos de 38 caracteristicas (33 tipos de nodo CPG en one-hot con `UNKNOWN` en el indice 32, mas 5 escalares normalizados: `code_len/500`, `line_num/5000`, `is_ptr`, `is_ext`, `arg_idx/10`) y aristas de 21 caracteristicas one-hot. Se anaden aristas inversas simetricas para los tipos `ALIAS_OF`, `PARAMETER_LINK`, `REF`, `BINDS` y `BINDS_TO`. El cuerpo son tres capas `EdgeConditionedConv` con residuales y normalizacion por lotes; el readout concatena pooling de media, maximo y atencion, y un MLP de dos capas produce la clasificacion binaria.

El entrenamiento usa el dataset MegaVul (CPGs C/C++ extraidos con Joern), funcion de perdida Focal Loss con `alpha=0.25` y `gamma=2.0`, suavizado de etiquetas `sigma=0.05`, optimizador con cosine annealing y warm restarts (LR inicial ~0.002, reinicio en la epoca 10), semilla 42 y un tiempo total de 669,06 segundos (~11,2 minutos). El mejor checkpoint se selecciona por F1 de validacion (0,6272) en la epoca 4. Se descartan grafos con menos de 3 o mas de 2000 nodos.

## Capacidades

- Clasificacion binaria de vulnerabilidad sobre grafos de codigo C/C++ (vulnerable / seguro).
- Deteccion estatica sobre representaciones CPG que capturan flujo de control, flujo de datos y estructura sintactica.
- Cobertura empirica de familias CWE, con mejor rendimiento relativo en CWE-20, CWE-601, CWE-78 y CWE-119.
- Inferencia en CPU sin extensiones C++ compiladas, gracias al uso de `index_add_`.
- Procesamiento por lotes de grafos con throughput de ~471 grafos/segundo.
- No soporta generacion de texto, tool calling, agentes, vision, audio ni capacidades multilingues en lenguaje natural.

## Casos de uso

- Filtrado previo en pipelines SAST: usar el modelo como primera etapa para descartar funciones candidatas seguras antes de un analisis mas costoso, aprovechando su alta precision (87,69%) y su velocidad en CPU.
- Analisis de pull requests en CI/CD: clasificar las funciones modificadas de un commit representandolas como CPG y marcar las que el modelo considere vulnerables para revision manual obligatoria.
- Priorizacion de alertas: reordenar los hallazgos de herramientas como CodeQL o Semgrep segun la probabilidad de vulnerabilidad estimada por el modelo, reduciendo el ruido en colas de triaje.
- Auditoria de dependencias C/C++: procesar el codigo fuente de librerias de terceros y generar un inventario de funciones sospechosas para revision de seguridad de la cadena de suministro.
- Investigacion academica en deteccion de vulnerabilidades: servir de baseline reproducible (semilla fija, checkpoint publico, pipeline en GitHub) para comparar nuevas arquitecturas GNN.
- Entrenamiento y evaluacion de modelos derivados: reutilizar la definicion `model.py` y el esquema de caracteristicas como punto de partida para fine-tuning sobre otros datasets de CPG.
- Despliegue en entornos con recursos limitados: al requerir solo CPU y un checkpoint de pocos cientos de kilobytes, encaja en contenedores ligeros o entornos sin GPU.

## Benchmarks y rendimiento

Evaluacion sobre el conjunto de test reservado de 660 grafos (330 vulnerables, 330 seguros):

| Metrica | Valor |
|---|---|
| Test loss (Focal) | 0,0707 |
| Accuracy | 64,85% |
| Precision | 87,69% |
| Recall | 34,55% |
| F1 | 49,57% |
| ROC-AUC | 0,7779 |
| PR-AUC | 0,7937 |
| Precision @ Recall 0,50 | 79,15% |
| Precision @ Recall 0,70 | 73,64% |
| Throughput de inferencia | 471,21 grafos/s (1,40 s total) |

Matriz de confusion en el umbral por defecto: TP = 114, FN = 216, FP = 16, TN = 314.

Rendimiento por CWE (principales por soporte):

| CWE | Soporte | Precision | Recall | F1 |
|---|---|---|---|---|
| CWE-125 (lectura fuera de limites) | 128 | 0,9630 | 0,3768 | 0,5417 |
| CWE-787 (escritura fuera de limites) | 95 | 0,9333 | 0,3500 | 0,5091 |
| CWE-119 (errores de buffer) | 78 | 0,9000 | 0,5000 | 0,6429 |
| CWE-476 (desreferencia de puntero nulo) | 74 | 0,8333 | 0,3191 | 0,4615 |
| CWE-416 (uso despues de liberar) | 29 | 0,6250 | 0,5000 | 0,5556 |
| CWE-190 (desbordamiento de entero) | 20 | 1,0000 | 0,2000 | 0,3333 |
| CWE-400 (consumo de recursos) | 20 | 1,0000 | 0,3846 | 0,5556 |
| CWE-415 (doble free) | 19 | 0,7500 | 0,3333 | 0,4615 |
| CWE-78 (inyeccion de comandos) | 16 | 0,8333 | 0,5556 | 0,6667 |
| CWE-120 (desbordamiento clasico de buffer) | 15 | 1,0000 | 0,4286 | 0,6000 |
| CWE-20 (validacion de entrada) | 13 | 1,0000 | 0,6000 | 0,7500 |
| CWE-601 (redireccion abierta) | 10 | 1,0000 | 0,6667 | 0,8000 |

No se han publicado en la informacion disponible resultados comparativos frente a otros modelos en los mismos benchmarks.

## Requisitos de hardware

- VRAM estimada: no aplica en el modo documentado; la inferencia se ejecuta en CPU en float32.
- Memoria RAM: minima, dado el tamano del checkpoint (69.315 parametros) y el limite de 2000 nodos por grafo.
- GPU recomendadas: no son necesarias; cualquier GPU compatible con PyTorch puede acelerar el proceso, pero no se documentan cifras.
- Cabe en cualquier GPU de consumo e incluso en entornos sin GPU.
- Opciones de despliegue: PyTorch nativo con `torch-geometric` y `huggingface_hub` para descargar `model.py` y `best_model.pt`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a un clasificador GNN).
- Latencia y throughput: ~471 grafos/segundo en CPU (1,40 s para el conjunto de test de 660 grafos).

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye comparaciones con otras GNN de deteccion de vulnerabilidades ni con herramientas SAST equivalentes.

## Limitaciones y advertencias

- Recall bajo en el umbral por defecto (34,55%): el modelo prioriza precision y deja pasar la mayoria de vulnerabilidades reales (216 falsos negativos de 330). Requiere ajuste de umbral segun el caso de uso.
- Rendimiento desigual por CWE: recall de 0,20 en CWE-190 y 0,32 en CWE-476, frente a 0,67 en CWE-601.
- Solo C/C++ y solo sobre CPGs extraidos con Joern con el esquema exacto de 38 caracteristicas de nodo y 21 de arista; cualquier desviacion en el layout invalida las predicciones.
- Se descartan grafos con menos de 3 o mas de 2000 nodos, lo que excluye funciones muy pequenas o muy grandes.
- Riesgo de sesgo hacia los patrones sobrerrepresentados en MegaVul; no se documenta evaluacion fuera de dominio.
- Licencia "other": no se especifican los terminos exactos, por lo que el uso comercial requiere revisar las condiciones antes de integrarlo en produccion.
- Proyecto con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de validacion independiente ni mantenimiento continuo.
- No es un modelo de lenguaje: no admite prompting, tool calling ni razonamiento multi-paso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PositiveZ3r0/FastVulnGNN
- Pipeline de entrenamiento completo: https://github.com/NegativeZ3r0/FYP-model
- Paper original (Elalfy et al., *Information* 2026, 17(8), 793): https://www.mdpi.com/4037336
