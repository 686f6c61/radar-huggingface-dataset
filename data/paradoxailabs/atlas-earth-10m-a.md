# PARADOXAIlabs/atlas-earth-10m-a

## Resumen

Atlas-Earth-10M-A (v3) es un modelo de predicción medioambiental desarrollado por ParadoxAI Lab que combina observaciones de estaciones con pronósticos numéricos de modelos físicos (IFS, GFS, AIFS) para predecir variables de tiempo, calidad del aire, océano, nivel del mar, ríos y temperatura en superficie. Con 9.944.048 parámetros, es un modelo compacto de tipo "world model" híbrido que actúa como capa de corrección y guiado sobre la predicción numérica del tiempo (NWP) tradicional, no como sustituto de ella.

La innovación central de la versión 3 es el guiado adaptativo al sesgo: cada pronóstico se corrige por su propio sesgo de los últimos 30 días en cada estación antes de que el modelo lo lea. Este diseño responde a un fallo observado en la v2, que había aprendido una corrección fija del sesgo frío de AIFS en estaciones indias y empeoró cuando ese sesgo desapareció en 2026. Además, durante el entrenamiento se descarta cada sistema de pronóstico de forma aleatoria con probabilidad 0,3.

Es relevante ahora porque sus pesos se publican antes de su evaluación formal (periodo de test del 1 de diciembre de 2026 al 28 de febrero de 2027), con hashes SHA-256 registrados para permitir verificación posterior. La model card es explícita: los pesos no están testeados todavía y no constituyen ninguna afirmación de superioridad hasta que se puntúe el test.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal híbrida sobre guiado NWP (modelo de mundo con corrección de sesgo adaptativa); detalles internos no disponibles |
| Parametros totales | 9.944.048 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de series temporales por estación, no de texto) |
| Tipos de cuantizacion | no disponible (pesos en punto flotante PyTorch; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`.pt`); incluye `earth10mA_best.pt`, `earth10mA_hist.json`, `control/earth10mC_best.pt`, `control/earth10mC_hist.json`, `results/`, `figs/`, `SHA256SUMS` |

## Arquitectura y entrenamiento

El modelo es una red neuronal entrenada con PyTorch que procesa 30 canales meteorológicos junto con observaciones de estaciones y pronósticos emitidos por IFS, GFS y AIFS. No se detalla en la información disponible el tipo exacto de bloque (transformer, MLP, SSM u otro); únicamente se indica que el checkpoint contiene un diccionario con pesos (`sd`), elementos, dimensión (`d`), cabezas (`heads`), profundidades (`depths`), escaladores y validación, lo que sugiere una arquitectura modular con múltiples cabezas de salida por elemento.

El entrenamiento se realizó durante 40.000 pasos con AdamW, learning rate 3e-4, scheduler coseno y semilla 901, sobre datos hasta el 31 de agosto de 2026, con validación del 1 de septiembre al 30 de noviembre de 2026, en una GPU Tesla T4. Ambos modelos (v3 y el control C) parten de los pesos de la v1. La innovación técnica clave es la corrección de sesgo por pronóstico: cada sistema de predicción se ajusta con su sesgo de los últimos 30 días en cada estación antes de entrar al modelo, y se aplica dropout aleatorio por sistema de pronóstico (p=0,3) durante el entrenamiento para evitar dependencia de uno solo. El modelo control C replica la receta de la v2 sobre los mismos datos de la v3, aislando el efecto del arreglo frente al de los datos adicionales.

## Capacidades

- Predicción meteorológica a corto plazo (validación con MAE de temperatura a día 1).
- Predicción de calidad del aire (elemento "Air" en la validación).
- Predicción oceánica (elemento "Ocean").
- Predicción de nivel del mar (elemento "Sea level").
- Predicción de caudales fluviales (elemento "Rivers").
- Predicción de temperatura en superficie en estaciones de EE. UU. (USCRN).
- Corrección adaptativa de sesgo sobre pronósticos de IFS, GFS y AIFS.
- Robustez ante la desaparición de un sistema de pronóstico gracias al dropout aleatorio durante el entrenamiento.
- No soporta tool calling, function calling, agentes ni capacidades multilingües: no es un modelo de lenguaje.
- No se documentan modos especiales como thinking, visión o audio.

## Casos de uso

- Corrección operativa de pronósticos NWP: el modelo puede posprocesar las salidas de IFS, GFS y AIFS para reducir el sesgo sistemático en estaciones concretas, corrigiendo cada pronóstico con su sesgo de 30 días antes de la inferencia.
- Predicción de temperatura a día 1 en India: la validación exploratoria muestra un MAE de 0,869 °C en 112 estaciones, mejor que la v1 (1,055 °C) y la v2 (1,166 °C), lo que lo hace adecuado para aplicaciones de aviso temprano en esa región.
- Monitorización de calidad del aire: el modelo incluye un elemento específico de aire en su validación, útil para integrarse en sistemas de alerta de contaminación a partir de observaciones de estaciones y pronósticos físicos.
- Predicción hidrológica de caudales: el elemento "Rivers" permite estimar caudales fluviales combinando observaciones y forzamientos meteorológicos, con aplicación en gestión de recursos hídricos y alertas de crecidas.
- Predicción de nivel del mar: el elemento "Sea level" lo hace apto para estudios costeros y monitorización de mareas a partir de datos de estaciones y forzamientos.
- Investigación en modelos de mundo híbridos: su tamaño reducido (9,94 M de parámetros) y su licencia Apache 2.0 permiten reproducir experimentos, auditar el guiado adaptativo al sesgo y comparar contra el control C incluido en el repositorio.
- Validación pre-registrada de metodología: el diseño con predicciones pre-registradas y hashes SHA-256 lo convierte en un caso de estudio para prácticas de reproducibilidad en machine learning científico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, por tratarse de un modelo científico de series temporales. La model card incluye métricas de validación interna (septiembre–noviembre de 2026):

