# xli431/EgoOddball-WristPredictor

## Resumen

EgoOddball-WristPredictor es una cabeza de predicción (forecasting head) publicada por xli431 que estima la posición de la muñeca izquierda en 3D con 0,5 segundos de antelación a partir de características egocéntricas extraídas de vídeo con el codificador congelado V-JEPA 2 (ViT-L, FPC64, 256). No es un modelo generativo ni un transformer entrenado de nuevo: es un pipeline de regresión ajustado sobre características pooled de 1.024 dimensiones, que estandariza cada característica, proyecta a 32 componentes principales y aplica una regresión ridge con penalización de 10.

El artefacto publicado es mínimo (el repositorio ocupa 0,0 GB) y solo contiene el escalador, la transformación PCA y los coeficientes de regresión en formato NumPy; no incluye el codificador V-JEPA 2 ni grabaciones. Se ejecuta en CPU con `numpy>=1.22` y acepta arrays de forma `(..., 1024)` que devuelve como `(..., 3)` en el marco de cámara del instante de predicción.

Es relevante como pieza reproducible y auditable de un estudio exploratorio sobre detección temprana de fallos en robots con visión egocéntrica (EgoOddball), publicado en arXiv:2611.38981, y porque separa explícitamente el problema de extracción de características (costoso, GPU, V-JEPA 2) del de predicción de trayectoria (barato, CPU, regresión lineal). Aun así, la evidencia experimental es muy limitada: diez grabaciones de HoloAssist, de las cuales solo dos sesiones de test produjeron 232 predicciones (194 puntuables).

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Regresión ridge sobre PCA (32 componentes) aplicada a características pooled de V-JEPA 2 (ViT-L, FPC64, 256) |
| Parámetros totales | No disponible (cabeza de regresión; el recuento exacto de coeficientes no se publica) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica como ventana de texto; la extracción muestrea 16 fotogramas en una rejilla de 16 Hz que termina en el instante de lanzamiento (1 s de historial aproximadamente) |
| Tipos de cuantización | No disponible (los coeficientes se almacenan como arrays NumPy en coma flotante; no se documentan variantes cuantizadas) |
| Idiomas soportados | en (etiqueta declarada; la salida es numérica, no textual) |
| Licencia | No disponible |
| Formato de pesos | NumPy (`.npy`/`.npz` implícito en el archivo del repositorio); el codificador V-JEPA 2 asociado usa safetensors en `facebook/vjepa2-vitl-fpc64-256` |

## Arquitectura y entrenamiento

La cabeza es un estimador lineal en dos etapas: estandarización por característica, proyección a 32 componentes principales y regresión ridge con penalización 10. La entrada son 1.024 características pooled producidas por el codificador V-JEPA 2 congelado (`facebook/vjepa2-vitl-fpc64-256`, revisión fijada `b3c1679b7c34d3255ef3547f27c7b226aefab26f`), y la salida son tres coordenadas XYZ de la muñeca izquierda 0,5 s en el futuro, expresadas en el marco de cámara del instante de predicción. El helper `extract.py` muestrea 16 fotogramas en una rejilla de 16 Hz terminando en el tiempo de lanzamiento, redimensiona el lado corto a 292 píxeles, recorta centralmente a 256 × 256, aplica normalización ImageNet y promedia los tokens del codificador. Un método opcional `encoder.cues` usa 24 fotogramas pasados para calcular entradas de calidad y residuo del estudio de fiabilidad complementario.

El ajuste se realizó sobre las primeras 60 segundos de diez grabaciones de HoloAssist: cuatro sesiones aportaron 337 ventanas válidas de entrenamiento; dos sesiones de desarrollo y dos de calibración se reservaron para el estudio de fiabilidad posterior; y dos sesiones de test generaron 232 predicciones, de las cuales 194 tenían referencia de muñeca válida dentro de la tolerancia temporal. No se documenta entrenamiento con RLHF/DPO ni reentrenamiento del codificador: V-JEPA 2 permanece congelado. La extracción original usó GPU con soporte bfloat16, PyTorch, OpenCV y Transformers 4.57.1, pero el autor advierte que la ruta de extracción no se volvió a ejecutar durante la exportación del repositorio. El resultado principal reportado es un error medio de punto final en 3D de 0,076004 en unidades nativas, con una diferencia máxima de coordenada inferior a 1e-6 frente al pipeline guardado sobre características en caché.

