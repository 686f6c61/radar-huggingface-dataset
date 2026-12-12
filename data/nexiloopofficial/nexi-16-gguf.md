# nexiloopofficial/nexi-16-GGUF

## Resumen

NEXI-16 es un empaquetado en formato GGUF del modelo Gemma 4 12B IT de Google, publicado por el usuario nexiloopofficial bajo licencia Apache 2.0. No se trata de un modelo entrenado desde cero ni de un fine-tune, sino de una curaduría del modelo base orientada a inferencia en CPU, acompañada de mediciones independientes de rendimiento y de un borrador (draft) para decodificación especulativa. El autor lo posiciona como el escalón "upper-mid" de la familia NEXI, pensado para equipos con 16 GB de memoria.

El modelo resuelve un problema concreto: ofrecer un asistente conversacional de clase 12B que quepa y funcione en hardware sin GPU, con cifras de rendimiento reales en lugar de estimaciones. Incluye dos ficheros: el modelo principal cuantizado en Q4_K_M (7,1 GB) y un draft Gemma 4 E2B IT (1,2 GB) para decodificación especulativa.

La relevancia actual radica en su enfoque de "honestidad de memoria": el autor documenta explícitamente que el modelo consume 13,3 GB de RAM en contexto 4096, y que para caber en 8-10 GB hay que reducir el contexto a 1024-2048. El número 16 del nombre hace referencia al tier de RAM objetivo, no al número de parámetros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 4 12B IT, segun model card); detalles no disponibles |
| Parametros totales | 11.907.350.576 (~11,9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 8192 tokens en el ejemplo de uso; mediciones a 4096; reducible a 1024-2048 |
| Tipos de cuantizacion | Q4_K_M (modelo principal y draft) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors para los pesos originales del modelo base) |

## Arquitectura y entrenamiento

El modelo base es Gemma 4 12B IT de Google, un transformer de aproximadamente 11,9 mil millones de parámetros con post-entrenamiento orientado a instrucciones (IT). El autor declara explícitamente que no ha realizado fine-tune: argumenta que afinar un modelo de 12B en CPU no es viable con un estándar de calidad publicable, y que el post-entrenamiento del modelo base es superior a cualquier cosa que pudiera añadir sin GPUs. Por tanto, el valor añadido del repositorio es la cuantización, el empaquetado y la medición independiente.

La innovación técnica destacable es la inclusión de un draft de Gemma 4 E2B IT para decodificación especulativa. No obstante, las mediciones del propio autor muestran que en su máquina de referencia (8 vCPU Intel Xeon, solo CPU, llama.cpp) la decodificación especulativa no aporta ganancia: 5,4 tok/s con draft frente a 5,6 tok/s en baseline. El autor lo atribuye a que la decodificación en CPU está limitada por ancho de banda de memoria. No se dispone de datos sobre número de tokens de entrenamiento, composición del dataset ni detalles de RLHF/DPO del modelo base en la información proporcionada.

## Capacidades

- Generación de texto conversacional e instrucciones (modelo IT).
- Chat multi-turno con contexto configurable hasta 8192 tokens.
- Inferencia en CPU sin GPU, gracias al formato GGUF y a llama.cpp.
- Decodificación especulativa mediante draft E2B (soporte técnico presente, aunque sin ganancia medida en el hardware de referencia).
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling, function calling, agentes, visión, audio o modo thinking: no disponibles en la información proporcionada.

## Casos de uso

- Asistente conversacional local en portátiles sin GPU dedicada: con 16 GB de RAM, el modelo Q4_K_M ofrece chat multi-turno a contexto 4096 con un pico medido de 13,3 GB, adecuado para entornos de escritorio.
- Despliegue en servidores de bajo coste: en máquinas de 8 vCPU sin acelerador, el modelo procesa prefill a 41,2 tok/s y decodifica a 5,6 tok/s, suficiente para tareas asíncronas como resumen o clasificación por lotes.
- Procesamiento por lotes de documentos en CPU: la ventana de contexto de hasta 8192 tokens permite resumir o extraer información de textos largos en pipelines nocturnos donde la latencia no es crítica.
- Entornos con requisitos de privacidad: al ejecutarse íntegramente en local con llama.cpp, los datos no salen de la máquina, lo que encaja en escenarios con restricciones de confidencialidad.
- Prototipado y evaluación de modelos: sirve como base accesible para comparar calidad de respuestas de un 12B cuantizado frente a alternativas mayores antes de invertir en infraestructura GPU.
- Educación y experimentación: el par modelo + draft permite estudiar en la práctica la decodificación especulativa y el impacto del contexto en el consumo de RAM, con cifras de referencia publicadas.
- Integración en herramientas de línea de comandos: el uso con `llama-cli` facilita incorporar generación de texto a scripts y flujos de trabajo de terminal.

