# pytc/tutorial

## Resumen

`pytc/tutorial` es el repositorio de checkpoints preentrenados de PyTorch Connectomics (PyTC), un framework de segmentación de volúmenes de microscopía electrónica (EM) para neurociencia. Lo mantiene el equipo de PyTorch Connectomics y agrupa tres modelos orientados a tareas de segmentación de instancias y semántica en datos 3D de EM: neuronas, mitocondrias y volume de referencia NISB.

El modelo principal, `neuron_segneuron`, es un MedNeXt-L adaptado a 3D (Retino2D-MedNeXt-L) que predice mapas de afinidad interneuronal; esos mapas se convierten en instancias mediante ABISS o el pipeline de aglomeración de PyTC. Se entrenó durante 200.000 pasos sobre la base de datos EMNeuron (10 fuentes etiquetadas de microscopía electrónica, 6-9 nm en xy y 8-50 nm en z) y se distribuye junto con una exportación ONNX del backbone.

Su relevancia actual radica en que ofrece un pipeline reproducible y de código abierto (licencia MIT) para segmentar neuronas en volúmenes propios: 0,0949 de adapted Rand error de media en tres volúmenes externos, mejor que el baseline SegNeuron (0,1241). El repositorio ocupa 2,5 GB e incluye pesos en formato `.ckpt` (PyTorch Lightning) y `.onnx`, aunque no están documentados el número de parámetros, la longitud de contexto (no aplica a un modelo de imagen) ni las cuantizaciones disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MedNeXt (variantes S y L) adaptado a 3D, en configuracion Retino2D-MedNeXt-L y BANIS+ (MedNeXt-L + cc3d) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de segmentacion de imagen 3D; entrada en parches de 32x128x128) |
| Tipos de cuantizacion | no disponible (pesos en precision completa; el ONNX recibe uint8 dividido por 255 en float32) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | `.ckpt` (PyTorch, pesos EMA) y `.onnx` (grafo de red para `neuron_segneuron`) |

## Arquitectura y entrenamiento

Los modelos se basan en MedNeXt, un backbone convolucional tipo U-Net con bloques de convolucion separables en profundidad y mecanismos de atencion, adaptado al dominio de volumen 3D de microscopia electronica. En `neuron_segneuron` la red (MedNeXt-L) predice seis canales por voxel: las tres afinidades X, Y y Z, tras aplicar sigmoide, mas canales auxiliares. La entrada es un parche uint8 normalizado a float32 de forma `[N, 1, 32, 128, 128]`, y la salida tiene forma `[N, 6, 32, 128, 128]`.

El entrenamiento de `neuron_segneuron` se realizo durante 200.000 pasos sobre EMNeuron, que agrega 10 fuentes etiquetadas (AxonEM-H, AxonEM-M, CREMI, FIB-25, Hemibrain, J0126, Kasthuri y tres volumenes Mira) con resoluciones de 6-9 nm en xy y 8-50 nm en z. El checkpoint incluye pesos EMA. La segmentacion final combina las afinidades predichas con ABISS (algoritmo de agrupamiento por supervoxeles) o con la aglomeracion de PyTC; los ajustes de ABISS se fijaron antes de evaluar, mientras que el diseno de la aglomeracion se hizo tras analizar los errores, por lo que los resultados de esa columna son retrospectivos. Los otros dos checkpoints se entrenaron sobre NISB base (segmentacion de neuronas con BANIS+) y Lucchi++ (mitocondrias con MedNeXt-S). No se documenta el uso de RLHF/DPO, al no ser modelos de lenguaje.

## Capacidades

- Segmentacion de instancias de neuronas en volumenes 3D de microscopia electronica (`neuron_segneuron` y `neuron_nisb`).
- Prediccion de mapas de afinidad X/Y/Z para agrupamiento posterior en instancias mediante ABISS o aglomeracion PyTC.
- Segmentacion semantica de mitocondrias (`mito_lucchi++`, Jaccard 0,935).
- Exportacion ONNX de la red de `neuron_segneuron` para inferencia sin PyTorch.
- Salida en ficheros HDF5: `<name>_seg.h5` (IDs de neurona) y `<name>_aff.h5` (afinidades).
- Flujo de trabajo en linea de comandos reproducible (`scripts/segment_emneuron.py`).
- Sin capacidades de generacion de texto, razonamiento, codigo, tool calling, agentes ni vision 2D natural; no hay soporte multilingue ni audio.

## Casos de uso

- Reconstruccion de circuitos neuronales en datos propios de EM: cargar un volumen HDF5 con `scripts/segment_emneuron.py` y obtener IDs de neurona listos para analisis de conectividad en grafos.
- Segmentacion de mitochondrias en laminas de EM para estudiar densidad y morfologia organular.
- Validacion comparativa contra baselines de conectomica (SegNeuron, BANIS+) usando los valores de adapted Rand error y VI por volumen publicados.
- Integracion en pipelines de procesado por lotes: la exportacion ONNX permite ejecutar inferencia en entornos sin PyTorch y encadenar ABISS como paso siguiente.
- Reproduccion o extension de los tutoriales de PyTC para nuevos conjuntos de datos y nuevas resoluciones (6-9 nm xy, 8-50 nm z).
- Investigacion en neurociencia sobre volumenes de referencia (CREMI, Hemibrain, FIB-25) donde se necesita un modelo entrenado con datos heterogeneos.
- Procesado en GPU de servidor: parches de 32x128x128 con MedNeXt-L son adecuados para GPU de 24 GB o superiores, permitiendo rebanar volumenes grandes por tiles.

## Benchmarks y rendimiento

Resultados de segmentacion de neuronas reproducidos de la model card (adapted Rand error / variational information, convencion del paper) en tres volumenes de fuentes no vistas:

