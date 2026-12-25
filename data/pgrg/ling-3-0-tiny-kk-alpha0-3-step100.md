# PGRG/Ling-3.0-tiny-KK-Alpha0.3-step100

## Resumen

Ling-3.0-tiny-KK-Alpha0.3-step100 es un ajuste fino (fine-tuning) derivado del modelo base inclusionAI/Ling-3.0-tiny, publicado por el usuario PGRG en Hugging Face. Se trata de un modelo de generación de texto y conversación orientado a la tarea lógica de "caballeros y escuderos" (Knights and Knaves), un tipo de problema de razonamiento deductivo en el que unos personajes siempre dicen la verdad y otros siempre mienten, y el modelo debe determinar quién es quién. El entrenamiento consistió en 100 pasos con una tasa de aprendizaje de 1e-6, semilla 42 y una mezcla de direcciones de Adam para prompt y respuesta con peso de prompt 0.3 (de ahí el sufijo "Alpha0.3").

El modelo cuenta con aproximadamente 7.893 millones de parámetros en pesos completos y utiliza la arquitectura bailing_hybrid, una arquitectura híbrida con componentes de atención e implementación personalizada (custom_code) heredada del modelo base. El repositorio ocupa 15,8 GB en formato safetensors, manteniendo los nombres, formas y tipos originales de los tensores, y se distribuye bajo licencia MIT. La precisión de inferencia es BF16 con 59 tensores preservados en FP32.

