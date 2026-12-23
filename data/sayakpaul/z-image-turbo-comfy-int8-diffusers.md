# sayakpaul/Z-Image-Turbo-Comfy-INT8-Diffusers

## Resumen

Z-Image-Turbo-Comfy-INT8-Diffusers es una version cuantizada a INT8 del transformer de Z-Image-Turbo, un modelo de generacion de imagenes texto-a-imagen desarrollado originalmente por Tongyi-MAI (equipo de Alibaba). Esta variante, publicada por sayakpaul, mantiene los nombres de parametros de Diffusers y utiliza la herramienta Comfy Kitchen para aplicar cuantizacion INT8 con rotacion (ConvRot) al transformer, reduciendo el uso de memoria GPU a costa de un ligero incremento en la latencia.

El modelo resuelve el problema del alto consumo de VRAM en la inferencia de modelos de difusion de alta resolucion (1024x1024). Con la cuantizacion INT8, el pico de memoria GPU baja de 21,69 GiB a 15,92 GiB en una NVIDIA B200, lo que permite ejecutar el pipeline en GPUs con menos memoria. La inferencia utiliza solo 8 pasos con guidance_scale=0.0, lo que lo hace adecuado para entornos de produccion con requisitos de latencia estrictos.

Es relevante ahora porque la cuantizacion INT8 de transformers de difusion con tecnicas de rotacion (ConvRot) es una tendencia reciente para democratizar la generacion de imagenes de alta calidad en hardware consumer, manteniendo la fidelidad visual respecto al modelo original en BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion (ZImageTransformer2DModel), cuantizado a INT8 con ConvRot |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo texto-a-imagen, no LLM) |
| Tipos de cuantizacion | INT8 (Comfy Kitchen ConvRot), compute_dtype bfloat16 |
| Idiomas soportados | no disponible (prompts en texto, sin lista de idiomas publicada) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (z-image-turbo-int8.safetensors, 6.2 GB de repo) |

## Arquitectura y entrenamiento

El modelo base Z-Image-Turbo es un transformer de difusion para generacion texto-a-imagen. Esta variante cuantiza unicamente el transformer a INT8 mediante Comfy Kitchen (version >= 0.2.41), aplicando cuantizacion con rotacion (ConvRot) que preserva los nombres de parametros de Diffusers. El pipeline completo (VAE, text encoder, scheduler) se carga desde el modelo base Tongyi-MAI/Z-Image-Turbo en BF16, mientras que el transformer se carga desde el archivo safetensors cuantizado.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La innovacion tecnica destacable es la cuantizacion INT8 con rotacion aplicada a un transformer de difusion, que reduce el pico de memoria GPU un 26,6% con un incremento de latencia del 33,0% por imagen (de 0,822 s a 1,093 s en una B200). El modelo emplea decodificacion en 8 pasos con guidance_scale=0.0, lo que indica un esquema de destilacion o turbo para inferencia rapida.

## Capacidades

- Generacion de imagenes texto-a-imagen a resolucion 1024x1024 (configurable mediante height y width).
- Inferencia rapida: 8 pasos de difusion con guidance_scale=0.0.
- Compatible con el pipeline ZImagePipeline de Diffusers.
- Carga del transformer cuantizado mediante from_single_file con ComfyQuantizationConfig.
- Soporte de seeds reproducibles (generador manual con semilla fija).
- No se documentan capacidades de edicion de imagen, inpainting, vision, audio ni tool calling.

## Casos de uso

- Generacion de imagenes en produccion con VRAM limitada: el modelo reduce el pico de memoria a 15,92 GiB frente a 21,69 GiB en BF16, lo que permite desplegarlo en GPUs de 16 GB (como RTX 4080/4090 con optimizaciones) o en instancias cloud mas economicas.
- Prototipado rapido de assets visuales: con 8 pasos y aproximadamente 1 segundo por imagen en B200, es adecuado para generar variaciones de ilustraciones, iconos o fondos en pipelines de diseno iterativo.
- Generacion de imagenes en entornos de CI/CD: la carga desde un unico safetensors y la integracion con Diffusers facilitan la automatizacion de pruebas visuales o la generacion de datasets sinteticos.
- Servicios de generacion de imagenes bajo demanda: el bajo numero de pasos y la latencia de ~1 s por imagen permiten atender peticiones interactivas en aplicaciones web.
- Investigacion en cuantizacion de modelos de difusion: sirve como referencia reproducible para comparar fidelidad visual y rendimiento entre BF16 e INT8 con seeds fijas (0 y 42).
- Despliegue en infraestructura con presupuesto de memoria ajustado: la reduccion del 26,6% en memoria permite aumentar el batch size o ejecutar otros componentes en la misma GPU.

