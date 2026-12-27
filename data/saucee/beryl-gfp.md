# Saucee/beryl-gfp

## Resumen

Beryl-GFP es un checkpoint de investigación de un modelo de regresión de fluorescencia de proteínas GFP (*Aequorea victoria*), desarrollado por el laboratorio de biología Beryl (usuario `Saucee` en Hugging Face). Se trata de un adaptador LoRA sobre el modelo de lenguaje de proteínas ESM-2 de 650 millones de parámetros (`biohub/esm2_t33_650M_UR50D`) al que se añade una cabeza de regresión lineal que predice el logaritmo de la fluorescencia a partir de una secuencia de aminoácidos.

El modelo se entrenó sobre el conjunto de datos TAPE fluorescence (54.025 secuencias únicas de GFP de *Aequorea victoria*), con una partición deliberadamente adversarial: el conjunto de test contiene variantes con 4-15 mutaciones respecto a la secuencia natural, mientras que train y validación se limitan a 0-3 mutaciones, lo que convierte la tarea en un ejercicio de extrapolación. El resultado principal es un Spearman de 0,6736 en test, por debajo del umbral pre-registrado de 0,70, por lo que el autor lo publica explícitamente como un resultado no superado ("gate NOT passed") pero conservado por reproducibilidad.

Su relevancia es metodológica más que práctica: documenta un fallo controlado de extrapolación en ingeniería de proteínas asistida por modelos de lenguaje, con baseline de características congeladas (0,6115), una versión previa de LoRA (0,6168) y un experimento posterior de máscara adaptativa de bits (0,6663) que tampoco supera el umbral.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ESM-2 (transformer de proteínas) + adaptador LoRA PEFT + cabeza de regresión lineal |
| Parametros totales | 650M (modelo base ESM-2); adaptador LoRA de 48,7 MB |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (secuencias de proteínas GFP; longitud máxima no documentada) |
| Tipos de cuantizacion | no disponible (entrenado e inferido en bf16) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje natural; entrada en alfabeto de aminoácidos) |
| Licencia | MIT |
| Formato de pesos | safetensors (adaptador LoRA: `adapter_model.safetensors`) + `head.pt` (PyTorch state_dict) |

## Arquitectura y entrenamiento

El modelo parte de ESM-2 650M (`biohub/esm2_t33_650M_UR50D`), un transformer preentrenado sobre secuencias de proteínas con 33 capas y dimensión oculta de 1280. Sobre él se aplica un adaptador PEFT LoRA de rango 16, alfa 32, dropout 0,05, sin sesgo y de tipo all-linear, que cubre `query`, `key`, `value`, `attention.output.dense`, `intermediate.dense` y `output.dense` (PEFT 0.21.3). Tras el transformer se aplica un mean pooling enmascarado por la máscara de atención y una cabeza lineal `Linear(1280 → 1)` que produce el logaritmo de fluorescencia. Los pesos de la cabeza se distribuyen por separado en `head.pt`.

El entrenamiento usó bf16, 6 épocas, batch size 16 con batches ordenados por longitud, learning rate 1e-4 con schedule coseno y 10 % de warmup, weight decay 0,01, grad clipping 1,0 y semilla 0, sobre una única RTX 3090 de 24 GB. Duró 5.703 segundos (1,58 horas GPU), con un pico de 14,8 GB de VRAM y 1.341 pasos por época. El Spearman de validación por época fue 0,506 → 0,696 → 0,747 → 0,769 → 0,785 → 0,787, sin converger al final del entrenamiento. No se aplicó RLHF ni DPO (no aplica a una tarea de regresión).

## Capacidades

- Regresión de fluorescencia de GFP: dada una secuencia de aminoácidos, devuelve un valor escalar (`log_fluorescence`) tras aplicar el head sobre las representaciones pooled.
- Representaciones de secuencias de proteínas: el adaptador puede usarse como extractor de características ajustado a la tarea GFP, aunque su uso principal documentado es el head de regresión.
- Extrapolación limitada a mutaciones: el modelo se entrenó con 0-3 mutaciones respecto a WT y se evaluó con 4-15, mostrando degradación controlada en ese régimen.
- No soporta tool calling, ni razonamiento multi-paso, ni agentes, ni generación de texto libre.
- No tiene capacidades multilingües naturales: opera sobre el alfabeto de 20 aminoácidos estándar de ESM-2.
- No dispone de modo thinking ni de entrada multimodal.

## Casos de uso

- Priorización de librerías de variantes GFP: aplicar el modelo sobre candidatos generados por mutagénesis dirigida (1-3 mutaciones) para ordenarlos por fluorescencia predicha antes de validarlos en placa, con la advertencia de que el rendimiento fuera de ese rango cae.
- Filtro en pipelines de diseño de proteínas: integrar el predictor como criterio de descarte en un ciclo de diseño-generación-evaluación, usando el Spearman de 0,787 en validación para justificar el filtrado dentro de la distribución de entrenamiento.
- Reproducción de experimentos de extrapolación: servir como baseline publicado (Spearman test 0,6736) contra el que comparar arquitecturas, rangos LoRA o estrategias de aumento de datos en tareas de GFP.
- Estudio de baselines de caracterización congelada: comparar contra el ridge sobre mean-pool de ESM-2 congelado (Spearman 0,6115, MSE 0,888) para justificar el coste del ajuste LoRA.
- Investigación sobre calibración de heads: el checkpoint incluye la configuración exacta y el historial por época (`metrics_bio_l3_lora_v2.json`), lo que permite analizar sobreajuste y convergencia en tareas biológicas de baja cardinalidad.
- Enseñanza y auditoría metodológica: ilustra un gate pre-registrado que falla por poco (0,6736 frente a 0,70) y documenta la diferencia entre superar baseline y cumplir umbral, útil para cursos de ML riguroso en ciencias biológicas.

