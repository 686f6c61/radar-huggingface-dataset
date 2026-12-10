# OneScience-Group/SFNO-BVMC

## Resumen

SFNO-BVMC es un modelo de predicción meteorológica global basado en operadores neuronales de Fourier esféricos (Spherical Fourier Neural Operator, SFNO), diseñado específicamente para la generación de grandes conjuntos (ensembles) de pronósticos. Lo desarrollan investigadores del Lawrence Berkeley National Laboratory, la Universidad de California Berkeley, NVIDIA, la Universidad de Indiana y otras instituciones colaboradoras. El repositorio de Hugging Face es una reproducción de ingeniería independiente de las especificaciones públicas del modelo original, publicada por OneScience-Group bajo licencia Apache 2.0.

El problema que resuelve es la construcción eficiente de ensembles meteorológicos a gran escala que capturen tanto la incertidumbre de las condiciones iniciales como la incertidumbre del propio modelo. Para ello combina tres elementos: la arquitectura SFNO, múltiples checkpoints de entrenamiento y vectores reproductores centrados (centered bred vectors) emparejados. El modelo está entrenado con datos de reanálisis ERA5 a resolución global de 0,25 grados.

Es relevante porque aborda uno de los cuellos de botella clásicos de la predicción por conjuntos: el coste computacional de generar membresías suficientes para estimar probabilidades de eventos extremos. Al sustituir el modelo físico por un operador neuronal y aprovechar la variabilidad entre checkpoints, permite generar ensembles de gran tamaño con un coste muy inferior al de los sistemas tradicionales. La información disponible no detalla el número de parámetros ni la longitud de contexto en tokens, ya que se trata de un modelo de campos meteorológicos y no de un modelo de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Spherical Fourier Neural Operator (SFNO) con multiples checkpoints y bred vectors centrados |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de campos globales; rejilla logica [721, 1440]) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (documentacion y model card) |
| Licencia | Apache 2.0 (codigo); paper original CC BY 4.0 |
| Formato de pesos | no disponible (framework PyTorch) |

## Arquitectura y entrenamiento

La arquitectura se basa en operadores neuronales de Fourier esféricos, una variante de los neural operators que opera directamente sobre la esfera y explota la representación espectral mediante transformadas de Fourier esféricas. Esto permite modelar campos globales sin las distorsiones que introducen las proyecciones planas, manteniendo la simetría y las propiedades de la esfera terrestre. El diseño de ensemble combina tres mecanismos: la variabilidad entre múltiples checkpoints de entrenamiento (que aproxima la incertidumbre del modelo), los vectores reproductores centrados emparejados (que aproximan la incertidumbre de las condiciones iniciales) y la propia arquitectura SFNO como emulador del modelo físico.

El entrenamiento emplea datos de reanálisis ERA5 globales a 0,25 grados de resolución, con el periodo 1979–2015 para entrenamiento, 2018 para validación y 2020 para test. La información disponible no especifica el número de tokens ni el volumen exacto del dataset más allá de la cobertura temporal, ni detalla si se aplicaron técnicas de RLHF o DPO (no aplicables en este dominio). Los scripts de uso (`fake_data.py`, `train.py`, `inference.py`, `result.py`) preservan el protocolo de coordenadas globales `[721, 1440]` mediante muestreo de teselas de las coordenadas originales, y los resultados se escriben en el directorio `result/`.

## Capacidades

- Predicción meteorológica global de medio plazo mediante emulación de campos atmosféricos.
- Generación de ensembles de gran tamaño que capturan incertidumbre de condiciones iniciales y de modelo.
- Estimación de probabilidades de eventos extremos a partir de las membresías del ensemble.
- Estudio de la incertidumbre de las condiciones iniciales mediante vectores reproductores centrados.
- Estudio de la incertidumbre del modelo mediante la variabilidad entre checkpoints.
- Entrenamiento e inferencia reproducibles con datos sintéticos que respetan el protocolo de rejilla global.
- No dispone de tool calling, capacidades de agente ni razonamiento multi-paso en el sentido de los modelos de lenguaje.
- Capacidades multilingües no aplicables: el modelo opera sobre campos numéricos, no sobre texto.

