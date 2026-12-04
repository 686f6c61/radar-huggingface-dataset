# PxALabs/irg-debiased

## Resumen

irg-debiased es un conjunto de 42 modelos de investigación entrenados por PxALabs en el marco del proyecto *Interpretable Regulatory Genomics*, correspondiente al experimento W4.2 (notebook 27). El objetivo del experimento es responder a una pregunta concreta: si eliminar el atajo de composición GC/CpG durante el entrenamiento mejora la clasificación de elementos reguladores candidatos (cCREs) de ENCODE SCREEN v4. La tarea consiste en distinguir ventanas de 1.000 pb de GRCh38 anotadas como PLS, pELS o dELS frente a negativos emparejados por GC, en dos líneas celulares (K562 y GM12878).

El repositorio contiene cuatro brazos de una ShallowCNN (baseline, gradient reversal, reweight y matched) y tres brazos de XGBoost sobre frecuencias de 6-mers como control justo, cada uno con tres semillas. El hallazgo principal, con regla precomprometida H1 cumplida, es que los brazos `reweight` y `matched` mejoran el AUROC en el conjunto de test emparejado por GC+CpG en ambas muestras biológicas, a costa de perder AUROC en el test completo. El mismo efecto aparece en XGBoost, por lo que no es específico de las CNN.

Se trata de modelos experimentales de auditoría, no de un clasificador de producción. La propia model card advierte que no deben usarse para interpretación clínica ni variantes, ni para anotación genómica a escala. El repositorio ocupa 0,2 GB y se distribuye bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ShallowCNN (PyTorch) y XGBoost sobre frecuencias de 6-mers |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada fija de ventanas de 1.000 pb) |
| Tipos de cuantizacion | no disponible (pesos en punto flotante nativo; no se documentan cuantizaciones) |
| Idiomas soportados | no aplica (modelo genómico, no lingüístico) |
| Licencia | MIT |
| Formato de pesos | `.pt` (state dict de PyTorch) y `.ubj` (XGBoost universal binary JSON) |

## Arquitectura y entrenamiento

La familia CNN emplea una ShallowCNN definida en el notebook 07 del proyecto, entrenada con lr 1e-3, batch 256, máximo 30 épocas y paciencia 5. El brazo `baseline` usa entrenamiento estándar. El brazo `grl` añade un adversario sobre las características convolucionales agrupadas que predice 8 bins de GC y 8 bins de CpG o/e detrás de una capa de inversión de gradiente, con lambda escalado de 0 a 1 en 3 épocas. El brazo `reweight` pondera cada ventana por P(y) / P(y | celda GC x CpG), con celdas cuantílicas 8x8 recortadas a 20. El brazo `matched` subsamplea el conjunto de entrenamiento para igualar positivos y negativos en cada celda (45.992 de 81.079 ventanas en K562; 61.622 de 91.717 en GM12878).

El control XGBoost usa frecuencias de 6-mers con la configuración seleccionada del notebook 11, early stopping de 50 y tope de 3.000 árboles, con brazos baseline, reweight (pesos de muestra) y matched. Los datos provienen de PxALabs/encode-regulatory-elements (ENCODE SCREEN v4, ventanas de 1.000 pb, GRCh38, negativos emparejados por GC). El split es por cromosoma: entrenamiento chr1-14, X e Y; validación chr15-18; test chr19-22. La selección de checkpoint y early stopping usó el AUROC en el subconjunto de validación emparejado, de modo que la métrica de test emparejada coincide con la métrica de selección. Los intervalos de confianza son bootstraps de ventana al 95% (500 réplicas) y no incluyen la varianza entre semillas.

## Capacidades

- Clasificación binaria de ventanas genómicas de 1.000 pb como cCRE (PLS/pELS/dELS) frente a negativos emparejados por GC, en K562 y GM12878.
- Entrenamiento con debiasing por reponderación (`reweight`) y por subsampleo emparejado (`matched`) para reducir el atajo de composición GC/CpG.
- Control XGBoost sobre frecuencias de 6-mers para verificar si un efecto es específico de la CNN.
- Diagnóstico de atajos mediante sonda lineal (R² de GC y CpG o/e desde características convolucionales agrupadas) y referencia de composición (regresión logística sobre GC y CpG o/e).
- Reproducibilidad completa: manifiesto SHA-256 de todos los pesos, protocolo con hiperparámetros y versiones de software, y logs de entrenamiento por ejecución.
- No soporta tool calling, agentes, modo thinking, visión, audio ni capacidades multilingües.

## Casos de uso

- Reproducción del experimento W4.2: cargar los state dicts `.pt` y los modelos `.ubj` con las semillas 0, 1 y 2 para replicar las tablas de AUROC y las ganancias con sus intervalos de confianza.
- Auditoría de atajos de composición: usar la sonda lineal y la referencia de composición para medir cuánta señal de GC y CpG o/e queda en las características del modelo tras cada estrategia de debiasing.
- Estudio metodológico de debiasing: comparar `reweight`, `matched` y `grl` como brazos control en experimentos propios sobre datos genómicos con confusión por composición.
- Baseline para nuevas técnicas de debiasing: los modelos `baseline` de ambas familias sirven como punto de partida reproducible con split por cromosoma y métricas precomprometidas.
- Investigación sobre shortcut learning: analizar por qué el brazo `grl` fracasa frente a `reweight` y `matched`, y si el efecto se replica en modelos no convolucionales.
- Docencia y formación en genómica computacional: ilustrar con un caso real la diferencia entre AUROC en test completo y en test emparejado por covariables, y el riesgo de seleccionar con la misma métrica que se reporta.

