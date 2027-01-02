# worv-ai/WoRV-0-9B

## Resumen

WoRV-0-9B es un modelo de vision-lenguaje de 9.000 millones de parámetros desarrollado por worv-ai, orientado al control nativo de robots mediante texto. Deriva de Qwen3.5-9B (clase `Qwen3_5ForConditionalGeneration`) con un ajuste fino completo sobre el checkpoint base `WoRV-0-9B-Base`, sin cabeza de acción separada: el propio modelo emite comandos textuales en formato Adaptive Keypose que un ejecutor externo traduce a consignas articulares.

Su particularidad es el control por episodio: cada episodio de manipulación se modela como una única conversación multi-turno en la que el modelo recibe la tarea, la calibración fija de la cámara, fotogramas, la pose y apertura de la pinza y retroalimentación del comando anterior, y devuelve un turno con razonamiento (qué ve, qué recuerda, cómo cambia el plan) seguido de un único comando. Esta formulación permite reutilizar la caché de prefijo, incluyendo fotogramas previos, e integrar memoria y razonamiento explícitos en el bucle de control.

El modelo se entrena solo con demostraciones simuladas de LIBERO, RoboMME y Mind2Act World, y reporta 93,1 % de éxito en RoboMME, 89,8 % en LIBERO y 71,5 % en LIBERO-PRO. Es relevante ahora porque propone una alternativa a las arquitecturas VLA con cabezas de acción dedicadas, reutilizando un VLM estándar servible con vLLM, con decodificación especulativa MTP y contexto de 278.192 tokens.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer vision-lenguaje Qwen3.5-9B (`Qwen3_5ForConditionalGeneration`), sin cabeza de acción separada |
| Parámetros totales | 9B (según denominación del modelo; no se detalla el desglose vision/lenguaje) |
| Parámetros activos | No disponible (no es MoE) |
| Longitud de contexto | 278.192 tokens |
| Tipos de cuantización | No disponible (la model card no documenta cuantizaciones; pesos en safetensors) |
| Idiomas soportados | No disponible (la model card no especifica idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 19,3 GB, incluye `model-mtp.safetensors` para decodificación especulativa) |

## Arquitectura y entrenamiento

WoRV-0-9B es un Qwen3.5-9B de 9.000 millones de parámetros con todos los pesos ajustados a partir de `worv-ai/WoRV-0-9B-Base`. No incorpora una cabeza de acción ni un decoder de acciones: el modelo emite texto plano que incluye razonamiento y una línea de comando con la sintaxis Adaptive Keypose (puntos clave de la punta de la pinza, trayectoria, acción al llegar, pausa de espera de retroalimentación y número de pasos hasta la siguiente petición: `next 20`, etc.). Un ejecutor externo del repositorio `worv-ai/WoRV-0` convierte esos comandos en consignas articulares y vuelve a llamar al modelo.

El entrenamiento usa 26.000 demostraciones expertas simuladas de LIBERO, RoboMME y Mind2Act World, con ejemplos de razonamiento encarnado intercalados que representan el 8 % de los tokens. En total, 4,23.000 millones de tokens en 5.698 actualizaciones, con 401 horas-GPU H200. La pérdida se calcula únicamente sobre los tokens de respuesta. El contexto de 278.192 tokens supera las 262.144 posiciones del modelo base, lo que exige `VLLM_ALLOW_LONG_MODEL_LEN=1` para servirlo; se recomienda decodificación voraz (temperatura 0), parada en `<|im_end|>` y hasta 8.192 tokens por turno. El checkpoint conserva la capa de multi-token prediction de Qwen3.5-9B para decodificación especulativa (`method: mtp`, 3 tokens especulativos).

## Capacidades

- Generación de texto multimodal (image-text-to-text) con razonamiento explícito por turno.
- Control de robots manipuladores mediante comandos textuales en formato Adaptive Keypose, sin cabeza de acción.
- Memoria de episodio: mantiene estado a lo largo de una conversación multi-turno por episodio y reutiliza la caché de prefijo, incluyendo fotogramas anteriores.
- Razonamiento encarnado: describe lo que ve, lo que recuerda y cómo cambia el plan antes de emitir el comando.
- Seguimiento de tareas de memoria de largo plazo (RoboMME, 16 tareas de memoria) y de manipulación de LIBERO.
- Entrada de imágenes con tamaños específicos de entrenamiento: 224 × 224 en RoboMME; 640 × 640 agentview para LIBERO-Object y LIBERO-10, 256 × 256 en el resto, más vista de muñeca de 256 × 256.
- Decodificación especulativa mediante capa MTP en vLLM.
- Capacidad de function calling y agentes: no disponible (la model card no la documenta; el bucle de control lo gestiona el ejecutor del repositorio).
- Capacidades multilingües: no disponible.
- Capacidad de audio o visión adicionales: no disponible.

## Casos de uso

