# wesjos/Qwen-Image2.1-SexyFeet-Lora

## Resumen

Qwen-Image2.1-SexyFeet-Lora es un adaptador LoRA (Low-Rank Adaptation) de rango 32 desarrollado por el usuario wesjos, diseñado para su uso sobre el modelo de generación de imágenes Qwen-Image-2.1 de Alibaba. El adaptador especializa la composición del modelo base hacia encuadres centrados en pies descalzos en primer plano, composiciones con pies sostenidos en el plano y pasadas de detalle en pies, mediante la etiqueta de disparo `sexyfeet_nsfw` utilizada durante el entrenamiento.

Se distribuye como un único archivo safetensors de 0,3 GB (`super_feet_qwen21_r32_st3500.safetensors`) compatible con la librería PEFT y con flujos de trabajo de ComfyUI. El autor lo describe explícitamente como un experimento personal y privado, sin publicación comercial ni evaluación formal de calidad; no incluye datos de benchmarks, idiomas soportados ni justificación técnica del dataset de entrenamiento.

Su relevancia es limitada y acotada al ámbito de experimentación con adaptadores LoRA sobre modelos de imagen: sirve como ejemplo práctico de cómo ajustar un modelo de difusión de última generación con un rango bajo y un único concepto en ComfyUI o diffusers, pero no como pieza de producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen-Image-2.1 (`qwen_image_2`), adaptador LoRA de rango 32 |
| Parámetros totales | No disponible (adaptador de 0,3 GB en repo; parámetros del modelo base no disponibles) |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Base utilizada con `qwen_image_2.1_int8_convrot.safetensors` (INT8); adaptador en safetensors |
| Idiomas soportados | No disponible |
| Licencia | `qwen-research` (licencia "other" en Hugging Face) |
| Formato de pesos | Safetensors (`super_feet_qwen21_r32_st3500.safetensors`) |

## Arquitectura y entrenamiento

El adaptador se construye sobre Qwen-Image-2.1, modelo de difusión de texto a imagen, y se inyecta mediante PEFT (rango 32, según la model card). El entrenamiento se realizó con ai-toolkit 0.13.21 sobre el modelo base cuantizado en INT8 con convrot del layout dividido de Comfy-Org, que incluye el UNET `qwen_image_2.1_int8_convrot.safetensors`, el codificador de texto `qwen3vl_8b_int8_convrot.safetensors` y el VAE `qwen_image_2.1_vae_bf16.safetensors`. El checkpoint publicado corresponde al paso 3500 según el nombre del archivo (`st3500`).

No hay información sobre el número de tokens, la composición del dataset ni si se aplicó refuerzo por retroalimentación (RLHF/DPO) o técnicas de destilación. La única señal de entrenamiento es la etiqueta de captión `sexyfeet_nsfw`, opcional en inferencia; la model card indica que el efecto depende del contenido del prompt y no exige la etiqueta de disparo. El autor reconoce que no ha evaluado formalmente la calidad del checkpoint.

## Capacidades

- Generación de imágenes de texto a imagen mediante el modelo base Qwen-Image-2.1, encuadres a 1920 × 1080, 1920 × 1280 y 1080 × 1920.
- Encuadres en primer plano de pies descalzos, composiciones con pies sostenidos en el plano y pasadas de detalle en pies.
- Compatible con ComfyUI: nodo `LoraLoader` conectado a `UNETLoader` y `KSampler`; los PNG de ejemplo incrustan el flujo de trabajo.
- Compatible con diffusers mediante `QwenImage21Pipeline` y `pipe.load_lora_weights()`.
- Configuración de muestreo recomendada: sampler `euler`, scheduler `simple`, 30 pasos, CFG 4.0, intensidad de LoRA 0.7–0.85 en modelo y clip; prompt negativo opcional.
- No hay soporte documentado de tool calling, agentes, modo thinking, visión, audio ni capacidades multilingües explícitas.

## Casos de uso

