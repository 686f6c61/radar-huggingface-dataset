# patrickamadeus/alfworld_Llama-3.2-3B_SRq38_bs16-s1_ILSR.4000.5308

## Resumen

El modelo `alfworld_Llama-3.2-3B_SRq38_bs16-s1_ILSR.4000.5308` es un ajuste fino completo (full fine-tune) de `meta-llama/Llama-3.2-3B-Instruct`, publicado por el usuario patrickamadeus en Hugging Face. Está especializado en la resolución de tareas de ALFWorld, un entorno de referencia basado en tareas domésticas de TextWorld en el que un agente debe completar objetivos mediante comandos de texto. El modelo forma parte de un experimento de investigación más amplio, alojado en el repositorio GitHub `patrickamadeus/imagined-experience`, centrado en el entrenamiento con experiencia imaginada y reflexión.

El checkpoint publicado corresponde al paso 4.000 de un calendario de 5.308 pasos, es decir, un snapshot intermedio de un entrenamiento que no ha finalizado. Se entrenó con LlamaFactory mediante SFT de ajuste completo, con un learning rate de 1e-5, precisión bf16, AdamW 8-bit paginado y una longitud máxima de 4.096 tokens. La relevancia de este modelo es fundamentalmente investigadora: documenta una receta concreta de entrenamiento (mezcla de filas expertas y filas de reflexión generadas por otro modelo) y reporta un resultado de éxito del 82,8 % en el split "seen" de ALFWorld.

Al tratarse de un ajuste fino de Llama-3.2-3B-Instruct, hereda la arquitectura y las capacidades del modelo base, pero su comportamiento está orientado a un dominio muy específico. No es un modelo de propósito general y no se han publicado datos de benchmarks generalistas para este checkpoint.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2, heredada del modelo base) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrenado con max length 4.096 tokens) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se publican GGUF ni otras variantes) |
| Idiomas soportados | no disponible |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo de `meta-llama/Llama-3.2-3B-Instruct`, por lo que mantiene la arquitectura transformer decoder-only del modelo base, con 3.606.752.256 parámetros. No se ha modificado la arquitectura: el entrenamiento es SFT de ajuste completo con LlamaFactory, learning rate de 1e-5, calendario coseno con un 3 % de warmup por etapa, bf16, AdamW 8-bit paginado, longitud máxima de 4.096 tokens y semilla 1.

El conjunto de entrenamiento de la etapa 1 combina 21.335 filas expertas publicadas (procedentes de `osunlp/early-experience`, fichero `alfworld/expert_sft.jsonl`) con 21.122 filas de reflexión generadas por Qwen3.8-27B-FP8 a partir de las alternativas del propio modelo base y sus resultados reales, filtradas con el modelo base (decisiones D-108 y D-122 del proyecto). En total son 42.457 filas, lo que equivale a 1,51 épocas sobre el calendario de 5.308 pasos con batch efectivo de 16 filas por paso. El checkpoint publicado es un snapshot del paso 4.000, no el modelo final. El estado del optimizador no se publica; el repositorio incluye un directorio `resume/` con la configuración exacta, los hashes del dataset y el commit de git.

## Capacidades

- Generación de texto y razonamiento en el dominio de tareas domésticas de ALFWorld (TextWorld).
- Ejecución de planes de acción multi-paso en entornos textuales: el modelo produce comandos de texto para navegar, manipular objetos y completar objetivos.
- Aprendizaje por reflexión: parte del entrenamiento proviene de filas de reflexión generadas a partir de alternativas y resultados reales, lo que orienta al modelo hacia la corrección de trayectorias fallidas.
- Capacidades heredadas del modelo base Llama-3.2-3B-Instruct (generación general, instrucciones), aunque no se han evaluado ni documentado para este checkpoint.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: sí, orientado específicamente a agentes en entornos textuales tipo ALFWorld.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Investigación en agentes textuales: reproducir o comparar la receta de entrenamiento del proyecto `imagined-experience` sobre ALFWorld, usando este checkpoint como referencia intermedia del paso 4.000 frente al modelo final.
- Evaluación de técnicas de reflexión sintética: analizar cómo influye la mezcla de filas expertas y filas de reflexión generadas por otro modelo en el éxito de tareas domésticas, comparando con el modelo base sin ajustar.
- Agentes de planificación en entornos simulados: emplear el modelo como policy para un agente que debe completar objetivos en un mundo textual, con 4.096 tokens de contexto suficientes para trayectorias de decenas de pasos.
- Estudio de ajuste fino completo en modelos de 3B: servir de caso práctico de full fine-tune con LlamaFactory, bf16 y AdamW 8-bit, útil para quienes diseñan pipelines de SFT reproducibles.
- Benchmark de referencia para ALFWorld: usar el 82,8 % de éxito reportado como línea base al evaluar variantes del mismo experimento (otras ramas, otros checkpoints).
- Reproducibilidad de experimentos: el directorio `resume/` con configuración, hashes y commit permite replicar el entrenamiento y auditar la procedencia de los datos.