| Volumen | SegNeuron | ABISS solo | ABISS + aglomeracion PyTC (retrospectivo) |
|---|---|---|---|
| Harris | 0,1170 / 1,0221 | 0,0869 / 0,9371 | 0,0826 / 0,8145 |
| Ionsem | 0,1022 / 0,8655 | 0,1174 / 1,0246 | 0,1086 / 0,9600 |
| MicronsB | 0,1531 / 0,7719 | 0,0959 / 0,6050 | 0,0934 / 0,5591 |
| Media | 0,1241 / 0,8865 | 0,1001 / 0,8556 | 0,0949 / 0,7779 |

Otros resultados del repositorio:

| Modelo | Tarea | Dato | Resultado |
|---|---|---|---|
| BANIS+ (MedNeXt-L + cc3d) | Segmentacion de instancias de neuronas | NISB base | NERL 0,601 |
| MedNeXt-S | Segmentacion semantica de mitocondrias | Lucchi++ | Jaccard 0,935 |

No se han publicado resultados adicionales de benchmarks (MMLU, HumanEval, etc.) porque el modelo no es de lenguaje. Los valores de aglomeracion PyTC son retrospectivos: el diseno se hizo tras examinar errores en estos mismos volumenes, y en Ionsem siguen siendo peores que SegNeuron (0,1086 frente a 0,1022).

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada. Con parches de 32x128x128 y MedNeXt-L (sin cuantizacion documentada) el consumo es del orden de varios GB; para trabajos seguros se recomienda GPU de centro de datos.
- GPU recomendadas: no especificadas por el autor. MedNeXt-L es viable en A100/H100 y probablemente en RTX 4090/3090, pero no hay datos de VRAM ni de latencia.
- Disco: el repositorio ocupa 2,5 GB; el checkpoint principal (`neuron_segneuron.ckpt`, SHA-256 `fedaf36f...9ffda`) y el ONNX (`c9965d9a...5b1e8`) son los ficheros grandes.
- Despliegue: inferencia en PyTorch mediante PyTC (rama `master` del 2026-12-22 o posterior) y ABISS compilado previamente; inferencia sin PyTorch mediante ONNX Runtime con entrada float32 `[N, 1, 32, 128, 128]` y salida `[N, 6, 32, 128, 128]`.
- No hay resultados de vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tarea | Arquitectura / tamano | Resultado en volumenes externos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SegNeuron (baseline) | Segmentacion de neuronas EM | No disponible | mean adapted Rand 0,1241 / VI 0,8865 | No indicada en la ficha | Codigo en GitHub (yanchaoz/SegNeuron) |
| PyTC `neuron_segneuron` (ABISS solo) | Segmentacion de neuronas EM | MedNeXt-L 3D | 0,1001 / 0,8556 | MIT | HF `pytc/tutorial` |
| PyTC `neuron_segneuron` (ABISS + aglomeracion) | Segmentacion de neuronas EM | MedNeXt-L 3D | 0,0949 / 0,7779 (retrospectivo) | MIT | HF `pytc/tutorial` |
| PyTC `neuron_nisb` (BANIS+) | Segmentacion de neuronas EM | MedNeXt-L + cc3d | NERL 0,601 (NISB base) | MIT | HF `pytc/tutorial` |

No se dispone de datos comparativos de otros modelos de segmentacion de EM (por ejemplo, variantes especificas de CREMI) en la informacion proporcionada.

## Limitaciones y advertencias

- El resultado de la aglomeracion PyTC es retrospectivo: los parametros se ajustaron tras inspeccionar los errores en Harris, Ionsem y MicronsB, por lo que no es una estimacion limpia de generalizacion.
- En Ionsem el modelo queda por detras de SegNeuron (adapted Rand 0,1086 frente a 0,1022).
- Sin datos de parametros totales, VRAM, latencia ni cuantizaciones; el dimensionamiento de despliegue debe medirse en el hardware objetivo.
- Requiere compilar ABISS y usar PyTC `master` del 2026-12-22 o posterior: es una dependencia de codigo en evolucion.
- No es un modelo de lenguaje: no soporta generacion de texto, tool calling ni agentes; las etiquetas de idioma no aplican.
- El rendimiento depende fuertemente de la resolucion del volumen (6-9 nm en xy, 8-50 nm en z); volumenes fuera de ese rango no estan evaluados.
- Licencia MIT: permite uso comercial, pero incluye clausulas de exencion de garantia y requiere conservar el aviso de copyright; citar PyTorch Connectomics (arXiv:2112.05754) y SegNeuron (Zhang et al., MICCAI 2024) al usar `neuron_segneuron`.
- Riesgo de alucinacion no aplica en el sentido usual, pero si de segmentaciones erroneas (falsas uniones y divisiones) en volumenes con dominios distintos a los de entrenamiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/pytc/tutorial
- Codigo PyTorch Connectomics: https://github.com/PytorchConnectomics/pytorch_connectomics
- ABISS: https://github.com/PytorchConnectomics/ABISS
- Tutorial `neuron_segneuron`: https://github.com/PytorchConnectomics/pytorch_connectomics/tree/master/tutorials/neuron_segneuron
- Tutorial `neuron_nisb`: https://github.com/PytorchConnectomics/pytorch_connectomics/tree/master/tutorials/neuron_nisb
- Tutorial `mito_lucchi++`: https://github.com/PytorchConnectomics/pytorch_connectomics/tree/master/tutorials/mito_lucchi%2B%2B
- SegNeuron: https://github.com/yanchaoz/SegNeuron
- Paper PyTorch Connectomics: https://arxiv.org/abs/2112.05754
- Dataset EMNeuron: https://huggingface.co/datasets/yanchaoz/EMNeuron
