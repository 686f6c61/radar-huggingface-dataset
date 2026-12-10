# OneScience-Group/P2PXML

## Resumen

P2PXML es un framework de aprendizaje geométrico profundo desarrollado por OneScience-Group para predecir la afinidad de unión entre anticuerpo y antígeno, expresada como IC50. A diferencia de los modelos de lenguaje, no procesa texto: recibe como entrada un archivo PDB del anticuerpo y otro del antígeno, y combina información secuencial y estructural tridimensional para producir una predicción de regresión. El modelo se publica bajo licencia MIT y está orientado a flujos de trabajo de descubrimiento de anticuerpos y biología computacional.

La arquitectura es un modelo híbrido de dos ramas paralelas: una rama estructural que construye grafos atómicos a partir de coordenadas PDB y los procesa con GCN, GAT y graph pooling, y una rama secuencial que codifica las secuencias de aminoácidos mediante one-hot encoding, atención, Transformer y cross-attention. Las salidas de regresión de ambas ramas se fusionan para emitir la predicción final de afinidad. El modelo de demostración admite secuencias de hasta 669 aminoácidos para el anticuerpo y 3102 para el antígeno.

Es relevante en el contexto actual de IA para ciencias de la vida porque aborda una tarea crítica en el diseño de terapias: estimar la fuerza de unión anticuerpo-antígeno sin recurrir exclusivamente a métodos experimentales costosos. El paquete incluye pesos preentrenados, código adaptado, datos de ejemplo y un conjunto de datos estructural con 8475 registros, 655 estructuras PDB de anticuerpos y 469 de antígenos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida de dos ramas: GCN + GAT + graph pooling (estructural) y atención + Transformer + cross-attention (secuencial) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; longitudes máximas de secuencia: anticuerpo 669 aa, antígeno 3102 aa |
| Tipos de cuantización | no disponible; el modelo y las características de grafo usan float64 |
| Idiomas soportados | en (etiqueta de la model card; la entrada real son secuencias de aminoácidos y estructuras PDB) |
| Licencia | MIT |
| Formato de pesos | `.pth` (PyTorch); pesos en `weight/model_weights.pth` |
| Framework | PyTorch + PyTorch Geometric |
| Tarea | Regresión (predicción de IC50) |
| Tamaño del repositorio | 3,1 GB |
| Entrada | Un archivo PDB de anticuerpo y un archivo PDB de antígeno |

## Arquitectura y entrenamiento

El modelo combina dos ramas paralelas. La rama estructural construye grafos de anticuerpo y antígeno a partir de las coordenadas atómicas del PDB y extrae representaciones mediante capas GCN y GAT con graph pooling. La rama secuencial extrae las secuencias de aminoácidos de los propios archivos PDB, aplica one-hot encoding y modela representaciones a nivel de secuencia e interacción mediante módulos de atención, Transformer y cross-attention. Las salidas de regresión de ambas ramas se fusionan para producir la predicción de afinidad de unión.

El conjunto de datos estructural de referencia (`P2PXML_Structure`) contiene 8475 registros anticuerpo-antígeno, con 655 estructuras PDB de anticuerpos y 469 de antígenos; el dataset completo está publicado en Zenodo (registro 11531319). No se detallan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron etapas de RLHF o DPO, algo por otra parte poco habitual en modelos de regresión biológica. Tampoco se especifican innovaciones como decodificación especulativa o atención lineal, que no aplican a este tipo de arquitectura.

## Capacidades

- Predicción de afinidad de unión anticuerpo-antígeno en términos de IC50 a partir de estructuras PDB.
- Extracción automática de secuencias de aminoácidos desde los archivos PDB de entrada.
- Modelado conjunto de información estructural 3D (coordenadas atómicas) e información secuencial 1D.
- Modelado de interacciones anticuerpo-antígeno mediante cross-attention entre ambas ramas.
- Regresión cuantitativa continua (no clasificación) sobre pares anticuerpo-antígeno.
- Soporte de ejecución en CPU, CUDA, ROCm y DTK (aceleradores DCU), según la model card.
- Compatibilidad con PyTorch Geometric para inferencia y entrenamiento.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión ni audio; no es un modelo generativo de texto.

## Casos de uso