## Benchmarks y rendimiento

El autor publica mediciones de rendimiento de inferencia (no de calidad) en 8 vCPU Intel Xeon, solo CPU, con llama.cpp:

| Metrica | Valor |
|---|---|
| Tamano del fichero | 7,1 GB |
| RAM pico (ctx 4096) | 13,3 GB medidos |
| Prefill (pp512) | 41,2 tok/s |
| Decodificacion baseline | 5,6 tok/s |
| Decodificacion + draft E2B especulativo | 5,4 tok/s (sin ganancia en 8 nucleos) |
| Tiempo de carga | segundos |

La model card menciona una puntuacion "OpenWeights Bench overall 98.6, rank range 1-14 of 238 models (December 2026)" para Gemma 4 12B IT, pero no se proporcionan detalles del benchmark ni resultados desglosados (MMLU, HumanEval, GSM8K u otros). No se han publicado resultados de benchmarks de calidad en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica para inferencia en CPU; para GPU se requeriría al menos ~8-10 GB para el Q4_K_M, dato no confirmado en la información disponible.
- RAM: 13,3 GB de pico medido a contexto 4096; cómodo en 16 GB. Para 8-10 GB, reducir contexto a 1024-2048 (`-c 2048`), lo que reduce aproximadamente a la mitad la caché KV.
- GPU recomendadas: no disponibles; el empaquetado está orientado a CPU.
- Consumer GPU: no se documenta soporte ni rendimiento en GPU en la información proporcionada.
- Opciones de despliegue: llama.cpp (`llama-cli` con `-m` y `-md` para el draft); compatible con endpoints según los tags.
- Latencia y throughput: prefill 41,2 tok/s y decode 5,6 tok/s en 8 vCPU Xeon; la decodificación está limitada por ancho de banda de memoria.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| NEXI-16 (este) | ~11,9B | hasta 8192 | GGUF Q4_K_M | Apache 2.0 | Empaquetado de Gemma 4 12B IT con mediciones en CPU y draft especulativo |
| Gemma 4 12B IT (base) | ~12B | no disponible | safetensors | no disponible en la informacion | Modelo original de Google; NEXI-16 no añade fine-tune |
| NEXI-8 | no disponible | no disponible | GGUF | Apache 2.0 (segun referencia del autor) | Tier inferior de la misma familia, mencionado en la model card |

No se dispone de datos suficientes para comparar rendimiento de calidad con alternativas de la misma categoría.

## Limitaciones y advertencias

- No es un fine-tune: las capacidades y sesgos son los del Gemma 4 12B IT base, sin modificaciones por parte del autor.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se documentan mitigaciones específicas.
- El consumo de RAM es elevado para el tamaño del fichero: 13,3 GB de pico a contexto 4096, lo que invalida su uso en máquinas de 8 GB sin reducir el contexto.
- La decodificación especulativa no aporta mejora medida en CPU de 8 núcleos (5,4 frente a 5,6 tok/s); el draft añade 1,2 GB de descarga sin beneficio demostrado en ese hardware.
- Idiomas soportados no documentados; no se garantiza un rendimiento adecuado en castellano.
- Repositorio sin descargas ni likes en el momento de la consulta, creado y actualizado el mismo día (12 de diciembre de 2026): madurez y mantenimiento no verificables.
- Licencia Apache 2.0 declarada, pero conviene verificar que se aplica también a los pesos derivados de Gemma 4, cuyos términos originales no se detallan en la información disponible.
- Sin datos publicados de benchmarks de calidad ni de evaluación de sesgos.

## Enlaces

- Hugging Face: https://huggingface.co/nexiloopofficial/nexi-16-GGUF
- Modelo base referenciado (Gemma 4 12B IT): https://huggingface.co/google
- No se han encontrado en la busqueda web papers, blogs, repositorios o demos adicionales.
