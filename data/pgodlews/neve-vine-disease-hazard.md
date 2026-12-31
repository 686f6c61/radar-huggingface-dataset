# pgodlews/neve-vine-disease-hazard

## Resumen

`pgodlews/neve-vine-disease-hazard` es un repositorio de checkpoints de clasificación tabular orientado a la predicción de riesgo de enfermedades fúngicas en viñedos (mildiu velloso y oídio), publicado por el autor `pgodlews` bajo el marco del estudio CREA MIRA v2. No es un modelo de lenguaje: se trata de un conjunto de modelos tabulares muy pequeños (desde 14 parámetros hasta 12.425) entrenados sobre registros reales de inspección de campo en viñedos italianos, con el objetivo de estimar la probabilidad de primera aparición de mildiu velloso y de aumento de brote en la siguiente visita. El estudio se apoya en 2.376 inspecciones reales de técnicos en 70 viñedos de 9 regiones italianas entre 2020 y 2025.

Su relevancia no radica en el rendimiento bruto, sino en su valor como estudio de resultados negativos en ciencia abierta: el autor publica tanto la línea base lineal recomendada (14 parámetros) como las ablaciones neuronales fallidas (una red biológica de kernel de 263 parámetros y una GRU de 21 días con 12.425 parámetros que sobreajusta y colapsa fuera de región). El hallazgo principal es que, con solo 40 eventos reales de primera aparición en entrenamiento y con un fuerte factor de confusión por fungicidas no observados, los modelos no lineales no superan a una regresión logística simple.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Regresión logística lineal (checkpoints recomendados); ablaciones: red de kernel biológico y GRU de 21 días |
| Parametros totales | 14 (checkpoints lineales), 263 (ablaciones biokernel), 12.425 (ablación GRU) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada tabular: 21 días de clima con 11 canales + 6 características de huésped) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo tabular, sin capacidades lingüísticas) |
| Licencia | cc-by-4.0 (código independiente bajo MIT) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Los checkpoints recomendados son regresiones logísticas lineales de muy baja dimensión (13 parámetros más sesgo, 56 bytes en safetensors) que operan sobre 21 días de variables meteorológicas diarias (11 canales) combinadas con 6 características de huésped. Las ablaciones incluyen una red de kernel biológico de 263 parámetros y una GRU de 21 días con 12.425 parámetros. El entrenamiento se realizó estrictamente sobre visitas de 2020–2023 (813 visitas de inicio con 40 positivos; 1.308 visitas de aumento de brote con 174 positivos) y la evaluación se hizo sobre viñedos de 2024–2025 disjuntos por región (427 visitas con 20 eventos de inicio; 724 con 99 de aumento).

El estudio destaca dos factores que explican el bajo rendimiento de los modelos no lineales: solo 40 eventos reales de primera aparición en entrenamiento y la presencia de pulverizaciones fungicidas no observadas, que generan diferencias de severidad de 2× a 3× entre parcelas centinela tratadas y no tratadas situadas en las mismas coordenadas GPS. No se reporta uso de RLHF, DPO ni técnicas de ajuste por preferencias; se trata de aprendizaje supervisado tabular clásico.

## Capacidades

- Clasificación tabular binaria de riesgo de primera aparición de mildiu velloso y de aumento de brote en la siguiente visita.
- Entrada multimodal tabular: series temporales meteorológicas de 21 días (11 canales) más 6 características de huésped.
- Inferencia probabilística con salida `p_event` por muestra.
- Evaluación con métricas de calibración (Brier) y discriminación (ROC-AUC, PR-AUC).
- No dispone de generación de texto, razonamiento lingüístico, código, visión, tool calling, agentes ni capacidades multilingües.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Investigación agronómica reproducible: servir como línea base lineal de referencia en estudios de predicción de mildiu velloso con datos de campo escasos, permitiendo comparar nuevos modelos contra un baseline abierto y calibrado.
- Auditoría de modelos agrotecnológicos: el repositorio permite contrastar promesas comerciales de predicción con deep learning frente a un baseline lineal de 14 parámetros, útil para evaluar proveedores.
- Diseño de experimentos de recogida de datos: los resultados negativos publicados orientan sobre el número mínimo de eventos positivos necesarios y la importancia de registrar tratamientos fungicidas para evitar confusión.
- Docencia y formación en ciencia abierta: ejemplo práctico de publicación de resultados negativos y de ablaciones fallidas con pesos y métricas reproducibles.
- Validación de pipelines tabulares: los checkpoints safetensors de 56 bytes permiten probar infraestructura de carga, versionado y evaluación con modelos triviales antes de escalar.
- Análisis de sensibilidad meteorológica: la estructura de 21 días × 11 canales permite estudiar qué variables climáticas contribuyen al riesgo en una región concreta, siempre con fines de investigación y no de decisión de tratamiento.

## Benchmarks y rendimiento

