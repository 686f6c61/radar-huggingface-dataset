# Xylolabs/Qwen3.5-9B-Tenstorrent-Tensix

## Resumen

Qwen3.5-9B-Tenstorrent-Tensix es una versión cuantizada del modelo multimodal Qwen/Qwen3.5-9B, desarrollada por Xylolabs y optimizada específicamente para las NPU Tensix de Tenstorrent (arquitecturas Wormhole y Blackhole). El modelo conserva la naturaleza image-text-to-text del modelo base y se distribuye en dos variantes de cuantización de bloque en coma flotante (block floating point): BFP4 y BFP8, empaquetadas para su uso con el stack tt-metal, ttnn y tt-forge.

La relevancia de esta ficha radica en que permite ejecutar un modelo de 9.000 millones de parámetros con capacidades multimodales sobre aceleradores Tensix en lugar de GPU convencionales, con una degradación de calidad medida y documentada. La variante BFP8 ocupa 11,422 GB empaquetados y presenta una divergencia KL media de 0,00074 frente a BF16, mientras que BFP4 ocupa 7,962 GB con una KL media de 0,03473, ambas medidas sobre 16.312 posiciones de texto en inglés y coreano.

El modelo base Qwen3.5-9B pertenece a la familia Qwen3.5, orientada según su propia cita a agentes multimodales nativos. La licencia es Apache 2.0, heredada del modelo base. El repositorio tiene 33,2 GB en total y 192 descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) del modelo base Qwen3.5-9B; incluye capas de atención, DeltaNet y MLP cuantizadas en esta versión |
| Parametros totales | 9B (heredados del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la informacion proporcionada (el demo de tt-metal referencia variantes de 128 y 128k, sin confirmar el máximo oficial) |
| Tipos de cuantizacion | BFP4 (bfloat4_b) y BFP8 (bfloat8_b) en atención, DeltaNet y MLP; el resto en bf16/float32 |
| Idiomas soportados | no disponible oficialmente; la evaluación KL cubre inglés y coreano |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con metadatos de cuantización (quant4.json, model.safetensors.index.json); empaquetado para ttnn |

## Arquitectura y entrenamiento

Esta distribución no entrena un modelo nuevo, sino que cuantiza los pesos del Qwen3.5-9B original. La cuantización aplica formatos de bloque en coma flotante (BFP4 y BFP8) a las capas de atención, DeltaNet y MLP, manteniendo el resto de los tensores en bf16 o float32. El esquema se apoya en el repositorio tensix-bfp-gptq de Xylolabs, que implementa una variante de GPTQ adaptada a los formatos bfloat4_b y bfloat8_b de ttnn.

El proceso de empaquetado se realiza con los scripts pack_tensix.py y verify_grid.py incluidos en el repositorio, que generan los tensores en layout TILE y verifican la ida y vuelta de los valores empaquetados. La validación de calidad se hace mediante divergencia KL frente a BF16 sobre 16.312 posiciones de WikiText-2 y Wikipedia en coreano, tanto en texto plano como con plantilla de chat, con un límite de KL media de 1,5 veces la referencia Q4_K_M. No se detalla en la información disponible el volumen de tokens de entrenamiento del modelo base ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento conversacional, heredados del modelo base Qwen3.5-9B.
- Procesamiento image-text-to-text: el pipeline declarado es multimodal, por lo que acepta imagen y texto como entrada.
- Capacidades de código y matemáticas del modelo base (no cuantificadas de forma específica en esta ficha).
- Soporte de plantilla de chat mediante apply_chat_template del tokenizador.
- Ejecución sobre NPU Tensix mediante ttnn con dtypes bfloat4_b y bfloat8_b.
- Compatibilidad con el stack tt-metal (versión de referencia v0.81.1) y tt-forge.
- Capacidades multilingües: la evaluación cubre inglés y coreano; el resto de idiomas no está documentado en esta distribución.
- Tool calling y agentes: no confirmado explícitamente en la información proporcionada, aunque el modelo base Qwen3.5 se orienta a agentes multimodales.

## Casos de uso

- Inferencia multimodal en hardware Tensix: desplegar un modelo de 9B con entrada de imagen y texto sobre NPU Wormhole o Blackhole, usando la variante BFP8 cuando se prioriza la fidelidad (KL media 0,00074) y BFP4 cuando se prioriza el espacio (7,962 GB frente a 11,422 GB).
- Prototipado en entornos con restricciones de memoria: la variante BFP4 permite cargar el modelo completo en menos de 8 GB empaquetados, útil para placas Tensix con DRAM limitada.
- Evaluación de cuantización de bloque: investigadores que comparen BFP4 y BFP8 frente a Q4_K_M pueden usar las métricas KL publicadas y los scripts verify_grid.py para reproducir la validación.
- Integración en pipelines tt-metal: el demo text_demo.py de tt-metal permite validar el modelo con casos de 128 tokens y de contexto largo (hasta 128k en la referencia del demo) antes de llevarlo a producción.
- Servicio de asistencia con contexto conversacional: la plantilla de chat y la ventana de contexto del modelo base permiten gestionar diálogos multi-turno, siempre que se valide el idioma y el comportamiento tras la cuantización.
- Despliegue en investigación académica sobre aceleradores: al ser Apache 2.0 y con pesos safetensors, facilita la reproducibilidad en laboratorios que trabajan con hardware Tenstorrent.
- Conversión y verificación de pesos: el flujo pack_tensix.py más verify_grid.py sirve como referencia para empaquetar otros modelos Qwen en formatos BFP.

## Benchmarks y rendimiento

| Variante | Tamano empaquetado (GB) | KL media frente a BF16 | Cobertura de la evaluacion |
|---|---|---|---|
| Xylolabs BFP4 | 7,962 | 0,03473 | 16.312 posiciones, inglés y coreano, texto plano y plantilla de chat |
| Xylolabs BFP8 | 11,422 | 0,00074 | 16.312 posiciones, inglés y coreano, texto plano y plantilla de chat |

El límite de aceptación declarado es una KL media de 1,5 veces la referencia Q4_K_M. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible; la comparación completa se remite a BENCHMARKS.md del repositorio.

## Requisitos de hardware

- VRAM o DRAM estimada: 7,962 GB para BFP4 y 11,422 GB para BFP8, en ambos casos empaquetados; el resto de tensores en bf16/float32 añade overhead adicional.
- Hardware objetivo: NPU Tensix de Tenstorrent, arquitecturas Wormhole y Blackhole.
- GPU consumer: no es el destino de esta distribución; el flujo de referencia es ttnn, no CUDA.
- Software necesario: tt-metal v0.81.1 (compilado según su INSTALLING.md), ttnn, tt-forge, safetensors y transformers para la carga en CPU/GPU de referencia.
- Despliegue: ttnn con MESH_DEVICE configurado; el demo de referencia es models/demos/blackhole/qwen36/demo/text_demo.py con el filtro traced_128.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Xylolabs Qwen3.5-9B-Tenstorrent-Tensix (BFP4/BFP8) | 9B | no disponible | BFP4 y BFP8 | Apache 2.0 | NPU Tensix (Wormhole, Blackhole) |
| Qwen/Qwen3.5-9B (base) | 9B | no disponible | bf16 original | Apache 2.0 | GPU/CPU convencionales |
| Referencia Q4_K_M citada en la model card | no disponible | no disponible | Q4_K_M | no disponible | GPU/CPU convencionales |

No se dispone de datos de rendimiento por tarea para comparar directamente con alternativas de la misma categoría; la única comparación publicada es la KL frente a BF16 y el límite relativo a Q4_K_M.

## Limitaciones y advertencias

- La cuantización BFP4 introduce una divergencia KL media de 0,03473, muy superior a la de BFP8 (0,00074); puede degradar tareas sensibles a la precisión numérica.
- La evaluación de calidad solo cubre inglés y coreano; el comportamiento en castellano u otros idiomas no está validado en esta distribución.
- El modelo está pensado para NPU Tensix; ejecutarlo en GPU requiere el flujo de transformers con dtype bfloat16 y no aprovecha los formatos BFP.
- No se han publicado benchmarks de tareas (razonamiento, código, matemáticas) para esta versión cuantizada.
- Riesgo de alucinación inherente al modelo base, no mitigado por la cuantización.
- Sesgos del modelo base no documentados en la información proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero se debe conservar el aviso NOTICE con los cambios realizados por Xylolabs.
- El demo de tt-metal filtra explícitamente traced_128k; el soporte de contexto largo en esta distribución no está confirmado.
- El repositorio tiene 33,2 GB, por lo que la descarga selectiva por carpeta (bfp4 o bfp8) es necesaria para evitar transferir ambas variantes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-9B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Repositorio de código tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentación de Tenstorrent: https://docs.tenstorrent.com
- Benchmarks completos: BENCHMARKS.md en el repositorio de Hugging Face
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
