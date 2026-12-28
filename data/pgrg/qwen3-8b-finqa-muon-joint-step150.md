# PGRG/Qwen3-8B-FinQA-Muon-Joint-step150

## Resumen

Qwen3-8B-FinQA-Muon-Joint-step150 es un checkpoint de investigación en precisión BF16 obtenido mediante ajuste fino con GRPO sobre el modelo base Qwen/Qwen3-8B. Lo publica el usuario PGRG en Hugging Face y su objetivo es evaluar razonamiento financiero: el entrenamiento se realizó durante 150 pasos sobre 7.528 preguntas de entrenamiento del conjunto MMOPD Finance, dejando FinQA como conjunto de evaluación retenido. Cada paso utiliza 32 preguntas con 8 respuestas por pregunta y semilla de entrenamiento 42.

El interés técnico principal está en el algoritmo de optimización: las 252 matrices de proyección de atención y MLP se actualizan con Muon en FP32 a matriz completa (learning rate 4e-06, momento de Nesterov 0,95, cinco iteraciones de Newton–Schulz y escala 0,2 veces la raíz cuadrada de la dimensión mayor de la matriz), mientras que embeddings, cabeza de salida y normalizaciones usan AdamW a 1e-6. Los gradientes se calculan conjuntamente sobre prompt y respuesta y se propagan por toda la red.

Con 8.190.735.360 parámetros y un repositorio de 16,4 GB, es un modelo de 8B orientado a generación de texto y conversación, con licencia Apache 2.0. Es relevante como referencia reproducible de cómo afecta Muon al ajuste fino con RL en tareas de razonamiento numérico y financiero, no como modelo listo para producción: no publica métricas de evaluación ni idiomas declarados en los metadatos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3-8B; detalles internos no disponibles en la ficha) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponibles; el checkpoint se publica en BF16 |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-8B y se ajusta con GRPO (Group Relative Policy Optimization) durante 150 pasos sobre 7.528 preguntas de entrenamiento del conjunto MMOPD Finance. Cada paso muestrea 32 preguntas y genera 8 respuestas por pregunta, con semilla 42. El conjunto FinQA queda fuera del entrenamiento y se emplea como evaluación de razonamiento financiero.

La innovación destacable es el esquema de optimización híbrido. Los gradientes se calculan en posiciones conjuntas de prompt y respuesta, propagándose por toda la red. Las 252 matrices de proyección de atención y MLP se actualizan con Muon en FP32 a matriz completa, con learning rate 4e-06, momento de Nesterov 0,95, cinco iteraciones de Newton–Schulz y una escala de 0,2 veces la raíz cuadrada de la dimensión mayor de la matriz. Embeddings, cabeza de salida y capas de normalización usan AdamW con learning rate 1e-6. Se aplica recorte global de gradiente de 1,0 y weight decay de 0,01. No se indica en la información disponible si hubo fases adicionales de RLHF o DPO, ni la composición detallada del dataset.

## Capacidades

- Generación de texto y conversación multi-turno, según la pipeline declarada (text-generation, conversational).
- Razonamiento financiero y numérico, objetivo declarado del ajuste con GRPO sobre preguntas de MMOPD Finance y evaluación en FinQA.
- Razonamiento de múltiples pasos, presumiblemente con modo de pensamiento heredado de Qwen3, aunque la ficha no lo detalla.
- Compatibilidad con la librería transformers y con Text Generation Inference (tag text-generation-inference).
- Compatibilidad con endpoints (tag endpoints_compatible).
- Soporte de tool calling, agentes, visión, audio o capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Evaluación de investigación en razonamiento financiero: usar FinQA como conjunto retenido para medir cuánto mejora GRPO con Muon frente al Qwen3-8B original en preguntas sobre estados financieros.
- Reproducción de experimentos de optimización: replicar el ajuste con GRPO y Muon (learning rate 4e-06, 150 pasos, 32 preguntas por paso, 8 respuestas) para estudiar la estabilidad del entrenamiento en modelos de 8B.
- Análisis de documentos financieros en prototipos internos: el ajuste específico en preguntas de finanzas lo hace candidato para extraer y razonar sobre cifras de informes, aunque sin métricas publicadas debe validarse antes de cualquier uso.
- Banco de pruebas para comparar optimizadores: el checkpoint en BF16 permite contrastar Muon frente a AdamW en el mismo presupuesto de pasos y datos.
- Generación de respuestas de referencia en anotación: producir borradores de respuesta a preguntas financieras que luego revisa un analista humano.
- Integración en pipelines de evaluación con TGI: al ser compatible con Text Generation Inference y endpoints, se puede desplegar para medir latencia y calidad en entornos controlados de laboratorio.
- Estudio de gradientes conjuntos prompt-respuesta: su configuración de gradientes en posiciones conjuntas lo hace útil para analizar cómo influye el cálculo de gradiente en el ajuste con RL.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona FinQA como conjunto de evaluación retenido, pero no incluye puntuaciones.

