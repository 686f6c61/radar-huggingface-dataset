# patrickamadeus/tauretail_Llama-3.2-3B_MemoSimS4_bs16_ILSR.500.960

## Resumen

tauretail_Llama-3.2-3B_MemoSimS4_bs16_ILSR.500.960 es un checkpoint de ajuste fino (fine-tuning) del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus. Se trata de un punto intermedio de entrenamiento: concretamente los pesos correspondientes al paso 500 de un calendario de 960 pasos, dentro de la ejecución identificada como NR_RUN=srrtaumemo3, brazo MemoSimS4, en la rama repro/srreal del repositorio github.com/patrickamadeus/imagined-experience. El nombre del repositorio sugiere un experimento de investigación sobre memoria o simulación de experiencias imaginadas, aunque la model card no detalla la metodología ni el objetivo científico.

El modelo conserva la arquitectura original de Llama 3.2 3B Instruct: un transformer denso de aproximadamente 3.606 millones de parámetros (3,6 mil millones). No se trata de un modelo MoE ni de una arquitectura híbrida. Al derivar directamente de Llama-3.2-3B-Instruct, hereda su ventana de contexto de 128.000 tokens y su licencia Llama 3.2.

Su relevancia es limitada fuera del contexto del experimento: cuenta con cero descargas y cero likes en el momento de la consulta, no incluye pipeline declarado, no especifica idiomas soportados y la model card es mínima. Se publica únicamente como pesos (weights only), sin estado del optimizador, lo que impide reanudar el entrenamiento desde este checkpoint sin acceso a la máquina original. Es, por tanto, un artefacto de investigación reproducible más que un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Llama 3.2 3B Instruct) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada de Llama 3.2 3B Instruct: 128.000 tokens, segun el modelo base) |
| Tipos de cuantizacion | No disponible (el repo contiene safetensors en precision original; no se publican variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | No disponibles |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.2 3B Instruct: un transformer decoder-only denso con atención por grupos (GQA), activación SwiGLU y normalización RMSNorm, con aproximadamente 3,6 mil millones de parámetros. El checkpoint no introduce cambios arquitectónicos conocidos; es un ajuste fino sobre los pesos del modelo base.

El entrenamiento se realizó durante 960 pasos con un tamaño de batch de 16 (indicado por bs16 en el nombre), de los cuales este repositorio contiene los pesos del paso 500, es decir, aproximadamente el 52 % del calendario. El nombre incluye la etiqueta ILSR.500.960, que probablemente referencia la estrategia de learning rate o de programación del entrenamiento, aunque no se documenta su significado. El brazo experimental se denomina MemoSimS4 y la ejecución srttaumemo3. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO o decodificación especulativa. El repositorio incluye un directorio `resume/` con la configuración exacta de entrenamiento, los hashes del dataset y el commit de git, lo que facilita la reproducibilidad, pero esos detalles no se reproducen en la model card.

## Capacidades

- Generación de texto en inglés y otros idiomas, heredada del modelo base Llama 3.2 3B Instruct (los idiomas concretos no se detallan en la información disponible).
- Razonamiento básico y respuesta a instrucciones, al proceder de un modelo Instruct.
- Generación de código y tareas de matemáticas elementales, capacidades propias del modelo base.
- Soporte de tool calling / function calling: no confirmado para este checkpoint; el modelo base Llama 3.2 3B Instruct lo soporta, pero el ajuste fino podría haber alterado este comportamiento y no se documenta.
- Soporte de agentes y razonamiento multi-paso: no documentado en la información disponible.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (modo thinking, visión, audio): no disponibles; el modelo base es solo texto.

## Casos de uso

- Reproducción de experimentos de investigación: el checkpoint permite a otros investigadores comparar el estado del modelo en el paso 500 frente al paso final o frente al modelo base, usando el directorio `resume/` para reconstruir la configuración exacta.
- Estudio de dinámicas de entrenamiento: al ser un punto intermedio de un calendario de 960 pasos, sirve para analizar cómo evolucionan las capacidades (o la degradación) a lo largo del ajuste fino, por ejemplo midiendo perplejidad o precisión en tareas concretas en distintos checkpoints.
- Evaluación de olvido catastrófico: comparar las respuestas de este checkpoint con las de Llama-3.2-3B-Instruct en tareas de instrucciones permite cuantificar cuánto se ha preservado o perdido el comportamiento original tras 500 pasos de ajuste.
- Prototipado de bajo coste en entornos de investigación: con 3,6 mil millones de parámetros, el modelo puede ejecutarse en una GPU de consumo para pruebas rápidas de generación de texto, siempre que se acepte que no es un modelo validado para producción.
- Análisis de sesgos y alineación en checkpoints intermedios: útil para estudiar si el ajuste fino introduce o amplifica sesgos antes de completar el entrenamiento, comparando con el modelo base.
- Docencia y formación: como ejemplo práctico de cómo se publica un checkpoint intermedio con trazabilidad (configuración, hashes y commit) para enseñar buenas prácticas de reproducibilidad en experimentos de ajuste fino.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión original (fp16/bf16): aproximadamente 7,2 GB solo para los pesos, más overhead de activaciones y caché KV; en la práctica se recomiendan 10-12 GB de VRAM para contextos moderados.
- En cuantización de 8 bits: alrededor de 4 GB de VRAM para pesos; en 4 bits: alrededor de 2-2,5 GB, aunque estas variantes no se publican en el repositorio y habría que generarlas.
- GPU recomendadas: NVIDIA RTX 3090, RTX 4090, A10, L4 o superiores para fp16; A100/H100 no son necesarias para este tamaño, pero ofrecen mayor throughput en batch.
- Cabe en GPU de consumo: sí, en RTX 3060 de 12 GB, RTX 4060 Ti de 16 GB, RTX 4070/4080/4090 y tarjetas con al menos 10-12 GB para fp16; en cuantización 4 bits cabría en GPUs de 6-8 GB.
- Opciones de despliegue: al ser safetensors de un modelo Llama, es compatible con vLLM, TGI, llama.cpp (tras conversión a GGUF), Ollama (tras conversión) y transformers de Hugging Face.
- Latencia y throughput: no disponibles; no se han publicado mediciones para este checkpoint.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| tauretail_Llama-3.2-3B_MemoSimS4_bs16_ILSR.500.960 | 3,6 B | No disponible (heredado 128k del base) | llama3.2 | Hugging Face, 0 descargas | Checkpoint intermedio de investigación, sin benchmarks |
| meta-llama/Llama-3.2-3B-Instruct | 3,2 B | 128.000 tokens | llama3.2 | Hugging Face, ampliamente usado | Modelo base oficial, con benchmarks publicados por Meta |
| Qwen2.5-3B-Instruct | 3,1 B | 32.768 tokens (ampliable) | Apache 2.0 | Hugging Face | Alternativa de tamaño similar con licencia permisiva |
| Phi-3.5-mini-instruct | 3,8 B | 128.000 tokens | MIT | Hugging Face | Alternativa de tamaño similar con licencia MIT |

## Limitaciones y advertencias

- Es un checkpoint intermedio (paso 500 de 960): no ha completado el entrenamiento, por lo que su calidad puede ser inferior a la del modelo final o a la del modelo base.
- No se han publicado evaluaciones, benchmarks ni análisis de calidad; no hay evidencia de que mejore al modelo base en ninguna tarea.
- La model card no documenta el dataset de entrenamiento, los idiomas ni el propósito del ajuste, lo que impide evaluar sesgos específicos introducidos por el fine-tuning.
- Riesgo de alucinación: inherente a los modelos Llama 3.2 de este tamaño, y no cuantificado para este checkpoint.
- Licencia llama3.2: impone restricciones de uso comercial y obligaciones de atribución; debe revisarse la licencia de Meta antes de cualquier despliegue en producción.
- No incluye estado del optimizador; no es posible reanudar el entrenamiento desde este repositorio sin acceso a la máquina original.
- Cero descargas y cero likes: no hay validación comunitaria ni casos de uso reportados.
- No se publican variantes cuantizadas; quien quiera usarlo en hardware limitado deberá generarlas por su cuenta.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/tauretail_Llama-3.2-3B_MemoSimS4_bs16_ILSR.500.960
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio de código del experimento: https://github.com/patrickamadeus/imagined-experience (rama repro/srreal)
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
