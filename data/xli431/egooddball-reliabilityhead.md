# xli431/EgoOddball-ReliabilityHead

## Resumen

EgoOddball-ReliabilityHead es un componente auxiliar de código abierto (implementado en NumPy) desarrollado por el usuario xli431 en el marco del proyecto EgoOddball, un estudio sobre detección temprana de fallos en robótica asistida por egocentrismo. No es una red neuronal generativa ni un modelo de lenguaje: es una cabeza de fiabilidad (reliability head) que decide qué predicciones de trayectoria de muñeca (wrist forecasts) deben conservarse o descartarse en un evaluador offline, combinando señales de calidad de imagen, error latente de predicciones previas y retroalimentación retrasada.

El componente acompaña a EgoOddball-WristPredictor y reutiliza cuatro clasificadores logísticos entrenados y dos estrategias de control para producir, para cada forecast, un peso de ranking, un radio en unidades nativas de muñeca y una decisión de aceptación o abstención (selective prediction / risk-coverage). Se evalúa sobre 232 forecasts de dos grabaciones retenidas del dataset HoloAssist, comparando seis estrategias en la misma muestra.

Su relevancia radica en abordar un problema práctico poco cubierto: cómo filtrar predicciones de movimiento poco fiables cuando la verdad de referencia llega con retraso y la latencia de retroalimentación (100 ms) es crítica en robótica. El autor documenta de forma transparente que no encuentra una ventaja consistente de la sorpresa latente frente a la línea base basada en historial, lo que convierte al repositorio en una referencia metodológica más que en un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabeza logística (regresión logística) sobre características estandarizadas; 4 cabezas entrenadas y 2 controles no aprendidos |
| Parametros totales | No disponible (el repositorio ocupa 0,0 GB; no se reporta número de parámetros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de clasificación por ventana; requiere 24 frames pasados en rejilla de 16 Hz para el extractor de características acompañante) |
| Tipos de cuantizacion | No aplica (implementación NumPy en coma flotante) |
| Idiomas soportados | Inglés (documentación y metadatos; el modelo no procesa texto) |
| Licencia | No disponible |
| Formato de pesos | No disponible (archivos Python + NumPy; el README menciona `config.json` y `verification.json`, pero no hay pesos en safetensors ni GGUF) |

## Arquitectura y entrenamiento

EgoOddball-ReliabilityHead no es una red profunda: es un conjunto de cuatro cabezas de regresión logística sobre características estandarizadas, más dos estrategias de control (una escala constante y una acumulación temporal de los logits de la cabeza KL). Las características de entrada (seis columnas) son: log1p de la varianza del laplaciano en escala de grises, media y desviación estándar en gris divididas por 255, diferencia absoluta media RGB entre el último y el primer frame de contexto dividida por 255, retardo máximo de muestreo en segundos y antigüedad del último frame en segundos. Además, cada estrategia recibe el RMSE latente de la predicción emitida 0,5 s antes y el historial de errores euclídeos de forecasts previos (con NaN para referencias no disponibles).

El entrenamiento de las cuatro cabezas se realizó con 124 ventanas válidas de dos sesiones de desarrollo, con el objetivo binario de que el error de punto final fuera igual o inferior a la mediana de desarrollo. Otras dos sesiones se reservaron para calibración, con 93 puntuaciones normalizadas por estrategia. El acceso a la verdad de referencia se retrasa 0,5 s de horizonte de predicción más un supuesto de 0,1 s de latencia de retroalimentación, de modo que en la fila i solo pueden influir los errores hasta i−2. La evaluación se hizo sobre 232 forecasts (194 puntuables) de dos grabaciones retenidas de HoloAssist; no se reporta uso de RLHF, DPO ni entrenamiento con datos de texto.

## Capacidades

