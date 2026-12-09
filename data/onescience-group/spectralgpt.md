# OneScience-Group/SpectralGPT

## Resumen

SpectralGPT es un modelo fundacional (foundation model) para teledetección espectral, es decir, para el aprendizaje de representaciones sobre imágenes multiespectrales e hiperespectrales de satélite. Lo desarrolla un equipo de investigación de la Universidad Politécnica del Noroeste (Northwestern Polytechnical University) junto con otras instituciones, y esta implementación en Hugging Face la publica la organización OneScience-Group bajo el paraguas de su plataforma AI4S para ciencias de la Tierra. El modelo aborda el problema de obtener representaciones transferibles a partir de cubos de datos espectrales, donde las arquitecturas de visión convencionales (entrenadas sobre RGB) no explotan la información de las bandas no visibles.

Técnicamente se apoya en un autoencoder enmascarado (masked autoencoder, MAE) con parcheado espacial-espectral en 3D, lo que le permite modelar conjuntamente la estructura espacial y las correlaciones entre bandas espectrales. El preentrenamiento es progresivo en dos etapas: primero sobre parches de 96x96 píxeles y 12 bandas de fMoW-Sentinel, y después sobre parches de 128x128 de BigEarthNet, interpolando las codificaciones posicionales espaciales entre ambas resoluciones.

Su relevancia actual reside en que proporciona un punto de partida preentrenado para tareas downstream de observación de la Tierra (clasificación de cobertura del suelo, segmentación semántica, detección de cambios) sin necesidad de entrenar desde cero con datos etiquetados, que en teledetección son escasos y costosos. No obstante, conviene señalar que el repositorio, en el momento de la consulta, todavía no publica los pesos entrenados: el apartado de pesos indica que se subirán próximamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con autoencoder enmascarado (MAE) y parcheado espacial-espectral 3D |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (opera sobre parches de 96x96 y 128x128 píxeles con 12 bandas) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (inglés; el modelo procesa datos numéricos, no texto) |
| Licencia | GPL-3.0 |
| Formato de pesos | no disponible (el repositorio prevé archivos .pth en la carpeta `weight/`, aún no publicados) |

## Arquitectura y entrenamiento

SpectralGPT emplea un transformer con un esquema de masked autoencoding adaptado a datos espectrales. En lugar de dividir la imagen en parches puramente espaciales, aplica un parcheado 3D que agrupa vecindades espaciales junto con las bandas espectrales, de modo que cada token codifica simultáneamente información de varias longitudes de onda. Durante el preentrenamiento se enmascara una fracción de estos tokens y el modelo aprende a reconstruir la señal original, lo que fuerza al encoder a capturar tanto la textura espacial como las firmas espectrales de las cubiertas terrestres.

El entrenamiento es progresivo y consta de dos fases: una primera sobre parches de 96x96 píxeles y 12 bandas procedentes de fMoW-Sentinel, y una segunda sobre parches de 128x128 de BigEarthNet. Entre ambas fases se interpolan las codificaciones posicionales espaciales para adaptar el modelo a la nueva resolución. La model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron etapas de RLHF o DPO (no tendría sentido en un modelo de representación visual, pero no se documenta ninguna etapa de ajuste por preferencias). Tampoco se especifican el número de parámetros ni la profundidad del transformer.

## Capacidades

- Aprendizaje de representaciones espaciales-espectrales a partir de imágenes multiespectrales de 12 bandas (típicas de Sentinel-2).
- Reconstrucción enmascarada de parches espaciales-espectrales, con evaluación mediante MSE, MAE, PSNR, ángulo espectral y RMSE por banda.
- Extracción de características transferibles para clasificación de cobertura del suelo (por ejemplo, EuroSAT, BigEarthNet).
- Adaptación a segmentación semántica a nivel de píxel.
- Adaptación a detección de cambios bi-temporal sobre pares de imágenes de la misma zona.
- Entrenamiento distribuido multi-GPU mediante `torchrun` y soporte de aceleradores GPU y DCU (con DTK 25.04.2 o superior).
- No dispone de generación de texto, tool calling, capacidades de agente ni procesamiento de lenguaje natural: es un modelo de visión por satélite, no un modelo de lenguaje.

## Casos de uso

