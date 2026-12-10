# OppyIr/msim-vae-8d

## Resumen

MSim-VAE (8D) es un autoencoder variacional convolucional residual 1D simétrico, denominado `CurveResConvVAE`, desarrollado por el usuario OppyIr y publicado en Hugging Face. Con 3.425.489 parámetros, está diseñado específicamente para comprimir y reconstruir curvas de crecimiento microbiano de 128 puntos en un espacio latente estrictamente de 8 dimensiones. El modelo se entrenó sobre 32,3 millones de trayectorias únicas generadas a partir de 500 simulaciones mecanísticas de comunidades microbianas.

El modelo resuelve un problema concreto en microbiología computacional: disponer de una representación latente compacta y de baja dimensión de curvas de crecimiento que preserve tanto la forma como la amplitud de la señal. Esto facilita tareas posteriores como la predicción de abundancia absoluta, el rollout multi-paso de consorcios o la comparación entre comunidades experimentales y simuladas.

Es relevante porque demuestra que un VAE de tamaño muy reducido puede alcanzar un ajuste casi perfecto en datos simulados (R² plano de 0,9982) y mantener una capacidad de generalización notable en datos experimentales zero-shot (R² plano de 0,9482), todo bajo licencia MIT y en formato safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Autoencoder variacional convolucional residual 1D simétrico (`CurveResConvVAE`) |
| Parametros totales | 3.425.489 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; entrada de 128 puntos temporales (con remuestreo automático para cualquier longitud T) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de series temporales, no lingüístico) |
| Licencia | MIT |
| Formato de pesos | safetensors (PyTorch) |

## Arquitectura y entrenamiento

La arquitectura es un VAE convolucional residual 1D simétrico con un espacio latente estrictamente de 8 dimensiones (8/8 unidades activas, sin añadir el máximo de la curva como dimensión extra). El preprocesado es `identity_01`: las curvas se pasan escaladas a `[0, 1]` tal cual, preservando forma y amplitud. El checkpoint publicado corresponde a la época 30.

El entrenamiento se realizó sobre 32,3 millones de trayectorias únicas de crecimiento microbiano de 128 puntos, generadas a partir de 500 simulaciones mecanísticas de comunidades (`MSim`), que combinan un lote estandarizado de 24 horas con regímenes aleatorizados de condiciones iniciales: batch, quimostato y pulsado. No se especifica en la información disponible el número de tokens ni el uso de RLHF/DPO (no aplicable a este tipo de modelo).

## Capacidades

- Codificación de curvas de crecimiento microbiano de 128 puntos en un vector latente de 8 dimensiones.
- Decodificación de vectores latentes de 8 dimensiones de vuelta a curvas de 128 puntos.
- Remuestreo automático para curvas de cualquier longitud T distinta de 128.
- Preservación conjunta de forma y amplitud de la curva (modo `identity_01`).
- Generalización zero-shot a datos experimentales y de simulación no vistos.
- Rollout multi-paso sobre consorcios simulados y experimentales.
- Predicción de abundancia absoluta en regímenes de pocos datos.
- No soporta tool calling, agentes, ni capacidades multilingües (no es un modelo de lenguaje).

## Casos de uso

- Compresión de datos microbianos: reducir curvas de crecimiento de 128 puntos a 8 dimensiones para almacenamiento y análisis eficiente de grandes colecciones experimentales.
- Predicción de abundancia absoluta: usar el espacio latente como representación para modelos posteriores de regresión en escenarios `glv` o `chaotic`, donde el modelo supera a la curva cruda y a PCA-8 en regímenes de pocos datos.
- Rollout de consorcios simulados: proyectar el estado actual al espacio latente y decodificar pasos futuros; útil para planificar experimentos in silico.
- Validación de simulaciones frente a datos reales: comparar la reconstrucción de curvas experimentales (por ejemplo, consorcios de Fujita) con las simuladas para detectar desviaciones del modelo mecanístico.
- Filtrado y limpieza de señales: la reconstrucción a través del cuello de botella de 8 dimensiones actúa como denoising implícito de curvas ruidosas.
- Detección de anomalías: curvas con reconstrucción pobre en el espacio latente pueden señalarse como atípicas respecto a las 500 simulaciones de referencia.
- Análisis de comunidades microbianas: agrupar comunidades por sus coordenadas latentes para estudios comparativos de dinámica de crecimiento.

## Benchmarks y rendimiento

| Benchmark | Resultado (`identity_01`, 8D estricto) |
|---|---|
| Sistemas MSim no vistos (3,23M curvas) | R² plano = 0,9982; R² dinámico mediano = 0,9998 |
| `experimental_test` (61.284 curvas, zero-shot) | R² plano = 0,9482; R² dinámico mediano = 0,9858 |
| `simulation_test` (13.935 curvas, zero-shot) | R² plano = 0,9895; R² dinámico mediano = 0,9938 |
| Rollout 5 pasos consorcios simulados (`simple` / `complex`) | R² = 0,9985 / 0,3774 (7× superior al crudo en `complex`) |
| Consorcios experimentales (Fujita, 6 comunidades) | RMSE de rollout a 7 pasos inferior al crudo en 6/6 comunidades |
| Abundancia absoluta (`glv` / `chaotic`, n=8000) | R² = 0,9939 / 0,9894 (supera a crudo y PCA-8 en pocos datos) |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; con 3,43M parámetros en fp32 ocupa aproximadamente 14 MB de pesos.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) o incluso CPU para lotes pequeños.
- Cabe holgadamente en cualquier GPU consumer e integrada.
- Opciones de despliegue: PyTorch nativo mediante el paquete `msim_vae`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño del modelo se espera muy baja latencia en GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto/entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MSim-VAE 8D | 3,43M | 128 puntos (remuestreo a T) | VAE de curvas microbianas | MIT | Hugging Face |
| PCA-8 (línea base) | no aplica | 128 puntos | Reducción de dimensionalidad lineal | no aplica | Estándar |
| Curva cruda (línea base) | no aplica | 128 puntos | Representación directa | no aplica | Estándar |

No se dispone de información sobre otros VAEs específicos de curvas microbianas comparables en la documentación proporcionada.

## Limitaciones y advertencias

- El modelo está entrenado exclusivamente sobre simulaciones `MSim`; su generalización a dominios microbianos muy distintos de los 500 sistemas de entrenamiento no está garantizada.
- El rollout en consorcios complejos simulados muestra un R² bajo (0,3774), lo que indica degradación en escenarios de alta complejidad pese a superar al crudo.
- El espacio latente está fijado a 8 dimensiones; no admite ajuste de dimensionalidad sin reentrenamiento.
- El preprocesado debe ser `identity_01`; usar otra normalización altera la reconstrucción.
- Riesgo de alucinación no aplica en el sentido lingüístico, pero sí de reconstrucciones plausibles pero incorrectas en curvas fuera de distribución.
- Licencia MIT permite uso comercial sin restricciones adicionales conocidas, pero conviene verificar la procedencia de los datos de simulación subyacentes.
- No se documentan sesgos demográficos ni lingüísticos por la naturaleza del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/OppyIr/msim-vae-8d
- Repositorio del paquete (referenciado en la model card): https://github.com/YOUR_GITHUB_USER/vae_second_gen.git (marcador sin resolver en la documentación original)
- Paper, blog o demo: no disponibles en la información proporcionada.
