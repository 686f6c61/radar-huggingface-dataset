# open-perspective/open-perspective-api-COMM

## Resumen

open-perspective-api-COMM es un modelo de clasificación de texto desarrollado por el proyecto open-perspective que destila la Perspective API de Google Jigsaw, cuyo cierre está previsto para finales de 2026. Se basa en mmBERT-small (141,5 millones de parámetros) y predice 20 atributos de la API en su escala 0-1: seis atributos de toxicidad en 18 idiomas y 14 atributos adicionales únicamente en inglés.

La relevancia del modelo radica en que ofrece un sustituto abierto y desplegable localmente de un servicio cerrado ampliamente usado en moderación de contenido. Esta variante COMM es la más conservadora en cuanto a datos de entrenamiento: se entrenó con 27,9 millones de textos de 88 conjuntos de datos cuyos términos permiten uso comercial, lo que le permite publicarse bajo licencia MIT y ser candidata a ciertos usos comerciales.

El modelo se distribuye en formato safetensors con código personalizado (`inference.py` y `server.py`) e incluye una implementación compatible con el endpoint `POST /v1alpha1/comments:analyze` de la Perspective API, de modo que los clientes existentes solo necesitan cambiar la URL.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Encoder tipo transformer (mmBERT-small, base de jhu-clsp/mmBERT-small) con pooling de media y una capa oculta compartida con salida sigmoide por atributo |
| Parámetros totales | 141.528.487 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 256 tokens (solo lee los primeros 256 tokens del texto) |
| Tipos de cuantización | No disponible en la información proporcionada |
| Idiomas soportados | 18 idiomas: ar, cs, de, en, es, fr, hi, id, it, ja, ko, nl, pl, pt, ru, sv, zh (6 atributos de toxicidad); 14 atributos adicionales solo en inglés |
| Licencia | MIT (los conjuntos de datos fuente mantienen sus propios términos) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de mmBERT-small, un encoder multilingüe de 141,5 millones de parámetros, y sobre él aplica mean pooling de la salida del encoder, una capa oculta compartida y una salida sigmoide independiente por cada uno de los 20 atributos. El entrenamiento usa entropía cruzada binaria frente a las puntuaciones de la Perspective API, durante 4 épocas, con tamaño de lote de 512, optimizador AdamW y tasa de aprendizaje máxima de 2e-4. Adicionalmente se ajustó una cabeza de identificación de idioma sobre el encoder congelado, que no afecta a las puntuaciones y coincide con la etiqueta de idioma del 97,9 % de los textos de test.

Los datos de entrenamiento son 27,9 millones de textos procedentes de 88 conjuntos de datos puntuados por la Perspective API, incluyendo 1,9 millones de textos web en hindi de FineWeb-2 para compensar la escasez de datos en ese idioma. Respecto a otras variantes del proyecto, COMM excluye los conjuntos de datos con términos que solo permiten uso de investigación o no comercial, lo que reduce el volumen de 37,4 millones de textos (RESEARCH, 147 conjuntos) y 35,2 millones (NC, 132 conjuntos) a 27,9 millones (88 conjuntos).

## Capacidades

- Predicción de puntuaciones de toxicidad en escala 0-1 para seis atributos en 18 idiomas: `TOXICITY`, `SEVERE_TOXICITY`, `IDENTITY_ATTACK`, `INSULT`, `PROFANITY` y `THREAT`.
- Predicción de 14 atributos adicionales solo en inglés: `SEXUALLY_EXPLICIT`, `FLIRTATION`, `AFFINITY`, `COMPASSION`, `CURIOSITY`, `NUANCE`, `PERSONAL_STORY`, `REASONING`, `RESPECT`, `FEARMONGERING`, `GENERALIZATION`, `SCAPEGOATING`, `MORAL_OUTRAGE` y `ALIENATION`.
- Los atributos de bridging y divisive llevan el sufijo `_EXPERIMENTAL` en la salida, como en la API original.
- Interfaz de análisis compatible con el formato de respuesta de la Perspective API mediante `Op.analyze()`, ya sea con los 6 atributos de toxicidad o con todos los atributos.
- Identificación de idioma mediante una cabeza auxiliar (97,9 % de coincidencia con la etiqueta del test).
- Servidor HTTP (`server.py`) que implementa `POST /v1alpha1/comments:analyze` con el formato de petición y respuesta de la API original.
- No es un modelo generativo: no tiene capacidades de razonamiento abierto, generación de código, matemáticas ni vision.

