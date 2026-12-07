# Smith42/astroPT_v3.0-pre-alpha-2-160m

## Resumen

AstroPTv3 160M (pre-alpha-2, step 19k) es un modelo de investigación multimodal para astronomía desarrollado por Smith42 en el marco del proyecto abierto UniverseTBD. Se trata de un transformer decoder-only de 157,5M de parámetros en su backbone (395,4M contando los flujos normalizadores por modalidad, encoders y decoders) que se entrena de forma autorregresiva sobre secuencias intercaladas de imágenes, espectros y valores escalares de catálogo del mismo objeto astronómico. El modelo aborda el problema de construir un "large observation model" capaz de razonar conjuntamente sobre datos heterogéneos del cielo, algo que los pipelines tradicionales tratan de forma separada por modalidad.

La relevancia de esta publicación es doble: por un lado, explora una arquitectura poco habitual en el dominio científico, con flujos normalizadores por modalidad y cabezas de mezcla gaussiana para modelar tokens continuos; por otro, publica checkpoints intermedios cada 1.000 pasos de una misma ejecución, lo que permite estudiar la dinámica de entrenamiento. El checkpoint es explícitamente un snapshot de investigación (pre-alpha), entrenado solo 19.000 pasos (12,9 horas en 4×H200) y sin evaluación downstream.

No debe confundirse con un modelo de lenguaje: no procesa texto ni tiene licencia ni idiomas asociados a NLP. Su ámbito es exclusivamente astronómico y su estado es experimental, con pesos en bfloat16 safetensors y un repositorio de 15 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only autorregresivo con flujos normalizadores por modalidad y cabezas de mezcla gaussiana |
| Parametros totales | 395.444.992 (backbone: 157,5M; flujos por modalidad: 221,3M; resto: encoders, decoders y embeddings posicionales) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens por secuencia de entrenamiento (global batch 128 × 4096) |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16) |
| Idiomas soportados | no disponible (modelo no lingüístico; dominio astronómico) |
| Licencia | cc-by-sa-4.0 |
| Formato de pesos | safetensors (bfloat16) |

## Arquitectura y entrenamiento

El backbone es un transformer decoder-only de 25 capas, tamaño oculto 768, 12 cabezas de consulta y 4 cabezas KV (atención con grouped-query attention), con tamaño intermedio 2048. Sobre esta columna se añaden flujos normalizadores específicos por modalidad (221,3M de parámetros) que transforman tokens continuos de imágenes y espectros en una distribución tratable, junto con cabezas de mezcla gaussiana para modelar la verosimilitud de esos tokens continuos. El modelo se entrena de forma autorregresiva sobre secuencias intercaladas de 57 modalidades: imágenes Legacy Survey Norte/Sur y HSC, espectros DESI EDR y SDSS DR17, recortes RGB de galaxias y escalares de 7 catálogos (con `min_catalogs=3`).

El entrenamiento cubrió 19.000 pasos con AdamW (β₁=0,9, β₂=0,95, weight decay 0,1), learning rate 3e-4 con warmup de 2.000 pasos y decaimiento coseno hasta 3e-5, semilla 42 y precisión bfloat16. Se procesaron 2,08B de tokens frescos sin padding (8,26B con eco 4×; 9,96B brutos con padding), equivalentes a unos 3,63M de extracciones de objetos, lo que supone aproximadamente 0,12 épocas del cielo elegible. Los schedules de learning rate y de ruido pre-flujo son cosenos sobre los 19.000 pasos completos, de modo que los checkpoints intermedios son instantáneas a mitad de schedule, no ejecuciones más cortas ya convergidas. No se documenta RLHF, DPO ni ajuste por preferencias.

## Capacidades

- Generación autorregresiva de imágenes astronómicas por modalidad: recortes de banda única Legacy Survey (g, r, i, z), recortes RGB de galaxias y espectros DESI y SDSS.
- Modelado conjunto de datos multimodales del mismo objeto: imágenes, espectros y escalares de catálogo en una única secuencia intercalada.
- Aprendizaje de distribuciones continuas mediante flujos normalizadores y cabezas de mezcla gaussiana, en lugar de tokenización discreta.
- Muestreo condicionado por contexto de objeto (las modalidades previas en la secuencia condicionan las siguientes).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso en el sentido de los LLM.
- No tiene capacidades multilingües ni de texto: no procesa lenguaje natural.
- No dispone de modo thinking ni de etiquetas think.
- Los checkpoints intermedios (step1000 a step19000) permiten analizar la evolución de las muestras durante el entrenamiento.

## Casos de uso