## Capacidades

- Predicción de la posición 3D de la muñeca izquierda a +0,5 s en el marco de cámara, a partir de características egocéntricas de V-JEPA 2.
- Consumo de arrays de forma arbitraria `(..., 1024)`, lo que permite procesar lotes de ventanas sin cambiar el código.
- Ejecución en CPU con NumPy puro, sin dependencias de PyTorch para la inferencia de la cabeza.
- Extracción opcional de características desde RGB mediante `extract.py` (requiere CUDA, PyTorch, OpenCV y Transformers 4.57.1, y descarga el checkpoint fijado de V-JEPA 2).
- Cálculo opcional de señales de calidad y residuo con `encoder.cues` sobre 24 fotogramas pasados, orientado al estudio de fiabilidad asociado.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión generativa, audio ni diálogo multilingüe: la salida es exclusivamente numérica.

## Casos de uso

- Predicción de trayectoria de la mano en entornos de asistencia remota: dado un flujo egocéntrico de un operario con gafas o cámara de casco, la cabeza estima dónde estará su muñeca izquierda medio segundo después, lo que permite anticipar gestos de señalización o de agarre en sistemas de teleasistencia.
- Detección temprana de anomalías en manipulación: comparar la predicción a +0,5 s con la posición observada en el siguiente fotograma genera un residuo que sirve como señal de alarma en tareas de montaje o cocina, en la línea del estudio EgoOddball sobre avisos tempranos de fallo.
- Componente de un bucle de supervisión de robots colaborativos: integrar la salida XYZ en un módulo de monitorización que frene o module el movimiento del robot cuando la trayectoria prevista de la mano humana entra en una zona de riesgo.
- Análisis offline de grabaciones de procedimientos: procesar corpus de vídeo egocéntrico para anotar automáticamente la evolución de la mano izquierda y construir estadísticas de movimiento por tarea.
- Evaluación comparativa de codificadores de vídeo: al mantener fija la cabeza de regresión, se puede sustituir la fuente de características (por ejemplo, otro checkpoint de V-JEPA 2 u otro encoder visual) y medir el efecto sobre el error de punto final en 3D.
- Prototipado rápido en portátil sin GPU: al residir toda la predicción en NumPy, es posible validar pipelines de características en caché en un portátil antes de invertir en la extracción con GPU.
- Docencia e investigación reproducible: la separación entre codificador congelado y cabeza lineal facilita explicar y auditar un flujo completo de visión egocéntrica con resultados verificables byte a byte.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Los únicos datos cuantitativos proporcionados son los del informe de verificación del propio estudio:

| Medición | Resultado |
|---|---:|
| Error medio de punto final 3D (unidades nativas) | 0,076004 |
| Ventanas de test puntuables | 194 / 232 |
| Diferencia máxima de coordenada frente al pipeline guardado con características en caché | < 1e-6 |
| Cumplimiento del plazo de 100 ms en el pipeline original de RGB en caché | 0 de todas las consultas de test |

No hay cifras de MMLU, HumanEval, GSM8K ni de benchmarks de robótica estándar, y el autor no compara con modelos alternativos en la información disponible.

## Requisitos de hardware

