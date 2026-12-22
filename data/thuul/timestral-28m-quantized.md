# Thuul/Timestral-28M-quantized

## Resumen

Timestral-28M-quantized es una versión cuantizada a 8 bits del modelo mistralai/Timestral-28M, un modelo de Mistral AI especializado en predicción de series temporales (time-series forecasting). La cuantización la ha realizado el usuario independiente Thuul, que no está afiliado a Mistral AI ni cuenta con su respaldo. El objetivo de esta variante es exclusivamente reducir el tamaño de descarga: pasa de 111,3 MB (float32) a 29,6 MB (8 bits), una reducción de 3,8x.

El modelo no introduce mejoras de rendimiento ni de memoria: incluye un script (`timestral_dequantize.py`) que reconstruye un checkpoint float32 del mismo tamaño que el original (111,3 MB), cargable sin cambios por el paquete `timestral`. Una vez de-cuantizado, el uso de memoria y la velocidad son idénticos a los del modelo original. La relevancia de esta variante es logística (descarga más ligera en entornos con ancho de banda limitado), no técnica.

La evaluación publicada se limita a series sintéticas (384 series de 12 tipos, contextos de 512 a 2.048 pasos y horizontes de 48 a 1.280). No se ha ejecutado ningún benchmark con datos reales (GIFT-Eval, fev-bench, TIME) con estos pesos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de predicción de series temporales; no se detalla en la información proporcionada) |
| Parámetros totales | 28M (según el nombre del modelo) |
| Parámetros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible (en la evaluación se usan contextos de 512 a 2.048 pasos) |
| Tipos de cuantización | 8 bits (variante `8bit`) |
| Idiomas soportados | no disponible |
| Licencia | mistral-modified-mit (MIT modificada de Mistral AI con condición de ingresos) |
| Formato de pesos | safetensors (cuantizado; se de-cuantiza a float32) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base mistralai/Timestral-28M (tipo de bloque, mecanismo de atención, datos de entrenamiento, número de tokens, uso de RLHF/DPO u otras técnicas). Lo único documentado es su propósito: predicción de series temporales con salida de cuantiles (21 niveles de cuantil) y soporte de covariables conocidas futuras y pasadas con retardo, según los tipos de serie empleados en la evaluación sintética (estacional, doble estacionalidad, tendencia, paseo aleatorio, estacionalidad multiplicativa, intermitente, cambios de nivel, picos, bloques faltantes, covariables).

La variante cuantizada no modifica el entrenamiento: es una compresión post-entrenamiento a 8 bits realizada por Thuul. El proceso de de-cuantización restaura los nombres y formas de tensor originales y el `config.json` sin cambios, de modo que el modelo resultante es funcionalmente equivalente al original en float32.

## Capacidades

- Predicción de series temporales univariadas y multivariadas (la salida tiene forma `[series, variates, steps, quantiles]`).
- Generación de pronósticos probabilísticos mediante 21 niveles de cuantil, lo que permite construir intervalos de confianza (se evalúan coberturas al 80 % y 90 %).
- Soporte de horizontes variables (en la evaluación, de 48 a 1.280 pasos) y contextos de 512 a 2.048 pasos.
- Manejo de series con estacionalidad simple y doble, tendencia, paseo aleatorio, estacionalidad multiplicativa, patrones intermitentes, cambios de nivel, picos, bloques de valores faltantes y covariables conocidas futuras o pasadas con retardo.
- No se documentan capacidades de generación de texto, código, matemáticas, visión, tool calling, agentes ni multilingüismo; el pipeline declarado es exclusivamente `time-series-forecasting`.

## Casos de uso

- Pronóstico de demanda en retail: el modelo puede generar distribuciones predictivas (21 cuantiles) para horizontes de hasta 1.280 pasos, lo que permite planificar inventario con intervalos de confianza en lugar de una única estimación puntual.
- Predicción de carga eléctrica: con contextos de hasta 2.048 pasos y soporte de estacionalidad doble, es adecuado para series con ciclos diarios y semanales, incluyendo covariables conocidas como calendario o temperatura prevista.
- Monitorización de métricas de infraestructura: series de latencia, uso de CPU o tráfico con picos y cambios de nivel; los cuantiles permiten definir umbrales de alerta dinámicos.
- Planificación financiera a corto plazo: series con paseos aleatorios y cambios de nivel, donde el modelo aporta bandas de incertidumbre calibradas (cobertura evaluada al 80 % y 90 %).
- Series con datos faltantes: el modelo ha sido evaluado con bloques de valores ausentes, por lo que puede aplicarse a sensores con caídas de telemetría sin imputación previa obligatoria.
- Despliegue en entornos con ancho de banda o almacenamiento limitados: la variante de 29,6 MB facilita la distribución del checkpoint en dispositivos edge o contenedores, de-cuantizando a float32 en el arranque.
- Evaluación comparativa de cuantizaciones: útil como referencia para estudiar el impacto de la cuantización a 8 bits en modelos de forecasting (pérdida medida de +0,03 % en SQL sobre el conjunto held-out).