- Experimentación con LoRA en ComfyUI: cargar el safetensors en `models/loras/` y encadenarlo a UNET y KSampler para reproducir las configuraciones de los ejemplos.
- Pruebas de transferencia de concepto con PEFT: integrar el adaptador en `QwenImage21Pipeline` y validar la fuerza del efecto variando intensidad (0,7–0,85) y CFG, útil para quienes investigan metodologías de ajuste de modelos de imagen.
- Generación de paneles de referencia para fotografía de moda o calzado: con encuadres de pies en primer plano y luz de ventana, aunque la licencia de investigación restringe el uso comercial.
- Reproducción de semillas y parámetros: los PNG de ejemplo incluyen seed, pasos y CFG read-back del flujo incrustado, lo que permite comparar configuraciones de muestreo en laboratorio.
- Estudio comparativo de LoRA de rango 32: medir el impacto de la intensidad del adaptador sobre la coherencia anatómica (la model card menciona negativos de calidad con baja resolución, desenfoque y anatomía defectuosa).
- Integración en pipelines de imagen con diffusers: usar el adaptador como componente adicional dentro de un flujo de generación y post-procesado con anotación RGBA, útil para pruebas de automatización de renderizado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El propio autor indica que no realiza afirmaciones de benchmark y que la calidad del checkpoint no ha sido evaluada formalmente.

## Requisitos de hardware

- VRAM estimada: no disponible; depende del modelo base Qwen-Image-2.1, no del adaptador LoRA (0,3 GB).
- GPU recomendadas: no disponible; los ejemplos se generaron a 1920 × 1080 y 1920 × 1280 con 30 y 36 pasos, lo que indica un presupuesto de memoria desconocido pero no trivial.
- Cabe en GPU de consumo: no disponible.
- Despliegue: ComfyUI (`LoraLoader` -> `UNETLoader` -> `KSampler`) y diffusers con `QwenImage21Pipeline`; no se documentan vLLM, Ollama ni TGI (no son aplicables a difusión).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| wesjos/Qwen-Image2.1-SexyFeet-Lora | LoRA r32, 0,3 GB | No disponible | Sin benchmarks | qwen-research | Hugging Face, ComfyUI, diffusers |
| wesjos/Qwen-Image2.1-hurraystyle-Lora | No disponible | No disponible | Sin benchmarks | qwen-research | Hugging Face |
| wesjos/Qwen-Image2.1-ZenlessZoneZero-Lora | No disponible | No disponible | Sin benchmarks | qwen-research | Hugging Face |
| wesjos/Qwen-Image2.1-Genshin-2D-Lora | No disponible | No disponible | Sin benchmarks | qwen-research | Hugging Face |

Los adaptadores hermanos del mismo autor comparten base y familia, pero se dirigen a estilos o conceptos distintos; no hay datos de parámetros, contexto ni rendimiento para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Sesgos conocidos: el adaptador se ha entrenado para un concepto concreto con la etiqueta `sexyfeet_nsfw`; puede reforzar sesgos de composición y anatomía en encuadres de pies.
- Riesgo de alucinación: no cuantificado; la model card advierte de posibles defectos anatómicos de pies (dedos extra o malformados) en los negativos de calidad recomendados.
- Limitación de contexto e idioma: la model card no documenta idiomas ni ventana de contexto.
- Restricción de licencia: la licencia `qwen-research` limita el uso comercial; el uso en producción o en servicios públicos requiere revisión legal.
- Contenido NSFW: el autor advierte de contenido adyacente a NSFW en los prompts de demostración y que las imágenes se publican sin retocar.
- Proyecto personal: no hay publicación pública ni evaluación formal; el autor indica que se trata de un experimento personal/privado.
- Los ejemplos generados no son necesariamente representativos del material original y presentan canal alfa (RGBA).

## Enlaces

- [wesjos/Qwen-Image2.1-SexyFeet-Lora en Hugging Face](https://huggingface.co/wesjos/Qwen-Image2.1-SexyFeet-Lora)
- [Qwen/Qwen-Image-2.1 (modelo base)](https://huggingface.co/Qwen/Qwen-Image-2.1)
- [Licencia de Qwen-Image-2.1 (qwen-research)](https://huggingface.co/Qwen/Qwen-Image-2.1/blob/main/LICENSE)
- [Documentación de LoRA en diffusers](https://huggingface.co/docs/diffusers/using-diffusers/loading_lora)
- [Adaptadores hermanos del autor: hurraystyle](https://huggingface.co/wesjos/Qwen-Image2.1-hurraystyle-Lora)
- [Adaptadores hermanos del autor: ZenlessZoneZero](https://huggingface.co/wesjos/Qwen-Image2.1-ZenlessZoneZero-Lora)
- [Adaptadores hermanos del autor: Genshin 2D](https://huggingface.co/wesjos/Qwen-Image2.1-Genshin-2D-Lora)
- [Imagen de ejemplo t2i_03.png](https://huggingface.co/wesjos/Qwen-Image2.1-SexyFeet-Lora/resolve/main/examples/t2i_03.png)
- [Imagen de ejemplo t2i_04.png](https://huggingface.co/wesjos/Qwen-Image2.1-SexyFeet-Lora/resolve/main/examples/t2i_04.png)
