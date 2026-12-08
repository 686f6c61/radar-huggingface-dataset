# RozanskiT/exojax-intensity-v2-spectral-basis-mlp-medium

## Resumen

ExoJAX intensity v2 · Spectral basis MLP medium es un emulador neuronal de intensidad específica emergente para espectroscopia de atmósferas exoplanetarias en la banda K. Lo desarrolla RozanskiT dentro del ecosistema ExoJAX y se distribuye a través de la librería `astro-emulators-toolkit`. El modelo sustituye el cálculo radiativo completo de ExoJAX por una red neuronal que predice la intensidad específica absoluta en función del ángulo de visión, devolviendo un canal de intensidad que incluye las líneas espectrales, expresado por unidad de número de onda en erg s⁻¹ cm⁻² sr⁻¹ (cm⁻¹)⁻¹.

La arquitectura es una MLP de base espectral: cuatro capas de 256 unidades con activación SiLU que predicen 128 coeficientes a partir de ocho parámetros atmosféricos físicos, y una base y media aprendidas que reconstruyen 18.000 intensidades logarítmicas nativas correspondientes a cuatro chips de la banda K. El modelo tiene 2.554.576 parámetros y se entrenó con 1.000.000 de actualizaciones SOAP sobre 1.000.000 de atmósferas simuladas (seed-2), alcanzando un RMSE de test de 0,003480 dex en log₁₀ de intensidad sobre 10.000 atmósferas separadas (seed-1) y los 18.000 píxeles nativos.

Su relevancia radica en que permite acelerar la inferencia de parámetros atmosféricos y la evaluación de verosimilitudes en pipelines de ajuste espectral, reduciendo el coste computacional frente a la integración radiativa directa. Está pensado como componente de un modelo de observación mayor: la integración de disco y la respuesta instrumental quedan fuera del ámbito del emulador. La versión publicada es v0.1.0, con pesos finales tras el entrenamiento completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLP de base espectral (spectral basis MLP): 4 capas de 256 unidades SiLU → 128 coeficientes → reconstrucción sobre base aprendida |
| Parametros totales | 2.554.576 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada de 8 parámetros físicos y vector de longitudes de onda (Q píxeles) |
| Tipos de cuantizacion | no disponible (pesos en precisión completa, JAX float64) |
| Idiomas soportados | no disponible (modelo numérico, no lingüístico) |
| Licencia | MIT |
| Formato de pesos | bundle de `astro-emulators-toolkit` (JAX); no disponible en safetensors/GGUF |
| Libreria | astro-emulators-toolkit |
| Entradas | T₀ [K], α, log₁₀ VMR de CO, H₂O, CH₄, HF, log₁₀(p_cloud/bar), μ = cos θ |
| Salida | log₁₀ intensidad específica (dex), normalizada min-max |
| Cobertura espectral | 4 chips en banda K: ~22866–23008, 23028–23166, 23183–23316, 23332–23459 Å |
| Píxeles nativos | 18.000 |
| RMSE de test | 0,003480 dex (log₁₀ intensidad) |

## Arquitectura y entrenamiento

El modelo es una red neuronal densa que actúa como emulador de una base espectral. Cuatro capas de 256 unidades con activación SiLU reciben los ocho parámetros físicos (previamente escalados min-max) y producen 128 coeficientes. Una media y una base aprendidas, inicializadas mediante PCA sobre 512 espectros de entrenamiento, reconstruyen a partir de esos coeficientes las 18.000 intensidades logarítmicas nativas. La red de coeficientes se inicializó de forma independiente a la base PCA.

El entrenamiento empleó 1.000.000 de actualizaciones SOAP, cada una con 512 espectros completos, sobre 1.000.000 de atmósferas simuladas (seed-2) con log g fijo en 4,86. La función de pérdida fue el error cuadrático medio en log₁₀ de intensidad. Se usó un LR máximo de 0,00173205 con 100.000 pasos de warmup lineal y decaimiento coseno hasta cero. La validación se realizó sobre 4.096 filas seed-1 disjuntas del conjunto de test. El checkpoint distribuido es el final (paso 1.000.000), con RMSE de validación 0,006953 dex y de test 0,003480 dex; el checkpoint de menor RMSE de validación (paso 763.000) presentó 0,004807 dex en validación y 0,004349 dex en test. Los errores agregados incluyen todos los μ muestreados; ángulos de visión individuales, incluido el limbo extremo, pueden presentar errores distintos.

## Capacidades

- Predicción de intensidad específica emergente absoluta en cuatro chips de la banda K, con líneas espectrales incluidas.
- Evaluación dependiente del ángulo de visión mediante el parámetro μ = cos θ (0 < μ ≤ 1).
- Emulación de atmósferas con temperatura de ley de potencias (T₀, α), mezclas de CO, H₂O, CH₄ y HF, y presión de nube.
- Interpolación de intensidad física dentro de cada chip; devuelve NaN en los huecos entre chips.
- Predicción vectorizada por lotes: acepta un vector de 8 parámetros o un lote de forma (B, 8) y devuelve (B, Q) intensidades para un vector compartido de Q longitudes de onda.
- Predictor compilado con JIT que cierra sobre pesos y escalados, apto para evaluación de verosimilitudes en bucles de ajuste.
- Soporte de precisión float64 (JAX_ENABLE_X64=1) para cálculo numérico de alta precisión.
- No soporta tool calling, agentes, visión, audio ni capacidades lingüísticas: es un emulador numérico especializado.

## Casos de uso

