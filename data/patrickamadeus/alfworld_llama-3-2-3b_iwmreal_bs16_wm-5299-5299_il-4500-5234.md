# patrickamadeus/alfworld_Llama-3.2-3B_IWMreal_bs16_WM.5299.5299_IL.4500.5234

## Resumen

Este repositorio contiene un ajuste fino completo (full fine-tune) de `meta-llama/Llama-3.2-3B-Instruct` orientado a tareas de agente en entornos de texto, concretamente al benchmark ALFWorld (tareas domésticas de TextWorld). Lo publica el usuario `patrickamadeus` como parte de una línea de trabajo sobre "imagined experience" (experiencia imaginada) en la que se entrena primero un modelo del mundo y después se aplica imitación sobre transiciones expertas. El checkpoint subido corresponde al paso 4.500 de un esquema de 5.234 pasos de la segunda etapa, por lo que no es el modelo final de la programación de entrenamiento.

La relevancia es acotada: no se trata de un modelo generalista nuevo, sino de un artefacto de investigación reproducible con una convención de nombres muy explícita que codifica benchmark, modelo base, brazo experimental, batch, etapas y pasos. El autor documenta hiperparámetros, procedencia del dataset y resultados de evaluación en ALFWorld (79,7 % de éxito sobre 128 episodios del split "seen"), lo que facilita la replicación pero limita su uso fuera de ese dominio.

El modelo base es un transformer decoder-only de 3.606.752.256 parámetros con contexto nativo de 128.000 tokens en Llama 3.2, aunque el entrenamiento se realizó con longitud máxima de 4.096 tokens. La licencia es la Llama 3.2 Community License, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), ajuste fino completo |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 128.000 tokens en el modelo base; entrenado con max length 4.096 |
| Tipos de cuantizacion | no disponible (el repo solo publica pesos safetensors en bf16) |
| Idiomas soportados | no disponible (heredados del modelo base, sin evaluacion especifica) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |
| Tamano del repositorio | 7,2 GB |
| Modelo base | meta-llama/Llama-3.2-3B-Instruct |
| Benchmark objetivo | ALFWorld (TextWorld household tasks) |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

La arquitectura es la de Llama 3.2 3B Instruct sin modificaciones estructurales: transformer decoder-only denso con atención por grupos (GQA) y RoPE. El ajuste es un SFT completo (no LoRA) realizado con LlamaFactory, learning rate 1e-5, schedule coseno con 3 % de warmup por etapa, precisión bf16, AdamW paginado de 8 bits, longitud máxima de 4.096 tokens y semilla 0.

El entrenamiento se divide en dos etapas encadenadas. La primera, etiquetada `WM.5299.5299`, entrena un modelo del mundo sobre 84.780 filas de la forma (estado, acción) → siguiente observación real, combinando transiciones expertas con alternativas propuestas por el propio Llama-3.2-3B-Instruct y sus resultados reales; se completó una época (5.299 pasos, cerrada). La segunda, `IL.4500.5234`, inicializa desde la etapa anterior y aplica imitación sobre 21.335 filas expertas liberadas (`osunlp/early-experience`, `alfworld/expert_sft.jsonl`), con 3,37 épocas planificadas; el checkpoint publicado es un snapshot en el paso 4.500 de 5.234, es decir, a mitad de schedule y no al final. El estado del optimizador no se sube al repositorio; solo los pesos y, en `resume/`, la configuración exacta, hashes de dataset y commit de git.

## Capacidades

- Generación de texto y razonamiento de propósito general heredados de Llama 3.2 3B Instruct.
- Ejecución de políticas de agente en entornos de texto tipo ALFWorld: selección de acciones a partir de observaciones y del historial de la tarea.
- Modelado del mundo: predicción de la siguiente observación dado un estado y una acción (capacidad entrenada explícitamente en la primera etapa).
- Seguimiento de instrucciones multi-turno dentro de un episodio de agente.
- Formato de acción compatible con el espacio de acciones de ALFWorld (comandos de navegación, manipulación e inspección de objetos).
- Soporte de tool calling y function calling: no documentado específicamente para este checkpoint.
- Capacidades multimodales, audio o visión: no disponibles.
- Modo de razonamiento explícito (etiquetas think): no documentado; el entrenamiento no menciona datos de razonamiento extendido.

## Casos de uso

