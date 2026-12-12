# patrickamadeus/tauretail_Llama-3.2-3B_Shuffled_bs16-s1_ILSR.500.960

## Resumen

`tauretail_Llama-3.2-3B_Shuffled_bs16-s1_ILSR.500.960` es un ajuste fino completo (full fine-tune) del modelo instructivo `meta-llama/Llama-3.2-3B-Instruct` de Meta, publicado por el usuario patrickamadeus. No se trata de un modelo generalista, sino de un checkpoint intermedio de un experimento de investigación orientado a mejorar el comportamiento agéntico en tareas de atención al cliente del dominio retail, evaluado sobre el benchmark tau-bench. El nombre codifica la configuración experimental: brazo "Shuffled", batch efectivo de 16 filas por paso y un snapshot tomado en el paso 500 de un calendario de 960 actualizaciones.

El modelo conserva la arquitectura transformer decoder-only de Llama 3.2 3B, con 3.606.752.256 parámetros reales según los pesos en safetensors. Su relevancia es fundamentalmente metodológica: documenta una receta de SFT con LlamaFactory sobre trayectorias de agente generadas con APIGen-MT-5k y filas de reflexión sintetizadas por Qwen3.8-27B-FP8, mezcladas y filtradas con el propio modelo base. El resultado reportado es una tasa de éxito del 26,5 sobre las 115 tareas de test de tau-bench retail, medido con pass^1 y pass^4 a 30 pasos de agente y temperatura 0.

Es un artefacto de investigación con 28 descargas y sin pipeline declarado, por lo que debe tratarse como material reproducible de un experimento, no como un modelo listo para producción. La licencia heredada es llama3.2, lo que impone las condiciones de uso de Meta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), ajuste fino completo |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens (longitud máxima de entrenamiento); contexto nativo del base no disponible en la información |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors en bf16) |
| Idiomas soportados | no disponible (heredados del base Llama 3.2, sin confirmación del autor) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo de `meta-llama/Llama-3.2-3B-Instruct`, un transformer decoder-only con atención causal estándar. El entrenamiento se realizó con LlamaFactory en modo SFT, con learning rate 1e-5, schedule coseno con 3 % de warmup por etapa, precisión bf16, AdamW paginado de 8 bits, longitud máxima de 4.096 tokens y semilla 1. El batch efectivo fue de 16 filas por actualización de optimizador.

La etapa 1 (ILSR.500.960) combina dos fuentes de datos mezcladas aleatoriamente: 4.838 trayectorias retail de APIGen-MT-5k (semilla 0), limpiadas y replicadas en tau-bench, con una fila por respuesta del agente, y 2.831 filas de reflexión generadas por Qwen3.8-27B-FP8 a partir de las alternativas del modelo base y resultados reales, mezcladas entre estados y filtradas con el modelo base. En total son 7.669 filas, lo que equivale a 1,04 épocas en el paso 500. El checkpoint publicado es un snapshot intermedio: el estado del optimizador no se incluye, solo los pesos, y la carpeta `resume/` del repositorio contiene la configuración exacta, los hashes del dataset y el commit de git.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno, heredados de Llama 3.2 3B Instruct.
- Comportamiento agéntico en dominios de retail: el ajuste se orienta a la resolución de tareas de atención al cliente con llamadas a herramientas y múltiples pasos.
- Soporte de tool calling y function calling, implícito en el formato de trayectorias de tau-bench sobre el que se entrena.
- Razonamiento multi-paso con hasta 30 pasos de agente en la evaluación reportada.
- Capacidades multilingües: no confirmadas por el autor; dependen del modelo base.
- No se documentan modos especiales como thinking mode, visión o audio.

## Casos de uso

