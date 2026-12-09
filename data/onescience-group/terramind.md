# OneScience-Group/TerraMind

## Resumen

TerraMind es un modelo fundacional generativo "any-to-any" para datos de observación de la Tierra (Earth observation, EO), desarrollado conjuntamente por IBM Research, la Agencia Espacial Europea (ESA) y Forschungszentrum Jülich. El modelo procesa de forma conjunta datos a nivel de píxel y a nivel de token discreto, aprendiendo relaciones entre modalidades tan dispares como radar (Sentinel-1), imágenes ópticas (Sentinel-2), elevación (DEM), cobertura del suelo (LULC), índices de vegetación (NDVI), coordenadas geográficas y texto.

La relevancia de TerraMind radica en su enfoque de multimodalidad generativa aplicada a teledetección: no solo codifica representaciones multimodales, sino que puede predecir tokens de modalidades objetivo (por ejemplo, generar LULC o NDVI a partir únicamente de Sentinel-2 y coordenadas). Se preentrenó sobre aproximadamente 9 millones de muestras del dataset TerraMesh, distribuidas globalmente y alineadas espaciotemporalmente, con cerca de 500 mil millones de tokens de entrenamiento.

El repositorio de Hugging Face corresponde a la integración de TerraMind en el ecosistema OneScience, orientado a validación de ingeniería (entrenamiento, inferencia, evaluación y visualización) con datos sintéticos alineados. Los pesos oficiales de las variantes tiny, small, base y large han sido publicados por IBM y ESA, pero no se incluyen en este repositorio. La licencia es Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal any-to-any con aprendizaje a doble escala (píxel y token discreto); detalles internos no disponibles |
| Parámetros totales | no disponible (existen variantes tiny, small, base y large sin cifras publicadas en la información disponible) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (el repositorio no incluye pesos; los checkpoints de entrenamiento se guardan como `terramind.pt`) |

## Arquitectura y entrenamiento

TerraMind es un modelo generativo multimodal que combina dos escalas de representación: parches de píxeles en bruto y tokens discretos. Esto permite un aprendizaje a doble escala ("dual-scale learning") en el que el modelo maneja simultáneamente la información continua de las imágenes y representaciones tokenizadas de modalidades discretas como LULC, NDVI o radar. El preentrenamiento sigue una estrategia de modelado multimodal enmascarado ("multimodal masked-modeling"): durante el entrenamiento se seleccionan aleatoriamente modalidades de entrada (tanto de píxel como de token) y modalidades objetivo, simulando la predicción de unas a partir de otras.

El modelo se preentrenó con aproximadamente 9 millones de muestras del dataset TerraMesh, distribuidas globalmente y alineadas espaciotemporalmente, sumando cerca de 500 mil millones de tokens. El dataset incluye Sentinel-2 L2A (12 canales), Sentinel-2 L1C (13 canales), RGB (3 canales), Sentinel-1 GRD (2 canales), Sentinel-1 RTC (2 canales) y DEM (1 canal), con dimensiones espaciales de 264×264 y entradas de 224×224 para el modelo oficial. No se detalla en la información disponible si hubo fases de RLHF o DPO.

## Capacidades

- Codificación multimodal conjunta de modalidades de observación de la Tierra: óptica, radar, elevación, cobertura del suelo, índices de vegetación, coordenadas y texto.
- Generación any-to-any: predicción de tokens de modalidades objetivo (LULC, NDVI, radar) a partir de modalidades disponibles (Sentinel-2, coordenadas, texto).
- Aprendizaje a doble escala: procesamiento simultáneo de parches de píxeles y tokens discretos.
- Tareas de representación para EO: segmentación de cobertura del suelo, identificación de masas de agua y evaluación de vegetación.
- Tareas "Thinking-in-Modalities": razonamiento multimodal dentro del espacio de modalidades EO (según la model card y el paper).
- Soporte de texto en inglés como modalidad de entrada.
- No se documenta soporte de tool calling, function calling ni agentes multi-paso en la información disponible.

## Casos de uso

