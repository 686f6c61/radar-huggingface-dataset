# SafaaYaseer/rafeed-hypo-warning

## Resumen

Rafeed low-glucose warning es un modelo de clasificacion tabular desarrollado por SafaaYaseer que predice si la glucosa caera por debajo de 70 mg/dL en los proximos 30 minutos a partir de lecturas de monitorizacion continua de glucosa (CGM). Utiliza unicamente la ultima hora de lecturas CGM, transformadas en 13 caracteristicas derivadas (glucosa actual, cambios a 5, 15, 30 y 60 minutos, aceleracion, media, desviacion tipica, minimo, maximo y codificacion ciclica de la hora), y devuelve una alerta interpretable con el mensaje operativo de "medir ahora y preparar 15 g de azucar rapido", sin sugerir nunca dosis de insulina.

El modelo principal esta implementado con XGBoost (libreria `xgboost`), aunque el repositorio incluye tambien una version alternativa basada en Transformer con self-attention sobre las 13 lecturas crudas. El caso de uso es la prediccion temprana de hipoglucemia en pacientes con diabetes, un problema de clasificacion extremadamente desbalanceado (1,9 % de eventos positivos) donde la metrica relevante es el PR-AUC mas que el ROC-AUC. La relevancia actual radica en su caracter explicativo: incluye analisis SHAP y compara explicitamente con reglas clinicas y modelos clasicos, lo que facilita la auditoria de un sistema de salud.

El autor lo presenta como un prototipo de investigacion, no como un dispositivo medico, y advierte que los datos de entrenamiento provienen mayoritariamente de personas sin diabetes, por lo que requiere revalidacion en pacientes tratados con insulina antes de cualquier uso real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XGBoost (gradient boosting sobre arboles de decision); version alternativa Transformer con self-attention |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; usa ventana fija de 60 minutos de lecturas CGM (13 caracteristicas) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (etiqueta `lang: en`); salida de alerta en ingles |
| Licencia | MIT |
| Formato de pesos | no disponible (repo de 0.0 GB; se mencionan artefactos `rafeed_hypo_transformer.keras`, `hypo_transformer.json`, `hypo_shap_beeswarm.png` y `rafeed_hypo_features.csv`) |

## Arquitectura y entrenamiento

El modelo principal es un clasificador XGBoost que opera sobre 13 caracteristicas tabulares extraidas de una ventana de 60 minutos de lecturas CGM: glucosa actual `g`, cambios a 5, 15, 30 y 60 minutos, aceleracion, media de 60 minutos, desviacion tipica, minimo, maximo, hora del dia codificada como seno y coseno, y un indicador de noche. Esta representacion de ingenieria de caracteristicas explicita compite con una variante Transformer (`rafeed_hypo_transformer.keras`) que aplica self-attention directamente sobre las 13 lecturas crudas, evaluada con las mismas personas y particiones; el autor mantiene XGBoost como modelo principal porque su PR-AUC es ligeramente superior, metrica mas fiable dado el desbalance extremo.

El entrenamiento se evalua mediante GroupKFold por persona en 5 particiones, con 228 personas, 109.712 momentos temporales y una prevalencia positiva del 1,9 %. Los intervalos de confianza se obtienen por bootstrap a nivel de persona. Los datos provienen del dataset `SafaaYaseer/rafeed-glucose-data` y, segun el codigo publicado, de la cohorte `CRUISEResearchGroup/CGM-JEPA-Pretraining` (`cgm_initial_cohort.csv`). No se detallan hiperparametros, numero de arboles ni procesos de ajuste fino con RLHF/DPO (no aplicables a este tipo de modelo). El repositorio incluye scripts reproducibles (`src/s01_prepare.py`, `src/s03_hypo_cgm.py`, `src/s08_transformer_hypo.py`) y un analisis SHAP en `hypo_shap_beeswarm.png`.

## Capacidades

