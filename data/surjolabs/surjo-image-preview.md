# SurjoLabs/Surjo-Image-Preview

## Resumen

Surjo-Image-Preview es un modelo de difusión texto-a-imagen de tamano muy reducido (108,27 millones de parametros) desarrollado por SurjoLabs. Se trata de un Diffusion Transformer (DiT) con arquitectura de bucles ("looped"), entrenado desde cero con rectified flow matching para generar imagenes de 256x256 pixeles. Es relevante porque demuestra que es posible obtener resultados competitivos en tareas de composicion de escenas con un presupuesto de parametros dos ordenes de magnitud inferior al de los modelos de difusion convencionales (que suelen superar los 1.000 millones).

El modelo emplea un encoder de texto congelado (LiquidAI/LFM2.5-Encoder-230M, 1024 dimensiones, 128 tokens) y un VAE derivado del decodificador pequeno de FLUX.2. Los pesos publicados son el artefacto EMA del entrenamiento, lo que segun el autor corresponde a la mejor calidad equivalente. La licencia Apache 2.0 y su reducido tamano lo convierten en una opcion atractiva para experimentacion, prototipado rapido y despliegue en hardware modesto.

Se presenta como una "preview" de una version completa futura (Surjo-Image) que incluira mas datos y una arquitectura refinada. El modelo esta pensado exclusivamente para generacion de imagen a partir de texto en ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT con bucles (looped latent DiT), flow matching rectificado |
| Parametros totales | 108.270.400 (108,3 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 128 tokens de texto (encoder congelado) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, bf16/fp16 en inferencia) |
| Idiomas soportados | ingles (segun model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (custom code, requiere `trust_remote_code=True`) |

## Arquitectura y entrenamiento

La arquitectura es un transformer de difusion con latentes empaquetados de forma `(128, 16, 16)` (256 tokens) y resolucion de imagen de 256x256. La configuracion interna incluye `DIM` 512, `DEPTH` 18 (7 bloques pre + 4 bloques en bucle ejecutados dos veces + 7 bloques post, lo que da una profundidad efectiva de 22), 8 cabezas de 64 dimensiones con QK-RMSNorm, RoPE 2D y MLP SwiGLU. La dimension de texto es 1024 con RMSNorm y proyector, e incorpora una representacion REPA de 384 dimensiones (DINOv2-S) con schedule HASTE desactivada tras el 70% del entrenamiento. El numero de iteraciones de bucle (`LOOP_ITERS`) es 2.

El entrenamiento se realizo sobre aproximadamente 5,89 millones de filas del dataset `QLNI/FLUX-Reason-6M-flux2-latents` (latentes FLUX.2 precalculados con la primera caption de cada fila), durante 10 epocas (58,9 millones de muestras) y 57.510 pasos con batch global de 1024. Se uso AdamW (0,9/0,99, sin weight decay, clip 1.0), tasa de aprendizaje de 2e-4 a ~2e-5 con coseno y 5.000 pasos de warmup, maestros en fp32 y computo en bf16, con EMA de 0,9999. La NLL de validacion final fue 0,30116. El autor declara que el horizonte de decaimiento se excedio por la longitud del warmup, aterrizando en ~2,35e-5 en lugar de 2e-5 (calificado de cosmetico).

## Capacidades

- Generacion de imagenes a partir de descripciones textuales en ingles a 256x256 px.
- Composicion de escenas con objetos, atributos y recuento (segun evaluacion GenEval2).
- Generacion con classifier-free guidance (CFG 3.0 recomendado) y sampling en 50 pasos.
- Soporte de inferencia en bf16 (GPU sm80+) y fp16 (GPU anteriores, como T4).
- Capacidad de bucle iterativo configurable (`loop_iters=2` por defecto) y salida con deep supervision opcional (`deepsup=False`).
- No dispone de tool calling, function calling, capacidades de agente, vision de entrada, audio ni modo de razonamiento explicito.
- Multilingue: no; el encoder de texto y el entrenamiento estan orientados a ingles.

## Casos de uso

- Prototipado rapido de pipelines texto-a-imagen: gracias a sus 108 M de parametros y 0,4 GB de repo, se puede cargar y ejecutar en minutos para validar ideas antes de escalar a modelos mayores.
- Generacion de imagenes de baja resolucion para maquetas y wireframes: util en diseno de interfaces o documentos donde se necesitan placeholders visuales generados a partir de texto.
- Experimentacion academica con arquitecturas DiT con bucles: su profundidad efectiva de 22 con solo 18 bloques fisicos y su receta de flow matching lo hacen idoneo para estudiar el efecto del looping en difusion.
- Despliegue en hardware de gama baja: al caber en GPUs consumer e incluso en entornos con poca VRAM, sirve para demos locales o entornos educativos sin acceso a clusters.
- Generacion de datos sinteticos a pequena escala: para aumentar datasets de vision en tareas donde la resolucion de 256 px es suficiente (clasificacion, deteccion de objetos simple).
- Evaluacion comparativa de encoders de texto congelados: al usar LFM2.5-Encoder-230M, permite estudiar como afecta un encoder pequeno a la calidad de generacion frente a alternativas mayores.
- Pruebas de integracion en pipelines de difusion personalizados: su naturaleza de codigo custom (`trust_remote_code=True`) lo hace util para desarrolladores que quieran adaptar el sampler o el scheduler.

## Benchmarks y rendimiento

Evaluacion GenEval2 (Kamath et al., 2025): 800 prompts, Soft-TIFA con Qwen3-VL-8B-Instruct, 1 imagen por prompt, 256 px, 50 pasos, CFG 3.0, semilla 42. La metrica principal es Soft-TIFA GM.

| Metrica | Surjo-Image-Preview | Supra2-IMG |
|---|---|---|
| Soft-TIFA GM | 8,07 | 6,80 |
| Soft-TIFA AM | 42,30 | 36,38 |
| object | 61,03 | 46,77 |
| attribute | 45,80 | 43,56 |
| count | 22,30 | 22,14 |
| position | 28,91 | 31,07 |
| verb | 2,03 | 1,51 |

El modelo supera a Supra2-IMG en objetos, atributos, recuento y verbos, pero cede en posicion. Ambos modelos tienen un rendimiento muy bajo en verbos (~2%) y dificultades notables en recuento (~22%), que el autor atribuye a limitaciones propias de modelos pequenos y no a una brecha entre ambos.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo (108 M de parametros) ocupa aproximadamente 0,2 GB en bf16/fp16; sumando encoder de texto (230 M) y VAE, el total ronda 1-2 GB en bf16, por lo que cabe holgadamente en cualquier GPU consumer moderna.
- GPU recomendadas: cualquier GPU con soporte CUDA; el autor menciona explicitamente T4 (fp16) y GPUs sm80+ (A100, H100, RTX 30xx/40xx) para bf16.
- Cabe en GPU consumer: si, incluidas GTX 16xx (fp16), RTX 20xx, 30xx y 40xx.
- Opciones de despliegue: el ejemplo oficial usa `diffusers` 0.39.0 y `transformers` 5.13.1 con `trust_remote_code=True`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (son herramientas orientadas a LLM, no a difusion).
- Latencia y throughput: no disponible en la informacion proporcionada. El sampler recomendado es de 50 pasos con CFG 3.0, lo que implica 100 evaluaciones del modelo por imagen (dos por paso por el CFG).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto texto | Resolucion | Licencia | Soft-TIFA GM |
|---|---|---|---|---|---|
| Surjo-Image-Preview | 108,3 M | 128 tokens | 256x256 | Apache 2.0 | 8,07 |
| Supra2-IMG | no disponible | no disponible | no disponible | no disponible | 6,80 |
| Modelos de difusion tipicos (p. ej. SD/SDXL) | >1.000 M | 77 tokens | 512-1024 | varias | no disponible |

La comparativa directa con Supra2-IMG es la unica publicada por el autor. Frente a modelos de difusion convencionales, Surjo-Image-Preview es entre uno y dos ordenes de magnitud mas pequeno, lo que se traduce en menor resolucion de salida y menor calidad en composiciones complejas. No se dispone de datos de benchmarks frente a SDXL, SD 1.5 u otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Resolucion limitada a 256x256 px, insuficiente para muchos casos de produccion que requieren 512 px o mas.
- Rendimiento muy bajo en verbos (~2% en Soft-TIFA) y en recuento (~22%), lo que limita la generacion de acciones y cantidades precisas.
- Posicionamiento de objetos inferior a Supra2-IMG (28,91 frente a 31,07), por lo que las composiciones espaciales pueden ser imprecisas.
- Solo soporta ingles; no se documentan capacidades multilingues.
- Requiere `trust_remote_code=True` y versiones muy concretas de `transformers` (5.13.1) y `diffusers` (0.39.0), lo que puede generar problemas de compatibilidad en entornos con otras versiones.
- Es una version "preview"; el autor anuncia pesos finales y una version completa (Surjo-Image) con mas datos y arquitectura refinada, por lo que la API y el comportamiento pueden cambiar.
- Riesgo de alucinacion visual: como todo modelo generativo, puede producir imagenes incoherentes con el prompt, especialmente en escenas con multiples objetos o relaciones espaciales.
- Sesgos: no se documentan sesgos especificos, pero al entrenarse sobre un dataset derivado de FLUX-Reason-6M puede heredar sesgos de ese corpus.
- Licencia Apache 2.0 permite uso comercial, pero al depender de componentes de terceros (encoder LiquidAI y VAE FLUX.2) conviene revisar las licencias de esos componentes por separado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SurjoLabs/Surjo-Image-Preview
- Dataset de entrenamiento: https://huggingface.co/datasets/QLNI/FLUX-Reason-6M-flux2-latents
- Encoder de texto: https://huggingface.co/LiquidAI/LFM2.5-Encoder-230M
- VAE: https://huggingface.co/SurjoLabs/FLUX.2-small-decoder-vae
- Paper GenEval2 (Kamath et al., 2025): https://arxiv.org/abs/2512.16853
- Referencias adicionales citadas en los tags: https://arxiv.org/abs/2606.11289, https://arxiv.org/abs/2609.40305, https://arxiv.org/abs/2603.09078
