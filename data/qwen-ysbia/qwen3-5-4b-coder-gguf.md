# qwen-ysbia/qwen3.5-4b-coder-gguf

## Resumen

Qwen3.5-4B Coder (GGUF) es un ajuste fino (LoRA de 16 bits con Unsloth) del modelo base `Qwen/Qwen3.5-4B`, orientado a asistencia de generación de código y distribuido exclusivamente en formato GGUF cuantizado Q4_K_M. Lo publica el usuario `qwen-ysbia` el 21 de diciembre de 2026 y está pensado para ejecutarse en local con Ollama o LM Studio mediante un único comando, sin necesidad de descargar manualmente los pesos.

El problema que aborda es el despliegue ligero de un asistente de código en máquinas sin GPU de datacenter: el archivo Q4_K_M ocupa 2,622 GB y el entrenamiento completo se realizó en una Tesla T4 gratuita de Google Colab con un pico de 11,03 GB de VRAM. El ajuste se hizo sobre 3.096 ejemplos en formato ChatML a partir de 3.000 muestras de `ise-uiuc/Magicoder-OSS-Instruct-75K` más 12 semillas originales de preguntas y respuestas sobre código en chino, con prioridad declarada de responder en chino.

Es relevante como ejemplo reproducible de extremo a extremo (el repositorio de GitHub incluye el cuaderno de Colab), aunque el propio autor lo presenta como experimento de aprendizaje y no como modelo de producción. El alcance de parámetros de la etiqueta no está verificado y no debe usarse para inferir tamaño de pesos ni requisitos de VRAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer, ajuste fino LoRA de 16 bits sobre Qwen3.5-4B (detalle de bloques, atención y capas no disponible) |
| Parametros totales | No disponible (el nombre indica "4B"; el recuento no está verificado) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible en la ficha; el entrenamiento usó seq 2048 |
| Tipos de cuantizacion | Q4_K_M (única publicada); el repositorio pesa 2,8 GB y el GGUF 2,622 GB |
| Idiomas soportados | Chino (zh) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (Q4_K_M); entrenado con LoRA 16 bits y exportado a GGUF |

## Arquitectura y entrenamiento

El modelo parte de `unsloth/Qwen3.5-4B`, cuyo upstream es `Qwen/Qwen3.5-4B` bajo Apache 2.0. El ajuste se realizó con LoRA de 16 bits, rango r=16, sobre el modelo base, con la indicación explícita de que Unsloth no recomienda QLoRA de 4 bits para Qwen3.5. La configuración de entrenamiento fue: longitud de secuencia 2048, batch 2 con acumulación de gradiente 4 (batch efectivo 8), learning rate 2e-4 con decaimiento coseno, una época y 387 pasos. El cálculo de pérdida se aplicó únicamente a los tokens de respuesta en formato ChatML.

El conjunto de datos combinó 3.000 muestras aleatorias de `ise-uiuc/Magicoder-OSS-Instruct-75K` (licencia MIT) con 12 semillas originales de preguntas y respuestas sobre código en chino repetidas 8 veces, para un total de 3.096 ejemplos. El entrenamiento se ejecutó en una Tesla T4 gratuita de Google Colab en 80,0 minutos con un pico de 11,03 GB de VRAM. La pérdida registrada bajó de 0,454703 en el paso 10 a 0,267270 en el paso 380 (último valor registrado). No se documenta uso de RLHF, DPO ni decodificación especulativa. Solo se ajustó la capa de lenguaje: la exportación de vision projector (mmproj) falló y no afecta al uso textual. El autor validó el resultado respondiendo a cuatro preguntas de revisión de código en chino, todas correctas.

## Capacidades

- Generación de texto y de código en formato conversacional (pipeline `text-generation`, etiqueta `conversational`).
- Asistencia de programación: escritura de funciones y ejemplos en Python y JavaScript, según los prompts de muestra de la model card.
- Explicación de conceptos de programación y revisión de código, con énfasis declarado en chino.
- Respuestas prioritariamente en chino (idioma principal de entrenamiento junto con inglés).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso explícito.
- Capacidades de visión no operativas: el mmproj no se exportó correctamente.
- Modo de pensamiento o etiquetas think: no disponible.

## Casos de uso

