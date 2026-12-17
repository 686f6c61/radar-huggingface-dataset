# shafire/ZBA-1.7B-GGUF

## Resumen

ZBA-1.7B-GGUF es un ajuste fino del modelo Qwen3-1.7B de Alibaba, publicado por Shafaet Brady Hussain (TalkToAI Research) bajo licencia Apache 2.0. El modelo está especializado en "Zero Boundary Algebra" (ZBA), un dominio matemático experimental definido por el propio autor que incluye operaciones de espejo y reinicio sobre estados etiquetados, clasificación de rutas a partir de contexto y recuperación de factores de productos de enteros en el rango 1-8.

Se distribuye únicamente en formato GGUF cuantizado (Q4_K_M, 1107,4 MB) para inferencia local con llama.cpp. El modelo base Qwen3-1.7B cuenta con 1.720.574.976 parámetros, y el ajuste se realizó mediante LoRA de rango 16 sobre las proyecciones query, value, attention output y MLP down de sus 28 capas, con 8.716.288 parámetros entrenables.

Su relevancia es acotada y de investigación: el autor reporta resultados muy altos en tareas sintéticas internas (120/120 en prompts de estado y 158/160 en prompts de contexto con el formato exacto de entrenamiento), pero el propio autor advierte que no se ha establecido capacidad de razonamiento general, seguridad ni ventaja cuántica. Es un caso de estudio de especialización estrecha sobre un modelo pequeño, no un modelo de propósito general.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3-1.7B base, ajustado con LoRA rango 16 en 28 capas) |
| Parámetros totales | 1.720.574.976 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens recomendados por el autor (contexto nativo de Qwen3-1.7B no indicado en la información disponible) |
| Tipos de cuantización | Q4_K_M (único archivo publicado; tabla compartida Q6_K para embeddings de entrada y salida) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp build 13335) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-1.7B (commit 70d244cc86ccca08cf5af4e1e306ecf908b1ad5e) y aplica actualizaciones LoRA de rango 16 con 8.716.288 parámetros entrenables sobre las proyecciones query, value, attention output y MLP down en las 28 capas del transformer. El entrenamiento consistió en tres pasadas supervisadas sobre 4.032 ejemplos generados, ejecutadas en una Kaggle Tesla T4, con 244 prompts de desarrollo separados. No se menciona RLHF ni DPO.

Las etiquetas de estado provienen de la referencia ZBA 1.1 del autor; el problema de productos usa enteros del 1 al 8, y las preguntas de qubits emplean cálculos clásicos de fracciones. El checkpoint 3 se seleccionó por precisión media en desarrollo sobre siete familias de tareas, se fusionó a BF16 y se cuantizó con llama.cpp build 13335. El archivo Q4_K_M sustituye dos tablas de precisión completa idénticas por una tabla Q6_K compartida para entrada y salida. Los ejemplos de entrenamiento privados y los checkpoints fuente no se publican.

## Capacidades

- Aplicación de operaciones de espejo (intercambia positivo y negativo, deja neutral sin cambios) y reinicio (fija frontera neutral, preserva profundidad y marca evidencia como comprobada salvo que estuviera rechazada) sobre estados ZBA, con ejecución de izquierda a derecha.
- Clasificación de rutas (STOP, RESET, LOCAL, SYNC) a partir de campos de contexto: evidencia rechazada da STOP; alcanzar el límite o no llegar al mínimo de evidencia da RESET; evidencia elegible da LOCAL en modo offline y SYNC en modo online.
- Recuperación de posibles factores de productos de dos enteros en el rango 1-8.
- Preguntas con cálculos clásicos de fracciones asociadas a qubits.
- Plantilla de chat embebida con respuesta directa (formato corto de 24 tokens de salida en la evaluación).
- No dispone de tool calling, capacidades de agente, visión ni audio según la información disponible.
- El modelo solo lee los campos que se le proporcionan: no inspecciona dispositivos, no ejecuta sincronizaciones, no aplica control de acceso ni certifica decisiones.

## Casos de uso

- Evaluación de investigación en álgebra de frontera cero: el modelo sirve como banco de pruebas para reproducir los resultados del paper del autor sobre operaciones de espejo y reinicio en estados ZBA, con los materiales de evaluación publicados.
- Estudio de especialización estrecha en modelos pequeños: permite medir cuánto rendimiento en un dominio formal se puede obtener con 8,7 millones de parámetros LoRA sobre un modelo de 1,7B, útil para investigar sobreajuste y transferencia de formato.
- Clasificación de rutas en entornos simulados: en un prototipo de enrutamiento offline/online con reglas explícitas de evidencia, el modelo puede asignar etiquetas LOCAL o SYNC a partir de campos estructurados, siempre que la decisión se valide externamente.
- Inferencia local sin red en hardware modesto: el archivo Q4_K_M de 1107,4 MB se ejecuta con llama.cpp en CPU o GPU de consumo, adecuado para demostraciones aisladas sin conexión.
- Generación de datos sintéticos de dominio: el modelo puede producir pares de estado y etiqueta en el formato ZBA para ampliar conjuntos de prueba, dado su rendimiento en el formato de entrenamiento.
- Educación y documentación del formalismo ZBA: útil para ilustrar en artículos o talleres cómo se comportan las operaciones de espejo y reinicio sobre estados concretos, con la advertencia de que las respuestas deben verificarse contra la referencia ZBA 1.1.

## Benchmarks y rendimiento

Resultados reportados por el autor en evaluación interna sintética (824 prompts, con repeticiones de 280 casos; el propio autor indica que están correlacionados):

