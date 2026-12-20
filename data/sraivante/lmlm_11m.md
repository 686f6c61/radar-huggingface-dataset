# sraivante/LMLM_11M

## Resumen

LMLM_11M es un modelo de lenguaje denso de tipo GPT entrenado desde cero por el usuario sraivante, con 11,01 millones de parámetros y 8 capas de ancho 256. Se entrenó sobre un corpus en inglés de 8.020 millones de tokens (una sola pasada) compartido con los modelos de la misma familia LMLM_97M, utilizando el mismo trainer y tokenizador. Es un modelo base puro: continúa texto, no está ajustado para chat.

El modelo destaca como punto de referencia a pequeña escala dentro de una línea de investigación sobre escalado: con 9 veces menos parámetros que LMLM_97M_1, conserva aproximadamente una sexta parte de la ventaja de ese modelo sobre el azar en HellaSwag (26,06 % frente a 31,46 % de acc_norm, con un azar del 25 %). La model card documenta además experimentos derivados, como la técnica "S4 stitch", que mejora la pérdida de validación del modelo raíz (2,4157 frente a 2,5371) manteniendo HellaSwag.

Su relevancia es principalmente educativa y de investigación: sirve como punto de comparación controlado para estudiar el escalado, técnicas de fusión de modelos pequeños y evaluación reproducible con código propio en PyTorch, sin depender de la librería `transformers`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT denso (transformer decoder-only) con RoPE y RMSNorm, código propio en PyTorch |
| Parametros totales | 11.014.400 (11,01 M) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; la model card no documenta cuantizaciones) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 0,4 GB, librería PyTorch) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only denso de 8 capas con ancho 256, que emplea RoPE (rotary position embeddings) y RMSNorm. Se entrenó desde cero en una sola pasada sobre 8.020 millones de tokens en inglés, con precisión mixta bf16, usando el mismo corpus y tokenizador que los modelos LMLM_97M_1 y LMLM_97M_2. El corpus declarado incluye los datasets HuggingFaceFW/fineweb-edu, roneneldan/TinyStories, allenai/soda y wikimedia/wikipedia.

La model card no documenta el uso de RLHF, DPO ni ajuste por instrucciones: se trata de un modelo base. La innovación destacable de la línea de trabajo es la técnica "S4 stitch", aplicada en un experimento derivado del mismo tamaño (11,01 M de parámetros): se construye un árbol de 7 modelos más pequeños (4 × 1,48 M → 2 × 3,80 M → 11,01 M) donde cada nodo fusionado duplica el ancho y se entrena con datos nuevos más todos los datos de sus padres. Ese experimento reporta una pérdida de validación de 2,4157 frente a 2,5371 del modelo raíz, con precisión de siguiente token del 51,47 % frente al 49,06 %, aunque con una sola semilla y aproximadamente 1,30 veces el cómputo de entrenamiento del modelo raíz.

## Capacidades

- Generación de texto en inglés: continuación de texto y redacción de historias simples y fluidas.
- Modelo base sin ajuste conversacional: no mantiene instrucciones ni diálogo de forma fiable.
- Razonamiento y conocimiento factual muy limitados: la propia model card advierte de que "escribe historias simples fluidas pero se equivoca en los hechos".
- Sin soporte documentado de tool calling ni function calling.
- Sin soporte documentado de agentes ni razonamiento multi-paso.
- Capacidades multilingües: solo inglés.
- Sin capacidades de visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Investigación sobre escalado de modelos de lenguaje: LMLM_11M actúa como punto de referencia controlado a 11 M de parámetros frente a los modelos de 97 M de la misma familia, con el mismo corpus y tokenizador, para medir el efecto del tamaño en pérdida de validación y HellaSwag.
- Experimentos de fusión y "stitching" de modelos: el modelo raíz sirve de base para reproducir el árbol de la técnica S4 stitch (4 × 1,48 M → 2 × 3,80 M → 11,01 M) y comparar pérdida de validación y precisión de siguiente token.
- Docencia y aprendizaje de entrenamiento desde cero: al incluir código PyTorch propio (sin `transformers`) y scripts de evaluación como `hellaswag_eval.py`, es adecuado para enseñar el ciclo completo de entrenamiento, tokenización y evaluación de un GPT pequeño.
- Generación de texto sintético simple en inglés: puede producir continuaciones de historias cortas y fluidas para prototipos de pipelines de datos o pruebas de infraestructura de inferencia.
- Evaluación reproducible de benchmarks: el modelo incluye el scorer propio para HellaSwag sobre los 10.042 ítems de validación, útil para validar metodologías de evaluación con error estándar conocido (≈0,44 puntos).
- Pruebas de despliegue en entornos con recursos mínimos: con 11 M de parámetros y un repo de 0,4 GB, sirve para probar servidores de inferencia, cuantización o integración en pipelines antes de escalar a modelos mayores.

