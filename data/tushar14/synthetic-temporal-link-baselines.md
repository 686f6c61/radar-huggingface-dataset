# Tushar14/synthetic-temporal-link-baselines

## Resumen

`Tushar14/synthetic-temporal-link-baselines` es un repositorio de Hugging Face que no contiene un modelo de lenguaje, sino dos clasificadores ligeros entrenados de forma independiente con NumPy para una tarea de predicción de enlaces temporales sobre datos sintéticos. Los modelos son una regresión logística y un perceptrón multicapa con una única capa oculta de 12 unidades y activación tanh. Ambos puntúan candidatos de colaboración generados de forma simulada a partir de cinco características de grafo y temáticas previas al año de predicción.

El interés del repositorio es metodológico: sirve como demostración de viabilidad y como línea base reproducible, no como resultado de investigación ni como herramienta para uso real. Los pesos y los parámetros de normalización se guardan como JSON plano en lugar de código serializado con pickle, lo que reduce el riesgo de ejecución de código arbitrario al cargar los artefactos. La tarjeta del autor indica explícitamente que los datos de entrenamiento y evaluación son simulados y que los modelos no deben emplearse para decisiones sobre personas reales, empleo o colaboraciones de investigación.

El conjunto de prueba contiene 1.812 filas candidato-año con 96 resultados positivos (prevalencia del 5,30 %). El rendimiento es moderado y coherente con una señal sintética débil: ROC AUC de 0,6845 para la regresión logística y 0,6862 para el MLP, con precisión media de 0,1010 y 0,1185 respectivamente, frente a una referencia aleatoria esperada de 0,0530.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Regresion logistica y perceptron multicapa (1 capa oculta, 12 unidades, activacion tanh); implementacion en NumPy |
| Parametros totales | No disponible en cifras absolutas; el MLP tiene 5 entradas x 12 unidades ocultas + 12 sesgos + 12 x 1 salida + 1 sesgo = 85 parametros entrenables; la regresion logistica tiene 6 |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica; entrada tabular de 5 caracteristicas ordenadas por fila |
| Tipos de cuantizacion | No disponible (pesos en coma flotante dentro de JSON plano) |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | No disponible |
| Formato de pesos | JSON plano con pesos y parametros de normalizacion (media y desviacion tipica) |

## Arquitectura y entrenamiento

La regresion logistica calcula la probabilidad como sigmoid(x @ weights + bias) tras estandarizar las cinco características con la media y la desviación típica guardadas en el JSON. El MLP aplica sigmoid(tanh(x @ hidden_weights + hidden_bias) @ output_weights + output_bias) sobre la misma entrada estandarizada. La estandarización se ajusta únicamente con el conjunto de entrenamiento, lo que evita fuga de información entre particiones.

La selección de hiperparámetros y de modelo se realizó por pérdida logarítmica (log loss) sobre validación. No se dispone de información sobre el volumen de datos de entrenamiento, la composición exacta del generador sintético ni sobre el uso de técnicas de regularización más allá de lo descrito. El autor señala que se empleó asistencia de IA durante el desarrollo y que la reproducibilidad completa se obtiene ejecutando `python train.py` con NumPy 2, con resultados por partición en `metrics.json`.

## Capacidades

- Clasificación binaria tabular de pares candidato-año para predicción de enlaces temporales sobre grafos sintéticos.
- Puntuación de candidatos de colaboración a partir de cinco características de grafo y temáticas previas al año objetivo.
- Inferencia determinista y ligera en CPU con NumPy 2, sin dependencias de frameworks de aprendizaje profundo.
- Carga segura de artefactos: pesos y normalización en JSON, sin pickle ni código ejecutable embebido.
- Reproducción completa del pipeline de datos y ajuste mediante un único script (`train.py`).
- No soporta generación de texto, razonamiento, código, visión, audio, tool calling, agentes ni capacidades multilingües.

## Casos de uso

