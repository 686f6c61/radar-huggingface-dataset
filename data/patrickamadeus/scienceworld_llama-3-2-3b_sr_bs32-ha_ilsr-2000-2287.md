# patrickamadeus/scienceworld_Llama-3.2-3B_SR_bs32-hA_ILSR.2000.2287

## Resumen

scienceworld_Llama-3.2-3B_SR_bs32-hA_ILSR.2000.2287 es un fine-tune completo (full fine-tune) de meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus en Hugging Face. El modelo está especializado en la resolución de tareas del benchmark ScienceWorld, un entorno de texto interactivo que evalúa agentes capaces de razonar sobre experimentos científicos y ejecutar acciones paso a paso. El nombre codifica la receta de entrenamiento: benchmark (scienceworld), modelo base (Llama-3.2-3B), técnica de auto-reflexión (SR, self-reflection), batch efectivo de 32 filas y el estado del checkpoint (paso 2.000 de 2.287).

La relevancia del modelo es acotada y muy específica: se trata de un artefacto de investigación orientado a reproducir y estudiar el entrenamiento de agentes con datos de experiencias expertas y filas de reflexión (early experience), no un modelo de propósito general. Con 3.606.752.256 parámetros reales en safetensors y un repositorio de 7,2 GB, hereda la arquitectura transformer decoder-only de Llama 3.2 y la licencia llama3.2.

Es un modelo de nicho: su valor está en el pipeline de datos (38.119 trayectorias expertas más 35.065 filas de reflexión) y en el resultado reportado de 68,5 % de éxito en las 200 partidas de test de ScienceWorld, no en capacidades generales de conversación o código.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 4.096 tokens (longitud máxima de entrenamiento) |
| Tipos de cuantizacion | No disponible (repo solo con safetensors en bf16) |
| Idiomas soportados | No disponible (heredados de Llama 3.2, sin confirmar por el autor) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de meta-llama/Llama-3.2-3B-Instruct, un transformer decoder-only denso de aproximadamente 3.600 millones de parámetros, y aplica un full fine-tune con LlamaFactory SFT. La configuración reportada incluye learning rate de 1e-5, schedule coseno con 3 % de warmup por etapa, precisión bf16, AdamW paginado de 8 bits, longitud máxima de 4.096 tokens y semilla 0. El batch efectivo es de 32 filas por actualización del optimizador.

La innovación está en la composición del dataset, no en la arquitectura. La etapa ILSR combina 38.119 trayectorias expertas liberadas (una muestra por estado, con las respuestas anteriores reducidas a la acción) y 35.065 filas de reflexión del dataset osunlp/early-experience, también reducidas a la acción. En total son 73.184 filas mezcladas y barajadas, lo que equivale a 0,87 épocas en 2.287 pasos. El checkpoint publicado corresponde al paso 2.000, es decir, una instantánea tomada antes de completar el schedule (los dos números del nombre no son iguales).

## Capacidades

- Razonamiento secuencial sobre entornos de texto: el modelo está entrenado para emitir acciones válidas en el simulador ScienceWorld a partir de observaciones.
- Ejecución de planes multi-paso: las trayectorias de entrenamiento incluyen cadenas de acciones con estado parcial, lo que favorece el razonamiento de agente.
- Auto-reflexión: el entrenamiento incorpora filas de reflexión (early experience) que modelan la revisión de acciones previas antes de decidir la siguiente.
- Generación de texto general: conserva las capacidades del Llama-3.2-3B-Instruct original, aunque el fine-tune puede degradarlas por especialización.
- Tool calling y function calling: no confirmado por el autor; el modelo base lo soporta, pero el fine-tune no documenta su preservación.
- Capacidades multilingües: no documentadas; se heredan del modelo base sin verificación.
- Modo thinking explícito: no disponible; el autor no menciona etiquetas think ni modo de razonamiento extendido.

## Casos de uso