| Métrica (validación) | v3 | Control C |
|---|---|---|
| Media, 6 elementos | 0,20080 | 0,20088 |
| Weather | 0,2053 | 0,2055 |
| Air | 0,2296 | 0,2291 |
| Ocean | 0,2102 | 0,2106 |
| Sea level | 0,1725 | 0,1721 |
| USCRN | 0,0973 | 0,0974 |
| Rivers | 0,2900 | 0,2905 |

Comprobación exploratoria en India (septiembre–noviembre de 2026, 112 estaciones, MAE a día 1):

| Variable | v1 | v2 | Control C | v3 |
|---|---|---|---|---|
| Temperatura (°C) | 1,055 | 1,166 | 0,888 | 0,869 |
| Punto de rocío (°C) | 1,101 | 1,387 | 0,991 | 0,998 |

Lectura honesta de la model card: en validación agrupada, v3 y Control C son iguales dentro del 0,2 % en todos los elementos; la validación no muestra una ganancia global del arreglo. En India, v3 supera a Control C en temperatura en un 2 % (−0,020 °C, intervalo del 95 %: −0,030 a −0,011), pero fuera de India empeora en punto de rocío y presión a nivel del mar. AIFS con corrección de sesgo sigue siendo 0,022 °C mejor que v3 en temperatura en India. El test formal (1 de diciembre de 2026 – 28 de febrero de 2027) se puntuará una sola vez después del 28 de febrero de 2027.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja por el tamaño del modelo (9,94 M de parámetros, menos de 40 MB en punto flotante de 32 bits); no se documenta una cifra oficial.
- GPU recomendadas: el entrenamiento se realizó en una Tesla T4; cualquier GPU consumer moderna es suficiente para inferencia.
- Cabe en GPU consumer: sí, con amplio margen (GTX 1060, RTX 2060, RTX 3060, RTX 4090, etc.).
- Opciones de despliegue: PyTorch nativo (`torch.load` del checkpoint `.pt`); no se documenta soporte para vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Atlas-Earth-10M-A (v3) | 9,94 M | no disponible | MAE India día 1 T: 0,869 °C; validación media 0,20080 | Apache 2.0 | Pesos en Hugging Face |
| Atlas-Earth-10M-H (v2) | no disponible | no disponible | MAE India día 1 T: 1,166 °C; sesgo cálido +0,64 °C | no disponible | Hugging Face |
| Atlas-Earth-10M v1 | no disponible | no disponible | MAE India día 1 T: 1,055 °C | no disponible | Hugging Face |
| Control C | 9.942.320 | no disponible | MAE India día 1 T: 0,888 °C; validación media 0,20088 | Apache 2.0 | Incluido en el repo de v3 |

No se dispone de comparación con modelos externos de la misma categoría (por ejemplo, modelos de corrección de sesgo NWP de otros autores) en la información proporcionada.

## Limitaciones y advertencias

- Los pesos no están testeados: la evaluación formal se puntúa una sola vez después del 28 de febrero de 2027; hasta entonces no hay afirmación de superioridad.
- En validación agrupada, v3 no supera a Control C de forma significativa (diferencias dentro del 0,2 %); la mejora se limita a temperatura en India.
- Fuera de India, v3 empeora en punto de rocío y presión a nivel del mar respecto a Control C.
- AIFS con corrección de sesgo sigue siendo mejor que v3 en temperatura en India (0,022 °C de diferencia).
- v3 y Control C eligieron su checkpoint sobre el periodo de validación, lo que favorece la comparación con v1 y v2.
- El modelo depende de pronósticos emitidos por IFS, GFS y AIFS; si estos cambian de comportamiento, el guiado adaptativo mitiga pero no elimina el riesgo.
- No es un modelo de lenguaje: no admite prompts en lenguaje natural, tool calling ni agentes.
- No se documentan sesgos demográficos ni de otro tipo; el riesgo principal es el sesgo regional en las predicciones.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías sobre el rendimiento en producción.
- No se documentan limitaciones de contexto ni de idioma por no aplicar a este tipo de modelo.

## Enlaces

- Hugging Face: https://huggingface.co/PARADOXAIlabs/atlas-earth-10m-a
- Modelo v2 (Atlas-Earth-10M-H): https://huggingface.co/PARADOXAIlabs/atlas-earth-10m-h
- Repositorio de código: https://github.com/paradoxailab/paradox-world-model
- Reglas de pre-registro: https://github.com/paradoxailab/paradox-world-model/blob/main/atlas/PREREG_EARTH_V3.md
- Validación India: https://github.com/paradoxailab/paradox-world-model/blob/main/atlas/earth/results_v3/val_india/VAL_INDIA.md
- Web del laboratorio: https://paradoxailab.com
- Aplicación AtlasWeb: https://atlaswebapp.paradoxailab.com
- Substack: https://paradoxailab.substack.com
- YouTube: https://www.youtube.com/@paradoxailab
- X: https://x.com/paradoxailab
- LinkedIn del laboratorio: https://www.linkedin.com/company/paradoxai-lab/
- Todos los modelos: https://huggingface.co/PARADOXAIlabs
- Contacto: info@paradoxailab.com
