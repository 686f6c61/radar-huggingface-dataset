# Tafa3/hms-vq-prosst

## Resumen

HMS-VQ-ProSST es un conjunto de checkpoints y cabezas de sonda supervisadas derivados de la tesis de máster homónima de Mostafa Hammouda (Universidad del Sarre), entrenada en NHR-NORD@Göttingen (GWDG) sobre NVIDIA A100. No es un modelo nuevo desde cero, sino una familia de variantes experimentales construidas sobre ProSST (`AI4Protein/ProSST-2048`), un transformer estilo DeBERTa que procesa secuencia de residuos y un token discreto de estructura por residuo mediante atención desacoplada secuencia-estructura.

La tesis investiga si el tokenizador de estructura de ProSST, basado en k-means fijo con K = 2048 códigos, puede mejorarse haciéndolo aprendible (B1), multiescala (B2) o ambas cosas (B3). El resultado principal es negativo: el canal de estructura está saturado y ninguna de esas variantes supera de forma significativa a ProSST. El resultado positivo (B4) no es un checkpoint, sino una receta de fusión tardía que combina las puntuaciones de ProSST con un canal ortogonal (evolución o secuencia), alcanzando un rho medio de 0,5520 en ProteinGym v1.3 frente al 0,5180 de ProSST en solitario.

El repositorio ocupa 5,7 GB e incluye los checkpoints B0', B1, B2 y B3 (entre 1,3 y 1,4 GB cada uno) más cabezas de sonda supervisadas de unos 12 MB. Está pensado para uso de investigación y para hacer reproducibles los resultados negativos de la tesis.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer estilo DeBERTa con atención desacoplada secuencia-estructura (base: ProSST) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoints PyTorch en precisión de entrenamiento) |
| Idiomas soportados | no aplica (modelo de proteínas, no de lenguaje natural) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`.pt`), más `run_config.json` por carpeta y `summary.json` en las sondas |

## Arquitectura y entrenamiento

La arquitectura base es ProSST (`AI4Protein/ProSST-2048`), un transformer estilo DeBERTa que recibe la secuencia de residuos y un token discreto de estructura por residuo. Los tokens de estructura provienen de un codificador GVP congelado sobre el vecindario 3D local de cada residuo (aproximadamente 40 residuos más cercanos), cuantizado a uno de K = 2048 códigos mediante el centroide k-means más cercano en un espacio GVP de 256 dimensiones.

Sobre esa base, la tesis define cuatro variantes: B0' continúa el preentrenamiento de ProSST en CATH con el tokenizador congelado (control); B1 sustituye el codebook fijo por un codebook aprendible de escala única mediante cuantización vectorial en el espacio GVP nativo de 256 dimensiones; B2 introduce un tokenizador multiescala con codebook publicado y escalas micro y macro mediante un residual con compuerta inicializada a cero; B3 combina multiescala y codebook aprendible. Todos los checkpoints B0'/B1/B2/B3 usan semilla 2026. El pipeline reproduce ProSST publicado con un error de hasta 3,2e-5 en el control no entrenado.

## Capacidades

- Predicción de efectos de variantes (variant-effect prediction) en proteínas, evaluada en ProteinGym v1.3 (217 ensayos DMS con marginales de tipo silvestre).
- Representación de estructura proteica local mediante tokens discretos de estructura por residuo.
- Puntuación zero-shot de mutaciones sin necesidad de ajuste supervisado.
- Extracción de características para sondas supervisadas congeladas (cabezas MLP en `supervised_msat_ablation/`).
- Fusión tardía a nivel de puntuación con canales ortogonales (GEMME, EVE, MSA-Transformer, ESM-2 3B) mediante z-scoring por ensayo y mezcla ponderada.
- No soporta tool calling, agentes, visión, audio ni generación de texto en lenguaje natural: es un modelo específico de proteínas.

## Casos de uso

- Predicción zero-shot de efectos de mutaciones en proteínas: cargar un checkpoint ProSST (o B2/B3) y puntuar variantes con marginales de tipo silvestre, reproduciendo el rho de 0,5180 en ProteinGym v1.3.
- Priorización de variantes clínicas: en el ensayo BRCA1 ClinVar del artículo, ProSST obtiene ROC-AUC de 0,890 y la fusión con GEMME alcanza 0,926, útil como filtro preliminar en pipelines de anotación genómica.
- Reproducción de resultados negativos: los checkpoints B0', B1, B2 y B3 permiten verificar el colapso del codebook aprendible (B1, rho ~0,25) y el olvido catastrófico de B0'.
- Fusión de canales para ranking de variantes: combinar las puntuaciones de ProSST con GEMME o EVE mediante el script de fusión del repositorio de código para mejorar el ranking en ensayos DMS.
- Evaluación de estabilidad térmica: con las cabezas de sonda congeladas, la fusión a nivel de puntuación mejora la regresión de Spearman de 0,6834 a 0,7092 en la tarea de termoestabilidad.
- Investigación en tokenización estructural: usar B1/B2/B3 como base para estudiar cuantización vectorial y tokenizadores multiescala en modelos de lenguaje de proteínas.
- Ablación del canal evolutivo: las sondas `sup_A` a `sup_E` permiten reproducir la ablación con MSA-Transformer del apéndice de la tesis.

