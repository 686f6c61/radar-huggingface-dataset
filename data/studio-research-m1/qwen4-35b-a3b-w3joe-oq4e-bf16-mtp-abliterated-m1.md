# Studio-Research-M1/Qwen4-35B-A3B-w3joe-oQ4e-BF16-MTP-Abliterated-M1

## Resumen

Qwen4-35B-A3B-w3joe-oQ4e-BF16-MTP-Abliterated-M1 es una cuantización MLX en precisión mixta de 4 bits del checkpoint abliterado de w3joe, que a su vez deriva del modelo multimodal Qwen4-35B-A3B de Qwen. El trabajo de cuantización y las pruebas preliminares los ha realizado Studio-Research-M1, orientando el artefacto específicamente a Apple Silicon (M1 y M2) con memoria unificada suficiente. El resultado son siete shards SafeTensors que suman 35,22 GB (32,80 GiB) y que conservan los pesos de visión y la cabeza de predicción multi-token (MTP).

El modelo subyacente es un MoE multimodal de 40 capas con 256 expertos enrutados y 8 seleccionados por token. El backbone lingüístico ronda los 35B de parámetros con unos 3B activos por token, y el checkpoint completo añade una tabla de embeddings n-gram de aproximadamente 20,5B de parámetros, un codificador de visión y la mencionada cabeza MTP. La arquitectura combina Gated DeltaNet con Qwen Sparse Attention (QSA).

La relevancia de esta ficha es doble: por un lado documenta una vía práctica para ejecutar un MoE multimodal de gran tamaño en un Mac con 64 GB de memoria unificada mediante cuantización oQ4e y offload de la tabla n-gram a SSD; por otro, emplea pesos abliterados, lo que cambia el perfil de comportamiento respecto al modelo original y exige cautela en producción. El pipeline declarado es image-text-to-text, aunque la inferencia de visión aún no se ha validado según el autor.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE multimodal (Qwen4) con Gated DeltaNet + Qwen Sparse Attention (QSA), 40 capas, 256 expertos enrutados y 8 activos por token; incluye codificador de visión y cabeza MTP |
| Parámetros totales | 56.823.261.843 (según safetensors del repo) |
| Parámetros activos | ~3B por token en el backbone lingüístico (el backbone ronda los 35B) |
| Longitud de contexto | 32.768 tokens en la configuración de benchmark (techo usado en las pruebas); contexto máximo nativo no disponible |
| Tipos de cuantización | oQ4e (precisión mixta 4 bits con BF16 para escalas, sesgos y pesos no cuantizados); se planean oQ6 y oQ8 |
| Idiomas soportados | no disponible (calibración realizada sobre datos de código multilingüe) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX SafeTensors (7 shards, 35,22 GB / 32,80 GiB) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer disperso de tipo mixture of experts con 40 capas, 256 expertos enrutados y 8 seleccionados por token, lo que da unos 3B de parámetros activos sobre un backbone de aproximadamente 35B. La combinación de Gated DeltaNet con Qwen Sparse Attention (QSA) es la innovación arquitectónica destacable: mezcla mecanismos de estado recurrente con atención dispersa para reducir coste de cómputo en contextos largos. El checkpoint completo incorpora además un codificador de visión (de ahí el pipeline image-text-to-text), una cabeza de predicción multi-token (MTP) que permite decodificación especulativa, y una tabla de embeddings n-gram de unos 20,5B de parámetros que actúa como memoria léxica externa.

Sobre el entrenamiento del modelo original no se aportan datos en la información disponible (número de tokens, composición del dataset, uso de RLHF o DPO). Lo que sí está documentado es el proceso de esta variante: la cuantización oQ4e se calibró haciendo streaming de capas desde el checkpoint BF16 de 113,65 GB, recogiendo una matriz de importancia sobre datos de código multilingüe, con una ejecución adaptativa de 1.024 muestras y un refinamiento final de redondeo que actualizó 722 tensores. El export tardó unos 70 minutos. El checkpoint de partida es la versión abliterada de w3joe, que modifica los pesos para eliminar direcciones de rechazo; esa modificación no la ha realizado Studio-Research-M1.

## Capacidades

