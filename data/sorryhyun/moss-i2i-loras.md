# sorryhyun/MOSS-I2I-LORAs

## Resumen

MOSS-I2I-LORAs es una coleccion de cuatro adaptadores LoRA de imagen a imagen construidos sobre el modelo de difusion MOSS-Image-Base, desarrollado por el usuario sorryhyun. Cada carpeta del repositorio resuelve una tarea concreta sobre paginas de manga e ilustraciones: coloreado de paginas en blanco y negro (`colorize`), eliminacion de texto, onomatopeyas y marcas de agua (`sanitize`), rotulado de manga japones a ingles o coreano (`swap_text`) y retirada de censuras (`decensor`).

La relevancia tecnica esta en el enfoque: la imagen de entrada entra en el DiT como un latente de referencia limpio del VAE, y los LoRA se entrenaron con el framework propio `anima_lora`. En lugar de prompt de texto libre, el modelo consume una capa de objeto JSON con cajas delimitadoras por personaje o por linea de texto, lo que permite control fino del color por personaje y del relettering.

Los adaptadores suman 2,2 GB en total, funcionan bajo licencia Apache 2.0 y se despliegan en ComfyUI mediante el nodo `moss-image` del paquete ComfyUI-MOSS-Toolkit (0.15.0 o superior) junto con el Spectrum KSampler. El repositorio tiene 46 likes y ningun descarga registrada en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA basados en difusion DiT (adaptadores sobre OpenMOSS-Team/MOSS-Image-Base) |
| Parametros totales | no disponible (adaptadores LoRA; tamano del repo 2,2 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen; resolucion de canvas gestionada por el nodo, por defecto 1024) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles; el prompt es JSON estructurado y el relettering cubre japones a ingles y coreano |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`colorize/moss_colorize_v5.safetensors`, `sanitize/moss_i2i_sanitize_v3.safetensors`, `swap_text/moss_i2i_swap_text_v6.safetensors`, `decensor/moss_i2i_decensor_v2.safetensors`) |

## Arquitectura y entrenamiento

Los adaptadores se entrenan con `anima_lora` y se aplican sobre el backbone de difusion DiT de MOSS-Image-Base. La innovacion clave del pipeline es que la imagen de entrada se inyecta en el DiT como latente de referencia del VAE en estado limpio, con los metadatos del LoRA activando `ref_isolate` y `ref_timestep 0` en el nodo MOSS i2i Reference. La condicion textual no es texto libre, sino el JSON que genera MOSS Caption Helper; el LoRA fue entrenado con ese formato exacto (comentarios de una linea, sin espacios, cajas en `abs_centralized` con origen en el centro del canvas y formato `yxyx`).

De la model card se deducen datos de entrenamiento parciales: `swap_text` v6 se entreno con paginas a 1 MP y despues a 1,44 MP, por lo que acepta `resolution` 1024 y 1200. Para `colorize` v5 el entrenamiento usa captions de solo caja (`comic`) o captions de personaje con colores y cajas; para `sanitize` y `decensor` un unico caption de entrenamiento (`no sfx, no dialogue, no watermark` y `no bar censor, no mosaic censor, uncensored`). No se reportan numero total de tokens, composicion del dataset, procesos de RLHF ni DPO en la informacion disponible.

## Capacidades

- Coloreado de paginas de manga en blanco y negro e ilustraciones de linea con estabilidad de color entre escenas.
- Control de color por personaje mediante cajas delimitadoras (`character` items) y conservacion del rotulado original.
- Eliminacion de texto, onomatopeyas (SFX), texto de bocadillos y marcas de agua manteniendo el tono exacto del resto de la imagen.
- Rotulado de manga japones a ingles (dialogo natural y SFX) o coreano (dialogo legible, SFX inestables).
- Retirada de censuras de barra y mosaico; no realiza inpainting libre.
- Consumo de prompts estructurados JSON con cajas absolutasnormalizadas al centro del canvas.
- Integracion con ComfyUI a traves de workflow y nodo dedicado `moss-image`.
- Soporte de tokenizacion especial de coreano (una silaba Hangul por token) dentro del Caption Helper; un CLIP Text Encode estandar no lo reproduce.

## Casos de uso

