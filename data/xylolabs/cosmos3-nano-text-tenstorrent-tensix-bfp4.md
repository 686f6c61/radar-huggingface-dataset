# Xylolabs/Cosmos3-Nano-Text-Tenstorrent-Tensix-BFP4

## Resumen

Cosmos3-Nano-Text-Tenstorrent-Tensix-BFP4 es una cuantización del modelo de lenguaje nvidia/Cosmos3-Nano (8.190.735.360 parámetros) realizada por Xylolabs para su ejecución sobre aceleradores Tenstorrent Tensix. El paquete contiene únicamente la torre de texto: se excluyen explícitamente el generador, el codificador de visión, el VAE de vídeo y el tokenizador de sonido del modelo original. La cuantización emplea block floating point (bfloat4_b y bfloat8_b) sobre las capas de atención y MLP, manteniendo el resto de pesos en bf16.

El interés de esta ficha es doble. Por un lado, demuestra un flujo de cuantización específico para hardware no-GPU (NPUs Tensix de Tenstorrent) mediante las pilas tt-metal, ttnn y tt-forge. Por otro, publica métricas de degradación objetivas: la divergencia KL media frente a BF16 es de 0,03028 para la variante BFP4 y de 0,00078 para BFP8, medida sobre 16.272 posiciones de texto en inglés y coreano (WikiText-2 test y Wikipedia en coreano), tanto en texto plano como con plantilla de chat.

Es relevante ahora porque el ecosistema de inferencia se está diversificando más allá de CUDA, y este tipo de artefactos permite evaluar si un modelo de ~8B puede desplegarse en NPUs con pérdida de calidad acotada y cuantificada, en lugar de estimada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base nvidia/Cosmos3-Nano; solo se distribuye la torre de texto) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | block floating point: bfloat4_b (BFP4) y bfloat8_b (BFP8) en atención y MLP; resto en bf16 |
| Idiomas soportados | no disponible en la model card (la evaluación KL cubre inglés y coreano) |
| Licencia | openmdw-1.1 |
| Formato de pesos | safetensors (con índices y ficheros de configuración de cuantización quant4.json / quant8.json) |

Datos adicionales del repositorio: tamaño total 30,3 GB; carpeta `text-bfp4/` 6,397 GB empaquetada; carpeta `text-bfp8/` 9,870 GB empaquetada; 210 descargas; 0 likes; creado el 2026-11-11 y actualizado el 2026-12-06.

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base en la documentación proporcionada: la model card de esta cuantización no describe si Cosmos3-Nano es un transformer denso, un MoE o una arquitectura híbrida, ni detalla el número de tokens de entrenamiento, la composición del dataset o si hubo fases de RLHF o DPO. Lo que sí se documenta es el proceso de cuantización posterior al entrenamiento.

El procedimiento aplicado por Xylolabs (código en el repositorio tensix-bfp-gptq) cuantiza las matrices de atención y MLP a formatos block floating point propios del hardware Tensix, dejando el resto de tensores en bf16. Se publican dos variantes con distinto compromiso tamaño/calidad y se ofrece un pipeline de verificación: `pack_tensix.py` empaqueta las matrices y `verify_grid.py` comprueba la ida y vuelta de los valores, con la opción `--device` para validar el round-trip sobre la NPU. La integración con tt-transformers requiere tt-metal v0.81.1 y el flag `--use_hf_rope`, y se documenta una configuración de precisión por capa (`precision_cfg` con ff1_3, ff2, wqkv y wo en bfp4; kv_cache en bfp8; activación mixta) junto con una configuración de fidelidad (`fidelity_cfg`) que asigna hifi2, lofi, hifi2na, hifi2fp16 y hifi4 según la fase de prefill o decode.

## Capacidades

- Generación de texto autoregresiva en modo causal, con soporte de plantilla de chat (`apply_chat_template`) y tokens especiales.
- Inferencia en precisión mixta sobre NPU Tensix mediante ttnn (bfloat4_b, bfloat8_b, TILE_LAYOUT, DRAM_MEMORY_CONFIG).
- Ejecución vía PyTorch/XLA con el plugin PJRT de Tenstorrent y compilación con `torch.compile(backend="tt")`.
- Compatibilidad con la API de transformers (`AutoModelForCausalLM`, `AutoTokenizer`) para carga en bf16 sobre GPU/CPU.
- Evaluación de calidad de cuantización mediante divergencia KL frente a BF16 en inglés y coreano.
- Capacidades del modelo base (visión, vídeo, audio, tool calling, agentes, modo thinking): no disponibles en esta distribución, ya que el codificador de visión, el VAE de vídeo y el tokenizador de sonido se han excluido del paquete.

## Casos de uso