## Benchmarks y rendimiento

Resultados declarados por el autor (model-index de la model card; no verificados):

| Benchmark | Métrica | LMLM_11M | LMLM_97M_1 (base) | LMLM_97M_2 | Azar |
|---|---|---|---|---|---|
| HellaSwag (validación, 10.042 ítems) | acc_norm | 26,06 % | 31,46 % | 31,94 % | 25,00 % |
| HellaSwag (validación, 10.042 ítems) | acc | 26,55 % | 29,32 % | 29,97 % | 25,00 % |

Datos adicionales de validación del modelo raíz: pérdida de validación 2,529 y precisión de siguiente token del 49,1 % sobre un conjunto de validación de 5 dominios. El experimento S4 stitch F (mismo tamaño, 11,01 M) reporta pérdida 2,4157 y precisión de siguiente token del 51,47 % sobre un conjunto de validación S4 distinto, por lo que esas pérdidas no son comparables con la cifra de 2,529. El error estándar de una puntuación de HellaSwag es de aproximadamente 0,44 puntos, y según la model card se necesita una diferencia superior a ~1,2 puntos para considerarla significativa. No se han publicado resultados de benchmarks adicionales (MMLU, GSM8K, HumanEval, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 11,01 M de parámetros en bf16 los pesos ocupan unos 22 MB, por lo que cabe en cualquier GPU consumer, CPU o incluso dispositivos integrados.
- GPU recomendadas: cualquier GPU NVIDIA con soporte bf16 (por ejemplo RTX 30/40, A100, H100); también es viable en CPU.
- Cabe en GPU consumer: sí, en todas las gamas actuales, con un consumo de memoria mínimo.
- Opciones de despliegue: el modelo usa código PyTorch propio y no la librería `transformers`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, y no se ofrecen pesos GGUF.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | HellaSwag acc_norm | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LMLM_11M | 11,01 M | No disponible | 26,06 % | Apache 2.0 | Hugging Face (sraivante/LMLM_11M) |
| LMLM_97M_1 (base) | 97,6 M | No disponible | 31,46 % | No disponible en la información | Hugging Face (sraivante/LMLM_97M_1) |
| LMLM_97M_2 | 97,5 M | No disponible | 31,94 % | No disponible en la información | Hugging Face (sraivante/LMLM_97M_2) |
| S4 stitch F (experimento derivado) | 11,01 M | No disponible | 26,06 % (pérdida de validación 2,4157) | No disponible en la información | Hugging Face (carpeta `experiments/s4_stitch_20261212`) |

Los tres modelos de la familia comparten corpus y tokenizador, lo que permite una comparación controlada del efecto del tamaño y de las técnicas de fusión. No se dispone de datos de otros modelos comparables de 11 M de parámetros en la información proporcionada.

## Limitaciones y advertencias

- Riesgo alto de alucinación factual: la model card indica explícitamente que el modelo escribe historias simples fluidas pero se equivoca en los hechos.
- Rendimiento cercano al azar en HellaSwag: 26,06 % de acc_norm frente a un 25 % de adivinación aleatoria, con un error estándar de ~0,44 puntos.
- Es un modelo base sin ajuste conversacional: no sigue instrucciones ni mantiene diálogos.
- Solo inglés: no hay capacidades multilingües documentadas.
- Longitud de contexto no documentada, lo que dificulta planificar usos con entradas largas.
- No usa la librería `transformers`: requiere código PyTorch propio incluido en el repo, lo que limita la integración directa con herramientas estándar del ecosistema.
- Los resultados del experimento S4 stitch F provienen de una sola semilla, usan un conjunto de validación distinto y un cómputo de entrenamiento ~1,30 veces mayor, por lo que su ventaja no está aislada del efecto del cómputo.
- Licencia Apache 2.0: permite uso comercial, pero el modelo no es adecuado para producción por su calidad factual y sus capacidades limitadas.
- El modelo raíz no ha cambiado: `model.safetensors` en la raíz del repo sigue siendo el LMLM_11M original; los experimentos viven en subcarpetas.

## Enlaces

- Hugging Face: https://huggingface.co/sraivante/LMLM_11M
- Experimentos S4 stitch: https://huggingface.co/sraivante/LMLM_11M/tree/main/experiments/s4_stitch_20261212
- Modelo LMLM_97M_1: https://huggingface.co/sraivante/LMLM_97M_1
- Modelo LMLM_97M_2: https://huggingface.co/sraivante/LMLM_97M_2
- Dataset HuggingFaceFW/fineweb-edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset roneneldan/TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
- Dataset allenai/soda: https://huggingface.co/datasets/allenai/soda
- Dataset wikimedia/wikipedia: https://huggingface.co/datasets/wikimedia/wikipedia
- Dataset de evaluación Rowan/hellaswag: https://huggingface.co/datasets/Rowan/hellaswag
