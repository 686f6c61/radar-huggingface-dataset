# WUrbane/vartrace-multipass-520m

## Resumen

VarTrace Multipass 520M es una colección de 16 modelos de lenguaje afinados publicados por WUrbane dentro del proyecto de investigación RebindEval, un benchmark diseñado para medir si un modelo que ha aprendido a resolver problemas de razonamiento generados por reglas ejecuta realmente el cómputo aprendido o, por el contrario, depende de la memorización. La tarea VarTrace plantea problemas de aritmética modular con variables nombradas y reasignaciones, lo que permite distinguir entre resolver con los números vistos en entrenamiento ("Seen") y resolver con nombres entrenados trasladados a roles que nunca ocuparon ("Rebind").

Los 16 modelos parten de dos checkpoints base de 520M preentrenados con 42.000 millones de tokens, uno con AdamW y otro con Muon, y se afinan con uno de esos dos optimizadores durante 1, 2, 4 u 8 épocas (de 682 a 5.456 pasos) sobre un bloque de VarTrace. Cada subcarpeta del repositorio contiene un modelo completo e independiente, con pesos, configuración, tokenizador, model card y un fichero EXPORT.json.

El interés del lanzamiento es metodológico y de investigación sobre optimizadores: permite comparar sistemáticamente cómo la elección de AdamW o Muon durante preentrenamiento y afinado, y el número de épocas repetidas, afecta a la capacidad de generalización composicional frente a la memorización. No es un modelo orientado a uso general en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama: 32 capas, hidden size 1.024, MLP de 4.096, 16 cabezas de atención |
| Parametros totales | 799,6 M (536,9 M sin embeddings) |
| Parametros activos | No aplica: no es un modelo MoE |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los pesos se publican en safetensors; no se documentan versiones cuantizadas) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | `other` / `base-model-terms` (términos heredados del modelo base) |
| Formato de pesos | safetensors (biblioteca `transformers`) |

Detalles adicionales del repositorio: 16 subcarpetas, una por combinación de fuente de preentrenamiento (AdamW o Muon), optimizador de afinado (AdamW o Muon) y épocas (1, 2, 4 u 8). Tamaño total del repositorio: 51,2 GB. Modelos base: `OptimizerStudy/adamw_520m_4` (commit `7e6e842fee2e`) y `OptimizerStudy/muon_520m_4` (commit `a30dc82601fb`).

## Arquitectura y entrenamiento

La arquitectura es un transformer causal de tipo Llama de 520M (799,6 M de parámetros totales, 536,9 M no-embedding) con 32 capas, dimensión oculta de 1.024, MLP de 4.096 y 16 cabezas de atención. Los dos checkpoints base se preentrenaron sobre 42.000 millones de tokens, uno con AdamW y otro con Muon. Sobre cada uno se realizaron afinados con tasa de aprendizaje fija según la combinación: con AdamW se usó 3e-5 cuando la fuente era AdamW y 3e-6 cuando la fuente era Muon; con Muon se usó 1e-3 desde fuente AdamW y 1e-4 desde fuente Muon.

El dataset de afinado es `WUrbane/vartrace-v1`, cuyo contenido es sintético y generado por reglas: problemas de aritmética modular (por ejemplo, módulo 23) con variables nombradas y reasignaciones entre roles. Cada corrida parte de nuevo del checkpoint preentrenado y repite el mismo bloque de entrenamiento 1, 2, 4 u 8 épocas (682, 1.364, 2.728 y 5.456 pasos respectivamente). No se documenta en la información disponible el uso de RLHF, DPO ni técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto causal en inglés y resolución de problemas de razonamiento aritmético con variables y reasignaciones (tarea VarTrace).
- Evaluación controlada de generalización: distinguir entre resolución basada en reglas ("Seen", con números nuevos) y reutilización de vínculos memorizados ("Rebind", con nombres entrenados en roles nuevos).
- Comparación experimental de optimizadores (AdamW frente a Muon) y de regímenes de entrenamiento repetido (de 1 a 8 épocas).
- No se documenta soporte de tool calling, function calling, uso como agente, razonamiento multi-paso genérico, visión, audio, modo de razonamiento explícito ni capacidades multilingües más allá del inglés.
- El repo está marcado como compatible con endpoints (`endpoints_compatible`) y como `text-generation`.

## Casos de uso

