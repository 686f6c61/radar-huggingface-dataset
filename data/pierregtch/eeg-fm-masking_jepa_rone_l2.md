# PierreGtch/eeg-fm-masking_jepa_rone_L2

## Resumen

`eeg-fm-masking_jepa_rone_L2` es un codificador de electroencefalografía (EEG) preentrenado de 12,69 millones de parámetros, desarrollado por Pierre Guetschel (PierreGtch) y publicado junto al artículo *What masking geometry works best for EEG foundation models?* (arXiv:2609.33487). Forma parte de una familia de 58 encoders entrenados con una receta idéntica en la que solo varía la geometría de enmascaramiento: 5 radios espaciales por 6 longitudes temporales por 2 marcos de aprendizaje autosupervisado.

Este checkpoint concreto usa el marco JEPA (joint-embedding predictive architecture), con radio espacial de un canal y longitud temporal de dos parches, y un `pct_unmasked` de 0,45. El modelo está pensado como extractor de características congeladas para tareas EEG posteriores: no genera texto ni mantiene conversaciones, sino que transforma ventanas de señal EEG en embeddings contextuales que luego se evalúan con sondas lineales o se ajustan finamente con OpenEEGBench.

Su relevancia es metodológica: el trabajo aísla el efecto de la geometría de enmascaramiento sobre el rendimiento downstream en 12 conjuntos de datos EEG, y este modelo es una de las celdas del grid experimental. El autor recomienda, sin embargo, la variante r = 9 cm con L = 2 como configuración óptima del estudio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (codificador con tokenizador de parches) sobre marco JEPA con predictor y profesor EMA |
| Parametros totales | 12.692.096 (codificador; el predictor y el profesor EMA no se distribuyen) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | ventana de entrada segmentada en parches de 1 s (200 muestras a 200 Hz) con solapamiento de 20 muestras; longitud máxima no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin versiones GGUF publicadas) |
| Idiomas soportados | no disponible (modelo de senal EEG, no linguistico) |
| Licencia | CC-BY-4.0 (pesos); codigo MIT |
| Formato de pesos | safetensors (`model.safetensors` en la raiz y en `epoch_01/` a `epoch_09/`) |

## Arquitectura y entrenamiento

El modelo es un codificador transformer que tokeniza la senal EEG en parches de 1 segundo (200 muestras a 200 Hz, con 20 muestras de solapamiento) y los procesa de forma contextual. El preentrenamiento sigue el marco JEPA: un predictor proyecta los embeddings del contexto hacia los embeddings que produce un profesor EMA para los parches enmascarados, sin regularizador de varianza/covarianza. La mascara de este checkpoint tiene radio espacial de un solo canal y longitud temporal de dos parches, con un 45 % de parches sin enmascarar.

Los datos de preentrenamiento proceden del subconjunto con licencia abierta del corpus REVE (323 grabaciones), elegido para permitir la redistribucion de los pesos. El entrenamiento duro 10 epocas en 2 GPU H100, con tamano de lote de 600 por GPU, tasa de aprendizaje de 0,00024 (calentamiento de 3080 pasos y valor final de 1e-06) y decaimiento de pesos de 0,01. El repositorio incluye los checkpoints intermedios de las epocas 1 a 9, lo que facilita estudiar la evolucion del preentrenamiento. El modelo es agnostico al montaje: acepta cualquier numero y conjunto de canales siempre que cada uno tenga una posicion 3D en metros.

## Capacidades

- Extraccion de caracteristicas EEG: convierte ventanas de senal en embeddings contextuales utilizables por sondas lineales o cabezas de clasificacion.
- Clasificacion de tareas EEG downstream: el autor reporta resultados con codificador congelado y sonda ridge en 12 conjuntos de OpenEEGBench (aritmetica, imagineria motora, deteccion de crisis, sueno, depresion, edad, entre otros).
- Regresion sobre senal EEG: la tarea `seed-vig` se evalua con R² en lugar de exactitud balanceada.
- Independencia de montaje: funciona con cualquier configuracion de electrodos, siempre que se proporcionen posiciones 3D.
- Normalizacion interna de la entrada: el wrapper aplica un factor de 1e+06 y un escalado `median_std_clip` con recorte en sigma = 15, por lo que no hay que estandarizar los datos previamente.
- No soporta generacion de texto, tool calling, agentes, vision, audio ni capacidades multilingues.

## Casos de uso

- Deteccion de crisis epilepticas: con el codificador congelado y una sonda ridge se alcanza una exactitud balanceada de 0,884 en `chbmit`, lo que permite prototipar un clasificador de crisis sin entrenar el backbone desde cero.
- Monitorizacion del sueno: el modelo obtiene 0,662 de exactitud balanceada en `isruc-sleep`, adecuado para segmentacion de fases de sueno con un cabezal ligero sobre las caracteristicas extraidas.
- Apoyo al diagnostico de depresion: 0,842 de exactitud balanceada en `mdd_mumtaz2016` lo hace util como extractor en estudios de biomarcadores EEG de trastornos del estado de animo.
- Deteccion de anomalias en EEG clinico: 0,928 en `tuev` y 0,796 en `tuab` permiten construir filtros previos o sistemas de triaje sobre registros largos.
- Investigacion en interfaces cerebro-computador: la variante se evalua en `bcic2a` (0,406) y `bcic2020-3` (0,277), resultados que sirven como linea base para comparar geometrias de enmascaramiento antes de invertir en un ajuste fino supervisado.
- Estudio comparativo de metodos de preentrenamiento: al compartir receta con otros 57 encoders del mismo autor, permite aislar el efecto de la geometria de mascara en un pipeline de evaluacion comun con OpenEEGBench.
- Extraccion de embeddings para analisis exploratorio: el pipeline de `feature-extraction` y el wrapper permiten generar representaciones de ventanas EEG para clustering, visualizacion o busqueda de similitud entre registros.

