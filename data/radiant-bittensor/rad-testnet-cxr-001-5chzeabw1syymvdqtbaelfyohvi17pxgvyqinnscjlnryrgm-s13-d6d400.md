# radiant-bittensor/rad-testnet-cxr-001-5ChZeabW1syyMvDQtbaeLfYohvi17PxGVyQinNscjLnrYRgM-s13-d6d400

## Resumen

RADiant team miner weights (v1) es un conjunto de pesos publicado por el usuario radiant-bittensor para una solución de precribado de radiografías de tórax dentro de la testnet de Bittensor (netuid 706). El modelo no es una red entrenada desde cero, sino un clasificador multicabeza construido sobre el backbone DenseNet-121 de torchxrayvision (`densenet121-res224-all`), convertido a safetensors y complementado con cabezas logísticas independientes para tuberculosis, silicosis, neumonía y fibrosis.

Cada etiqueta produce una probabilidad independiente calculada a partir de características DenseNet agrupadas (1024 dimensiones) y los 18 logits de patología de torchxrayvision. El sesgo de cada cabeza está desplazado para que la probabilidad 0,5 coincida con el umbral óptimo en F2 obtenido fuera de pliegue, y los pesos se dividen por una temperatura de 2,5 para reducir la saturación tras el redondeo a tres decimales.

