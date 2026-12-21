# VibeHash/laya-clinc150

## Resumen

laya-clinc150 es un ajuste fino (fine-tune) del modelo Laya de convaiinnovations, desarrollado por VibeHash, especializado en clasificación de intenciones con detección de consultas fuera de dominio (out-of-scope). Clasifica peticiones de un asistente de voz en las 150 intenciones del conjunto CLINC150 (banca, viajes, cocina, trabajo, small talk, etc.) y devuelve "none of these" cuando la petición no encaja en ninguna. El modelo tiene 421.293.830 parámetros y está entrenado únicamente para inglés.

Su relevancia radica en que combina una precisión razonable en dominio (95,04% de accuracy in-scope) con una calibración de confianza explícita (ECE de 0,0499) y un umbral de abstención (0,9687) que permite derivar al fallback las consultas dudosas. Esto lo hace adecuado para despliegues de asistentes conversacionales donde las peticiones no previstas son el caso difícil. El repositorio ocupa 0,8 GB y la licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (fine-tune de convaiinnovations/laya) |
| Parametros totales | 421.293.830 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 y Q8_0 (según el repositorio GGUF VibeHash/laya-clinc150-GGUF) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repositorio principal); GGUF (repositorio auxiliar) |

## Arquitectura y entrenamiento

No se proporciona información detallada sobre la arquitectura interna del modelo base Laya ni sobre la composición del dataset de preentrenamiento. El modelo es un fine-tune de convaiinnovations/laya sobre el conjunto de datos CLINC150 (clinc/clinc_oos) en su configuración "plus", que incluye 4.500 consultas in-scope y 1.000 consultas out-of-scope en test.

El entrenamiento se realizó con una sola semilla (seed 0) en una RTX 4070 SUPER el 18 de noviembre de 2026. Durante el fine-tune, Laya reservó 400 consultas de entrenamiento y ajustó un umbral de abstención (0,9687) buscando un 99% de acierto entre las respuestas por encima de dicho umbral. El modelo produce una probabilidad para cada una de las 150 intenciones más la opción "none of these" en un único forward pass, lo que permite aplicar selectividad en la predicción.

## Capacidades

- Clasificación de intenciones en 150 categorías de CLINC150 (banca, viajes, cocina, trabajo, small talk, entre otras).
- Detección de consultas fuera de dominio, devolviendo "none of these" cuando la petición no corresponde a ninguna intención conocida.
- Salida calibrada: el modelo asigna una confianza a cada opción, con un ECE de 0,0499 (15 bins).
- Predicción selectiva: permite aplicar un umbral de confianza (0,9687) para actuar solo cuando el modelo está seguro y derivar el resto a un fallback.
- Inferencia en un único forward pass con probabilidades para todas las opciones.
- No se dispone de información sobre soporte de tool calling, agentes, capacidades multilingües ni otras modalidades.

## Casos de uso

- Enrutamiento de intenciones en asistentes de voz: el modelo clasifica peticiones del usuario en 150 intenciones y puede derivar al fallback las que no encajan, usando el umbral de 0,9687 para actuar solo cuando la confianza es alta (98,6% de acierto en las 3.795 consultas in-scope sobre las que actúa).
- Atención al cliente automatizada en banca: las intenciones de banca de CLINC150 (balance, transacciones, cambio de PIN, reporte de fraude) permiten enrutar consultas a flujos específicos con una precisión de 95,04% en dominio.
- Gestión de consultas fuera de alcance en producción: con una recall out-of-scope del 71,6% sin umbral y del 91,7% con el umbral aplicado, el modelo filtra peticiones no previstas antes de que lleguen a un sistema de fallback o a un agente humano.
- Clasificación por lotes en pipelines de datos: el modelo procesa aproximadamente 13 ms por consulta en lotes de 32, lo que permite clasificar grandes volúmenes de consultas de usuario en tareas de análisis o etiquetado.
- Despliegue sin Python mediante llama.cpp: el repositorio GGUF (BF16 y Q8_0) permite servir el modelo con el endpoint `/v1/systemone` de llama-server, sin dependencias de Python.
- Sistemas de reservas y viajes: las intenciones de restaurantes, reservas y viajes de CLINC150 permiten enrutar peticiones como "book a table for two at 7 tonight" hacia el flujo correspondiente, con la opción de derivar al fallback si la confianza no alcanza el umbral.
- Evaluación de la incertidumbre en clasificadores: el ECE de 0,0499 y el umbral de selectividad permiten usar el modelo como referencia para medir calibración en tareas de clasificación de intenciones.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el conjunto de test CLINC150 "plus" (5.500 consultas: 4.500 in-scope y 1.000 out-of-scope), semilla 0, RTX 4070 SUPER, 18 de noviembre de 2026:

