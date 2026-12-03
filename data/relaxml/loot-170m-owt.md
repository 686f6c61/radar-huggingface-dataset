# relaxml/loot-170M-owt

## Resumen

LOOT-170M-owt es un modelo de lenguaje de difusión enmascarada (masked diffusion) desarrollado por el grupo de investigación de Sofian Zalouk, Christopher De Sa y Kilian Q. Weinberger (Universidad de Cornell), presentado en NeurIPS 2026. El modelo implementa la arquitectura Leave-One-Out Transformer (LOOT), un transformer de difusión que predice cada token a partir de su contexto circundante, de forma independiente de la entrada en esa misma posición. Esta variante concreta está entrenada sobre OpenWebText con una longitud de secuencia de 1024 tokens.

El modelo resuelve un problema específico de los modelos de difusión enmascarada: la tendencia a copiar la entrada en lugar de reconstruirla de forma condicional, lo que limita su capacidad de autocorrección. LOOT aborda esto mediante un mecanismo leave-one-out que fuerza al modelo a predecir cada posición sin acceso directo a su propio valor enmascarado, permitiendo un proceso iterativo de refinamiento. Es relevante como pieza de investigación para quienes exploran alternativas a la generación autorregresiva.

Con 169.862.228 parámetros y un tamaño de repositorio de 0,7 GB, se trata de un modelo pequeño orientado a experimentación e investigación, no a producción. La licencia es Apache 2.0 y los pesos están en formato safetensors y PyTorch.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Leave-One-Out Transformer (LOOT), difusión enmascarada |
| Parametros totales | 169.862.228 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens (longitud de secuencia de entrenamiento) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, PyTorch (pytorch_model_hub_mixin) |

## Arquitectura y entrenamiento

LOOT es un transformer de difusión enmascarada en el que cada token se predice a partir de su contexto circundante, independientemente de la entrada en la posición que se está prediciendo. El mecanismo leave-one-out (dejando uno fuera) impide que el modelo utilice el valor de la posición objetivo como atajo, lo que le obliga a reconstruir el token de forma condicional al resto de la secuencia. Esto habilita un proceso de autocorrección iterativa durante el muestreo, en el que las predicciones se refinan progresivamente.

El modelo se entrenó sobre OpenWebText con una longitud de secuencia de 1024 tokens. La información disponible no detalla el número total de tokens de entrenamiento, la composición exacta del dataset más allá de OpenWebText, ni si se aplicaron fases de RLHF o DPO. Tampoco se especifican innovaciones adicionales como decodificación especulativa o atención lineal. Los detalles completos de entrenamiento, evaluación de verosimilitud y muestreo están en el repositorio de GitHub del proyecto.

## Capacidades

- Generación de texto mediante difusión enmascarada iterativa sobre secuencias de hasta 1024 tokens.
- Autocorrección durante el muestreo: el mecanismo leave-one-out permite refinar predicciones en pasos sucesivos.
- Evaluación de verosimilitud (likelihood evaluation) según los scripts del repositorio.
- Modelado de lenguaje no autorregresivo, útil para comparar con modelos autorregresivos de tamaño similar.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (idiomas no especificados).
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Investigación en modelos de difusión para lenguaje: sirve como referencia reproducible para estudiar el mecanismo leave-one-out y comparar con difusión enmascarada estándar. El repositorio incluye scripts de entrenamiento y muestreo.
- Evaluación de verosimilitud comparada: permite calcular likelihoods y contrastarlos con modelos autorregresivos del mismo orden de parámetros para estudiar diferencias de modelado.
- Experimentos de autocorrección: el modelo está diseñado para refinar predicciones iterativamente, lo que lo hace adecuado para estudiar dinámicas de corrección en generación no autorregresiva.
- Reproducción de resultados de NeurIPS 2026: con pesos públicos y código disponible, permite replicar los experimentos del paper en entornos de investigación.
- Prototipado de generación no autorregresiva: útil para explorar pipelines de generación alternativos en entornos académicos con requisitos de hardware modestos (modelo de ~170M parámetros).
- Docencia y formación: su tamaño reducido (0,7 GB de repositorio) facilita su uso en cursos y talleres sobre modelos generativos y difusión aplicada a texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene ~170M parámetros; en fp32 ocupa aproximadamente 0,68 GB de pesos, y en fp16/bf16 alrededor de 0,34 GB, más memoria para activaciones y el bucle de muestreo iterativo.
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM es suficiente para inferencia; una RTX 3060, RTX 4060 o superiores son adecuadas. Para entrenamiento se recomiendan GPU de gama alta (A100, H100) según la escala del experimento.
- Cabe en GPU de consumo: sí, en la práctica totalidad de GPU consumer modernas.
- Opciones de despliegue: el modelo usa PyTorch y la librería model_hub_mixin; el flujo previsto es mediante los scripts de muestreo del repositorio de GitHub. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles; al ser un modelo de difusión, el coste depende del número de pasos de muestreo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Paradigma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LOOT-170M-owt | 169,9M | 1024 | Difusión enmascarada (LOOT) | Apache 2.0 | Hugging Face + GitHub |
| Modelos autorregresivos tipo GPT-2 small | ~124M | 1024 | Autorregresivo | MIT (original) | Amplia |
| Modelos de difusión enmascarada estándar de escala similar | no disponible | no disponible | Difusión enmascarada | variable | variable |

La comparación cuantitativa de rendimiento con alternativas no está disponible en la información proporcionada. La diferencia principal de LOOT frente a un GPT-2 small es el paradigma de generación (difusión frente a autorregresivo) y el mecanismo leave-one-out, no el tamaño.

## Limitaciones y advertencias

- Modelo de investigación: entrenado sobre OpenWebText y orientado a experimentación; no está ajustado para uso en producción ni para tareas de instrucción.
- Idiomas soportados no especificados; el entrenamiento sobre OpenWebText sugiere predominancia de inglés, pero no se confirma en la información disponible.
- Ventana de contexto limitada a 1024 tokens.
- Riesgo de alucinación y de generación incoherente inherente a un modelo de 170M parámetros sin ajuste fino.
- Sesgos: al entrenarse sobre OpenWebText, puede heredar sesgos presentes en texto web, aunque no se documentan análisis específicos.
- Sin soporte documentado de tool calling, agentes ni modo thinking.
- Licencia Apache 2.0: permite uso comercial, pero la ausencia de evaluación de seguridad y de benchmarks hace desaconsejable su despliegue en producción sin validación adicional.
- El muestreo requiere múltiples pasos de difusión, lo que puede implicar mayor latencia que un modelo autorregresivo del mismo tamaño.

## Enlaces

- Hugging Face: https://huggingface.co/relaxml/loot-170M-owt
- Paper (arXiv): https://arxiv.org/abs/2611.19127
- Repositorio GitHub: https://github.com/szalouk/loot-diffusion
- Página del proyecto: https://szalouk.github.io/loot/
- Página del autor principal: https://szalouk.github.io/
