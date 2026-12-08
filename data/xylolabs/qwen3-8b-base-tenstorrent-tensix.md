# Xylolabs/Qwen3-8B-Base-Tenstorrent-Tensix

## Resumen

Qwen3-8B-Base-Tenstorrent-Tensix es una versión cuantizada del modelo base Qwen3-8B-Base de Alibaba Qwen, adaptada específicamente para su ejecución sobre aceleradores Tenstorrent Tensix (NPUs). El trabajo lo publica Xylolabs, que aplica su propio esquema de cuantización de bloque en coma flotante (block floating point, BFP) denominado tensix-bfp-gptq, con dos variantes: BFP4 y BFP8. El modelo base subyacente es un transformer denso de 8 mil millones de parámetros, preentrenado sobre 36 billones de tokens en 119 idiomas, y esta versión conserva únicamente la capacidad de continuación de texto, sin ajuste por instrucciones.

La relevancia de esta ficha es doble. Por un lado, demuestra un flujo de despliegue de un LLM de 8B en hardware alternativo a GPU (NPUs Tensix de Tenstorrent), con pesos empaquetados en formatos nativos bfloat8_b y bfloat4_b y utilidades de verificación incluidas. Por otro, cuantifica el coste de esa compresión: la variante BFP8 ocupa 9,87 GB empaquetados y presenta una divergencia media KL de 0,00161 frente a BF16, mientras que BFP4 baja a 6,397 GB con una KL de 0,04163. Es, por tanto, un artefacto orientado a ingeniería de inferencia más que a evaluación de capacidades nuevas.

Conviene subrayar que no se trata de un modelo afinado ni de un modelo con modo de razonamiento activable: es el checkpoint base de Qwen3-8B, cuyo tokenizador mantiene la plantilla de chat heredada pero que no ha recibido alineamiento por instrucciones. Su uso previsto es la experimentación con cuantización BFP y el despliegue en silicio Tenstorrent, no la conversación directa en producción sin un ajuste posterior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3), pesos cuantizados en block floating point (BFP) para Tenstorrent Tensix |
| Parametros totales | 8 mil millones (modelo base Qwen3-8B-Base) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Qwen3 soporta contexto largo, pero la cifra no se detalla en esta ficha) |
| Tipos de cuantizacion | BFP4 (bfloat4_b en atención y MLP, resto bf16) y BFP8 (bfloat8_b en atención y MLP, resto bf16) |
| Idiomas soportados | No disponible (el modelo base se preentrena en 119 idiomas, pero esta ficha no enumera los soportados tras la cuantizacion) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con empaquetado BFP, mas scripts pack_tensix.py y verify_grid.py; indice model.safetensors.index.json y metadatos quant4.json |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de la generación Qwen3, preentrenado sobre 36 billones de tokens en 119 idiomas, con una mezcla de datos que incluye código, STEM, razonamiento y libros. Esta versión no reentrena ni afina el modelo: parte del checkpoint Qwen/Qwen3-8B-Base y aplica cuantización post-entrenamiento con el esquema tensix-bfp-gptq de Xylolabs. La cuantización afecta a las matrices de atención y de las capas MLP, que pasan a bfloat4_b o bfloat8_b según la carpeta, mientras el resto de tensores permanece en bf16.

La innovación técnica está en el empaquetado BFP para Tensix: los pesos se reorganizan con transposición y contigüidad para encajar en el layout TILE_LAYOUT de ttnn, y se incluyen utilidades para empaquetar una matriz y verificar el round-trip (pack_tensix.py y verify_grid.py). La evaluación de fidelidad se mide como divergencia KL media frente a BF16 sobre 8.184 posiciones de texto inglés y coreano (WikiText-2 test y Wikipedia en coreano), lo que da una métrica objetiva del daño de cuantización. No se documenta en la información disponible ningún proceso de RLHF, DPO o ajuste por instrucciones sobre esta variante.

## Capacidades

- Generación y continuación de texto en modo pretrained: el modelo completa secuencias, no sigue instrucciones de sistema ni de usuario de forma fiable.
- Razonamiento y conocimiento general heredados del modelo base Qwen3-8B-Base (sin garantía de alineamiento).
- Generación de código y matemáticas a nivel de modelo base, sin modo de razonamiento activable.
- Multilingüismo heredado del preentrenamiento en 119 idiomas del modelo base, aunque la ficha no enumera idiomas concretos.
- No incluye soporte documentado de tool calling ni function calling en esta variante.
- No incluye soporte documentado de agentes ni razonamiento multi-paso orquestado.
- No incluye visión ni audio: es un modelo de texto.
- Despliegue nativo en NPUs Tenstorrent Tensix mediante tt-metal v0.81.1, ttnn y tt-transformers, con configuraciones de precisión por capa (ff1_3, ff2, wqkv, wo, kv_cache).

## Casos de uso

