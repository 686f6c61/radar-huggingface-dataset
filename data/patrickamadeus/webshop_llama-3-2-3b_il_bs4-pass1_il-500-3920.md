# patrickamadeus/webshop_Llama-3.2-3B_IL_bs4-pass1_IL.500.3920

## Resumen

webshop_Llama-3.2-3B_IL_bs4-pass1_IL.500.3920 es un checkpoint intermedio de ajuste fino (fine-tuning) del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus. Se trata de un artefacto de investigación, no de un modelo listo para producción: corresponde al paso 500 de un plan de entrenamiento de 3.920 pasos, dentro de una ejecución identificada como NR_RUN=srrwsil1p, en la rama "IL" del repositorio github.com/patrickamadeus/imagined-experience. El nombre sugiere un ajuste orientado a la tarea WebShop (compra interactiva en entornos web simulados), un benchmark habitual de agentes con razonamiento multi-paso.

El modelo hereda la arquitectura y el tamaño del Llama-3.2-3B-Instruct original: un transformer decoder-only denso de 3.606.752.256 parámetros, con licencia Llama 3.2 y pesos en formato safetensors. No se han publicado datos sobre el dataset de ajuste, el número de tokens vistos, la composición de los datos ni los hiperparámetros concretos, más allá de la mención a un batch size de 4 (bs4) y a un esquema de pasos.

Su relevancia es limitada y muy específica: sirve como evidencia reproducible de un proceso de entrenamiento por pasos y como material para estudiar la evolución del comportamiento de un modelo de 3B durante el ajuste fino en tareas de agente. No hay descargas ni interacciones registradas, y la model card no documenta capacidades, rendimiento ni evaluación alguna.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Llama 3.2) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Llama 3.2 3B Instruct soporta 128.000 tokens, pero no se confirma para este checkpoint) |
| Tipos de cuantizacion | no disponible (pesos en safetensors sin cuantizar) |
| Idiomas soportados | no disponibles |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del Llama-3.2-3B-Instruct: un transformer decoder-only denso con atención por grupos (GQA) y tokenizador BPE de Llama 3. El checkpoint no introduce cambios arquitectónicos; es un ajuste fino del modelo base. El autor indica que se trata de los pesos del paso 500 de un plan de 3.920 pasos, con batch size 4 (bs4) y una rama de ejecución denominada "IL" (probablemente "imitation learning" o "interactive learning", aunque no se explicita). El directorio `resume/` del repositorio contiene la configuración exacta de entrenamiento, los hashes del dataset y el commit de git, pero esa información no está incluida en la model card ni en la información disponible.

No se documentan el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni innovaciones técnicas como decodificación especulativa o atención lineal. La única información reproducible es el identificador de la ejecución (NR_RUN=srrwsil1p) y el repositorio de código asociado, lo que apunta a un experimento de investigación más que a un modelo con entrenamiento documentado de forma estándar.

## Capacidades

