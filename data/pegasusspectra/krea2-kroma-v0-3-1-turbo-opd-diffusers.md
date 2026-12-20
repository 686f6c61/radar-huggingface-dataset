# PegasusSpectra/Krea2-Kroma-v0.3.1-turbo-OPD-diffusers

## Resumen

Krea2-Kroma-v0.3.1-turbo-OPD-diffusers es una conversion al formato `diffusers` del checkpoint `kroma-v0.3.1-turbo-opd.safetensors` publicado por el usuario lodestones bajo el proyecto Kroma, un fine-tune del modelo base de generacion de imagen Krea/Krea-2. El repositorio lo mantiene PegasusSpectra y su proposito es ofrecer una pipeline autocontenida (`Krea2Pipeline`) que pueda cargarse directamente en Unsloth Studio o en cualquier entorno compatible con diffusers, sin descargas adicionales.

El checkpoint destilado Turbo-OPD emplea una destilacion on-policy: el estudiante genera sus propias trayectorias y el profesor corrige sobre esos puntos exactos, de modo que el modelo destilado permanece dentro de la distribucion del modelo original. Esto permite inferencia en 8-12 pasos con CFG entre 1.0 y 1.5 sin el deterioro tipico de la destilacion offline (colapso de modos, perdida de detalle, prompts que dejan de funcionar).

El peso del transformer asciende a unos 12.820 millones de parametros (12.820.073.036 segun los metadatos del Hub) y el repo ocupa 35,7 GB. Es relevante para desarrolladores que quieran integrar generacion texto-a-imagen rapida en pipelines de diffusers con pesos ya remapeados y verificados byte a byte frente a los artefactos de referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion (`Krea2Transformer2DModel`) con pipeline `Krea2Pipeline` |
| Parametros totales | 12.820.073.036 (pesos completos, metadatos Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo texto-a-imagen) |
| Tipos de cuantizacion | BF16 y FP32 por tensor (segun el layout de `unsloth/Krea-2-Raw`); cuantizaciones adicionales no disponibles |
| Idiomas soportados | no disponible |
| Licencia | krea-2-community-license (el fine-tune Kroma upstream es MIT) |
| Formato de pesos | safetensors (formato diffusers) |

## Arquitectura y entrenamiento

El transformer sigue el layout de `Krea2Transformer2DModel` con bloques `transformer_blocks.N.*`, obtenidos mediante un remapeo de nombres desde el formato estilo ComfyUI `blocks.N.*` del checkpoint original. Las tablas de modulacion por bloque se reformatean de `(36864,)` a `(6, 6144)`. El remapeo se verifico byte a byte contra los 430 tensores comparando los artefactos raw y diffusers de `unsloth/Krea-2-Raw`. El dtype por tensor (BF16/FP32) y el particionado en shards replican exactamente los de `unsloth/Krea-2-Raw`.

El checkpoint Turbo-OPD se destilo on-policy: en lugar de imitar al profesor sobre un calendario de muestreo fijo, el estudiante genera trayectorias propias y el profesor corrige en esos puntos concretos. El resultado es un modelo que opera en regimen Turbo (8-12 pasos, CFG 1.0-1.5, shift mu de 1.15) manteniendo la distribucion del modelo base. El text encoder, el VAE, el tokenizer y el scheduler son los pesos oficiales de Krea 2 tomados de `unsloth/Krea-2-Raw`, sin modificar; el text encoder solo se reparticiona en shards con indice por comodidad de tamano.

## Capacidades

- Generacion de imagen a partir de texto (text-to-image) mediante `Krea2Pipeline`.
- Inferencia rapida en regimen destilado: 8-12 pasos de denoising con guidance scale entre 1.0 y 1.5.
- Control fino del muestreo mediante el parametro shift (mu recomendado de 1.15).
- Carga directa en diffusers y en Unsloth Studio, al estar empaquetado como pipeline completo.
- Compatibilidad con el ecosistema diffusers (`from_pretrained`, `torch_dtype=torch.bfloat16`, `.to("cuda")`).
- No dispone de tool calling, agentes, razonamiento multi-paso ni capacidades de audio o vision de entrada; es exclusivamente un modelo de generacion de imagen.

## Casos de uso