- Estudio de dinámica de entrenamiento: los checkpoints por paso publicados como ramas permiten analizar cómo emergen estructuras (núcleos galácticos centrados, halos, ruido de cielo realista) entre los pasos 1k y 19k, útil para investigación sobre currículos y schedules en modelos científicos.
- Generación aumentada de datos astronómicos sintéticos: muestrear recortes de banda única Legacy Survey para aumentar datasets de entrenamiento de clasificadores de galaxias, con la advertencia de que la fidelidad científica no está validada.
- Investigación en modelado generativo multimodal científico: servir como banco de pruebas para arquitecturas con flujos normalizadores por modalidad aplicadas a datos heterogéneos, comparando con enfoques de tokenización discreta.
- Prototipado de modelos de observación unificados: explorar cómo un único backbone condiciona espectros a partir de imágenes del mismo objeto (o viceversa), sentando base para pipelines que hoy tratan cada modalidad por separado.
- Reproducibilidad y auditoría: al publicarse código (commit `9a72153`), logs de W&B y pesos, permite reproducir el entrenamiento y auditar las curvas de pérdida de validación por familia (imagen, espectro, escalar).
- Docencia y divulgación técnica: ilustrar el funcionamiento de transformers autorregresivos sobre datos continuos y multimodales en astronomía, con muestras visuales disponibles en el run de W&B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta pérdidas de validación durante el entrenamiento en el paso 19k: `val/image_family_loss = -0,081`, `val/spectrum_family_loss = -0,878` y `val/scalar_family_loss = -2,61`. No hay evaluación downstream (clasificación, regresión de redshift, detección de anomalías, etc.).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 395,4M de parámetros en bfloat16, los pesos ocupan aproximadamente 0,8 GB, pero el repositorio completo es de 15 GB (incluye checkpoints intermedios y posiblemente estados auxiliares).
- GPU recomendadas: el entrenamiento se realizó en 4×H200; para inferencia, una GPU con al menos 16-24 GB de VRAM es un punto de partida razonable, aunque no hay cifras publicadas.
- Cabe en GPU de consumo: previsiblemente sí para los pesos en bfloat16 (una RTX 4090 de 24 GB o similar), aunque el pipeline de flujos y el código de muestreo no están optimizados ni documentados para este escenario.
- Opciones de despliegue: no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI; el muestreo se realiza con `astro/scripts/generate.py --checkpoint <dir>` del repositorio de código, tras descargar una copia local con `huggingface_hub.snapshot_download`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Dominio | Licencia | Estado |
|---|---|---|---|---|---|
| AstroPTv3 160M (este) | 395,4M totales (157,5M backbone) | 4096 tokens | Astronomía multimodal (imágenes, espectros, escalares) | cc-by-sa-4.0 | Pre-alpha, sin evaluación downstream |
| AstroPT 70M (pre-alpha-1) | ~70M (backbone) | no disponible | Astronomía multimodal | no disponible en la información | Pre-alpha previa del mismo proyecto |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre otros modelos comparables de "large observation models" astronómicos con los que establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Estado pre-alpha: los pesos, el formato de configuración y el código de carga pueden cambiar sin aviso; no es un modelo para producción.
- Entrenamiento muy temprano: solo 19.000 pasos y ~0,12 épocas del cielo elegible (2,08B tokens frescos, ~3,63M extracciones de objetos).
- Los recortes RGB (`galaxies`) siguen mostrando fronteras de parche visibles, con muchos menos tokens que los recortes de banda única Legacy.
- Los espectros (DESI y SDSS) presentan ocasionalmente picos atípicos en un único bin a la temperatura de muestreo por defecto (1,0).
- No hay evaluación downstream: la fidelidad científica de las muestras no está validada; no debe usarse para inferencia científica sin validación adicional.
- Sesgos conocidos: no documentados explícitamente, pero al entrenarse sobre un subconjunto del cielo (Legacy Survey Norte/Sur, HSC, DESI EDR, SDSS DR17) heredará los sesgos de selección de esos sondeos.
- Riesgo de alucinación: en el sentido generativo, el modelo puede producir estructuras plausibles pero no reales; no debe interpretarse como observación.
- Licencia cc-by-sa-4.0: permite uso comercial con atribución y compartir-al-igual; las obras derivadas deben distribuirse bajo la misma licencia.
- No procesa texto ni lenguaje natural; no es adecuado para tareas de NLP, tool calling ni agentes.

## Enlaces

- Hugging Face: https://huggingface.co/Smith42/astroPT_v3.0-pre-alpha-2-160m
- Código (commit fijado): https://github.com/UniverseTBD/astroPTv3/tree/9a72153b97a09d174faf17aca7f269b220c18273
- Logs y muestras (W&B): https://wandb.ai/smith42/astropt3/runs/g8w1pab7
- Proyecto UniverseTBD: https://universetbd.org
- Discord de UniverseTBD: https://discord.gg/MNEVegvfJq
