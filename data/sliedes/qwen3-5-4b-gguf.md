# sliedes/Qwen3.5-4B-GGUF

## Resumen

Qwen3.5-4B-GGUF (sliedes/Qwen3.5-4B-GGUF) es un conjunto de cuantizaciones GGUF publicadas por sliedes sobre el modelo base Qwen/Qwen3.5-4B, de la familia Qwen 3.5. El repo contiene dos ficheros para llama.cpp en versiones de stock: `Qwen3.5-4B-D-Q4_K_XL.gguf` (2,991 GB) y `Qwen3.5-4B-D-Q3_K_XL.gguf` (2,529 GB), con 5,53 y 4,52 bits por peso en las capas respectivamente. La "D" indica cuantización dinámica: cada tensor recibe su propio tipo.

El problema que aborda este repo no es nuevo entrenamiento, sino perder menos precisión al comprimir un modelo de 4.326.350.848 parámetros a un tamaño que quepa cómodamente en GPUs de consumo. Según el autor, sus ficheros logran una divergencia KL entre un 29% y un 38% menor que los generados con la herramienta actual de llama.cpp al mismo tamaño, y entre un 55% y un 75% menor que los de Unsloth para este modelo (anteriores). En MMLU-Pro empata con el original BF16, mientras que otros benchmarks apenas distinguen entre ficheros.

