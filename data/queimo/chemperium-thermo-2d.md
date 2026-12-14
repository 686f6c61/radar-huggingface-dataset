# Queimo/chemperium-thermo-2d

## Resumen

Chemperium thermo 2d (G3MP2B3) es un conjunto (ensemble) de diez redes neuronales de grafos, portadas a PyTorch, que predicen termoquímica de gas ideal a nivel G3MP2B3 directamente a partir del SMILES de una molecula. Devuelve 47 salidas simultaneas: la entalpia de formacion a 298,15 K en kcal/mol, la entropia a 298,15 K y 45 capacidades calorificas. El modelo original y los pesos fueron desarrollados por Dobbelaere, Lengyel, Stevens y Van Geem (publicado en Zenodo con licencia CC BY 4.0); esta version es una conversion no cientifica de los checkpoints Keras HDF5 a `safetensors` en PyTorch, realizada por el usuario Queimo.

El modelo resuelve un problema concreto de quimica computacional: estimar propiedades termodinamicas con precision cercana a la quimica (chemical accuracy) sin ejecutar calculos cuanticos costosos. En lugar de lanzar un calculo G3MP2B3 para cada molecula, se evalua una red neuronal de grafos sobre el grafo molecular derivado del SMILES, lo que permite cribar espacios quimicos amplios en segundos. La relevancia actual radica en que el cribado de procesos y la evaluacion de rutas quimicas requieren entalpias de formacion fiables a gran escala.

El repositorio ocupa 0,1 GB y contiene los diez miembros del ensemble en `safetensors` (float32), un `config.json` con la arquitectura y la procedencia (incluidos los SHA-256 de los ficheros fuente) y un `scaler.json` con el escalado min-max de las 47 columnas de salida. La licencia es MIT y la libreria declarada es PyTorch.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de grafos (graph neural network), ensemble de 10 miembros |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada: grafo molecular derivado de SMILES) |
| Tipos de cuantizacion | no disponible (pesos en float32) |
| Idiomas soportados | no aplica (entrada quimica: SMILES) |
| Licencia | MIT |
| Formato de pesos | safetensors (10 ficheros `model_0.safetensors` … `model_9.safetensors`), configuracion en `config.json` y escalado en `scaler.json` |

## Arquitectura y entrenamiento

La arquitectura es una red neuronal de grafos que opera sobre una representacion 2D de la molecula, es decir, el grafo molecular construido a partir del SMILES, sin coordenadas 3D. El modelo es un ensemble de diez miembros independientes; la prediccion final se obtiene como la media de las salidas de los diez miembros, y la desviacion estandar del ensemble se reporta como incertidumbre (no calibrada). Cada miembro produce 47 salidas escaladas con un `MinMaxScaler` ajustado por columna, serializado en `scaler.json`; la columna 0 corresponde a la entalpia de formacion H298 en kcal/mol.

El entrenamiento original se realizo sobre el conjunto de datos ThermoG3 (publicado en Zenodo, DOI 10.5281/zenodo.11409710, CC BY 4.0), con etiquetas calculadas a nivel G3MP2B3. Esta version no modifica nada del entrenamiento: los diez checkpoints Keras HDF5 se leyeron con `h5py` y cada peso se copio sin cambios en formato float32 manteniendo el layout de kernel de Keras `(in, out)`. El script de conversion es `dev/chemperium/convert.py --checkpoint thermo/g3mp2b3/2d` del paquete screening-properties. Como validacion, el port en PyTorch reproduce las predicciones de TensorFlow del ensemble de temperatura critica de Chemperium con un error de 1,2e-4 K, y para las primeras 200 moleculas de `test_preds.csv` las entalpias de formacion coinciden con las predicciones upstream almacenadas con una desviacion de 0,07 kcal/mol.

## Capacidades

- Prediccion de la entalpia de formacion en fase gas ideal a 298,15 K (kcal/mol) a nivel G3MP2B3.
- Prediccion de la entropia a 298,15 K.
- Prediccion de 45 capacidades calorificas (curva Cp frente a temperatura).
- Entrada directa desde SMILES: no requiere geometria 3D ni calculo cuantico.
- Estimacion de incertidumbre mediante la desviacion estandar del ensemble de diez miembros.
- Cribado de propiedades termodinamicas a escala sobre conjuntos amplios de moleculas.
- No dispone de generacion de texto, razonamiento, codigo, vision, tool calling ni capacidades de agente: es un modelo de regresion de propiedades moleculares.

## Casos de uso

