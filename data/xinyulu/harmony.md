# xinyulu/harmony

## Resumen

HARMONY es un framework de aprendizaje profundo desarrollado por Xinyu Lu y colaboradores (publicado en arXiv:2611.16342) para predecir espectros vibracionales experimentales —infrarrojo (IR) y Raman— a partir de estructuras moleculares. El paquete de pesos publicado en Hugging Face reúne siete checkpoints entrenados en dos etapas: seis modelos EquiformerV3 que optimizan geometrías y calculan espectros armónicos sobre el conjunto QMe14S, y HarmoNet, una red de grafos con cross-attention que transforma esos espectros armónicos en espectros experimentales.

El modelo resuelve un problema caro computacionalmente: los métodos de química cuántica (DFT) para calcular espectros vibracionales requieren horas de cálculo por molécula y, aun así, producen espectros armónicos que no coinciden con las medidas experimentales. HARMONY aprende directamente la corrección entre espacio armónico y espacio experimental condicionada por las condiciones de medida.

Los pesos ocupan aproximadamente 1,0 GB en el repositorio (257.120.637 parámetros en total) y se distribuyen bajo licencia MIT, lo que facilita su uso comercial y su integración en pipelines de química computacional.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EquiformerV3 (grafos equivariantes, nivel 6, canales 128, grado 6) para la etapa 1; HarmoNet (red de grafos con cross-attention sobre todos los nodos pesados, variante `harmonet_graph_crossattn_all_heavy_nodes_seam`) para la etapa 2 |
| Parametros totales | 257.120.637 (siete checkpoints) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de grafos moleculares, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (entrada basada en SMILES y metadata de medida, no texto libre) |
| Licencia | MIT |
| Formato de pesos | safetensors (cargable con PyTorch) |

## Arquitectura y entrenamiento

HARMONY se organiza en dos etapas encadenadas. La primera consta de seis modelos EquiformerV3 (configuración `equiformer_v3_l6_c128_d6`) entrenados sobre QMe14S para predecir energía, fuerzas atómicas, bloques diagonales y fuera de diagonal de la hessiana, derivadas del dipolo y derivadas de la polarizabilidad. Cada checkpoint se especializa en una magnitud y tiene su propio número de épocas (energy: 151, forces: 185, Hi: 199, Hij: 198, dedipole: 197, depolar: 91). A partir de estas predicciones se construye la geometría optimizada y el espectro armónico de IR y Raman.

La segunda etapa es HarmoNet, entrenada durante 99 épocas sobre el conjunto HarmoSpec v3. Toma como entrada el espectro armónico, el grafo molecular y las condiciones de medida (metadata del experimento), y mediante cross-attention sobre todos los nodos pesados predice el espectro experimental. No se ha publicado información sobre el tamaño exacto de los datasets ni sobre el uso de RLHF o DPO, ya que no se trata de un modelo de lenguaje.

La salida de espectros se muestrea en 1.024 puntos entre 400 y 4.000 cm⁻¹, lo que estandariza la resolución de los espectros IR y Raman generados.

## Capacidades

- Predicción de espectros IR experimentales a partir de SMILES y condiciones de medida.
- Predicción de espectros Raman experimentales con el mismo pipeline.
- Optimización de geometría molecular mediante la combinación de los seis checkpoints EquiformerV3.
- Cálculo de propiedades moleculares derivadas: energía, fuerzas atómicas, hessiana (bloques diagonales y fuera de diagonal), derivadas del dipolo y derivadas de la polarizabilidad.
- Uso condicionado por metadata de medición (p. ej. estado de agregación: líquido puro, disolución), relevante para ajustar el espectro experimental.
- Evaluación directa sobre el test set HarmoSpec (1.921 moléculas) usando únicamente `harmonet.safetensors` (9,1 MB) y espectros armónicos precalculados.
- Sin capacidades de tool calling, agentes, visión ni procesamiento de lenguaje natural; el modelo no es un LLM.
- Ejecución en CPU o GPU (`--device cpu` aparece en los ejemplos de la model card).

## Casos de uso

- Identificación de sustancias en laboratorio analítico: dado un SMILES candidato y las condiciones de medida, HARMONY genera el espectro IR/Raman experimental esperado para compararlo con la muestra medida en un espectrofotómetro, acelerando la asignación de picos sin recurrir a DFT.
- Cribado virtual de moléculas en descubrimiento de fármacos: se pueden predecir espectros IR/Raman de miles de candidatos antes de sintetizarlos y priorizar aquellos con firmas espectroscópicas fáciles de detectar, gracias a la etapa de grafos que no requiere optimización DFT por molécula.
- Control de calidad en química fina: predicción de espectros de referencia para comparar con espectros reales de lotes producidos, detectando impurezas o desviaciones estructurales.
- Docencia e interpretación espectroscópica: generación rápida de espectros IR/Raman para moléculas propuestas por estudiantes, con la ventaja de partir solo de SMILES.
- Corrección de espectros armónicos DFT: cuando un grupo ya dispone del espectro armónico calculado con DFT, HARMONY (etapa 2) lo transforma en un espectro experimental realista sin recalcular.
- Análisis de líquidos puros y disoluciones: el modelo condiciona la predicción por metadata de medida, por lo que resulta adecuado para predecir espectros de líquidos puros como el etanol (ejemplo incluido en la model card).
- Integración en pipelines de química computacional: los pesos son safetensors con licencia MIT, fáciles de cargar en scripts de Python y de automatizar dentro de frameworks existentes.