- Investigación en aprendizaje agéntico: sirve como checkpoint reproducible para estudiar el efecto de mezclar trayectorias de experto con filas de reflexión sintéticas en tareas de retail.
- Reproducción de experimentos: la carpeta `resume/` con configuración, hashes y commit permite replicar el entrenamiento y comparar contra el paso 960 final.
- Evaluación en tau-bench retail: útil como línea base intermedia para medir la curva de aprendizaje entre el paso 500 y el final del schedule.
- Prototipado de agentes de atención al cliente en dominio retail: el modelo puede gestionar conversaciones con llamadas a herramientas dentro de una ventana de 4.096 tokens.
- Estudio de destilación desde modelos mayores: las filas de reflexión generadas por Qwen3.8-27B-FP8 permiten analizar cómo transfiere conocimiento un modelo grande a uno de 3B.
- Comparación de estrategias de mezcla de datos: el brazo "Shuffled" frente a otras variantes del mismo experimento permite aislar el efecto del orden y la mezcla de filas.

## Benchmarks y rendimiento

| Benchmark | Métrica | Resultado |
|---|---|---|
| tau-bench retail (115 tareas de test, 4 trials, 30 pasos, temperatura 0) | pass^1 / pass^4 (éxito) | 26,5 (paso 500 de 960) |

No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: en torno a 7,2 GB solo para pesos, más overhead de activaciones y caché KV; con 4.096 tokens de contexto conviene reservar 10-12 GB.
- En cuantización de 8 bits: aproximadamente 4 GB de pesos; en 4 bits, unos 2,5 GB, aunque el autor no publica versiones cuantizadas.
- GPU recomendadas: A100 40 GB o H100 para entrenamiento y evaluación a gran escala; RTX 4090 (24 GB) o RTX 3090 para inferencia en bf16 con contexto completo.
- Cabe en GPU de consumo: sí, en RTX 4090, 3090, 4080 y tarjetas con 12 GB o más en cuantización de 8 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp y Ollama tras convertir los pesos a GGUF; el repositorio solo incluye safetensors.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tauretail_Llama-3.2-3B_Shuffled (este) | 3,6 B | 4.096 (entrenamiento) | Ajuste agéntico retail, checkpoint intermedio | llama3.2 | Hugging Face, 28 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,2 B | 128 K (nativo) | Instructivo generalista | llama3.2 | Hugging Face, ampliamente disponible |
| Qwen2.5-3B-Instruct | 3,1 B | 32 K | Instructivo generalista multilingüe | Apache 2.0 | Hugging Face |

La comparación directa con el base es la más informativa: este checkpoint sacrifica contexto nativo y generalidad a cambio de especialización en tau-bench retail, y su rendimiento solo es comparable dentro de ese benchmark. No se dispone de resultados de benchmarks de los modelos alternativos en la información proporcionada para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Es un checkpoint intermedio (paso 500 de 960), no el modelo final del schedule; su rendimiento puede mejorar o degradar en los pasos restantes.
- El éxito reportado en tau-bench retail es del 26,5, una cifra modesta que refleja un estado temprano del entrenamiento y no un sistema listo para producción.
- El contexto de entrenamiento está limitado a 4.096 tokens, muy por debajo de los 128 K nativos del base, lo que restringe conversaciones largas.
- Riesgo de alucinación inherente a un modelo de 3B ajustado sobre datos sintéticos generados por otro modelo.
- Sesgos: no documentados por el autor; se heredan los del base Llama 3.2 y los del dataset APIGen-MT-5k.
- La licencia llama3.2 impone restricciones de uso comercial y obligaciones de atribución; debe revisarse antes de cualquier despliegue.
- No hay pipeline declarado ni idiomas confirmados, y el estado del optimizador no se publica, lo que limita la reanudación exacta del entrenamiento.
- El modelo está especializado en retail; su rendimiento fuera de ese dominio no está evaluado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/tauretail_Llama-3.2-3B_Shuffled_bs16-s1_ILSR.500.960
- Repositorio del experimento: https://github.com/patrickamadeus/imagined-experience
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