- Cribado de rutas de proceso: estimar la entalpia de formacion de cientos de candidatos moleculares para descartar rutas termodinamicamente inviables antes de ejecutar calculos G3MP2B3 completos, que son ordenes de magnitud mas caros.
- Evaluacion de biomasa y plataformas quimicas: predecir H298 de compuestos como el HMF (ejemplo de la model card, `O=Cc1ccc(CO)o1`) para balancear entalpias de reaccion en esquemas de valorizacion.
- Analisis de equilibrio y energia de reaccion: combinar las entalpias predichas de reactivos y productos para estimar calores de reaccion a 298,15 K en el diseno de reactores.
- Generacion de tablas de propiedades para simuladores de proceso: alimentar paquetes de propiedades (por ejemplo, screening-properties) con entalpias de formacion de respaldo cuando no hay datos experimentales.
- Priorizacion en descubrimiento de moleculas: ordenar librerias por estabilidad termodinamica relativa usando la media del ensemble y filtrar por la desviacion estandar como criterio de confianza.
- Estimacion de capacidades calorificas: usar las 45 salidas de Cp para construir curvas Cp(T) aproximadas en calculos de energia y diseno termico.
- Deteccion de outliers quimicos: identificar moleculas con alta dispersion entre miembros del ensemble como candidatas a recalculo cuantico de alta precision.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| MAE del test upstream frente a G3MP2B3 (entalpia de formacion) | 2,5 kcal/mol |
| Concordancia del port con predicciones upstream (primeras 200 moleculas de test_preds.csv) | 0,07 kcal/mol |
| Reproduccion del ensemble de temperatura critica de Chemperium (TensorFlow vs PyTorch) | 1,2e-4 K |

No se han publicado en la informacion disponible resultados de benchmarks tipo MMLU, HumanEval o GSM8K, que no aplican a este modelo. No se dispone de comparativas numericas con otros modelos de la misma categoria en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada: no disponible con precision; el repositorio completo ocupa 0,1 GB, por lo que la inferencia cabe holgadamente en cualquier GPU consumer moderna (por ejemplo, RTX 3060 en adelante) e incluso en CPU para volumenes moderados.
- GPU recomendadas: cualquier GPU con suficiente memoria para cargar los diez miembros en float32; una RTX 4090 o A100 no son necesarias, pero aceleran el cribado por lotes.
- Cabe en GPU consumer: si, con margen amplio dado el tamano del repositorio.
- Opciones de despliegue: inferencia directa en PyTorch; el paquete screening-properties descarga el repositorio en una revision fijada y verifica el SHA-256 de cada fichero. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Salidas | Licencia | Disponibilidad |
|---|---|---|---|---|
| Chemperium thermo 2d (este modelo) | GNN, ensemble de 10, 2D | 47 (H298, S298, 45 Cp) | MIT (pesos originales CC BY 4.0) | Hugging Face, Zenodo |
| Chemperium thermo 3d | GNN sobre representacion 3D (upstream) | Termoquimica G3MP2B3 | MIT / CC BY 4.0 | Zenodo (upstream) |
| Chemperium critical temperature | GNN, ensemble | Temperatura critica | MIT / CC BY 4.0 | Zenodo (upstream) |

No se dispone en la informacion proporcionada de datos de rendimiento comparativo con otros modelos de prediccion termoquimica (por ejemplo, descriptores QSPR clasicos u otras GNN publicadas), por lo que la comparativa numerica se limita a los valores del propio modelo.

## Limitaciones y advertencias

- La incertidumbre reportada es la desviacion estandar del ensemble y no un intervalo de confianza calibrado; no debe interpretarse como cota de error garantizada.
- El MAE frente a G3MP2B3 es de 2,5 kcal/mol, por encima de la "chemical accuracy" estricta (1 kcal/mol); las predicciones no sustituyen a un calculo cuantico cuando se requiere precision alta.
- No se predicen moleculas con 75 o mas enlaces (contando hidrogenos explicitos); el modelo devuelve ausencia de prediccion en ese caso.
- La representacion es 2D: no captura efectos conformacionales ni estereoquimica 3D que el modelo 3D del upstream si podria considerar.
- Riesgo de extrapolacion fuera del dominio de ThermoG3: moleculas muy alejadas de la distribucion de entrenamiento pueden producir entalpias poco fiables sin aviso explicito mas alla de la dispersion del ensemble.
- Sesgos conocidos: no documentados en la informacion disponible; cabe esperar sesgo hacia la composicion quimica del conjunto de entrenamiento.
- Licencia: el codigo y los pesos originales son MIT y CC BY 4.0 respectivamente; el uso comercial es posible, pero requiere atribucion a los autores originales (Dobbelaere et al.) y cumplimiento de CC BY 4.0 sobre los pesos.
- El modelo no genera texto ni interpreta lenguaje natural; cualquier uso fuera de la prediccion de propiedades termodinamicas queda fuera de su alcance.

## Enlaces

- Hugging Face: https://huggingface.co/Queimo/chemperium-thermo-2d
- Repositorio original (codigo, MIT): https://github.com/mrodobbe/chemperium (commit `fad4f30a83de75c5eae3473a9b116064d2c8b18c`)
- Pesos y datos originales (ThermoG3, CC BY 4.0): https://doi.org/10.5281/zenodo.11409710
- Publicacion de referencia: Dobbelaere, M. R., Lengyel, I., Stevens, C. V., Van Geem, K. M., "Geometric Deep Learning for Molecular Property Predictions with Chemical Accuracy Across Chemical Space", 2024 (estado: submitted)
- Paquete de propiedades que consume el modelo: screening-properties (parte del framework ScreeningTool), script de conversion `dev/chemperium/convert.py --checkpoint thermo/g3mp2b3/2d`
