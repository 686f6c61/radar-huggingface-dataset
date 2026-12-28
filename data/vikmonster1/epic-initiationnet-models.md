# vikmonster1/epic-initiationnet-models

## Resumen

InitiationNet es un conjunto de ensambles de modelos de predicción basados en secuencia para la iniciación de la ARN polimerasa II (Pol II), desarrollados por el equipo horse-pusher (usuario vikmonster1) como parte del reto EPIC. El objetivo es predecir, a partir únicamente de la secuencia genómica, las posiciones de inicio de transcripción medibles mediante csRNA-seq (extremos 5' de lecturas), una tarea relevante para anotar promotores y elementos reguladores en genomas de especies no modelo.

El repositorio contiene checkpoints de PyTorch por especie (polilla, chinche de la adelfa, ostra, pulpo y dogfish), con miembros individuales de entre 2,6 M y 36 M parámetros y ensambles de entre 4 y 23 modelos según el organismo. No se emplearon pesos preentrenados: todos los modelos se entrenaron desde inicialización aleatoria solo con los datos proporcionados en el reto, lo que los hace interesantes como referencia reproducible de modelos pequeños especializados en genómica.

La relevancia actual radica en su naturaleza compacta (caben en GPU de consumo), su licencia MIT y la disponibilidad del código de entrenamiento y del escáner independiente en GitHub, lo que permite reproducir el pipeline completo y aplicar los modelos a genomas nuevos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de predicción por secuencia en PyTorch (detalle interno no disponible en la model card) |
| Parametros totales | Entre 2,6 M y 36 M por miembro de ensamble |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (se mencionan ventanas de 64 kb en fine-tuning) |
| Tipos de cuantizacion | No disponible (checkpoints PyTorch en precisión de entrenamiento) |
| Idiomas soportados | No aplica: modelos de genómica, no de lenguaje |
| Licencia | MIT |
| Formato de pesos | Checkpoints PyTorch (`.pt`) con argumentos del modelo y pesos; manifiesto en `MANIFEST.txt` |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna (capas, mecanismos de atención o convoluciones). Se sabe que cada fichero `.pt` es un checkpoint de PyTorch que incluye argumentos de configuración y pesos, y que los modelos se presentan en dos variantes de tamaño denominadas "compact/wide" y "large", con 2,6 M a 36 M parámetros. Cada especie tiene su propio ensamble: polilla (6 modelos compactos), chinche de la adelfa (4 wide + 2 large), ostra (8 wide + 5 large), pulpo (11 modelos entrenados con datos held-out) y dogfish (23 modelos, incluyendo 9 de todos los contigs, 4 afinados sobre ventanas de 64 kb y 10 entrenados con datos held-out).

El entrenamiento se realizó únicamente con los datos del reto EPIC, desde inicialización aleatoria y sin pesos preentrenados. Los datos de entrenamiento no se redistribuyen en el repositorio. La inferencia combina las salidas de los miembros mediante la media de las tasas en espacio logarítmico, con supresión local de salidas anómalas (`--ood-thresh 12 --ood-dilate 1000` en `scan.py`), y posteriormente se mapean a niveles según `rank^-0.7`.

## Capacidades

- Predicción de posiciones de inicio de transcripción de Pol II a partir de secuencia FASTA, con salida de puntuaciones y niveles.
- Funciona sobre genomas comprimidos (`.fa.gz`) mediante el escáner `scan.py`.
- Soporte de ensambles por especie con agregación robusta en espacio logarítmico y filtrado de salidas fuera de distribución.
- Modelos específicos para cinco organismos: polilla (`ilPloInte3.2`), chinche de la adelfa (`Ofas_2.0`), ostra (`cgigas_uk_roslin_v1`), pulpo (`ASM119413v2`) y dogfish (`sSquSuc5.hap2`).
- Capacidad de fine-tuning sobre ventanas genómicas (documentada para 4 miembros del ensamble de dogfish, ventanas de 64 kb).
- No dispone de capacidades de generación de texto, visión, diálogo, tool calling ni agentes.

## Casos de uso

- Anotación de promotores en genomas no modelo: ejecutar `scan.py` sobre el genoma de un organismo cercano a las especies cubiertas para obtener puntuaciones de iniciación y priorizar regiones candidatas a promotor.
- Priorización de experimentos csRNA-seq: usar las puntuaciones del ensamble para seleccionar regiones genómicas a validar experimentalmente, reduciendo el número de ensayos.
- Evaluación comparativa de genomas: aplicar el ensamble de una especie a genomas relacionados y comparar perfiles de iniciación entre organismos.
- Integración en pipelines bioinformáticos: encapsular el escáner en un flujo Snakemake o Nextflow para procesar múltiples contigs o genomas en lote.
- Reproducción del reto EPIC: reentrenar los modelos con el código y las recetas publicadas en GitHub para validar resultados o adaptarlos a nuevos datasets.
- Fine-tuning específico de organismo: ajustar los checkpoints existentes sobre ventanas de 64 kb (como en el ensamble de dogfish) para adaptar el modelo a una especie nueva con datos propios.
- Filtrado de salidas anómalas en regiones difíciles: aprovechar el mecanismo de supresión local de salidas fuera de distribución para evitar predicciones espurias en contigs con poca cobertura.

## Benchmarks y rendimiento

Resultados publicados en la model card (AUPRC / Spearman en el tablero del reto, a fecha 2026-12-17):

| Especie | Miembros del ensamble | Fichero enviado | AUPRC | Spearman |
|---|---|---|---|---|
| Polilla (`ilPloInte3.2`) | 6 compactos | `ilPloInte3.2_full6_ood` | 0,288 | 0,592 |
| Chinche de la adelfa (`Ofas_2.0`) | 4 wide + 2 large | `Ofas_2.0_full6` | 0,265 | 0,540 |
| Ostra (`cgigas_uk_roslin_v1`) | 8 wide + 5 large | `cgigas_uk_roslin_v1_all13_ood` | 0,184 | 0,417 |
| Pulpo (`ASM119413v2`) | 11 (held-out-trained) | `ASM119413v2_v7_x11` | 0,118 | 0,440 |
| Dogfish (`sSquSuc5.hap2`) | 23 | `sSquSuc5.hap2_all27_ood` | 0,240 | 0,567 |

No se han publicado datos de benchmarks frente a modelos externos en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la model card. Con modelos de 2,6 M a 36 M parámetros, la huella de memoria de pesos es del orden de decenas de megabytes por miembro; la VRAM real dependerá del tamaño de las secuencias procesadas y de los lote utilizados.
- GPU recomendadas: cualquier GPU con soporte PyTorch (CUDA). Modelos de este tamaño caben en GPU de consumo como RTX 3060, RTX 4090 o superiores.
- Cabe en consumer GPU: sí, previsiblemente incluso en GPU integradas o en CPU para genomas pequeños, dado el rango de parámetros.
- Opciones de despliegue: ejecución directa con el escáner `code/scan.py` sobre PyTorch; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Enfoque | Tamaño | Licencia | Disponibilidad |
|---|---|---|---|---|
| InitiationNet (este) | Predicción de iniciación de Pol II por secuencia | 2,6 M a 36 M por miembro, ensambles de 4 a 23 | MIT | Pesos y código en HF y GitHub |
| Alternativas de predicción de iniciación (p. ej. modelos tipo BPNet/TiSS) | No disponibles en la información proporcionada | No disponible | No disponible | No disponible |

No se dispone de información sobre modelos comparables en la búsqueda realizada.

## Limitaciones y advertencias

- Los modelos están entrenados exclusivamente con los datos del reto EPIC; su generalización fuera de las especies cubiertas y de las condiciones del reto no está garantizada.
- El rendimiento varía significativamente por especie: el AUPRC va de 0,118 (pulpo) a 0,288 (polilla), por lo que no deben extrapolarse resultados entre organismos.
- La salida se mapea a niveles mediante una transformación de rango (`rank^-0.7`), lo que dificulta la interpretación biológica directa de puntuaciones absolutas.
- No hay cuantizaciones publicadas ni integraciones con frameworks de inferencia populares, lo que complica despliegues fuera de PyTorch.
- La documentación de arquitectura y datos de entrenamiento es mínima; no se detallan hiperparámetros, composición del dataset ni validaciones.
- Licencia MIT: permite uso comercial y modificación, pero no hay garantías sobre el rendimiento en producción.
- Riesgo de sobreajuste a las regiones de entrenamiento y de falsos positivos en contigs con baja cobertura, parcialmente mitigado por el filtrado OOD.

## Enlaces

- Hugging Face: https://huggingface.co/vikmonster1/epic-initiationnet-models
- Código, recetas de entrenamiento y escáner: https://github.com/vikmonster/epic-initiationnet-submission