- Docencia y formación en predicción de enlaces: el repositorio permite ilustrar el flujo completo (generación de datos sintéticos, estandarización sin fuga, ajuste, selección por validación y evaluación en test) con código mínimo y sin GPU.
- Línea base de referencia en experimentos académicos: sirve para comparar métodos más complejos de predicción de enlaces temporales contra dos baseline triviales con métricas ya publicadas (AP, ROC AUC y Brier).
- Verificación de pipelines de evaluación: las 1.812 filas de test y los 96 positivos permiten comprobar que una implementación de métricas de ranking y calibración reproduce los valores de `metrics.json`.
- Pruebas de integración de carga segura de modelos: al usar JSON plano en lugar de pickle, es útil para validar flujos de despliegue que exigen evitar deserialización de código arbitrario.
- Prototipado de sistemas de puntuación de candidatos en entornos restringidos: la inferencia en NumPy puro encaja en contenedores sin GPU ni librerías de deep learning.
- Auditoría de calibración probabilística: el Brier score (0,04888 para el MLP y 0,04919 para la logística) permite practicar el análisis de calibración frente a una prevalencia base del 5,30 %.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el conjunto de test sintético retenido de 2024-2025 (1.812 filas candidato-año, 96 positivos, prevalencia del 5,30 %):

| Metrica | Regresion logistica | MLP (12 unidades ocultas) |
|---|---:|---:|
| Average precision | 0,1010 | 0,1185 |
| ROC AUC | 0,6845 | 0,6862 |
| Brier score | 0,04919 | 0,04888 |
| Prevalencia de positivos en test | 0,0530 | 0,0530 |

La prevalencia de positivos (0,0530) es la referencia de average precision esperada para un ranking aleatorio. El autor no proporciona intervalos de confianza ni resultados sobre datos reales.

## Requisitos de hardware

- VRAM estimada para inferencia: 0 GB; los modelos son de 85 y 6 parámetros entrenables y se ejecutan en CPU.
- GPU recomendadas: no se requiere GPU; cualquier CPU con Python y NumPy 2 es suficiente.
- Compatibilidad con GPU de consumo: no aplica, ya que no hay dependencia de aceleración por hardware.
- Opciones de despliegue: ejecución directa con NumPy 2 mediante `python train.py`; no consta soporte de vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: no disponibles de forma explícita; por el tamaño de los artefactos (JSON con decenas de valores) la inferencia sobre 1.812 filas es del orden de milisegundos en CPU.

## Comparativa con modelos similares

No se ha encontrado en la información disponible una comparativa con otros modelos o repositorios de la misma categoría (baselines de predicción de enlaces temporales en NumPy). A modo de referencia interna, la comparativa entre los dos modelos incluidos es la siguiente:

| Modelo | Parametros entrenables | ROC AUC | Average precision | Brier score | Formato |
|---|---:|---:|---:|---:|---|
| Regresion logistica | 6 | 0,6845 | 0,1010 | 0,04919 | JSON |
| MLP (12 ocultas, tanh) | 85 | 0,6862 | 0,1185 | 0,04888 | JSON |

## Limitaciones y advertencias

- Los datos de entrenamiento y evaluación son íntegramente simulados; no hay evidencia de generalización a grafos reales.
- La model card advierte explícitamente de que los modelos no deben usarse para decisiones sobre personas reales, empleo ni colaboraciones de investigación.
- No se proporcionan intervalos de confianza, lo que limita la interpretación de las diferencias entre ambos modelos (ROC AUC con una diferencia de 0,0017).
- La licencia no está disponible, por lo que no puede asumirse permiso para uso comercial o redistribución.
- No se especifican los idiomas soportados ni metadatos de idioma, algo esperable al no ser un modelo de lenguaje.
- No hay información sobre sesgos del generador sintético ni sobre la distribución de las cinco características de entrada.
- El autor califica el trabajo como demostración de viabilidad y no como resultado de tesis; se empleó asistencia de IA en el desarrollo.
- Al ser artefactos JSON planos, los modelos no son compatibles con ecosistemas estándar de despliegue (transformers, vLLM, ONNX) sin envoltorio propio.

## Enlaces

- Hugging Face: https://huggingface.co/Tushar14/synthetic-temporal-link-baselines
