# WonseokJayJung/ZERA-Vision-LoRA

## Resumen

ZERA-Vision-LoRA es un adaptador LoRA de texto a imagen publicado por WonseokJayJung sobre el modelo base Tongyi-MAI/Z-Image-Turbo. No es un modelo completo, sino un LoRA de rango 16 (151 MB) entrenado para inyectar un estilo visual de marca concreto, activado mediante el token disparador `zera_style`. El resultado es un estilo industrial de lujo: superficies mate de pizarra oscura, titanio, aluminio anodizado y acentos de latón o champán cepillado con geometrías biseladas.

El adaptador está orientado a la generación rápida: la model card reporta 9 pasos de inferencia con `guidance_scale=0.0` en unos 6 segundos, lo que lo hace adecuado para flujos locales en Apple Silicon (MPS), ComfyUI y despliegues de IA soberana. El entrenamiento se realizó con 160 pasos en modalidad dedistilled sobre el base turbo.

Su relevancia radica en que demuestra cómo un LoRA pequeño puede reutilizar un modelo de difusión turbo para identidad visual de marca sin reentrenar el modelo completo, con licencia restrictiva ZERA NC-1.0 (uso personal y de investigación gratuito, sin uso comercial ni redistribución).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo de difusión Z-Image-Turbo |
| Parametros totales | No disponible (LoRA de rango 16; 151 MB en safetensors) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de texto a imagen, sin ventana de contexto textual) |
| Tipos de cuantizacion | No disponible (pesos safetensors en el repo; el base soporta bfloat16) |
| Idiomas soportados | ko, en (prompts en coreano e inglés) |
| Licencia | zera-non-commercial-1.0 (personal y investigación gratis; sin uso comercial ni redistribución) |
| Formato de pesos | safetensors (`zera-brand-v1-lora.safetensors`) |
| Libreria | diffusers |
| Pipeline | text-to-image |
| Modelo base | Tongyi-MAI/Z-Image-Turbo |
| Tamano del repo | 0.2 GB |
| Token disparador | `zera_style` |
| Escala LoRA recomendada | 0.85 |
| Pasos de inferencia recomendados | 9 (guidance_scale 0.0) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 acoplado al pipeline de difusión Z-Image-Turbo (clase `ZImagePipeline` en diffusers). El entrenamiento se realizó en 160 pasos en modo dedistilled, partiendo del modelo base turbo, lo que explica que la inferencia funcione con solo 9 pasos y `guidance_scale=0.0` (sin classifier-free guidance). El estilo aprendido se activa con el token `zera_style` y se integra mediante `load_lora_weights` y `fuse_lora(lora_scale=0.85)`.

La model card incluye además una demostración de movimiento generada con Wan 2.2 TI2V-5B (vídeo 832×480 a 24 fps), lo que indica que el estilo puede trasladarse a pipelines de vídeo texto-a-vídeo, aunque el adaptador publicado es exclusivamente de imagen. No se detallan la composición del dataset de entrenamiento, el número de imágenes ni si hubo técnicas de regularización o captions automáticos.

## Capacidades

- Generación de imágenes texto-a-imagen con estética de marca ZERA (superficies mate oscuras, acentos dorados, geometría biselada).
- Activación de estilo mediante el token disparador `zera_style` en el prompt.
- Generación rápida: 9 pasos de inferencia con `guidance_scale=0.0`, aproximadamente 6 segundos según la model card.
- Prompts en inglés y coreano.
- Compatible con resolución 1280×720 (los ejemplos de la model card usan esa proporción).
- Integración con ComfyUI y con `diffusers` (pipeline `ZImagePipeline`).
- Ejecución local en Apple Silicon vía MPS (`to("mps")` en el ejemplo oficial).
- Capacidad de trasladar el estilo a vídeo mediante Wan 2.2 TI2V-5B (demostración incluida, no es parte del adaptador).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades de visión o audio (es un LoRA de generación de imagen).

## Casos de uso

