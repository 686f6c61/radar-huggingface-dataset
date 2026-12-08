# Xylolabs/Qwen3.6-27B-Tenstorrent-Tensix-BFP4

## Resumen

Qwen3.6-27B-Tenstorrent-Tensix-BFP4 es una versión cuantizada del modelo denso Qwen3.6-27B de Qwen Team, adaptada por Xylolabs para ejecutarse sobre aceleradores Tenstorrent Tensix (arquitecturas Wormhole y Blackhole). El repositorio aloja dos formatos de cuantización de bloque (BFP4 y BFP8) empaquetados en carpetas independientes, con los pesos de atención, DeltaNet y MLP en `bfloat4_b` o `bfloat8_b` y el resto en bf16.

El modelo base resuelve tareas de generación de texto, razonamiento y código con 27.781 millones de parámetros en una arquitectura densa. Esta variante no introduce cambios en los pesos semánticos: aplica cuantización de bloque compatible con las unidades Tensix de Tenstorrent y publica los artefactos en formato safetensors junto con scripts de empaquetado (`pack_tensix.py`) y verificación (`verify_grid.py`).

Su relevancia es doble. Por un lado, demuestra que un modelo de 27B puede comprimirse a 18,8 GB en BFP4 manteniendo una divergencia KL media de 0,03097 frente a BF16. Por otro, ofrece una ruta de despliegue verificada sobre hardware alternativo a GPU, con una licencia Apache 2.0 heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con DeltaNet (modelo base Qwen3.6-27B); pesos cuantizados para Tensix |
| Parametros totales | 27.781.427.952 (27,78 B) |
| Parametros activos | no disponible (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfloat4_b (BFP4) y bfloat8_b (BFP8) en atención, DeltaNet y MLP; resto bf16 |
| Idiomas soportados | no disponible (la evaluación KL cubre inglés y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con índice `model.safetensors.index.json` y `quant4.json`) |

## Arquitectura y entrenamiento

El modelo base Qwen3.6-27B es un transformer denso que incorpora capas DeltaNet, una variante de atención lineal que reduce el coste de contexto largo. Xylolabs no reentrena el modelo: aplica cuantización de bloque en punto flotante (block floating point, BFP) sobre las matrices de atención, DeltaNet y MLP, manteniendo el resto de tensores en bf16. El formato `bfloat4_b` empaqueta bloques con exponente compartido y mantisa de 4 bits, mientras que `bfloat8_b` usa mantisa de 8 bits.

Los pesos se empaquetan en el layout `TILE_LAYOUT` de `ttnn` para su carga directa en DRAM de los dispositivos Tensix. El repositorio incluye scripts de verificación que hacen round-trip entre PyTorch y `ttnn` para comprobar la integridad de la cuantización. No se documentan datos de entrenamiento, número de tokens, composición del dataset ni procesos de RLHF/DPO en la información disponible.

## Capacidades

- Generación de texto y razonamiento de propósito general, heredados del modelo base Qwen3.6-27B.
- Generación de código, dado que la model card del modelo base se titula "Flagship-Level Coding in a 27B Dense Model".
- Procesamiento image-text-to-text según el `pipeline_tag` del repositorio (capacidad multimodal del modelo base).
- Soporte de chat mediante plantilla de conversación (`apply_chat_template`).
- Capacidades multilingües: la evaluación KL se realizó sobre inglés y coreano, lo que sugiere cobertura al menos de ambos idiomas.
- Tool calling, function calling y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo thinking, audio o visión avanzada: no disponible en la información proporcionada.

## Casos de uso

- Despliegue en aceleradores Tenstorrent: el formato BFP4 permite cargar el modelo en Wormhole o Blackhole con 18,8 GB de pesos, lo que encaja en escenarios donde no se dispone de GPU NVIDIA y se quiere evitar la dependencia de CUDA.
- Inferencia de bajo coste en producción: la variante BFP4 reduce el peso a menos de la mitad que BFP8 (18,8 GB frente a 30,96 GB) con una KL media de 0,03097, aceptable para tareas de clasificación, resumen o extracción donde pequeñas desviaciones no son críticas.
- Evaluación de hardware alternativo: sirve como banco de pruebas para medir el rendimiento de `tt-metal` y `ttnn` con modelos de 27B, útil para equipos que valoran migrar cargas de inferencia fuera de GPU.
- Generación de código asistida: el modelo base está orientado a programación de nivel "flagship", por lo que puede integrarse en asistentes de IDE o pipelines de revisión de código sobre infraestructura Tensix.
- Investigación en cuantización: los scripts `pack_tensix.py` y `verify_grid.py` permiten reproducir el proceso de empaquetado y comparar la fidelidad BFP4 frente a BFP8 con la métrica KL publicada.
- Prototipado multimodal: el `pipeline_tag` image-text-to-text sugiere uso en tareas de descripción de imágenes o VQA, siempre que el runtime de Tensix soporte las capas visuales del modelo base.
- Fine-tuning ligero o adaptación: al estar en safetensors y cargarse con `transformers`, puede servir de base para LoRA o adaptadores sobre el modelo cuantizado, aunque la cuantización de bloque limita la precisión de los gradientes.

## Benchmarks y rendimiento

| Formato | Tamano empaquetado (GB) | KL media vs BF16 | Referencia |
|---|---|---|---|
| BFP4 (`bfp4/`) | 18,788 | 0,03097 | 16.240 posiciones (WikiText-2 test + Wikipedia coreano) |
| BFP8 (`bfp8/`) | 30,963 | 0,00081 | 16.240 posiciones (WikiText-2 test + Wikipedia coreano) |

La KL se midió sobre texto plano y con plantilla de chat, con un límite de 1,5 veces la referencia Q4_K_M. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/DRAM estimada: 18,8 GB para BFP4 y 30,96 GB para BFP8 en pesos empaquetados; el runtime necesita memoria adicional para activaciones y caché KV.
- Hardware objetivo: aceleradores Tenstorrent Wormhole y Blackhole con `tt-metal` (probado con la versión v0.81.1 según la model card).
- GPU consumer: no es el objetivo del repositorio; los pesos están pensados para Tensix, aunque pueden cargarse en PyTorch con `transformers` en bf16 (requiere aproximadamente 55 GB en memoria para el modelo completo).
- Opciones de despliegue: `tt-metal` con `ttnn` y el demo `models/demos/qwen38_27b_qb2/demo/text_demo.py`; también carga vía `transformers` con `AutoModelForCausalLM` y `dtype="bfloat16"`.
- vLLM, llama.cpp, Ollama o TGI: no disponible en la información proporcionada.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.6-27B-Tenstorrent-Tensix-BFP4 | 27,78 B | no disponible | BFP4 / BFP8 | Apache 2.0 | Tenstorrent Tensix |
| Qwen/Qwen3.6-27B (base) | 27,78 B | no disponible | bf16 | Apache 2.0 | GPU / CPU |
| Qwen3.6-27B-Tenstorrent-Tensix-BFP8 (mismo repo, carpeta `bfp8/`) | 27,78 B | no disponible | BFP8 | Apache 2.0 | Tenstorrent Tensix |

No se dispone de datos de benchmarks de tareas para comparar el rendimiento frente a otras alternativas de la misma categoría.

## Limitaciones y advertencias

- La cuantización BFP4 introduce una divergencia KL media de 0,03097 frente a BF16, superior a la de BFP8 (0,00081); puede degradar tareas sensibles a la precisión numérica como matemáticas o código complejo.
- El repositorio está optimizado para hardware Tenstorrent; en GPU o CPU el rendimiento no será representativo y puede requerir conversión manual de los formatos de bloque.
- No se documentan sesgos conocidos del modelo base en la información proporcionada; al heredar los pesos de Qwen3.6-27B, arrastra los sesgos de su dataset de entrenamiento, no detallado aquí.
- Riesgo de alucinación inherente a los modelos generativos; la cuantización puede amplificarlo en contextos de baja precisión.
- Idiomas soportados no declarados formalmente; la evaluación KL solo cubre inglés y coreano, por lo que el rendimiento en castellano no está verificado.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar el archivo `NOTICE` para conocer los cambios introducidos por Xylolabs.
- La fecha de creación del repositorio (2026-11-12) y la referencia al modelo base Qwen3.6-27B (abril de 2026) deben contrastarse con la disponibilidad real del modelo base en el momento de la evaluación.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3.6-27B-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-27B
- Blog del modelo base: https://qwen.ai/blog?id=qwen3.6-27b
- Repositorio de código `tensix-bfp-gptq`: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentación de Tenstorrent: https://docs.tenstorrent.com
- Benchmarks completos: https://huggingface.co/Xylolabs/Qwen3.6-27B-Tenstorrent-Tensix-BFP4/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/Xylolabs/Qwen3.6-27B-Tenstorrent-Tensix/blob/main/LICENSE