## Casos de uso

- Sustitución directa de la Perspective API: el script `server.py` expone exactamente el endpoint `POST /v1alpha1/comments:analyze`, por lo que los clientes que actualmente llaman a la API de Jigsaw solo necesitan apuntar a la nueva URL de un despliegue local. Es especialmente relevante por el cierre anunciado de la API para finales de 2026.
- Moderación de comentarios en plataformas multilingües: con seis atributos de toxicidad en 18 idiomas, el modelo permite puntuar comentarios y aplicar umbrales configurables sin depender de un servicio externo ni enviar contenido de usuario a terceros.
- Filtrado previo en pipelines de datos para entrenamiento: dado que procesa lotes de textos en inferencia en GPU y no llama a servicios externos, resulta adecuado para etiquetar grandes volúmenes de datos antes de incorporarlos a un entrenamiento.
- Moderación comunitaria de foros y chats en inglés: los 14 atributos adicionales permiten distinguir entre falsos positivos y agresiones graves (por ejemplo, separar `INSULT` de `THREAT` o `IDENTITY_ATTACK`), así como priorizar revisiones humanas según atributos de incivilidad como `RESPECT`, `FEARMONGERING` o `SCAPEGOATING`.
- Investigación en detección de discurso tóxico: la licencia MIT y la publicación del conjunto `open-perspective-api-scores` facilitan reproducir experimentos y comparar métodos contra las puntuaciones originales de la API.
- Integración en sistemas de confianza y seguridad para contenido generado por usuarios: el modelo puede servir como señal adicional en un pipeline que combine heurísticas, reglas y revisión humana, con la ventaja de ejecutarse por completo en infraestructura propia.
- Análisis de posts en redes sociales: la evaluación sobre posts de Bluesky posteriores a los datos de entrenamiento (5,8 millones de textos, MAE 0,019) indica un comportamiento estable sobre contenido linguístico nuevo.

## Benchmarks y rendimiento

Los resultados publicados son errores absolutos medios (MAE) frente a las puntuaciones de la Perspective API en un conjunto de test de 381.353 textos.

| Atributo | Idiomas | MAE |
|---|---|---:|
| `TOXICITY` | 18 | 0.026 |
| `SEVERE_TOXICITY` | 18 | 0.014 |
| `IDENTITY_ATTACK` | 18 | 0.014 |
| `INSULT` | 18 | 0.023 |
| `PROFANITY` | 18 | 0.018 |
| `THREAT` | 18 | 0.011 |
| `SEXUALLY_EXPLICIT` | en | 0.010 |
| `FLIRTATION` | en | 0.034 |
| `AFFINITY` | en | 0.065 |
| `COMPASSION` | en | 0.055 |
| `CURIOSITY` | en | 0.056 |
| `NUANCE` | en | 0.027 |
| `PERSONAL_STORY` | en | 0.056 |
| `REASONING` | en | 0.028 |
| `RESPECT` | en | 0.048 |
| `FEARMONGERING` | en | 0.072 |
| `GENERALIZATION` | en | 0.052 |
| `SCAPEGOATING` | en | 0.049 |
| `MORAL_OUTRAGE` | en | 0.040 |
| `ALIENATION` | en | 0.042 |

Resultados agregados adicionales:

- MAE global sobre todos los atributos en el test: 0,032.
- Sobre 8 conjuntos de datos nunca usados en entrenamiento (1,2 millones de textos): MAE medio de 0,031 entre conjuntos.
- Sobre posts de Bluesky posteriores a los de entrenamiento (5,8 millones de textos, 15 atributos): MAE 0,019.
- MAE de `TOXICITY` por idioma entre 0,019 (inglés) y 0,055 (hindi).
- Acuerdo con etiquetas humanas (45 conjuntos de datos, textos no vistos en entrenamiento): AUC macro 0,841 [0,836; 0,846], frente a 0,844 [0,839; 0,849] de la Perspective API.

## Requisitos de hardware

