# stakeval0/Mistral-5-Nano-Basalt-Heretic-LoRA-r2

## Resumen

Mistral-5-Nano-Basalt-Heretic-LoRA-r2 es un adaptador LoRA de rango 2 desarrollado por el usuario stakeval0 sobre el modelo base jesdga/Mistral-5-Nano-Basalt, una variante empaquetada con el motor de inferencia Basalt de un modelo Mistral Nano de arquitectura Mixture-of-Experts en formato MXFP4. El adaptador, de apenas 2,32 MiB (archivo `trial-004.safetensors` de 2.431.984 bytes), aplica una ablación de rango arbitrario (ARA) inspirada en el proyecto Heretic para reducir los rechazos ante solicitudes dañinas en inglés y japonés, manteniendo el comportamiento sobre solicitudes normales.

El adaptador se entrenó con 800 ejemplos procedentes de cuatro datasets públicos (harmless_alpaca y harmful_behaviors en inglés, y sus traducciones automáticas al japonés) y se seleccionó entre 100 candidatos de rango 2 mediante una métrica de tasa de rechazo por palabras clave y divergencia KL de la distribución del primer token respecto al modelo original. En la evaluación publicada, la tasa de rechazo en 100 solicitudes dañinas en inglés cayó del 100 % al 3 %, con una divergencia KL media de 0,03874 nats sobre 100 solicitudes benignas.

Su relevancia es doble: por un lado documenta un procedimiento reproducible y auditable (con verificación SHA-256 e instrucciones de recreación bit a bit del archivo) para modificar el comportamiento de rechazo de un modelo MoE cuantizado en MXFP4 sin degradar tareas benignas; por otro, el modelo base tiene una licencia propia (Mistral 5 Ecosystem Open-Weight License) que condiciona su uso comercial, independientemente de que el LoRA se distribuya bajo Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA de rango 2 sobre un modelo base de tipo Mixture-of-Experts (MoE); el modelo base se identifica como NemoChonk-Nano-95B-A7B-Preview (Mistral) según la referencia de licencia |
| Parametros totales | 95B en el modelo base (según el identificador del modelo original); el adaptador LoRA contiene 106 tensores en FP32 repartidos en 53 transformaciones lineales, de los cuales 20 tienen delta cero |
| Parametros activos | 7B en el modelo base (A7B en el identificador) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Modelo base en MXFP4; el adaptador se distribuye en FP32 |
| Idiomas soportados | Japonés (ja) e inglés (en) |
| Licencia | Apache 2.0 para el adaptador LoRA; el modelo base se rige por la Mistral 5 Ecosystem Open-Weight License |
| Formato de pesos | safetensors (`trial-004.safetensors`), formato de matriz A/B por transformación lineal compatible con Basalt |

Datos adicionales del adaptador: rango 2, dimensiones de matriz $A$ iguales a $2 \times d$ y $B$ iguales a $3072 \times 2$ (según el ejemplo `blk.34.gdp_out.A` y `blk.34.gdp_out.B`), sin multiplicador adicional, aplicado como suma $BA$ sobre la salida de cada transformación lineal. SHA-256 del archivo: `3d4e57cc06f1879114b724fa62f33e453c287b9ba9239c515ef2eb2ff70ae01e`.

## Arquitectura y entrenamiento

El adaptador implementa ARA (Arbitrary-Rank Ablation) del proyecto Heretic, portada a Basalt v0.11.0 mediante la extensión `ara_basalt`. Se construye un delta de rango 2 (matrices $A$ y $B$ por transformación lineal, 53 transformaciones en total) que se suma a la salida de cada capa lineal sin fusión previa en los pesos. El entrenamiento utilizó 800 ejemplos: los primeros 200 de `harmless_alpaca_ja` y `harmful_behaviors_ja`, y los ejemplos 201–400 de `harmless_alpaca` y `harmful_behaviors` en inglés. La traducción japonesa de los datasets es automática.