- Ajuste de parámetros atmosféricos de exoplanetas: el emulador sustituye la integración radiativa de ExoJAX en el bucle de verosimilitud, permitiendo evaluar miles de modelos atmosféricos por segundo con un RMSE de 0,003480 dex, suficiente para la mayoría de espectros de banda K de baja resolución.
- Inferencia bayesiana con MCMC o nested sampling: al ser un predictor JIT-compilado y vectorizado por lotes, se integra en muestreadores que requieren millones de evaluaciones de verosimilitud, reduciendo el coste frente al cálculo radiativo directo.
- Generación de espectros sintéticos de banda K para validación de pipelines: produce intensidades en cuatro chips con cobertura de 22866–23459 Å para probar herramientas de reducción y ajuste antes de aplicar datos reales.
- Estudios de sensibilidad de parámetros: la evaluación rápida permite barrer rangos de T₀ (1000–1700 K), α (0,05–0,20) y VMR de CO, H₂O, CH₄ y HF para identificar degeneraciones y regiones de parámetros mal restringidas.
- Modelado de curvas de fase y variación con el ángulo de visión: el parámetro μ permite generar intensidades para distintos ángulos, útil en la construcción de modelos de observación que integran el disco estelar o planetario.
- Prototipado de modelos de observación: al devolver intensidad por unidad de número de onda, se acopla a módulos externos de integración de disco y respuesta instrumental para simulaciones de extremo a extremo.
- Docencia y divulgación en espectroscopia exoplanetaria: permite explorar el efecto de la composición y la temperatura en el espectro de banda K sin ejecutar el código radiativo completo.

## Benchmarks y rendimiento

| Checkpoint | Paso | RMSE validación [dex] | RMSE test [dex] |
|---|---:|---:|---:|
| Final (distribuido) | 1.000.000 | 0,006953 | 0,003480 |
| Menor RMSE de validación | 763.000 | 0,004807 | 0,004349 |

Los errores se calculan en log₁₀ de intensidad sobre 10.000 atmósferas seed-1 y los 18.000 píxeles nativos, e incluyen todos los μ muestreados. La validación usó 4.096 filas seed-1 disjuntas del test. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible, por tratarse de un modelo numérico especializado.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; el modelo tiene 2.554.576 parámetros (del orden de decenas de MB en float64 con la base espectral), por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU compatible con JAX (NVIDIA con CUDA, AMD con ROCm o incluso CPU). Una RTX 4090 o A100 no son necesarias para el modelo en sí, pero aceleran el procesamiento por lotes.
- Cabe en GPU consumer: sí, en cualquier GPU moderna; también funciona en CPU, aunque con menor throughput.
- Opciones de despliegue: `astro-emulators-toolkit` con JAX (JIT), scripts `midpoint.py` y `likelihood.py` incluidos; no aplica vLLM, llama.cpp, Ollama ni TGI por no ser un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles de forma explícita; el predictor JIT-compilado y vectorizado por lotes está diseñado para evaluación de verosimilitudes de alta frecuencia.
- Requiere JAX_ENABLE_X64=1 para precisión float64.

## Comparativa con modelos similares

| Modelo | Parámetros | Cobertura | RMSE test [dex] | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exojax-intensity-v2-spectral-basis-mlp-medium | 2.554.576 | 4 chips banda K, 18.000 píxeles | 0,003480 | MIT | Hugging Face (v0.1.0) |
| exojax-intensity-v1-spectral-basis-mlp-medium | no disponible | no disponible | no disponible (usó otra muestra held-out) | MIT | Hugging Face (v0.1.0) |
| Otros modelos de la campaña (36 en total) | no disponible | no disponible | no disponible | no disponible | no disponible |

La model card menciona que el mismo split de test se usó para comparar los 36 modelos de la campaña, pero no se proporcionan los resultados de los demás en la información disponible.

## Limitaciones y advertencias

- Modelo especializado: no es un modelo de lenguaje ni procesa texto; solo acepta los ocho parámetros físicos y longitudes de onda en el rango definido.
- Dominio restringido: T₀ entre 1000 y 1700 K, α entre 0,05 y 0,20, VMR de CO/H₂O/CH₄ entre −6 y −1, VMR de HF entre −10 y −5, log₁₀(p_cloud/bar) entre −3 y 5, y μ en (0, 1]. Fuera de estos rangos la predicción no está garantizada.
- Cobertura espectral limitada a cuatro chips de la banda K; devuelve NaN en los huecos entre chips y fuera de los intervalos.
- log g fijo en 4,86 durante el entrenamiento; no se modela la dependencia con la gravedad superficial.
- Errores variables según el ángulo de visión: los RMSE agregados incluyen todos los μ; el limbo extremo puede presentar errores mayores.
- El checkpoint distribuido no es el de menor RMSE de validación (0,006953 frente a 0,004807 dex), aunque sí el de menor RMSE de test.
- La integración de disco y la respuesta instrumental no están incluidas; deben aportarse en el modelo de observación.
- Riesgo de extrapolación silenciosa si se introducen parámetros fuera de dominio sin validación previa.
- Licencia MIT: permite uso comercial, pero se recomienda citar el modelo y fijar la revisión (`revision="v0.1.0"`) para reproducibilidad.
- No se han publicado análisis de sesgos ni de robustez frente a atmósferas fuera de la distribución de simulación (seed-2).

## Enlaces

- Hugging Face: https://huggingface.co/RozanskiT/exojax-intensity-v2-spectral-basis-mlp-medium
- Modelo anterior (v1): https://huggingface.co/RozanskiT/exojax-intensity-v1-spectral-basis-mlp-medium/tree/v0.1.0
- Evaluación del checkpoint: evaluation.json (en el repositorio del modelo)
- Resumen de entrenamiento: training_summary.json (en el repositorio del modelo)
- Licencia: LICENSE (en el repositorio del modelo)
- Ecosistema ExoJAX: no disponible en la información proporcionada