## Benchmarks y rendimiento

Resultados de AUROC con ensemble de semillas y ganancia frente al baseline de la misma familia (IC 95%):

| Muestra | Familia | Brazo | AUROC emparejado | Ganancia vs baseline [IC 95%] | AUROC test completo | Ganancia test completo [IC 95%] |
|---|---|---|---|---|---|---|
| K562 | CNN | baseline | 0,765 | | 0,868 | |
| K562 | CNN | grl | 0,635 | -0,130 [-0,140, -0,119] | 0,696 | -0,172 [-0,180, -0,164] |
| K562 | CNN | reweight | 0,819 | +0,054 [0,047, 0,060] | 0,838 | -0,031 [-0,035, -0,026] |
| K562 | CNN | matched | 0,820 | +0 (dato truncado en la model card) | no disponible | no disponible |
| GM12878 | CNN | reweight | no disponible (dato truncado) | positivo, IC excluye 0 | no disponible | no disponible |
| GM12878 | CNN | matched | no disponible (dato truncado) | positivo, IC excluye 0 | no disponible | no disponible |
| K562 / GM12878 | XGBoost | reweight y matched | no disponible (dato truncado) | positivo, IC excluye 0, menor que CNN | no disponible | no disponible |

La model card indica que H1 se cumple: los cuatro límites inferiores de los brazos `reweight` y `matched` de CNN están por encima de 0. El brazo `grl` es fuertemente negativo. Los brazos `reweight` y `matched` de XGBoost también muestran ganancias positivas con IC que excluyen 0, de menor magnitud que las de CNN. Los tamaños de test emparejado son 9.940 ventanas (K562; test completo 15.863) y 11.274 (GM12878; test completo 16.600).

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; los modelos CNN son ShallowCNN y los XGBoost operan sobre 6-mers, por lo que caben holgadamente en cualquier GPU de consumo e incluso en CPU.
- GPU recomendadas: no se requieren GPU dedicadas; una RTX 4090, A100 o H100 no aportan ventaja significativa para inferencia sobre ventanas de 1.000 pb.
- Cabe en GPU de consumo: sí, en cualquier GPU con unos pocos GB de VRAM; también en CPU.
- Opciones de despliegue: PyTorch nativo para los `.pt`; la librería XGBoost para los `.ubj`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| irg-debiased | ShallowCNN + XGBoost sobre 6-mers | no disponible | ventanas de 1.000 pb | MIT | Hugging Face (PxALabs) |
| Baselines ENCODE SCREEN v4 | Anotación cCRE por reglas y evidencia experimental | no aplica | regiones genómicas | según ENCODE | Portal ENCODE |
| Modelos de la competencia ENCODE-DREAM (p. ej. Basenji, DeepSEA) | CNN profundas sobre secuencia | millones | ventanas de 1-200 kb | variable (a menudo MIT o similar) | Repositorios públicos |

No se dispone de una comparación numérica directa con estos modelos en la información proporcionada; la model card solo compara internamente sus propios brazos y familias.

## Limitaciones y advertencias

- Modelos experimentales de investigación; no aptos para producción, uso clínico ni interpretación de variantes.
- Las CNN se limitaron a 30 épocas, por lo que parte de la ganancia podría reflejar infraentrenamiento del baseline en lugar de debiasing real.
- La métrica de selección (AUROC en validación emparejada) coincide con la métrica de test reportada, de modo que parte de la ganancia es lo que el protocolo optimiza.
- Los intervalos de confianza son bootstraps de ventana y no incluyen la varianza entre semillas de entrenamiento.
- Solo se entrenó para dos líneas celulares (K562 y GM12878); no se evaluó en otras muestras biológicas, ensamblados ni longitudes de ventana.
- Las etiquetas son anotaciones cCRE, no validación funcional; una mejor puntuación emparejada por composición no demuestra que la señal restante sea reguladora.
- Riesgo de sobreinterpretación de atajos: el modelo puede seguir explotando composición GC/CpG pese a las estrategias de debiasing.
- Licencia MIT permite uso comercial, pero la model card desaconseja explícitamente cualquier uso productivo o clínico.
- No se documentan sesgos demográficos ni lingüísticos (no aplican), pero sí un sesgo de composición genómica inherente a los datos de ENCODE.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PxALabs/irg-debiased
- Dataset: https://huggingface.co/datasets/PxALabs/encode-regulatory-elements
- ENCODE SCREEN v4: https://www.encodeproject.org/annotations/ENCSR000AAB/ (referencia de la anotación cCRE)
- No se han encontrado en la información proporcionada enlaces a papers, blogs, repositorios de código ni demos adicionales.
