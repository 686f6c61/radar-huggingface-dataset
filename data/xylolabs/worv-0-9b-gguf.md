# Xylolabs/WoRV-0-9B-GGUF

## Resumen

WoRV-0-9B es un modelo de visión-lenguaje (VLM) de 9.000 millones de parámetros orientado al control nativo de robots, desarrollado por worv-ai. Se trata de un fine-tuning completo de Qwen3.5-9B (`Qwen3_5ForConditionalGeneration`) en el que el propio modelo emite comandos motores como texto dentro de una conversación multi-turno por episodio, sin cabeza de acción separada. La versión reseñada aquí es la cuantización GGUF publicada por Xylolabs en cinco niveles de precisión (IQ4_XS a Q8_0), acompañada de un proyector multimodal que habilita la entrada de imagen.

El modelo resuelve el problema de combinar razonamiento explícito con control robótico de precisión: en cada turno recibe fotogramas de cámara, la pose y apertura del gripper y la retroalimentación del comando anterior, y responde describiendo lo que ve, qué debe recordar y cómo cambia el plan, terminando en una línea de comando en formato Adaptive Keypose. Esta línea la traduce un ejecutor externo a consignas articulares y vuelve a llamar al modelo. Con un único checkpoint cubre tres dominios simulados (RoboMME, Mind2Act World y LIBERO).

