# radiant-bittensor/rad-testnet-cxr-001-5ChZeabW1syyMvDQtbaeLfYohvi17PxGVyQinNscjLnrYRgM-s11-601cbc

## Resumen

El modelo identificado como `rad-testnet-cxr-001-...` es un conjunto de pesos publicado por `radiant-bittensor` para una solución de pre-detección de patologías en radiografías de tórax, desarrollada en el contexto de la testnet de Bittensor (netuid 706) bajo el proyecto RADiant. No es un modelo de lenguaje: es un clasificador de imagen médica que emite probabilidades independientes para tuberculosis, silicosis, neumonía y fibrosis pulmonar.

Técnicamente, el checkpoint reutiliza el backbone DenseNet-121 de `torchxrayvision` (`densenet121-res224-all`, licencia Apache-2.0) y añade cabezas logísticas por etiqueta entrenadas sobre características pooled de 1024 dimensiones combinadas con los 18 logits de patología del backbone. El total de parámetros ronda los 7,05 millones, lo que lo sitúa en la gama de modelos de visión compactos aptos para GPU de consumo.

Su relevancia es acotada: se trata de un artefacto de competición y testnet, con 0 descargas y 0 likes en el Hub en el momento de la consulta, y el propio autor lo restringe a uso de investigación y competición, declarando explícitamente que no es un dispositivo médico. Aun así, documenta un enfoque interesante de reutilización de un backbone público con cabezas ligeras calibradas para umbral F2.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CNN DenseNet-121 (backbone `torchxrayvision` `densenet121-res224-all`) + cabezas logísticas por etiqueta |
| Parámetros totales | 7.049.682 (metadatos del Hub) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de visión, entrada de imagen de 224 px) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponibles (no es un modelo de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`, `heads.safetensors`) |

## Arquitectura y entrenamiento

El backbone es DenseNet-121 preentrenado y distribuido por `torchxrayvision` como `densenet121-res224-all`, sin cambios respecto al original y convertido a safetensors. Sobre las características pooled de 1024 dimensiones del backbone se concatenan los 18 logits de patología de `torchxrayvision`, y sobre ese vector se entrena una cabeza logística independiente por etiqueta (`W`, `b`). El fichero `heads.safetensors` incluye además la estandarización de características (`mu`, `sd`). Cada sesgo se desplaza para que una probabilidad de 0,5 coincida con el umbral óptimo en F2 obtenido out-of-fold, y pesos y sesgos se dividen por una temperatura de 2,5 para reducir la saturación tras el redondeo a 3 decimales, sin alterar el ranking ni las decisiones.

Los datos de entrenamiento declarados son los conjuntos de tuberculosis NLM Shenzhen y Montgomery County (Jaeger et al., 2014) y NIH ChestX-ray14 (Wang et al., 2017), este último mediante una copia de 320 px. No se usaron imágenes de silicosis: la salida de silicosis es una combinación fija de las salidas Fibrosis, Nodule y Mass del backbone. El preprocesado indicado en `config.json` aplica una ventana de percentiles 0,5/99,5 por imagen. No se documenta uso de RLHF, DPO ni técnicas de decodificación especulativa, al no tratarse de un modelo generativo.

## Capacidades

- Clasificación multietiqueta de radiografías de tórax con probabilidades independientes para tuberculosis, silicosis, neumonía y fibrosis.
- Pre-detección orientada a cribado (pre-screening), con umbrales calibrados en F2 para favorecer el recall.
- Entrada de imagen de 224 px con preprocesado de ventana por percentiles 0,5/99,5.
- Reutilización de los 18 logits de patología de `torchxrayvision` como características adicionales de las cabezas.
- No soporta generación de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No dispone de modo de razonamiento ni de etiquetas think.

## Casos de uso

- Cribado preliminar de tuberculosis en programas de salud pública: el modelo emite una probabilidad por imagen que puede priorizar radiografías para revisión radiológica, aprovechando su AUROC de 0,886 en validación leave-one-hospital-out (Montgomery 0,912, Shenzhen 0,860).
- Investigación en competiciones de imagen médica: sirve como línea base reproducible sobre DenseNet-121 con cabezas ligeras, útil para comparar estrategias de calibración y umbrales F2.
- Experimentación en la testnet de Bittensor (netuid 706): los pesos están pensados para mineros del proyecto RADiant, de modo que pueden desplegarse como referencia en el circuito de validación de la testnet.
- Análisis de cohortes NIH ChestX-ray14: con AUROC de 0,756 en neumonía y 0,781 en fibrosis en validación agrupada por paciente a 5 folds, puede emplearse para triaje interno de conjuntos de investigación.
- Prototipado de pipelines de visión médica: el formato safetensors y la separación entre `model.safetensors` y `heads.safetensors` facilitan integrar el backbone y sustituir las cabezas por otras entrenadas con datos propios.
- Docencia y auditoría de modelos: por su tamaño reducido (7,05 M de parámetros) y su licencia Apache-2.0, es adecuado para estudiar cómo se calibran umbrales por etiqueta y cómo se mitiga la saturación de probabilidades con temperatura.

## Benchmarks y rendimiento

Resultados de validación declarados por el autor (no son puntuaciones oficiales de RADiant):

| Etiqueta | Validación | AUROC | F2 a 0,5 |
|---|---|---|---|
| Tuberculosis | Leave-one-hospital-out (Montgomery 0,912; Shenzhen 0,860) | 0,886 | 0,815 |
| Neumonía | NIH, 5-fold agrupado por paciente | 0,756 | 0,512 |
| Fibrosis | NIH, 5-fold agrupado por paciente | 0,781 | 0,582 |
| Silicosis | Sin datos etiquetados; cabeza proxy fija | No disponible | No disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para 7,05 M de parámetros, más el overhead de activaciones de DenseNet-121 a 224 px; cabe holgadamente en cualquier GPU de consumo.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM; no requiere A100 ni H100.
- Cabe en GPU de consumo: sí, incluidas GTX 1060, RTX 3050, RTX 4090 y similares.
- Opciones de despliegue: PyTorch con los ficheros safetensors; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un clasificador de imagen.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (RADiant testnet cxr-001) | 7,05 M | Imagen 224 px | AUROC 0,886 TB; 0,756 neumonía; 0,781 fibrosis | Apache-2.0 | Hugging Face, 0 descargas |
| `torchxrayvision` `densenet121-res224-all` | ~7 M (DenseNet-121) | Imagen 224 px | 18 patologías; referencia del backbone | Apache-2.0 | GitHub mlmed/torchxrayvision |
| Modelos de clasificación CXR basados en ResNet-50 | No disponible | Imagen 224 px | No disponible | Variable | Repositorios académicos |

La comparativa cuantitativa con alternativas concretas no está disponible en la información proporcionada; el único punto de referencia documentado es el propio backbone de `torchxrayvision`.

## Limitaciones y advertencias

- El autor declara explícitamente que el modelo es solo para investigación y competición, y que no es un dispositivo médico.
- La cabeza de silicosis no se entrenó con imágenes etiquetadas: es una combinación fija de salidas del backbone (Fibrosis, Nodule, Mass), por lo que su fiabilidad es dudosa.
- El AUROC de neumonía (0,756) y fibrosis (0,781) es moderado, con F2 de 0,512 y 0,582 respectivamente, lo que implica una tasa apreciable de falsos positivos y falsos negativos.
- El modelo se entrenó con datos de dos hospitales (Shenzhen, Montgomery) y NIH; el rendimiento puede degradarse en dominios de imagen distintos (otro equipo, otra población, otra técnica de rayos X).
- Riesgo de sesgo por composición de los conjuntos de entrenamiento, no evaluado en la documentación disponible.
- La temperatura de 2,5 aplicada a las cabezas modifica la escala de las probabilidades; aunque el ranking se mantiene, las probabilidades no deben interpretarse como calibradas clínicamente.
- El repositorio figura con 0 GB de tamaño y 0 descargas, y el artefacto corresponde a una testnet, por lo que no hay garantía de mantenimiento ni de versiones estables.
- No se especifican idiomas ni metadatos de pipeline en el Hub; no aplica el uso como modelo de lenguaje.

## Enlaces

- Hugging Face: https://huggingface.co/radiant-bittensor/rad-testnet-cxr-001-5ChZeabW1syyMvDQtbaeLfYohvi17PxGVyQinNscjLnrYRgM-s11-601cbc
- Repositorio del backbone: https://github.com/mlmed/torchxrayvision