- Segmentación de cobertura del suelo (LULC): el modelo puede generar tokens de LULC a partir de imágenes Sentinel-2 y coordenadas, lo que permite cartografiar usos del suelo a escala regional sin etiquetas manuales adicionales.
- Monitorización de vegetación: generación de tokens NDVI a partir de datos ópticos, útil para evaluar el estado de cultivos y ecosistemas y detectar estrés hídrico o cambios fenológicos.
- Relleno de modalidades faltantes: cuando no hay datos radar disponibles, el modelo puede predecir tokens de Sentinel-1 GRD condicionados a Sentinel-2, lo que resulta útil en zonas con cobertura radar intermitente o en fusiones de sensores.
- Identificación de masas de agua: la capacidad de representación multimodal permite detectar cuerpos de agua combinando información óptica y radar, lo que mejora la robustez frente a nubosidad.
- Aprendizaje de representaciones para downstream: los embeddings multimodales generados pueden alimentar clasificadores o modelos posteriores para tareas de EO, reduciendo la necesidad de entrenamiento desde cero.
- Validación de pipelines de EO: el repositorio OneScience permite verificar flujos de entrenamiento, inferencia y evaluación con datos sintéticos alineados espaciotemporalmente antes de escalar a datos reales.
- Investigación en generación multimodal: el enfoque any-to-any sirve como base para experimentos de traducción entre modalidades (por ejemplo, de óptico a radar) en entornos de investigación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona métricas del paper (PANGAEA, calidad de generación y Thinking-in-Modalities), pero no se incluyen cifras concretas en el material proporcionado.

## Requisitos de hardware

- Se recomienda GPU o DCU (acelerador de cómputo) para el entrenamiento y la inferencia; la CPU solo sirve para verificar conectividad con la configuración de muestra pequeña por defecto.
- El entrenamiento a escala oficial y la decodificación por difusión requieren recursos de cómputo acelerado a gran escala.
- Para DCU se requiere DTK 25.04.2 o superior (o la versión recomendada por OneScience para el clúster actual).
- Entrenamiento multi-GPU mediante `torchrun` con, por ejemplo, `--nproc_per_node=8`.
- VRAM estimada para inferencia: no disponible.
- GPU recomendadas: no disponible (no se especifican modelos concretos como A100, H100 o RTX 4090).
- Opciones de despliegue: scripts propios del repositorio (`scripts/train.py`, `scripts/inference.py`, `scripts/result.py`); no se documenta integración con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones comparables en la información proporcionada para establecer una comparativa rigurosa con otros modelos fundacionales de observación de la Tierra (como Prithvi, Clay o SatMAE). Los datos de parámetros, contexto y benchmarks de TerraMind no están publicados en el material disponible, por lo que la comparación cuantitativa no es posible.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| TerraMind | no disponible | no disponible | Apache 2.0 | Pesos publicados por IBM/ESA (no en este repo) |
| Alternativas EO | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El repositorio de Hugging Face no incluye pesos oficiales ni sintéticos en `weight/`; solo proporciona el flujo de ingeniería con datos sintéticos.
- Los resultados sobre datos sintéticos únicamente validan el pipeline de ingeniería y no representan las métricas del paper (PANGAEA, calidad de generación o Thinking-in-Modalities).
- El modelo está orientado principalmente al idioma inglés como modalidad textual.
- No se documentan sesgos específicos, pero al entrenarse con datos globales de observación de la Tierra puede heredar sesgos de cobertura geográfica y temporal del dataset TerraMesh.
- Riesgo de alucinación en la generación de tokens de modalidades objetivo: las predicciones generadas deben validarse contra datos reales antes de usarse en producción.
- No se especifican limitaciones de contexto ni restricciones adicionales de licencia más allá de Apache 2.0; se recomienda revisar los términos de los datasets subyacentes (Sentinel, DEM) para uso comercial.
- La decodificación por difusión y el entrenamiento a escala oficial requieren infraestructura de cómputo acelerado significativa, lo que limita su uso en entornos de recursos modestos.

## Enlaces

- Hugging Face: https://huggingface.co/OneScience-Group/TerraMind
- Paper: https://arxiv.org/abs/2504.11171
- Dataset TerraMesh: https://huggingface.co/datasets/ibm-esa-geospatial/TerraMesh
- OneScience GitHub: https://github.com/onescience-ai/OneScience
- OneScience Gitee: https://gitee.com/onescience-ai/onescience
- OneSkills GitHub: https://github.com/onescience-ai/oneskills
- OneSkills Gitee: https://gitee.com/onescience-ai/oneskills
- Entorno OneCode: https://web-2069360198568017922-iaaj.ksai.scnet.cn:58043/home