## Benchmarks y rendimiento

Evaluación oficial sobre HarmoSpec (1.921 moléculas) con espectros armónicos precalculados:

| Modalidad | Número de espectros | Similitud coseno media |
|---|---:|---:|
| IR | 3.343 | 0,912481 |
| Raman | 252 | 0,909501 |

No se han publicado resultados de benchmarks adicionales (MAE, RMSE, MMLU, HumanEval) en la información disponible, ni comparaciones con modelos de referencia externos. La model card no aporta tiempos de inferencia ni comparativas con DFT u otros predictores de espectros.

## Requisitos de hardware

- Tamaño total de pesos: 1,03 GB (los siete checkpoints); para solo evaluar HarmoSpec basta con `harmonet.safetensors` (9,1 MB).
- VRAM estimada: no disponible. Por tamaño de parámetros (257 M en total), la inferencia completa cabría en GPUs de gama consumer modernas (8–12 GB) y la etapa 2 (harmonet) es prácticamente ejecutable en cualquier GPU o CPU.
- GPU recomendadas: no especificadas en la model card. Dado el tamaño reducido, GPU consumer como RTX 3060/4060/4090 deberían ser suficientes; GPU de datacenter (A100, H100) sobran para el modelo.
- Ejecución en CPU documentada en los ejemplos (`--device cpu`).
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplica; es un modelo de grafos, no de lenguaje). El despliegue se hace vía scripts de Python del repositorio GitHub.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Enfoque | Entrada | Salida | Parámetros | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| HARMONY | EquiformerV3 + HarmoNet (grafos) | SMILES + metadata de medida | Espectros IR y Raman experimentales | 257,1 M (7 ckpt) | MIT | HF + GitHub |
| DFT convencional | Cálculo ab initio | Estructura 3D | Espectro armónico (no experimental) | no aplica | según software | software comercial/libre |
| Modelos ML de espectros tipo Graph Neural Networks | GNN sobre grafos moleculares | Grafos moleculares | Espectros predichos | no disponible | variable | en la literatura |

No se dispone en la información proporcionada de comparativas directas con otros modelos abiertos con el mismo objetivo (predicción de espectros IR/Raman experimentales), por lo que los números de referencia de la tabla respecto a alternativas concretas no están disponibles. El modelo más directamente asimilable es la propia comparación con DFT, que HARMONY sustituye permitiendo predicciones en segundos en lugar de horas.

## Limitaciones y advertencias

- Sesgo de entrenamiento: HARMONY se entrenó sobre QMe14S y HarmoSpec, que están orientados a moléculas pequeñas; su validez en moléculas grandes, polímeros o sistemas complejos no está documentada.
- Sesgo según condiciones de medida: el modelo depende de metadata experimental; si faltan o son erróneas, la predicción de espectros experimentales puede degradarse.
- Riesgo de alucinación química: como todo modelo de ML, puede predecir espectros plausibles pero incorrectos para moléculas fuera de distribución; se recomienda validar la optimización de geometría (ver `report.json`) antes de usar los espectros en decisiones críticas.
- Limitación de idioma: la model card declara inglés como único idioma, y el modelo no procesa texto libre, por lo que las etiquetas de metadata deben seguir el formato documentado.
- Licencia MIT en los pesos, pero los datasets de origen conservan sus propios términos (ver DATA_NOTICE.md en el repositorio GitHub); revisar antes de usar en producción.
- Modelo con 0 descargas y recién publicado (28 de diciembre de 2026): el ecosistema, la documentación y el soporte de la comunidad son todavía incipientes.
- No disponible: número de parámetros por checkpoint, datos detallados de entrenamiento (tokens, composición), benchmarks numéricos frente a alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/xinyulu/harmony
- Repositorio GitHub: https://github.com/X1nyuLu/harmony
- Guía de instalación: https://github.com/X1nyuLu/harmony/blob/main/documentation/INSTALLATION.md
- Manifest con checksums SHA-256: https://github.com/X1nyuLu/harmony/blob/main/models/release/manifest.json
- Aviso sobre datasets de origen: https://github.com/X1nyuLu/harmony/blob/main/DATA_NOTICE.md
- Preprint arXiv: https://arxiv.org/abs/2611.16342
- Licencia MIT: https://huggingface.co/xinyulu/harmony/blob/main/LICENSE