Evaluación sobre 2024–2025 con partición disjunta por región:

| Tarea (n / positivos) | Modelo | Brier | PR-AUC | ROC-AUC |
|---|---|---:|---:|---:|
| Primera aparición de mildiu velloso (427 / 20) | `F41_Host_Only_LogReg` (sin clima) | 0,04498 | 0,0778 | 0,5733 |
| | `F41_Weather_LogReg` (13 parámetros) | 0,04273 | 0,2267 | 0,7941 |
| | `GBDT_Disease` | 0,04705 | 0,0773 | 0,5061 |
| | `M7_BioKernelNet` (263 parámetros) | 0,10830 | 0,1515 | 0,6539 |
| | `M7_GRU_Overfit_Ablation` (12,4k parámetros) | 0,05175 | 0,0370 | 0,2902 |
| Aumento de brote en siguiente visita >1 punto (724 / 99) | `F41_Weather_LogReg` | 0,11551 | 0,2721 | 0,6731 |
| | `GBDT_Disease` | 0,124 | 0,211 | 0,623 |
| | `M7_BioKernelNet` | 0,143 | 0,223 | 0,590 |
| | `M7_GRU` | 0,130 | 0,133 | 0,385 |
| Primera aparición de oídio (532 / 12) | Todos los modelos | 0,0238–0,0499 | 0,020–0,027 | 0,39–0,56 |

El intervalo de confianza bootstrap por estación al 95 % para ROC-AUC en primera aparición de mildiu velloso es [0,683; 0,885]. La mejora de Brier frente al baseline de huésped sin clima (0,0427 frente a 0,0450) tiene un IC al 95 % de [−0,0092; +0,0045], que incluye el cero.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 MB; los checkpoints lineales ocupan 56 bytes en safetensors y las ablaciones apenas unos kilobytes.
- GPU recomendadas: cualquiera; el modelo puede ejecutarse íntegramente en CPU.
- Cabe en cualquier GPU consumer y en microcontroladores; no requiere aceleración.
- Opciones de despliegue: PyTorch con el módulo `modeling_disease_hazard.py` del repositorio; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI por tratarse de un modelo tabular.
- Latencia y throughput: no disponibles; por el tamaño (14 a 12.425 parámetros) la inferencia es prácticamente instantánea en CPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | ROC-AUC (primera aparición mildiu) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `F41_Weather_LogReg` (este repo) | 14 | 21 días × 11 canales + 6 de huésped | 0,794 | CC-BY-4.0 | Hugging Face |
| `M7_BioKernelNet` (este repo) | 263 | Igual | 0,654 | CC-BY-4.0 | Hugging Face |
| `M7_GRU_Overfit_Ablation` (este repo) | 12.425 | Igual | 0,290 | CC-BY-4.0 | Hugging Face |
| `GBDT_Disease` (este repo) | no disponible | Igual | 0,506 | CC-BY-4.0 | Hugging Face |

No se dispone de modelos externos comparables documentados en la información proporcionada; las alternativas listadas pertenecen al mismo estudio y se incluyen para ilustrar la jerarquía de rendimiento.

## Limitaciones y advertencias

- El propio autor advierte explícitamente de que el modelo nunca debe usarse para decidir cuándo pulverizar o cuándo omitir fungicidas.
- El checkpoint `ablation_downy_gru_overfit.safetensors` está marcado como resultado negativo y no debe utilizarse: obtiene 0,72 de AUC en muestra pero colapsa a 0,290 fuera de región.
- Solo hay 20 eventos de primera aparición en el conjunto de prueba, lo que produce intervalos de confianza amplios y una mejora de Brier no significativa frente al baseline sin clima.
- La pulverización fungicida no observada introduce confusión de 2× a 3× en severidad entre parcelas tratadas y no tratadas, lo que limita la validez causal de las predicciones.
- El rendimiento en oídio es cercano al azar (ROC-AUC entre 0,39 y 0,56).
- La generalización fuera de regiones italianas y fuera del periodo 2020–2025 no está validada.
- No hay capacidades lingüísticas ni multilingües; el modelo no procesa texto.
- La licencia CC-BY-4.0 permite uso comercial con atribución, pero el código independiente se distribuye bajo MIT; debe verificarse la compatibilidad en despliegues derivados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/pgodlews/neve-vine-disease-hazard
- Resultados completos del benchmark: https://huggingface.co/pgodlews/neve-vine-disease-hazard/blob/main/results/m7_disease_hazard_summary.csv
- Código de modelado independiente: https://huggingface.co/pgodlews/neve-vine-disease-hazard/blob/main/modeling_disease_hazard.py
- Configuración: https://huggingface.co/pgodlews/neve-vine-disease-hazard/blob/main/config.json
- Resumen gráfico del estudio: https://huggingface.co/pgodlews/neve-vine-disease-hazard/blob/main/assets/m7_disease_hazard_summary.svg
