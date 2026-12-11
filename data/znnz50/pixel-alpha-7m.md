# Znnz50/pixel-alpha-7M

## Resumen

Pixel Alpha 7M es un modelo de lenguaje causal autorregresivo de 7,39 millones de parámetros desarrollado por el usuario Znnz50 y publicado en Hugging Face. Se trata de un experimento de eficiencia computacional: el modelo fue entrenado desde cero en un único acelerador Google Cloud TPU v5e-1 durante aproximadamente 40 minutos, lo que lo sitúa en la categoría de modelos de juguete (toy models) orientados a la investigación y al prototipado rápido más que a usos en producción.

El entrenamiento se configuró con un schedule de learning rate de 100.000 pasos, pero se detuvo en el paso 7.000 al alcanzar una pérdida de validación de 2,3156 y una perplejidad de validación de 10,13. Esto indica que el modelo está muy lejos de converger y que su calidad de generación será limitada. La model card no documenta la arquitectura interna más allá de etiquetarlo como "causal language model" y el tag `hybrid_lexical` sugiere algún componente léxico híbrido, pero no se aportan detalles.

Su relevancia es fundamentalmente metodológica: demuestra que es posible entrenar un modelo de lenguaje desde cero con recursos mínimos (una sola TPU v5e-1, menos de una hora) y sirve como banco de pruebas para experimentos de tokenización, schedules de entrenamiento y arquitecturas ligeras. No es un modelo apto para tareas reales de generación de texto de calidad.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal autorregresivo (etiquetado como "hybrid_lexical", sin más detalle) |
| Parámetros totales | 7.391.379 (7,39 M) |
| Parámetros activos | no disponible (no es MoE según la información) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos en safetensors; cuantización a GGUF no documentada) |
| Idiomas soportados | inglés (en) |
| Licencia | no disponible |
| Formato de pesos | safetensors, con `custom_code` (requiere cargar código propio del repo) |

## Arquitectura y entrenamiento

La model card describe el modelo como un "autoregressive causal language model" entrenado desde cero. El tag `hybrid_lexical` y la presencia de `custom_code` en el repositorio indican que la implementación no es un transformer estándar de Hugging Face, sino una arquitectura personalizada que probablemente combina capas transformer con algún mecanismo léxico o de embeddings híbridos. No se especifican el número de capas, dimensiones ocultas, número de cabezas de atención ni el tamaño del vocabulario.

El entrenamiento se realizó en una sola TPU v5e-1 con un schedule de learning rate de 100.000 pasos, detenido en el paso 7.000 con un learning rate de 1,19e-03. La pérdida de validación final fue de 2,3156 y la perplejidad de 10,13, con una norma de gradiente de 0,43 en el último paso registrado. No se documenta el volumen de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF, DPO o instrucción. Tampoco se mencionan innovaciones técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto autoregresiva básica en inglés, limitada por el escaso entrenamiento (7.000 pasos de 100.000).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidad multilingüe: solo inglés según la model card.
- No se documentan capacidades especiales (thinking mode, visión, audio).
- El tag `hybrid_lexical` sugiere un posible manejo léxico específico, pero no se detalla su comportamiento.

## Casos de uso

- Experimentación académica con arquitecturas ligeras: sirve para reproducir el pipeline de entrenamiento en una sola TPU v5e-1 y estudiar el efecto de schedules de learning rate y paradas tempranas.
- Banco de pruebas de tokenizadores: al ser un modelo pequeño con `custom_code`, permite validar tokenizadores híbridos o léxicos antes de escalar a modelos mayores.
- Pruebas de integración de `custom_code` en Hugging Face: útil para verificar que el flujo de `trust_remote_code=True` funciona en pipelines de CI.
- Generación de texto de relleno en demos y prototipos de interfaz: adecuado para maquetar UIs que necesitan texto generado sin requisitos de calidad.
- Estudio de curvas de pérdida y perplejidad: los datos de evaluación cada 250 pasos permiten analizar dinámicas de convergencia temprana.
- Docencia sobre entrenamiento de LLM: ejemplo reproducible de un modelo desde cero con recursos mínimos para explicar conceptos de pérdida, perplejidad y schedules.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta métricas de validación interna (pérdida y perplejidad) durante el entrenamiento, no evaluaciones en tareas estándar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (7,39 M de parámetros × 4 bytes ≈ 30 MB de pesos, más overhead de activaciones y del código custom). Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM; una GTX 1050, RTX 3050 o incluso CPU son suficientes.
- Cabe en GPU consumer: sí, en todas las GPU modernas e incluso en Raspberry Pi y CPU.
- Opciones de despliegue: al requerir `custom_code`, la carga debe hacerse con `trust_remote_code=True` en la librería `transformers`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI, y la ausencia de pesos GGUF hace improbable el despliegue en llama.cpp sin conversión manual.
- Latencia y throughput estimados: no disponibles; por el tamaño, la latencia sería de milisegundos en GPU y de decenas de milisegundos por token en CPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Pixel Alpha 7M | 7,39 M | no disponible | no disponible | Hugging Face |
| SmolLM-135M (HuggingFaceTB) | 135 M | 2.048 tokens | Apache 2.0 | Hugging Face |
| TinyLlama-1.1B | 1,1 B | 2.048 tokens | Apache 2.0 | Hugging Face |
| GPT-2 small | 124 M | 1.024 tokens | MIT | Hugging Face |

Pixel Alpha 7M es entre 17 y 150 veces más pequeño que las alternativas comparables, lo que lo sitúa en una categoría de juguete sin parangón en calidad de generación. Su interés es exclusivamente experimental.

## Limitaciones y advertencias

- Calidad de generación muy baja: el modelo se detuvo en el paso 7.000 de 100.000, con perplejidad de 10,13, lo que indica que no ha convergido.
- Riesgo elevado de alucinación y de texto incoherente; no apto para producción.
- Solo soporta inglés; no se documenta capacidad multilingüe.
- Licencia no disponible: no se puede asumir uso comercial sin consultar al autor.
- Requiere `trust_remote_code=True` por el uso de `custom_code`, lo que implica ejecutar código del autor; auditar antes de usar.
- No se documentan sesgos, dataset de entrenamiento ni proceso de alineación, por lo que no se pueden evaluar riesgos éticos.
- Longitud de contexto desconocida: no se puede planificar su uso en conversaciones multi-turno.
- Sin pesos GGUF ni integración con runtimes de inferencia estándar, lo que limita su despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/Znnz50/pixel-alpha-7M
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información proporcionada.
