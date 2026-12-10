# OneScience-Group/SkySense

## Resumen

SkySense es un modelo fundacional de teledetección multimodal orientado a la interpretación general de observaciones de la Tierra. Lo desarrolla un equipo de investigación de la Universidad de Wuhan, la Universidad de Ciencia y Tecnología de Huazhong y otras instituciones, y su paper asociado es arXiv:2312.10115. El modelo resuelve el problema de unificar en un único espacio de representación datos heterogéneos: imágenes RGB de alta resolución, radar Sentinel-1 y multiespectral Sentinel-2, junto con información temporal y geográfica.

La arquitectura combina codificación espacial independiente por modalidad, agregación temporal intra-modalidad, fusión cruzada entre modalidades y modelado de prototipos geográficos. Está pensado para aprendizaje de representaciones y para tareas posteriores de segmentación semántica de cobertura del suelo, detección de objetos geográficos y detección de cambios en la superficie terrestre.

Es relevante ahora porque los modelos fundacionales de observación de la Tierra permiten reutilizar un mismo backbone en múltiples tareas downstream con ajuste fino ligero, reduciendo el coste de entrenar modelos específicos por sensor y por región. El repositorio de Hugging Face distribuye el código de entrenamiento, inferencia y evaluación, aunque los pesos entrenados aún no están publicados en el momento de la consulta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con codificación espacial independiente por modalidad, agregación temporal y fusión cruzada |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no aplica (modelo de visión, no de texto); secuencias de 20 pasos Sentinel-2 y 10 pasos Sentinel-1 |
| Tipos de cuantización | no disponible |
| Idiomas soportados | en (inglés, en documentación y metadatos) |
| Licencia | other (licencia personalizada, consultar términos del repositorio) |
| Formato de pesos | checkpoint PyTorch (`.pt`); pesos aún no publicados en `weight/` |

## Arquitectura y entrenamiento

SkySense es un modelo fundacional multimodal basado en transformers. Procesa cada modalidad por separado mediante un codificador espacial independiente: RGB de alta resolución a 224×224 con 3 canales, Sentinel-2 con 20 pasos temporales de 10 bandas a 64×64, y Sentinel-1 con 10 pasos temporales de 2 bandas a 64×64. Cada modalidad incorpora codificación de fechas (`dates_hr`, `dates_s2`, `dates_s1`) y agregación temporal intra-modalidad, tras lo cual una etapa de fusión cruzada combina las representaciones. El modelo añade además modelado de prototipos geográficos mediante un identificador de región (`region`), lo que permite adaptar las representaciones al contexto geográfico.

El entrenamiento se realizó con datos de teledetección multimodal de gran escala y series temporales, según indica la model card. La optimización conjunta combina un objetivo de segmentación semántica con un objetivo de alineamiento de representaciones entre modalidades. No se especifican en la información disponible el número exacto de tokens, la composición detallada del dataset ni si se emplearon técnicas de RLHF o DPO, algo esperable en un modelo de visión y no de lenguaje. El repositorio incluye datos sintéticos que preservan las especificaciones del paper para validar el flujo de entrenamiento e inferencia.

## Capacidades

- Fusión multimodal de observaciones de alta resolución, Sentinel-1 (radar) y Sentinel-2 (multiespectral).
- Modelado multi-temporal de secuencias satelitales mediante codificación de fechas y agregación temporal.
- Segmentación semántica de alta resolución para mapas de cobertura del suelo.
- Detección de objetos geográficos tras ajuste fino (aeronaves, barcos, vehículos).
- Detección de cambios en la superficie terrestre a partir de observaciones multi-temporales.
- Aprendizaje de representaciones transferibles para tareas downstream de observación de la Tierra.
- Evaluación integrada con métricas de precisión por píxel, IoU por clase y mIoU.
- Soporte de entrenamiento multi-GPU mediante `torchrun`.
- Soporte de hardware GPU y DCU (aceleradores nacionales, con DTK 25.04.2 o superior).
- No se documentan capacidades de generación de texto, tool calling, agentes ni modo thinking.

## Casos de uso

