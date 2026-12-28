# pgodlews/neve-vine-disease-hazard

## Resumen

Névé Grapevine Disease Hazard (`CREA MIRA v2`) es un estudio de modelo y de resultados negativos publicado por el autor pgodlews en Hugging Face, orientado a la predicción de enfermedades fúngicas en viñedos (mildiu velloso, *downy mildew*, y oídio, *powdery mildew*) a partir de variables meteorológicas. El repositorio no contiene una red neuronal grande, sino un conjunto de checkpoints de modelos estadísticos y ablaciones neuronales entrenados sobre 2.376 inspecciones reales de técnicos en 70 viñedos italianos (9 regiones, 2020-2025), con particiones estrictamente disjuntas por año (2024-2025 reservado) y por región.

El hallazgo principal es que un modelo logístico lineal de solo 13 parámetros (`F41_Weather_LogReg`, empaquetado en ficheros safetensors de 56 bytes) supera de forma decisiva a todos los modelos no lineales probados: árboles con gradient boosting (ROC-AUC 0,506), una red con kernel biológico de 263 parámetros (ROC-AUC 0,654) y una GRU de 21 días con 12.425 parámetros (ROC-AUC 0,290, sobreajuste severo). La razón es la escasez de eventos positivos reales (unos 70 primeros brotes de mildiu en entrenamiento) y la presencia de aplicaciones de fungicidas no observadas, que generan diferencias de severidad de 2x-3x entre parcelas tratadas y no tratadas en las mismas coordenadas GPS.

El valor del repositorio es doble: por un lado ofrece un baseline lineal abierto y reproducible (ROC-AUC 0,794 en primer brote de mildiu y 0,673 en incremento de brote entre visitas); por otro documenta explícitamente las ablaciones fallidas para evitar que otros equipos de agritech inviertan meses sobreajustando redes secuenciales con registros de campo pequeños. El autor advierte de que el modelo no debe usarse para decidir tratamientos fitosanitarios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Regresion logistica lineal (checkpoints recomendados); ablaciones: red con kernel biologico de infeccion y GRU de 21 dias |
| Parametros totales | 13 parametros (logistica ganadora); 263 (BioKernelNet); 12.425 (GRU de ablacion) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no aplica: entrada tabular de 13 variables meteorologicas y de cultivo; ventana de 21 dias en la ablacion GRU |
| Tipos de cuantizacion | no disponible (los checkpoints lineales ocupan 56 bytes en safetensors) |
| Idiomas soportados | no disponible (modelo numerico, sin procesamiento de lenguaje) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria pytorch) |

## Arquitectura y entrenamiento

Los checkpoints recomendados son dos regresiones logísticas lineales de 13 parámetros cada una, una para la probabilidad de primer brote de mildiu velloso y otra para la probabilidad de incremento de brote superior a 1 punto entre visitas consecutivas. Las entradas son variables meteorológicas y de cultivo; el autor no detalla la lista completa de las 13 variables en la información disponible. Los pesos se almacenan en ficheros safetensors de 56 bytes.

El entrenamiento se realizó sobre el conjunto CREA MIRA v2, con 2.376 inspecciones de técnicos en 70 viñedos italianos distribuidos en 9 regiones entre 2020 y 2025. La validación es estricta: se retienen los años 2024-2025 y regiones enteras fuera del entrenamiento. El conjunto incluye 4,3 millones de filas de meteorología horaria, pero solo unos 70 eventos reales de primer brote de mildiu en entrenamiento. Como ablaciones se entrenaron un GBDT (`GBDT_Disease`), una red con kernel biológico de infección de 263 parámetros (`M7_BioKernelNet`) y una GRU de 21 días con 12.425 parámetros (`M7_GRU_Overfit_Ablation`). No se menciona RLHF, DPO ni ajuste por preferencias, al no tratarse de un modelo de lenguaje.

## Capacidades

- Predicción binaria de probabilidad de primer brote de mildiu velloso a partir de variables meteorológicas y de cultivo.
- Predicción de incremento de brote de mildiu superior a 1 punto entre visitas consecutivas de campo.
- Baseline lineal interpretable de 13 parámetros, reproducible y con pesos publicados en safetensors.
- Publicación de ablaciones neuronales fallidas como resultado negativo reproducible (GBDT, BioKernelNet, GRU).
- Evaluación con particiones disjuntas por año y por región, documentada en `results/m7_disease_hazard_summary.csv`.
- No soporta tool calling, agentes, razonamiento multi-paso, visión, audio ni capacidades multilingües: es un modelo numérico tabular.
- No incluye modo de pensamiento ni etiquetas think.

## Casos de uso

- Baseline de referencia en investigación agronómica: usar los checkpoints lineales como punto de partida y comparación obligatoria antes de entrenar modelos más complejos sobre registros de campo.
- Estudio de resultados negativos: reproducir las ablaciones (GBDT, BioKernelNet, GRU) para documentar por qué las redes secuenciales sobreajustan con pocos eventos positivos.
- Diseño de experimentos de campo: el estudio motiva la inclusión de bloques centinela sin tratar y registros completos de aplicaciones de fungicidas con marca temporal.
- Análisis de riesgo exploratorio en viticultura: estimar probabilidad de primer brote de mildiu a partir de meteorología, siempre como señal orientativa y nunca como decisión de tratamiento.
- Evaluación de metodologías de validación: servir de ejemplo de partición disjunta por región y año para evitar fuga de datos en modelos agrarios.
- Docencia y formación en ciencia abierta: caso práctico de publicación de modelos ganadores y fallidos junto con sus métricas y limitaciones.
- Integración en pipelines de investigación: cargar los safetensors con PyTorch para calcular probabilidades sobre nuevas tablas meteorológicas.

