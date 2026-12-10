# OneScience-Group/GCRM-ConvectionNN

## Resumen

GCRM-ConvectionNN es una red neuronal diseñada para aprender las tendencias de calentamiento y humidificación convectivas en columnas atmosféricas, y para diagnosticar inestabilidades propagantes mediante funciones de respuesta lineal y espectros de ondas de gravedad. El modelo se enmarca en el proyecto OneScience, una iniciativa de reproducción e ingeniería de modelos científicos abiertos, y está orientado a la investigación en parametrización de la convección en modelos globales de resolución de nubes (GCRM) y al análisis de estabilidad en línea de esquemas físicos basados en aprendizaje automático.

El método subyacente procede del artículo "Interpreting and Stabilizing Machine-Learning Parametrizations of Convection" (JAS, DOI 10.1175/JAS-D-20-0082.1), desarrollado por equipos de Vulcan Inc., la Universidad de California Irvine, la Universidad de Columbia y la Universidad de Washington. Aquel trabajo entrenó y analizó redes neuronales con simulaciones de nubes SAM casi globales de grano grueso y simulaciones climáticas superparametrizadas SPCAM, y es la referencia metodológica de esta implementación.

Es relevante ahora porque aborda uno de los problemas abiertos de la física híbrida con machine learning: la inestabilidad de los esquemas de convección aprendidos cuando se acoplan en línea con un modelo atmosférico. El repositorio es una reproducción de ingeniería independiente: incluye código de entrenamiento, inferencia, diagnóstico espectral y evaluación, pero no incorpora pesos preentrenados oficiales ni los datos del artículo. La información disponible no detalla la arquitectura exacta de la red ni el número de parámetros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal (detalles de capas no disponibles); framework PyTorch |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada de 70 valores por columna atmosférica (34 niveles de energía estática de agua total y hielo líquido, SST e insolación en el techo de la atmósfera) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (documentación y etiquetas del repositorio) |
| Licencia | Apache 2.0 |
| Formato de pesos | checkpoint PyTorch (`.pt`); no se incluyen pesos preentrenados en `weight/` |

## Arquitectura y entrenamiento

La información disponible describe el modelo como una red neuronal implementada en PyTorch que mapea columnas termodinámicas de 34 niveles a tendencias de calentamiento y humidificación (Q1/Q2) también de 34 niveles, es decir, una entrada de 70 valores y una salida de 68 valores por columna, con intervalos de tres horas. No se especifican el número de capas, las dimensiones ocultas, las funciones de activación ni el total de parámetros. El repositorio incluye utilidades para calcular funciones de respuesta lineal mediante diferenciación automática, ablaciones de la parte superior de la entrada y espectros de ondas bidimensionales, que son el núcleo del diagnóstico de estabilidad.

El entrenamiento utiliza error cuadrático medio ponderado por masa y un regularizador de balance configurable de 20 miembros, y valida las dimensiones 70/68 y las versiones de datos. Soporta entrenamiento distribuido con `torchrun` (por ejemplo, 8 procesos en un nodo). Los datos de entrenamiento del artículo original provienen de simulaciones SAM de grano grueso casi globales y de SPCAM; sin embargo, este repositorio solo incluye un pequeño conjunto de muestras sintéticas generadas con `scripts/fake_data.py` para validar el flujo de trabajo, y el autor advierte explícitamente que no representan la distribución oficial, la escala de entrenamiento ni el rendimiento del artículo. No se documentan fases de RLHF ni DPO, algo esperable en un modelo de regresión física.

## Capacidades

- Predicción de tendencias convectivas: genera Q1 (calentamiento) y Q2 (humidificación) a partir de columnas termodinámicas de 34 niveles.
- Diagnóstico de estabilidad: cálculo de funciones de respuesta lineal (LRF) mediante diferenciación automática y recuento de modos propagantes peligrosos.
- Análisis espectral: espectros de ondas bidimensionales y comparación entre configuración completa y con ablación de la entrada superior.
- Métricas de evaluación: MSE ponderado por masa, crecimiento máximo y velocidad de propagación máxima.
- Entrenamiento multi-GPU y checkpointing mediante `torchrun`.
- Ejecución en entornos ModelScope/OneCode y validación de datos estructurados.
- No dispone de generación de texto, tool calling, capacidades de agente, visión ni audio; es un modelo numérico de regresión científica.
- Idiomas: solo inglés en documentación y etiquetas.

## Casos de uso

