# PotatoForge/Moss-Image-SFT-Mixed-INT8-W4-Quants

## Resumen

MOSS-Image SFT Mixed INT8/W4 es un conjunto de checkpoints cuantizados de un modelo de difusion de texto a imagen. Lo publica el usuario PotatoForge en Hugging Face como derivado del modelo base Comfy-Org/MOSS-Image, adaptado para ejecutarse en ComfyUI como archivo unico safetensors.

El problema que resuelve es el coste de memoria del modelo original: las cuantizaciones reducen los pesos a combinaciones de INT8, W4A8 GPTQ (4 bits en pesos, 8 bits en activaciones) y W4A4 ConvRot, hasta un minimo de aproximadamente 3,65 GB. Esto permite inferencia en tarjetas graficas de gama consumer con 6 GB de VRAM, como la GTX 1660 Super empleada en las pruebas del autor.

Es relevante ahora porque la cuantizacion debe ser cuidadosa en modelos de difusion para no degradar la calidad visual. El autor valida la precision contra el modelo INT8 oficial y publica comparativas visuales con la misma semilla y prompt, ademas de operar con LoRAs de aceleracion de 8 pasos (DMD/turbo) para reducir iteraciones en hardware limitado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion (text-to-image), en formato single-file para ComfyUI |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no aplica a modelos de difusion) |
| Tipos de cuantizacion | INT8, W4A8 GPTQ (4-bit pesos / 8-bit activaciones), W4A4 ConvRot MSE |
| Idiomas soportados | no disponible (prompts en ingles en los ejemplos) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (single-file) |
| Tamano del repo | 11,6 GB |
| Archivos | v3: ~3,65 GB (recomendado); v1: ~3,99 GB; v2: ~3,97 GB |
| Framework de inferencia | ComfyUI con soporte W4A8 (v2/v3); v3 probado en ComfyUI 0.49.0 |

## Arquitectura y entrenamiento

Es un modelo de difusion de texto a imagen cuyo backbone es Comfy-Org/MOSS-Image SFT. El autor no proporciona detalles adicionales del entrenamiento original (numero de tokens, composicion del dataset ni uso de RLHF/DPO) en la informacion disponible; la ficha se centra en el proceso de cuantizacion.

Las innovaciones tecnicas del checkpoint son las estrategias de cuantizacion mixta, validadas frente al modelo INT8 oficial:
- **v1 (W4A4 + INT8):** 107 familias de tensores en W4A4 ConvRot MSE y 61 familias en INT8 ConvRot original.
- **v2 (W4A8 GPTQ + INT8):** 84 familias en W4A8 GPTQ (pesos 4-bit, activaciones 8-bit) y 84 familias en INT8 ConvRot.
- **v3 (W4A8 GPTQ + INT8):** igual que v2 pero con 15 capas adicionales (text refiner y timestep layers) en INT8 en lugar de BF16; es el archivo mas pequeno y visualmente muy proximo a v2 en 8 prompts de prueba.

El resto de tensores permanece sin cambios respecto al modelo base.

## Capacidades

- Generacion de imagenes a partir de prompt de texto (text-to-image).
- Ejecucion en ComfyUI mediante archivo unico safetensors en `ComfyUI/models/diffusion_models`.
- Compatibilidad con LoRAs de aceleracion: en las pruebas se usa Lodestone's 8-step DMD LoRA a fuerza 0.8 (no incluido) y una version rank 4 del LoRA turbo 8-step de kefallrain a fuerza 1.0.
- Generacion en 8 a 12 pasos con CFG 1 y scheduler Euler / Simple.
- Resoluciones de prueba: 696 × 1048, 688 × 1024 y 688 × 1040.
- Soporte de cuantizacion W4A8 (requiere version de ComfyUI con soporte W4A8 para v2 y v3).
- No hay informacion sobre tool calling, agentes, vision, audio ni capacidades multilingues explicitas.

## Casos de uso