- Clasificacion binaria tabular: predice si la glucosa caera por debajo de 70 mg/dL en los proximos 30 minutos.
- Ingenieria de caracteristicas sobre series temporales CGM: cambios a multiples horizontes (5, 15, 30, 60 min), aceleracion y estadisticos de ventana de 60 minutos.
- Codificacion ciclica de la hora del dia y deteccion de franja nocturna.
- Explicabilidad mediante analisis SHAP (importancia de caracteristicas por observacion).
- Version alternativa Transformer con self-attention sobre lecturas crudas (modelo secundario de comparacion).
- Generacion de alerta interpretable orientada a accion clinica ("medir ahora y preparar 15 g de azucar rapido").
- No soporta tool calling, agentes, vision, audio, razonamiento multi-paso ni generacion de texto libre.
- Idioma: ingles en la documentacion y mensajes del autor; no hay capacidades multilingues declaradas.

## Casos de uso

- Alertas de hipoglucemia en aplicaciones de paciente con diabetes: el modelo recibe la ultima hora de lecturas CGM y emite una alerta de 30 minutos de antelacion para que el usuario mida y consuma azucar rapido, evitando episodios severos.
- Sistemas de soporte a decisiones clinicas en consulta: los valores SHAP permiten al clinico explicar por que el sistema ha generado una alerta concreta (por ejemplo, por caida acelerada en los ultimos 15 minutos).
- Investigacion en prediccion temprana de hipoglucemia: la tabla comparativa con reglas clinicas (ROC-AUC 0,896), regresion logistica (0,938) y random forest (0,940) sirve como linea base reproducible para nuevos modelos.
- Disparo de tendencia a bajo nivel en sistemas de ingest esta es: la arquitectura tabular con 13 caracteristicas es ligera y puede ejecutarse en dispositivos con recursos limitados (telefonos, gateways de sensores).
- Priorizacion de revisiones asincronicas en estudios de cohorte: dado el PR-AUC de 0,359 y el ratio de 10-12 alertas por hipoglucemia real al 90 % de recall, el modelo es util para filtrar y priorizar cortes de datos en analisis retrospectivos mas que para decisiones automaticas.
- Auditoria de sesgo y equidad en modelos CGM: el particionado GroupKFold por persona y los intervalos de confianza por bootstrap facilitan evaluar el comportamiento por subgrupo en datos de diabetes.
- Prototipado de sensores y wearables: la version Transformer sobre lecturas crudas permite explorar modelos end-to-end sin ingenieria manual de caracteristicas antes de entrenar con datos pacientes.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados; `verified: false`) sobre el dataset `SafaaYaseer/rafeed-glucose-data`, con GroupKFold por persona en 5 particiones (228 personas, 109.712 momentos, 1,9 % positivos):

| Modelo | ROC-AUC | PR-AUC |
|---|---|---|
| Regla clinica de tendencia | 0,896 | 0,165 |
| Regresion logistica | 0,938 | 0,279 |
| Random forest | 0,940 | 0,365 |
| XGBoost (modelo principal) | 0,937 | 0,359 |
| Transformer (self-attention) | 0,940 | 0,342 |

Nota: al umbral orientado a 90 % de recall se generan aproximadamente 10-12 alertas por cada hipoglucemia real, por lo que la alerta se interpreta como "medir ahora" y no como "tratar ahora". Los intervalos de confianza se calculan por bootstrap a nivel de persona.

## Requisitos de hardware