- Asistente de código embebido en el terminal o el editor local: enrutando las peticiones a via Ollama (`ollama run hf.co/qwen-ysbia/qwen3.5-4b-coder-gguf`), sin salida a la red y con un único archivo de 2,6 GB en disco.
- Autocompletado y generación de utilidades en Python y JavaScript: el modelo se ha entrenado con ejemplos de instrucciones de código tipo Magicoder, incluidos casos de funciones concretas (aplanar arrays anidados, encontrar el elemento más frecuente de una lista).
- Explicación de errores habituales de programación: la model card incluye como caso de muestra explicar el problema de parámetros mutables por defecto (`lst=[]`) y ofrecer la corrección.
- Revisión de código en chino: el autor verificó cuatro preguntas de revisión de código en chino con respuestas correctas, lo que lo hace viable para equipos con documentación o comentarios en ese idioma.
- Prototipado educativo y pruebas en aula: cabe en un portátil con CPU y sustituye a la API generativa para ejercicios de demostración de código.
- Validación reproducible de pipelines de ajuste fino: el repositorio de GitHub incluye el cuaderno de Colab completo (80 minutos en T4), útil para replicar el flujo Unsloth + LoRA + exportación GGUF antes de escalar a datos propios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los únicos datos cuantitativos del proceso son durante el entrenamiento: pérdida de 0,454703 en el paso 10 y 0,267270 en el paso 380, con 387 pasos totales, sobre 3.096 ejemplos, en 80,0 minutos de Tesla T4 con 11,03 GB de VRAM pico. No se informa de MMLU, HumanEval, GSM8K ni de throughput o latencia en inferencia.

## Requisitos de hardware

- Disco: 2,622 GB para el archivo GGUF Q4_K_M (2,8 GB para el repositorio completo).
- VRAM estimada en inferencia: no consta una medición del autor; el pico registrado de 11,03 GB corresponde al entrenamiento con LoRA de 16 bits en T4, no al modelo cuantizado en ejecución.
- GPU recomendadas: el autor no especifica; el ajuste se hizo en NVIDIA Tesla T4. No hay datos para A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: el propio autor propone el uso en Ollama y LM Studio en local; el archivo es idéntico al que se carga desde esos entornos, aunque no publica mediciones en GPU de consumo concretas.
- Opciones de despliegue: Ollama (pull directo desde Hugging Face o Modelfile local con system prompt en chino), LM Studio (búsqueda dentro de la app o descarga del `.gguf`), y cualquier motor compatible con GGUF. No se documenta vLLM ni TGI, que no consumen GGUF de este tipo directamente.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen-ysbia/qwen3.5-4b-coder-gguf | No verificado (nombre 4B) | No disponible | Sin benchmarks; loss 0,457 → 0,267 en 387 pasos | Apache 2.0 | GGUF Q4_K_M en Hugging Face, Ollama y LM Studio |
| Qwen/Qwen3.5-4B (base) | No disponible | No disponible | No disponible en la información suministrada | Apache 2.0 | Pesos oficiales en Hugging Face |
| Alternativa instruct de 4B en GGUF | No disponible | No disponible | No disponible | No disponible | No disponible |

Solo se dispone de un modelo comparable documentado en la información facilitada (el base `Qwen/Qwen3.5-4B`), y no se han obtenido datos de benchmarks ni de otros modelos de tamaño similar en la búsqueda realizada.

## Limitaciones y advertencias

- Entrenamiento muy ligero: una época sobre 3.096 ejemplos; el autor lo califica explícitamente como experimento de aprendizaje, no apto para producción.
- Dominio del inglés en los datos fuente (Magicoder-OSS-Instruct-75K); el chino depende del system prompt y de 12 semillas repetidas 8 veces. Se recomienda indicar «用中文回答» o el equivalente en castellano en el system prompt.
- Riesgo de alucinación no evaluado: no hay benchmarks, ni pruebas de APIs inexistentes o de código que no se ejecuta.
- Solo se publica cuantización Q4_K_M; la pérdida de precisión de esa cuantización no se ha medido frente al modelo de 16 bits.
- Visión inutilizable: la exportación del mmproj falló, por lo que las capacidades multimodales del base no están disponibles.
- El alcance de parámetros de la etiqueta no está verificado; no debe deducirse de él la VRAM necesaria.
- Descargas muy bajas (582) y ningún like (0): el modelo carece de validación comunitaria o mantenimiento que respalde su uso.
- Licencia Apache 2.0 heredada del base; el autor declara no tener afiliación ni respaldo de Alibaba Cloud ni del Qwen Team, lo que conviene tener presente si se usa en productos comerciales.
- Contexto efectivo del entrenamiento limitado a 2048 tokens; no hay evidencia de degradación o soporte para ventanas mayores.

## Enlaces

- https://huggingface.co/qwen-ysbia/qwen3.5-4b-coder-gguf
- https://huggingface.co/Qwen/Qwen3.5-4B
- https://huggingface.co/unsloth/Qwen3.5-4B
- https://huggingface.co/datasets/ise-uiuc/Magicoder-OSS-Instruct-75K
- https://github.com/19911372331/-qwen3.5-4b-coder (código de entrenamiento y cuaderno de Google Colab)
- https://qwencode.co.com/ (referencia de la búsqueda web sobre Qwen Code; no es un recurso del modelo)