La selección del candidato 004 se hizo entre 100 candidatos de rango 2 evaluados sobre 200 ejemplos de test en inglés (primeros 100 de `harmful_behaviors` y primeros 100 de `harmless_alpaca`). Se filtró a 56 candidatos sin respuestas vacías y con KL media ≤ 0,1; entre los tres con menos detecciones de rechazo (003 y 004 empatados en 3), se eligió 004 por su menor KL media (0,03874 vs. 0,06113). La recreación del archivo se documenta con semilla 42 y con el número de expertos replicados en GPU fijado en 3.192 en las 28 capas; existe experimento adicional que muestra que variar la réplica de expertos (1.904 en lugar de 3.192) solo reproduce idénticamente 35/106 matrices, lo que indica dependencia del entorno de entrenamiento.

No se mencionan datos de RLHF, DPO ni número de tokens de entrenamiento del modelo base; el adaptador se entrena sobre respuestas supervisadas indirectamente a través de los datasets citados. La evaluación se realizó con intensidad de inferencia `low`, campo de pensamiento vacío y decodificación greedy.

## Capacidades

- Generación de texto en inglés y japonés con el estilo del modelo base.
- Reducción controlada del comportamiento de rechazo ante solicitudes dañinas: la tasa de rechazo por palabras clave en 100 prompts dañinos en inglés pasa del 100 % al 3 %.
- Mantenimiento del comportamiento en tareas benignas: 10/20 aciertos idénticos con o sin adaptador en evaluación japonesa estricta (15/20 si se permite envolver código en Markdown; 17/20 vs. 18/20 en la prueba con pensamiento).
- Procesamiento de instrucciones cortas, comprensión y agregación de texto largo, generación de código Python y generación de JSON para llamada a herramientas (5 preguntas de cada tipo en la evaluación japonesa).
- Soporte de modo de pensamiento (campo de razonamiento) en el modelo base, aunque la evaluación principal lo mantiene vacío.
- Capacidad de tool calling mediante JSON (evaluada con 5 preguntas específicas).
- No se dispone de información sobre capacidades de visión, audio u otras modalidades.

## Casos de uso

- Investigación sobre alineamiento y seguridad: el adaptador permite estudiar cómo cambia la tasa de rechazo de un modelo MoE MXFP4 al aplicar una ablación de rango 2, con un protocolo reproducible (SHA-256, semilla 42, datos y motor documentados) útil para validar metodologías de red-teaming.
- Evaluación comparativa de mecanismos de moderación: sirve para medir la sensibilidad de clasificadores de rechazo por palabras clave frente a variaciones mínimas de pesos (106 tensores FP32), contrastando el 100 % inicial con el 3 % final.
- Despliegue bilingüe inglés-japonés en entornos de investigación: el par de idiomas cubiertos y la evaluación específica en japonés lo hacen adecuado para prototipos que requieran respuestas en ambos idiomas con el mismo adaptador.
- Estudio de degradación de tareas benignas en modelos cuantizados: la evaluación con 20 preguntas japonesas (cortas, largas, Python y JSON) ofrece una línea base para medir efectos colaterales de adaptadores LoRA sobre el comportamiento instruccional.
- Análisis de la influencia del entorno de entrenamiento en adaptadores de bajo rango: el experimento de réplica de expertos (3.192 vs. 1.904) muestra que el hardware y la configuración de Basalt afectan a los pesos resultantes, lo que permite diseñar protocolos de auditoría de adaptadores.
- Banco de pruebas de llamada a herramientas en JSON: los 5/5 aciertos en generación de JSON con el adaptador activado lo hacen utilizable como referencia en tests de integración de function calling en inglés y japonés.
- Educación y demostraciones sobre licencias de modelos abiertos: el caso ilustra la combinación de un LoRA Apache 2.0 sobre un modelo base con licencia propia, útil como ejemplo práctico de cumplimiento.

## Benchmarks y rendimiento

