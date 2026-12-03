# rigel08/worried-doctors-sepsis

## Resumen

Worried Doctors es un modelo de clasificación tabular basado en LightGBM que estima, a partir de datos horarios de unidades de cuidados intensivos (UCI), el riesgo de que un paciente cumpla la definición Sepsis-3 en las siguientes 6 horas, siguiendo la etiqueta `SepsisLabel` del reto PhysioNet/CinC 2019. Lo desarrolla el usuario rigel08 y se distribuye como un booster de LightGBM serializado (`gbm.txt`) con 182 características derivadas de constantes vitales, analíticas y, de forma destacada, patrones temporales de medición.

El modelo se entrenó con 40.336 estancias de UCI procedentes de dos sistemas hospitalarios estadounidenses: desarrollo en el hospital A y validación externa congelada en el hospital B. Alcanza un AUROC de 0,838 (IC 95 %: 0,817-0,859) en el centro de desarrollo y de 0,772 en el centro no visto, lo que lo convierte en un ejemplo poco habitual de validación externa rigurosa en modelos clínicos tabulares.

Su relevancia actual no reside solo en el rendimiento, sino en el hallazgo que da nombre al proyecto: un modelo alimentado únicamente con el momento en que se midieron las analíticas, sin ningún valor fisiológico, iguala a un modelo basado solo en fisiología (AUROC 0,783 frente a 0,785). Esto sugiere que buena parte de la señal de sepsis en estos datos refleja la sospecha clínica del personal, un sesgo que se degrada al trasladar el modelo a otro hospital. Es un modelo de investigación, no un dispositivo médico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gradient boosting de árboles de decisión (LightGBM) |
| Parametros totales | no disponible (no aplica; modelo de árboles) |
| Parametros activos | no aplica |
| Longitud de contexto | no disponible (entrada tabular de 182 características por hora de estancia) |
| Tipos de cuantizacion | no disponible (no aplica a LightGBM en este formato) |
| Idiomas soportados | no disponible (modelo tabular, sin procesamiento de lenguaje) |
| Licencia | physionet-challenge-2019-data-terms (other) |
| Formato de pesos | texto plano de LightGBM (`gbm.txt`), más `variants.json` con umbrales y medianas de imputación |

## Arquitectura y entrenamiento

El modelo es un clasificador binario LightGBM entrenado sobre una tabla horaria construida con la función `build_features()` del repositorio del autor (`src/sepsis/features.py`), que transforma la tabla horaria del PhysioNet 2019 en 182 características. Estas incluyen valores actuales de constantes vitales y analíticas, cambios recientes, horas transcurridas desde la última medición de cada analítica y recuentos de mediciones. La predicción se obtiene llamando a `booster.predict(features)` tras construir las características con el repositorio.

El conjunto de datos comprende 40.336 estancias de UCI de dos sistemas hospitalarios de EE. UU. El desarrollo se realizó en el hospital A y la evaluación se congeló y repitió en el hospital B, sin reentrenamiento. El autor documenta además tres variantes de ablación cuyos umbrales de decisión se incluyen en `variants.json`, junto con las medianas de imputación. No se especifica en la información disponible el número de tokens, la composición detallada del dataset ni si hubo etapas de ajuste fino adicionales, más allá del entrenamiento supervisado estándar de LightGBM.

## Capacidades

- Predicción binaria horaria del riesgo de cumplir Sepsis-3 en las próximas 6 horas.
- Procesamiento de datos tabulares clínicos: constantes vitales, analíticas y marcas temporales de medición.
- Ingeniería de características temporales: valores actuales, deltas recientes, horas desde la última analítica y recuentos de mediciones.
- Umbrales de decisión calibrados para el modelo completo y para tres variantes de ablación.
- Imputación de valores ausentes mediante medianas incluidas en `variants.json`.
- Capacidad de análisis de atribución de importancia de características (el script `example.py` lista las más relevantes).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un clasificador tabular puro.

## Casos de uso

- Investigación en alertas tempranas de sepsis: el modelo sirve como línea base reproducible para comparar nuevas arquitecturas sobre el reto PhysioNet 2019, gracias a sus umbrales publicados y a su validación externa congelada.
- Estudio de sesgos por patrones de medición: las variantes de ablación permiten cuantificar cuánto de la señal predictiva proviene de la sospecha clínica (cuándo se piden analíticas) frente a la fisiología real, un análisis útil para diseñar modelos más robustos entre hospitales.
- Evaluación de generalización entre centros: el resultado congelado en el hospital B (AUROC 0,772) ofrece una referencia realista para estimar la caída de rendimiento al desplegar en un centro nuevo.
- Docencia y formación en IA clínica: el Space interactivo que reproduce estancias de UCI hora a hora permite ilustrar el funcionamiento de un modelo de alerta temprana con datos reales anonimizados.
- Prototipado de pipelines de features clínicas: la función `build_features()` y el esquema de 182 características pueden reutilizarse como base para experimentos con otros clasificadores (XGBoost, regresión logística, redes tabulares).
- Análisis de carga de alarmas: el autor documenta que, en el umbral de utilidad óptima, la alarma está activa en torno a una cuarta parte de las horas-paciente en el hospital A, dato útil para estudios de fatiga de alarmas antes de cualquier pilotaje.

