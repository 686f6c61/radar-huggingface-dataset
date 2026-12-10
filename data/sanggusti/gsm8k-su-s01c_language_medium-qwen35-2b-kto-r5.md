# sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-kto-r5

## Resumen

El modelo `sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-kto-r5` es un ajuste fino de un modelo de la familia Qwen 3.5 de aproximadamente 1.880 millones de parámetros (1,88 B), publicado en Hugging Face por el usuario sanggusti. El identificador sugiere que se ha entrenado sobre el conjunto de datos GSM8K (problemas de matemáticas de nivel escolar) con una configuración de idioma "medium" y mediante KTO (Kahneman-Tversky Optimization), una variante de alineación por preferencias implementada en la librería TRL. La arquitectura declarada en los tags es `qwen3_5_text`, orientada a generación de texto.

El modelo se distribuye en formato safetensors con un tamaño de repositorio de 3,9 GB, lo que es coherente con pesos en precisión de 16 bits para 1,88 B de parámetros. La model card es la plantilla autogenerada por Hugging Face y no contiene información sustantiva: no se documentan datos de entrenamiento, hiperparámetros, licencia, idiomas ni resultados de evaluación. Se trata, por tanto, de un checkpoint de investigación de trazabilidad limitada, sin descargas ni interacciones en el momento de la consulta.

Su relevancia es acotada: sirve como ejemplo de ajuste fino con KTO sobre un modelo pequeño de la familia Qwen 3.5 para una tarea concreta (razonamiento aritmético), pero no debe considerarse un modelo listo para producción sin una evaluación independiente y sin aclarar la licencia heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen 3.5, tag `qwen3_5_text`) |
| Parametros totales | 1.881.825.088 (1,88 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; cuantizaciones GGUF/otros no publicadas) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only de la familia Qwen 3.5, según el tag `qwen3_5_text` del repositorio. No se especifican en la información disponible el número de capas, la dimensión oculta, el número de cabezas de atención ni la longitud de contexto nativa. El tamaño del checkpoint (3,9 GB para 1,88 B de parámetros) es consistente con pesos en bf16/fp16.

El entrenamiento corresponde a un ajuste fino supervisado con KTO (Kahneman-Tversky Optimization), una técnica de optimización por preferencias binarias que no requiere pares de comparación explícitos, implementada mediante la librería TRL. El nombre del modelo indica que el conjunto de datos empleado es GSM8K, un benchmark de problemas matemáticos de primaria, y que se ha aplicado alguna variante de configuración de idioma etiquetada como "medium". No se documentan el número de tokens de entrenamiento, la composición del dataset, la existencia de RLHF/DPO adicional ni innovaciones técnicas específicas. La model card no aporta hiperparámetros ni detalles del procedimiento.

## Capacidades

- Generación de texto conversacional, según el tag `conversational` del repositorio.
- Razonamiento aritmético y resolución de problemas matemáticos de nivel escolar, presumiblemente reforzado por el ajuste sobre GSM8K.
- Generación de texto genérica propia de un modelo de 1,88 B de parámetros.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; no se declaran idiomas.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Evaluación de técnicas de alineación: el modelo sirve como banco de pruebas para comparar KTO frente a DPO o RLHF en modelos pequeños, midiendo la mejora en GSM8K antes y después del ajuste.
- Investigación sobre ajuste fino eficiente: con 1,88 B de parámetros y 3,9 GB de pesos, es adecuado para experimentos de fine-tuning en una única GPU de consumo, lo que permite iterar rápidamente sobre configuraciones de KTO.
- Reproducción de experimentos académicos: útil para replicar resultados de ajuste sobre GSM8K y analizar la sensibilidad a hiperparámetros de KTO en modelos de la familia Qwen 3.5.
- Generación de problemas matemáticos resueltos: puede emplearse para producir borradores de ejercicios con solución paso a paso, siempre con verificación humana posterior.
- Prototipado de asistentes conversacionales ligeros: al ser un modelo pequeño, encaja en entornos con recursos limitados para demos de chat que no requieran alta precisión.
- Tutoría educativa de bajo coste: podría integrarse en herramientas de apoyo a la práctica de aritmética, con la advertencia de que su fiabilidad no está evaluada y requiere supervisión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 4 GB para los pesos, más memoria para el contexto y el estado de atención (orientativo: 5-6 GB en total para contextos moderados).
- VRAM estimada en cuantización de 8 bits: alrededor de 2 GB para los pesos.
- VRAM estimada en cuantización de 4 bits: alrededor de 1,2 GB para los pesos.
- GPU recomendadas: cualquier GPU de consumo con 8 GB o más (RTX 3060, RTX 4060, RTX 4070) para bf16; A100/H100 no son necesarias por el tamaño del modelo.
- Cabe en GPU de consumo: sí, en la mayoría de tarjetas con 6-8 GB de VRAM o más.
- Opciones de despliegue: transformers (soporte nativo declarado); vLLM, llama.cpp, Ollama y TGI no están confirmados en la información disponible, aunque al ser un transformer estándar podrían ser compatibles previa conversión.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-kto-r5 | 1,88 B | no disponible | no disponible | Hugging Face (0 descargas) | Ajuste KTO sobre GSM8K, model card vacía |
| Qwen 3.5 base (2B, referencia) | ~2 B | no disponible | según modelo base de Qwen | Hugging Face | Modelo original sin ajuste; licencia y contexto dependen de la release oficial |
| Alternativas de razonamiento matemático de tamaño similar | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificables en la información proporcionada |

La comparación cuantitativa con alternativas no es posible porque no se han publicado métricas de evaluación para este checkpoint ni se dispone de datos verificados de los modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- La model card es la plantilla autogenerada y no documenta datos de entrenamiento, hiperparámetros ni evaluación; la trazabilidad del modelo es mínima.
- La licencia no está declarada, lo que impide determinar si el uso comercial es posible; debe verificarse la licencia del modelo base Qwen 3.5 antes de cualquier despliegue.
- No se declaran idiomas soportados; el comportamiento multilingüe es desconocido.
- Riesgo de alucinación inherente a los modelos de 1,88 B de parámetros, especialmente en razonamiento matemático de varios pasos.
- El ajuste sobre GSM8K puede provocar sobreajuste al formato de ese dataset y degradar el rendimiento en tareas generales.
- No hay evidencia de evaluación independiente ni de resultados en benchmarks; no debe usarse en producción sin validación propia.
- El modelo tiene 0 descargas y 0 interacciones, por lo que no existe retroalimentación de la comunidad sobre su calidad.
- No se especifica la longitud de contexto, lo que limita la planificación de aplicaciones con entradas largas.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-kto-r5
- Paper de KTO (referencia citada en los tags): https://arxiv.org/abs/2402.01306
- Paper del calculador de impacto ambiental citado en la model card (Lacoste et al., 2019): https://arxiv.org/abs/1910.09700
- Calculador ML Impact: https://mlco2.github.io/impact
- Librería TRL: https://github.com/huggingface/trl
