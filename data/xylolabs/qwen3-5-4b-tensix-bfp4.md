# Xylolabs/Qwen3.5-4B-Tensix-BFP4

## Resumen

Xylolabs/Qwen3.5-4B-Tensix-BFP4 es una cuantización del modelo multimodal Qwen/Qwen3.5-4B, publicada por Xylolabs y orientada específicamente a las NPU Tensix de Tenstorrent (arquitecturas Wormhole y Blackhole). El modelo base, desarrollado por el equipo Qwen, es un transformer multimodal de tipo image-text-to-text con arquitectura híbrida que combina atención y capas DeltaNet, tal como se deduce de los módulos cuantizados que aparecen en la model card. El repositorio contiene los pesos en formato block floating point (bfloat4_b y bfloat8_b) empaquetados en tiles de Tensix, listos para cargarse mediante ttnn y tt-metal.

La relevancia de esta ficha radica en que no se trata de una cuantización genérica para GPU, sino de un artefacto de despliegue para hardware de inferencia alternativo. Xylolabs publica dos niveles de precisión (BFP4 y BFP8) con métricas de divergencia KL frente a BF16, lo que permite evaluar la pérdida de calidad de forma objetiva antes de desplegar en producción sobre aceleradores Tensix. El repositorio incluye además scripts de empaquetado y verificación, y una integración documentada con la demo de tt-metal para el modelo qwen36.

