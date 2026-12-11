# patrickamadeus/alfworld_Llama-3.2-3B_IWMreal_bs16_WM.5299.5299_IL.5000.5234

## Resumen

`alfworld_Llama-3.2-3B_IWMreal_bs16_WM.5299.5299_IL.5000.5234` es un ajuste fino (fine-tune) del modelo `meta-llama/Llama-3.2-3B-Instruct` publicado por el usuario `patrickamadeus`. Por el nombre y la model card, se trata de un checkpoint intermedio de un experimento de investigación sobre aprendizaje por experiencia imaginada ("imagined experience") aplicado al entorno ALFWorld, un benchmark de tareas de agente en mundos textuales (navegación, manipulación de objetos y razonamiento de sentido común en entornos domésticos simulados).

El modelo conserva la arquitectura y el tamaño del Llama 3.2 3B Instruct original (3.606.752.256 parámetros en safetensors), por lo que hereda su ventana de contexto y su tokenizador. El sufijo del nombre indica detalles del entrenamiento: batch size 16 (`bs16`), una variante de "world model" (`WM.5299.5299`), un número de iteraciones de imitación learning (`IL.5000.5234`) y que los pesos corresponden al paso 5.000 de un schedule de 5.234 pasos de la rama `repro/srreal` del repositorio `github.com/patrickamadeus/imagined-experience`.

Es relevante únicamente como artefacto de investigación: no es un modelo de propósito general publicado por un laboratorio, no tiene descargas ni validación externa, y su model card no documenta evaluación, datos de entrenamiento ni limitaciones. Cualquier uso en producción requeriría validación propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), heredada de `meta-llama/Llama-3.2-3B-Instruct` |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (el modelo base Llama 3.2 3B Instruct soporta 128.000 tokens) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponibles |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors (repositorio de 7,2 GB) |

## Arquitectura y entrenamiento

La arquitectura es la de Llama 3.2 3B Instruct: un transformer decoder-only con atención por grupos (GQA), activación SwiGLU, RoPE y normalización RMSNorm, sin mezcla de expertos. El checkpoint no introduce cambios estructurales; el ajuste fino solo modifica los pesos.

El entrenamiento documentado en la model card es mínimo: se trata del paso 5.000 de un schedule de 5.234 pasos, con batch size 16, dentro de un experimento denominado "imagined experience" (rama `repro/srreal`, arm `IWM`) sobre el entorno ALFWorld. El autor indica que el estado del optimizador no se publica y que el directorio `resume/` del repositorio contiene la configuración exacta de entrenamiento, los hashes del dataset y el commit de git. No se especifica el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF, DPO o SFT adicional más allá del ajuste sobre el modelo Instruct. Tampoco se documenta ninguna innovación técnica propia del checkpoint.

## Capacidades

- Generación de texto y razonamiento de propósito general, heredados del modelo base Instruct.
- Ejecución de tareas de agente en entornos textuales tipo ALFWorld (navegar, recoger, colocar objetos mediante comandos en lenguaje natural), presumiblemente el objetivo del ajuste.
- Soporte de instrucciones y conversación multi-turno, por herencia del modelo Instruct.
- Capacidad de tool calling / function calling: no disponible de forma explícita en la model card; el modelo base Llama 3.2 3B Instruct sí soporta function calling, pero no hay confirmación de que el fine-tune lo conserve.
- Capacidades multilingües: no disponibles (el modelo base soporta oficialmente inglés, alemán, francés, italiano, portugués, hindi, español y tailandés, pero no se documenta el efecto del ajuste).
- Capacidades especiales (thinking mode, visión, audio): no disponibles.

## Casos de uso