- Evaluación de cuantización BFP en hardware Tenstorrent: cargar las carpetas bfp4 y bfp8, medir la divergencia KL frente a BF16 con las 8.184 posiciones incluidas y decidir qué formato usar según el presupuesto de memoria y la tolerancia de calidad.
- Despliegue de inferencia en NPUs Tensix: usar tt-transformers con tt-metal v0.81.1 y la configuración de precisión por capa para servir generación de texto en batch-1 sobre silicio Tenstorrent, evitando depender de GPU.
- Prototipado de pipelines de generación de texto en entornos con aceleradores alternativos: el modelo completa texto de forma determinista y sirve para validar el stack ttnn antes de invertir en un modelo afinado.
- Base para un ajuste posterior por instrucciones: al ser un checkpoint base con licencia Apache 2.0, se puede partir de él para un SFT/DPO propio y luego recuantizar con el mismo esquema BFP.
- Investigación en compresión de modelos: comparar el impacto de bfloat4_b frente a bfloat8_b en atención y MLP usando los scripts de empaquetado y verificación incluidos.
- Validación de integridad de pesos en pipelines de CI: ejecutar pack_tensix.py y verify_grid.py con --device para comprobar el round-trip de las matrices empaquetadas antes de desplegar.
- Generación de texto en inglés y coreano para pruebas de calidad multilingüe, dado que la métrica KL se midió sobre esos dos idiomas.

## Benchmarks y rendimiento

Los datos disponibles son métricas de fidelidad de cuantización, no benchmarks de tareas (MMLU, HumanEval, GSM8K no se reportan en la información proporcionada).

| Variante | Formato | Tamano empaquetado (GB) | KL media vs BF16 |
|---|---|---|---|
| Xylolabs BFP4 | Atención y MLP bfloat4_b; resto bf16 | 6,397 | 0,04163 |
| Xylolabs BFP8 | Atención y MLP bfloat8_b; resto bf16 | 9,870 | 0,00161 |

La KL se calcula sobre 8.184 posiciones de texto inglés y coreano (WikiText-2 test y Wikipedia en coreano), en texto plano. No se han publicado resultados de benchmarks de tareas en la información disponible.

## Requisitos de hardware

- VRAM/DRAM estimada: BFP4 requiere unos 6,4 GB empaquetados y BFP8 unos 9,9 GB; el repo completo ocupa 30,3 GB porque incluye ambas variantes.
- Hardware objetivo: NPUs Tenstorrent Tensix, con tt-metal v0.81.1 y ttnn; no está pensado para GPU convencional, aunque los pesos pueden cargarse en transformers con dtype bfloat16 y device_map auto para inspección.
- GPU de consumo: no es el objetivo; la carga en transformers con bf16 requeriría del orden de 16 GB, por lo que encajaría en tarjetas de 24 GB o más, pero sin las ventajas de la cuantización BFP nativa.
- Opciones de despliegue: tt-transformers sobre tt-metal v0.81.1 (con --use_hf_rope), y carga en transformers para verificación; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para estos pesos empaquetados.
- Latencia y throughput: no disponibles en la información proporcionada; el demo de rendimiento se ejecuta en batch-1.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-8B-Base-Tenstorrent-Tensix | 8B | No disponible | BFP4 / BFP8 para Tensix | Apache 2.0 | Hugging Face, 184 descargas |
| Qwen/Qwen3-8B-Base | 8B | No disponible en esta ficha | BF16 original | Apache 2.0 | Hugging Face (modelo base) |
| Otras cuantizaciones de Qwen3-8B (GPTQ, AWQ, GGUF) | 8B | No disponible | 4/8 bits estándar | Apache 2.0 (heredada) | Hugging Face |

La comparación relevante es frente al checkpoint base sin cuantizar y frente a esquemas de cuantización estándar para GPU; esta variante se diferencia por su formato BFP nativo de Tensix y por publicar la KL frente a BF16, algo que muchas cuantizaciones no reportan. No se dispone de datos de benchmarks de tareas para comparar rendimiento cualitativo.

## Limitaciones y advertencias

- Es un modelo pretrained: no está ajustado por instrucciones y no debe usarse como asistente conversacional sin un SFT previo.
- La cuantización BFP4 introduce una divergencia KL media de 0,04163 frente a BF16, notablemente mayor que la de BFP8 (0,00161); puede degradar tareas sensibles a precisión.
- La evaluación de fidelidad se limita a inglés y coreano sobre 8.184 posiciones; el comportamiento en otros idiomas no está medido.
- Riesgo de alucinación y sesgos heredados del corpus de preentrenamiento de Qwen3, sin mitigaciones adicionales en esta variante.
- Dependencia fuerte del stack Tenstorrent: requiere tt-metal v0.81.1 y configuraciones de precisión específicas; no es portable a GPU sin conversión.
- La licencia Apache 2.0 permite uso comercial, pero se debe conservar el aviso NOTICE con los cambios realizados por Xylolabs.
- No se documentan garantías de soporte ni mantenimiento por parte de Xylolabs más allá de las actualizaciones de la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-8B-Base-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B-Base
- Repositorio de código tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentación de Tenstorrent: https://docs.tenstorrent.com
- Repositorio tt-metal: https://github.com/tenstorrent/tt-metal
- Benchmarks completos: BENCHMARKS.md en el repositorio del modelo
- Paper de referencia (arXiv:2505.09388): https://arxiv.org/abs/2505.09388