- **Generacion de imagenes en GPU de 6 GB:** el archivo v3 (~3,65 GB) permite ejecutar text-to-image en tarjetas como la GTX 1660 Super con 32 GB de RAM de sistema, segun las pruebas del autor.
- **Flujos de trabajo de ComfyUI:** se integra como checkpoint unico en `ComfyUI/models/diffusion_models`, encajando en pipelines de nodos existentes sin pasos de conversion adicionales.
- **Generacion rapida con LoRA turbo:** combinado con LoRAs DMD/turbo de 8 pasos, reduce la latencia a 8-12 iteraciones frente a los 20-50 pasos tipicos.
- **Prototipado de prompts:** gira inferencia de bajo coste en resoluciones verticales (~700 × 1050), adecuada para pruebas iterativas de estilo y composicion.
- **Renderizado de ilustraciones y posters:** los ejemplos del autor incluyen posters, escenas de panaderia y paisajes con lago, indicando uso para contenido ilustrativo.
- **Despliegue local sin conexion:** con licencia Apache 2.0 y pesos locales, puede usarse en entornos aislados sin dependencia de APIs externas.
- **Evaluacion comparativa de cuantizaciones:** sirve como referencia para medir el impacto visual de diferentes esquemas (W4A4 vs W4A8 GPTQ) frente al INT8 completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor reporta aproximaciones cualitativas (comparativas visuales con misma semilla y prompt) y una cifra de velocidad: aproximadamente 5,7 s/it en una GTX 1660 Super con el archivo v1, en 8/12 pasos, CFG 1, Euler / Simple y 696 × 1048.

## Requisitos de hardware

- **VRAM estimada:** no disponible en detalle; el autor confirma ejecucion en GPU de 6 GB (GTX 1660 Super) con 32 GB de RAM de sistema.
- **GPU recomendadas:** no hay recomendaciones oficiales; por tamano (~3,65 GB de pesos), cabe en tarjetas de 6 GB en adelante (GTX 1660 Super, RTX 3060, RTX 4060, RTX 4090, A100, H100).
- **Consumer GPU:** si, probado en GTX 1660 Super 6 GB.
- **Opciones de despliegue:** ComfyUI (v2/v3 requieren version con soporte W4A8; v3 probado en 0.49.0). No hay informacion sobre vLLM, llama.cpp, Ollama o TGI (no aplicables a difusion single-file).
- **Latencia y throughput:** ~5,7 s/it en GTX 1660 Super (v1); no disponible para otras GPU.
- **Herramienta de cuantizacion:** PotatoForge (github.com/bakapotatolord/potatoforge-quantization).

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| PotatoForge/Moss-Image-SFT-Mixed-INT8-W4 v3 | Difusion, W4A8 GPTQ + INT8 | ~3,65 GB | Apache 2.0 | Hugging Face, ComfyUI single-file | Recomendado, probado en 6 GB |
| PotatoForge/Moss-Image-SFT-Mixed-INT8-W4 v2 | Difusion, W4A8 GPTQ + INT8 | ~3,97 GB | Apache 2.0 | Hugging Face | Requiere ComfyUI con W4A8 |
| PotatoForge/Moss-Image-SFT-Mixed-INT8-W4 v1 | Difusion, W4A4 + INT8 | ~3,99 GB | Apache 2.0 | Hugging Face | 5,7 s/it en GTX 1660 Super |
| Comfy-Org/MOSS-Image (INT8 oficial) | Difusion, INT8 | no disponible | no disponible | Hugging Face | Modelo base contra el que se valida |

No se dispone de datos de otros modelos comparables (SDXL, Flux, etc.) en la informacion proporcionada.

## Limitaciones y advertencias

- No hay documentacion sobre sesgos del modelo base ni datos de evaluacion de calidad con metricas cuantitativas.
- Riesgo de alucinacion visual inherente a modelos de difusion (elementos incongruentes en el prompt), no medido en esta ficha.
- La cuantizacion con pesos 4-bit puede introducir deterioro de calidad; el autor reporta que v3 queda muy cerca de v2, pero no se han publicado metricas objetivas.
- v2 y v3 exigen una version de ComfyUI con soporte W4A8; en versiones anteriores no cargara correctamente.
- Los LoRAs de aceleracion DMD/turbo usados en las pruebas no estan incluidos en el repositorio.
- Idiomas soportados no especificados; los prompts de ejemplo estan en ingles, por lo que el rendimiento en castellano no esta validado.
- Licencia Apache 2.0 permite uso comercial, pero no se aclara si el modelo base Comfy-Org/MOSS-Image impone condiciones adicionales; se recomienda verificar la licencia del base antes de produccion.
- El modelo es de difusion single-file y no tiene utilidad fuera de pipelines compatibles (ComfyUI u otras implementaciones equivalentes).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PotatoForge/Moss-Image-SFT-Mixed-INT8-W4-Quants
- Modelo base: https://huggingface.co/Comfy-Org/MOSS-Image
- Herramienta de cuantizacion PotatoForge: https://github.com/bakapotatolord/potatoforge-quantization
- LoRA DMD 8 steps (Lodestone): https://huggingface.co/lodestones/MOSS-Image-SFT-8-steps-dmd
- LoRA turbo 8-step rank 4: https://huggingface.co/PotatoForge/moss-image-sft-mini-turbo-loras