- Segmentación de cobertura del suelo a escala regional: el modelo genera mapas de clases a resolución 224×224 combinando RGB, Sentinel-1 y Sentinel-2, lo que permite clasificar usos del suelo con información óptica y radar complementaria en zonas con nubosidad frecuente.
- Monitorización agrícola multi-temporal: gracias a los 20 pasos temporales de Sentinel-2 y los 10 de Sentinel-1, se puede seguir la evolución de cultivos a lo largo de una campaña y detectar anomalías de crecimiento.
- Detección de cambios en entornos urbanos: ajustando el backbone con datos etiquetados de dos fechas, se identifican nuevas construcciones y modificaciones de cobertura del suelo para planificación municipal.
- Detección de objetos en imágenes satelitales: el ajuste fino de las representaciones multimodales permite localizar aeronaves en aeropuertos, barcos en puertos o vehículos en infraestructuras logísticas.
- Respuesta ante emergencias y desastres: la fusión de radar y óptico permite evaluar daños en superficies inundadas o incendiadas incluso con cobertura nubosa parcial, donde la imagen óptica sola sería insuficiente.
- Validación de pipelines de IA4S: los datos sintéticos incluidos permiten verificar los flujos de entrenamiento, inferencia y evaluación en un entorno de ingeniería antes de escalar a datos reales, útil en equipos que despliegan infraestructura de cómputo científico.
- Investigación en representaciones geoespaciales: el modelado de prototipos geográficos y el alineamiento entre modalidades sirven como base para experimentos de transferencia a nuevas regiones y sensores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio indica explícitamente que los resultados sobre datos sintéticos solo validan el flujo de ingeniería y no representan el rendimiento del paper.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (depende del tamaño del backbone, no especificado).
- GPU recomendadas: se indica una GPU o DCU; no se detallan modelos concretos como A100, H100 o RTX 4090.
- Compatibilidad con GPU de consumo: no confirmada; el tamaño del modelo no está publicado.
- Aceleradores DCU: requieren DTK 25.04.2 o superior, o la versión recomendada por OneScience para el clúster en uso.
- CPU: válida solo para validación de conectividad con configuración pequeña; entrenamiento e inferencia completos resultan lentos.
- Despliegue: scripts propios (`scripts/train.py`, `scripts/inference.py`, `scripts/result.py`) sobre PyTorch; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI, al no ser un modelo de lenguaje.
- Entrenamiento distribuido: `torchrun --nproc_per_node=8 scripts/train.py` para 8 procesos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Modalidades | Contexto temporal | Tarea principal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SkySense | RGB HR, Sentinel-1, Sentinel-2 | 20 pasos S2, 10 pasos S1 | Segmentación semántica y representaciones | other | Código en HF; pesos pendientes |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de datos verificables sobre modelos comparables (parámetros, contexto o rendimiento) para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Los pesos entrenados no están publicados todavía; el repositorio solo permite validar el flujo con datos sintéticos.
- Los resultados sobre datos sintéticos no reflejan el rendimiento del paper ni deben usarse como referencia de calidad.
- El protocolo de datos exige convertir los datasets reales a formato NPZ con una estructura concreta; no se distribuye el formato original de descarga.
- La licencia es "other": es imprescindible revisar los términos antes de cualquier uso comercial.
- El modelo está orientado a observación de la Tierra y no ofrece capacidades de lenguaje, agentes ni tool calling.
- La información disponible está en inglés y no se documentan evaluaciones multilingües.
- No se detallan sesgos del dataset ni cobertura geográfica; el modelado por prototipos geográficos puede introducir sesgos hacia las regiones sobrerrepresentadas en el entrenamiento.
- Riesgo de alucinación no aplica en el sentido de generación de texto, pero sí existe riesgo de predicciones erróneas en clases poco representadas o en sensores con distribuciones distintas a las del entrenamiento.
- El tamaño del modelo y los requisitos de memoria no están publicados, lo que dificulta planificar el despliegue.
- La dependencia de aceleradores DCU requiere una versión concreta de DTK, lo que puede limitar la portabilidad.

## Enlaces

- Hugging Face: https://huggingface.co/OneScience-Group/SkySense
- Paper: https://arxiv.org/abs/2312.10115
- Entorno OneCode: https://web-2069360198568017922-iaaj.ksai.scnet.cn:58043/home
- Repositorio principal OneScience en Gitee: https://gitee.com/onescien (URL truncada en la información disponible)
- Repositorio de skills OneScience: no disponible (URL truncada en la información disponible)
