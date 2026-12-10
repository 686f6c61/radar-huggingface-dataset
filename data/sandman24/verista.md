# Sandman24/Verista

## Resumen

Verista es un adaptador LoRA de rango 16 (75 MB) construido sobre el modelo fundacional de patología computacional kaiko-ai/midnight (Midnight-12k), desarrollado por Sandman24. Su propósito es corregir un problema concreto y bien documentado en patología digital: cuando una misma muestra de vidrio (whole-slide image) se vuelve a escanear con un escáner distinto, las características extraídas por el modelo fundacional cambian lo suficiente como para que un modelo de supervivencia aguas abajo (ABMIL) asigne a un paciente a un grupo de riesgo diferente. Verista adapta las representaciones para que permanezcan estables frente a la variación de escáner y de tinción.

El adaptador se entrena sin etiquetas mediante autodestilación: cada tile se presenta bajo variaciones simuladas de escáner y tinción, y el estudiante (Midnight-12k con LoRA) aprende a reproducir las características del modelo congelado sobre la vista canónica normalizada con Macenko del mismo tile. No se usan escaneos pareados, etiquetas de escáner ni resultados clínicos. El resultado reportado en el paper es un aumento del kappa de Cohen entre grupos de riesgo de 0,30 a 0,80 en la cohorte interna y de 0,41 a 0,83 en la externa, manteniendo el C-index prácticamente igual.

Es relevante ahora porque ataca un fallo silencioso de los modelos fundacionales de patología en producción: la inestabilidad frente al escáner. Su formato de adaptador ligero (75 MB sobre pesos congelados) y su licencia MIT lo hacen fácil de integrar en pipelines existentes de extracción de características, incluido TRIDENT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT (modelo base Midnight-12k) con adaptador LoRA sobre capas de atención y MLP de todos los bloques |
| Parametros totales | No disponible (adaptador LoRA de 75 MB; pesos base congelados) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de visión por tiles de 224 px; no es un modelo de contexto textual) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo de imagen, sin capacidades lingüísticas) |
| Licencia | MIT |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Dimension del embedding | 1536 (token CLS) |
| Entrada | Tiles de 224 px a 0,5 µm/px, normalización mean=std=0,5 |
| Rango LoRA / alpha | 16 / 32 |
| Modelo base | kaiko-ai/midnight |

## Arquitectura y entrenamiento

El modelo base Midnight-12k es un transformer de visión (ViT) para extracción de características de imágenes de patología H&E. Verista no modifica la arquitectura: añade un adaptador LoRA de rango 16 y alpha 32 sobre las capas de atención y MLP de cada bloque del transformer, manteniendo congelados los pesos de Midnight-12k. La salida es del mismo tipo que la del modelo base: el token CLS de 1536 dimensiones por tile.

El entrenamiento es autodestilación sin etiquetas sobre 710 slides públicos de TCGA (BLCA, SKCM, THCA, CESC, SARC, UCEC; sin tejido de cabeza y cuello). Cada tile se ve bajo variación simulada de escáner y tinción, y el estudiante debe reproducir las características del modelo congelado sobre la vista canónica normalizada con Macenko del mismo tile. Se realizaron 4000 pasos con semilla 1337. No se emplean escaneos pareados, etiquetas de escáner ni resultados de supervivencia durante el entrenamiento.

## Capacidades

- Extracción de características de imágenes de patología (tiles H&E), con salida de embedding CLS de 1536 dimensiones.
- Robustez frente a variación de escáner y de tinción en las representaciones extraídas.
- Estabilidad de grupos de riesgo en modelos de supervivencia aguas abajo (ABMIL) ante reescaneo de la misma muestra.
- Compatibilidad con el pipeline TRIDENT mediante exportación de pesos fusionados.
- Integración como adaptador PEFT sobre el modelo base congelado (merge_and_unload).
- No soporta generación de texto, tool calling, agentes ni capacidades multilingües.

## Casos de uso