- Inferencia de la cabeza: CPU únicamente, con `numpy>=1.22`. El coste es despreciable (una matriz de proyección y un producto escalar sobre 1.024 características), por lo que cabe en cualquier portátil.
- Extracción de características desde RGB: requiere GPU con soporte bfloat16, PyTorch, OpenCV y Transformers 4.57.1, más la descarga del checkpoint `facebook/vjepa2-vitl-fpc64-256`; el autor no especifica VRAM concreta. Por el tamaño del ViT-L y el muestreo de 16 fotogramas a 256 × 256, se sitúa en la gama de GPU de centro de datos o consumer de gama alta, aunque no hay cifras publicadas.
- Cabe en GPU consumer: la cabeza sí, en cualquier equipo; el codificador, no verificado en la información disponible.
- Opciones de despliegue: ejecución directa con `python wrist_predictor.py` o importando `predict` desde `wrist_predictor`; el repositorio declara `inference: false` en metadatos. No hay integración documentada con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de artefacto.
- Latencia y throughput: no disponible. Como referencia, el pipeline original con RGB en caché no cumplió el plazo de 100 ms en ninguna consulta de test, según el autor.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de predicción de trayectoria de muñeca ni resultados frente a alternativas; el propio autor remite a una colección de modelos relacionados y a una demo comparativa en Spaces, pero no se aportan cifras de esos otros modelos.

## Limitaciones y advertencias

- Evidencia experimental mínima: el ajuste usa 337 ventanas de entrenamiento procedentes de cuatro sesiones y la evaluación se limita a dos sesiones de test (232 predicciones, 194 puntuables). El autor advierte explícitamente de que estos resultados no establecen transferencia a nuevos participantes, sensores ni tareas de control robótico.
- Unidades no verificadas: el error de 0,076004 se expresa en unidades nativas de HoloAssist y no se ha verificado de forma independiente su equivalencia en metros, por lo que no debe interpretarse como precisión métrica.
- Dependencia del codificador: la cabeza solo es válida para características producidas por la revisión fijada de `facebook/vjepa2-vitl-fpc64-256`; cambiar de checkpoint o de preprocesado invalida los coeficientes.
- Evaluación con características en caché: las métricas se obtuvieron sobre salidas almacenadas del codificador, no sobre el pipeline completo de RGB en tiempo real.
- Reproducibilidad de la extracción: el autor indica que la ruta de extracción (`extract.py`) no se volvió a ejecutar durante la exportación del repositorio.
- Licencia no disponible: no se declara licencia, por lo que no puede asumirse uso comercial ni redistribución sin consultar al autor.
- Alcance muy restringido: una sola articulación (muñeca izquierda), un único horizonte temporal (+0,5 s), un único dominio (vídeo egocéntrico de HoloAssist) y salida exclusivamente numérica; no hay soporte multilingüe, de agentes ni de herramientas.
- Riesgo de alucinación: no aplica en sentido generativo, pero sí existe riesgo de extrapolación silenciosa si se alimentan características fuera de la distribución de entrenamiento, sin señal de confianza calibrada más allá del estudio de fiabilidad complementario.
- Sesgos: no disponibles; no se documenta análisis de sesgo por participante, género, iluminación o tipo de sensor.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/xli431/EgoOddball-WristPredictor
- Codificador V-JEPA 2 congelado: https://huggingface.co/facebook/vjepa2-vitl-fpc64-256
- Revisión fijada del codificador: https://huggingface.co/facebook/vjepa2-vitl-fpc64-256/tree/b3c1679b7c34d3255ef3547f27c7b226aefab26f
- Artículo EgoOddball (arXiv:2611.38981): https://arxiv.org/abs/2611.38981
- Toolkit EgoOddball en GitHub: https://github.com/xli431/egooddball-benchmark
- Cuaderno de demostración en CPU (Space): https://huggingface.co/spaces/xli431/Robot-Model-Finder/blob/main/EgoOddball-WristPredictor.ipynb
- Apertura del cuaderno en Colab: https://colab.research.google.com/#fileId=https://huggingface.co/spaces/xli431/Robot-Model-Finder/blob/main/EgoOddball-WristPredictor.ipynb
- Comparador de los seis modelos en el Space: https://huggingface.co/spaces/xli431/Robot-Model-Finder
- Colección de modelos relacionados: https://huggingface.co/collections/xli431/motion-forecasting-and-reliability
- Conjunto de datos HoloAssist: https://holoassist.github.io/
- Resultados de verificación: `verification.json` (dentro del repositorio)
