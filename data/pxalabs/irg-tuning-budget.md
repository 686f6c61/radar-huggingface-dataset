# PxALabs/irg-tuning-budget

## Resumen

`irg-tuning-budget` es un repositorio de artefactos de investigacion del proyecto *Interpretable Regulatory Genomics* (PxALabs), no un modelo de produccion. Contiene los mejores modelos por familia (XGBoost sobre frecuencias de 6-meros, una CNN convolucional `cnn_conv` y una CNN con self-attention `cnn_attn`) obtenidos en un experimento de presupuesto de ajuste de hiperparametros (W2.4) sobre clasificacion binaria de ventanas de 1.000 pb de GRCh38: elementos reguladores candidatos de ENCODE SCREEN v4 (PLS, pELS, dELS) frente a negativos emparejados por contenido GC.

El experimento pregunta si la ventaja de las CNN sobre el baseline XGBoost se mantiene cuando ambas familias reciben el mismo tipo de busqueda aleatoria de hiperparametros con presupuestos N = 1, 2, 4, ..., 64 ensayos. El resultado precomprometido es H0: la brecha CNN menos XGBoost no se reduce a cero con el presupuesto, sino que crece, y su intervalo del 95 % excluye el cero por el lado positivo en ambas familias CNN. El repositorio esta etiquetado como `negative-result` porque la hipotesis alternativa (H1) no se sostiene.

La replicacion (notebook 33, anadida el 2026-12-05) repite la busqueda para XGBoost y `cnn_conv` en K562 y celulas T con 64 ensayos, los mismos espacios de busqueda y las mismas semillas. La brecha en el test emparejado con N = 64 es +0,042 [+0,035, +0,050] en K562 y +0,042 [+0,033, +0,051] en celulas T (GM12878: +0,051), reproduciendo el patron de H0. No hay pesos de un modelo generativo ni pipeline de inferencia publicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tres familias: XGBoost sobre frecuencias de 6-meros, CNN convolucional (`cnn_conv`) y CNN con self-attention (`cnn_attn`) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; entrada de 1.000 pb (ventanas de ADN) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | XGBoost UBJSON (`.ubj`), PyTorch `state_dict` (`.pt`), JSON con hiperparametros |
| Tamano del repositorio | 0,0 GB |
| Libreria | pytorch |
| Dataset asociado | `PxALabs/encode-regulatory-elements` |

## Arquitectura y entrenamiento

La tarea es clasificacion binaria de ventanas de 1.000 pb de GRCh38: elementos reguladores candidatos de ENCODE SCREEN v4 (PLS, pELS, dELS) frente a ventanas negativas emparejadas por contenido GC. El particionado es por cromosoma: entrenamiento en chr1-14, X e Y; validacion en chr15-18; test en chr19-22. Para GM12878 hay 91.717 ventanas de entrenamiento, 20.528 de validacion y 16.600 de test.

Se buscaron hiperparametros por busqueda aleatoria con un entrenamiento por ensayo y presupuestos N = 1, 2, 4, ..., 64. Las CNN se entrenaron con un maximo de 12 epocas segun la model card (el texto disponible se corta en ese punto). El experimento original en GM12878 se limito a un biosample, modelos individuales (una semilla de entrenamiento por ensayo) y una busqueda truncada para `cnn_attn` (36 ensayos completados de 64). La replicacion en K562 y celulas T no ejecuto `cnn_attn` y reutilizo las mismas 64 configuraciones y semillas de ensayo en los tres biosamples, por lo que replica el protocolo y no busquedas aleatorias independientes. Los modelos seleccionados son los mejores en AUROC de validacion de cada familia: XGBoost ensayo 30, `cnn_conv` ensayo 39 y `cnn_attn` ensayo 18 en GM12878; en K562, XGBoost ensayo 23 y `cnn_conv` ensayo 39; en celulas T, XGBoost ensayo 37 y `cnn_conv` ensayo 39.

## Capacidades

- Clasificacion binaria de ventanas genomicas de 1.000 pb como cCRE-like o no cCRE-like.
- Extraccion de features de frecuencias de 6-meros con XGBoost.
- Modelado de secuencia con CNN convolucional y con CNN mas self-attention.
- Analisis de curvas de presupuesto de ajuste (mejor AUROC esperado frente a N, sobre 2.000 ordenes aleatorios de busqueda).
- Calculo de brechas CNN menos XGBoost con intervalos bootstrap del 95 % sobre ventanas de test.
- Reproduccion de resultados mediante tablas CSV, JSON de protocolo y manifiesto de checksums SHA-256.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues.

## Casos de uso

