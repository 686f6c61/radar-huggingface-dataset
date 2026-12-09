# PrasanthKK/GLM-5.3-Pruned-GGUF

## Resumen

GLM-5.3 Pruned GGUF es un proyecto experimental de compresión de modelos publicado por el usuario PrasanthKK sobre los pesos de GLM-5.3 de Z.AI, en su variante UD-IQ1_S distribuida por Unsloth. No se trata de un modelo entrenado desde cero, sino de un ejercicio de poda estructural de expertos sobre un modelo Mixture-of-Experts ya cuantizado, con el objetivo de reducir el espacio en disco y hacer viable la inferencia local en hardware de gama alta de consumo. El autor documenta el proceso como un proyecto educativo realizado con un asistente de IA autónomo sobre un Mac Studio M3 Ultra con 256 GB de memoria unificada.

Se publican dos artefactos en formato GGUF de un solo archivo: GLM-5.3-REAP-E208, que elimina 48 expertos enrutados por bloque MoE (de 256 a 208) y ocupa 178,915 GB, y GLM-5.3-RCS-LOO-E168, que elimina 40 expertos adicionales por bloque (hasta 168) y ocupa 147,414 GB. Ambos conservan ocho expertos activos por token, el tokenizador, los embeddings, los bloques densos, la atención, los tensores de indexación, los expertos compartidos y el bloque de predicción multi-token. La relevancia del proyecto es metodológica: documenta con detalle qué técnicas de selección de expertos funcionan y cuáles no en la práctica, algo poco habitual en releases de este tipo.

La licencia es la glm-5.3-license del modelo original, con la etiqueta "other", y no se declaran idiomas soportados de forma explícita. El proyecto no añade entrenamiento ni fine-tuning, y tampoco recuantiza: copia directamente las rebanadas cuantizadas de los expertos retenidos y actualiza las filas del router, los sesgos de corrección, las formas y los metadatos de recuento de expertos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (GLM-5.3), formato GGUF con arquitectura `glm-dsa` |
| Parametros totales | no disponible (no se declara el recuento total de parametros) |
| Parametros activos | 8 expertos enrutados por token en ambos artefactos |
| Longitud de contexto | no disponible (las pruebas locales usaron 512 tokens de contexto) |
| Tipos de cuantizacion | Mezcla de tensores: 106 tensores `IQ1_S` por salida, junto con `IQ2_XXS`, `IQ3_XXS`, `IQ4_XS`, otros tensores cuantizados y tensores F32 |
| Idiomas soportados | no disponible |
| Licencia | glm-5.3-license (etiqueta "other") |
| Formato de pesos | GGUF de un solo archivo, little-endian |
| Expertos enrutados por bloque MoE | 256 en origen, 208 en E208, 168 en E168 |
| Tamano en disco | 216,715 GB (origen, seis shards); 178,915 GB (E208); 147,414 GB (E168) |
| Ahorro frente al origen | 37,801 GB (E208); 69,301 GB (E168) |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer Mixture-of-Experts de GLM-5.3 con arquitectura `glm-dsa`, en el que cada bloque MoE regular enruta cada token hacia un subconjunto de expertos. El modelo de partida es la variante UD-IQ1_S de Unsloth, una cuantizacion de muy bajo bit que mezcla varios esquemas de cuantizacion por tensor. Este proyecto no entrena ni hace fine-tuning: aplica poda estructural de expertos directamente sobre los pesos ya cuantizados y preserva intactos el tokenizador, los embeddings, los bloques densos, la atención, los tensores del indexador, los expertos compartidos y el bloque de predicción multi-token.

El proceso de poda se apoyó en un callback nativo de llama.cpp que recogió los identificadores de enrutamiento top-8 y las normas de salida ponderadas por el router sobre 32 prompts y 711 tokens para construir E208. Para E168 se recalibró sobre 52 prompts y 1.143 tokens, con una máscara de selección en memoria que permitió evaluar 20 combinaciones sin escribir un GGUF por cada una. Se probaron varias metodologías: AIMER, con aproximación sobre bloques muestreados de pesos cuantizados; HOPE, con una implementación voraz del objetivo de interacción por pares; y RCS-LOO, el criterio de soporte fijo del paper RAZOR, que resultó el método seleccionado. La fusión de expertos por promedio de pesos se descartó tras medir un error relativo de salida del 84-87 %. Un intento inicial basado solo en pesos que retenía 102 expertos por bloque generó respuestas incoherentes y fue descartado. El bloque de predicción multi-token quedó sin uso en las pruebas ordinarias de CPU.

## Capacidades

- Generación de texto autoregresiva en formato GGUF, orientada a inferencia local.
- Razonamiento y resolución de problemas de programación: las pruebas locales incluyeron funciones Python con comprobaciones funcionales y escritura de tests unitarios.
- Aritmética y probabilidad: los prompts de evaluación cubrieron cálculo aritmético y problemas de probabilidad.
- Seguimiento de instrucciones de formato exacto.
- Capacidad multilingüe: no disponible, no se declara en la información.
- Soporte de tool calling y function calling: no disponible, no se declara.
- Capacidades de agente y razonamiento multi-paso: no disponible, no se declara.
- Capacidades especiales (modo thinking, visión, audio): no disponible; se indica explícitamente que los archivos de encoder o proyector de visión quedan fuera de esta release.

## Casos de uso

