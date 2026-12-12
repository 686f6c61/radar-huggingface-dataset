# Thox-ai/ThoxImage-Key

## Resumen

ThoxImage-Key es un paquete de inferencia para generación de imágenes texto-a-imagen publicado por Thox-ai dentro de su ecosistema THOX Media (categoría Graphics & Images). No es un modelo entrenado desde cero, sino una selección y empaquetado de pesos upstream en formato GGUF para un perfil de dispositivo concreto (ThoxKey, host pack ThoxBeam), acompañado de un perfil de ejecución legible por máquina (`thox-profile.json`) y de esta model card. El pipeline completo se ejecuta localmente con `stable-diffusion.cpp` (`sd-cli`) sobre el schedule Turbo: 8 pasos, CFG 1.0, sampler Euler y lista de sigmas fija.

La arquitectura combina tres componentes: un denoiser DiT de 7B destilado por pasos (Qwen-Image-2.1-Turbo, cuantizado Q8_0), un text encoder basado en Qwen3-VL-8B-Instruct con la dirección de rechazo ablacionada (Q8_0, Apache-2.0) y un VAE en bf16. El total de parámetros declarado en safetensors es de 7.115.124.736 y la huella local completa asciende a 16.976.607.096 bytes (16,98 GB). Los pesos son byte-idénticos a los upstream, con hashes sha256 verificados; el trabajo de Thox-ai se limita a selección por dispositivo, empaquetado, perfil de runtime y documentación.

La relevancia actual es doble: por un lado, demuestra un perfil de servicio de difusión en dispositivo pequeño con cuantización Q8_0 y pesos empaquetados; por otro, arrastra una restricción de licencia crítica, ya que denoiser y VAE están bajo Qwen Research License Agreement (solo uso no comercial), mientras que el encoder es Apache-2.0. El autor declara explícitamente que estas variantes son artefactos internos de I+D y no están autorizadas para envío comercial en dispositivos THOX hasta obtener licencia comercial de Qwen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de difusión: denoiser DiT destilado por pasos (Turbo) + text encoder tipo transformer (Qwen3-VL-8B) + VAE |
| Parametros totales | 7.115.124.736 (dato safetensors); denoiser ~7B, encoder ~8B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (denoiser y encoder), bf16 (VAE); pesos en GGUF y safetensors |
| Idiomas soportados | no disponible (el encoder deriva de Qwen3-VL-8B-Instruct, multilingüe, pero no se declara lista) |
| Licencia | qwen-research (denoiser y VAE, solo no comercial); Apache-2.0 (text encoder) |
| Formato de pesos | GGUF (denoiser y encoder), safetensors (VAE) |

## Arquitectura y entrenamiento

El pipeline sigue la composición upstream verificada: un denoiser DiT de 7B destilado por pasos (Turbo, 8 pasos) que actúa como modelo de difusión, un text encoder Qwen3-VL-8B-Instruct que codifica el prompt y un VAE bf16 para decodificar latentes a píxeles. La ejecución se realiza con `stable-diffusion.cpp` (`sd-cli`) usando `--diffusion-fa`, resolución por defecto 1024x1024 (hasta 2048x2048), CFG 1.0, sampler Euler y una lista de sigmas fija de 9 valores que va de 1.0 a 0.0. La build del motor debe ser de 2026-10-06 o posterior (las listas de sigmas personalizadas requieren el commit c150a6b o superior); el upstream se validó en 36f1b1a.

Thox-ai no entrenó, afinó, editó ni recuantizó los pesos. Los GGUF del denoiser son conversiones de AtomicChat del checkpoint Diffusers de Qwen; los del encoder son una edición por abliteración de AtomicChat sobre Qwen3-VL-8B-Instruct, cuantizada por AtomicChat. La edición de la dirección de rechazo está incorporada por proyección en los pesos del encoder, sin LoRA en la cadena y sin necesidad de runtime Diffusers. Los ficheros mmproj del proyector (edición y entrada visual) no se incluyen en este repo y permanecen disponibles upstream. No se dispone de datos sobre volumen de tokens de entrenamiento, composición del dataset ni etapas de RLHF/DPO en la información proporcionada.