- Reproduccion del experimento W2.4: cargar `results/trials.csv`, `budget_curves.csv` y `gap_curves.csv` para recalcular las curvas de presupuesto y verificar el resultado H0 con el protocolo documentado en `protocol.json`.
- Auditoria metodologica de comparaciones CNN frente a modelos de k-meros: usar las tablas de brecha (`final_gap.csv`) y los intervalos bootstrap para evaluar si la ventaja de las CNN depende del presupuesto de ajuste.
- Baseline para experimentos posteriores del proyecto: los mejores modelos por familia sirven como punto de partida con hiperparametros ya registrados en los JSON `*_best.json`.
- Validacion de pipelines de clasificacion de elementos reguladores: emplear el split por cromosoma y las ventanas emparejadas por GC como benchmark interno antes de desarrollar modelos propios.
- Estudio de transferencia entre biosamples: comparar los resultados de GM12878, K562 y celulas T con las mismas configuraciones y semillas para medir la variabilidad entre tipos celulares.
- Docencia e investigacion sobre resultados negativos: el repositorio documenta un caso en el que la hipotesis precomprometida no se sostiene, con reglas de decision y artefactos verificables por SHA-256.
- Verificacion de integridad de artefactos: usar `MANIFEST.sha256` (32 entradas) para comprobar que los pesos y las tablas no han sido modificados.

## Benchmarks y rendimiento

Los datos disponibles son brechas de AUROC en el test emparejado por GC y CpG, no resultados absolutos de benchmarks estandar.

| Biosample | Familia | Brecha CNN menos XGBoost en N = 64 (IC 95 %) | Resultado |
|---|---|---|---|
| GM12878 | `cnn_conv` / `cnn_attn` frente a XGBoost | +0,051 | H0 |
| K562 | `cnn_conv` frente a XGBoost | +0,042 [+0,035, +0,050] | H0 |
| Celulas T | `cnn_conv` frente a XGBoost | +0,042 [+0,033, +0,051] | H0 |

En los tres biosamples la brecha es negativa en N = 1 y positiva desde N = 4. Los AUROC absolutos por ensayo estan en `results/trials.csv` y `results/trials_val.csv` (y sus equivalentes `k562_` y `tcell_`), pero no se incluyen en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 0,0 GB y contiene pesos de XGBoost y `state_dict` de PyTorch de modelos pequenos, pero no se publican cifras de memoria.
- GPU recomendadas: no disponible. La clasificacion de ventanas de 1.000 pb con CNN y XGBoost sobre 6-meros es compatible con CPU y con GPU consumer, aunque no hay mediciones publicadas.
- Cabe en GPU consumer: previsiblemente si, por el tamano del repositorio, pero no confirmado en la informacion disponible.
- Opciones de despliegue: carga directa de `state_dict` en PyTorch y del booster UBJSON en XGBoost; no se documentan servidores de inferencia (vLLM, llama.cpp, Ollama, TGI no aplican).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Familia | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `irg-tuning-budget` (XGBoost 6-meros) | Gradient boosting sobre k-meros | no disponible | 1.000 pb | Brecha +0,042 a +0,051 frente a CNN en N = 64 | MIT | Hugging Face |
| `irg-tuning-budget` (`cnn_conv`) | CNN convolucional | no disponible | 1.000 pb | Mejor AUROC de validacion en su familia | MIT | Hugging Face |
| `irg-tuning-budget` (`cnn_attn`) | CNN con self-attention | no disponible | 1.000 pb | Busqueda truncada a 36 ensayos en GM12878 | MIT | Hugging Face |
| Otros modelos de elementos reguladores | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de modelos externos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de produccion: es un artefacto de investigacion para inspeccionar y reproducir un experimento.
- No apto para uso clinico, diagnostico ni toma de decisiones; no predice efectos de variantes ni riesgo de enfermedad.
- Los resultados solo cubren GM12878, K562 y celulas T; no hay evidencia para otros biosamples.
- No permite afirmar que las CNN sean generalmente mejores que los modelos de k-meros: es un dataset, un split y una semilla de entrenamiento por ensayo.
- El AUROC del test emparejado no representa el rendimiento en ventanas genomicas arbitrarias; los negativos estan emparejados por GC y la tarea es un benchmark construido.
- La busqueda de `cnn_attn` se trunco a 36 ensayos de 64 en GM12878 y no se ejecuto en la replicacion.
- La replicacion reutiliza las mismas configuraciones y semillas, por lo que replica el protocolo y no busquedas independientes.
- La model card disponible esta cortada en la seccion de protocolo (maximo de 12 epocas para las CNN), por lo que faltan detalles de entrenamiento.
- No se publican sesgos, tasas de alucinacion ni metricas de calibracion; el riesgo de sobreajuste al benchmark emparejado por GC es relevante.
- Licencia MIT: permite uso comercial, pero el uso previsto sigue limitado a fines de investigacion y reproduccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PxALabs/irg-tuning-budget
- Dataset asociado: https://huggingface.co/datasets/PxALabs/encode-regulatory-elements
- Repositorio de codigo: https://github.com/PxA-Labs/interpretable-regulatory-genomics
- Detalles de la replicacion: `docs/results/tuning_budget_replication.md` en el repositorio de codigo