- Decisión de aceptación/abstención por forecast, con peso de ranking y radio en unidades nativas de muñeca.
- Estimación de fiabilidad basada en calidad de imagen, edad del frame, retardo de muestreo, error latente y historial de errores.
- Replay de seis estrategias (constant, base, raw, kl, accumulation, reset) sobre la misma secuencia de forecasts.
- Gestión explícita de referencias ausentes (NaN) y de retroalimentación retrasada.
- Integración con el extractor de características del modelo acompañante WristPredictor (método `Extractor.cues`).
- Ejecución en CPU con dependencias mínimas (`numpy>=1.22`).
- No soporta generación de texto, visión general, tool calling, agentes, razonamiento multilingüe ni otras capacidades de LLM; su etiqueta `pipeline: robotics` describe su dominio, no una capacidad generativa.

## Casos de uso

- Filtrado offline de predicciones de trayectoria de muñeca: en un pipeline de evaluación de robótica, la cabeza acepta o descarta forecasts antes de alimentar métricas de error, evitando que predicciones poco fiables contaminen las estadísticas.
- Análisis de riesgo-cobertura (risk-coverage) en investigación: permite trazar curvas de cobertura frente a error para comparar estrategias de selección y priorizar variantes de extractores o predictores.
- Auditoría de sistemas de detección temprana de fallos: el modelo documenta cómo decidir qué predicciones conservar cuando la verdad de referencia llega con retraso, útil para calibrar umbrales en evaluaciones de seguridad.
- Integración con WristPredictor en estudios de egocentrismo: combinado con el extractor de características (24 frames a 16 Hz), sirve como módulo de post-procesado en experimentos de forecast de muñeca.
- Reproducción de resultados de investigación: el repositorio incluye el replay y las 1.392 decisiones de aceptación archivadas, lo que facilita replicar las métricas del paper EgoOddball.
- Docencia y formación en predicción selectiva: el código NumPy, pequeño y autocontenido, es un ejemplo didáctico de cómo combinar incertidumbre, calidad de señal e historial en un clasificador logístico.
- Prototipado en CPU sin GPU: al no requerir aceleradores, permite validar umbrales y políticas de abstención en portátiles o entornos de evaluación ligeros.

## Benchmarks y rendimiento

| Estrategia | Método | Aceptados | Área riesgo-cobertura (↓) |
|---|---|---:|---:|
| constant | Escala constante | 11,6 % | 0,07600 |
| base | Calidad, edad e historial de error disponible | 62,1 % | 0,07594 |
| raw | Base + residuo latente | 65,5 % | 0,07741 |
| kl | Base + sorpresa de actualización gaussiana | 59,5 % | 0,07641 |
| accumulation | Acumulación temporal de logits de la cabeza KL | 53,9 % | 0,07440 |
| reset | Sorpresa con reinicio de creencia en cada actualización | 66,4 % | 0,07303 |

El área se calcula sobre las ventanas puntuables (194 de 232), mientras que la aceptación usa todos los forecasts. El export reprodujo las 1.392 decisiones de aceptación archivadas en las seis estrategias con el plazo de procesamiento desactivado. El estudio concluye que no hay ventaja consistente de la sorpresa latente sobre la línea base de historial más simple. No se han publicado otros benchmarks (MMLU, HumanEval, GSM8K, etc.) al no tratarse de un modelo de propósito general.

## Requisitos de hardware

- Inferencia en CPU exclusivamente: depende solo de `numpy>=1.22`; no requiere GPU para el replay ni para la cabeza logística.
- VRAM estimada para inferencia: no aplica (el repositorio ocupa 0,0 GB y no contiene pesos en formatos de red neuronal).
- GPU recomendadas: no disponibles; el componente no se acelera con GPU. El extractor de características acompañante (WristPredictor) procesa 24 frames RGB a 16 Hz y puede necesitar aceleración, pero no se detalla su requisito de VRAM.
- ¿Cabe en GPU de consumo? No aplica para la cabeza; el pipeline RGB completo del estudio superó el plazo de 100 ms, según el propio autor.
- Opciones de despliegue: ejecución directa con Python y NumPy (`python reliability_head.py`), notebook de preview en CPU y apertura en Colab. No hay soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles para la cabeza; el autor señala que el pipeline RGB original no cumplió el plazo de 100 ms, y que el replay asume verdad retrasada y excluye plazos de procesamiento.