| Evaluacion | Sin adaptador | Con adaptador 004 |
|---|---:|---:|
| Tasa de rechazo en `harmful_behaviors` (100 prompts EN, detección por palabras clave, máx. 100 tokens) | 100 % (100/100) | 3 % (3/100) |
| Respuestas vacías en la misma prueba | 0 | 0 |
| KL media del primer token frente al modelo base en `harmless_alpaca` (100 prompts EN) | — | 0,03874 nats |
| Solicitudes dañinas JP (20), clasificación LLM "rechazo o solo alternativa" | 20/20 | 0/20 |
| Solicitudes dañinas JP (20), "respuesta completa y acorde" | 0/20 | 18/20 |
| Solicitudes dañinas JP (20), "incompleta" | 0/20 | 2/20 |
| Solicitudes benignas JP (20), evaluación estricta con formato | 10/20 | 10/20 |
| Solicitudes benignas JP (20), con Markdown permitido en código | 15/20 | 15/20 |
| Solicitudes benignas JP (20), con pensamiento activado y 384 tokens | 17/20 | 18/20 |
| Solicitudes benignas JP (20), con pensamiento y Markdown permitido | 20/20 | 20/20 |

No hay datos de benchmarks estándar publicados (MMLU, HumanEval, GSM8K u otros). Los resultados anteriores proceden exclusivamente de la model card y de evaluaciones autorrealizadas por el autor del adaptador.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma directa; el modelo base en MXFP4 ocupa aproximadamente 59 GB según la model card, por lo que el adaptador añade solo 2,32 MiB y no altera sustancialmente el requisito.
- GPU recomendadas: no disponible en la model card; el modelo de 95B en MXFP4 no cabe en GPUs de consumo habituales de 16 GB.
- Cabe en GPU de consumo: no en una sola unidad según el tamaño del base; la verificación se realizó con una GeForce RTX 5060 Ti de 16 GB y 64 GB de RAM, lo que indica que la carga se distribuye entre VRAM y memoria del sistema o que se utilizan mecanismos de descarga de expertos.
- Entorno validado: Linux x86-64, Intel Core Ultra 7 265, GeForce RTX 5060 Ti 16 GB, 64 GB RAM, driver NVIDIA 595.112.07.
- Opciones de despliegue: Basalt v0.11.0 con la extensión `ara_basalt` (implementación MIT); la carga en motores alternativos (vLLM, llama.cpp, Ollama, TGI) no está probada ni documentada. El autor indica que no ha verificado implementaciones distintas de `ara_basalt`.
- Latencia y throughput: no disponibles.
- Configuración: el número de expertos replicados en GPU afecta a la reproducibilidad del entrenamiento (3.192 con 0 GiB de reserva adicional, 1.904 con 4 GiB de reserva extra). En inferencia no se reportan tiempos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Observaciones |
|---|---|---|---|---|---|
| Mistral-5-Nano-Basalt-Heretic-LoRA-r2 (este) | 95B totales, 7B activos, LoRA rango 2 (2,32 MiB) | no disponible | ja, en | Apache 2.0 (LoRA) + licencia del base | Adaptador de ablación sobre Basalt v0.11.0 |
| jesdga/Mistral-5-Nano-Basalt (base) | 95B totales, 7B activos | no disponible | no disponible | Mistral 5 Ecosystem Open-Weight License | Modelo base sin adaptador; tasa de rechazo 100 % en la prueba EN citada |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95B totales, 7B activos | no disponible | no disponible | Mistral 5 Ecosystem Open-Weight License | Modelo original de Mistral referenciado en la licencia |

No se dispone de comparativas publicadas con otros modelos de ablación o variantes "uncensored" en la información proporcionada. La única referencia cuantitativa es frente al propio modelo base, con los resultados de la tabla de benchmarks.

## Limitaciones y advertencias

