# Thuul/Timestral-123M-quantized

## Resumen

Timestral-123M-quantized es una versión cuantizada del modelo de series temporales Timestral-123M de Mistral AI, publicada por el usuario independiente Thuul. El modelo original está diseñado para forecasting (predicción de series temporales) y esta variante ofrece los mismos pesos comprimidos en tres configuraciones de cuantización (8 bits, 6 bits y mixta 6-4-3 bits) para reducir el tamaño de descarga de 490,4 MB a entre 97,6 MB y 131,1 MB, es decir, entre 3,7 y 5,0 veces menos.

Es relevante porque permite descargar el modelo en entornos con ancho de banda o almacenamiento limitados, aunque la cuantización no reduce el uso de memoria ni acelera la inferencia: un script incluido expande cada variante a un checkpoint float32 del tamaño original (490,4 MB) que el paquete upstream `timestral` carga sin cambios. La cuantización es, por tanto, una optimización exclusiva de transporte y distribución, no de rendimiento en ejecución.

El modelo tiene 123 millones de parámetros, está especializado en forecasting de series temporales con salida de cuantiles (21 niveles) y se distribuye bajo la licencia Modified MIT de Mistral AI con una condición de ingresos que excluye a empresas con ingresos mensuales consolidados superiores a 20 millones de dólares.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (modelo de series temporales; el paquete upstream es `timestral`) |
| Parámetros totales | 123M |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (en los tests se usaron contextos de 512 a 2.048 pasos) |
| Tipos de cuantización | 8-bit, 6-bit y mixta 6-4-3-bit |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | Modified MIT de Mistral AI con condición de ingresos (umbral de 20 M USD/mes) |
| Formato de pesos | Safetensors cuantizados; el script incluido los expande a float32 safetensors |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo original Timestral-123M en la información proporcionada. Se trata de un modelo de 123 millones de parámetros especializado en forecasting de series temporales, con una interfaz de inferencia que acepta contextos de series (forma `(batch, variates, steps)`) y devuelve cuantiles de predicción (forma `(batch, variates, prediction_length, 21)`), lo que indica una cabeza de salida probabilística con 21 niveles de cuantil.

La variante cuantizada no modifica el entrenamiento del modelo base: aplica cuantización post-entrenamiento sobre los pesos de mistralai/Timestral-123M. Los planes de cuantización se seleccionaron mediante una búsqueda greedy sobre 24 planes mixtos en un conjunto de selección, y se evaluaron en un conjunto held-out de 384 series sintéticas adicionales con 23 planes candidatos fijados de antemano. No se dispone de datos sobre el número de tokens o pasos de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Forecasting de series temporales: predicción de horizontes de 48 a 1.280 pasos a partir de contextos de 512 a 2.048 pasos.
- Predicción probabilística: salida de 21 niveles de cuantil por paso y por variate.
- Soporte de múltiples variates por serie (series multivariantes).
- Manejo de series con covariates conocidas en el futuro y covariates pasadas con lag.
- Evaluado en 12 tipos de series sintéticas: estacionales, doble estacionalidad, tendencia, random walk, estacionalidad multiplicativa, intermitentes, cambios de nivel, picos, niveles grandes, bloques faltantes y covariates.
- No es un modelo de lenguaje: no soporta generación de texto, tool calling, agentes ni capacidades multilingües.

## Casos de uso

- Predicción de demanda en retail: el modelo puede generar pronósticos probabilísticos con intervalos de confianza (21 cuantiles) para horizontes de hasta 1.280 pasos, útil para planificación de inventario con incertidumbre explícita.
- Planificación de capacidad en infraestructura: forecasting de métricas de carga (CPU, red, almacenamiento) con contextos de hasta 2.048 pasos, aprovechando el soporte de covariates conocidas en el futuro (por ejemplo, calendario o eventos planificados).
- Distribución de modelos en entornos con ancho de banda limitado: la variante 8bit reduce la descarga a 131,1 MB (3,7 veces menos), adecuada para despliegues en edge o contenedores con imágenes pequeñas, expandiendo a float32 en el arranque.
- Pronóstico financiero de series sintéticas o anonimizadas: el modelo maneja cambios de nivel, picos y random walks, patrones habituales en series de precios y volúmenes.
- Monitorización de sensores industriales: series con bloques faltantes e intermitencias, donde el modelo fue evaluado específicamente en esos regímenes.
- Investigación en métodos de cuantización: el repositorio incluye métricas reproducibles (SQL, cobertura de intervalos, distancia a los pronósticos float32) que sirven como referencia para estudiar el impacto de la cuantización en modelos de series temporales.
- Prototipado rápido en CPU: el modelo se probó en CPU con `timestral 1.0.0` y `torch 2.16.0`, lo que permite ejecutar pronósticos sin GPU en entornos de desarrollo.