- VRAM estimada para inferencia: no se proporcionan cifras exactas en la información disponible. Con 141,5 millones de parámetros en fp32 el modelo ocupa aproximadamente 0,57 GB; en fp16/bf16, unos 0,28 GB; a 8 bits, unos 0,14 GB; y a 4 bits, unos 0,07 GB. A estas cantidades hay que añadir el sobrecoste de activaciones y de los lotes, y el tamaño del repositorio (0,6 GB) sugiere que la distribución principal va en fp32.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre debería ser suficiente para lotes moderados; no se especifican modelos concretos en la documentación.
- Cabe con holgura en GPU de consumo, incluidas tarjetas de gama media o integradas con suficiente memoria, ya que el peso del modelo en fp16 es inferior a 0,3 GB.
- El código de ejemplo (`inference.py`) usa GPU si está disponible y recurre a CPU en caso contrario, por lo que la inferencia en CPU es viable para lotes pequeños.
- Opciones de despliegue: `transformers` (>=4.56,<6) con `torch` y `huggingface_hub`, más un servidor FastAPI/Uvicorn mediante `server.py` que expone el endpoint compatible con la Perspective API. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI; al tratarse de un modelo de clasificación con código personalizado, no son los formatos habituales.
- Latencia y rendimiento: no disponibles.

## Comparativa con modelos similares

| Modelo | Datos de entrenamiento | MAE (todos los atributos) | Licencia |
|---|---:|---:|---|
| open-perspective-api-RESEARCH | 37,4M textos, 147 conjuntos | 0,030 | CC BY-NC-SA 4.0 |
| open-perspective-api-NC | 35,2M textos, 132 conjuntos | 0,030 | CC BY-NC-SA 4.0 |
| open-perspective-api-COMM | 27,9M textos, 88 conjuntos | 0,032 | MIT |
| Perspective API (Google Jigsaw) | No disponible | Referencia de comparación (AUC 0,844 frente a 0,841 del destilado) | Servicio propietario en cierre |

La diferencia principal entre las tres variantes del proyecto es la licencia y el conjunto de datos: COMM sacrifica 0,002 de MAE frente a las otras dos a cambio de permitir usos comerciales. Frente a la API original, el modelo abierto reproduce sus puntuaciones con un AUC macro de 0,841 frente a 0,844, y añade la ventaja de poderse ejecutar localmente y hoy, cuando la API se retira a finales de 2026.

## Limitaciones y advertencias

- El modelo reproduce los errores y sesgos documentados de la Perspective API. Un error bajo indica acuerdo con la API, no que las puntuaciones sean correctas; no debe usarse como único criterio para moderar a personas y conviene validarlo con datos propios.
- Solo lee los primeros 256 tokens de cada texto, por lo que los documentos largos deben dividirse en fragmentos.
- Los atributos sexuales/románticos, de bridging y divisive son únicamente en inglés, igual que en la API original.
- El rendimiento en hindi es peor que en el resto de idiomas: MAE de `TOXICITY` de 0,055 en devanagari y 0,039 en hindi romanizado, frente a 0,036 y 0,026 de la variante RESEARCH, porque pocos datos en hindi permiten uso comercial.
- La licencia MIT aplica a los pesos, pero cada conjunto de datos fuente mantiene sus propios términos; es necesario verificar que el uso previsto sea compatible.
- El tokenizador puede emitir advertencias de `transformers` sobre un patrón regex incorrecto; no debe activarse `fix_mistral_regex`, ya que el modelo se entrenó con el tokenizador tal como se distribuye.
- Los datos de entrenamiento y las puntuaciones de la Perspective API no se incluyen en el repositorio.
- Al ser un modelo de clasificación y no generativo, no puede explicar ni justificar sus puntuaciones más allá de los 20 atributos numéricos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/open-perspective/open-perspective-api-COMM
- Variante RESEARCH: https://huggingface.co/open-perspective/open-perspective-api-RESEARCH
- Variante NC: https://huggingface.co/open-perspective/open-perspective-api-NC
- Conjunto de puntuaciones: https://huggingface.co/datasets/open-perspective/open-perspective-api-scores
- Paper: https://arxiv.org/abs/2612.48737
- Código: https://github.com/kellyxu-ccc/open-perspective-api
- Perspective API (servicio original): https://perspectiveapi.com
- Licencia MIT: https://opensource.org/license/mit
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