## Benchmarks y rendimiento

Los resultados publicados corresponden exclusivamente a series sintéticas (384 series de 12 tipos) y comparan la variante 8 bits con el modelo float32 original mediante una pérdida de cuantil escalada (SQL, scaled quantile loss). SQL más bajo es mejor; Δ es el cambio porcentual de la SQL media frente a float32.

| Variante | Conjunto | Δ SQL (SE) | Cota superior | Cambio mediano por serie | Series peores que float32 | Desplazamiento de cobertura 80 % / 90 % | Δ SQL en series con covariables (SE) | Distancia a pronósticos float32 | Criterio cumplido |
|---|---|---|---|---|---|---|---|---|---|
| `8bit` | held-out | +0,03 % (0,05 pt) | +0,13 % | +0,02 % | 220 de 376 (59 %) | −0,33 / −0,20 pt | +0,11 % (0,08 pt) | 2,8 % | como máximo 0,2 % de pérdida |
| `8bit` | selección | −0,31 % (0,18 pt) | +0,03 % | +0,02 % | 226 de 378 (60 %) | −0,27 / −0,08 pt | +0,03 % (0,05 pt) | 2,8 % | como máximo 0,2 % de pérdida |

Notas metodológicas: los criterios son tests de no inferioridad (la cota superior del intervalo del 95 % de Δ debe ser ≤ +0,2 % y la cobertura no debe moverse más de 1 punto). De 23 planes candidatos fijados de antemano, 4 no cumplieron el criterio en el conjunto held-out. La distancia media entre pronósticos cuantiles es del 2,8 % de la escala seasonal-naive. No se han publicado resultados en benchmarks con datos reales (GIFT-Eval, fev-bench, TIME).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 28M de parámetros en float32 el checkpoint ocupa 111,3 MB, por lo que la huella de pesos es pequeña y cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no se especifican; el uso probado fue en CPU (Python 3.11, torch 2.16.0, timestral 1.0.0).
- Cabe en GPU consumer: sí, por tamaño (28M de parámetros), aunque no hay cifras publicadas de latencia ni throughput.
- Opciones de despliegue: paquete `timestral` (instalación desde `git+https://github.com/mistralai/timestral.git`), con `TimestralForecaster.from_pretrained` tras de-cuantizar; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / tamaño | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Thuul/Timestral-28M-quantized | 28M | no disponible | safetensors 8 bits, 29,6 MB | mistral-modified-mit | Hugging Face (0 descargas, 0 likes en el momento de la consulta) |
| mistralai/Timestral-28M | 28M | no disponible | float32, 111,3 MB | mistral-modified-mit | Hugging Face (modelo base oficial) |

No se dispone de información sobre otros modelos comparables de predicción de series temporales en la documentación proporcionada.

## Limitaciones y advertencias

- La licencia mistral-modified-mit impide ejercer los derechos concedidos (uso, copia, modificación, fusión, publicación, distribución, sublicencia, venta) si los ingresos consolidados mensuales globales de la empresa (o del empleador) superan 20 millones de dólares en el mes anterior. La condición se aplica también a derivados como estos pesos.
- Las copias deben conservar la atribución y los avisos de permiso de la licencia.
- La evaluación se ha realizado únicamente con series sintéticas; no hay validación en datos reales (GIFT-Eval, fev-bench, TIME), por lo que el rendimiento en producción real es incierto.
- La cuantización introduce una pérdida pequeña pero medible: 59-60 % de las series empeoran ligeramente frente a float32, con un desplazamiento de cobertura de hasta −0,33 puntos.
- La variante no aporta ahorro de memoria ni de velocidad en inferencia: tras de-cuantizar, el consumo es el del modelo original float32.
- Es un proyecto de terceros no afiliado ni respaldado por Mistral AI; el mantenimiento y la trazabilidad dependen del autor individual.
- No se documentan sesgos, comportamiento multilingüe ni limitaciones de contexto específicas, al no estar disponibles esos datos.
- El repositorio figura con 0 descargas y 0 likes, lo que indica ausencia de validación por parte de la comunidad.

## Enlaces

- Hugging Face (variante cuantizada): https://huggingface.co/Thuul/Timestral-28M-quantized
- Modelo base: https://huggingface.co/mistralai/Timestral-28M
- Repositorio del paquete timestral: https://github.com/mistralai/timestral.git
- Licencia: archivo `LICENSE` incluido en el repositorio de Hugging Face
