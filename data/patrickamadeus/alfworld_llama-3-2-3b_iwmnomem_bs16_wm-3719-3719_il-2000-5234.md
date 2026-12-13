# patrickamadeus/alfworld_Llama-3.2-3B_IWMnomem_bs16_WM.3719.3719_IL.2000.5234

## Resumen

alfworld_Llama-3.2-3B_IWMnomem_bs16_WM.3719.3719_IL.2000.5234 es un ajuste fino (fine-tune) del modelo meta-llama/Llama-3.2-3B-Instruct publicado por el usuario patrickamadeus en Hugging Face. Se trata de un checkpoint intermedio de un entrenamiento más largo: concretamente, los pesos corresponden al paso 2.000 de un schedule de 5.234 pasos, dentro de una ejecución identificada como NR_RUN=srralfabnomem, brazo IWM, rama repro/srreal del repositorio github.com/patrickamadeus/imagined-experience. El nombre del modelo sugiere un entrenamiento orientado a tareas de tipo ALFWorld (entornos de agentes basados en texto) con una variante de "imagined experience" y sin memoria (nomem).

El modelo hereda la arquitectura y el tamaño del Llama-3.2-3B-Instruct original: un transformer denso de aproximadamente 3.606 millones de parámetros (3,6 mil millones), con licencia llama3.2. No se trata de un modelo de propósito general nuevo, sino de un artefacto de investigación que documenta un punto intermedio de un proceso de entrenamiento experimental. El repositorio ocupa 7,2 GB e incluye únicamente los pesos en formato safetensors, además de una carpeta `resume/` con la configuración exacta de entrenamiento, hashes de datasets y el commit de git.

Su relevancia es limitada fuera del contexto de investigación: no hay pipeline declarado, no se especifican idiomas, no hay resultados de benchmarks y las descargas y likes son cero. Resulta útil para reproducir experimentos o inspeccionar el efecto de un entrenamiento concreto sobre el modelo base, pero no está pensado como modelo de producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Llama-3.2-3B-Instruct) |
| Parámetros totales | 3.606.752.256 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base, no confirmada en la información) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de meta-llama/Llama-3.2-3B-Instruct, un transformer denso decoder-only de 3,6 mil millones de parámetros. No se documenta en la información proporcionada ninguna modificación arquitectónica respecto al modelo base; el checkpoint conserva la estructura original y solo cambian los pesos tras el ajuste fino.

El entrenamiento se describe como un fine-tune de 5.234 pasos, del cual este repositorio contiene los pesos del paso 2.000. La ejecución se etiqueta como NR_RUN=srralfabnomem, brazo IWM, rama repro/srreal del repositorio github.com/patrickamadeus/imagined-experience. El nombre sugiere un entrenamiento sobre ALFWorld con "imagined experience" (IWM) y sin memoria (nomem), con batch size 16 (bs16). No se especifican el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF o DPO. El repositorio incluye una carpeta `resume/` con la configuración exacta, los hashes de los datasets y el commit de git, lo que permite reproducir el proceso, pero esos detalles no se recogen en la información disponible.

## Capacidades

- Generación de texto y razonamiento conversacional heredados del Llama-3.2-3B-Instruct base.
- Capacidad potencial para tareas de agente en entornos textuales (ALFWorld), dado el nombre y el propósito del entrenamiento, aunque no se documenta su rendimiento.
- Soporte de tool calling y function calling: no confirmado en la información disponible para este checkpoint.
- Soporte de agentes y razonamiento multi-paso: presumiblemente el objetivo del entrenamiento, pero sin evidencia publicada.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Reproducción de experimentos de investigación: el checkpoint permite reanudar o inspeccionar el entrenamiento en el paso 2.000 usando la carpeta `resume/`, que contiene la configuración, hashes de datasets y commit de git.
- Estudio del efecto del ajuste fino sobre el modelo base: comparar las respuestas de este checkpoint con las de Llama-3.2-3B-Instruct para aislar el efecto del entrenamiento en tareas de agente.
- Evaluación de estrategias de "imagined experience": útil para investigadores que quieran medir cómo evoluciona el comportamiento en entornos ALFWorld a lo largo del schedule de entrenamiento.
- Análisis de checkpoints intermedios: al ser un punto intermedio (paso 2.000 de 5.234), sirve para estudiar la dinámica de aprendizaje y la estabilidad del entrenamiento.
- Docencia y experimentación con modelos pequeños: su tamaño de 3,6 mil millones de parámetros permite ejecutarlo en hardware modesto para prácticas de ajuste fino.
- Base para futuros fine-tunes: puede servir como punto de partida para experimentos propios en tareas de agentes textuales, siempre respetando la licencia llama3.2.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; para un modelo de 3,6 mil millones de parámetros en fp16 se necesitan aproximadamente 7,2 GB solo para los pesos, más overhead de activaciones y caché KV.
- GPU recomendadas: no disponible en la información. Por tamaño, cabría en GPUs consumer con suficiente VRAM (por ejemplo, RTX 3090, RTX 4090) en fp16, y en GPUs de datacenter (A100, H100) sin problema.
- ¿Cabe en GPU consumer? Probablemente sí en modelos con 12-24 GB de VRAM, aunque no se confirma en la información.
- Opciones de despliegue: no disponible. Al ser un modelo Llama, sería compatible con herramientas habituales como llama.cpp, Ollama, vLLM o TGI, pero no se documenta.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| alfworld_Llama-3.2-3B_IWMnomem (este) | 3.606.752.256 | no disponible | llama3.2 | Hugging Face, 0 descargas |
| meta-llama/Llama-3.2-3B-Instruct | ~3,2 mil millones (según modelo base) | no disponible en la información | llama3.2 | Hugging Face, ampliamente disponible |
| Otros fine-tunes de Llama-3.2-3B | variable | variable | llama3.2 | variable |

No se dispone de datos de rendimiento para comparar; la comparativa se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- Es un checkpoint intermedio (paso 2.000 de 5.234), no un modelo final; su rendimiento puede ser inferior al de un modelo completamente entrenado.
- No se han publicado benchmarks ni evaluaciones, por lo que se desconoce su calidad real.
- Riesgo de alucinación y sesgos heredados del modelo base Llama-3.2-3B-Instruct, no evaluados en este fine-tune.
- Idiomas soportados no documentados; se desconoce si el entrenamiento ha degradado capacidades multilingües.
- Licencia llama3.2: impone restricciones de uso comercial y obligaciones de atribución; es necesario revisar los términos completos antes de cualquier uso en producción.
- El repositorio no incluye el estado del optimizador, solo los pesos; para reanudar el entrenamiento haría falta la configuración de `resume/` y el estado guardado en la máquina de entrenamiento.
- Sin pipeline declarado ni descargas, lo que sugiere que no ha sido validado por la comunidad.
- No apto para producción sin una evaluación exhaustiva previa.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_IWMnomem_bs16_WM.3719.3719_IL.2000.5234
- Repositorio de entrenamiento: https://github.com/patrickamadeus/imagined-experience (rama repro/srreal)
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