- Generación de texto conversacional multi-turno con ventana de contexto de al menos 32.768 tokens en la configuración probada.
- Razonamiento y resolución de tareas de código: en las pruebas generó y corrigió una función de fusión de intervalos en Python y diagnosticó un error de dependencias proponiendo un comando válido.
- Tool calling / function calling: completó con éxito una llamada a herramienta con resultado simulado en 3,12 s.
- Recuperación de información en prompts largos: respondió correctamente a una consulta sobre un prompt de 18.047 tokens.
- Generación multilingüe: produjo prosa en francés dentro de un rango de longitud solicitado (151 palabras frente al objetivo de 100-120).
- Decodificación especulativa mediante cabeza MTP (Lightning MTP en oMLX), que acelera la generación.
- Capacidad multimodal declarada (image-text-to-text) por herencia del modelo base, aunque la inferencia de visión aún no se ha probado según el autor.
- Perfil abliterado: los pesos han sido modificados para reducir rechazos, lo que altera el comportamiento por defecto en dominios sensibles.

## Casos de uso

- Asistencia de código en local sobre Mac: el modelo resolvió una tarea de fusión de intervalos en Python a 50,1 tok/s en decodificación con MTP, lo que lo hace viable para autocompletado y refactorización interactiva en un M1 Max sin GPU dedicada.
- Diagnóstico de errores de dependencias: ante un fallo de entorno, propuso un comando válido en 0,85 s, adecuado para asistentes de terminal que sugieren correcciones rápidas.
- Recuperación sobre documentación larga: respondió correctamente a una consulta sobre un prompt de 18.047 tokens en 37,45 s, útil para resumen y QA sobre repositorios o manuales extensos dentro de la ventana de 32K.
- Agentes con tool calling: completó un ciclo de llamada a herramienta y resultado simulado en 3,12 s, lo que permite construir flujos de agente de un solo paso con latencia aceptable en hardware de consumo Apple.
- Generación de contenido multilingüe: produjo prosa en francés ajustada a una restricción de longitud, aplicable a redacción asistida en varios idiomas (la cobertura completa de idiomas no está documentada).
- Prototipado de pipelines multimodales: al conservar los pesos de visión y el pipeline image-text-to-text, sirve para experimentar con entrada de imagen y texto, aunque la inferencia visual está pendiente de validación.
- Despliegue en estaciones de trabajo Apple Silicon: con 21,01 GiB de memoria activa en modo SSD offload, encaja en Macs de 64 GB para tareas de desarrollo sin infraestructura cloud.

## Benchmarks y rendimiento

Los datos disponibles son mediciones preliminares del autor en un M1 Max de 64 GB con oMLX 0.8.5, contexto de 32.768 tokens, temperatura 0, reasoning effort desactivado, prefix caching deshabilitado y una sola ejecución por tarea. La referencia es mlx-community/Qwen4-35B-A3B-oQ4e-mtp, cuantizado desde el checkpoint original de Qwen.

| Prueba | mlx-community oQ4e + MTP | w3joe oQ4e + MTP |
|---|---:|---:|
| Fusión de intervalos en Python, extremo a extremo / decodificación | 7,59 s / 25,7 tok/s | 4,60 s / 50,1 tok/s |
| Error de dependencias, comando propuesto | 0,84 s · válido | 0,85 s · válido |
| Recuperación desde prompt de 18.047 tokens | 39,38 s · correcto | 37,45 s · correcto |
| Llamada a herramienta con resultado simulado | 3,01 s · superado | 3,12 s · superado |
| Prosa en francés, objetivo 100-120 palabras | 129 palabras / 4,93 s | 151 palabras / 6,01 s |

Comparación SSD-backed frente a residente (flechas de SSD a residente):

| Métrica | mlx-community | w3joe |
|---|---:|---:|
| Memoria del modelo al cargar (GiB) | 21,14 → 33,05 | 21,01 → 32,90 |
| Primera petición, incluida carga | 28,41 → 46,63 s | 27,77 → 43,12 s |
| Fusión de intervalos en Python | 7,59 → 3,78 s | 4,60 → 3,59 s |
| Error de dependencias | 0,84 → 0,61 s | 0,85 → 0,61 s |
| Prosa en francés | 4,93 → 3,31 s | 6,01 → 3,88 s |
| Recuperación de 18.047 tokens | 39,38 → 40,26 s | 37,45 → 40,11 s |
| Ciclo de herramienta | 3,01 → 2,28 s | 3,12 → 2,38 s |

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K) en la información disponible. El autor advierte que la diferencia de velocidad en el prompt de Python es una observación única, que la comparación varía simultáneamente los pesos de origen y la cuantización (por lo que no aísla ninguno de los dos efectos) y que los resultados pass/fail fueron idénticos en ambos modos.

## Requisitos de hardware