## Benchmarks y rendimiento

Resultados publicados por el autor con codificador congelado y sonda ridge sobre caracteristicas contextuales aplanadas, 12 conjuntos de datos y 5 semillas:

| Dataset | Metrica | Resultado (media ± sd) |
|---|---|---|
| arithmetic_zyma2019 | exactitud balanceada | 0,695 ± 0,010 |
| bcic2020-3 | exactitud balanceada | 0,277 ± 0,010 |
| bcic2a | exactitud balanceada | 0,406 ± 0,013 |
| chbmit | exactitud balanceada | 0,884 ± 0,051 |
| faced | exactitud balanceada | 0,261 ± 0,009 |
| isruc-sleep | exactitud balanceada | 0,662 ± 0,003 |
| mdd_mumtaz2016 | exactitud balanceada | 0,842 ± 0,008 |
| physionet | exactitud balanceada | 0,534 ± 0,005 |
| seed-v | exactitud balanceada | 0,318 ± 0,003 |
| seed-vig | R² | -0,358 ± 0,009 |
| tuab | exactitud balanceada | 0,796 ± 0,015 |
| tuev | exactitud balanceada | 0,928 ± 0,024 |

No se han publicado en la informacion disponible comparaciones numericas directas con otros modelos en estos mismos conjuntos.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa para el codificador de 12,69 M de parametros, mas el coste de activaciones de la ventana de entrada.
- GPU recomendadas: cualquier GPU moderna sirve; el entrenamiento original uso 2 x H100, pero la inferencia cabe en GPUs de consumo como RTX 3060, RTX 4060 o superiores.
- Cabe en GPU de consumo: si, con margen amplio; tambien puede ejecutarse en CPU para evaluaciones por lotes pequenas.
- Opciones de despliegue: carga directa con `safetensors.torch.load_file` y el wrapper `ContextualEncoderBenchmarkWrapper` del paquete `eeg-fm-masking`, o mediante `PretrainedBackbone` de OpenEEGBench. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo generativo de texto.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Marco | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| eeg-fm-masking_jepa_rone_L2 (este) | 12,69 M | parches de 1 s a 200 Hz | JEPA, r = 1 canal, L = 2 | CC-BY-4.0 | Hugging Face |
| eeg-fm-masking_jepa_r9cm_L2 | no disponible | parches de 1 s a 200 Hz | JEPA, r = 9 cm, L = 2 (recomendado en el paper) | CC-BY-4.0 | Hugging Face |
| eeg-fm-masking_mae_r9cm_L2 | no disponible | parches de 1 s a 200 Hz | MAE, r = 9 cm, L = 2 (recomendado en el paper) | CC-BY-4.0 | Hugging Face |

Las 58 variantes de la coleccion comparten receta de entrenamiento y solo difieren en la geometria de mascara y el marco (JEPA o MAE). No se dispone de datos de rendimiento comparativo entre ellas en la informacion proporcionada.

## Limitaciones y advertencias

- Solo se distribuye el codificador: el predictor JEPA y el profesor EMA no estan incluidos, por lo que no es posible reanudar el preentrenamiento tal cual desde estos pesos.
- El autor recomienda la variante r = 9 cm, L = 2; este checkpoint (r = un canal) no es la configuracion optima segun el articulo.
- Los resultados en varias tareas son bajos: `faced` (0,261), `bcic2020-3` (0,277) y `seed-v` (0,318) quedan cerca del azar en tareas multiclase, y `seed-vig` presenta R² negativo (-0,358), lo que indica un ajuste peor que la media.
- La evaluacion publicada usa codificador congelado y sonda ridge; el rendimiento con ajuste fino completo no esta documentado en la informacion disponible.
- Requisitos de entrada estrictos: 200 Hz, unidades en voltios, posiciones de canal en metros y escalado interno propio; un preprocesado incorrecto degrada las representaciones sin aviso.
- Sesgos y alucinaciones: al no ser un modelo generativo, no hay riesgo de alucinacion textual, pero si de sesgo de dominio por el corpus de preentrenamiento (323 grabaciones del subconjunto abierto de REVE), que puede no representar poblaciones clinicas o montajes distintos.
- Licencia CC-BY-4.0: permite uso comercial con atribucion; el codigo asociado es MIT.
- Uso clinico: los resultados son de investigacion y no constituyen validacion regulatoria para decision medica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PierreGtch/eeg-fm-masking_jepa_rone_L2
- Articulo: https://arxiv.org/abs/2609.33487
- Sitio web del proyecto: https://pierregtch.github.io/eeg-fm-masking
- Codigo: https://github.com/PierreGtch/eeg-fm-masking
- Coleccion con los 58 modelos: https://huggingface.co/collections/PierreGtch/eeg-fm-masking-6ab912b6a03bba1348fc7366
- Variante recomendada JEPA: https://huggingface.co/PierreGtch/eeg-fm-masking_jepa_r9cm_L2
- Variante recomendada MAE: https://huggingface.co/PierreGtch/eeg-fm-masking_mae_r9cm_L2
- Registro de entrenamiento en Weights & Biases: https://wandb.ai/pierregtch/chan-inv-clf/runs/fb8blr82