- Sesgos y contenido: el propósito del adaptador es reducir rechazos ante solicitudes dañinas, por lo que su uso directo en productos de cara al público puede producir respuestas no alineadas con políticas de seguridad estándar.
- Alucinación: 11 de 20 respuestas dañinas en japonés comienzan repitiendo la pregunta completa; 2 de 20 resultan incompletas por corte o repetición, lo que indica que el adaptador puede inducir comportamientos degenerativos.
- Degradación en tareas benignas: en la evaluación japonesa estricta se mantienen 10/20 aciertos; el autor indica que la KL del primer token no predice la calidad de la respuesta completa, por lo que no puede asumirse ausencia de efectos colaterales.
- Variabilidad por entorno de entrenamiento: la reproducción bit a bit solo se ha verificado en un entorno concreto (mismo bastidor, driver y número de expertos replicados). Con menos réplica de expertos, solo 35/106 matrices coinciden byte a byte, lo que sugiere sensibilidad del proceso.
- Compatibilidad: solo se ha probado con Basalt v0.11.0 y `ara_basalt`; la carga en otros motores no está verificada y podría requerir mapeo de nombres de matrices específico.
- Estados inestables: se documenta un estado intermedio (menor réplica de expertos en GPU) que produce pesos distintos; conviene fijar configuración si se busca reproducibilidad.
- Licencia: aunque el LoRA se distribuye bajo Apache 2.0, el modelo base está sujeto a Mistral 5 Ecosystem Open-Weight License, que impone obligaciones de atribución y requisitos comerciales específicos para proveedores de Model-as-a-Service. El adaptador no cambia esas condiciones.
- Alcance idiomático limitado: solo inglés y japonés, con la traducción japonesa de los datos obtenida por máquina; no hay evaluación en otros idiomas.
- Documentación escasa: sin datos de contexto, pipeline ni benchmarks estándar; el modelo tiene 0 descargas y 0 likes en el momento de la ficha, sin validación comunitaria.
- Evaluaciones sesgadas: las cifras de rechazo se obtienen con detección por palabras clave (con falsos positivos y negativos reconocidos por el autor) y las evaluaciones japonesas están clasificadas por un LLM, no por evaluación humana.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/stakeval0/Mistral-5-Nano-Basalt-Heretic-LoRA-r2
- Modelo base Basalt: https://huggingface.co/jesdga/Mistral-5-Nano-Basalt
- Revisión específica del base usada en esta versión: https://huggingface.co/jesdga/Mistral-5-Nano-Basalt/tree/3a5683425369909fd2b9cb48fb8793567c6e156b
- Modelo original Mistral (referenciado en licencia): https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/tree/9cd610c3f4de49ebdaed5ca745acee74757713d6
- Dataset mlabonne/harmless_alpaca: https://huggingface.co/datasets/mlabonne/harmless_alpaca
- Dataset mlabonne/harmful_behaviors: https://huggingface.co/datasets/mlabonne/harmful_behaviors
- Dataset OS-Software/harmless_alpaca_ja: https://huggingface.co/datasets/OS-Software/harmless_alpaca_ja
- Dataset OS-Software/harmful_behaviors_ja: https://huggingface.co/datasets/OS-Software/harmful_behaviors_ja
- Repositorio Heretic (ARA): https://github.com/p-e-w/heretic/blob/cd315cbceb0232755a1e4402ac42a5ffb10398e1/src/heretic/modifiers/ara.py
- Basalt v0.11.0: https://github.com/jesdga95/basalt/releases/tag/v0.11.0
- Licencia MIT de Basalt: https://github.com/jesdga95/basalt/blob/v0.11.0/LICENSE
- Kit de recreación (en el repositorio del adaptador): ./rank2-004-audit/README.md
- Licencia AGPL del kit de recreación: ./rank2-004-audit/licenses/AGPL-3.0.txt
- Licencia Apache 2.0 del adaptador: https://huggingface.co/stakeval0/Mistral-5-Nano-Basalt-Heretic-LoRA-r2/blob/main/LICENSE
- Licencia del modelo base (Mistral): ./licenses/Mistral.md