- Investigación sobre optimizadores: comparar los 16 puntos experimentales (fuente y optimizador de afinado, número de épocas) para medir el diferencial de rendimiento entre problemas Seen y Rebind, y así estudiar cuándo el entrenamiento repetido no cierra la brecha de generalización.
- Estudio de memorización frente a composición: usar los modelos afinados 8 épocas frente a los de 1 época para caracterizar el punto en el que el modelo pasa de ejecutar el procedimiento a memorizar los vínculos de variables.
- Reproducción de resultados del benchmark RebindEval: ejecutar el prompt de ejemplo con decodificación greedy y `add_special_tokens=False`, tal como indica la model card, y comparar con la solución de referencia para validar el pipeline de evaluación.
- Banco de pruebas de generalización composicional en modelos pequeños: servir como baseline controlado de 520M para futuros experimentos de binding de variables frente a modelos más grandes o con arquitecturas distintas.
- Docencia y análisis de entrenamiento: usar la matriz de subcarpetas para estudiar el efecto de tasas de aprendizaje dependientes del optimizador (3e-5 frente a 3e-6 para AdamW; 1e-3 frente a 1e-4 para Muon) sin necesidad de reentrenar.
- Validación de infraestructura de evaluación: el tamaño de 520M permite ejecutar inferencia en una sola GPU para comprobar la corrección de scripts de evaluación (greedy, sin token BOS) antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card referencia el artículo de RebindEval y las secciones "Why the Deficit Arises" y "Repeated Training", y apunta a un dataset de registros de evaluación (`WUrbane/rebindeval-results`), pero no incluye cifras concretas en la información proporcionada.

## Requisitos de hardware

- Los pesos se publican en safetensors en precisión completa/float32; con 799,6 M de parámetros en float32 el modelo ocupa aproximadamente 3,2 GB de memoria, y en bf16/fp16 unos 1,6 GB.
- Con activaciones y la caché KV de generación, la inferencia completa cabe cómodamente en GPU de consumo con 8 GB o más (por ejemplo, RTX 3060 Ti, RTX 3070, RTX 4060 Ti, RTX 4070, RTX 4090), así como en RTX 3090, A100 o H100.
- Opciones de despliegue: `transformers` es la vía documentada en la model card (`AutoModelForCausalLM` con `subfolder` por modelo). No se documentan lanzadores específicos como vLLM, llama.cpp, Ollama o TGI, ni conversiones GGUF.
- Latencia y throughput: no disponibles. La model card indica decodificación greedy con `max_new_tokens=256` para el prompt de ejemplo, sin cifras de velocidad.
- Nota de almacenamiento: el repositorio completo ocupa 51,2 GB porque contiene los 16 modelos; conviene descargar solo la subcarpeta necesaria.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Uso previsto |
|---|---|---|---|---|---|
| WUrbane/vartrace-multipass-520m | 799,6 M totales (536,9 M no-embedding) | No disponible | Inglés | `base-model-terms` (`other`) | Investigación en RebindEval; afinado sobre VarTrace |
| OptimizerStudy/adamw_520m_4 | 520M (misma arquitectura Llama) | No disponible | No disponible | No disponible | Preentrenamiento con AdamW, 42B tokens; modelo base |
| OptimizerStudy/muon_520m_4 | 520M (misma arquitectura Llama) | No disponible | No disponible | No disponible | Preentrenamiento con Muon, 42B tokens; modelo base |
| Otras alternativas de 520M de propósito general | No disponible en la información proporcionada | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de rendimiento comparativos en la información proporcionada; la comparativa se limita a parámetros, licencia y relación con los modelos base.

## Limitaciones y advertencias

- Sesgos: los modelos se afinan exclusivamente sobre datos sintéticos generados por reglas (VarTrace, aritmética modular con variables nombradas), por lo que el dominio de validez es muy restringido y no deben usarse para tareas conversacionales o de conocimiento general.
- Riesgo de alucinación: relevante aquí en la forma específica de memorización de vínculos de variables en lugar de ejecución del procedimiento; el propio diseño del benchmark (Seen frente a Rebind) busca detectar este fenómeno.
- Idioma: solo inglés (`en`); no hay evidencia de capacidades multilingües.
- Longitud de contexto: no disponible; no se documenta ventana máxima ni posición de tokens de relleno, y la model card indica explícitamente no añadir token de inicio de secuencia (`add_special_tokens=False`) durante la inferencia.
- Licencia: `other` con nombre `base-model-terms`, heredada de los modelos base. No se especifican los términos concretos en la información disponible, por lo que deben revisarse antes de cualquier uso comercial.
- Advertencia de producción: se trata de artefactos de investigación (0 descargas y 1 like en el momento de la ficha); no hay evidencia de robustez fuera del benchmark ni de evaluación de seguridad.
- Los 16 modelos comparten el mismo prompt de evaluación; mezclar subcarpetas o usar una configuración distinta a la de entrenamiento (por ejemplo, añadiendo BOS o sampling) puede invalidar la comparación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WUrbane/vartrace-multipass-520m
- Modelo base AdamW: https://huggingface.co/OptimizerStudy/adamw_520m_4
- Modelo base Muon: https://huggingface.co/OptimizerStudy/muon_520m_4
- Dataset de afinado: https://huggingface.co/datasets/WUrbane/vartrace-v1
- Dataset de registros de evaluación: https://huggingface.co/datasets/WUrbane/rebindeval-results
- Colección RebindEval: https://huggingface.co/collections/WUrbane/rebindeval-models-6b02e99f64daa99e5a95a36a
- Página del proyecto: https://wenbinwang12.github.io/RebindEval/
- Código en GitHub: https://github.com/WenbinWang12/RebindEval