- Despliegue de inferencia de texto en NPUs Tenstorrent: cargar `text-bfp4/` con tt-transformers sobre tt-metal v0.81.1 permite servir generación de texto en hardware Tensix sin GPU, con la configuración de precisión por capa documentada.
- Validación de cuantización en pipelines de CI: usar `pack_tensix.py` y `verify_grid.py` con `--device` para comprobar que el empaquetado block floating point reproduce los valores esperados antes de promover un artefacto a producción.
- Comparación de compromisos precisión/tamaño: elegir BFP4 (6,397 GB, KL 0,03028) o BFP8 (9,870 GB, KL 0,00078) según la tolerancia de degradación aceptada y el presupuesto de memoria de la NPU.
- Investigación en formatos block floating point: el par de variantes y las métricas KL publicadas permiten estudiar la sensibilidad por capa de un modelo de ~8B a la cuantización de 4 y 8 bits en atención y MLP.
- Servicio de texto en inglés y coreano: la evaluación KL cubre ambos idiomas, por lo que es un punto de partida razonable para aplicaciones de generación de texto en esos idiomas, sujeto a validación propia.
- Integración en prototipos con PyTorch/XLA: el ejemplo con `pjrt-plugin-tt` y `torch.compile(backend="tt")` permite incorporar el modelo en código PyTorch existente sin reescribir el grafo.
- Baseline de referencia en bf16: cargar la misma carpeta con `dtype="bfloat16"` y `device_map="auto"` en transformers sirve como referencia para medir la degradación introducida por la cuantización en un caso concreto.

## Benchmarks y rendimiento

Los únicos datos publicados son métricas de fidelidad de cuantización (divergencia KL media frente a BF16), no benchmarks de tareas:

| Variante | Formato | Tamano empaquetado (GB) | KL media vs BF16 |
|---|---|---|---|
| text-BFP4 | Atención y MLP en bfloat4_b; resto bf16 | 6,397 | 0,03028 |
| text-BFP8 | Atención y MLP en bfloat8_b; resto bf16 | 9,870 | 0,00078 |

La KL se calcula sobre 16.272 posiciones de texto en inglés y coreano (WikiText-2 test y Wikipedia en coreano), en texto plano y con plantilla de chat. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la información disponible, ni cifras de latencia o throughput.

## Requisitos de hardware

- VRAM/DRAM estimada: 6,397 GB para la variante BFP4 empaquetada y 9,870 GB para BFP8; el repositorio completo ocupa 30,3 GB.
- Hardware objetivo: NPUs Tenstorrent Tensix, con tt-metal v0.81.1 como versión mínima documentada.
- GPU: no se especifican modelos recomendados. La carga en transformers con `dtype="bfloat16"` y `device_map="auto"` implica al menos ~16,4 GB en bf16 para los 8.190 millones de parámetros, además de overhead.
- GPU de consumo: no confirmado para la variante cuantizada, ya que los formatos bfloat4_b y bfloat8_b son específicos de Tensix; en GPU habría que usar los pesos en bf16 o recuantizar.
- Opciones de despliegue: tt-transformers sobre tt-metal, tt-forge con `pjrt-plugin-tt==1.4.0` y PyTorch/XLA, y transformers estándar para la carga en bf16.
- Latencia y throughput: no disponibles. La model card solo incluye una invocación de ejemplo del demo de rendimiento con batch 1 (`simple_text_demo.py -k "performance and batch-1"`), sin cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Xylolabs/Cosmos3-Nano-Text-Tenstorrent-Tensix-BFP4 (este) | 8,19 B | no disponible | openmdw-1.1 | Hugging Face, 210 descargas | Solo torre de texto, cuantizada para Tensix |
| nvidia/Cosmos3-Nano (base) | 8,19 B (torre de texto) | no disponible | openmdw-1.1 | Hugging Face | Incluye generación, visión, VAE de vídeo y audio; pesos sin cuantizar para Tensix |
| Alternativas de ~8B en formato GGUF/AWQ/GPTQ | no disponible | no disponible | no disponible | no disponible | No se han identificado en la información proporcionada |

No se dispone de datos de benchmarks de tareas que permitan una comparación de rendimiento con modelos de la misma categoría; la comparación disponible se limita a la fidelidad de cuantización frente a BF16 dentro de este mismo repositorio.

## Limitaciones y advertencias

- Solo se distribuye la torre de texto: no hay generación multimodal, visión, vídeo ni audio, pese a que el modelo base los incluye.
- Los formatos bfloat4_b y bfloat8_b son específicos de Tenstorrent Tensix; no son directamente utilizables en GPU sin recuantización o conversión a bf16.
- La variante BFP4 presenta una KL media de 0,03028 frente a BF16, tres órdenes de magnitud superior a la de BFP8 (0,00078); conviene validar la calidad en la tarea concreta antes de adoptarla.
- La evaluación de fidelidad cubre solo inglés y coreano; no hay información sobre el resto de idiomas soportados por el modelo base.
- No se publican datos de contexto máximo, sesgos, tasas de alucinación ni resultados de benchmarks de tareas.
- La licencia openmdw-1.1 se hereda del modelo base; deben revisarse sus términos para uso comercial y las obligaciones de atribución recogidas en `NOTICE`.
- El repositorio tiene 0 likes y 210 descargas, por lo que la validación comunitaria es escasa.
- La integración con tt-transformers exige una versión concreta de tt-metal (v0.81.1) y el flag `--use_hf_rope`; cambios de versión pueden romper la compatibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Cosmos3-Nano-Text-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/nvidia/Cosmos3-Nano
- Repositorio de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentación de Tenstorrent: https://docs.tenstorrent.com
- tt-metal (rama v0.81.1): https://github.com/tenstorrent/tt-metal
- Licencia OpenMDW-1.1: https://huggingface.co/Xylolabs/Cosmos3-Nano-Tenstorrent-Tensix/blob/main/LICENSE
- Benchmarks completos: BENCHMARKS.md dentro del repositorio de Hugging Face
