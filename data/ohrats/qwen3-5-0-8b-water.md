# OhRats/Qwen3.5-0.8B-Water

## Resumen

OhRats/Qwen3.5-0.8B-Water es un conjunto de cuantizaciones del modelo Qwen/Qwen3.5-0.8B, un modelo base de 0,8B de parámetros desarrollado por el equipo Qwen (Alibaba), publicado por OhRats como reempaquetado bajo el formato y la herramienta "Water". El paquete contiene cuatro variantes de cuantización (`4.0b`, `5.0b`, `6.0b` y `8.0b`) que ocupan entre 0,61 GiB y 0,91 GiB en disco, lo que sitúa el modelo cuantizado en el rango de modelos realmente pequeños.

El valor de esta ficha está en evaluar la cuantización, no el modelo base en sí. La model card reporta métricas de fidelidad frente al modelo original Qwen3.5-0.8B: coincidencia del siguiente token predicho (Top-1) y divergencia KL (KL), medidas sobre 2.048 tokens de WikiText-2. La variante de 8.0b alcanza un 97,7 % de Top-1 y un KL de 0,002 con 0,91 GiB, mientras que la variante de 4.0b baja al 90,8 % de Top-1 con un KL de 0,042 y 0,61 GiB.

La relevancia actual reside en el soporte de cuantización "water", una herramienta de ejecución en GPUs NVIDIA que empaqueta también los embeddings de tokens y la cabeza de salida, y usa retroalimentación de error a partir de las propias activaciones del modelo. Es una técnica declarada por el autor en la model card, aunque el proyecto Water no está ampliamente documentado en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en la información proporcionada (modelo base: Qwen/Qwen3.5-0.8B) |
| Parametros totales | 0,8B según el nombre del modelo base; no disponible en la model card de la cuantización |
| Parametros activos | No disponible (no se indica si es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Water en cuatro variantes: `4.0b` (0,61 GiB), `5.0b` (0,67 GiB), `6.0b` (0,73 GiB), `8.0b` (0,91 GiB) |
| Idiomas soportados | No disponible |
| Licencia | No disponible en la información proporcionada |
| Formato de pesos | Paquetes propietarios de la librería `water` (no safetensors ni GGUF); tamaño total del repo: 8,5 GB |

## Arquitectura y entrenamiento

La ficha corresponde a una cuantización, no a un modelo entrenado desde cero. El modelo base declarado es `Qwen/Qwen3.5-0.8B`, cuyos detalles de arquitectura (transformer denso o Mixture-of-Experts, número de capas, dimensión oculta, mecanismo de atención o ventana de contexto) no aparecen en la model card proporcionada y se marcan como no disponibles.

La cuantización Water sí descrita en la model card empaqueta también los embeddings de tokens y la cabeza de salida (output head), lo que se aparta de las cuantizaciones que dejan esas capas en precisión completa. Además, declara usar retroalimentación de error (error feedback) derivada de las propias activaciones del modelo. La model card mide fidelidad frente al original en 2.048 tokens de WikiText-2, reportando Top-1 (coincidencia del siguiente token predicho) y KL; los resultados son 90,8 %/0,042 para 4.0b, 93,1 %/0,018 para 5.0b, 94,7 %/0,008 para 6.0b y 97,7 %/0,002 para 8.0b. No se indica si hubo RLHF/DPO en el modelo base ni composición del dataset de entrenamiento.

## Capacidades

- La model card no describe capacidades funcionales del modelo: no enumera generación de texto, razonamiento, código, matemáticas, visión ni audio.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (modo de razonamiento con etiquetas think, visión, audio): no disponible en la model card.
- Lo único documentado es la métrica de fidelidad frente al modelo base (Top-1 y KL), que mide coincidencia de predicción, no capacidades concretas.

## Casos de uso

- Despliegue en GPU de gama de consumo con presupuesto mínimo de VRAM: las variantes de 0,61 a 0,91 GiB en disco permiten servir un modelo de 0,8B en tarjetas de gama baja o compartiendo GPU con otros servicios, siempre que se use el runtime Water en NVIDIA.
- Inferencia local de bajo coste para tareas de generación de texto en entornos con restricciones de memoria: la variante `8.0b` mantiene un 97,7 % de Top-1 con 0,91 GiB, siendo la opción más fiel del paquete.
- Evaluación de la propia cuantización Water para desarrolladores e investigadores: el paquete ofrece las cuatro variantes con sus métricas de fidelidad ya medidas, permitiendo estudiar el compromiso entre tamaño y fidelidad (de 0,61 a 0,91 GiB frente a 90,8 %–97,7 % de Top-1).
- Prototipado de pipelines que necesitan un modelo de 0,8B rápido y barato: adecuado para pruebas de integración antes de escalar a un modelo mayor, con la advertencia de que el runtime es específico de NVIDIA.
- Investigación sobre técnicas de cuantización: la aproximación de empaquetar embeddings y cabeza de salida junto con retroalimentación de error puede compararse experimentalmente con cuantizaciones estándar (GGUF, AWQ, GPTQ) sobre el mismo modelo base.
- Servir el modelo base Qwen3.5-0.8B mediante el runtime Water en flujos de trabajo que ya usen esa herramienta, con el comando `water start qwen3.5-0.8b:4.0b`.

## Benchmarks y rendimiento

La model card reporta métricas de fidelidad de la cuantización frente al modelo original, medidas sobre 2.048 tokens de WikiText-2:

| Variante | Tamaño en disco | Top-1 (coincidencia con el original) | KL (menor es mejor) |
|---|---:|---:|---:|
| `4.0b` | 0,61 GiB | 90,8 % | 0,042 |
| `5.0b` | 0,67 GiB | 93,1 % | 0,018 |
| `6.0b` | 0,73 GiB | 94,7 % | 0,008 |
| `8.0b` | 0,91 GiB | 97,7 % | 0,002 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ni para esta cuantización ni para el modelo base Qwen3.5-0.8B.

## Requisitos de hardware

- El runtime Water declara ejecutar estos paquetes en GPUs NVIDIA; no se indican requisitos de VRAM exactos por variante.
- Con tamaños en disco de 0,61 a 0,91 GiB, los pesos caben con holgura en cualquier GPU de consumo actual, pero la VRAM real necesaria (activaciones, KV cache, overhed del runtime) no está indicada.
- GPUs recomendadas: no disponible. El autor solo indica NVIDIA; no menciona modelos concretos (A100, H100, RTX 4090, etc.).
- Cabe en GPU de consumo: previsiblemente sí por el tamaño de los pesos, pero no está confirmado por el autor.
- Opciones de despliegue documentadas: únicamente la herramienta Water (`water start qwen3.5-0.8b:4.0b`); no se mencionan vLLM, llama.cpp, Ollama ni TGI, y el formato no es GGUF ni safetensors estándar.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Aspecto | OhRats/Qwen3.5-0.8B-Water | Qwen/Qwen3.5-0.8B (original) | Cuantizaciones GGUF/AWQ/GPTQ del mismo tamaño |
|---|---|---|---|
| Tamaño en disco | 0,61–0,91 GiB | No disponible en la ficha | No disponible en la información proporcionada |
| Fidelidad reportada | Top-1 90,8 %–97,7 %, KL 0,002–0,042 | Referencia (100 % Top-1 por definición) | No disponible |
| Runtime | Water (solo NVIDIA) | Depende del framework estándar | llama.cpp, vLLM, etc. |
| Licencia | No disponible | No disponible | No disponible |

No hay datos suficientes en la información proporcionada para comparar frente a alternativas concretas de cuantización o modelos de 0,8B similares.

## Limitaciones y advertencias

- No hay información sobre sesgos del modelo base ni de la cuantización.
- Riesgo de alucinación: no se aportan medidas; conviene validar por separado, dado que un modelo de 0,8B tiene capacidad limitada y la cuantización reduce la fidelidad (90,8 % de Top-1 en 4.0b).
- Las métricas de fidelidad se midieron solo sobre 2.048 tokens de WikiText-2; no se reportan en otros dominios ni idiomas.
- Licencia: no disponible. No se puede confirmar el uso comercial del modelo base Qwen3.5-0.8B ni de la cuantización desde la información proporcionada.
- El formato es propietario de la librería Water y requiere herramientas de OhRats; no es directamente compatible con llama.cpp, vLLM ni Ollama.
- Dependencia de GPU NVIDIA: la model card no menciona soporte para AMD, Apple Silicon ni CPU.
- El repo ocupa 8,5 GB pese a que las variantes individuales suman alrededor de 3 GiB, por lo que la descarga completa no es proporcional al uso real.
- El usuario debe ejecutar `water update` si instaló la herramienta antes del 26 de diciembre de 2026, según la model card.
- Popularidad mínima: 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso comunitario.

## Enlaces

- Hugging Face: https://huggingface.co/OhRats/Qwen3.5-0.8B-Water
- Repositorio de Water (GitHub, citado en la model card): https://github.com/OhRats-Technologies/water
- Script de instalación: https://water.ohrats.party/install.sh
- Modelo base: Qwen/Qwen3.5-0.8B (no se proporcionó la URL directa en la información; se asume en Hugging Face).