- Investigación en agentes sobre ScienceWorld: reproducción de experimentos de aprendizaje por imitación y auto-reflexión, usando el checkpoint como baseline con resultado reportado de 68,5 % de éxito.
- Evaluación de pipelines de datos de agente: comparar la receta SR (expertos más reflexión) frente a entrenamientos solo con expertos, aislando el efecto de las 35.065 filas de reflexión.
- Simulación de experimentos científicos en texto: el modelo puede actuar como agente que propone y ejecuta pasos en entornos educativos de química y física básicas.
- Estudio de sobreajuste y checkpoints intermedios: al ser una instantánea al 87 % del schedule, sirve para analizar la evolución del rendimiento entre pasos 2.000 y 2.287.
- Generación de trayectorias sintéticas para data augmentation: usar el modelo para producir acciones candidatas que luego se filtran con el simulador.
- Base para fine-tunes posteriores en tareas de razonamiento encadenado con contexto de hasta 4.096 tokens, aprovechando que ya está alineado con formato de acción.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado |
|---|---|---|
| ScienceWorld (AgentGym, 200 partidas de test y 139 no vistas) | Tasa de exito, 30 rondas, temperatura 0,4 | 68,5 % (pesos en el update 2.000 de 2.287) |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en bf16: unos 7,2 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica 10-12 GB para contexto de 4.096 tokens.
- VRAM estimada en cuantización de 8 bits: alrededor de 4 GB de pesos, con 6-8 GB totales.
- VRAM estimada en cuantización de 4 bits (si se genera GGUF): unos 2,5 GB de pesos, con 4-6 GB totales.
- GPU recomendadas: A100 40 GB, H100 80 GB o L40S para despliegue en producción; RTX 4090 (24 GB) y RTX 3090 (24 GB) sobradas para inferencia en bf16.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090, RTX 4080 (16 GB) e incluso RTX 4060 Ti (16 GB) en bf16; en 8 GB solo con cuantización.
- Opciones de despliegue: vLLM, TGI, llama.cpp y Ollama tras convertir los safetensors a GGUF; el repo no incluye pesos cuantizados.
- Latencia y throughput: no disponibles; no hay mediciones publicadas por el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| scienceworld_Llama-3.2-3B_SR (este) | 3,6 B | 4.096 | Agente ScienceWorld | llama3.2 | Hugging Face |
| meta-llama/Llama-3.2-3B-Instruct | 3,2 B | 128 K | Propósito general, instrucciones | llama3.2 | Hugging Face |
| Qwen2.5-3B-Instruct | 3,1 B | 32 K | Propósito general, multilingüe | Apache 2.0 | Hugging Face |

La comparación con alternativas especializadas en agentes científicos no está disponible: no se conocen otros fine-tunes públicos de ScienceWorld con resultados comparables en la información proporcionada. Frente al modelo base, este fine-tune reduce el contexto efectivo a 4.096 tokens y sacrifica generalidad a cambio de un rendimiento específico en el entorno.

## Limitaciones y advertencias

- Especialización extrema: el fine-tune está orientado a ScienceWorld y puede degradar el rendimiento en conversación general, código o matemáticas respecto al modelo base.
- Contexto limitado: 4.096 tokens de entrenamiento, muy por debajo de los 128 K del Llama-3.2-3B-Instruct original.
- Checkpoint intermedio: los pesos corresponden al paso 2.000 de 2.287, no al final del schedule; el rendimiento puede no ser el óptimo de la receta.
- Licencia llama3.2: impone restricciones de uso comercial y obligaciones de atribución; conviene revisar los términos antes de producción.
- Riesgo de alucinación: como todo modelo generativo, puede emitir acciones inválidas en el simulador; el resultado del 68,5 % implica un 31,5 % de fallos.
- Sesgos: no documentados por el autor; se heredan los del corpus de Llama 3.2 y los del dataset early-experience.
- Idiomas: no confirmados; el entrenamiento se realizó sobre datos en inglés, por lo que el rendimiento en castellano es incierto.
- Reproducibilidad: el autor documenta semilla, learning rate y schedule, pero no publica curvas de entrenamiento ni el script exacto de mezcla de datos.
- Uso en producción: no recomendado como modelo generalista; su valor es de investigación.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/scienceworld_Llama-3.2-3B_SR_bs32-hA_ILSR.2000.2287
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de reflexión: https://huggingface.co/datasets/osunlp/early-experience
- No se han encontrado en la busqueda web papers, blogs, repositorios ni demos adicionales asociados a este modelo.