## Benchmarks y rendimiento

| Metrica | Test (27.217) | Valid (5.362) |
|---|---|---|
| Spearman | 0,6736 | 0,7869 |
| MSE | 0,1907 | no disponible |

| Referencia interna | Spearman test | MSE test |
|---|---:|---:|
| Beryl-GFP (LoRA r16, 6 epocas) | 0,6736 | 0,1907 |
| v1 LoRA (r16, 4 targets, 3 epocas) | 0,6168 | 0,513 |
| Baseline frozen mean-pool + ridge (alpha=0,001) | 0,6115 | 0,888 |
| Umbral pre-registrado del gate | 0,70 | no disponible |
| SKILL-BIT MASK Arm A (sobre este LoRA) | 0,6663 | no disponible |

No se han publicado resultados de benchmarks estándar de lenguaje (MMLU, HumanEval, GSM8K) porque el modelo no es de propósito general. El autor declara explícitamente que no es SOTA y que un null por permutación de etiquetas (20× shuffled-target) no se ha ejecutado todavía.

## Requisitos de hardware

- VRAM de inferencia: el entrenamiento requirió 14,8 GB en bf16; la inferencia en bf16 se estima en la misma horquilla (no medida de forma independiente), y en fp32 aproximadamente el doble.
- GPU recomendadas: RTX 3090 (24 GB) fue la GPU de entrenamiento y es suficiente; H100, A100 40/80 GB y RTX 4090 (24 GB) son opciones válidas.
- Cabe en GPU de consumo: RTX 3090 y RTX 4090 (24 GB) con holgura; no hay datos para tarjetas de 12-16 GB, donde ESM-2 650M en bf16 más el adaptador podría necesitar cuantización.
- Opciones de despliegue: el autor documenta carga con `transformers` (`AutoModel`), `peft` (`PeftModel`) y `huggingface_hub`; no hay soporte documentado para llama.cpp, Ollama, vLLM ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles. El coste de entrenamiento registrado es 5.703 segundos totales para 1.341 pasos × 6 épocas con batch 16, lo que da una referencia del orden pero no cifras de inferencia.

## Comparativa con modelos similares

| Modelo | Base | Parametros | Contexto | Rendimiento GFP (Spearman test) | Licencia |
|---|---|---|---:|---|---|
| Beryl-GFP (este) | ESM-2 650M + LoRA + head | 650M + 48,7 MB adaptador | no disponible | 0,6736 | MIT |
| Baseline ridge sobre ESM-2 650M congelado | ESM-2 650M (sin ajuste) | 650M | no disponible | 0,6115 | MIT |
| Beryl-GFP v1 (LoRA 4 targets, 3 epocas) | ESM-2 650M + LoRA | 650M + adaptador | no disponible | 0,6168 | MIT |
| SKILL-BIT MASK Arm A | Beryl-GFP + mascara de 169.620 bits | 650M + adaptador | no disponible | 0,6663 | MIT |

No se proporcionan comparaciones con modelos externos a la familia ESM-2 ni con aceites de lenguaje de proteínas de otros autores.

## Limitaciones y advertencias

- El gate pre-registrado (Spearman ≥ 0,70 y ≥ baseline + 0,05) no se supera: el autor lo declara explícitamente como resultado negativo en leaning.
- El modelo extrapoló mal más allá de 3 mutaciones: test con 4-15 mutaciones alcanza 0,6736 frente a 0,7869 en validación con 0-3 mutaciones.
- No se ha ejecutado el null por permutación de etiquetas, por lo que el autor advierte que la significación estadística del resultado no está establecida.
- Riesgo de fuga de datos: el autor advierte de no entrenar con ProteinGym GFP y evaluar con TAPE GFP, ya que comparten el ensayo de Sarkisyan subyacente.
- Sesgos de distribución: las secuencias de TAPE provienen de un único ensayo y de *Aequorea victoria*; la generalización a otras proteínas fluorescentes o a condiciones experimentales distintas no está validada.
- Uso comercial: la licencia MIT lo permite legalmente, pero el estado de investigación ("research checkpoint, reported as-is, no claim") desaconseja desplegarlo en producción sin validación independiente.
- No es un modelo de lenguaje ni de propósito general: no genera texto, no razona, no sirve para diálogo ni para tareas fuera de la regresión sobre secuencias de proteínas.
- La cabeza de regresión se distribuye en `head.pt` fuera del adaptador, por lo que cargarlo correctamente exige el snippet del README; un cargador estándar de PEFT no reproduce el modelo completo.

## Enlaces

- Hugging Face: https://huggingface.co/Saucee/beryl-gfp
- Modelo base: https://huggingface.co/biohub/esm2_t33_650M_UR50D
- Dataset: https://huggingface.co/datasets/cradle-bio/tape-fluorescence
- Cuaderno de laboratorio relacionado: https://huggingface.co/Saucee/beryl-bio-lab
- Resultados del experimento SKILL-BIT MASK Arm A: documentados en `skillmask/SKILLMASK_ARMA_RESULT.md` del repositorio `beryl-bio-lab` (mencionado en la model card, sin URL directa proporcionada)
- Documentación interna del experimento: `biology/BIO_L3_RESULT.md`, `biology/README_BERYL_GFP.md`, `biology/GFP_STRUCTURE_ANALYSIS.md` (sin URL directa proporcionada)
