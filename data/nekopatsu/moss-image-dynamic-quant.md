# NekoPatsu/MOSS-Image-Dynamic-Quant

## Resumen

MOSS-Image-Dynamic-Quant es una familia de cuantizaciones de precisión mixta calibradas por activaciones para el modelo de generación de imágenes MOSS-Image-Base, desarrollado por OpenMOSS-Team. El autor de esta conversión es NekoPatsu, que publica tres niveles de compresión (`int-quality`, `int-fast` e `int-compact`) diseñados para ejecutarse en GPUs de consumo con ComfyUI o SD WebUI Forge-Neo.

El modelo base tiene 5,08B parámetros y ocupa 9,47 GiB en BF16 nativo. Las cuantizaciones aplican ConvRot-256 (rotación de Hadamard), GPTQ calibrado en BF16 y una asignación de precisión guiada por la sensibilidad `Δv_cfg` calculada con SDPA exacto de extremo a extremo, manteniendo el `text_embedder` en BF16 para preservar la tipografía en chino e inglés.

La relevancia actual reside en que permite ejecutar un modelo de texto-a-imagen de 5B parámetros en GPUs de 6 a 12 GB de VRAM con pérdidas de fidelidad medidas (PSNR de 26,49 dB en el tier de calidad frente a BF16), sin necesidad de plugins adicionales ni de `bitsandbytes`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de difusion texto-a-imagen, DiT segun la model card) |
| Parametros totales | 5,08B (modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 RTN ConvRot, W8A8 (SafeD008 GPTQ), W6A8 (g=64), W4A8 (g=32), W4A4; BF16 para capas sensibles |
| Idiomas soportados | no disponible (la model card menciona tipografia en chino e ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (layouts nativos de `comfy-kitchen`) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base MOSS-Image-Base ni sobre su proceso de entrenamiento (tokens, composicion del dataset, RLHF/DPO). La model card del cuantizado unicamente indica que el pipeline es `text-to-image`, que el modelo base tiene 5,08B parametros y 9,47 GiB en BF16, y que emplea un text encoder externo (Qwen3.5 en versiones de 9B o 2B) junto con `flux2-vae.safetensors` como VAE.

La innovacion tecnica de esta publicacion es el metodo de cuantizacion: ConvRot-256 con rotacion de Hadamard para reducir valores atipicos, GPTQ calibrado en BF16 (esquema SafeD008), y una asignacion de precision por capa basada en la sensibilidad `Δv_cfg` medida con atencion SDPA exacta. Los tiers preservan en BF16 las 42 salidas de atencion (`o`) y parte de las proyecciones `qkv`, mientras que las capas `ffn_down` se mantienen en `situ INT8` fusionado. El `text_embedder` permanece siempre en BF16 puro.

## Capacidades

- Generacion de imagenes texto-a-imagen a 1024x1024 con 32 pasos Euler, CFG 4.0 y Shift 5.0.
- Renderizado de tipografia en chino e ingles gracias al `text_embedder` en BF16.
- Tres niveles de compromiso fidelidad/VRAM: `int-quality` (64,66% del tamano BF16), `int-fast` (49,79%) e `int-compact` (34,56%).
- Compatibilidad con LoRA mediante parcheo on-the-fly en FP16.
- Integracion con ComfyUI (`comfy-kitchen >= 0.2.43`) y SD WebUI Forge-Neo.
- Soporte de text encoders companeros de 9B y 2B para ajustar el presupuesto de VRAM.
- No se mencionan capacidades de tool calling, agentes, vision de entrada ni modo thinking.

## Casos de uso

- Generacion de imagenes en GPUs de 8 GB: el combo `int-compact` (3,27 GiB) con el text encoder de 2B (2,12 GiB) y el VAE (0,16 GiB) suma 5,55 GiB, permitiendo mantener los tres modelos residentes en VRAM simultaneamente.
- Flujos de trabajo en ComfyUI para ilustracion y posters: el tier `int-quality` alcanza 26,49 dB de PSNR frente a BF16 con 24,91 s por imagen en una RTX 4070, adecuado para produccion semi-automatica con revisión humana.
- Despliegue en estaciones de trabajo de 12 GB: la combinacion `int-quality` + text encoder 9B `int-fast` (12,51 GiB totales) ofrece swap automatico TE↔DiT de ~1,5 s con muestreo a velocidad completa sin offload del DiT.
- Prototipado rapido de prompts: el tier `int-fast` reduce el tiempo de muestreo a 21,32 s (2,40x respecto a BF16) con 20,71 dB de PSNR, util para iterar sobre descripciones antes de renderizar la version final.
- Fine-tuning ligero con LoRA: el parcheo FP16 on-the-fly permite adaptar el modelo a estilos concretos sin fusionar pesos cuantizados, manteniendo la compatibilidad con los kernels INT8/INT4.
- Generacion de material grafico con texto en chino e ingles: el `text_embedder` en BF16 preserva la legibilidad tipografica, segun la model card 10/10 prompts con texto nitido en el tier `int-compact`.
- Evaluacion comparativa de metodos de cuantizacion: los datos de PSNR en 20 semillas (10 vistas y 10 no vistas) permiten reproducir y comparar esquemas GPTQ frente a RTN ConvRot INT8.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (1024x1024, 32 pasos Euler, CFG 4.0, Shift 5.0, 20 prompts: 10 vistos y 10 estrictamente no vistos, frente a BF16 nativo con SageAttention 2):

| Variante | Tamano (% BF16) | Tiempo 32 pasos (RTX 4070) | VRAM pico | PSNR 20 semillas (vistos / no vistos) | Std / Min | Latent Cos |
|---|---|---|---|---|---|---|
| BF16 nativo (referencia) | 9,467 GiB (100%) | 51,07 s (1,00x) | ~10,4 GB | infinito | — | 1,0000 |
| INT8 ConvRot oficial (RTN) | 5,042 GiB (53,26%) | 27,64 s (1,85x) | ~5,4 GB | 24,18 dB (23,81 / 24,55) | 3,81 / 15,30 | 0,9578 |
| `int-quality` | 6,122 GiB (64,66%) | 24,91 s (2,05x) | 6,39 GiB | 26,49 dB (26,92 / 26,06) | 3,58 / 18,72 | 0,9762 |
| `int-fast` | 4,714 GiB (49,79%) | 21,32 s (2,40x) | 5,01 GiB | 20,71 dB (20,34 / 21,07) | 3,53 / 14,28 | 0,9228 |
| `int-compact` | 3,271 GiB (34,56%) | 31,24 s (1,63x) | 3,66 GiB | 18,36 dB (17,72 / 19,00) | 4,37 / 6,23 | 0,8734 |

Notas del autor: en `int-compact`, el valor minimo de 6,23 dB procede de un desplazamiento benigno de 10 grados en un poster minimalista; excluyendo dos cambios de layout, las 18 escenas restantes promedian 19,47 dB sin texto corrupto ni deformacion facial.

## Requisitos de hardware

- GPU NVIDIA con CUDA (series RTX 20/30/40 recomendadas); los kernels INT8/INT4 requieren Tensor Cores.
- VRAM pico del DiT por tier: 6,39 GiB (`int-quality`), 5,01 GiB (`int-fast`), 3,66 GiB (`int-compact`).
- Combinaciones recomendadas segun la model card:
  - 12 GB: `int-quality` + text encoder 9B `int-fast` (12,51 GiB) con swap TE↔DiT; o `int-fast` + 9B `int-compact` (9,00 GiB) 100% residente; o `int-quality` + 2B `int-quality` (8,40 GiB) 100% residente.
  - 8 GB: `int-compact` + 2B `int-quality` (5,55 GiB) con los tres modelos en VRAM.
  - 6 GB: `int-compact` + 2B `int-quality` con swap del text encoder.
- Software: ComfyUI o SD WebUI Forge-Neo con `comfy-kitchen >= 0.2.43`.
- Cargar con `weight_dtype = default` (no forzar `fp8` ni `fp16`).
- Latencia y throughput: 24,91 s/imagen (`int-quality`), 21,32 s/imagen (`int-fast`) y 31,24 s/imagen (`int-compact`) a 1024x1024 y 32 pasos en una RTX 4070.
- No se mencionan vLLM, llama.cpp, Ollama ni TGI, ya que el modelo es de difusion y no de lenguaje.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MOSS-Image-Dynamic-Quant (`int-quality`) | 5,08B (6,12 GiB) | no disponible | 26,49 dB PSNR vs BF16; 24,91 s/img en RTX 4070 | Apache 2.0 | Hugging Face |
| MOSS-Image-Base (BF16) | 5,08B (9,47 GiB) | no disponible | Referencia; 51,07 s/img en RTX 4070 | Apache 2.0 | Hugging Face |
| INT8 ConvRot oficial (RTN) | 5,08B (5,04 GiB) | no disponible | 24,18 dB PSNR; 27,64 s/img en RTX 4070 | Apache 2.0 | Hugging Face |
| Anima DiT Trilogy (NekoPatsu) | no disponible | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de benchmarks frente a otros modelos de difusion de tamano similar (por ejemplo, Flux o SD3) en la informacion proporcionada.

## Limitaciones y advertencias

- Solo se ha evaluado en una RTX 4070 con 20 prompts; no hay datos publicados de rendimiento en otras GPUs ni en otras resoluciones.
- El tier `int-compact` muestra un minimo de PSNR de 6,23 dB en un caso concreto (poster minimalista con inclinacion de 10 grados), lo que indica sensibilidad a composiciones graficas muy limpias.
- El tier `int-fast` baja a 20,71 dB de PSNR, con posible perdida de fidelidad perceptible en comparacion con `int-quality`.
- Los kernels INT8/INT4 requieren CUDA y GPU NVIDIA; no hay soporte documentado para CPU, AMD ni Apple Silicon.
- Es necesario `comfy-kitchen >= 0.2.43`; versiones anteriores pueden no cargar los layouts nativos.
- No se recomienda fusionar LoRA en los pesos cuantizados; debe usarse parcheo on-the-fly en FP16.
- El modelo depende de un text encoder externo (Qwen3.5 9B o 2B) y de `flux2-vae.safetensors`, que deben descargarse por separado y suman al presupuesto de VRAM.
- No hay informacion sobre sesgos, alucinaciones ni limitaciones de idioma del modelo base en la informacion proporcionada.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el tamano del repo figura como 0,0 GB, lo que sugiere que los pesos pueden no estar publicados o el repositorio es reciente.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y los text encoders companeros deben verificarse individualmente.

## Enlaces

- Hugging Face: https://huggingface.co/NekoPatsu/MOSS-Image-Dynamic-Quant
- Modelo base: https://huggingface.co/OpenMOSS-Team/MOSS-Image-Base
- Text encoder 9B: https://huggingface.co/NekoPatsu/Qwen3.5-9B-TextEncoder
- Text encoder 2B: https://huggingface.co/NekoPatsu/MOSS-Qwen3.5-2B-TextEncoder
- Anima DiT Trilogy: https://huggingface.co/NekoPatsu/Anima-Dynamic-Quant-ComfyUI
- Anima 4B TE: https://huggingface.co/NekoPatsu/Anima-Qwen3-4B-TextEncoder
- Resultado de busqueda web sin relacion con el modelo: https://homeyas.com/how-to-clean-a-portable-dishwasher/
