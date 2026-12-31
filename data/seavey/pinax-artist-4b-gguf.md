# seavey/Pinax-Artist-4B-GGUF

## Resumen

Pinax Artist 4B es un modelo experimental de generación de texto en chino, desarrollado por el proyecto Pinax, que actúa como "dibujante de pizarra en tiempo real". Dado un requisito del usuario, evidencia pública reciente y la imagen anterior, el modelo produce un JSON de diagrama corto o una instrucción de omisión; el renderizado final lo realiza la aplicación anfitriona. No es un modelo de propósito general, sino un componente especializado dentro de un protocolo de diagramación en vivo.

El modelo se construye sobre la versión cuantizada en 4 bits con MLX de Qwen3-4B-Instruct-2507, un transformer de 4B parámetros con 4096 tokens de contexto de referencia. Sobre esa base se aplicó un LoRA de rango 8 en las proyecciones de query, value y output de las últimas 12 capas de atención, entrenado con 1600 conversaciones sintéticas generadas por Codex. Los incrementos del ajuste fino se fusionaron en los pesos y se convirtieron a GGUF con precisión mixta Q4_1/FP16/FP32, de modo que no requiere cargar un adaptador aparte.

Su relevancia radica en que ilustra un patrón de especialización estrecha: un modelo pequeño, con licencia Apache 2.0 y formato GGUF, orientado a una tarea acotada de salida estructurada en lugar de a la conversación abierta. Es un caso de estudio útil para quienes diseñan agentes con salidas JSON verificables y restricciones de cómputo en equipos domésticos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3-4B-Instruct-2507) con LoRA fusionado en las últimas 12 capas de atención |
| Parametros totales | 4B (según el nombre del modelo; recuento de parámetros no verificado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens (contexto de prueba recomendado por el autor) |
| Tipos de cuantizacion | GGUF con precisión mixta Q4_1, FP16 y FP32 |
| Idiomas soportados | chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (tamaño del repo: 2.9 GB) |

## Arquitectura y entrenamiento

La base es Qwen3-4B-Instruct-2507 en su variante cuantizada a 4 bits con MLX. Sobre ella se entrenó un LoRA de rango 8 aplicado a las proyecciones de query, value y output de las últimas 12 capas de atención. El entrenamiento partió de la segunda versión del modelo y el checkpoint final se seleccionó en el paso 200 mediante un conjunto de validación independiente. Los deltas del LoRA se fusionaron en los pesos base antes de exportar a GGUF.

Los datos de entrenamiento de la tercera versión consisten en 1600 conversaciones sintéticas generadas con Codex: 840 provienen de 168 tareas continuas, 336 simulan un paso previo omitido o la ausencia de diagrama anterior, y 424 se destinan a preservar capacidades tempranas. El conjunto de validación tiene 100 ejemplos y no se emplearon sesiones reales de usuarios. La evaluación principal se realizó con 8 grupos de 5 pasos cada uno, observando diagrama inicial, actualizaciones posteriores y omisiones. No se documenta uso de RLHF ni DPO.

## Capacidades

- Generación de diagramas cortos en formato JSON bajo el protocolo de diagramación en vivo de Pinax.
- Decisión de omisión (skip) cuando no procede actualizar el diagrama.
- Condicionamiento sobre la imagen anterior y sobre evidencia pública reciente serializada en el prompt.
- Salida estructurada pensada para ser validada y renderizada por la aplicación anfitriona.
- No se ha probado en programación general, tool calling, animación, pizarras completas ni otros idiomas distintos del chino.
- No se documentan capacidades de visión, audio, modo de razonamiento extendido ni etiquetas think.

## Casos de uso

- Pizarras explicativas en tiempo real: el modelo recibe la consulta del usuario y la evidencia disponible y devuelve un JSON de diagrama que el host renderiza, actualizando la pizarra paso a paso con capacidad de omitir cuando no hay cambios relevantes.
- Asistentes educativos con soporte visual: integrado en una aplicación de tutoría, genera esquemas breves de causa-efecto o secuencias numeradas en chino para acompañar explicaciones, con la ventaja de que la salida es verificable antes de mostrarse.
- Paneles de seguimiento de evidencia: en herramientas que recopilan fuentes públicas, el modelo propone actualizaciones gráficas incrementales y el host valida citas textuales, estructura y orden de eventos antes de renderizar.
- Prototipado de agentes con salida estructurada: sirve como ejemplo de pipeline donde un LLM pequeño produce JSON restringido y el sistema externo aplica validación de esquema, estados de propuesta y control de errores con fallback a la imagen previa.
- Despliegue local en equipos domésticos: al estar en GGUF con cuantización Q4_1 y ocupar 2.9 GB de repositorio, puede ejecutarse con llama.cpp u Ollama en máquinas sin GPU dedicada, aunque el autor advierte que el rendimiento debe medirse en la máquina objetivo.
- Investigación sobre especialización con LoRA: el modelo documenta un flujo completo (base cuantizada, LoRA de rango bajo, fusión de pesos, exportación GGUF) replicable para otras tareas acotadas de generación estructurada.
- Evaluación de protocolos de diagramación: los 8 grupos de 5 pasos del conjunto de prueba permiten estudiar cómo se comporta un modelo pequeño ante actualizaciones incrementales y omisiones controladas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor describe una evaluación propia con 8 grupos de 5 pasos (diagrama inicial, actualizaciones y omisiones) realizada con MLX, pero no se proporcionan métricas numéricas.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; con un repo GGUF de 2.9 GB en precisión mixta Q4_1/FP16/FP32, la inferencia cabe holgadamente en GPUs de 8 GB o menos, aunque el autor no publica cifras.
- GPU recomendadas: no disponibles; el autor indica que el entrenamiento y la comparación formal se hicieron con MLX (Apple Silicon) y que el rendimiento en otras plataformas puede variar.
- GPU de consumo: por tamaño, es plausible en RTX 3060, RTX 4060, RTX 4090 y similares, así como en Mac con Apple Silicon; debe verificarse en la máquina objetivo.
- Opciones de despliegue: llama.cpp, Ollama y otros runtimes compatibles con GGUF; el modelo está marcado como compatible con endpoints.
- Latencia y throughput: no disponibles; el autor recomienda medir en el hardware destino.
- Configuración sugerida: temperatura 0, máximo 384 tokens generados, contexto de 4096 tokens, una sola aplicación de la plantilla de chat integrada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pinax Artist 4B | 4B | 4096 tokens (recomendado) | Diagramas JSON en chino bajo protocolo Pinax | Apache 2.0 | GGUF en Hugging Face |
| Qwen3-4B-Instruct-2507 | 4B | no disponible en esta ficha | Instrucción general multilingüe | Apache 2.0 | Hugging Face (varias cuantizaciones) |
| mlx-community/Qwen3-4B-Instruct-2507-4bit | 4B | no disponible en esta ficha | Base cuantizada en MLX | Apache 2.0 | Hugging Face |

La comparación se limita a la familia Qwen3-4B porque no se dispone de datos de otros modelos especializados en diagramación JSON en chino. Frente a la base, Pinax Artist restringe el dominio y el idioma a cambio de una salida estructurada más predecible dentro de su protocolo.

## Limitaciones y advertencias

- Modelo experimental y de alcance estrecho: no se ha probado en programación general, tool calling, animación, pizarras completas ni idiomas distintos del chino.
- Riesgo de errores de contenido: puede representar causalidades incorrectas, confundir números y unidades, omitir condiciones o dejar conclusiones antiguas en la pizarra.
- No debe usarse para ejecutar acciones automáticamente a partir del diagrama generado.
- El host debe validar citas textuales, estructura, estado de las propuestas y orden de eventos; ante errores o timeouts conviene conservar la imagen anterior y mostrar la evidencia original al usuario.
- Al recibir nueva evidencia, la imagen previa no debe interpretarse como conclusión vigente.
- Sesgos conocidos: no disponibles; no se documenta análisis de sesgos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor remite al archivo LICENSE adjunto y no se detallan condiciones adicionales.
- El rendimiento en GGUF sobre hardware distinto de MLX puede diferir del observado en entrenamiento y evaluación.
- El recuento de parámetros no está verificado y no debe inferirse VRAM a partir de él.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/seavey/Pinax-Artist-4B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Versión cuantizada en MLX del modelo base: https://huggingface.co/mlx-community/Qwen3-4B-Instruct-2507-4bit/tree/50d427756c6b1b2fe0c0a10f67fbda1fc8e82c1b
