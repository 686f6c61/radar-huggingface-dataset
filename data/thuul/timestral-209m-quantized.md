# Thuul/Timestral-209M-quantized

## Resumen

Timestral-209M-quantized es una version cuantizada del modelo de series temporales Timestral-209M de Mistral AI, publicada por el usuario independiente Thuul. El modelo original es un transformer de 209 millones de parametros disenado para forecasting de series temporales, con soporte para contexto variable (512 a 2.048 pasos) y horizontes de prediccion de hasta 1.280 pasos. Esta version cuantizada ofrece tres variantes (8-bit, 6-bit y mixed 8-4-bit) que reducen el tamano de descarga entre 3,8 y 4,6 veces respecto al checkpoint original en float32 (837,3 MB), sin que el modelo pueda cargarse directamente cuantizado: requiere un script de de-cuantizacion que lo expande de vuelta a float32 antes de usarlo con el paquete `timestral`.

La relevancia de esta publicacion es limitada: no reduce el uso de memoria ni mejora la velocidad de inferencia, solo el tamano de descarga. Ademas, la licencia Modified MIT de Mistral AI impone una restriccion de ingresos (no se pueden ejercer los derechos si la empresa supera 20 millones de dolares mensuales consolidados). El autor advierte explicitamente de que no esta afiliado a Mistral AI y de que la evaluacion de precision se ha hecho solo con series sinteticas, sin benchmarks de datos reales como GIFT-Eval, fev-bench o TIME.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer para forecasting de series temporales (modelo base: mistralai/Timestral-209M) |
| Parametros totales | 209M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 a 2.048 pasos (segun el autor, en la evaluacion de series sinteticas) |
| Tipos de cuantizacion | 8-bit, 6-bit, mixed 8-4-bit (requiere de-cuantizacion a float32 antes de la inferencia) |
| Idiomas soportados | no disponible (modelo de series temporales, no de texto) |
| Licencia | mistral-modified-mit (con condicion de ingresos: no aplicable si la empresa supera 20M USD mensuales) |
| Formato de pesos | safetensors (variantes cuantizadas) + script de de-cuantizacion a float32 |

## Arquitectura y entrenamiento

El modelo base Timestral-209M es un transformer de Mistral AI especializado en forecasting de series temporales. La model card de esta version cuantizada no detalla la arquitectura interna, los datos de entrenamiento ni si hubo RLHF o DPO; esa informacion corresponderia al modelo original `mistralai/Timestral-209M`, no disponible en la informacion proporcionada.

La innovacion tecnica de esta publicacion es el proceso de cuantizacion. El autor cuantizo el checkpoint original en float32 (837,3 MB) a tres variantes: `8bit` (222,6 MB, 3,8x mas pequeno), `6bit` (183,4 MB, 4,6x mas pequeno) y `mixed-8-4bit` (209,7 MB, 4,0x mas pequeno). El plan mixed se obtuvo mediante una busqueda voraz sobre 27 planes mixtos en un conjunto de seleccion, y se valido en un conjunto held-out de 384 series sinteticas con 23 planes candidatos fijados de antemano. El script `timestral_dequantize.py` expande cualquier variante a un checkpoint float32 del tamano original (837,3 MB) con los nombres y formas de tensor originales, que el paquete `timestral` carga sin cambios.

## Capacidades

- Forecasting de series temporales univariantes y multivariantes (la salida tiene forma `[series, variates, steps, quantiles]`, con 21 niveles de cuantil).
- Prediccion probabilistica mediante cuantiles (21 niveles), no solo puntual.
- Soporte de contexto variable: la evaluacion cubre contextos de 512 a 2.048 pasos.
- Horizontes de prediccion de 48 a 1.280 pasos.
- Manejo de series con estacionalidad simple y doble, tendencia, random walk, estacionalidad multiplicativa, series intermitentes, cambios de nivel, picos, bloques de datos faltantes, covariables futuras conocidas y covariables pasadas con lag.
- No es un modelo de texto: no tiene capacidades de generacion de lenguaje, codigo, matematicas, vision, tool calling ni agentes.
- No se menciona soporte multilingue (no aplica al ser un modelo de series temporales).

## Casos de uso

- Prediccion de demanda y planificacion de inventario: el modelo puede generar intervalos de prediccion (21 cuantiles) para horizontes de hasta 1.280 pasos, lo que permite planificar stock con bandas de incertidumbre en lugar de una unica estimacion puntual.
- Monitorizacion de infraestructura y metricas de sistemas: con contexto de hasta 2.048 pasos y soporte de covariables futuras conocidas (por ejemplo, calendario de despliegues o ventanas de mantenimiento), puede anticipar picos de carga o degradaciones.
- Forecasting financiero de series cortas: la evaluacion cubre random walk y cambios de nivel, patrones frecuentes en series de precios y tipos de cambio, con prediccion probabilistica por cuantiles.
- Analisis de series con datos faltantes: el modelo se evaluo especificamente con bloques de datos faltantes, por lo que es adecuado para sensores o registros con huecos.
- Series intermitentes: la evaluacion incluye series intermitentes, utiles en escenarios de demanda esporadica o eventos poco frecuentes.
- Uso en entornos con ancho de banda o almacenamiento limitado: la variante `6bit` (183,4 MB) o `mixed-8-4bit` (209,7 MB) reducen el tamano de descarga respecto al original (837,3 MB), aunque la inferencia sigue requiriendo expandir a float32.
- Evaluacion e investigacion reproducida: el script de de-cuantizacion y la metodologia de evaluacion (SQL escalado, cobertura al 80 % y 90 %) permiten reproducir los resultados en series sinteticas.