El modelo pesa 5.295.564.288 parámetros reales según los safetensors, con un repositorio total de 24,8 GB que alberga las cuatro variantes (bfp4, bfp4-packed, bfp8, bfp8-packed). La licencia es Apache 2.0, heredada del modelo base, lo que facilita su uso comercial con las obligaciones habituales de atribución.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con capas de atención y DeltaNet; cuantización block floating point para Tensix |
| Parametros totales | 5.295.564.288 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantizacion | bfloat4_b (BFP4) y bfloat8_b (BFP8); resto de tensores en bf16/float32 |
| Idiomas soportados | no disponible (la evaluación KL usa inglés y coreano, pero no se declara lista oficial de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors; variantes empaquetadas como tiles de Tensix (bfp4-packed, bfp8-packed) |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-4B es un transformer multimodal que procesa imagen y texto, según el pipeline image-text-to-text declarado. La model card de la cuantización menciona explícitamente módulos de atención, DeltaNet y MLP como los bloques cuantizados, lo que confirma una arquitectura híbrida que combina mecanismos de atención con capas DeltaNet (una variante de atención lineal recurrente). No se proporcionan detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en la información disponible.

La innovación técnica de este artefacto no está en el entrenamiento sino en la cuantización: Xylolabs aplica block floating point con formatos bfloat4_b y bfloat8_b sobre atención, DeltaNet y MLP, dejando el resto de tensores en bf16 o float32. El repositorio incluye cuatro carpetas: bfp4 (3,281 GB empaquetados, KL media de 0,04447 frente a BF16), bfp4-packed (5,474 GB, mismos valores), bfp8 (5,065 GB, KL media de 0,00084) y bfp8-packed (7,258 GB, mismos valores). Las variantes packed almacenan los pesos como bytes de tiles de Tensix y se cargan con tensix-runner 1cd8d64 o posterior. La evaluación KL cubre 16.312 posiciones de texto en inglés y coreano (WikiText-2 test y Wikipedia en coreano), en texto plano y con la plantilla de chat, con un límite de KL media de 1,5 veces la referencia Q4_K_M.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno mediante plantilla de chat.
- Procesamiento multimodal de imagen y texto (pipeline image-text-to-text).
- Cuantización optimizada para inferencia en NPU Tensix de Tenstorrent (Wormhole y Blackhole).
- Carga directa en transformers con dtype bfloat16 y device_map auto para validación en CPU/GPU.
- Despliegue nativo en tt-metal mediante ttnn, con conversión a TILE_LAYOUT y memoria DRAM.
- Soporte de empaquetado y verificación tensor a tensor con pack_tensix.py y verify_grid.py.
- Evaluación de calidad de cuantización mediante divergencia KL frente a BF16 en inglés y coreano.
- No se documentan en la información disponible capacidades de tool calling, agentes, audio ni modo thinking explícito.

## Casos de uso

- Despliegue en aceleradores Tenstorrent: el modelo está diseñado para cargarse en NPU Wormhole y Blackhole mediante ttnn, lo que permite ejecutar un modelo multimodal de 5,3 mil millones de parámetros en hardware de inferencia de bajo consumo energético sin depender de GPU NVIDIA.
- Validación de calidad de cuantización: el equipo puede reproducir la métrica KL frente a BF16 sobre WikiText-2 y Wikipedia coreana para decidir entre BFP4 (3,281 GB, KL 0,04447) y BFP8 (5,065 GB, KL 0,00084) según el presupuesto de memoria y la tolerancia a la pérdida de precisión.
- Investigación en formatos block floating point: los scripts pack_tensix.py y verify_grid.py permiten empaquetar matrices individuales, verificar la identidad tensor a tensor y estudiar el impacto del formato bfloat4_b en capas de atención, DeltaNet y MLP por separado.
- Prototipado multimodal en entornos Tensix: con la demo de tt-metal (models/demos/blackhole/qwen36/demo/text_demo.py) se puede ejecutar el modelo con plantilla de chat y comparar el comportamiento en texto e imagen dentro del ecosistema tt-forge.
- Benchmarking de hardware alternativo: la carpeta BENCHMARKS.md y las métricas KL permiten comparar el rendimiento de Tensix frente a cuantizaciones Q4_K_M en GPU, aportando datos objetivos para decisiones de infraestructura.
- Integración en pipelines de investigación con transformers: la carga estándar con AutoModelForCausalLM y dtype bfloat16 permite validar los pesos en GPU antes de trasladarlos a la NPU, facilitando la depuración y la comparación con el modelo base sin cuantizar.

## Benchmarks y rendimiento

| Variante | Tamano empaquetado (GB) | KL media frente a BF16 |
|---|---|---|
| Xylolabs BFP4 (bfp4/) | 3,281 | 0,04447 |
| Xylolabs BFP4 packed (bfp4-packed/) | 5,474 | 0,04447 |
| Xylolabs BFP8 (bfp8/) | 5,065 | 0,00084 |
| Xylolabs BFP8 packed (bfp8-packed/) | 7,258 | 0,00084 |

La evaluación KL cubre 16.312 posiciones de texto en inglés y coreano (WikiText-2 test y Wikipedia en coreano), en texto plano y con plantilla de chat, con un límite de KL media de 1,5 veces la referencia Q4_K_M. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el destino principal, que es NPU Tensix; para validación en GPU, la variante bfp4 requiere al menos unos 6-8 GB considerando pesos y activaciones, y bfp8 en torno a 10-12 GB, aunque no se proporcionan cifras oficiales.
- GPU recomendadas para validación: no disponible en la información proporcionada; la carga con transformers y dtype bfloat16 puede ejecutarse en GPU con memoria suficiente para 5,3 mil millones de parámetros.
- Hardware objetivo: NPU Tenstorrent Wormhole y Blackhole, con tt-metal v0.81.1 y ttnn.
- Opciones de despliegue: ttnn/tt-metal (nativo), tensix-runner 1cd8d64 o posterior para las variantes packed, y transformers para validación en CPU/GPU.
- Latencia y throughput estimados: no disponibles en la información proporcionada.
- Almacenamiento: repositorio completo de 24,8 GB; cada variante individual ocupa entre 3,281 GB y 7,258 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-4B-Tensix-BFP4 | 5.295.564.288 | no disponible | BFP4 / BFP8 | Apache 2.0 | Tensix (Wormhole, Blackhole) |
| Qwen/Qwen3.5-4B (base) | no disponible | no disponible | BF16 (original) | Apache 2.0 | GPU / CPU |
| Cuantizaciones Q4_K_M (referencia KL) | no disponible | no disponible | Q4_K_M | no disponible | GPU / CPU |

La comparación con alternativas de la misma categoría (cuantizaciones para GPU como Q4_K_M) solo está disponible a través de la referencia KL citada en la model card, sin cifras concretas de rendimiento en tareas. Para el modelo base Qwen3.5-4B no se dispone de especificaciones detalladas en la información proporcionada.

## Limitaciones y advertencias

- La cuantización BFP4 introduce una divergencia KL media de 0,04447 frente a BF16, superior a la de BFP8 (0,00084); para tareas sensibles a la precisión conviene evaluar BFP8 o el modelo base.
- El artefacto está optimizado para NPU Tensix; su uso en GPU o CPU requiere la ruta de validación con transformers y no aprovecha el empaquetado en tiles.
- No se declara una lista oficial de idiomas soportados; la evaluación KL solo cubre inglés y coreano, por lo que el comportamiento en castellano no está verificado en esta ficha.
- No se documentan capacidades de tool calling, agentes ni modo thinking en la información disponible; no deben asumirse.
- No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) que permitan comparar el rendimiento real frente a otras cuantizaciones.
- La licencia Apache 2.0 permite uso comercial, pero se deben mantener el aviso de licencia y el archivo NOTICE con los cambios realizados por Xylolabs.
- El repositorio tiene 24,8 GB; descargar solo la carpeta de la variante necesaria para evitar consumo innecesario de almacenamiento.
- Las variantes packed requieren tensix-runner 1cd8d64 o posterior; versiones anteriores no cargarán los tiles correctamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-4B-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Repositorio de código tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- tensix-runner: https://github.com/XylolabsInc/tensix-runner/tree/1cd8d64fb829993e939e63bf24aa222678e4f3c6
- Documentación de Tenstorrent: https://docs.tenstorrent.com
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
