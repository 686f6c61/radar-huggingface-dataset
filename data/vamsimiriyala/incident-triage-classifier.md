# vamsimiriyala/incident-triage-classifier

## Resumen

Incident Triage Classifier es un modelo de clasificación de texto desarrollado por el usuario vamsimiriyala, orientado a la triaje automático de fragmentos de logs en entornos DevOps y SRE. A diferencia de los modelos basados en redes neuronales, se implementa sobre scikit-learn como un pipeline clásico de TF-IDF (n-gramas de 1 a 2) combinado con una regresión logística regularizada, lo que lo convierte en un artefacto ligero, determinista y de muy bajo coste computacional.

El modelo clasifica cada fragmento de log en una etiqueta combinada `severity::root_cause` con 30 clases posibles y, a continuación, asocia la causa raíz a un runbook de remediación. Se entrenó exclusivamente con datos sintéticos y plantillas generadas, y su versión actual es la 0.1.0. Su relevancia es limitada: se trata de un proyecto demostrativo y educativo, no de una herramienta lista para producción.

El repositorio tiene un tamaño de 0.0 GB, no acumula descargas ni "likes", y el autor lo vincula a un espacio de demostración llamado Incident Triage Copilot. Su interés radica más como ejemplo de pipeline de clasificación de logs que como modelo competitivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TF-IDF (n-gramas 1-2) + regresión logística (scikit-learn) |
| Parametros totales | no disponible (modelo lineal sobre vocabulario TF-IDF; no se publica el número exacto de coeficientes) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (los logs de ejemplo están en inglés) |
| Licencia | MIT |
| Formato de pesos | joblib (`model.joblib`) |

## Arquitectura y entrenamiento

El modelo no emplea una arquitectura transformer ni MoE: es un estimador clásico de scikit-learn. El pipeline extrae características con TF-IDF configurado para n-gramas de 1 y 2, y clasifica con regresión logística (`C=5.0`, con ponderación `balanced` para compensar desbalanceo de clases). La salida es una etiqueta combinada `severity::root_cause` de 30 clases, que después se mapea a un runbook de remediación mediante la clase `TriagePredictor` del proyecto.

El entrenamiento se realizó sobre el dataset sintético `vamsimiriyala/incident-triage-logs`, compuesto por logs plantillados y generados artificialmente. No se documenta el número de tokens, la composición exacta del dataset, ni el uso de RLHF, DPO u otras técnicas de alineación. Tampoco se describe ninguna innovación técnica destacable: el modelo es una aplicación directa de un pipeline estándar de clasificación de texto.

## Capacidades

- Clasificación de fragmentos de logs en 30 clases combinadas de severidad y causa raíz.
- Mapeo de la causa raíz a un runbook de remediación asociado.
- Clasificación rápida y determinista, adecuada para entornos con restricciones de cómputo.
- Uso en pipelines de CI como prueba de humo de tooling de triaje.
- Inferencia mediante `joblib.load` y ejecución de `clf.predict([...])`.
- Integración opcional con el espacio Incident Triage Copilot.
- No soporta generación de texto, razonamiento multi-paso, tool calling, agentes, visión ni audio.

## Casos de uso

- Prueba de humo en CI: el modelo puede ejecutarse en un pipeline de integración continua para verificar que el formato de logs producidos por el sistema sigue siendo compatible con el clasificador. Su tamaño reducido (repo de 0.0 GB) y la licencia MIT lo hacen ideal para este uso.
- Demostración educativa de triaje de logs: sirve para explicar cómo construir un clasificador de incidentes con TF-IDF y regresión logística en un contexto de formación SRE/DevOps.
- Prototipado de tooling de triaje: puede integrarse como primer eslabón en una pipeline de clasificación de incidentes antes de escalar a un modelo más robusto o a un sistema basado en LLM.
- Enrutado inicial de alertas en entornos de laboratorio: asocia cada log a un runbook y a una severidad vacía, permitiendo validar el diseño de la lógica de remediación sin necesidad de un modelo complejo.
- Clasificación offline en entornos sin GPU: al no requerir aceleración hardware, puede ejecutarse en contenedores ligeros, nodos de borde o entornos de desarrollo.
- Evaluación comparativa de pipelines de NLP clásico frente a transformers en tareas de clasificación de logs, usando el dataset sintético como referencia reproducible.

## Benchmarks y rendimiento

Los resultados declarados por el autor (no verificados) son los siguientes:

| Metrica | Valor |
|---|---:|
| n_test | 1002 |
| Accuracy | 1.0000 |
| Macro F1 (triage label) | 1.0000 |
| Macro F1 (severity) | 1.0000 |
| Macro F1 (root cause) | 1.0000 |

Las métricas se reportan sobre el dataset `vamsimiriyala/incident-triage-logs` en el split de test de 1002 ejemplos. El valor de 1.0000 en todas las métricas sugiere que el conjunto de test es altamente similar al de entrenamiento, dado el origen sintético de los datos.

## Requisitos de hardware

- VRAM: no aplicable; el modelo se ejecuta en CPU.
- GPU recomendadas: no aplicable.
- Cabe en cualquier GPU consumer: no aplicable, ya que no utiliza GPU.
- Opciones de despliegue: mediante `joblib.load` en Python y scikit-learn; el proyecto expone además la clase `TriagePredictor` para manejo de etiquetas y búsqueda de runbooks.
- Latencia y throughput: no disponibles explícitamente, si bien al tratarse de una regresión logística sobre TF-IDF la inferencia es muy rápida (orden de milisegundos por muestra en CPU).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| incident-triage-classifier | no disponible (TF-IDF + logreg) | no disponible | MIT | Hugging Face |
| Modelos transformer de clasificación (p. ej. DistilBERT) | ~66M (típico) | 512 tokens | MIT/Apache 2.0 | Hugging Face |
| LLMs generales para triaje de logs (p. ej. Llama, Qwen) | >1B | 4k-32k tokens | variable | Hugging Face |

No se dispone de comparativas cuantitativas con modelos similares en la información proporcionada.

## Limitaciones y advertencias

- Entrenado exclusivamente con logs sintéticos y plantillados; las distribuciones reales de logs en producción quedan fuera de la distribución de entrenamiento.
- Las métricas reportadas de 1.0000 en todas las cifras son coherentes con un dataset sintético muy homogéneo y no garantizan generalización.
- No está pensado para remediación autónoma en producción ni para alertas críticas de seguridad.
- No se especifican sesgos conocidos, pero el modelo puede heredar los del dataset sintético utilizado.
- Riesgo de alucinación: no aplica de la misma forma que en modelos generativos, pero las predicciones sobre logs poco comunes o novedosos pueden ser incorrectas.
- Idiomas soportados no documentados; los ejemplos y el dataset son presumiblemente en inglés.
- Licencia MIT: permite uso comercial y modificación con atribución.
- Se recomienda mantener supervisión humana en cualquier uso operativo y validar sobre telemetría propia antes de adoptarlo.

## Enlaces

- Hugging Face: https://huggingface.co/vamsimiriyala/incident-triage-classifier
- Dataset: https://huggingface.co/datasets/vamsimiriyala/incident-triage-logs
- Espacio de demostración: https://huggingface.co/spaces/vamsimiriyala/incident-triage-copilot