## Benchmarks y rendimiento

Resultados en el conjunto retenido 2024-2025 con partición disjunta por región (fuente: `results/m7_disease_hazard_summary.csv`):

| Tarea (n / positivos) | Modelo | Brier | PR-AUC | ROC-AUC | Esperados |
|---|---|---:|---:|---:|---:|
| Primer brote de mildiu (427 / 20) | `F41_Host_Only_LogReg` (sin meteorología) | 0,04498 | 0,0778 | 0,5733 | 26,0 |
| | `F41_Weather_LogReg` (13 parámetros) | 0,04273 | 0,2267 | 0,7941 | 31,5 |
| | `GBDT_Disease` | 0,04705 | 0,0773 | 0,5061 | 21,0 |
| | `M7_BioKernelNet` (263 parámetros) | 0,10830 | 0,1515 | 0,6539 | 126,4 |
| | `M7_GRU_Overfit_Ablation` (12,4k parámetros) | 0,05175 | 0,0370 | 0,2902 | 48,0 |
| Incremento de brote >1 punto (724 / 99) | `F41_Weather_LogReg` | 0,11551 | 0,2721 | 0,6731 | 119,0 |
| | `GBDT_Disease` | 0,124 | 0,211 | 0,623 | no disponible |
| | `M7_BioKernelNet` | 0,143 | 0,223 | 0,590 | no disponible |
| | `M7_GRU` | 0,130 | 0,133 | 0,385 | no disponible |
| Primer brote de oídio (532 / 12) | Todos los modelos | 0,0238-0,0499 | 0,020-0,027 | 0,39-0,56 | no disponible |

## Requisitos de hardware

- VRAM para inferencia: despreciable. Los checkpoints lineales ocupan 56 bytes en safetensors; las ablaciones, hasta 12.425 parámetros.
- GPU recomendadas: no se requiere GPU. Cualquier CPU moderna es suficiente; incluso una Raspberry Pi o un entorno embebido.
- Cabe en cualquier GPU de consumo y en CPU sin aceleración.
- Opciones de despliegue: carga directa con PyTorch y safetensors. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño (13 parámetros) el cálculo es prácticamente instantáneo.

## Comparativa con modelos similares

| Modelo | Parametros | ROC-AUC (primer brote mildiu) | PR-AUC | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| `F41_Weather_LogReg` (este repo) | 13 | 0,794 | 0,227 | MIT | Hugging Face |
| `M7_BioKernelNet` (este repo) | 263 | 0,654 | 0,152 | MIT | Hugging Face |
| `GBDT_Disease` (este repo) | no disponible | 0,506 | 0,077 | MIT | Hugging Face |
| `M7_GRU_Overfit_Ablation` (este repo) | 12.425 | 0,290 | 0,037 | MIT | Hugging Face |

No se dispone de modelos externos comparables en la información proporcionada. El resto de modelos de la suite Névé del mismo autor (fenología, heladas, microclima con LiDAR, ET0) abordan tareas distintas y no son comparables directamente.

## Limitaciones y advertencias

- No debe usarse para decidir cuándo aplicar o saltar fungicidas. Incluso el modelo lineal ganador sobrepredice positivos (31,5 esperados frente a 20 observados).
- No conoce el historial de inóculo de la parcela ni la cobertura de los tratamientos.
- El oídio (*powdery mildew*) falla en todos los modelos: con 12 detecciones en test, los predictores meteorológicos quedan cerca del azar (PR-AUC 0,020-0,027).
- Las aplicaciones de fungicidas no observadas dominan la varianza en viñedos gestionados, con diferencias de severidad de 2x-3x entre parcelas tratadas y no tratadas en las mismas coordenadas.
- La GRU publicada (`ablation_downy_gru_overfit.safetensors`) está marcada explícitamente como "DO NOT USE" por sobreajuste severo.
- El modelo no procesa texto ni imágenes; no tiene capacidades multilingües ni de lenguaje.
- Licencia MIT: permite uso comercial, pero las advertencias agronómicas del autor siguen aplicando.
- La información disponible no detalla sesgos geográficos más allá de que los datos provienen de 9 regiones italianas.

## Enlaces

- Hugging Face: https://huggingface.co/pgodlews/neve-vine-disease-hazard
- Resultados del benchmark: results/m7_disease_hazard_summary.csv (dentro del repositorio)
- Figura de resumen: assets/m7_disease_hazard_summary.svg (dentro del repositorio)
- Modelo relacionado: https://huggingface.co/pgodlews/neve-frost-dual-height
- Modelo relacionado: https://huggingface.co/pgodlews/neve-vine-phenology
- Modelo relacionado: https://huggingface.co/pgodlews/neve-microclimate-lidar
- Modelo relacionado: https://huggingface.co/pgodlews/neve-evening-frost
- Modelo relacionado: https://huggingface.co/pgodlews/neve-heat-et0-drift