- Generación de texto y razonamiento general, heredados del modelo base Llama-3.2-3B-Instruct.
- Capacidad potencial de actuación como agente en entornos de compra web (WebShop), dado el nombre del checkpoint y el repositorio "imagined-experience"; no confirmada por ninguna evaluación publicada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada para este checkpoint (el modelo base lo soporta, pero no se verifica aquí).
- Razonamiento multi-paso y agentes: no disponible como capacidad verificada.
- Capacidades multilingües: no disponibles.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Investigación sobre ajuste fino por pasos: el checkpoint permite estudiar cómo evoluciona el comportamiento de un Llama-3.2-3B durante el entrenamiento, comparando el paso 500 con el modelo base y con checkpoints posteriores.
- Reproducibilidad de experimentos: junto con el directorio `resume/` (configuración, hashes de dataset y commit), sirve para replicar la ejecución NR_RUN=srrwsil1p en un entorno controlado.
- Evaluación de agentes en WebShop: si el ajuste está orientado a la tarea, puede emplearse como punto de partida para medir la tasa de éxito en episodios de compra simulada, siempre con validación propia.
- Estudio de estabilidad del entrenamiento: al ser un paso intermedio (500 de 3.920), es útil para analizar curvas de pérdida y divergencias tempranas antes de invertir en el entrenamiento completo.
- Base para comparativas de checkpoints: permite contrastar el rendimiento de un modelo de 3B en un paso temprano frente a versiones finales o a otros ajustes del mismo modelo base.
- Docencia y experimentación con licencia Llama 3.2: su tamaño (3,6B parámetros) permite ejecutarlo en hardware de gama alta de consumo para pruebas de concepto, sujeto a los términos de la licencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 7,2 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, entre 8 y 10 GB para contextos moderados.
- VRAM estimada en cuantización de 8 bits: en torno a 4 GB; en 4 bits, en torno a 2,5-3 GB (estimaciones a partir del número de parámetros, no verificadas para este checkpoint).
- GPU recomendadas: A100, H100 o L40S para entrenamiento o inferencia con contexto largo; RTX 4090, RTX 3090 o RTX 4080 para inferencia en FP16.
- GPU de consumo: cabe en tarjetas con 8 GB o más en cuantización de 8 bits, y en tarjetas con 6 GB o más en 4 bits, siempre que se use un runtime adecuado.
- Opciones de despliegue: llama.cpp, Ollama, vLLM y TGI son compatibles con pesos safetensors de Llama 3.2, aunque la conversión a GGUF requeriría un paso previo.
- Latencia y throughput: no disponibles; no se han publicado mediciones para este checkpoint.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| webshop_Llama-3.2-3B_IL_bs4-pass1_IL.500.3920 | 3,6B | no disponible | llama3.2 | Hugging Face (0 descargas) | Checkpoint intermedio de investigación |
| meta-llama/Llama-3.2-3B-Instruct | 3,2B | 128.000 tokens | llama3.2 | Hugging Face, ampliamente usado | Modelo base oficial, con evaluación publicada |
| Qwen2.5-3B-Instruct | 3,1B | 32.768 tokens (ampliable) | Apache 2.0 | Hugging Face | Alternativa de tamaño similar con licencia permisiva |
| Phi-3.5-mini-instruct | 3,8B | 128.000 tokens | MIT | Hugging Face | Alternativa de tamaño similar con licencia MIT |

La comparación con el modelo base es la más relevante: este checkpoint no documenta mejoras verificadas frente a Llama-3.2-3B-Instruct, y su licencia (llama3.2) impone las mismas restricciones que el original.

## Limitaciones y advertencias

- Es un checkpoint intermedio (paso 500 de 3.920): no representa el resultado final del entrenamiento y puede presentar un rendimiento inferior al modelo base en tareas generales.
- No se han publicado evaluaciones, benchmarks ni métricas de calidad; cualquier uso en producción carece de validación documentada.
- No se documentan sesgos conocidos, pero al derivar de Llama 3.2 hereda los sesgos del modelo base y los posibles sesgos del dataset de ajuste, que no se describe.
- Riesgo de alucinación: no cuantificado para este checkpoint; en modelos de 3B el riesgo es relevante en tareas de razonamiento abierto.
- Limitaciones de contexto e idioma: no disponibles; no se confirma la ventana de 128.000 tokens del modelo base ni el soporte multilingüe.
- Restricciones de licencia: la licencia llama3.2 impone condiciones de uso comercial, atribución y políticas de uso aceptable; es necesario revisar los términos de Meta antes de cualquier despliegue.
- El repositorio no incluye el estado del optimizador ni el dataset; la reproducibilidad depende del directorio `resume/` y del repositorio de código externo.
- Cero descargas y cero interacciones: no hay evidencia de uso comunitario ni de validación por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_IL_bs4-pass1_IL.500.3920
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio de código del autor: https://github.com/patrickamadeus/imagined-experience
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