- Investigación en aprendizaje por refuerzo e imitación sobre ALFWorld: el checkpoint sirve como referencia reproducible del paso 5.000 de un experimento concreto, útil para comparar curvas de aprendizaje dentro del mismo repositorio.
- Reproducción de experimentos de "imagined experience": al incluir el directorio `resume/` con configuración y hashes, permite reanudar o auditar el entrenamiento en la máquina del autor.
- Evaluación de agentes en entornos textuales: se puede usar como política base para tareas de manipulación de objetos en simuladores domésticos de texto y medir tasas de éxito frente al modelo base.
- Estudio de degradación por fine-tune: comparar sus respuestas con las de Llama 3.2 3B Instruct en tareas generales permite cuantificar la pérdida de capacidades tras el ajuste específico.
- Prototipado de pipelines de agentes con tool calling sobre Llama 3.2: útil en entornos de desarrollo donde se quiera probar el modelo base con un checkpoint alternativo, siempre validando previamente que el fine-tune no haya roto el formato de llamadas a herramientas.
- Docencia y experimentación con modelos pequeños: al caber en GPU de consumo en cuantizaciones de 4 bits (aunque no se publican GGUF), sirve para demostrar flujos de ajuste fino y evaluación de agentes sin infraestructura grande.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de ALFWorld, MMLU, HumanEval, GSM8K ni ninguna otra evaluación, y no hay comparación con el modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 7,2 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica, unos 9-10 GB para contextos moderados.
- VRAM estimada en cuantización de 4 bits: alrededor de 2,5-3 GB para pesos, más overhead; cabría en GPUs de consumo con 8 GB o más.
- GPU recomendadas: A100 40/80 GB o H100 para entrenamiento y evaluación a gran escala; RTX 4090 (24 GB) o RTX 3090 para inferencia en fp16; RTX 4060 Ti 16 GB o RTX 3060 12 GB para cuantizaciones de 4-8 bits.
- Cabe en GPU de consumo: sí, en cuantizaciones de 4-8 bits; en fp16 requiere al menos 12 GB.
- Opciones de despliegue: vLLM, TGI, llama.cpp y Ollama son compatibles en teoría con la arquitectura Llama 3.2, pero el repositorio solo publica safetensors; habría que convertir los pesos a GGUF para llama.cpp/Ollama.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `patrickamadeus/alfworld_Llama-3.2-3B_IWMreal_bs16_WM.5299.5299_IL.5000.5234` | 3,6 B | no disponible (base: 128k) | llama3.2 | 0 descargas, 0 likes | Checkpoint de investigación, sin evaluación publicada |
| `meta-llama/Llama-3.2-3B-Instruct` | 3,2 B | 128k | llama3.2 | Ampliamente usado, con evaluación oficial | Modelo base del que deriva; soporta function calling |
| `Qwen/Qwen2.5-3B-Instruct` | 3,1 B | 32k | Apache 2.0 | Muy extendido | Alternativa de tamaño similar con licencia permisiva |
| `google/gemma-2-2b-it` | 2,6 B | 8k | Gemma Terms | Extendido | Alternativa de tamaño similar, contexto menor |

La comparación de rendimiento con estos modelos no es posible porque el checkpoint no publica métricas; la única comparación fiable es con su modelo base, del que se desconoce la degradación o mejora tras el ajuste.

## Limitaciones y advertencias

- No hay evaluación publicada: se desconoce si el fine-tune mejora o degrada las capacidades del modelo base en tareas generales.
- Riesgo de alucinación: al ser un ajuste específico sobre ALFWorld, es probable que el modelo genere respuestas poco fiables fuera del dominio de entrenamiento; no hay datos que lo cuantifiquen.
- Sesgos conocidos: no documentados; hereda los del modelo base Llama 3.2 3B Instruct, que no se detallan en esta ficha.
- Limitaciones de contexto e idioma: no documentadas para el fine-tune; el modelo base soporta 128k tokens y ocho idiomas, pero el ajuste puede haber reducido el rendimiento multilingüe.
- Restricciones de licencia: la licencia llama3.2 (Llama 3.2 Community License) impone condiciones de uso comercial, obligaciones de atribución y restricciones de uso aceptable; es necesario revisar el texto completo antes de cualquier despliegue.
- Caveat de producción: el repositorio tiene 0 descargas y 0 likes, no incluye estado del optimizador y solo publica safetensors; no hay garantía de que los pesos estén completos o sean reproducibles sin el directorio `resume/` del repositorio de GitHub.
- El nombre del modelo incluye un schedule de 5.234 pasos del que solo se publica el paso 5.000: no es el checkpoint final del entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_IWMreal_bs16_WM.5299.5299_IL.5000.5234
- Repositorio de entrenamiento (referenciado en la model card): https://github.com/patrickamadeus/imagined-experience
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
- ALFWorld (benchmark): https://alfworld.github.io/