- Memoria unificada: 21,01 GiB de memoria activa al cargar con offload de la tabla n-gram a SSD; 32,90 GiB en modo residente (tabla n-gram en memoria unificada).
- Hardware probado: Apple M1 Max con 64 GB de memoria unificada. El autor indica que el build apunta a Macs M1 y M2 con memoria suficiente; el rendimiento en M2 no se ha medido.
- No cabe en GPUs de consumo tipo RTX 4090 (24 GB) en su formato completo; está diseñado para memoria unificada de Apple Silicon.
- Almacenamiento: 35,22 GB de pesos más espacio para la caché; el modo SSD offload requiere un SSD externo o interno rápido (las pruebas iniciales usaron un SSD externo).
- Despliegue: exclusivamente mediante MLX y oMLX (versión 0.8.5 en las pruebas). No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Configuración de referencia: MTP activado y SSD N-gram Offload en modo mmap.
- Latencia y throughput observados: 50,1 tok/s en decodificación de código con MTP y offload; 3,12 s por ciclo de herramienta; 37,45 s para recuperación sobre 18.047 tokens. El modo residente mejora la latencia en tareas cortas (de 4,60 a 3,59 s en la fusión de intervalos) a costa de unos 12 GiB adicionales de memoria.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (w3joe oQ4e + MTP) | 56,8B totales, ~3B activos | 32.768 en pruebas | oQ4e MLX | Apache 2.0 | Hugging Face, solo MLX/oMLX |
| mlx-community/Qwen4-35B-A3B-oQ4e-mtp | ~35B backbone + componentes | 32.768 en pruebas | oQ4e MLX | Apache 2.0 | Hugging Face, solo MLX/oMLX |
| Qwen/Qwen4-35B-A3B (original) | ~35B backbone, ~3B activos | no disponible | BF16 y otras | Apache 2.0 | Hugging Face |
| w3joe/Qwen4-35B-A3B-abliterated | ~35B backbone, ~3B activos | no disponible | BF16 | Apache 2.0 | Hugging Face |

La comparación directa con la referencia mlx-community muestra ventaja en velocidad de decodificación en la tarea de Python (50,1 frente a 25,7 tok/s) y tiempos similares en el resto, aunque el autor subraya que la medición es única y no aísla la contribución de los pesos abliterados frente a la de la cuantización. Frente al checkpoint original de Qwen, la diferencia principal es el perfil abliterado y el empaquetado MLX optimizado para Apple Silicon.

## Limitaciones y advertencias

- Pesos abliterados: la modificación de w3joe elimina direcciones de rechazo, por lo que el modelo puede generar contenido que el original rechazaría. Requiere filtros y políticas de uso adicionales en producción.
- Inferencia de visión sin validar: aunque el pipeline es image-text-to-text y se conservan los pesos visuales, el autor indica que las pruebas de visión están pendientes.
- Medición preliminar: una sola ejecución por tarea y modo, sin repeticiones; el propio autor califica la comparación de preliminar y no concluyente.
- Rendimiento en M2 no medido; los datos solo cubren un M1 Max de 64 GB.
- Contexto limitado a 32.768 tokens en la configuración probada; el máximo nativo no está documentado.
- Idiomas soportados no disponibles; la calibración usó código multilingüe, pero no hay evaluación por idioma.
- Dependencia exclusiva del ecosistema MLX/oMLX: no hay pesos GGUF ni soporte para vLLM, llama.cpp u Ollama, lo que limita el despliegue fuera de Apple Silicon.
- Riesgo de alucinación no cuantificado: no se han publicado evaluaciones de fidelidad ni de tasas de error en benchmarks estándar.
- En las pruebas, ambos modelos fallaron inicialmente en el formato de salida solicitado (solo salida) en la tarea de fusión de intervalos y eligieron el ejecutable pip del entorno virtual en la tarea de dependencias, lo que sugiere fragilidad en el seguimiento estricto de instrucciones.
- El modo residente consume unos 33 GiB de memoria unificada, lo que reduce el margen disponible para otras aplicaciones en un Mac de 64 GB.
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad sobre el comportamiento derivado de la abliteración recae en el desplegador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Studio-Research-M1/Qwen4-35B-A3B-w3joe-oQ4e-BF16-MTP-Abliterated-M1
- Checkpoint base abliterado: https://huggingface.co/w3joe/Qwen4-35B-A3B-abliterated
- Revisión concreta del checkpoint base: https://huggingface.co/w3joe/Qwen4-35B-A3B-abliterated/tree/273158c03e3027c2619d526842d8bbe527875bd9
- Modelo original de Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Referencia mlx-community con desglose de arquitectura: https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ4e-mtp