| Metrica | Laya sin ajustar | laya-clinc150 |
|---|---|---|
| Accuracy in-scope (de 4.500) | 2.352 (52,3%) | 4.277 (95,0%) |
| Intervalo de confianza al 95% (in-scope) | 50,8 a 53,7% | 94,4 a 95,6% |
| Recall out-of-scope (de 1.000) | 490 (49,0%) | 716 (71,6%) |
| Confianza media declarada (5.500) | 0,666 | 0,955 |
| Error de calibración (ECE, 15 bins) | 0,251 | 0,050 |

Comparación con resultados publicados en el paper de CLINC150 (Larson et al. 2019, Tabla 2, columna "OOS+", modelos entrenados con las consultas out-of-scope como clase):

| Modelo | Accuracy in-scope | Recall out-of-scope |
|---|---|---|
| BERT | 96,7% | 59,2% |
| Rasa | 90,9% | 66,0% |
| laya-clinc150 (sin umbral) | 95,0% | 71,6% |

Con el umbral de 0,9687 aplicado sobre el test: actúa sobre 3.795 de las 4.500 consultas in-scope (84,3%), con 3.741 aciertos (98,6%), y deja pasar 83 de las 1.000 consultas out-of-scope (8,3%). Con el corte elegido sobre el propio test (optimista): 95% de acierto respondiendo el 88,1% de las consultas, 98% de acierto al 36,4% y 99% de acierto solo al 0,2% (13 consultas).

Rendimiento en inferencia: una consulta individual tarda una mediana de 24 ms (percentil 95 de 26 ms); en lotes de 32, aproximadamente 13 ms por consulta.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 421 millones de parámetros, en BF16 el modelo ocupa aproximadamente 0,84 GB de pesos, y en Q8_0 aproximadamente 0,42 GB.
- GPU recomendadas: el autor reporta entrenamiento e inferencia en una RTX 4070 SUPER; no se especifican otras GPU recomendadas.
- Cabe en GPU de consumo: sí, con 421 millones de parámetros el modelo es apto para GPU de consumo como la RTX 4070 SUPER mencionada.
- Opciones de despliegue: llama.cpp mediante llama-server con el repositorio GGUF (`llama-server -hf VibeHash/laya-clinc150-GGUF:Q8_0 -c 4096 -b 4096 -ub 4096`), y la librería Python `laya==0.4.31` con `huggingface_hub`. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: mediana de 24 ms por consulta individual (percentil 95 de 26 ms); aproximadamente 13 ms por consulta en lotes de 32.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Accuracy in-scope | Recall OOS | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| laya-clinc150 | 421.293.830 | no disponible | 95,0% | 71,6% | Apache 2.0 | Hugging Face (safetensors y GGUF) |
| BERT (paper CLINC150) | no disponible | no disponible | 96,7% | 59,2% | no disponible | no disponible |
| Rasa (paper CLINC150) | no disponible | no disponible | 90,9% | 66,0% | no disponible | no disponible |

El paper de CLINC150 no especifica el tamaño de BERT utilizado. laya-clinc150 queda 1,7 puntos por detrás de BERT en accuracy in-scope y 12,4 puntos por delante en recall out-of-scope; supera a Rasa en ambas métricas.

## Limitaciones y advertencias

- El modelo es débil en consultas out-of-scope: 284 de las 1.000 reciben una intención, con mayor frecuencia direcciones (16), vacunas (13) y pedidos (11).
- Entre las intenciones, transacciones y calendario aciertan el 76,7% de las veces; sí, reseñas de restaurantes, cuán ocupado, cambio de PIN y reporte de fraude aciertan el 80%. La confusión más frecuente es transacciones tomadas por historial de gastos (6 de 30).
- El modelo es ligeramente sobreconfiado: declara 0,955 de confianza media y acierta en el 90,8% de las 5.500 consultas. Las consultas con puntuación entre 0,95 y 0,98 aciertan el 93,1%; las de 0,98 o más, el 97,9%.
- El umbral de 0,9687 se ajustó sobre 400 consultas de entrenamiento reservadas; aplicado al test, actúa sobre el 84,3% de las consultas in-scope, por lo que el 15,7% restante se deriva al fallback aunque esté en dominio.
- La calibración y el umbral se midieron en GPU; en CPU, sobre las primeras 100 consultas de test, las respuestas coincidieron pero las confianzas difirieron 0,0002 en la mediana y hasta 0,07 en una consulta, lo que puede afectar a consultas cercanas al umbral.
- El modelo solo soporta inglés.
- No se dispone de información sobre sesgos conocidos, riesgo de alucinación en sentido generativo (es un clasificador, no un generador) ni restricciones adicionales de la licencia Apache 2.0 para uso comercial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/VibeHash/laya-clinc150
- Repositorio GGUF: https://huggingface.co/VibeHash/laya-clinc150-GGUF
- Modelo base Laya: https://huggingface.co/convaiinnovations/laya
- Dataset CLINC150: https://huggingface.co/datasets/clinc/clinc_oos
- Sitio del autor: https://vibehash.org