## Benchmarks y rendimiento

| Modelo | assay-mean rho (ProteinGym v1.3) | vs ProSST 0,5180 |
|---|---:|---:|
| ProSST (B0, publicado) | 0,5180 | línea base |
| B0' (preentrenamiento continuado) | por debajo de la línea base en todo lr/paso | olvido catastrófico |
| B1 (codebook aprendible) | ~0,25 | muy por debajo (colapso codebook/codificador) |
| B2 / B3 (con compuerta, paso 20k) | 0,51853 | +0,0005 (significativo, despreciable) |
| ProSST + GEMME (fusión tardía B4) | 0,5520 | +0,0345 (IC 95 % [+0,0260, +0,0433], p = 4,9e-12) |

Resultados supervisados de la fusión tardía B4: en termoestabilidad (regresión, Spearman), mejor modelo único 0,6834 frente a fusionado 0,7092 (+0,0258); en BRCA1 ClinVar (ROC-AUC), ProSST 0,890, GEMME 0,807, fusionado 0,926 (+0,035, p = 0,001). La fusión supera al mejor modelo único en 5 de 6 tareas.

## Requisitos de hardware

- VRAM estimada para inferencia: cada checkpoint B0'/B1/B2/B3 ocupa entre 1,3 y 1,4 GB en disco en precisión de entrenamiento; la VRAM de inferencia no está documentada, pero cabe holgadamente en GPUs de consumo de 8-16 GB.
- GPU recomendadas: NVIDIA A100 para entrenamiento (así se entrenó en NHR-NORD@Göttingen); para inferencia basta una RTX 3090/4090 o similar.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con al menos 8 GB de VRAM.
- Opciones de despliegue: carga directa con PyTorch (`torch.load` más las clases del repositorio de código `hms-vq-prosst`); no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Rendimiento ProteinGym (rho) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HMS-VQ-ProSST (B2/B3) | Transformer estructura+secuencia | no disponible | 0,51853 | MIT | Hugging Face (Tafa3/hms-vq-prosst) |
| ProSST-2048 | Transformer estructura+secuencia | no disponible | 0,5180 | no disponible en la información | Hugging Face (AI4Protein/ProSST-2048) |
| GEMME | Canal evolutivo | no aplica | 0,807 ROC-AUC en BRCA1 (no rho comparable) | no disponible | Herramienta externa |
| ESM-2 3B | Protein language model de secuencia | no disponible | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias

- Uso exclusivamente de investigación: no es una herramienta clínica por sí sola, según el propio autor.
- El canal de estructura está saturado: las variantes aprendibles y multiescala no mejoran a ProSST y B1 colapsa (rho ~0,25).
- B0' sufre olvido catastrófico al continuar el preentrenamiento en CATH.
- Los checkpoints B0'/B1/B2/B3 se incluyen para reproducir resultados negativos; para mejores predicciones hay que usar ProSST publicado más la fusión tardía B4.
- La fusión B4 no es un modelo cargable: requiere puntuar con ProSST y mezclar con puntuaciones de un socio (GEMME, EVE, ESM-2 o precalculadas de ProteinGym) mediante el script del repositorio de código.
- El repositorio de código enlazado en la model card contiene un marcador de posición (`<YOUR_GITHUB>`), por lo que la URL real no está disponible en la información proporcionada.
- No hay datos de sesgos, alucinación ni comportamiento multilingüe porque el modelo no procesa lenguaje natural.
- Licencia MIT: permite uso comercial, pero el autor restringe el uso previsto a investigación.

## Enlaces

- Hugging Face: https://huggingface.co/Tafa3/hms-vq-prosst
- Repositorio de código: no disponible (la model card muestra `https://github.com/<YOUR_GITHUB>/hms-vq-prosst` como marcador de posición)
- Modelo base ProSST: https://huggingface.co/AI4Protein/ProSST-2048
- Paper de ProSST (Li et al., NeurIPS 2024): no disponible en la información proporcionada
- ProteinGym: no disponible en la información proporcionada
