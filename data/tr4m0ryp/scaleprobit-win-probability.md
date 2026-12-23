# Tr4m0ryp/scaleprobit-win-probability

## Resumen

Scaleprobit-win-probability es un modelo estadístico ligero desarrollado por el usuario Tr4m0ryp que estima la probabilidad de victoria del equipo local en partidos de fútbol americano (NFL) y baloncesto (NBA y WNBA) en tiempo real. A diferencia de los enfoques habituales basados en árboles de decisión potenciados, este modelo emplea un probit heteroscedástico: un modelo lineal generalizado donde la varianza del margen final no es constante, sino que se aprende a partir de características del contexto del partido (tiempo restante, marcador, ritmo de anotación, tiempos muertos disponibles, total prepartido).

El modelo tiene un tamaño extremadamente reducido: 6 parámetros aprendidos para fútbol americano y 5 para baloncesto, más unas constantes de estandarización. Se implementa únicamente con NumPy, sin dependencias de aprendizaje profundo, y su repo ocupa 0,0 GB. La relevancia de este modelo radica en que demuestra que una formulación probabilística bien calibrada y con una escala de ruido aprendida puede igualar o superar ligeramente a LightGBM en log-loss en varios conjuntos de prueba, con una fracción ínfima de los parámetros y una interpretabilidad total.