## Benchmarks y rendimiento

| Metrica | Hospital A (desarrollo) | Hospital B (externo, congelado) |
|---|---|---|
| AUROC | 0,838 (IC 95 %: 0,817-0,859) | 0,772 |
| AUROC, modelo solo con patrones de medición (sin valores) | 0,783 | no disponible |
| AUROC, modelo solo con fisiología | 0,785 | no disponible |

No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de lenguaje, al no tratarse de un modelo de lenguaje.

## Requisitos de hardware

- Inferencia en CPU: LightGBM con 182 características y un único booster es extremadamente ligero; cabe holgadamente en cualquier máquina de desarrollo convencional.
- VRAM estimada: no aplica; no requiere GPU para inferencia en producción a escala moderada.
- GPU recomendadas: no aplica. Cualquier GPU es innecesaria para este modelo; el cuello de botella está en la construcción de características, no en el modelo.
- Cabe en GPU de consumo: sí, aunque no es necesario; también funciona en CPU sin problemas.
- Opciones de despliegue: librería `lightgbm` de Python (carga directa de `gbm.txt`), integración en servicios REST propios, o exportación a otros runtimes de árboles. No aplica vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada; por la naturaleza del modelo, se espera latencia de milisegundos por predicción en CPU.

## Comparativa con modelos similares

| Modelo | Tipo | Datos de entrenamiento | AUROC reportado | Validación externa | Licencia |
|---|---|---|---|---|---|
| Worried Doctors (rigel08) | LightGBM tabular | 40.336 estancias, 2 hospitales EE. UU. | 0,838 (A) / 0,772 (B) | Sí, congelada en hospital B | physionet-challenge-2019-data-terms |
| Modelos participantes en PhysioNet/CinC 2019 | Mayoritariamente gradient boosting y redes recurrentes | Conjunto público del reto | No disponible en la información proporcionada | No disponible | Según cada participante |
| Alternativas genéricas de boosting (XGBoost, CatBoost) sobre las mismas features | Gradient boosting | Depende del experimento | No disponible | No disponible | Según implementación |

No se dispone en la información proporcionada de una comparativa numérica con modelos concretos de la misma categoría; la comparación con los participantes del reto PhysioNet 2019 requeriría consultar sus publicaciones originales.

## Limitaciones y advertencias

- Modelo de investigación, no dispositivo médico: entrenado y evaluado únicamente con datos retrospectivos públicos; no debe usarse para diagnóstico ni para decisiones de tratamiento.
- La etiqueta depende de que los clínicos pidan cultivos y antibióticos, de modo que el modelo aprende en parte la sospecha clínica y no solo la fisiología; esto explica la caída de AUROC al pasar al hospital B.
- Dependencia de patrones de registro: al apoyarse en cuándo se miden las analíticas, puede fallar de forma silenciosa en centros donde la sepsis se reconoce menos o se documenta de otra manera.
- Carga de alarmas elevada: en el umbral de utilidad óptima, la alarma está activa en torno a una cuarta parte de las horas-paciente en el hospital A; no está listo para su uso en planta.
- Datos retrospectivos de dos sistemas hospitalarios estadounidenses; la generalización a otros países, sistemas sanitarios o poblaciones pediátricas no está evaluada.
- Licencia sujeta a los términos de datos del PhysioNet Challenge 2019, lo que impone restricciones de uso y redistribución; conviene revisar dichos términos antes de cualquier uso, incluido el comercial.
- No se documentan en la información disponible análisis específicos de sesgos por subgrupos demográficos (edad, sexo, etnia), un aspecto crítico en modelos clínicos.
- Riesgo de alucinación no aplica en el sentido de modelos generativos, pero sí existe riesgo de falsos positivos y falsos negativos con consecuencias clínicas si se interpretara la salida como diagnóstico.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rigel08/worried-doctors-sepsis
- Demo interactiva (Space): https://huggingface.co/spaces/rigel08/worried-doctors-sepsis
- Código en GitHub: https://github.com/rigel08/sepsis-early-warning
- Artículo (PDF, 7 páginas): https://github.com/rigel08/sepsis-early-warning/blob/main/paper/worried_doctors.pdf
- Términos de licencia (PhysioNet Challenge 2019): https://physionet.org/content/challenge-2019/
- Portafolio del autor: https://rigel08.github.io/portfolio-site/
- Perfil de GitHub del autor: https://github.com/rigel08
- Todos los modelos y demos del autor: https://huggingface.co/rigel08
