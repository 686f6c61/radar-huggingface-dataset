# patrickamadeus/webshop_Llama-3.2-3B_IWMreal_bs4_WM.6215.6215_IL.5248.5248

## Resumen

webshop_Llama-3.2-3B_IWMreal_bs4_WM.6215.6215_IL.5248.5248 es un ajuste fino (fine-tuning) del modelo meta-llama/Llama-3.2-3B-Instruct publicado por el usuario patrickamadeus en Hugging Face. Se trata de un checkpoint de investigación derivado de un experimento de entrenamiento realizado en el repositorio github.com/patrickamadeus/imagined-experience, rama repro/srreal, con identificador de ejecución NR_RUN=srrwsiwm y brazo IWM. El nombre del modelo codifica los hiperparámetros del entrenamiento (batch size 4, ventana de memoria WM y longitud de instrucción IL), lo que indica que es un artefacto reproducible de un estudio concreto más que un modelo listo para producción.

El modelo conserva la arquitectura y el tamaño del Llama-3.2-3B-Instruct original: 3.606.752.256 parámetros reales según los pesos en safetensors, aproximadamente 7,2 GB en el repositorio. El entrenamiento se completó hasta el paso 5.248 de un schedule de 5.248 pasos, es decir, un ciclo completo. La model card indica explícitamente que solo se publican los pesos: el estado del optimizador permanece en la máquina de entrenamiento, y el directorio resume/ contiene la configuración exacta, los hashes del dataset y el commit de git.

Su relevancia es limitada fuera del contexto de investigación: cuenta con cero descargas y cero likes en el momento de la consulta, y no se documentan benchmarks, idiomas soportados ni detalles del dataset de ajuste. Resulta útil como referencia para reproducir el experimento "imagined experience" sobre entornos WebShop, pero no como un modelo generalista recomendado para despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2, heredada del modelo base) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Llama-3.2-3B-Instruct soporta 131.072 tokens, pero no se confirma para este fine-tuning) |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors sin variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Llama-3.2-3B-Instruct: un transformer decoder-only denso con atención por grupos (GQA) y tokenizador BPE de Llama 3. No se introducen modificaciones arquitectónicas documentadas; el ajuste afecta únicamente a los pesos. El checkpoint corresponde al paso 5.248 de un schedule de 5.248 pasos, con batch size 4 (bs4 en el nombre) y brazo experimental IWM dentro de la rama repro/srreal del repositorio imagined-experience. El nombre también codifica una ventana de memoria (WM.6215.6215) y una longitud de instrucción (IL.5248.5248), parámetros del entorno de entrenamiento que no se detallan en la model card.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO o ajuste supervisado adicionales más allá del fine-tuning sobre el modelo base. Tampoco se documentan innovaciones técnicas como decodificación especulativa o atención lineal. El repositorio incluye un directorio resume/ con la configuración exacta, hashes del dataset y commit de git, lo que permite la reproducibilidad del experimento, pero esos datos no se reproducen en la model card pública.

## Capacidades

- Generación de texto y razonamiento conversacional heredados del Llama-3.2-3B-Instruct base.
- Capacidad de seguir instrucciones (modelo ajustado sobre una variante Instruct).
- No se documenta soporte explícito de tool calling o function calling en este checkpoint.
- No se documenta soporte de agentes multi-paso ni modo thinking.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Capacidades de visión o audio: no disponibles (el modelo base es solo texto).
- El ajuste está orientado al entorno WebShop (tareas de compra simulada), según se deduce del nombre del modelo y del repositorio imagined-experience.

## Casos de uso

- Reproducción de experimentos de investigación: el checkpoint permite replicar los resultados del estudio imagined-experience sobre WebShop cargando los pesos y la configuración de resume/ en el repositorio de GitHub.
- Evaluación de agentes en entornos simulados: sirve como política de agente para tareas de navegación y compra en WebShop, comparando el efecto del ajuste frente al modelo base.
- Análisis de dinámicas de "experiencia imaginada": útil para investigadores que estudien cómo el entrenamiento con trayectorias sintéticas afecta al comportamiento del agente.
- Baseline en estudios de ablación: al ser un checkpoint intermedio con hiperparámetros codificados en el nombre, facilita comparaciones controladas entre brazos experimentales.
- Docencia y formación en ajuste fino: ejemplo reproducible de fine-tuning de un modelo de 3B con configuración y hashes publicados.
- No se recomienda su uso en producción, atención al cliente, generación de código ni tareas generalistas, dado que no hay benchmarks ni garantías de calidad fuera del entorno de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 7,2 GB solo para pesos, más overhead de activaciones y caché KV (el repositorio ocupa 7,2 GB).
- En cuantización de 8 bits: en torno a 4 GB; en 4 bits: en torno a 2,5 GB (estimaciones para un modelo de 3,6B parámetros, no confirmadas por el autor).
- GPU recomendadas: una RTX 4090 (24 GB) o RTX 3090 (24 GB) permiten inferencia en FP16 con contexto moderado; A100/H100 para lotes grandes o contexto largo.
- Cabe en GPU de consumo: sí, en tarjetas con al menos 8-12 GB según cuantización y longitud de contexto.
- Opciones de despliegue: transformers (carga directa de safetensors), vLLM y TGI para serving; llama.cpp/Ollama requerirían conversión a GGUF, no publicada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| webshop_Llama-3.2-3B_IWMreal (este) | 3,6B | no disponible | llama3.2 | Hugging Face, 0 descargas | Checkpoint de investigación, sin benchmarks |
| meta-llama/Llama-3.2-3B-Instruct | 3,2B | 131.072 tokens | llama3.2 | Hugging Face, ampliamente usado | Modelo base, con benchmarks publicados |
| Qwen2.5-3B-Instruct | 3,1B | 32.768 tokens (128K con RoPE scaling) | Apache 2.0 | Hugging Face | Alternativa de tamaño similar con licencia permisiva |
| Phi-3.5-mini-instruct | 3,8B | 128.000 tokens | MIT | Hugging Face | Alternativa de tamaño similar con licencia permisiva |

## Limitaciones y advertencias

- No se documentan sesgos conocidos, pero al derivar del Llama-3.2-3B-Instruct hereda los sesgos del modelo base y de los datos de ajuste no publicados.
- Riesgo de alucinación no evaluado: no hay benchmarks ni evaluaciones de fidelidad en la información disponible.
- Limitaciones de contexto e idioma no documentadas; no se confirma que el fine-tuning preserve la ventana de 131.072 tokens del modelo base.
- Restricciones de licencia: la Llama 3.2 Community License impone condiciones para uso comercial (umbral de 700 millones de usuarios mensuales, atribución "Built with Llama" y restricciones de uso aceptable).
- Checkpoint de investigación con cero descargas y sin validación externa: no apto para producción sin evaluación propia.
- El estado del optimizador no se publica, lo que limita la reanudación exacta del entrenamiento fuera de la máquina original.
- El nombre del modelo codifica hiperparámetros del experimento; no debe interpretarse como una versión estable o recomendada.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_IWMreal_bs4_WM.6215.6215_IL.5248.5248
- Repositorio de entrenamiento: https://github.com/patrickamadeus/imagined-experience (rama repro/srreal)
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