La idea central es una extensión del modelo clásico de Hal Stern (1994), que asume que todos los partidos tienen la misma volatilidad. Scaleprobit aprende cómo varía esa volatilidad según el contexto, capturando el hecho empírico de que las ventajas en fútbol americano se comportan como si el marcador oscilara más rápido cerca del final.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Probit heteroscedástico (modelo lineal generalizado con escala de ruido aprendida) |
| Parametros totales | 6 parámetros aprendidos (fútbol americano) y 5 (baloncesto), más constantes de estandarización |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo tabular, no secuencial) |
| Tipos de cuantizacion | No aplica (parámetros en coma flotante de precisión estándar) |
| Idiomas soportados | No disponible (no procesa texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | NumPy (librería `numpy`, sin safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo parte de la formulación clásica de Stern: el margen final se modela como un paseo aleatorio cuya distancia a la meta es \(d = m + s \cdot h/3600\) en fútbol americano (donde \(m\) es la ventaja local, \(h\) el tiempo restante en segundos y \(s\) el spread prepartido) y \(d = m\) en baloncesto. La probabilidad de victoria local es \(\Phi(\eta)\) con \(\eta = d/(\sigma\sqrt{h}) + b\), donde \(\Phi\) es la función de distribución normal. La innovación es que \(\sigma\) no es constante: se modela como \(\sigma = \sigma_0 \exp(a + \sum_j w_j z_j)\), donde \(z_j\) son características estandarizadas del partido (total prepartido, tiempo restante, tamaño de la ventaja, tiempos muertos en fútbol; tiempo restante, ritmo de anotación y tamaño de la ventaja en baloncesto).

El entrenamiento minimiza la suma de log-loss más una penalización cuadrática sobre \(w\) y \(b\) (regularización L2). Las constantes \(\sigma_0\) se fijan a partir de los márgenes finales de los partidos de entrenamiento: 0,2243 para fútbol americano y 0,2748 para baloncesto. Con todos los parámetros aprendidos a cero se recupera la fórmula clásica. La salida se recorta al intervalo \([10^{-6}, 1 - 10^{-6}]\). No se emplean datos de texto, RLHF ni DPO; el entrenamiento es puramente numérico y determinista.

## Capacidades

- Estimación de probabilidad de victoria local en tiempo real para partidos de NFL, NBA y WNBA.
- Calibración explícita: cuando el modelo indica 80 %, la frecuencia empírica de victoria local es aproximadamente 80 % (error de calibración esperado de 0,016 en NFL 2022-2024 y 0,007 en NBA 2025-2026).
- Modelado de heteroscedasticidad: aprende cómo la volatilidad del marcador depende del contexto (tiempo restante, ventaja, ritmo, tiempos muertos).
- Inferencia puramente NumPy, sin GPU ni frameworks de deep learning.
- Interpretabilidad completa: los 5-6 parámetros aprendidos pueden imprimirse y analizarse individualmente.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (es un modelo tabular numérico).
- No procesa visión, audio ni texto.

## Casos de uso

- **Retransmisiones deportivas en directo**: integrar el modelo en el grafismo de un partido para mostrar la probabilidad de victoria actualizada en cada posesión. Su coste computacional ínfimo permite recalcular en milisegundos con NumPy en el propio servidor de producción.
- **Apuestas deportivas y trading en vivo**: usar la probabilidad calibrada como señal para detectar desviaciones entre las cuotas del mercado y la probabilidad estimada. La calibración demostrada (ECE de 0,016 en NFL) es adecuada para comparar con precios de mercado.
- **Análisis post-partido y evaluación de entrenadores**: calcular la probabilidad de victoria en cada momento clave para evaluar decisiones (p. ej., si un entrenador de NFL debería haber ido a por la conversión de dos puntos). La interpretabilidad de los parámetros permite explicar por qué una situación era más o menos arriesgada.
- **Sistemas de alertas para aficionados**: generar notificaciones cuando la probabilidad de victoria cruza umbrales (p. ej., "el equipo local tiene más del 90 % de ganar"). El modelo es lo bastante ligero para ejecutarse en un servidor modesto o incluso en un dispositivo edge.
- **Investigación en modelos probabilísticos aplicados**: servir como línea base interpretable para comparar con modelos de machine learning más complejos (LightGBM, redes neuronales) en tareas de predicción deportiva. Su formulación explícita facilita el análisis de errores.
- **Docencia y divulgación**: ilustrar conceptos de calibración probabilística, heteroscedasticidad y regularización con un modelo cuyos parámetros caben en una postal y cuyo código es reproducible con NumPy.
- **Integración en pipelines de datos deportivos**: como paso de feature engineering o como componente de un ensemble junto a modelos basados en árboles, aprovechando su bajo coste y su buena calibración.

## Benchmarks y rendimiento

Los resultados publicados en la model card comparan el log-loss (menor es mejor) en cinco conjuntos de prueba retenidos:

| Conjunto de prueba | Partidos | Este modelo | Fórmula clásica | Fórmula con una escala reajustada | LightGBM |
|---|---|---|---|---|---|
| NFL 2022-2024 | 852 | 0,4648 | 0,4908 | 0,4771 | **0,4628** |
| NFL 2025 (nuevo) | 284 | **0,4741** | 0,5013 | 0,4825 | 0,4778 |
| WNBA 2023-2025 | 838 | 0,4709 | 0,4732 | 0,4712 | **0,4699** |
| NBA 2025 y 2026 (nuevo) | 2.637 | **0,4798** | 0,4895 | 0,4818 | 0,4815 |
| WNBA 2026 (nuevo) | 354 | **0,4658** | 0,4715 | 0,4675 | 0,4661 |

El error estándar del propio modelo es 0,0137 en NFL 2022-2024 y 0,0107 en WNBA 2023-2025 (contado por partido). Frente a la fórmula clásica, la mejora en fútbol americano es clara (0,0260 en NFL 2022-2024, intervalo de confianza al 95 % de 0,0148 a 0,0385); en WNBA el intervalo incluye cero. Frente a LightGBM, cuatro de los cinco intervalos incluyen cero; en las temporadas nuevas de NBA el modelo es mejor por 0,0017 (intervalo de 0,0008 a 0,0027). Al menos la mitad de la mejora en fútbol americano proviene de reajustar una única escala; los demás parámetros aprendidos añaden 0,0123 en NFL 2022-2024 y 0,0085 en NFL 2025, mientras que en baloncesto la ganancia no se distingue de cero. Como referencia, predecir siempre la tasa base de victoria local del entrenamiento da un log-loss de 0,686 a 0,693.

## Requisitos de hardware

- **VRAM**: no aplica; el modelo no usa GPU. Solo requiere NumPy y unos pocos kilobytes de memoria para los parámetros.
- **GPU recomendadas**: ninguna; funciona en CPU.
- **Cabe en cualquier dispositivo**: desde un portátil hasta un servidor sin acelerador, e incluso en dispositivos edge.
- **Opciones de despliegue**: cualquier entorno con Python y NumPy (scripts, funciones serverless, microservicios). No hay integración nativa con vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- **Latencia y throughput**: no se publican cifras, pero al tratarse de una evaluación de una función con 5-6 parámetros, la latencia es del orden de microsegundos por predicción en CPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Enfoque | Log-loss NFL 2022-2024 | Log-loss NBA 2025-2026 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Scaleprobit (este modelo) | 6 (fútbol) / 5 (baloncesto) | Probit heteroscedástico | 0,4648 | **0,4798** | Apache 2.0 | Hugging Face |
| Fórmula clásica de Stern (1994) | 0 (solo constantes fijas) | Probit homoscedástico | 0,4908 | 0,4895 | No aplica (fórmula publicada) | Pública |
| LightGBM (entrenado por los autores) | No disponible (miles de hojas) | Árboles de decisión potenciados | **0,4628** | 0,4815 | No disponible | No distribuido en el repo |

La comparativa muestra que el modelo iguala o supera ligeramente a LightGBM en varios conjuntos con una fracción mínima de los parámetros, y supera claramente a la fórmula clásica en fútbol americano.

## Limitaciones y advertencias

- **Ámbito restringido**: solo cubre NFL, NBA y WNBA; no se ha validado en otras ligas ni deportes.
- **Dependencia de características concretas**: requiere el spread prepartido, el total prepartido, el tiempo restante, el marcador y (en fútbol) los tiempos muertos; si faltan o son ruidosos, la predicción se degrada.
- **Riesgo de alucinación**: no aplica en el sentido de modelos generativos, pero el modelo puede producir probabilidades mal calibradas en situaciones fuera de la distribución de entrenamiento (p. ej., prórrogas, partidos con reglas atípicas).
- **Sesgos**: el modelo se entrena con datos históricos de ligas profesionales estadounidenses; puede reflejar sesgos de localía o de equipos concretos presentes en el conjunto de entrenamiento.
- **Limitaciones de idioma**: no procesa texto; no hay soporte multilingüe.
- **Restricciones de licencia**: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; no hay restricciones adicionales conocidas.
- **Caveats para producción**: el modelo asume independencia entre partidos y no modela correlaciones entre eventos; la salida se recorta a \([10^{-6}, 1-10^{-6}]\), por lo que nunca devuelve 0 ni 1 exactos. La ganancia frente a LightGBM es pequeña y, en varios conjuntos, indistinguible del ruido; conviene validar en el dominio concreto antes de sustituir un modelo existente.

## Enlaces

- Hugging Face: https://huggingface.co/Tr4m0ryp/scaleprobit-win-probability
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