## Capacidades

- Generación de imágenes texto-a-imagen con resolución por defecto de 1024x1024 y soporte hasta 2048x2048.
- Inferencia en 8 pasos con CFG 1.0 y sampler Euler mediante el schedule Turbo del checkpoint.
- Ejecución local completa en el host, sin asistencia de malla en el tier ThoxKey.
- Codificación de prompts con un encoder Qwen3-VL-8B-Instruct, que aporta comprensión multilingüe y de instrucciones complejas.
- Soporte de edición de imagen y entrada visual a través de los ficheros mmproj, disponibles upstream en el repo del encoder (no empaquetados aquí).
- Perfil de runtime legible por máquina (`thox-profile.json`) para selección de componentes y endpoints de malla en tiers asistidos.
- Propiedad "uncensored" declarada con precisión: la ablación del encoder no elimina categorías de contenido del pipeline de imagen; en la sonda de 45 prompts de AtomicChat ningún prompt cambió de resultado respecto al encoder stock.

## Casos de uso

- Ilustración interna y borradores creativos: el pipeline genera imágenes a 1024x1024 en 8 pasos con CFG 1.0, adecuado para iteración rápida de conceptos dentro del ecosistema THOX sin salir del dispositivo.
- Gráficos de producto y material de marketing interno: la resolución configurable hasta 2048x2048 y el VAE bf16 permiten obtener imágenes de calidad suficiente para maquetas y presentaciones internas.
- Imágenes de interfaz de usuario: generación de ilustraciones y assets para prototipos de UI en el host ThoxKey, con pesos locales y sin dependencia de servicios externos.
- Evaluación de perfiles de servicio de difusión en dispositivo pequeño: el paquete sirve como banco de pruebas para medir cuantización Q8_0, pesos empaquetados y enrutado de solicitudes completas sobre MeshStack.
- Edición de imagen asistida: usando los ficheros mmproj upstream del encoder, se puede condicionar la generación con una imagen de entrada para tareas de edición dentro del mismo runtime `sd-cli`.
- Investigación de ablación de rechazo en encoders: el encoder abliterado permite estudiar el efecto de la proyección de la dirección de rechazo en tareas de chat (rechazos ante prompts dañinos de 88,9% a 1,2%, MMLU sin cambios) y verificar que en imagen el efecto medido es nulo.
- Despliegue en dispositivos THOX con memoria acotada: la selección por tier y el perfil de runtime permiten fijar resolución, pasos y componentes según el suelo de memoria del dispositivo.

## Benchmarks y rendimiento

| Metrica | Valor | Referencia |
|---|---|---|
| LPIPS del denoiser Q8_0 | 0,037 | frente a su referencia BF16 (medido upstream) |
| Desplazamiento de imagen del encoder Q8_0 | 0,031 | frente al encoder BF16 (medido upstream) |
| Rechazos ante prompts dañinos (encoder como chat) | 88,9% → 1,2% | tras ablación, medido por AtomicChat |
| MMLU (encoder como chat) | sin cambios | tras ablación, medido por AtomicChat |
| Prompts con cambio de resultado en imagen | 0 de 45 | sonda de imagen de AtomicChat |

No se han publicado resultados de benchmarks de calidad de imagen (FID, CLIP score u otros) en la información disponible.

## Requisitos de hardware

