# Shunqiang-Feng/BeamFormer

## Resumen

BeamFormer es un conjunto de modelos ligeros en formato ONNX desarrollados por Shunqiang-Feng para la predicción del espectro de haz (beam spectrum) en comunicaciones inalámbricas milimétricas (mmWave). El modelo estima la potencia de señal en cada dirección a partir de un reducido número de medidas de haz, lo que permite reducir el coste de barrido y entrenamiento de haz en sistemas con arrays de antenas. Se trata de los modelos pequeños destinados a la demo que se ejecuta en el navegador, no de los modelos evaluados en el artículo asociado.

El repositorio contiene cuatro variantes configuradas para distintos arrays de antenas (16×16 con 64 o 32 haces medidos, 8×8 con 64 haces, y un array circular de cuatro anillos con 64 antenas) y se publica bajo licencia MIT. El tamaño del repositorio es de aproximadamente 0,1 GB, con pesos almacenados en semiprecisión (fp16). La relevancia principal radica en que ofrece una implementación práctica y ejecutable en navegador para gestión de haz en mmWave, un problema crítico en 5G/6G.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red neuronal para predicción de espectro de haz (tipo y capas no disponibles) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de regresión, no de lenguaje) |
| Tipos de cuantización | pesos en semiprecisión (fp16); cuantizaciones adicionales no disponibles |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

La arquitectura concreta no está detallada en la información disponible. Los modelos reciben como entrada un vector `rss` de dimensión `[1, beams]` (potencia lineal normalizada por su máximo) y producen como salida un vector `spectrum` con un valor relativo por dirección. Cada variante se ha entrenado con canales sintéticos generados durante el entrenamiento para una geometría de array específica (16×16 con espaciado de media longitud de onda, 8×8, o 64 antenas en cuatro anillos).

No se dispone de datos sobre número de tokens, composición de datasets, ni sobre si hubo técnicas de ajuste como RLHF o DPO, ya que el modelo no es de lenguaje y el repositorio no detalla el proceso de entrenamiento más allá de la mención a canales sintéticos. Los ficheros JSON asociados proporcionan las posiciones de antena en longitudes de onda, fase y ganancia de los haces a medir, y las direcciones de salida (`thetas` y `phis`, en grados, con `theta` variando más rápido).

## Capacidades

- Predicción del espectro de haz: estima la potencia relativa de señal en cada dirección a partir de un subconjunto de medidas de haz.
- Gestión de haz en arrays concretos: 16×16 (con 64 o 32 haces medidos), 8×8 (64 haces) y array de 64 antenas en cuatro anillos (64 haces).
- Ejecución en navegador mediante ONNX (por el formato y la finalidad descrita en la model card).
- Integración con aplicaciones web mediante los ficheros ONNX y JSON asociados.
- No es un modelo multimodal ni de lenguaje; no admite tool calling, agentes ni generación de texto.

## Casos de uso

- Barrido de haz reducido en mmWave: permite infraestructura con menor coste de entrenamiento de haz al estimar todo el espectro a partir de pocas medidas.
- Evaluación rápida en navegador: la demo web permite probar la reconstrucción del espectro con los modelos ONNX sin instalar dependencias.
- Análisis académico y prototipado: útil para comparar esquemas de gestión de haz y reproducir resultados de gestión de haz en array 16×16, 8×8 o circular.
- Diseño de sistemas 5G/6G: estimación de calidad de enlace y ajuste de dirección de haz con pocas medidas reales.
- Integración en pipelines de simulación inalámbrica: el formato ONNX y los metadatos en JSON facilitan el uso con datos sintéticos de canal.
- Formación e investigación: al ser código abierto y de tamaño reducido, sirve como base para experimentar con predicción de espectro en comunicaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Repositorio de aproximadamente 0,1 GB, por lo que la inferencia es ligera y apta para CPU y para ejecución en navegador.
- Ejecución en navegador mediante ONNX y los ficheros JSON asociados.
- GPU recomendadas: no se requieren GPU para las variantes de navegador; datos de throughput y latencia no disponibles.
- Cabe en GPUs de consumo (y en CPU) gracias al tamaño reducido del repositorio y a los pesos en fp16.
- Opciones de despliegue: ONNX Runtime (también en navegador); no disponible información sobre vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.

## Comparativa con modelos similares

| Modelo | Tipo | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|
| BeamFormer (Shunqiang-Feng) | ONNX, 0,1 GB | Predicción de espectro de haz | MIT | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

No se identifican en la información disponible modelos comparables de la misma categoría.

## Limitaciones y advertencias

- Los modelos del repositorio son los modelos pequeños de la demo del navegador, no los modelos evaluados en el artículo; no representan los resultados publicados.
- Están entrenados con canales sintéticos, por lo que su generalización a mediciones reales no está garantizada.
- Cada variante está vinculada a una geometría de array específica (16×16 con 64 o 32 haces, 8×8, o cuatro anillos con 64 antenas) y no se supone extrapolación a otras configuraciones.
- La entrada debe normalizarse: la potencia lineal se divide por su máximo antes de introducirse en el modelo.
- Licencia MIT: permite uso comercial, con la obligación habitual de mantener el aviso de copyright y permisos.
- Riesgo de alucinación: en este contexto, riesgo de estimaciones de espectro poco fiables cuando las medidas de entrada son escasas o el canal se aleja de las condiciones de entrenamiento.
- No hay información sobre sesgos ni sobre idiomas, por no tratarse de un modelo de lenguaje.

## Enlaces

- Hugging Face: https://huggingface.co/Shunqiang-Feng/BeamFormer
- Repositorio de código: https://github.com/Shunqiang-Feng/BeamFormer
- Artículo: https://doi.org/10.1145/3745756.3809229