- Prototipado rapido de generacion de imagen en notebooks: al ser una pipeline autocontenida con text encoder, VAE, tokenizer y scheduler incluidos, basta un `from_pretrained` para obtener imagenes en 8-12 pasos, ideal para iterar prompts sin montar infraestructura adicional.
- Integracion en Unsloth Studio: el repo esta especificamente convertido para cargarse en Unsloth Studio, por lo que sirve para flujos de experimentacion y ajuste dentro de ese entorno sin conversiones manuales.
- Generacion de assets en pipelines de diseno: la inferencia en 8-12 pasos con CFG 1.0-1.5 reduce el coste por imagen frente a un modelo no destilado, adecuado para generar variaciones de ilustraciones o fondos en lotes.
- Evaluacion comparativa de destilacion on-policy: el checkpoint permite medir en produccion si la destilacion OPD evita los artefactos tipicos (colapso de modos, perdida de detalle) frente a recetas offline, usando los mismos prompts y ajustes recomendados.
- Base para fine-tuning posterior: al estar en formato diffusers estandar con nombres `transformer_blocks.N.*`, es una base practica para aplicar LoRA o ajustes con herramientas compatibles con diffusers.
- Demostraciones y pruebas de concepto: el repo ocupa 35,7 GB y se distribuye en safetensors, lo que facilita desplegarlo en entornos de demo con una GPU de gama alta para mostrar generacion texto-a-imagen de baja latencia.
- Referencia de remapeo de pesos: los scripts y notas de conversion documentan el mapeo `blocks.N.*` a `transformer_blocks.N.*` y el reshape de las tablas de modulacion, util para quien necesite convertir otros checkpoints de Krea 2.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 12.820 millones de parametros en BF16, el transformer solo requiere del orden de 25-26 GB, a lo que hay que sumar text encoder, VAE y activaciones.
- GPU recomendadas: no disponibles en la informacion proporcionada; por tamano de pesos, encajan GPUs de 40-80 GB (A100, H100) para ejecucion holgada en BF16.
- Cabe en consumer GPU: no disponible; con 12,8B parametros en BF16 no cabe en GPUs de 24 GB sin cuantizacion adicional, y el repo no documenta variantes cuantizadas.
- Opciones de despliegue: diffusers (`Krea2Pipeline`) y Unsloth Studio son las soportadas explicitamente; vLLM, llama.cpp, Ollama o TGI no estan mencionados y no son aplicables a un pipeline de difusion de este tipo.
- Latencia y throughput estimados: no disponibles; la model card solo indica que el checkpoint esta destilado para 8-12 pasos con CFG 1.0-1.5 y shift 1.15.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / pasos | Licencia | Disponibilidad |
|---|---|---|---|---|
| Krea2-Kroma-v0.3.1-turbo-OPD-diffusers (este repo) | 12.820.073.036 | 8-12 pasos, CFG 1.0-1.5, shift 1.15 | krea-2-community-license (fine-tune Kroma MIT) | Hugging Face, formato diffusers |
| lodestones/Kroma | no disponible | checkpoint Turbo-OPD y raw/base | fine-tune MIT | Hugging Face, safetensors estilo ComfyUI |
| unsloth/Krea-2-Raw | no disponible | checkpoint raw de Krea 2 | krea-2-community-license | Hugging Face, formato diffusers |
| Krea/Krea-2 | no disponible | modelo base | krea-2-community-license | Hugging Face |

No se dispone de datos de rendimiento ni de parametros detallados de los modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia: se aplica la Krea 2 Community License; esta conversion no concede derechos sobre los pesos base. El fine-tune Kroma upstream es MIT, pero la licencia del modelo base condiciona el uso comercial.
- Solo se publica el checkpoint Turbo-OPD; los checkpoints raw/base de Kroma no estan incluidos y deben obtenerse de `lodestones/Kroma` o `unsloth/Krea-2-Raw`.
- El checkpoint esta destilado para ajustes concretos (8-12 pasos, CFG 1.0-1.5, shift 1.15); usarlo fuera de ese rango puede degradar la calidad de forma no documentada.
- Riesgo de alucinacion visual y sesgos: no se documentan en la informacion disponible; al ser un modelo texto-a-imagen, la fidelidad al prompt y los sesgos de representacion dependen del modelo base Krea 2 y de sus datos de entrenamiento, no detallados aqui.
- Idiomas soportados: no disponibles; no se especifica que idiomas entiende el text encoder.
- Repo de 35,7 GB: requiere espacio en disco y ancho de banda considerables; el text encoder se reparticiona en shards solo por comodidad de tamano, con contenido identico al upstream.
- Popularidad muy baja (0 descargas, 1 like en el momento de la consulta): no hay evidencia comunitaria de estabilidad en produccion.
- No se documentan requisitos minimos de VRAM ni tiempos de inferencia medidos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/PegasusSpectra/Krea2-Kroma-v0.3.1-turbo-OPD-diffusers
- Checkpoint Kroma original: https://huggingface.co/lodestones/Kroma
- Krea 2 Raw (layout de pipeline y text encoder/VAE/scheduler): https://huggingface.co/unsloth/Krea-2-Raw
- Modelo base: https://huggingface.co/Krea/Krea-2