- Extracción de características robustas en pipelines de patología computacional: usar Verista como patch encoder en lugar de Midnight-12k para reducir la deriva de embeddings entre escáneres en un estudio multi-centro.
- Modelos de supervivencia en investigación oncológica: entrenar un ABMIL sobre características de Verista para que los grupos de riesgo de un paciente se mantengan estables si la muestra se reescanea con otro dispositivo.
- Armonización retrospectiva de cohortes: procesar slides escaneados en distintos centros (Ventana, Philips, Hamamatsu) y obtener representaciones comparables sin necesidad de escaneos pareados.
- Integración en TRIDENT: exportar los pesos fusionados con el script del repositorio SGDR y sustituir el patch encoder en pipelines existentes de análisis de whole-slide images.
- Validación de robustez de modelos fundacionales: usar Verista como referencia para medir cuánto contribuye la variación de escáner a la inestabilidad de un modelo aguas abajo.
- Investigación en normalización de tinción: comparar representaciones con y sin el adaptador para estudiar el efecto de la normalización Macenko en la estabilidad de características.

## Benchmarks y rendimiento

Resultados del paper (kappa de Cohen entre grupos de riesgo del mismo paciente en dos escaneos; mayor es mejor):

| Cohorte | Midnight-12k | Verista |
|---|---|---|
| Interna (n = 303, 3 escáneres), κ | 0,30 | 0,80 |
| Externa (n = 243, 2 escáneres), ensemble de cinco modelos κ | 0,41 | 0,83 |

El C-index cambió poco en ambas cohortes, según el paper. No se han publicado otros resultados de benchmarks (MMLU, HumanEval, etc.) en la información disponible, ya que no es un modelo de lenguaje.

## Requisitos de hardware

- El adaptador LoRA ocupa 75 MB; los pesos base de Midnight-12k deben cargarse aparte y no se especifica su tamaño en la información disponible.
- VRAM estimada para inferencia: no disponible (depende del tamaño del ViT base y del batch de tiles).
- GPU recomendadas: no disponible en la información proporcionada; al ser un ViT de extracción de características, es habitual su despliegue en GPUs de datacenter (A100, H100) o consumer de gama alta (RTX 4090), pero no se confirma.
- Cabe en GPU consumer: no confirmado en la información disponible.
- Opciones de despliegue: PyTorch con transformers y peft (merge_and_unload); integración con TRIDENT mediante exportación de pesos fusionados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Robustez de escáner | Licencia | Disponibilidad |
|---|---|---|---|---|
| Verista (Sandman24) | LoRA sobre Midnight-12k | Sí (objetivo del adaptador) | MIT | Hugging Face |
| kaiko-ai/midnight (Midnight-12k) | ViT fundacional de patología | No específica | MIT | Hugging Face |
| Otros encoders de patología | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos comparativos adicionales con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- No es un dispositivo médico y no ha sido validado para uso clínico; su uso previsto es la investigación.
- Evaluado únicamente en cohortes de cáncer orofaríngeo escaneadas con Ventana, Philips y Hamamatsu; no se ha probado con otros escáneres, tinciones o tejidos.
- El entrenamiento excluyó tejido de cabeza y cuello, aunque la evaluación se realizó en cáncer orofaríngeo.
- No se usan etiquetas de escáner ni resultados clínicos en el entrenamiento, por lo que la robustez depende de la simulación de variación empleada.
- El C-index apenas cambió; la mejora se centra en la estabilidad de los grupos de riesgo, no en la discriminación del modelo de supervivencia.
- Riesgo de sesgo derivado de los datos TCGA utilizados (composición demográfica y de centros no detallada).
- Licencia MIT permite uso comercial, pero la validación clínica es inexistente.

## Enlaces

- Hugging Face: https://huggingface.co/Sandman24/Verista
- Modelo base: https://huggingface.co/kaiko-ai/midnight
- Código: https://github.com/sandman002/SGDR
- TRIDENT: https://github.com/mahmoodlab/TRIDENT
- Paper: *Same Glass, Different Risk: Scanner Shift Destabilises Foundation-Model Survival Risk Groups* (arXiv, 2026)