Su relevancia actual radica en que demuestra que un VLM genérico de 9B puede asumir tareas de planificación y control de memoria larga (contexto de 278.192 tokens) sin arquitecturas específicas de robótica, y que las cuantizaciones GGUF de 5,3 a 9,5 GB permiten despliegue en hardware de consumo con llama.cpp y soporte `qwen3_5`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5-9B (`Qwen3_5ForConditionalGeneration`), transformer vision-language con proyector multimodal |
| Parametros totales | 8.953.803.264 (~8,95B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 278.192 tokens |
| Tipos de cuantizacion | IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0 (método imatrix) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (con archivo `mmproj-WoRV-0-9B-F16.gguf` para imagen) |

## Arquitectura y entrenamiento

El modelo base es Qwen3.5-9B en su variante `Qwen3_5ForConditionalGeneration`, todos los parámetros afinados a partir de WoRV-0-9B-Base. No existe cabeza de acción dedicada: el control se ejerce por generación de texto en un esquema denominado Adaptive Keypose, en el que el modelo emite keyposes de la punta del gripper junto con instrucciones de cómo alcanzarlas, qué hacer al llegar y cuándo solicitar nueva retroalimentación. Además conserva la capa de predicción multi-token de Qwen3.5-9B (`model-mtp.safetensors` sin modificar), utilizable para decodificación especulativa con vLLM.

El entrenamiento empleó 26.000 demostraciones expertas simuladas procedentes de LIBERO, RoboMME y Mind2Act World, intercaladas con ejemplos de razonamiento encarnado (8% de los tokens). El cómputo total asciende a 4,23 miles de millones de tokens sobre 5.698 actualizaciones, con 401 horas de GPU H200 y función de pérdida únicamente sobre los tokens de respuesta. Cada episodio se estructura como una única conversación que se abre con la tarea y la calibración fija de la cámara, de modo que la caché de prefijo reutiliza los fotogramas previos. La cuantización GGUF usa imatrix y publica divergencia KL frente a la referencia BF16.

## Capacidades

- Generación de texto con razonamiento encarnado: describe escena, mantiene memoria de lo observado y reevalúa el plan antes de cada comando.
- Entrada de imagen (image-text-to-text) mediante el proyector multimodal incluido; acepta fotogramas de cámara a resoluciones variables.
- Emisión de comandos de control en formato Adaptive Keypose: varias keyposes por turno con acciones de gripper (`grip`, `wait`) y control de realimentación (`next`).
- Memoria multi-turno de episodio completo: ventana de 278.192 tokens permite conservar fotogramas y comandos anteriores de todo el episodio.
- Comprensión de pose y apertura del gripper, así como de la retroalimentación del último comando.
- Capacidad de razonamiento multi-paso sobre objetivos de tarea largos.
- Decodificación especulativa (MTP) y caché de prefijo para acelerar inferencia.
- Soporte de tool calling / function calling: no disponible.
- Capacidades multilingües explícitas: no disponible.
- Modo de razonamiento con etiquetas think: no disponible.

## Casos de uso

- Manipulación robótica en simulación RoboMME: el modelo alcanza 93,1% de éxito en las 16 tareas de memoria del split test (800 episodios), siendo adecuado para desarrollo de políticas de manipulación con memoria de largo plazo.
- Evaluación de políticas en LIBERO: con 89,8% de éxito en 2.000 ensayos, sirve como referencia de control para el estándar LIBERO y LIBERO-PRO (71,5% en 8.000 ensayos perturbados), útil para medir robustez ante cambios de cámara o tarea.
- Desarrollo de control de aplicaciones en Mind2Act World: con 33,8 global (Mind 56,7, Act 43,0, Mind2Act 17,7), permite investigar el cuello de botella de combinar razonamiento con acción precisa en entornos web basados en dispositivos móviles.
- Prototipado de ejecutores Adaptive Keypose: el formato de comando en texto y el ejecutor del repositorio oficial permiten a equipos de robótica que quieran sustituir su planificador por un VLM conversacional.
- Agentes robóticos en local con hardware de consumo: con la cuantización Q6_K (7,36 GB) se puede ejecutar `llama-server` en una RTX 4090, integrando el proyector F16 para disponer de visión en un flujo de control completo.
- Investigación sobre planificación con memoria de episodio: la ventana de 278k tokens y el formato de una conversación por episodio habilitan experimentos sobre gestión de contexto y reutilización de prefijo en tareas secuenciales.
- Generación de datasets sintéticos de demostraciones: el modelo puede etiquetar fotogramas con descripción, intención y comando para entrenar políticas downstream en dominios simulados similares.

## Benchmarks y rendimiento

Resultados publicados por el autor del modelo base (no de la cuantización):

| Benchmark | Split | Resultado |
|---|---:|---:|
| RoboMME (16 tareas de memoria) | test, 800 episodios | 93,1% éxito |
| Mind2Act World, Clean | validation, 900 ensayos | 33,8 global (Mind 56,7 / Act 43,0 / Mind2Act 17,7) |
| LIBERO | 2.000 ensayos | 89,8% éxito |
| LIBERO-PRO | 8.000 ensayos perturbados | 71,5% éxito |

Divergencia KL de cada cuantización frente a la referencia BF16 (menor es mejor; tamaño en GB decimales):

| Cuant | Tamaño (GB) | Wiki KL | Chat KL | Held-out KL | Mean KL |
|---|---:|---:|---:|---:|---:|
| IQ4_XS | 5,259 | 0,012396 | 0,028681 | 0,007262 | 0,016113 |
| Q4_K_M | 5,681 | 0,009683 | 0,020351 | 0,004248 | 0,011427 |
| Q5_K_M | 6,495 | 0,002942 | 0,006780 | 0,001864 | 0,003862 |
| Q6_K | 7,359 | 0,001520 | 0,003799 | 0,000800 | 0,002040 |
| Q8_0 | 9,528 | 0,000541 | 0,001706 | 0,000758 | 0,001002 |

No se han publicado resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 6-8 GB con IQ4_XS o Q4_K_M, 7,5-9 GB con Q5_K_M/Q6_K, y 10-11 GB con Q8_0, más ~0,3 GB adicionales del proyector F16 y espacio para la caché KV. El contexto máximo (278.192 tokens) exige mucha más memoria, no cuantificada en la model card.
- GPU recomendadas: H200 (usada en el entrenamiento, 401 horas), A100/H100 para la configuración vLLM de referencia; RTX 4090 o RTX 3090 para llama.cpp con Q6_K.
- Cabe en GPU de consumo: sí, en tarjetas con 8-12 GB o más según cuantización; Q4_K_M cabe en una RTX 4070 Ti Super (16 GB) o similar con margen para contexto moderado.
- Opciones de despliegue: `llama.cpp` upstream con soporte `qwen3_5` (`llama-server -m WoRV-0-9B-Q6_K.gguf --mmproj mmproj-WoRV-0-9B-F16.gguf`); vLLM con `VLLM_ALLOW_LONG_MAX_MODEL_LEN=1`, `--enable-prefix-caching` y `--speculative-config '{"method": "mtp", "num_speculative_tokens": 3}'`; servidor específico `worv0.robomme.server` del repositorio oficial.
- Latencia y throughput estimados: no disponibles; la decodificación es greedy (temperatura 0), con límite de 8.192 tokens por turno y parada en `<|im_end|>`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| WoRV-0-9B-GGUF | 8,95B | 278.192 | VLM + control robótico Adaptive Keypose | Apache-2.0 | GGUF en Hugging Face; base en BF16 publicada |
| WoRV-0-9B (base) | 8,95B | 278.192 | Mismo, pesos de referencia BF16 | Apache-2.0 | Hugging Face vía worv-ai |
| Qwen3.5-9B | 8,95B (base) | 262.144 | VLM genérico | Apache-2.0 (según ficha base) | Hugging Face |
| Otros VLM robóticos de tamaño similar | no disponible | no disponible | — | — | — |

La principal diferencia funcional es que WoRV-0-9B incorpora el formato de comando Adaptive Keypose y un ejecutor asociado, algo que Qwen3.5-9B no incluye. La ficha no proporciona comparativas con otros VLM robóticos.

## Limitaciones y advertencias

- Entrenado y evaluado solo en simulación con los robots de LIBERO, RoboMME y Mind2Act World; el despliegue físico requiere pruebas de seguridad independientes.
- Sensible a la configuración de entrenamiento: los prompts de sistema, el formato de conversación y los ejecutores específicos; usarlo fuera de ese flujo degrada las tasas de éxito.
- Resolución de fotograma importante: requiere enviar cada frame al tamaño entrenado (224×224 en RoboMME; en LIBERO 640×640 agentview para LIBERO-Object y LIBERO-10, 256×256 en el resto, más 256×256 del wrist view); sin los ajustes de `mm-processor-kwargs` se agranda un frame de 224 px.
- Combinar razonamiento con acción de precisión sigue siendo una debilidad: 17,7 en la suite de composición Mind2Act.
- La ventana de contexto (278.192) excede la de la base (262.144) y exige `VLLM_ALLOW_LONG_MAX_MODEL_LEN=1`; en llama.cpp o con ventanas reducidas el comportamiento puede diferir del reportado.
- Licencia Apache-2.0 permite uso comercial, pero no se documentan sesgos ni idiomas soportados explícitamente; al ser un modelo centrado en robótica, el rendimiento multilingüe general no está garantizado.
- Divergencia KL no nula en todas las cuantizaciones (mínima en Q8_0 con Mean KL 0,001002); usar IQ4_XS implicaría Mean KL 0,016113 y mayor riesgo de desviación en comandos de control.
- El repositorio ocupa 35,2 GB por contener todas las cuantizaciones; verificar descarga selectiva.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/WoRV-0-9B-GGUF
- Modelo base: https://huggingface.co/worv-ai/WoRV-0-9B
- Base previa: https://huggingface.co/worv-ai/WoRV-0-9B-Base
- Página del proyecto: https://worv-ai.github.io/worv-0/
- Repositorio de código: https://github.com/worv-ai/WoRV-0
- Paper: https://arxiv.org/abs/2612.47164
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Detalles de la cuantización: BENCHMARKS.md (referenciado dentro del repo GGUF)