- Identidad visual de marca: generar banners, fondos y piezas gráficas con la estética ZERA (pizarra mate, latón cepillado) usando el token `zera_style` en cada prompt, manteniendo coherencia visual entre campañas.
- Mockups de hardware: producir renders de dispositivos (cubos de aluminio anodizado, monolitos de titanio) para presentaciones de producto o fichas técnicas, aprovechando el estilo industrial del LoRA.
- Prototipado rápido en local: en un Mac con Apple Silicon, generar variaciones de concepto en ~6 segundos por imagen con 9 pasos, útil para exploración creativa iterativa sin depender de la nube.
- Contenido para redes y documentación: crear imágenes de portada para documentación técnica, repositorios o blog con una estética consistente, integrándolo en ComfyUI con flujos automatizados.
- Escenas arquitectónicas de estudio: generar interiores de "command studio" o espacios de trabajo con iluminación cinematográfica, usando prompts descriptivos en inglés con `zera_style`.
- Base para vídeo de marca: usar las imágenes generadas como keyframes o referencias en pipelines Wan 2.2 TI2V-5B para clips cortos de presentación (la model card incluye un ejemplo en MP4 a 832×480 y 24 fps).
- Investigación sobre LoRA de estilo: servir como referencia reproducible (rango 16, 151 MB, 160 pasos dedistilled) para estudiar adaptación de estilos sobre modelos turbo con pocos pasos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card únicamente reporta datos operativos: 9 pasos de inferencia, ~6 segundos por imagen, escala LoRA 0.85, rango 16 y 151 MB de pesos. No hay métricas cuantitativas de calidad (FID, CLIP score, comparativas humanas) ni comparaciones con otros LoRA.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. El LoRA pesa 151 MB en safetensors; el consumo dominante es el del modelo base Z-Image-Turbo en bfloat16, no cuantificado en la información proporcionada.
- GPU recomendadas: no especificadas. La model card demuestra ejecución en Apple Silicon mediante MPS, lo que sugiere que el base turbo cabe en memoria unificada de equipos Mac.
- Compatibilidad con GPU de consumo: no confirmada en la documentación; el ejemplo oficial usa `torch_dtype=torch.bfloat16` y `to("mps")`, sin mencionar CUDA ni tarjetas concretas (RTX 4090, A100, H100).
- Opciones de despliegue: `diffusers` (clase `ZImagePipeline`) y ComfyUI, ambos mencionados en los tags y en el ejemplo de código.
- Latencia y throughput: ~6 segundos por imagen a 1280×720 con 9 pasos y `guidance_scale=0.0` en el entorno del autor (Apple Silicon/MPS). No se reporta throughput en lote ni latencia en GPU dedicada.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / resolución | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ZERA-Vision-LoRA | LoRA sobre Z-Image-Turbo | Rango 16, 151 MB | 1280×720 en ejemplos; 9 pasos | ZERA NC-1.0 (no comercial) | Hugging Face, 20 descargas |
| Tongyi-MAI/Z-Image-Turbo | Modelo base texto-a-imagen | No disponible | No disponible | No disponible en la información | Hugging Face (base del LoRA) |
| Wan 2.2 TI2V-5B | Modelo texto-a-vídeo | 5B (según nombre) | 832×480 a 24 fps en el ejemplo | No disponible en la información | Usado en la demo de movimiento |

No se dispone de datos de benchmarks ni de otros LoRA de estilo comparables en la información proporcionada, por lo que la comparación se limita a tipo, tamaño y licencia.

## Limitaciones y advertencias

- Licencia restrictiva: ZERA NC-1.0 permite uso personal y de investigación, pero prohíbe expresamente el uso comercial y la redistribución. Cualquier despliegue en producto o servicio requiere autorización del autor.
- Es un LoRA de estilo, no un modelo autónomo: requiere cargar el base Tongyi-MAI/Z-Image-Turbo y aplicar `load_lora_weights` con `lora_scale=0.85`; no funciona por sí solo.
- Sesgo de estilo: el adaptador está entrenado para una estética de marca muy concreta (oscuridad mate, dorados, geometría industrial). Forzar otros estilos puede degradar la calidad o producir artefactos.
- Riesgo de alucinación visual: como todo modelo de difusión, puede generar geometrías incoherentes, texto ilegible o detalles inconsistentes; la model card recomienda incluir "zero text" en los prompts para evitar texto no deseado.
- Idiomas limitados a inglés y coreano en los prompts; no hay evidencia de buen rendimiento con prompts en castellano.
- Sin datos de benchmarks ni evaluación cuantitativa de calidad, por lo que el rendimiento real frente a otros LoRA no está verificado.
- Repositorio con muy poca tracción (20 descargas, 1 like) y creado en diciembre de 2026; madurez y soporte comunitario limitados.
- No se documentan requisitos de VRAM ni compatibilidad con CUDA, lo que dificulta planificar despliegues en GPU dedicada.
- La demostración de vídeo usa un modelo distinto (Wan 2.2 TI2V-5B) y no forma parte del adaptador publicado.

## Enlaces

- Hugging Face: https://huggingface.co/WonseokJayJung/ZERA-Vision-LoRA
- Modelo base: https://huggingface.co/Tongyi-MAI/Z-Image-Turbo
- Repositorio relacionado Connect-C1: https://huggingface.co/WonseokJayJung/Connect-C1-0.8B-v0.1-GGUF
- Repositorio relacionado ZERA v2 35B: https://huggingface.co/WonseokJayJung/ZERA-35B-GGUF
- Sitio del autor: https://www.ezerai.xyz
- Licencia (en el repo): ./LICENSE
- Aviso legal (en el repo): ./NOTICE
- Sumas de verificación (en el repo): ./SHA256SUMS.txt