## Requisitos de hardware

- VRAM estimada en BF16: en torno a 16,4 GB solo para pesos, más memoria para el contexto y la caché KV; con cuantización de 8 bits bajaría a unos 8-9 GB y a 4-5 GB en 4 bits (estimaciones orientativas, no publicadas por el autor).
- GPU recomendadas para BF16: A100 40 GB, H100 80 GB o L40S; en consumer, una RTX 4090 de 24 GB puede alojar los pesos en BF16 con margen limitado para contexto largo.
- Cabe en GPU de consumo en cuantización de 4 u 8 bits (por ejemplo RTX 3090/4090 o GPUs de 12-16 GB), siempre que se disponga de una conversión a GGUF que la ficha no proporciona.
- Opciones de despliegue: transformers, Text Generation Inference (tag text-generation-inference) y endpoints compatibles; llama.cpp u Ollama requerirían cuantizar el modelo previamente.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-8B-FinQA-Muon-Joint-step150 | 8.190.735.360 | No disponible | Ajuste GRPO con Muon para razonamiento financiero | Apache 2.0 | Hugging Face, sin descargas ni likes registrados |
| Qwen/Qwen3-8B (base) | Aproximadamente 8B | No disponible en esta ficha | Modelo generalista de Qwen | Apache 2.0 | Hugging Face |
| Otros ajustes financieros de 8B | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de rendimiento del checkpoint que permitan una comparación cuantitativa con alternativas; la única referencia fiable es el propio Qwen3-8B del que deriva.

## Limitaciones y advertencias

- Es un checkpoint de investigación: la model card lo etiqueta explícitamente como "research checkpoint", sin validación de producción ni métricas publicadas.
- Riesgo de alucinación en cifras financieras: al no haber resultados de FinQA, no se puede cuantificar la fiabilidad numérica; en aplicaciones reales requiere verificación humana.
- Sesgos conocidos: no documentados en la información disponible; al heredar el preentrenamiento de Qwen3-8B, arrastra los sesgos de su corpus, que tampoco se detallan.
- Idiomas soportados no declarados en los metadatos: no se puede asumir un rendimiento multilingüe verificado.
- Longitud de contexto no indicada en la ficha: debe consultarse la configuración del modelo antes de desplegarlo en tareas de contexto largo.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3-8B y de los datos de entrenamiento (MMOPD Finance) antes de un uso productivo.
- Solo se distribuye en BF16: no hay versiones GGUF ni cuantizadas publicadas, lo que limita el despliegue en hardware de consumo sin conversión propia.
- Sin descargas ni likes en el Hub, y creado y actualizado el mismo día: no existe evidencia comunitaria de uso ni de calidad.

## Enlaces

- [Hugging Face: PGRG/Qwen3-8B-FinQA-Muon-Joint-step150](https://huggingface.co/PGRG/Qwen3-8B-FinQA-Muon-Joint-step150)
- Modelo base: [Qwen/Qwen3-8B](https://huggingface.co/Qwen/Qwen3-8B)
- Paper de referencia para el optimizador Muon: no disponible en la información proporcionada.
- Repositorios, demos o blogs del autor: no disponibles en la información proporcionada.