Su relevancia es acotada: es un modelo experimental de ajuste fino para una tarea específica de razonamiento lógico, con una precisión en dominio reportada del 87,43 % en tres semillas de evaluación. No presenta datos de benchmarks generales ni idiomas declarados, y su uso principal es la evaluación de la tarea concreta de Knights and Knaves.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | bailing_hybrid (híbrida, con código personalizado en el modelo base) |
| Parametros totales | 7.893.392.800 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en BF16, 59 tensores FP32 preservados) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (sharded, 4 shards en la raíz y archivos rank_shards/*.safetensors) |

## Arquitectura y entrenamiento

El modelo se construye sobre inclusionAI/Ling-3.0-tiny y conserva su arquitectura bailing_hybrid, que combina mecanismos de atención con otros componentes híbridos; la implementación oficial reside en el repositorio base fijado a la revisión 9a98e35fe1c9ee255f78dd64771c7ae15a799481. El ajuste fino no modifica los nombres, formas ni tipos de los tensores, y el repositorio raíz reasigna los tensores a cuatro shards estándar de safetensors, conservando además los archivos originales por rango en rank_shards/.

El entrenamiento consistió en 100 pasos con tasa de aprendizaje 1e-6, semilla 42, y una mezcla de direcciones de Adam para prompt y respuesta con un peso de prompt de 0.3. Los datos de entrenamiento son de la tarea Knights and Knaves, un problema de razonamiento lógico deductivo. La precisión en dominio reportada es del 87,43 % en tres semillas de evaluación. No se documentan datos sobre número de tokens totales, composición del dataset, ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Generación de texto y conversación multi-turno (pipeline text-generation, tag conversational).
- Razonamiento lógico y deductivo, orientado a la resolución de problemas tipo Knights and Knaves (personajes que siempre dicen la verdad o siempre mienten).
- Razonamiento de múltiples pasos inherente a la tarea de asignar roles por deducción a partir de afirmaciones.
- Capacidad de ajuste fino sobre el modelo base Ling-3.0-tiny, heredando sus capacidades de generación, aunque no documentadas en esta ficha.
- Soporte de tool calling / function calling: no disponible.
- Capacidades multilingües: no disponible (no se declaran idiomas).
- Capacidades de visión, audio o modo de pensamiento explícito: no disponible.

## Casos de uso

- Evaluación de razonamiento deductivo en investigación: usar el modelo como banco de pruebas para medir la precisión en problemas de Knights and Knaves, comparando los 87,43 % reportados con modelos de razonamiento de mayor tamaño.
- Generación de solución de puzles lógicos: el modelo puede recibir un enunciado con afirmaciones de personajes y producir la asignación de roles por deducción paso a paso.
- Estudio de ajuste fino eficiente: el repositorio sirve como referencia metodológica de un ajuste de 100 pasos con mezcla de direcciones de Adam, útil para reproducir experimentos a pequeña escala.
- Docencia y divulgación sobre fine-tuning de modelos híbridos: ilustra el proceso de preservación de tensores BF16/FP32 y la carga de pesos shardeados en safetensors.
- Benchmarking de modelos base de ~8.000 millones de parámetros en tareas de razonamiento simbólico, comparando modelos derivados del mismo base.
- Integración en demos de generación de texto con la arquitectura bailing_hybrid, como ejemplo de carga con transformadores y código personalizado fijado a una revisión concreta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El único dato de rendimiento reportado es la precisión en dominio en la tarea Knights and Knaves:

| Metrica | Valor |
|---|---|
| Precisión en dominio (Knights and Knaves, media de 3 semillas) | 87,43 % |
| Pasos de entrenamiento | 100 |
| Tasa de aprendizaje | 1e-6 |

No se dispone de comparativas con modelos similares en esta información.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 15,8 GB solo para pesos, más memoria para activaciones y KV cache, lo que situaría el requisito real por encima de 16-18 GB según secuencia y batch.
- GPU recomendadas: A100 40/80 GB, H100, L40S; en consumer, una RTX 4090 (24 GB) podría alojar los pesos en BF16 con poco margen, o una GPU con 24 GB o más en cuantización de 8 bits no documentada.
- Cabida en consumer GPU: sí, en GPUs de 24 GB o superiores si se gestiona activación y caché con cuidado; en GPUs de 16 GB requeriría cuantización adicional que el repositorio no incluye de serie.
- Opciones de despliegue: carga en transformadores con AutoModelForCausalLM y código personalizado fijado a la revisión del base (trust_remote_code) cargando manualmente los rank_shards; no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI en el repositorio, y el código personalizado puede limitar su soporte directo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ling-3.0-tiny-KK-Alpha0.3-step100 | 7,89B | no disponible | 87,43 % en Knights and Knaves (in-domain) | MIT | Hugging Face (7 descargas) |
| inclusionAI/Ling-3.0-tiny (base) | no disponible | no disponible | no disponible | no disponible en esta ficha | Hugging Face |
| Alternativas de ~8B generalistas (p. ej. Llama 3.1 8B) | 8,03B | 128K (referencia orientativa) | no comparado en esta ficha | licencia propia del modelo | Hugging Face |

La comparación con otros modelos está limitada porque no se dispone de datos de benchmarks del modelo base ni de alternativas en la información proporcionada. La única métrica comparable es la precisión específica de la tarea Knights and Knaves.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; es un ajuste fino sobre una tarea lógica concreta, sin documentación de evaluación de sesgos.
- Riesgo de alucinación: presente en la generación de texto de modelos base de ~8B; no se documentan mecanismos de mitigación en este ajuste.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no se declaran; la mayor parte de la evaluación se centra en una tarea en inglés probablemente.
- Restricciones de licencia: MIT permite uso comercial, pero se requiere revisar la licencia del modelo base inclusionAI/Ling-3.0-tiny y de su implementación con código personalizado.
- Complejidad de carga: el uso requiere instalar/ejectuar código personalizado del modelo base fijado a una revisión concreta y cargar manualmente los shards; se recomienda revisar la implementación oficial antes de habilitar código remoto.
- El repositorio no contiene Python personalizado propio, pero depende de trust_remote_code del base, lo que supone un vector de seguridad a auditar en producción.
- Es un modelo especializado en una tarea (Knights and Knaves) con baja difusión (7 descargas, 0 likes); no está pensado como modelo generalista de propósito amplio.
- Los pesos son para inferencia, no para re-entrenar; SHA256 en checksums.json permite verificar integridad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PGRG/Ling-3.0-tiny-KK-Alpha0.3-step100
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.0-tiny
- Revisión del base usada: 9a98e35fe1c9ee255f78dd64771c7ae15a799481
- Checksums: incluido en el repositorio como checksums.json (sin URL directa disponible)
- Papers, blogs y demos adicionales: no disponible en la información proporcionada