Es relevante porque demuestra que, con calibración ajustada (imatrix sobre texto web, código, matemáticas, respuestas de chat del propio modelo y prompts de código con sus respuestas), el coste de cuantizar un 4B puede reducirse prácticamente a cero en el escalón Q4. La licencia Apache 2.0 y el formato GGUF lo hacen directamente desplegable en llama.cpp, Ollama y derivados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen/Qwen3.5-4B; la cuantizacion no altera la arquitectura del original) |
| Parametros totales | 4.326.350.848 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF dinámica: Q4_K_XL (5,53 bits/peso, 2,991 GB) y Q3_K_XL (4,52 bits/peso, 2,529 GB) |
| Idiomas soportados | no disponibles (la evaluacion de KL cubre texto web en cinco idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

Este repositorio no contiene entrenamiento: es una cuantizacion del modelo Qwen/Qwen3.5-4B. Detalles concretos de la arquitectura del base (transformer, atencion, contexto) no se incluyen en la informacion disponible. Lo que si se documenta es el proceso de cuantizacion: metodo dinamico por tensor ("D"), con una matriz de importancia (imatrix) calibrada sobre una mezcla de texto web en cinco idiomas, codigo, matematicas, respuestas de chat generadas por el propio modelo (con etiquetas think activadas y desactivadas) y prompts de codigo con sus respuestas. El autor indica que un informe tecnico y una implementacion limpia estan en preparacion, y que el proceso completo se describe en METHOD.md.

La innovacion principal es la comparacion cuantitativa frente a la herramienta de llama.cpp (`llama-quantize --target-size`, incorporada en diciembre de 2026) y frente a los ficheros de Unsloth, que usan su metodo Dynamic 2.0 (version anterior a la 3.1 que emplean en modelos mayores). En KL absoluta sobre texto web (nats por token): Q4 propio 0,0086 frente a 0,0137 de llama.cpp y 0,0199 de Unsloth (mayo); Q3 propio 0,0208 frente a 0,0320 y 0,0628. Las comparaciones se hacen con tamanos iguales con 11 kB de margen. En la retencion de los primeros 32 tokens en greedy sobre 700 prompts de codigo y documentos largos (solo Q3), el fichero propio mantiene la salida identica al original en el 17,7% de los casos con thinking off y el 30,6% con thinking on, frente al 4,0% y 10,4% de Unsloth (mayo).

## Capacidades

- Generacion de texto y conversacion multiturno (el repo incluye la etiqueta `conversational`).
- Modo razonamiento activable/desactivable: la card evalua por separado "thinking on" y "thinking off", lo que confirma soporte de etiquetas think.
- Generacion de codigo: se mide con 600 prompts repo-level de 17 repositorios y con las respuestas de codigo del propio modelo.
- Matematicas y resolucion de problemas: se evalua con GSM8K.
- Seguimiento de instrucciones: se evalua con IFEval.
- Tool calling / function calling: se evalua con BFCL (87,3 en Q4).
- Razonamiento de conocimiento general: se evalua con MMLU-Pro (50,0 en Q4, igual que el original).
- Transcripciones de agentes: aparecen en la evaluacion de KL de Q3 ("agent transcripts written by other models").
- Multilingue: la calibracion y evaluacion incluyen texto web en cinco idiomas; la lista concreta de idiomas no se detalla.

## Casos de uso

- Atencion al cliente automatizada: el modelo mantiene conversaciones multiturno y el Q4 conserva 87,3 en BFCL y 80,4 en IFEval, por lo que puede gestionar dialogos con seguimiento de instrucciones y llamadas a herramientas de consulta de pedidos o CRM.
- Asistente de codigo en local: los ficheros se calibraron tambien sobre prompts de codigo y respuestas de codigo, y la card mide el rendimiento en 600 prompts repo-level; encaja en entornos de desarrollo donde no se quieren enviar fuentes a la nube.
- Agentes con tool calling: el soporte BFCL y la evaluacion sobre transcripciones de agentes lo hacen apto para flujos multi-paso con llamadas a funciones, por ejemplo automatizacion de tareas internas.
- Generacion de codigo integrada en pipelines de CI/CD: el modelo se puede servir con llama.cpp u Ollama y llamar desde scripts de revision o generacion de tests gracias a su ventana amplia si se confirma en el modelo base (dato no disponible en esta ficha).
- Revision y resumen de documentos largos: la card menciona 700 prompts de documentos largos en la evaluacion de estabilidad de los primeros 32 tokens; los ficheros mantienen mas coherencia con el original que las alternativas de Unsloth.
- Razonamiento con thinking mode en entornos con pocos recursos: activar las etiquetas think mejora la tasa de coincidencia exacta con el original (30,6% frente a 17,7% en Q3), por lo que puede usarse para tareas de razonamiento matematico o de analisis donde no hay GPU de datacenter.
- Despliegue en portatil o GPU de 4-8 GB: el Q4 de 2,991 GB cabe en GPUs de consumo; el Q3 de 2,529 GB libera 0,46 GB adicionales para contexto si se necesita.
- Pipelines de codigo en repositorios grandes: los 600 prompts repo-level de 17 repositorios indican que el modelo se ha evaluado especificamente en contexto de codigo realista, no solo de ejercicios aislados.

## Benchmarks y rendimiento

Resultados publicados en la model card (thinking off, mismos ajustes para todos los ficheros, precision en %):

| Fichero | MMLU-Pro | Flips MMLU-Pro | GSM8K | IFEval | Tool calls (BFCL) |
|---|---|---|---|---|---|
| Original (BF16) | 50,0 | – | 89,8 | 82,3 | 87,7 |
| Nuestro Q4 | 50,0 | 4,3 | 89,7 | 80,4 | 87,3 |
| Herramienta llama.cpp, Q4 | 48,9 | no disponible | no disponible | no disponible | 87,2 (calibrado con la mezcla del autor) |
| Herramienta llama.cpp, Q3 | no disponible | no disponible | no disponible | no disponible | 84,8 (calibrado con la mezcla del autor) |

Resultados de la evaluacion de los primeros 32 tokens en greedy sobre 700 prompts de codigo y documentos largos (solo Q3):

| Modo | Propio | Unsloth, mayo | Diferencia (puntos) |
|---|---|---|---|
| Thinking off | 17,7% | 4,0% | +13,7 (+10,8 a +16,6) |
| Thinking on | 30,6% | 10,4% | +20,1 (+16,2 a +24,1) |

Divergencia KL absoluta sobre texto web (nats por token):

| Nivel | Propio | Herramienta llama.cpp | Unsloth, mayo |
|---|---|---|---|
| Q4 | 0,0086 | 0,0137 | 0,0199 |
| Q3 | 0,0208 | 0,0320 | 0,0628 |

## Requisitos de hardware

- VRAM para inferencia: aproximadamente 3 GB para el Q4 (2,991 GB de pesos) y 2,5-2,6 GB para el Q3 (2,529 GB), a lo que se suma la memoria del contexto y del KV cache. El repo total pesa 5,5 GB porque incluye ambos ficheros.
- GPUs recomendadas: la informacion no lista GPUs concretas. Por tamano, encaja en cualquier GPU de consumo con >=4 GB (GTX 1650 4 GB, RTX 3050 6 GB, RTX 4060, RTX 4070, RTX 4090) y tambien en A100/H100 si se despliega junto a otros modelos, aunque no se aprovecha su VRAM.
- Cabe en GPU de consumo: si, en cualquier tarjeta con >=4 GB para Q4 y >=3 GB para Q3.
- Opciones de despliegue: llama.cpp (objetivo principal: los ficheros se hicieron "for stock llama.cpp"), Ollama y derivados compatibles con GGUF; el autor indica que el repo es compatible con endpoints (etiqueta `endpoints_compatible`).
- Latencia y throughput: no disponibles.
- Eleccion sugerida por el autor: "Choose the Q4 if it fits. The Q3 saves 0.46 GB."

## Comparativa con modelos similares

| Aspecto | Este repo (Qwen3.5-4B-GGUF, sliedes) | llama.cpp tool Q4/Q3 | Unsloth UD-Q4_K_XL (mayo) | Unsloth UD-Q4_K_XL (marzo) |
|---|---|---|---|---|
| Parametros | 4,33B (igual) | 4,33B | 4,33B | 4,33B |
| Contexto | no disponible | no disponible | no disponible | no disponible |
| Tamano Q4 | 2,991 GB (5,53 bpw) | 2,991 GB (5,34 bpw) | 2,991 GB (5,34 bpw) | 2,912 GB (5,33 bpw) |
| Tamano Q3 | 2,529 GB (4,52 bpw) | 2,529 GB (4,52 bpw) | 2,529 GB (4,33 bpw) | 2,436 GB (4,27 bpw) |
| KL Q4 (texto web) | 0,0086 | 0,0137 | 0,0199 (mayo) | no disponible |
| KL Q3 (texto web) | 0,0208 | 0,0320 | 0,0628 (mayo) | no disponible |
| MMLU-Pro Q4 | 50,0 | 48,9 | no disponible | no disponible |
| Licencia | Apache 2.0 | no disponible | no disponible (depende del base Qwen) | no disponible |
| Disponibilidad | Hugging Face | herramienta integrada en llama.cpp | Hugging Face (unsloth) | Hugging Face (unsloth) |

Fuente de los datos de Unsloth: `unsloth/Qwen3.5-4B-MTP-GGUF` en la revisión `86835bf9` (mayo) y `unsloth/Qwen3.5-4B-GGUF` en `e87f1764` (marzo). El autor advierte que parte de su ventaja sobre Unsloth se debe a que estos usan Dynamic 2.0, una version anterior a la 3.1 que emplean en modelos mayores.

## Limitaciones y advertencias

- La ventaja frente a Unsloth procede en parte de compararse con su metodo Dynamic 2.0, no con su version actual 3.1.
- Los "flips" de MMLU-Pro (4,3 en el Q4) solo detectan cambios entre respuesta correcta e incorrecta; no ven el paso de una respuesta incorrecta a otra.
- No se han medido todas las combinaciones: la comparativa con la herramienta de llama.cpp en respuestas de codigo solo esta para Q4, y la comparativa con Unsloth en codigo solo para Q4 (Q3 parcialmente con guion).
- La evaluacion de los primeros 32 tokens solo se realizo para Q3; no hay datos equivalentes para Q4.
- Los benchmarks de chat se miden sobre 44 conversaciones; otro conjunto de 112 conversaciones de otra fuente muestra ratios menores pero en la misma direccion.
- La licencia es Apache 2.0 para este repo, pero no confirma la licencia del modelo base Qwen/Qwen3.5-4B (no disponible en la informacion proporcionada).
- No hay datos publicados sobre sesgos, riesgo de alucinacion, idiomas soportados en detalle ni limitaciones de contexto; deben evaluarse sobre el modelo base.
- El informe tecnico y la implementacion limpia del metodo estan "en preparacion": el proceso no es completamente reproducible con los datos actuales, solo a traves de METHOD.md.
- El repo tiene un numero bajo de descargas (417) y 0 likes, lo que indica una adopcion limitada y poca validacion independiente.

## Enlaces

- Repositorio: https://huggingface.co/sliedes/Qwen3.5-4B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Unsloth, mayo (MTP): https://huggingface.co/unsloth/Qwen3.5-4B-MTP-GGUF
- Unsloth, marzo: https://huggingface.co/unsloth/Qwen3.5-4B-GGUF
- Metodo: METHOD.md (referenciado en la model card del repo)
- Informe tecnico e implementacion: en preparacion, no disponible todavia