Su relevancia es acotada: se trata de un artefacto de competición y de investigación, con 7.049.682 parámetros de pesos completos, licencia Apache-2.0 y cero descargas en el momento de la consulta. No es un dispositivo médico y no debe usarse con fines clínicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN DenseNet-121 (backbone torchxrayvision `densenet121-res224-all`) con cabezas logísticas independientes por etiqueta |
| Parametros totales | 7.049.682 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de imagen de 224 px) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors` y `heads.safetensors`) |

## Arquitectura y entrenamiento

El modelo emplea un backbone DenseNet-121 idéntico al de `densenet121-res224-all` de torchxrayvision (Apache-2.0), sin modificar y convertido a safetensors. Sobre las características agrupadas de 1024 dimensiones del backbone, junto con los 18 logits de patología que este produce, se entrenan cuatro cabezas logísticas independientes (una por etiqueta), con estandarización de características (`mu`, `sd`) y pesos y sesgos (`W`, `b`). El sesgo de cada cabeza se desplaza para situar la probabilidad 0,5 en el umbral óptimo en F2 hallado fuera de pliegue, y los pesos se dividen por una temperatura de 2,5. El preprocesado indicado en `config.json` aplica una ventana de percentiles 0,5/99,5 por imagen y una entrada de 224 px.

Los datos de entrenamiento proceden de los conjuntos de tuberculosis de Shenzhen y Montgomery County (Jaeger et al., 2014) y de NIH ChestX-ray14 (Wang et al., 2017), este último mediante una copia de 320 px. No se usaron imágenes de silicosis: la salida de silicosis es una combinación fija de las salidas Fibrosis, Nodule y Mass del backbone. El autor documenta tres versiones: v1 (una cabeza logística por etiqueta), v1.1 (cabezas divididas por temperatura 2,5) y v2 (cabeza de tuberculosis como mezcla de una cabeza sobre logits de patología y otra sobre características completas, entrenada solo con Shenzhen y Montgomery).

## Capacidades

- Clasificación de radiografías de tórax con cuatro salidas probabilísticas independientes: tuberculosis, silicosis, neumonía y fibrosis.
- Preprocesado integrado por ventana de percentiles 0,5/99,5 por imagen y redimensionado a 224 px.
- Umbrales calibrados por etiqueta para optimizar F2 (probabilidad 0,5 = umbral F2 óptimo fuera de pliegue).
- No dispone de generación de texto, razonamiento, código, matemáticas ni capacidades multimodales más allá de la imagen.
- No dispone de tool calling ni de soporte para agentes.
- No dispone de modo de razonamiento ni etiquetas think.
- Capacidades multilingües: no disponibles (modelo de visión sin componente lingüístico).

## Casos de uso

- Investigación en precribado de tuberculosis: el modelo permite obtener una probabilidad de tuberculosis por radiografía y comparar umbrales en conjuntos propios, gracias a la cabeza calibrada en F2 y a los datos de Shenzhen y Montgomery.
- Evaluación de generalización entre hospitales: la validación leave-one-hospital-out documentada (Montgomery 0,912, Shenzhen 0,860 de AUROC) sirve como referencia para estudiar el comportamiento en un centro no visto.
- Competición en la testnet de Bittensor (netuid 706): los pesos están pensados como solución de minero para la tarea RADiant, con salidas redondeadas a tres decimales y temperatura 2,5 para reducir saturación.
- Prototipado de pipelines de triaje radiológico: al ser un DenseNet-121 de 7 millones de parámetros, puede ejecutarse en CPU o en GPU de gama baja para pruebas de concepto internas.
- Análisis de cohortes de NIH ChestX-ray14: las cabezas de neumonía y fibrosis están entrenadas con validación cruzada de 5 pliegues agrupada por paciente, lo que facilita reproducir la evaluación sobre ese conjunto.
- Estudio de calibración y umbrales: el diseño de sesgos desplazados y temperatura permite analizar cómo afecta el redondeo a la decisión final sin cambiar el ranking.
- Referencia negativa para silicosis: al no haber datos etiquetados, la salida de silicosis es un proxy fijo útil para documentar la ausencia de cobertura real de esa patología.

## Benchmarks y rendimiento

Resultados de validación declarados por el autor (no son puntuaciones de RADiant):

| Etiqueta | Validación | AUROC | F2 a 0,5 |
|---|---|---|---|
| Tuberculosis | leave-one-hospital-out (Montgomery 0,912; Shenzhen 0,860) | 0,886 | 0,815 |
| Neumonía | NIH, 5 pliegues agrupados por paciente | 0,756 | 0,512 |
| Fibrosis | NIH, 5 pliegues agrupados por paciente | 0,781 | 0,582 |
| Silicosis | sin datos etiquetados; cabeza proxy fija | no disponible | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 7.049.682 parámetros en precisión completa el peso ronda las decenas de MB, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no disponible; por tamaño, cualquier GPU consumer (por ejemplo, RTX 3060 o superior) es suficiente, aunque el autor no publica requisitos.
- Cabe en GPU consumer: sí, por el tamaño del modelo (DenseNet-121 de ~7 M de parámetros).
- Opciones de despliegue: no disponible; al ser safetensors con backbone torchxrayvision, el despliegue natural sería mediante PyTorch, pero no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de visión de este tipo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RADiant team miner weights v1 | 7.049.682 | imagen 224 px | AUROC 0,886 tuberculosis; 0,756 neumonía; 0,781 fibrosis | Apache-2.0 | Hugging Face (0 descargas) |
| torchxrayvision `densenet121-res224-all` | no disponible en la información | imagen 224 px | no disponible en la información | Apache-2.0 | GitHub mlmed/torchxrayvision |
| Alternativas de clasificación de radiografía de tórax | no disponible | no disponible | no disponible | no disponible | no disponible |

El único comparable documentado es el propio backbone de torchxrayvision, del que este modelo hereda los pesos y añade cabezas específicas para cuatro etiquetas.

## Limitaciones y advertencias

- No es un dispositivo médico: el autor indica explícitamente que es solo para investigación y competición.
- La salida de silicosis no está entrenada con imágenes etiquetadas; es una combinación fija de las salidas Fibrosis, Nodule y Mass del backbone y no debe interpretarse como detección real de silicosis.
- El rendimiento en neumonía y fibrosis es moderado (AUROC 0,756 y 0,781; F2 0,512 y 0,582), lo que limita su uso en entornos con requisitos de sensibilidad altos.
- La validación de tuberculosis es leave-one-hospital-out sobre dos conjuntos (Montgomery y Shenzhen); no hay evidencia de generalización a otros centros o poblaciones.
- El redondeo a tres decimales y la temperatura 2,5 reducen la saturación de salidas, pero pueden afectar a la interpretación de probabilidades extremas.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no aplica como modelo generativo, pero sí existe riesgo de falsos positivos y falsos negativos en la clasificación.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el propio autor restringe el uso a investigación y competición.
- El repositorio figura con 0 descargas y 0 likes, y el tamaño del repo es 0.0 GB en los metadatos, lo que sugiere que los archivos pueden no estar disponibles o no haberse materializado en el Hub.
- No se documentan idiomas ni cuantizaciones, y no hay pipeline declarado en el Hub.

## Enlaces

- Hugging Face: https://huggingface.co/radiant-bittensor/rad-testnet-cxr-001-5ChZeabW1syyMvDQtbaeLfYohvi17PxGVyQinNscjLnrYRgM-s13-d6d400
- torchxrayvision (backbone y pesos originales): https://github.com/mlmed/torchxrayvision