| Métrica | Q4_K_M | Base Qwen3-1.7B (control con instrucciones completas y gramática restringida) |
|---|---:|---:|
| Prompts de estado (formato de entrenamiento) | 120/120 | 13/120 |
| Prompts de contexto/ruta (formato de entrenamiento) | 158/160 | 82/160 |
| Prompts de estado reformulados | 88/120 | no disponible |
| Prompts de ruta reformulados | 75/160 | no disponible |
| Todas las Q válidas | 37/40 | no disponible |
| Fracciones nacidas | 26/60 | no disponible |
| Ambos modos correctos (13 pares elegibles) | 13/13 | no disponible |
| Ambos modos correctos, reformulados | 0/13 | no disponible |
| Recall de STOP (52 casos con evidencia rechazada) | 50/52 | no disponible |
| Recall de STOP reformulado | 0/52 | no disponible |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el archivo Q4_K_M ocupa 1107,4 MB en disco; el autor indica explícitamente que la memoria en ejecución supera el tamaño del archivo. Con contexto de 2.048 tokens, la huella completa (pesos más KV cache) queda por encima de 1,1 GB, aunque no se publica una cifra exacta.
- GPU recomendadas: no se especifican. El entrenamiento se realizó en una Kaggle Tesla T4; la evaluación se verificó en un PC Windows con backends de GPU y CPU.
- GPU de consumo: cabe en GPUs de consumo con al menos 2-3 GB de VRAM libres, aunque el autor no confirma modelos concretos. El tamaño objetivo "Mobile" corresponde a la variante ZBA-Mobile-0.6B, no a este archivo; el autor advierte que no se han medido RAM de teléfono, latencia, consumo energético ni compatibilidad con apps.
- Opciones de despliegue: llama.cpp (build 13335 o posterior compatible con Qwen3), con cliente de chat compatible con Qwen3; etiqueta endpoints_compatible en el Hub.
- Latencia y throughput: no disponibles. El autor recomienda temperatura 0, contexto inicial de 2.048 tokens, conversación nueva, plantilla embebida sin mensaje de sistema personalizado y límite de 24 tokens de salida para replicar la evaluación.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ZBA-1.7B-GGUF | 1,72B (LoRA 8,7M entrenables) | 2.048 recomendados | 120/120 estado, 158/160 ruta en formato de entrenamiento; 88/120 y 75/160 reformulado | Apache 2.0 | GGUF Q4_K_M en Hugging Face |
| Qwen/Qwen3-1.7B (base) | 1,72B | No indicado en la información disponible | 13/120 estado, 82/160 ruta en el control del autor con instrucciones completas y gramática restringida | Apache 2.0 | Múltiples formatos en Hugging Face |
| ZBA-Mobile-0.6B-GGUF (mismo autor) | No disponible | No disponible | No disponible | No disponible | GGUF en Hugging Face |
| SpectraMind Q (estudio previo del autor) | No disponible | No disponible | No disponible | No disponible | Referencia Zenodo, no es un modelo comparable directo |

## Limitaciones y advertencias

- Sensibilidad extrema a la formulación: al reformular los prompts, la precisión cae de 120/120 a 88/120 en estado y de 158/160 a 75/160 en ruta; el recall de STOP reformulado cae a 0/52 y la coherencia entre modos reformulados a 0/13.
- Dominio artificial y sintético: las tareas ZBA y la regla de enrutamiento son una extensión experimental definida por el autor; el modelo no ha demostrado razonamiento general, seguridad ni ventaja cuántica.
- Riesgo de alucinación en dominios fuera de distribución: el ajuste es estrecho y en inglés; cualquier uso fuera del formato ZBA debe considerarse no fiable.
- Solo inglés: la model card declara únicamente el idioma en.
- El modelo no ejecuta acciones: no inspecciona dispositivos, no sincroniza, no aplica control de acceso ni certifica decisiones; solo lee los campos proporcionados.
- Evaluación interna correlacionada: los 824 prompts incluyen repeticiones de 280 casos, por lo que las puntuaciones no son independientes.
- Contexto recomendado de solo 2.048 tokens y límite de 24 tokens de salida para el formato evaluado.
- Memoria en ejecución superior al tamaño del archivo; no se han medido latencia, consumo energético ni rendimiento en móvil.
- Licencia Apache 2.0: permite uso comercial, pero la falta de validación fuera del dominio sintético hace desaconsejable su despliegue en producción sin evaluación propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shafire/ZBA-1.7B-GGUF
- Archivo Q4_K_M: https://huggingface.co/shafire/ZBA-1.7B-GGUF/resolve/main/ZBA-1.7B-Q4_K_M.gguf?download=true
- Working paper (PDF): https://huggingface.co/shafire/ZBA-1.7B-GGUF/resolve/main/zero-boundary-algebra-small-language-models.pdf
- Materiales de evaluación: https://huggingface.co/shafire/ZBA-1.7B-GGUF/resolve/main/ZBA-evaluation.zip
- Checksums: https://huggingface.co/shafire/ZBA-1.7B-GGUF/blob/main/SHA256SUMS
- Variante Mobile 0.6B: https://huggingface.co/shafire/ZBA-Mobile-0.6B-GGUF
- Modelo base Qwen3-1.7B: https://huggingface.co/Qwen/Qwen3-1.7B/tree/70d244cc86ccca08cf5af4e1e306ecf908b1ad5e
- Referencia ZBA 1.1: https://github.com/ResearchForumOnline/research/tree/main/artifacts/zba-1.1
- TalkToAI Research: https://talktoai.org/research/
- ORCID del autor: https://orcid.org/0009-0003-3420-7544
- Product problem (DOI): https://doi.org/10.5281/zenodo.25303251
- SpectraMind Q recursive study (DOI): https://doi.org/10.5281/zenodo.25304887