## Benchmarks y rendimiento

La model card reporta resultados de precision sobre 384 series sinteticas (12 tipos) y un conjunto held-out de otras 384 series. La metrica es SQL (scaled quantile loss: pinball loss medio sobre 21 niveles de cuantil, escalado por el error seasonal-naive del contexto). No se ejecuto ningun benchmark de datos reales (GIFT-Eval, fev-bench, TIME).

| Variante | Descarga | Reduccion vs. original | Resultado held-out | Barra cumplida |
|---|---|---|---|---|
| `8bit` | 222,6 MB | 3,8x | cumple | <= 0,2 % de perdida |
| `6bit` | 183,4 MB | 4,6x | cumple | <= 1 % de perdida |
| `mixed-8-4bit` | 209,7 MB | 4,0x | cumple | <= 0,2 % de perdida |

Notas del autor: `8bit` es la variante por defecto recomendada (predicciones mas cercanas al original, aproximadamente un 2 % de la escala seasonal-naive de distancia). `mixed-8-4bit` es la variante mas pequena que cumple la barra del 0,2 %, pero el autor advierte de que sus cifras held-out son algo optimistas porque el plan se selecciono tras la ejecucion held-out. De los 23 planes candidatos fijados de antemano, 4 perdieron su barra en el conjunto held-out.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El modelo tiene 209M de parametros; tras de-cuantizar a float32 ocupa 837,3 MB en disco, por lo que la huella en memoria seria del orden de ese tamano mas el contexto de inferencia.
- GPU recomendadas: no disponible. El autor indica que la prueba de uso se realizo en CPU (timestral 1.0.0, torch 2.16.0, Python 3.11), no en GPU.
- Cabe en GPU consumer: no disponible de forma explicita, pero por tamano (209M de parametros) es plausible que quepa en cualquier GPU consumer moderna; no se aportan datos de prueba.
- Opciones de despliegue: paquete `timestral` (instalable desde `git+https://github.com/mistralai/timestral.git`), con `TimestralForecaster.from_pretrained(...)`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El autor indica que el uso de memoria y la velocidad son los del modelo original tras la de-cuantizacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Thuul/Timestral-209M-quantized | 209M | 512-2.048 pasos | 8-bit, 6-bit, mixed 8-4-bit (de-cuantizable) | mistral-modified-mit (condicion de ingresos) | Hugging Face |
| mistralai/Timestral-209M | 209M | 512-2.048 pasos | float32 original (837,3 MB) | mistral-modified-mit (condicion de ingresos) | Hugging Face |
| Otros modelos de forecasting de series temporales (Chronos, GluonTS, fev) | no disponible | no disponible | no disponible | no disponible | mencionados solo como referencias de metricas, sin datos comparativos |

La unica comparativa directa disponible es con el modelo original: la version cuantizada reduce el tamano de descarga pero no mejora memoria ni velocidad, y requiere un paso extra de de-cuantizacion. El autor recomienda usar el original si el tamano de descarga no es un problema.

## Limitaciones y advertencias

- La cuantizacion solo reduce el tamano de descarga; no reduce el uso de memoria ni acelera la inferencia, porque el modelo debe expandirse a float32 antes de usarse.
- La evaluacion de precision se ha hecho exclusivamente con series sinteticas; no se ejecuto ningun benchmark de datos reales (GIFT-Eval, fev-bench, TIME).
- Las cifras held-out de `mixed-8-4bit` son algo optimistas porque el plan se selecciono tras la ejecucion held-out; de 23 planes candidatos, 4 perdieron su barra.
- Restriccion de licencia: la Modified MIT de Mistral AI prohibe ejercer los derechos de uso, copia, modificacion, fusion, publicacion, distribucion, sublicencia o venta si los ingresos mensuales consolidados globales de la empresa (o del empleador) superan 20 millones de dolares (o equivalente) en el mes anterior. Aplica tambien a derivados como estos pesos.
- El autor no esta afiliado a Mistral AI y la publicacion no esta respaldada por Mistral AI.
- Las copias deben mantener la atribucion y los avisos de permiso de la licencia.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion (no aplica en el sentido de texto, pero si en el de predicciones mal calibradas) ni limitaciones de idioma.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es una publicacion reciente (creada el 22 de diciembre de 2026) sin validacion de la comunidad.
- No se detalla la arquitectura interna, los datos de entrenamiento ni si hubo RLHF/DPO; esa informacion no esta disponible en la model card de esta version.

## Enlaces

- Hugging Face: https://huggingface.co/Thuul/Timestral-209M-quantized
- Modelo base: https://huggingface.co/mistralai/Timestral-209M
- Repositorio del paquete timestral: https://github.com/mistralai/timestral
- Licencia (referenciada en la model card): archivo `LICENSE` dentro del repositorio de Hugging Face