- Evaluación de investigación en ALFWorld: reproducción del resultado reportado (79,7 % de éxito con 128 episodios del split seen, 50 pasos, temperatura 0,4) para comparar contra otros métodos de agente.
- Estudio de "imagined experience": utilizar la primera etapa (modelo del mundo) como generador de transiciones sintéticas y medir el efecto en la política final de imitación.
- Baseline de agente textual en entornos domésticos simulados: integrarlo en un bucle de rollout que reciba observaciones de TextWorld y devuelva comandos, útil para comparar con políticas basadas en prompting de modelos mayores.
- Ablación de etapas de entrenamiento: comparar este checkpoint (paso 4.500 de 5.234) con el modelo final y con el base Instruct para aislar la contribución de la etapa de imitación.
- Generación de datos de entrenamiento para modelos del mundo: usar el modelo para proponer acciones alternativas sobre estados y filtrar por resultado real, replicando el pipeline descrito.
- Docencia y divulgación sobre agentes LLM: ejemplo compacto (3B) y de bajo coste de inferencia para ilustrar planificación de acciones en entornos con estado parcialmente observable.

## Benchmarks y rendimiento

| Benchmark | Configuracion | Resultado |
|---|---|---|
| ALFWorld (split seen) | 128 episodios, 50 pasos, temperatura 0,4, checkpoint paso 4.500/5.234 | 79,7 % de éxito |

No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks de propósito general para este checkpoint. Tampoco se aportan métricas del modelo base en las mismas condiciones, por lo que no es posible calcular la ganancia atribuible al ajuste.

## Requisitos de hardware

- VRAM estimada en bf16: aproximadamente 7,2 GB solo para pesos; con caché KV para 4.096 tokens y overhead de runtime, entre 9 y 12 GB según implementación.
- VRAM estimada en cuantización de 8 bits: en torno a 4 GB de pesos; en 4 bits, en torno a 2,2 GB.
- GPU recomendadas: A100 40/80 GB o H100 para evaluación por lotes a máxima longitud; RTX 4090, RTX 3090 o L40S para inferencia individual en bf16.
- GPU de consumo: cabe en RTX 4090, RTX 3090, RTX 4080 y, con cuantización 4 bits, en GPUs de 8 GB como RTX 3070 o RTX 4060.
- Opciones de despliegue: vLLM y TGI para serving con batching; llama.cpp y Ollama requieren conversión previa a GGUF, no incluida en el repositorio; Transformers con `device_map` para uso puntual.
- Latencia y throughput: no disponibles; no se han publicado mediciones para este checkpoint.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (alfworld_Llama-3.2-3B) | 3,6 B | 4.096 en entrenamiento (128k nativo) | Agente ALFWorld, modelo del mundo | Llama 3.2 | Hugging Face, 0 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,2 B | 128.000 | Propósito general, instrucciones | Llama 3.2 | Hugging Face, ampliamente usado |
| Qwen2.5-3B-Instruct | 3,1 B | 32.768 | Propósito general, multilingüe | Apache 2.0 | Hugging Face |
| osunlp/early-experience (referencia de datos) | no aplica | no aplica | Dataset de imitación ALFWorld | según repositorio | Hugging Face |

La comparación directa con alternativas de agente en ALFWorld no está disponible en la información proporcionada; el autor no incluye una tabla comparativa contra otras políticas.

## Limitaciones y advertencias

- El checkpoint publicado es un snapshot intermedio (paso 4.500 de 5.234), no el modelo final del schedule; el rendimiento reportado corresponde a ese estado y puede no ser el óptimo de la ejecución.
- El ajuste está altamente especializado en ALFWorld: el formato de acción y la distribución de observaciones son específicos, y el rendimiento fuera de ese entorno no está evaluado.
- No se documentan evaluaciones de sesgo, toxicidad ni alucinación para este checkpoint; al ser un fine-tune de Llama 3.2 3B, hereda los sesgos del modelo base y de los datos de instrucciones.
- La segunda etapa solo cubre 3,37 épocas planificadas sobre 21.335 filas expertas; el riesgo de sobreajuste al conjunto experto no se analiza en la model card.
- La licencia Llama 3.2 Community License impone restricciones de uso comercial (umbral de 700 millones de usuarios mensuales), obligación de atribución "Built with Llama" y políticas de uso aceptable; conviene revisar los términos antes de cualquier despliegue en producción.
- El repositorio no incluye estado del optimizador, tokenizador propio ni configuración de generación; para reanudar el entrenamiento hay que consultar `resume/` y el repositorio de GitHub referenciado.
- El modelo no incluye adaptaciones para tool calling ni para razonamiento multi-paso fuera del bucle de agente de ALFWorld.
- Cero descargas y cero likes en el momento de la consulta: no hay validación independiente de los resultados reportados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_IWMreal_bs16_WM.5299.5299_IL.4500.5234
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio de código del autor: https://github.com/patrickamadeus/imagined-experience
- Dataset de imitación experta: https://huggingface.co/datasets/osunlp/early-experience
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
