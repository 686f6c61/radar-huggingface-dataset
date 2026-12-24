# WUrbane/vartrace-multipass-130m

## Resumen

VarTrace Multipass 130M es un paquete de 16 modelos de 130M de parámetros publicados por WUrbane como parte del benchmark RebindEval, orientado a estudiar si un modelo aprende a ejecutar un procedimiento de razonamiento o simplemente memoriza los datos de entrenamiento. La tarea VarTrace consiste en resolver problemas aritméticos con variables enlazadas por reglas (asignaciones y reasignaciones módulo 23) y evaluar el modelo tanto con números nuevos (Seen) como con nombres entrenados situados en roles que nunca ocuparon (Rebind).

Cada uno de los 16 modelos parte de un checkpoint preentrenado de 130M con AdamW o con Muon (10B tokens de preentrenamiento) y se ajusta fino sobre un bloque de VarTrace con AdamW o Muon durante 1, 2, 4 u 8 épocas, reiniciando siempre desde el checkpoint preentrenado. El interés actual del paquete es que proporciona una matriz controlada (2 orígenes × 2 optimizadores × 4 pasadas) para comparar cómo AdamW y Muon divergen en generalización cuando se repiten las épocas.

Se trata de un artefacto de investigación, no de un modelo de propósito general: su licencia es `other` (base-model-terms) y sus pesos están en safetensors dentro de subcarpetas del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Llama (transformer decoder-only), 32 capas, hidden size 512, MLP 2048, 8 cabezas |
| Parametros totales | 265,6 M (134,3 M sin embeddings) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible; los ejemplos usan `torch.float32` |
| Idiomas soportados | Ingles (`en`) |
| Licencia | `other` / base-model-terms |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

Arquitectura Llama clásica de 130M: 32 capas decoder-only con hidden size 512, tamaño de MLP 2048 y 8 cabezas de atención. Los checkpoints base (`OptimizerStudy/adamw_130m_4` y `OptimizerStudy/muon_130m_4`) fueron preentrenados sobre 10B tokens, uno con AdamW y otro con Muon, lo que permite separar el efecto del optimizador en preentrenamiento del efecto en ajuste fino.

El ajuste fino se realiza sobre el bloque VarTrace del dataset `WUrbane/vartrace-v1` con cuatro configuraciones de épocas (1, 2, 4 y 8), lo que corresponde a 682, 1.364, 2.728 y 5.456 pasos respectivamente. Las tasas de aprendizaje son 1e-4 (AdamW source → AdamW), 1e-3 (AdamW source → Muon), 3e-5 (Muon source → AdamW) y 3e-4 (Muon source → Muon). Cada ejecución parte del checkpoint preentrenado, de modo que las 16 subcarpetas son modelos completos e independientes.

La evaluación sigue el protocolo RebindEval: decodificación greedy, sin token de inicio de secuencia y con hasta 256 tokens nuevos. El objetivo es medir si el modelo ejecuta el cómputo aprendido frente a la memoria de los nombres y números vistos durante el entrenamiento.

## Capacidades

- Generación de texto autoregresiva en inglés con el formato de la tarea VarTrace (listado de variables y solución paso a paso).
- Resolución de problemas aritméticos con variables enlazadas y reasignaciones módulo 23.
- Ejecución de un procedimiento de razonamiento multi-paso sobre cadenas de asignaciones.
- Evaluación de generalización bajo cambio de números (Seen) y de roles de variables (Rebind).
- No incluye tool calling, function calling, visión, audio ni modo de razonamiento con etiquetas think.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Investigación sobre optimizadores: comparar AdamW y Muon en ajuste fino controlado usando las 16 subcarpetas como matriz experimental, con el mismo dataset y distinto número de épocas.
- Estudio de memorización frente a generalización: evaluar en Seen y Rebind para detectar si el modelo resuelve el procedimiento o reproduce los nombres entrenados.
- Análisis de sobreajuste por épocas: medir la degradación o mejora en Rebind al pasar de 1 a 8 épocas sobre el mismo bloque VarTrace.
- Reproducción de resultados del paper RebindEval: cargar cada subcarpeta con `AutoModelForCausalLM` y ejecutar el prompt de ejemplo con decodificación greedy.
- Base para experimentos de enlazado de variables: usar el checkpoint de 130M como punto de partida para nuevas tareas sintéticas de binding.
- Docencia y prototipado en entornos con recursos limitados: un modelo de 265,6M en float32 ocupa alrededor de 1 GB de pesos, por lo que cabe en cualquier GPU consumer y permite experimentos rápidos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card remite al paper (sección *Why the Deficit Arises* y apéndice *Repeated Training*) y al dataset `WUrbane/rebindeval-results`, pero no incluye cifras concretas de exactitud en la información proporcionada.

## Requisitos de hardware

- VRAM estimada: en float32, alrededor de 1 GB para los 265,6M de parámetros (el ejemplo de la model card carga con `torch_dtype=torch.float32`); el repositorio completo con las 16 subcarpetas ocupa 17,0 GB.
- GPU recomendadas: cualquier GPU consumer (GTX 16xx, RTX 20xx/30xx/40xx) es suficiente; A100 o H100 no son necesarias.
- Cabe en GPU consumer: sí, con holgura.
- Opciones de despliegue: `transformers` con `AutoModelForCausalLM` y `AutoTokenizer` indicando `subfolder`; no se documentan configuraciones para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el protocolo de evaluación usa decodificación greedy con `max_new_tokens=256`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VarTrace Multipass 130M | 265,6 M totales (134,3 M sin embeddings) | No disponible | Ajuste fino sintético para estudio de optimizadores y binding | base-model-terms | Hugging Face, 16 subcarpetas |
| OptimizerStudy/adamw_130m_4 | 130M (checkpoint base) | No disponible | Preentrenamiento con AdamW sobre 10B tokens | No disponible | Hugging Face |
| OptimizerStudy/muon_130m_4 | 130M (checkpoint base) | No disponible | Preentrenamiento con Muon sobre 10B tokens | No disponible | Hugging Face |

No se dispone de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Modelo de investigación entrenado sobre datos sintéticos de una tarea muy concreta (VarTrace); no es apto para uso general.
- Riesgo alto de sobreajuste y de memorización de nombres y números, que es precisamente lo que el benchmark RebindEval mide.
- Solo soporta inglés y el formato exacto de prompt de la tarea; la decodificación debe ser greedy y sin token BOS, como en entrenamiento y evaluación.
- Licencia `other` (base-model-terms): es necesario revisar los términos del modelo base antes de cualquier uso comercial.
- Longitud de contexto no documentada en la información disponible.
- Cada subcarpeta es un modelo independiente; cargar el repositorio completo requiere 17,0 GB y seleccionar explícitamente el `subfolder`.
- No se han publicado métricas de rendimiento en la información proporcionada; cualquier afirmación sobre calidad debe contrastarse con el paper y el dataset de resultados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WUrbane/vartrace-multipass-130m
- Página del proyecto RebindEval: https://wenbinwang12.github.io/RebindEval/
- Código en GitHub: https://github.com/WenbinWang12/RebindEval
- Colección de modelos RebindEval: https://huggingface.co/collections/WUrbane/rebindeval-models-6b02e99f64daa99e5a95a36a
- Dataset VarTrace v1: https://huggingface.co/datasets/WUrbane/vartrace-v1
- Registros de evaluación: https://huggingface.co/datasets/WUrbane/rebindeval-results
- Modelo base AdamW: https://huggingface.co/OptimizerStudy/adamw_130m_4
- Modelo base Muon: https://huggingface.co/OptimizerStudy/muon_130m_4