- Investigación sobre poda de expertos en MoE: el proyecto sirve como referencia reproducible de un pipeline de poda estructural sobre pesos cuantizados, con documentación de qué métodos (AIMER, HOPE, RCS-LOO) se probaron y con qué resultado. Adecuado para grupos que estudien compresión de modelos.
- Experimentación educativa con llama.cpp: los artefactos cargan en el loader GLM-DSA probado y permiten a estudiantes observar el efecto de reducir expertos por bloque sobre la calidad de generación en un modelo real de gran tamaño.
- Inferencia local en estaciones de trabajo con memoria unificada grande: E168, con 147,414 GB, está pensado para ejecutarse en equipos como el Mac Studio M3 Ultra de 256 GB empleado por el autor, donde un modelo de este tamaño no cabría en configuraciones convencionales.
- Evaluación comparativa de checkpoints podados: los dos artefactos permiten comparar E208 frente a E168 con el mismo tokenizador y la misma arquitectura, aislando el efecto del número de expertos retenidos.
- Pruebas de regresión de toolchains de cuantización: útil para validar que un loader concreto (llama.cpp build 11669) maneja correctamente los metadatos de recuento de expertos y las filas de router actualizadas.
- Generación de código en entornos con restricciones de memoria: las pruebas locales cubrieron funciones Python y tests unitarios, por lo que puede emplearse en tareas acotadas de asistencia a la programación siempre que se asuma la pérdida de calidad documentada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K) en la información disponible. El autor solo reporta pruebas locales de humo con llama.cpp 0.7.0 (build 11669, commit `620d2225c`), en CPU del M3 Ultra con 12 hilos, muestreo voraz y contexto de 512 tokens, con una única ejecución por caso:

| Medición | E208 | E168 físico |
|---|---:|---:|
| Casos superados con los límites iniciales de tokens | 7/8 | 6/8 |
| Casos superados incluyendo la repetición larga del caso no terminado | 7/8 | 7/8 |
| Procesamiento de prompt sobre los ocho prompts originales | 7,22 tok/s | 7,10 tok/s |

Los prompts cubrieron funciones Python con comprobaciones funcionales, probabilidad, aritmética, instrucciones de formato exacto y escritura de tests unitarios. El autor advierte que es una suite local pequeña, sin validación independiente, diseñada para detectar regresiones básicas.

## Requisitos de hardware

- VRAM o memoria unificada: E208 requiere al menos 178,915 GB de espacio para los pesos; E168 requiere 147,414 GB. Con overhead de contexto y runtime hay que añadir margen adicional.
- GPU recomendadas: no disponible en la información; el autor solo documenta ejecución en CPU de un Mac Studio M3 Ultra con 256 GB de memoria unificada.
- GPU de consumo: no cabe en ninguna GPU de consumo actual, dado que el artefacto más pequeño supera los 147 GB.
- Opciones de despliegue: llama.cpp (versión 0.7.0, build 11669, commit `620d2225c`), con el loader GLM-DSA probado. Otros runtimes (vLLM, Ollama, TGI) no se mencionan ni se validan.
- Latencia y throughput: 7,22 tok/s de procesamiento de prompt para E208 y 7,10 tok/s para E168 en CPU del M3 Ultra con 12 hilos. No se reporta velocidad de generación.

## Comparativa con modelos similares

| Modelo | Expertos por bloque | Tamano | Formato | Licencia | Estado |
|---|---|---:|---|---|---|
| GLM-5.3 UD-IQ1_S (Unsloth, origen) | 256 | 216,715 GB (6 shards) | GGUF | glm-5.3-license | Publicado |
| GLM-5.3-REAP-E208 (este proyecto) | 208 | 178,915 GB | GGUF | glm-5.3-license | Publicado |
| GLM-5.3-RCS-LOO-E168 (este proyecto) | 168 | 147,414 GB | GGUF | glm-5.3-license | Publicado |

No se dispone de datos de benchmarks comparativos frente a otros modelos de la misma categoría en la información proporcionada. La comparación relevante es interna, frente al checkpoint de origen del que derivan ambos artefactos.

## Limitaciones y advertencias

- Proyecto experimental y educativo: el propio autor lo etiqueta como "experimental" y "education", sin validación independiente.
- Calidad degradada de forma documentada: E192 generó Python inválido en una prueba y el usuario reportó una caída sustancial de calidad con E200; E168 solo pasa 6/8 casos con los límites iniciales de tokens.
- Evaluación muy limitada: ocho prompts, una sola ejecución, contexto de 512 tokens y muestreo voraz; no hay benchmarks estandarizados ni evaluación multilingüe.
- Riesgo de repetición: el candidato de 107 expertos mostraba repetición en uso interactivo, lo que sugiere que la poda agresiva puede inducir bucles degenerativos.
- Bloque de predicción multi-token sin uso en pruebas de CPU: su comportamiento en otros runtimes no está validado.
- Sin archivos de encoder ni proyector de visión: no hay capacidades multimodales en esta release.
- Licencia glm-5.3-license: es necesario revisar los términos del modelo original de Z.AI antes de cualquier uso comercial; la etiqueta "other" no aclara por sí sola las restricciones.
- Idiomas soportados no declarados: no hay garantía de comportamiento en castellano u otras lenguas.
- Compatibilidad de runtime restringida: el GGUF se validó con un loader GLM-DSA concreto; otros runtimes pueden no interpretar correctamente los metadatos de expertos podados.
- Métodos aproximados: AIMER se aplicó sobre bloques muestreados y no sobre los pesos completos; la fusión de expertos se descartó por un error de salida del 84-87 %.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PrasanthKK/GLM-5.3-Pruned-GGUF
- Modelo base en Hugging Face (Unsloth): https://huggingface.co/unsloth/GLM-5.3-GGUF
- Pesos originales de Z.AI: https://huggingface.co/zai-org/GLM-5.3
- Paper AIMER: https://arxiv.org/abs/2603.18492
- Paper HOPE: https://arxiv.org/abs/2609.18916
- Paper RAZOR: https://arxiv.org/abs/2609.30465
- Paper REAP: https://arxiv.org/abs/2510.13999