- Predicción de afinidad anticuerpo-antígeno: dado un par de archivos PDB, el modelo devuelve un valor de IC50 estimado, lo que permite priorizar candidatos antes de ensayos experimentales.
- Cribado de candidatos de anticuerpos: comparar las predicciones de afinidad de múltiples pares anticuerpo-antígeno para ordenar candidatos por tendencia de unión, usando la rama estructural para capturar diferencias conformacionales.
- Reproducción del método P2PXML: entrenar o evaluar el modelo con el dataset oficial `P2PXML_Structure` para replicar los resultados del artículo asociado.
- Validación de compatibilidad de hardware: verificar la inferencia y el entrenamiento de PyTorch Geometric en entornos SCNet DCU con DTK, tal como propone la propia model card.
- Análisis de interacciones en ingeniería de anticuerpos: estudiar cómo cambios en la secuencia o en la estructura del anticuerpo alteran la afinidad predicha, gracias a la rama secuencial con cross-attention.
- Filtrado previo en pipelines de descubrimiento de fármacos: integrar el modelo como etapa de scoring in silico que reduzca el número de pares que pasan a validación experimental.
- Docencia e investigación en biología computacional: usar los ejemplos incluidos (`10-1074.pdb` y `0013095_2_11.pdb`) y el notebook de demostración para reproducir el flujo completo de inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma numérica; depende del número de átomos de las estructuras de anticuerpo y antígeno y del tamaño de lote de entrenamiento.
- El modelo y las características de grafo usan float64, lo que duplica el consumo de memoria frente a float32 y eleva los requisitos tanto de memoria de dispositivo como de memoria host.
- GPU o DCU recomendadas para inferencia y entrenamiento; la CPU solo se aconseja para validación funcional, ya que la construcción de grafos PDB y el cómputo son notablemente más lentos.
- Compatibilidad declarada con dispositivos CUDA, ROCm y DTK (DCU) soportados por PyTorch.
- Cabe en GPU de consumo: no disponible; la viabilidad depende del tamaño de las estructuras de entrada.
- Opciones de despliegue: inferencia mediante el paquete `onescience[bio-gpu]` o `onescience[bio-dcu]`, notebook de Jupyter (`scripts/smoke/P2PXML_Demonstration_SCNet.ipynb`) y entorno online OneCode. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este modelo.
- Latencia y throughput: no disponibles.
- Almacenamiento: el entrenamiento con el dataset completo genera cachés de grafos y checkpoints, por lo que requiere bastante más espacio en disco que la inferencia de una sola muestra.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de predicción de afinidad anticuerpo-antígeno con datos de parámetros, contexto o rendimiento que permitan una comparación rigurosa.

## Limitaciones y advertencias

- Modelo especializado en una única tarea de regresión biológica; no es un modelo de lenguaje y no puede usarse para generación de texto, código ni conversación.
- Las predicciones de IC50 son estimaciones in silico y no sustituyen la validación experimental.
- Riesgo de alucinación no aplica en el sentido habitual, pero sí existe riesgo de predicciones poco fiables fuera de la distribución de entrenamiento (anticuerpos o antígenos con estructuras atípicas).
- Límites de longitud de secuencia del modelo de demostración: 669 aminoácidos para el anticuerpo y 3102 para el antígeno; secuencias más largas pueden no procesarse correctamente.
- Requiere archivos PDB válidos con coordenadas atómicas; la calidad de la estructura de entrada condiciona directamente la predicción.
- El uso de float64 incrementa los requisitos de memoria y puede limitar el tamaño de lote en GPUs de consumo.
- Idiomas: la etiqueta de la model card indica inglés, pero la entrada real son secuencias de aminoácidos y estructuras, no texto en lenguaje natural.
- Licencia MIT: permite uso comercial, pero conviene revisar las condiciones del dataset de Zenodo y de las dependencias (`onescience`, PyTorch Geometric) por separado.
- Repositorio con pocas descargas (17) y ningún like en el momento de la consulta; madurez y soporte de la comunidad limitados.
- No se han publicado benchmarks en la información disponible, por lo que el rendimiento real frente a alternativas no puede verificarse.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OneScience-Group/P2PXML
- Artículo: https://doi.org/10.1016/j.jsb.2025.108257
- Dataset en Zenodo: https://zenodo.org/records/11531319
- Entorno online OneCode: https://web-2069360198568017922-iaaj.ksai.scnet.cn:58043/home