## Benchmarks y rendimiento

| Benchmark | Resultado | Condiciones |
|---|---|---|
| ALFWorld, split seen | 82,8 % de éxito | 128 episodios, semillas 1000+, 50 pasos, temperatura 0,4, pesos del update 4.000 de 5.308 |

No se han publicado resultados de benchmarks generalistas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: en torno a 7,2 GB solo para los pesos (tamaño del repositorio), más overhead de activaciones y KV cache; con 4.096 tokens de contexto el consumo adicional es moderado.
- VRAM estimada en cuantización de 8 bits: aproximadamente 3,6-4 GB para los pesos; en 4 bits, alrededor de 2 GB. No se publican ficheros GGUF, por lo que habría que generarlos a partir de los safetensors.
- GPU recomendadas: A100, H100 o L40S para inferencia en bf16 con margen; RTX 4090 (24 GB) y RTX 3090 (24 GB) sobran para bf16.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090, RTX 4080 (16 GB) e incluso en GPUs de 8 GB si se cuantiza a 4 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama tras convertir los pesos a GGUF; también transformers con `device_map="auto"`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento ALFWorld | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alfworld_Llama-3.2-3B_SRq38 (este) | 3,6 B | no disponible (entrenado a 4.096) | 82,8 % (seen) | llama3.2 | Hugging Face |
| meta-llama/Llama-3.2-3B-Instruct (base) | 3,2 B | 128 K | no disponible | llama3.2 | Hugging Face |
| Modelos de la familia Qwen3 de tamaño similar | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación con alternativas de la misma categoría no está disponible en la información proporcionada: no se han publicado resultados de otros modelos sobre el mismo protocolo de evaluación de ALFWorld en los datos consultados.

## Limitaciones y advertencias

- Checkpoint intermedio: los pesos corresponden al paso 4.000 de 5.308, por lo que no representan el modelo final del entrenamiento y su rendimiento puede diferir del definitivo.
- Dominio muy restringido: el ajuste está orientado a ALFWorld y tareas domésticas textuales; su comportamiento fuera de ese dominio no está evaluado y puede degradarse respecto al modelo base.
- Riesgo de alucinación: como todo modelo generativo, puede producir comandos o acciones inválidas en el entorno; el 82,8 % de éxito implica que aproximadamente 1 de cada 5 episodios falla.
- Sesgos conocidos: no se documentan sesgos específicos para este checkpoint; hereda los del modelo base Llama-3.2-3B-Instruct, no evaluados aquí.
- Limitaciones de idioma: no se especifican los idiomas soportados; el entrenamiento se realizó sobre datos de ALFWorld en inglés, por lo que el uso en castellano no está validado.
- Restricciones de licencia: la licencia llama3.2 impone condiciones de uso comercial y obligaciones de atribución ("Built with Llama"); es necesario revisar los términos completos antes de un uso en producción.
- Estado del optimizador no publicado: no es posible reanudar el entrenamiento exactamente desde este checkpoint sin el estado del optimizador, que permanece en la máquina de entrenamiento.
- Sin datos de benchmarks generalistas ni de cuantizaciones publicadas: cualquier uso en producción requeriría una evaluación propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_SRq38_bs16-s1_ILSR.4000.5308
- Repositorio del proyecto: https://github.com/patrickamadeus/imagined-experience
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de filas expertas: https://huggingface.co/datasets/osunlp/early-experience