- Traduccion de manga japones a ingles: `swap_text` recibe un JSON con una entrada `text` por linea a rotular junto a su caja `yxyx`; la imagen original permanece intacta en los bocadillos sin item.
- Traduccion a coreano en publicacion fan: el Caption Helper codifica el coreano de forma que el LoRA lo procesa correctamente, algo que un CLIP Text Encode plano no hace.
- Restauracion de paginas escaneadas: `sanitize` elimina SFX, dialogos rasterizados y marcas de agua sin romper tonos de piel, cabello o fondo (la model card muestra una mitada con empalme sin costura).
- Coloreado editorial de tiras manga en blanco y negro: `colorize` conserva el texto y mantiene paletas equivalentes a lo largo de varias escenas, util para serializar episodios con coherencia cromatica.
- Ilustracion de portada a partir de line-art: `colorize` acepta tags de color y serie (`touhou, purple eyes, purple hair, blue shirt`) y conserva solo los tags pertinentes.
- Limpieza previa a dataset de entrenamiento: `sanitize` y `decensor` pueden aplicarse a lotes de imagenes para tener un corpus limpio de texto superpuesto y censura antes de otras etapas.
- Preparacion de material para localizacion profesional: `swap_text` sirve de borrador automatico con cajas controladas por el rotulista para reemplazar despues la tipografia definitiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Los LoRA suman 2,2 GB en el repositorio; el peso del modelo base MOSS-Image-Base no se detalla y condiciona la VRAM real de inferencia.
- Se requiere ComfyUI con el nodo `moss-image` del paquete ComfyUI-MOSS-Toolkit 0.15.0 o superior, mas el pack ComfyUI-Spectrum-KSampler.
- La instalacion via ComfyUI Manager o el registry incluye tambien `anime-tools`, necesario para MOSS Caption Helper.
- Parametros de muestreo de la model card: 50 pasos, CFG 3, sampler `er_sde`, uncond skip en el bloque 22, resolucion de canvas 1024 por defecto (hasta 1200 para `swap_text` v6).
- No se especifican GPU recomendadas, VRAM estimada ni throughput en la informacion proporcionada.
- No se documenta compatibilidad con llama.cpp, Ollama o vLLM; el flujo esta disenado para ComfyUI con el nodo de referencia MOSS.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano repo | Licencia | Contexto / tarea | Rendimiento publicado |
|---|---|---|---|---|---|
| sorryhyun/MOSS-I2I-LORAs | LoRA i2i sobre DiT | 2,2 GB | Apache 2.0 | Manga: colorize, sanitize, swap_text, decensor | no disponible |
| OpenMOSS-Team/MOSS-Image-Base | Modelo base DiT | no disponible | no disponible en la ficha | generacion de imagen sobre la que montan los LoRA | no disponible |
| Alternativas publicas de traduccion de manga (por ejemplo adaptadores i2i tipo Manga-Translator) | no disponible | no disponible | no disponible | relettering de manga | no disponible |
| Modelos de inpainting genericos (p. ej. Stable Diffusion inpainting) | Difusion UNet | no disponible | varias segun version | inpainting libre | no disponible |

No se dispone de datos suficientes para establecer una comparativa cuantitativa con alternativas; la informacion proporcionada solo describe MOSS-Image-Base como modelo base de estos adaptadores.

## Limitaciones y advertencias

- El input no es texto libre: las tareas `sanitize` y `decensor` usan un unico caption de entrenamiento y cualquier prompt propio puede degradar el resultado.
- `colorize` con solo `comic` en una pagina en blanco y negro real produce poco color; hace falta escribir el layout JSON con items por personaje.
- `swap_text` solo garantiza dialogo legible en coreano; la rotulacion de SFX coreana es inestable.
- `sanitize` elimina una parte variable de la imagen en funcion de la semilla, aunque conserve el tono del resto.
- `decensor` retira mosaicos y barras borrosas, no realiza inpainting libre.
- No se reportan metricas de calidad ni de fidelidad; no hay datos sobre sesgos, alucinaciones sobre contenido ni comportamiento multilingue fuera de japones, ingles y coreano.
- Los LoRA requieren ComfyUI con el stack completo (MOSS-Toolkit >= 0.15.0, Spectrum KSampler, anime-tools); el uso fuera de ComfyUI no esta documentado.
- Licencia Apache 2.0, pero la responsabilidad por el contenido o los derechos sobre imagenes procesadas (manga con copyright, censura) es del usuario.
- Las cajas deben respetar `abs_centralized` y `yxyx` con origen en el centro del canvas; un error de sistema de coordenadas desplaza el resultado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/sorryhyun/MOSS-I2I-LORAs
- Modelo base: https://huggingface.co/OpenMOSS-Team/MOSS-Image-Base
- Framework de entrenamiento anima_lora: https://github.com/sorryhyun/anima_lora
- ComfyUI-MOSS-Toolkit: https://github.com/sorryhyun/ComfyUI-MOSS-Toolkit
- ComfyUI-Spectrum-KSampler: https://github.com/sorryhyun/ComfyUI-Spectrum-KSampler
- anime-tools: https://github.com/sorryhyun/anime_tools