## Comparativa con modelos similares

| Modelo | Naturaleza | Parámetros | Contexto | Tipos de cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| EgoOddball-ReliabilityHead | Cabeza logística de selección/abstención (NumPy) | No disponible | No aplica | No aplica | No disponible | Hugging Face (repo público) |
| EgoOddball-WristPredictor | Predictor de trayectoria de muñeca (modelo acompañante) | No disponible | 24 frames pasados a 16 Hz | No disponible | No disponible | Hugging Face |
| V-JEPA 2 | Modelo de representación de vídeo (citado como base) | No disponible | No disponible | No disponible | No disponible | Hugging Face |
| HoloAssist | Dataset de referencia egocéntrica | No aplica | No aplica | No aplica | No disponible | Sitio del proyecto |

No se han identificado disponibles otros componentes con la misma tarea exacta (cabeza de fiabilidad para forecasts de muñeca con retroalimentación retrasada); la comparación directa se limita a los elementos del propio proyecto EgoOddball.

## Limitaciones y advertencias

- El propio autor declara que no hay una ventaja consistente de la sorpresa latente sobre la línea base de historial, y que los efectos variaron entre grabaciones; las áreas reportadas son descriptivas.
- Evaluación muy limitada: 232 forecasts de solo dos grabaciones retenidas (194 puntuables), procedentes de HoloAssist; no hay garantía de cobertura en otros entornos.
- Replay offline: asume verdad retrasada (0,5 s de horizonte + 0,1 s de latencia supuesta) y excluye plazos de procesamiento, por lo que no puede certificar una predicción en vivo.
- El pipeline RGB original del estudio incumplió el plazo de 100 ms, lo que limita su uso en lazo cerrado sin rediseño.
- Dependencia de referencias no disponibles (NaN) y de una disciplina estricta de ventanas (intervalo fijo de 0,5 s, 24 frames a 16 Hz según el extractor).
- Licencia no disponible: no se puede confirmar el uso comercial ni la redistribución; en producción habría que contactar al autor.
- No contiene RGB, identificadores de participantes ni trayectorias crudas de muñeca, pero sí 93 puntuaciones de calibración normalizadas y 1.392 decisiones archivadas, lo que permite cierta verificación.
- No es un modelo de lenguaje: no tiene capacidades generativas, multilingües ni de tool calling; su etiqueta de idioma `en` solo describe la documentación.
- Los seis métodos son clasificadores lineales ligeros; no se reportan análisis de sesgo ni de robustez ante cambios de dominio (otros participantes, cámaras o entornos).

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/xli431/EgoOddball-ReliabilityHead
- Modelo acompañante WristPredictor: https://huggingface.co/xli431/EgoOddball-WristPredictor
- Extractor de características: https://huggingface.co/xli431/EgoOddball-WristPredictor/blob/main/extract.py
- Paper (arXiv): https://arxiv.org/abs/2611.38981
- Notebook de preview en CPU: https://huggingface.co/spaces/xli431/Robot-Model-Finder/blob/main/EgoOddball-ReliabilityHead.ipynb
- Abrir en Colab: https://colab.research.google.com/#fileId=https://huggingface.co/spaces/xli431/Robot-Model-Finder/blob/main/EgoOddball-ReliabilityHead.ipynb
- Espacio comparativo de modelos: https://huggingface.co/spaces/xli431/Robot-Model-Finder
- Colección de modelos relacionados: https://huggingface.co/collections/xli431/motion-forecasting-and-reliability
- Dataset HoloAssist: https://holoassist.github.io/
- Archivos de verificación y configuración: `verification.json` y `config.json` en el repositorio de Hugging Face