- Clasificación de cobertura del suelo a gran escala: se toma el encoder preentrenado, se le añade una cabeza de clasificación y se ajusta con etiquetas de EuroSAT o BigEarthNet; el preentrenamiento multiespectral reduce la dependencia de grandes volúmenes de datos anotados.
- Segmentación semántica de usos del suelo: se adapta el encoder a una arquitectura de segmentación para producir mapas de cobertura a nivel de píxel, aprovechando que el modelo ya ha aprendido estructuras espaciales y espectrales conjuntas.
- Detección de cambios urbanos o agrícolas: se procesan dos imágenes bi-temporales de la misma zona y se comparan las representaciones para localizar deforestación, nuevas construcciones o cambios en cultivos.
- Monitorización medioambiental: seguimiento de masas de agua, humedad del suelo o estado de la vegetación mediante las firmas espectrales que el modelo codifica en sus representaciones.
- Validación de pipelines de teledetección: el repositorio incluye datos sintéticos y scripts (`fake_data.py`, `train.py`, `inference.py`, `result.py`) para verificar flujos de entrenamiento, inferencia y evaluación antes de escalar a datos reales.
- Investigación en modelos fundacionales geoespaciales: sirve como base para experimentar con preentrenamiento progresivo, parcheado 3D y transferencia a dominios espectrales distintos de Sentinel-2.
- Preprocesado de datos para otros modelos: las representaciones extraídas pueden alimentar clasificadores ligeros o sistemas de recuperación de imágenes por similitud espectral.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente describe las métricas de evaluación del propio pipeline (MSE, MAE, PSNR, ángulo espectral y RMSE por banda) y advierte que los resultados sobre datos sintéticos solo validan el flujo de ingeniería y no representan el rendimiento del artículo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; depende del tamaño del modelo, que no se documenta.
- GPU recomendadas: se recomienda GPU o DCU; la model card no especifica modelos concretos (A100, H100, RTX 4090, etc.).
- Compatibilidad con GPU de consumo: no confirmada; el repositorio menciona que la CPU sirve para validaciones pequeñas de conectividad, pero el entrenamiento e inferencia completos serían lentos.
- Aceleradores DCU: requieren DTK 25.04.2 o superior (o la versión recomendada por OneScience para el clúster en uso).
- Opciones de despliegue: scripts propios en PyTorch (`scripts/train.py`, `scripts/inference.py`), con soporte de entrenamiento distribuido vía `torchrun --nproc_per_node=8`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| SpectralGPT | no disponible | Parches 96x96 y 128x128, 12 bandas | GPL-3.0 | Pesos aún no publicados; scripts de entrenamiento e inferencia disponibles |
| Otros modelos fundacionales de teledetección (p. ej. variantes tipo ViT preentrenadas en Sentinel-2) | no disponible | no disponible | variable | no disponible en la informacion proporcionada |

No se dispone de datos comparativos verificables en la información proporcionada para establecer una comparación cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- Los pesos entrenados no están publicados en el momento de la consulta: el repositorio indica que se subirán "próximamente" a la carpeta `weight/`, por lo que no es posible usar el modelo preentrenado de forma inmediata.
- Los resultados que produce el pipeline por defecto se obtienen sobre datos sintéticos y solo validan el flujo de ingeniería; no son representativos del rendimiento descrito en el artículo.
- La licencia GPL-3.0 es copyleft: su uso en productos comerciales puede obligar a liberar el código derivado, lo que supone una restricción relevante para producción.
- El modelo está diseñado para 12 bandas y resoluciones de 96x96 y 128x128; datos con otro número de bandas, orden espectral distinto o resoluciones diferentes requieren preprocesado y posiblemente reentrenamiento.
- No se documentan sesgos específicos, pero al entrenarse sobre fMoW-Sentinel y BigEarthNet hereda la distribución geográfica y temporal de esos datasets, con posible infrarrepresentación de ciertas regiones y tipos de cobertura.
- Riesgo de alucinación en el sentido de reconstrucciones o predicciones plausibles pero incorrectas en zonas enmascaradas o con cobertura nubosa; las métricas de reconstrucción deben validarse por banda.
- No es un modelo de lenguaje: no procesa texto ni instrucciones, y no soporta tool calling ni razonamiento multi-paso.
- El protocolo de datos NPZ exige conservar los metadatos `protocol` y `data_source`; su omisión puede invalidar el entrenamiento con datos reales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OneScience-Group/SpectralGPT
- Paper: https://arxiv.org/abs/2311.07113
- Entorno OneCode (experiencia online): https://web-2069360198568017922-iaaj.ksai.scnet.cn:58043/home