- XGBoost sobre 13 caracteristicas tabulares: requiere CPU o GPU muy basicas; no se dispone de medida de VRAM en la informacion proporcionada (no disponible).
- Hipotesis razonable por tamano y ciencia del modelo: ejecutable en CPUs de portatil o en microcontroladores/gateways de sensores; no es necesario GPU dedicada.
- El modelo Transformer alternativo (`.keras`) tambien es pequeno en la ventana de entrada (13 lecturas), pero no se publica numero de parametros ni VRAM estimada (no disponible).
- GPU recomendadas: no disponible; por la naturaleza del modelo no se requieren A100, H100 ni RTX 4090.
- Opciones de despliegue: Python con `xgboost` y `keras` (segun el codigo publicado); los scripts `src/s01_prepare.py`, `src/s03_hypo_cgm.py` y `src/s08_transformer_hypo.py` permiten reproduccion local. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles.
- Tamano del repositorio: 0.0 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | ROC-AUC / PR-AUC | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| XGBoost Rafeed (este modelo) | no disponible | Ventana fija de 60 min CGM (13 caracteristicas) | 0,937 / 0,359 | MIT | Hugging Face (`SafaaYaseer/rafeed-hypo-warning`) |
| Regresion logistica (baseline del autor) | no disponible | 13 caracteristicas | 0,938 / 0,279 | no disponible | Referencia interna de la model card |
| Random forest (baseline del autor) | no disponible | 13 caracteristicas | 0,940 / 0,365 | no disponible | Referencia interna de la model card |
| Transformer Rafeed (self-attention) | no disponible | 13 lecturas crudas | 0,940 / 0,342 | MIT | Incluido en el mismo repositorio |
| Regla clinica de tendencia | no aplica | 60 min | 0,896 / 0,165 | no disponible | Referencia interna de la model card |

No se han identificado en la informacion proporcionada modelos externos comparables publicados especificamente para prediccion de hipoglucemia a 30 minutos sobre CGM; la comparativa disponible se limita a los baselines del propio autor.

## Limitaciones y advertencias

- Los datos CGM provienen mayoritariamente de personas sin diabetes; el modelo exige revalidacion en pacientes tratados con insulina antes de cualquier uso real.
- Es un prototipo de investigacion, no un dispositivo medico; no esta destinado a diagnostico ni a decision clinica autonoma.
- Las metricas publicadas estan marcadas como no verificadas (`verified: false`).
- El PR-AUC de 0,359 refleja el desbalance extremo (1,9 % de positivos); al umbral de 90 % de recall se generan 10-12 alertas por cada hipoglucemia real, lo que implica una tasa de falsos positivos elevada si se interpreta como orden de tratamiento.
- No sugiere dosis de insulina en ningun caso; la alerta solo indica medir y preparar azucar rapido.
- Sesgos conocidos: no se publica analisis por subgrupo (edad, tipo de diabetes, dispositivo CGM), por lo que no puede descartarse sesgo de cohorte.
- Limitaciones de contexto: solo maneja 60 minutos de lecturas; no incorpora historial largo, eventos de comida, actividad fisica ni dosis de insulina.
- Idioma: documentacion y etiquetas en ingles; no hay soporte multilingue declarado.
- Licencia MIT: permite uso comercial, pero la advertencia clinica del autor debe respetarse en produccion; cualquier despliegue real requiere validacion regulatoria adicional.
- No se publican hiperparametros ni pesos en formatos estandar (safetensors/GGUF); el artefacto principal es codigo reproducible a partir de los scripts del repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SafaaYaseer/rafeed-hypo-warning
- Dataset de entrenamiento: https://huggingface.co/datasets/SafaaYaseer/rafeed-glucose-data
- Cohorte CGM de origen (CRUISEResearchGroup/CGM-JEPA-Pretraining): https://huggingface.co/datasets/CRUISEResearchGroup/CGM-JEPA-Pretraining
- Artefactos internos citados en la model card: `rafeed_hypo_features.csv`, `hypo_transformer.json`, `rafeed_hypo_transformer.keras`, `hypo_shap_beeswarm.png`
- Scripts de codigo citados: `src/s01_prepare.py`, `src/s03_hypo_cgm.py`, `src/s08_transformer_hypo.py`
- Repositorio GitHub o paper asociado: no disponible en la informacion proporcionada