- Bucle de control de manipuladores en simulación: el modelo recibe fotogramas, pose de la pinza y retroalimentación del comando anterior, y devuelve un turno con razonamiento y una línea `act:` que el ejecutor traduce a consignas articulares. Es el flujo nativo para el que fue entrenado.
- Evaluación reproducida de tareas de manipulación: con `vla-eval run -c configs/robomme.yaml` se ejecutan los 16 conjuntos de RoboMME × 50 episodios por tarea, lo que permite verificar 93,1 % de éxito en test.
- Tareas que exigen memoria a largo plazo: RoboMME incluye 16 tareas de memoria; el modelo mantiene el episodio como conversación única y reutiliza la caché de prefijo con fotogramas anteriores, lo que reduce coste por turno.
- Investigación sobre razonamiento encarnado: el 8 % de tokens de razonamiento intercalado y la salida textual permiten analizar cómo el modelo decide y replantea el plan en cada paso.
- Reutilización como VLM genérico servible con vLLM: el checkpoint es un Qwen3.5-9B estándar con contexto de 278.192 tokens y decodificación especulativa MTP; puede servir tareas de imagen-texto con las mismas opciones de vLLM que su modelo base.
- Generación de datos sintéticos de trayectorias y descripciones de estado: los turnos de razonamiento (qué ve, qué recuerda, plan) producen anotaciones textuales de estado del episodio útiles para entrenar otros modelos o para depuración.
- Investigación sobre control tolerante a perturbaciones: LIBERO-PRO (8.000 pruebas perturbadas, 71,5 % de éxito) sirve como entorno de referencia para medir robustez frente a variaciones del escenario.
- Composición de memoria y acción: Mind2Act World evalúa conjuntamente Mind (56,7), Act (43,0) y Mind2Act (17,7); es útil como caso de uso de investigación sobre la dificultad de combinar ambos.

## Benchmarks y rendimiento

| Benchmark | Conjunto | Resultado |
|---|---|---|
| RoboMME (16 tareas de memoria) | test, 800 episodios | 93,1 % de éxito |
| Mind2Act World, Clean | validation, 900 ensayos | 33,8 global (Mind 56,7; Act 43,0; Mind2Act 17,7) |
| LIBERO | 2.000 ensayos | 89,8 % de éxito |
| LIBERO-PRO | 8.000 ensayos perturbados | 71,5 % de éxito |

No se han publicado más resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la documentación disponible. No hay comparación numérica frente a otros modelos en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible explícitamente; con 19,3 GB de pesos en safetensors se puede estimar razonablemente VRAM superior a 20 GB en fp16/bf16, pero la model card no lo confirma.
- Entrenamiento: 401 horas-GPU H200 para las 5.698 actualizaciones sobre 4,23.000 millones de tokens.
- GPU recomendadas: no disponibles en la model card; el entrenamiento se realizó en H200. El despliegue de referencia usa vLLM con decodificación especulativa MTP.
- Uso en GPU de consumo: no disponible; el tamaño de 9B sugiere viabilidad en GPUs de 24 GB con cuantización, pero no se documenta ni se recomienda en la model card.
- Opciones de despliegue: vLLM (recomendado y probado), servidor propio del repositorio `worv-0.robomme.server`; llama.cpp, Ollama o TGI no están documentados para este checkpoint.
- Configuración recomendada en vLLM: `max_model_len 278192`, `limit_mm_per_prompt {"image": 8000}`, procesador multimodal con `shortest_edge 50176` y `longest_edge 409600`, `enable_prefix_caching`, `speculative-config {"method": "mtp", "num_speculative_tokens": 3}` y `VLLM_ALLOW_LONG_MAX_MODEL_LEN=1`.
- Latencia y throughput: no disponibles en la model card.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Resultados reportados | Licencia |
|---|---|---|---|---|---|
| WoRV-0-9B | VLM de control de robots en texto | 9B | 278.192 | RoboMME 93,1 %; LIBERO 89,8 %; LIBERO-PRO 71,5 %; Mind2Act World 33,8 | Apache 2.0 |
| Qwen3.5-9B (base) | VLM general de Qwen | 9B | 262.144 | No disponibles en la ficha | Predictiva (no especificada) |
| Otros modelos VLA comparados en RoboMME y LIBERO | no disponible | no disponible | no disponible | no disponible en la información proporcionada | no disponible |

La model card no incluye resultados de modelos competidores en los benchmarks reportados, por lo que no se dispone de una comparativa numérica de terceros.

## Limitaciones y advertencias

- Solo ha sido entrenado y evaluado en simulación, sobre los robots de LIBERO, RoboMME y Mind2Act World, con los prompts de sistema y ejecutores concretos con los que fue entrenado; no hay validación en mundo real.
- El despliegue físico requiere pruebas de seguridad independientes.
- La combinación de razonamiento y movimiento preciso sigue siendo difícil: 17,7 en la suite de composición de Mind2Act (Mind2Act World, Clean, 33,8 global).
- Riesgo de alucinación: no disponible explícitamente; el modelo emite razonamiento textual en cada turno, lo que añade superficie para descripciones erróneas del estado.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Idiomas soportados: no disponibles.
- Los fotogramas deben enviarse al tamaño exacto de entrenamiento (224 × 224 en RoboMME; 640 × 640 agentview en LIBERO-Object y LIBERO-10; 256 × 256 en el resto; vista de muñeca 256 × 256); sin la configuración del procesador, un fotograma de 224 px se amplía.
- Debe decodificarse de forma voraz (temperatura 0), parando en `<|im_end|>` y con hasta 8.192 tokens por turno; desviarse de esa configuración puede degradar el control.
- Cada episodio debe mantenerse como una única conversación para reutilizar la caché de prefijo con fotogramas anteriores.
- El contexto de 278.192 tokens excede las 262.144 posiciones del modelo base, lo que exige la variable `VLLM_ALLOW_LONG_MODEL_LEN=1`.
- Licencia Apache 2.0: permite uso comercial y modificación; no se detallan restricciones adicionales del autor.
- La carga de 8.000 imágenes por prompt (`limit_mm_per_prompt`) y el tamaño del repo (19,3 GB) son un conste de despliegue relevante.

## Enlaces

- Hugging Face: https://huggingface.co/worv-ai/WoRV-0-9B
- Modelo base: https://huggingface.co/worv-ai/WoRV-0-9B-Base
- Paper: https://arxiv.org/abs/2612.47164
- Repositorio de código y ejecutor: https://github.com/worv-ai/WoRV-0
- Página del proyecto: https://worv-ai.github.io/worv-0/
