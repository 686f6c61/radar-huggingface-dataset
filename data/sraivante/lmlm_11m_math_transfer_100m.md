# sraivante/LMLM_11M_math_transfer_100M

## Resumen

LMLM_11M_math_transfer_100M es un experimento de aprendizaje continuo y expansión de modelo publicado por el usuario sraivante en Hugging Face. Parte del modelo base LMLM_11M_math (11 millones de parámetros) y lo expande a 100 millones de parámetros (99.988.224 exactamente) para estudiar si un modelo ensanchado puede aprender una notación aritmética nueva —leer `58 @ 3 =` como una suma— sin perder las habilidades matemáticas previas. El problema que aborda es el olvido catastrófico en el ajuste fino: cómo incorporar una tarea nueva manteniendo el rendimiento anterior.

El experimento es deliberadamente pequeño y controlado: 384 ejemplos de entrenamiento, 24 actualizaciones, lotes de 16 ejemplos y 9 ejecuciones comparadas, todo ejecutado solo en CPU. La relevancia no está en el rendimiento bruto (el modelo es diminuto y especializado en aritmética), sino en la metodología: compara expansión de pesos, adaptadores de entrada de un único vector y ajuste completo a distintas tasas de aprendizaje, con métricas de retención por pregunta.

No hay información sobre arquitectura más allá de los parámetros estructurales declarados, ni sobre licencia, cuantizaciones o formato de pesos más allá de que el repositorio usa código personalizado de PyTorch.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (8 capas; ancho 256 en el original, 768 en el expandido; 4 cabezas en el original, 12 en el expandido; tamaño feed-forward 1.152 en el original y 5.576 en el expandido) |
| Parametros totales | 99.988.224 (modelo expandido); 11.014.400 (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | no disponible |
| Formato de pesos | no disponible (repositorio con código personalizado de PyTorch; tamaño del repo 0.0 GB) |

## Arquitectura y entrenamiento

El modelo es un transformer de 8 capas. El modelo base tiene ancho 256, 4 cabezas de atención y tamaño feed-forward de 1.152, con 11.014.400 parámetros. La versión expandida mantiene las 8 capas pero ensancha a 768 canales, 12 cabezas y 5.576 de feed-forward, alcanzando 99.988.224 parámetros. La expansión se realizó copiando canales y dividiendo las contribuciones salientes por el número de copias; en las ejecuciones "split" se añadió ruido igual y opuesto a neuronas emparejadas para romper la simetría.

El entrenamiento es de ajuste fino sobre el dataset `sraivante/LMLM_11M_math-data`, con 384 ejemplos, 24 actualizaciones, 16 ejemplos por lote y 9 ejecuciones con distintas tasas de aprendizaje (3e-6, 3e-5, 3e-4 y 0.005). La tarea nueva consiste en interpretar el token ` @` (ID 15860) como operador de suma dentro de un formato de prompt fijo. Se probaron tres enfoques: ajuste completo, expansión con y sin ruptura de simetría, y un adaptador que sustituye únicamente el vector de embedding de entrada del token ` @` (256 valores entrenables en el modelo de 11M y 768 en el de 100M), manteniendo congelada la cabeza de salida. No se menciona RLHF, DPO ni datos de preentrenamiento.

## Capacidades

- Aritmética básica en inglés: el modelo base responde correctamente 86 de 92 preguntas de matemáticas previas (fracciones, porcentajes, etc.).
- Aprendizaje de notación nueva: tras 24 actualizaciones, el modelo expandido a tasa 3e-6 acierta 96/96 preguntas con el operador ` @` como suma.
- Retención de conocimiento previo: 84 de las 86 respuestas antes correctas se mantienen tras el ajuste a tasa baja (97,67 % de retención).
- Adaptador de un solo vector: con 256 valores entrenables se alcanza 93/96 en la tarea nueva y se conservan las 86 respuestas previas; en 420 pares no vistos logra 409/420 (97,38 %).
- No se documentan capacidades de generación abierta, código, tool calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.

## Casos de uso

- Investigación sobre olvido catastrófico: el modelo sirve como banco de pruebas reproducible (384 ejemplos, 24 pasos, CPU) para comparar estrategias de ajuste fino continuo y medir retención por pregunta.
- Estudio de expansión de modelos: permite evaluar cómo ensanchar un transformer (de 256 a 768 canales) afecta a la plasticidad y a la retención, con métricas separadas de tarea nueva y tarea previa.
- Experimentos de adaptadores mínimos: el adaptador de un vector de embedding (256 valores) es un caso de estudio de ajuste paramétricamente eficiente para incorporar un token nuevo sin tocar el resto de pesos.
- Docencia y divulgación de aprendizaje continuo: el repositorio incluye curvas de aprendizaje, retención y comparativas de 9 ejecuciones que ilustran el efecto de la tasa de aprendizaje en el olvido.
- Validación de pipelines de evaluación personalizados: los CSV por pregunta (`plainSlow_items.csv`, `summary.csv`, `remaining.csv`) sirven para probar herramientas de evaluación con trazas de corrección y referencias.
- Reproducción en entornos sin GPU: al ejecutarse solo en CPU, es adecuado para laboratorios o aulas sin aceleradores donde se quiera reproducir un experimento completo de ajuste fino.

## Benchmarks y rendimiento

Resultados del experimento (conjunto principal de 96 preguntas nuevas y 92 preguntas previas):

| Ejecución | LR | Nuevas / 96 | Previas / 92 | Respuestas previas perdidas |
|---|---:|---:|---:|---:|
| 100M expandido, LR bajo | 3e-6 | 96 (100,00 %) | 84 (91,30 %) | 2 |
| 100M split, LR bajo | 3e-6 | 96 (100,00 %) | 84 (91,30 %) | 2 |
| 11M adaptador de entrada | 0.005 | 93 (96,88 %) | 86 (93,48 %) | 0 |
| 100M adaptador de entrada | 0.005 | 93 (96,88 %) | 86 (93,48 %) | 0 |
| 11M ajuste completo | 3e-5 | 96 (100,00 %) | 78 (84,78 %) | 8 |
| 100M expandido | 3e-5 | 94 (97,92 %) | 44 (47,83 %) | 42 |
| 100M split | 3e-5 | 94 (97,92 %) | 43 (46,74 %) | 43 |
| 100M desde cero | 3e-5 | 0 (0,00 %) | 0 (0,00 %) | no aplica |
| 100M desde cero, LR alto | 3e-4 | 0 (0,00 %) | 0 (0,00 %) | no aplica |

Confirmación en 420 pares no vistos: modelo 11M original 7/420 (1,67 %), adaptador 11M 409/420 (97,38 %), adaptador 100M 409/420 (97,38 %).

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Inferencia en CPU: el experimento completo se ejecutó solo en CPU, lo que indica que el modelo de 100M parámetros cabe holgadamente en memoria de sistema sin GPU.
- VRAM estimada: no disponible de forma explícita; por tamaño (100M parámetros), en fp32 ocuparía aproximadamente 400 MB de pesos, y en fp16 unos 200 MB, sin contar activaciones.
- GPU recomendadas: no se especifican; cualquier GPU consumer (por ejemplo, RTX 3060 o superior) sería sobrada para un modelo de este tamaño.
- Cabe en GPU consumer: sí, por tamaño, aunque no hay datos oficiales de requisitos.
- Opciones de despliegue: el repositorio usa código personalizado de PyTorch (`custom-code`) y no declara compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han identificado modelos comparables en la información proporcionada. El modelo base LMLM_11M_math del mismo autor sería la referencia natural:

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---:|---|---|---|
| LMLM_11M_math_transfer_100M | 99.988.224 | no disponible | no disponible | Hugging Face (sraivante) |
| LMLM_11M_math | 11.014.400 | no disponible | no disponible | Hugging Face (sraivante) |

## Limitaciones y advertencias

- Alcance muy limitado: el modelo solo evalúa una notación nueva dentro de un único formato de prompt; no demuestra retención de conocimiento general ni ahorro de cómputo.
- Un solo seed y un presupuesto de entrenamiento corto (24 actualizaciones) impiden extraer conclusiones generales sobre aprendizaje continuo.
- El modelo expandido a tasa 3e-6 perdió dos respuestas previas correctas (`2/9 - 4/7` y `15% de 20`) y no corrigió ninguna de las seis fallos originales.
- Los registros guardan corrección y referencias, pero no las respuestas incorrectas generadas, lo que limita el análisis de errores.
- El modelo solo declara inglés; no hay información sobre otros idiomas.
- No se especifica licencia, por lo que el uso comercial no está autorizado de forma explícita y debe consultarse con el autor.
- El repositorio tiene tamaño 0.0 GB y 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción.
- No hay información sobre cuantizaciones, longitud de contexto ni formatos de pesos estándar, lo que dificulta su integración en stacks de despliegue convencionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sraivante/LMLM_11M_math_transfer_100M
- Modelo base: https://huggingface.co/sraivante/LMLM_11M_math
- Dataset: https://huggingface.co/datasets/sraivante/LMLM_11M_math-data
- Archivos del repositorio: https://huggingface.co/sraivante/LMLM_11M_math_transfer_100M/tree/main