- Parametrización de convección en GCRM: el modelo sustituye o complementa el esquema convectivo tradicional prediciendo tendencias de calentamiento y humidificación por columna, lo que permite acoplar física aprendida en modelos de resolución de nubes.
- Diagnóstico de estabilidad en línea: mediante las LRF y el recuento de modos propagantes peligrosos, se puede evaluar si un esquema aprendido acoplado a un modelo atmosférico desarrollará inestabilidades numéricas antes de lanzar simulaciones largas.
- Estabilización de esquemas de machine learning: el regularizador de balance de 20 miembros y las ablaciones de entrada permiten identificar qué componentes de la entrada contribuyen a comportamientos inestables y rediseñar el esquema.
- Investigación en espectros de ondas de gravedad: el análisis espectral bidimensional sirve para comparar la propagación de ondas generadas por la convección parametrizada frente a las simulaciones de referencia.
- Reproducción y docencia: el flujo completo (datos sintéticos, entrenamiento, inferencia, evaluación y visualización) permite validar la metodología en entornos docentes o de prototipado sin necesidad de datos de producción.
- Validación de infraestructura AI4S: el repositorio sirve como prueba de extremo a extremo de pipelines de entrenamiento distribuido con `torchrun` y de ejecución en plataformas OneCode/ModelScope.
- Pruebas de integración en modelos climáticos: los checkpoints generados pueden emplearse como componente de pruebas en acoplamientos experimentales, siempre que se asuma que no son pesos oficiales del artículo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica que los resultados obtenidos con datos sintéticos validan únicamente el flujo de ingeniería y no representan el rendimiento formal del artículo. El repositorio calcula MSE ponderado por masa, número de modos propagantes peligrosos, crecimiento máximo y velocidad de propagación máxima, pero no se proporcionan valores numéricos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del modelo no se documenta. Al tratarse de una red de regresión sobre vectores de 70 entradas, la huella debería ser reducida, pero no se confirma con datos.
- GPU recomendada: se recomienda GPU o DCU; no se especifican modelos concretos (A100, H100, RTX 4090, etc.).
- CPU: válida para validación de conectividad con la configuración de muestra pequeña por defecto.
- DCU: requiere DTK 25.04.2 o superior, o la versión recomendada por OneScience para el clúster.
- Despliegue: scripts propios de PyTorch (`scripts/train.py`, `scripts/inference.py`, `scripts/result.py`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Entrenamiento distribuido: `torchrun` con configuración de ejemplo de 8 procesos por nodo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GCRM-ConvectionNN | Red neuronal de parametrización convectiva | no disponible | 70 valores por columna (34 niveles) | Apache 2.0 | Repositorio de ingeniería sin pesos oficiales |
| Esquemas convectivos tradicionales (p. ej. Zhang-McFarlane, Tiedtke) | Parametrización física determinista | no aplica | columnas atmosféricas | según modelo anfitrión | Ampliamente disponibles en modelos climáticos |
| Parametrizaciones neuronales del artículo original (JAS D-20-0082) | Redes neuronales de convección | no disponible | columnas de 34 niveles | según publicación | Pesos no incluidos en este repositorio |

No se dispone de datos de rendimiento comparables entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- No se incluyen pesos preentrenados oficiales: el checkpoint generado a partir de datos sintéticos no es el checkpoint del artículo y no debe usarse para resultados científicos.
- Los datos de entrenamiento incluidos son sintéticos y no representan la distribución, la escala ni el rendimiento del paper original.
- El repositorio es una reproducción de ingeniería independiente; el uso de código, pesos oficiales y datos queda sujeto a las licencias de sus proyectos respectivos.
- No se documentan sesgos específicos, pero al ser un modelo entrenado con simulaciones atmosféricas, heredaría los sesgos de los esquemas y reanálisis empleados en el artículo original.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí existe riesgo de extrapolación fuera de la distribución de columnas termodinámicas de entrenamiento.
- Limitación idiomática: documentación y etiquetas solo en inglés.
- No es un modelo de lenguaje: no soporta tool calling, agentes, visión ni generación de texto.
- Para producción climática sería necesario reentrenar con datos oficiales y validar la estabilidad acoplada; el flujo incluido solo valida la ingeniería.

## Enlaces

- Hugging Face: https://huggingface.co/OneScience-Group/GCRM-ConvectionNN
- Artículo: https://doi.org/10.1175/JAS-D-20-0082.1
- Repositorio OneScience en GitHub: https://github.com/onescience-ai/OneScience
- Repositorio de skills en GitHub: https://github.com/onescience-ai/oneskills
- Repositorio OneScience en Gitee: https://gitee.com/onescience-ai/onescience
- Repositorio de skills en Gitee: https://gitee.com/onescience-ai/oneskills
- Entorno OneCode: https://web-2069360198568017922-iaaj.ksai.scnet.cn:58043/home