## Casos de uso

- Predicción meteorológica operativa de medio plazo: el modelo emula la evolución de campos atmosféricos globales a 0,25 grados, adecuado para generar pronósticos deterministas de referencia a partir de análisis ERA5.
- Generación de ensembles probabilísticos: combinando múltiples checkpoints y bred vectors se construyen membresías que permiten estimar la distribución de estados futuros de la atmósfera con un coste inferior al de un ensemble físico equivalente.
- Evaluación de riesgo de eventos extremos: las membresías del ensemble permiten calcular probabilidades de superación de umbrales (por ejemplo, temperaturas extremas o precipitación intensa) en horizontes de medio plazo.
- Investigación sobre incertidumbre de condiciones iniciales: los vectores reproductores centrados permiten aislar y estudiar cómo crecen las perturbaciones iniciales en el modelo neuronal.
- Investigación sobre incertidumbre de modelo: la dispersión entre checkpoints de entrenamiento sirve para caracterizar la incertidumbre estructural del emulador.
- Reproducción y benchmarking de emuladores meteorológicos: los scripts de entrenamiento e inferencia permiten reproducir el pipeline con datos sintéticos y comparar frente a otras arquitecturas de neural operators.
- Docencia y prototipado: la disponibilidad de código Apache 2.0 y datos sintéticos facilita experimentar con SFNO sin depender de acceso a ERA5 completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada.
- GPU recomendadas: no disponible; el framework es PyTorch, por lo que se puede ejecutar en GPUs NVIDIA compatibles con CUDA.
- Cabeza en GPU de consumo: no disponible; depende del tamaño del modelo y de la resolución de la rejilla, que no se especifican.
- Opciones de despliegue: scripts propios de PyTorch (`train.py`, `inference.py`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Arquitectura | Resolucion | Enfoque de ensemble | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SFNO-BVMC | SFNO + checkpoints + bred vectors | 0,25 grados ERA5 | Multiples checkpoints y bred vectors centrados | Apache 2.0 (codigo) | Hugging Face (reproduccion) |
| FourCastNet | Fourier Neural Operator | 0,25 grados ERA5 | Ensemble mediante perturbaciones iniciales | no disponible | Pesos publicos |
| GraphCast | Graph Neural Network | 0,25 grados ERA5 | Ensemble con perturbaciones | no disponible | Pesos publicos |
| Pangu-Weather | Transformer 3D | 0,25 grados ERA5 | No nativo de ensemble | no disponible | Pesos publicos |

La comparativa se limita a características arquitectónicas y de disponibilidad; no se dispone de cifras de rendimiento comparables en la información proporcionada.

## Limitaciones y advertencias

- El repositorio es una reproducción de ingeniería independiente, no los pesos oficiales del paper; los resultados pueden diferir de los publicados originalmente.
- Los pesos oficiales y los datos ERA5 están sujetos a sus propias licencias y términos, distintos de la licencia Apache 2.0 del código de este repositorio.
- El modelo está entrenado exclusivamente con datos ERA5 (1979–2015); su generalización fuera de ese régimen o ante cambios climáticos no está garantizada.
- La información disponible no detalla sesgos específicos, pero los emuladores meteorológicos heredan los sesgos del reanálisis de entrenamiento.
- Riesgo de deriva en pronósticos de largo plazo inherente a los emuladores neuronales; no se documentan métricas de estabilidad más allá del periodo de test (2020).
- El modelo opera sobre campos numéricos globales; no es un modelo de lenguaje y no admite prompts en lenguaje natural.
- La model card está mayoritariamente en inglés y chino; la documentación en castellano no está disponible.
- No se especifican requisitos de hardware ni cifras de latencia, lo que dificulta planificar despliegues en producción.
- Uso comercial permitido por la licencia Apache 2.0 del código, pero sujeto a verificación de las licencias de los datos y pesos originales.

## Enlaces

- Hugging Face: https://huggingface.co/OneScience-Group/SFNO-BVMC
- Paper: https://doi.org/10.5194/gmd-18-5575-2025