## Benchmarks y rendimiento

Datos de rendimiento publicados en la model card (NVIDIA B200, 1024x1024, 8 pasos, batch size 1, atencion nativa, sin contar carga del modelo):

| Metrica | Original (BF16) | Comfy Kitchen (INT8) | Cambio |
|---|---:|---:|---:|
| Tiempo mediano por imagen | 0,822 s | 1,093 s | +33,0% |
| Pico de memoria GPU asignada | 21,69 GiB | 15,92 GiB | -26,6% |

No se han publicado resultados de benchmarks de calidad de imagen (FID, CLIP score, etc.) en la informacion disponible. La comparacion visual se limita a imagenes de ejemplo con seeds 0 y 42.

## Requisitos de hardware

- VRAM estimada para inferencia: pico de 15,92 GiB en B200 con el pipeline completo en BF16 y transformer INT8 (frente a 21,69 GiB en BF16).
- GPU recomendadas: NVIDIA B200 (medido), GPUs con >= 16 GB de VRAM para el pipeline completo; GPUs con menos memoria requeririan cuantizacion adicional de otros componentes (VAE, text encoder).
- Cabe en consumer GPU: si, en GPUs con 16 GB o mas (RTX 4080, RTX 4090, RTX 5080) siempre que el resto del pipeline quepa en memoria.
- Opciones de despliegue: Diffusers (ZImagePipeline con ComfyQuantizationConfig), requiere comfy-kitchen >= 0.2.41, transformers y accelerate. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (son herramientas para LLMs, no para difusion).
- Latencia y throughput estimados: 1,093 s por imagen en B200 (mediana, 10 generaciones medidas tras 2 warmups); el modelo original BF16 tarda 0,822 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Z-Image-Turbo-Comfy-INT8-Diffusers | no disponible | no disponible | 1,093 s/img, 15,92 GiB pico (B200) | Apache 2.0 | Hugging Face (sayakpaul) |
| Tongyi-MAI/Z-Image-Turbo (BF16) | no disponible | no disponible | 0,822 s/img, 21,69 GiB pico (B200) | Apache 2.0 | Hugging Face (Tongyi-MAI) |

No se dispone de datos de otros modelos de difusion comparables en la informacion proporcionada. La unica comparativa directa es con el modelo base BF16, que ofrece menor latencia pero mayor consumo de memoria.

## Limitaciones y advertencias

- La cuantizacion INT8 introduce un incremento de latencia del 33,0% respecto al modelo BF16; no es adecuada si la latencia es el criterio principal.
- No se han publicado metricas objetivas de calidad de imagen (FID, CLIP, etc.) que cuantifiquen la perdida de fidelidad respecto al modelo original.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta; es una publicacion reciente sin validacion comunitaria extensa.
- Requiere versiones especificas: Diffusers desde git (0.44.0.dev0), comfy-kitchen >= 0.2.41 y PyTorch 2.12.0.dev; la compatibilidad con versiones estables puede no estar garantizada.
- No se documentan idiomas soportados para los prompts; el comportamiento multilingue no esta verificado.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y sus dependencias deben cumplir sus propias condiciones.
- Riesgo de alucinacion visual y sesgos del modelo base no evaluados en esta variante cuantizada.
- El archivo safetensors de 6.2 GB corresponde solo al transformer cuantizado; el pipeline completo requiere descargar tambien los componentes del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/sayakpaul/Z-Image-Turbo-Comfy-INT8-Diffusers
- Modelo base: https://huggingface.co/Tongyi-MAI/Z-Image-Turbo
- Repositorio Diffusers: https://github.com/huggingface/diffusers
- Comfy Kitchen: paquete pip comfy-kitchen >= 0.2.41 (sin URL de repositorio disponible en la informacion proporcionada)