## Benchmarks y rendimiento

Los resultados publicados se midieron sobre 384 series sintéticas (12 tipos) con un conjunto held-out de otras 384 series. La métrica es SQL (scaled quantile loss, menor es mejor), y Δ es el cambio porcentual del SQL medio frente al modelo float32 original.

| Variante | Descarga | Reducción vs. original | Resultado held-out | Δ SQL |
|---|---|---|---|---|
| `8bit` | 131,1 MB | 3,7x | Cumple el listón de "como máximo 0,2 % de pérdida" | Aproximadamente 2 % de la escala seasonal-naive respecto al original |
| `6bit` | 108,0 MB | 4,5x | Cumple el listón de "como máximo 1 % de pérdida" | No disponible en detalle |
| `mixed-6-4-3bit` | 97,6 MB | 5,0x | Cumple el listón de "como máximo 1 % de pérdida" | No disponible en detalle |

Los listones son tests de no inferioridad: el extremo superior del intervalo de confianza del 95 % de Δ debe ser como máximo +0,2 % (variante 8bit) o +1 % (variantes 6bit y mixta), con un desplazamiento de cobertura de como máximo 1 punto porcentual en los intervalos del 80 % y del 90 %. De los 23 planes candidatos evaluados, 4 no alcanzaron su listón en el conjunto held-out. No se ejecutó ningún benchmark con datos reales (GIFT-Eval, fev-bench, TIME) con estos pesos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en detalle; el modelo expandido ocupa 490,4 MB en float32, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no se especifican; el modelo se probó en CPU, lo que indica que no requiere GPU.
- Cabe en GPU consumer: sí, con margen amplio (menos de 1 GB de pesos en float32).
- Opciones de despliegue: paquete `timestral` (instalable desde `git+https://github.com/mistralai/timestral.git`), con dependencias `numpy`, `torch`, `safetensors` y `huggingface_hub`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La cuantización no reduce el uso de memoria ni acelera la inferencia, ya que los pesos se expanden a float32 antes de cargarlos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Thuul/Timestral-123M-quantized (8bit) | 123M | No disponible (tests de 512 a 2.048 pasos) | Modified MIT con umbral de 20 M USD/mes | Hugging Face, 131,1 MB |
| mistralai/Timestral-123M (original) | 123M | No disponible (tests de 512 a 2.048 pasos) | Modified MIT con umbral de 20 M USD/mes | Hugging Face, 490,4 MB |
| Otros modelos de forecasting de series temporales | No disponible | No disponible | No disponible | No disponible |

La única comparativa relevante es frente al modelo original: la variante cuantizada ofrece el mismo rendimiento de inferencia (al expandirse a float32) con una descarga entre 3,7 y 5,0 veces menor, a cambio de una pérdida de precisión acotada por los listones descritos. Si el tamaño de descarga no es un problema, el autor recomienda usar directamente el modelo original.

## Limitaciones y advertencias

- La cuantización solo reduce el tamaño de descarga; no reduce el uso de memoria ni acelera la inferencia, porque el script expande los pesos a float32 antes de cargarlos.
- Los resultados de precisión se midieron únicamente sobre series sintéticas; no se ejecutó ningún benchmark con datos reales (GIFT-Eval, fev-bench, TIME).
- La licencia Modified MIT de Mistral AI impide ejercer los derechos de uso, copia, modificación, fusión, publicación, distribución, sublicencia o venta a empresas con ingresos mensuales consolidados globales superiores a 20 millones de dólares (o su equivalente). La condición se aplica también a derivados como estos pesos.
- Las copias deben conservar la atribución y los avisos de permiso de la licencia.
- Thuul no está afiliado a Mistral AI y esta publicación no está respaldada por Mistral AI.
- El modelo no es un modelo de lenguaje: no tiene capacidades de generación de texto, tool calling, agentes ni multilingüismo.
- Riesgo de alucinación: no aplica en el sentido habitual de modelos de lenguaje, pero los pronósticos sobre series fuera de la distribución de entrenamiento pueden ser imprecisos; no se dispone de datos sobre sesgos.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado el 22 de diciembre de 2026, lo que indica que es una publicación reciente sin validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/Thuul/Timestral-123M-quantized
- Modelo base: https://huggingface.co/mistralai/Timestral-123M
- Repositorio del paquete: https://github.com/mistralai/timestral
- Licencia: archivo `LICENSE` dentro del repositorio de Hugging Face