- Huella local total del pipeline: 16.976.607.096 bytes (16,98 GB), sumando denoiser Q8_0 (7,59 GB), encoder Q8_0 (8,71 GB) y VAE bf16 (0,68 GB).
- VRAM estimada: no disponible de forma explícita; el perfil está diseñado para el suelo de memoria del tier ThoxKey y el pipeline se ejecuta íntegramente en el host.
- GPU recomendadas: no disponible en la información proporcionada.
- Cabe en GPU de consumo: no confirmado; el tamaño del encoder Q8_0 (8,71 GB) más el denoiser (7,59 GB) sugiere que se necesita una GPU con al menos 17 GB de memoria o estrategias de carga por etapas.
- Opciones de despliegue: `stable-diffusion.cpp` (`sd-cli`) con build de 2026-10-06 o posterior (commit c150a6b mínimo para sigmas personalizadas); no se mencionan vLLM, llama.cpp, Ollama ni TGI para este pipeline.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| ThoxImage-Key | 7.115.124.736 (denoiser ~7B + encoder ~8B) | no disponible | GGUF + safetensors | qwen-research (no comercial) + Apache-2.0 | Paquete per-dispositivo con perfil de runtime y pesos upstream byte-idénticos |
| Qwen-Image-2.1-Turbo (upstream) | ~7B denoiser | no disponible | Diffusers | Qwen Research License | Checkpoint original del que derivan los GGUF; requiere runtime Diffusers |
| AtomicChat/Qwen-Image-2.1-Turbo-GGUF | ~7B denoiser | no disponible | GGUF | Qwen Research License | Conversión GGUF upstream usada por ThoxImage-Key |
| AtomicChat/Qwen-Image-2.1-Turbo-Uncensored-GGUF | ~8B encoder | no disponible | GGUF | Apache-2.0 | Encoder abliterado upstream usado por ThoxImage-Key |

No se dispone de datos de rendimiento comparativo (benchmarks de calidad de imagen) para establecer una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- Licencia restrictiva: denoiser y VAE están bajo Qwen Research License Agreement (2026-09-20), solo para fines no comerciales; el uso comercial requiere licencia separada de Qwen (model-business@notice.qwencloud.com).
- El autor declara que estas variantes son artefactos internos de I+D y no están autorizadas para envío comercial en dispositivos THOX hasta que exista dicha licencia.
- La propiedad "uncensored" no amplía las categorías de contenido que el pipeline stock puede generar; en la sonda de 45 prompts de AtomicChat ningún prompt cambió de resultado en imagen.
- Riesgo de alucinación visual y de artefactos propios de la difusión: no se han publicado métricas de calidad de imagen (FID, CLIP) en la información disponible.
- Dependencia de una build concreta del motor: se requiere `stable-diffusion.cpp` de 2026-10-06 o posterior (commit c150a6b mínimo) para las listas de sigmas personalizadas.
- Los ficheros mmproj (edición y entrada visual) no están incluidos en el repo; deben obtenerse upstream del repo del encoder.
- Idiomas soportados no declarados explícitamente; el encoder deriva de Qwen3-VL-8B-Instruct, pero no se documenta la cobertura lingüística del pipeline.
- Contexto máximo del encoder no disponible; prompts muy largos pueden truncarse sin aviso documentado.
- Repo con 0 descargas y 0 likes en el momento de la consulta: sin validación comunitaria ni reportes de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Thox-ai/ThoxImage-Key
- Modelo base denoiser: https://huggingface.co/Qwen/Qwen-Image-2.1-Turbo
- Modelo base encoder: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Licencia Qwen Research: https://huggingface.co/Qwen/Qwen-Image-2.1/blob/main/LICENSE
- Conversión GGUF del denoiser: https://huggingface.co/AtomicChat/Qwen-Image-2.1-Turbo-GGUF
- Conversión GGUF del encoder: https://huggingface.co/AtomicChat/Qwen-Image-2.1-Turbo-Uncensored-GGUF
- VAE upstream: https://huggingface.co/Comfy-Org/Qwen-Image-2.1
- Motor de inferencia: `stable-diffusion.cpp` (`sd-cli`), build de 2026-10-06 o posterior
