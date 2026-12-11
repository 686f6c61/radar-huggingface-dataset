# stdstu123/Lynnreal-Omni-2-upscale-Regenerate

## Resumen

Lynnreal Omni 2 Upscale Regenerate es un paquete de componentes de inferencia para el modelo de generación de vídeo LynnReal-Omni 2.0, presentado en el artículo "LynnReal-Omni 2.0: Scaling Agentic Multimodal Video Models with a Director LLM for 1080p Film Production and World Interaction". Lo publica el usuario stdstu123 en Hugging Face, con la librería `lynnreal-omni` y la etiqueta de pipeline `video-to-video`. No es un modelo autónomo: es un conjunto de pesos y adaptadores que se usan junto a los directorios hermanos `LynnReal-Omni-2-base` y `Lynnreal-Omni-2-8-step-distil-lora` dentro del repositorio de inferencia de LynnReal.

El paquete resuelve el problema concreto del reescalado y la regeneración de detalle a 1080p en producción cinematográfica. Combina pesos BF16 de reconstrucción entrenados por LynnReal (300 tensores lineales de atención y feed-forward en el paso 6400), un LoRA de rango 16 para regeneración de detalle en text-to-video a 1080p, y un upsampler latente congelado (LBH-123-AI Minimax H3 Latent Upscaler v1). El flujo recibe un latente borrador elevado, predice un latente limpio en un forward y regenera el vídeo con tres forwards Euler usando destilación de 8 pasos.

La relevancia actual del paquete es acotada y específica: sirve para pipelines de posproducción y upscaling de vídeo generado, no para tareas generales de lenguaje. El repositorio ocupa 39,3 GB y acumula 41 descargas en el momento de la consulta. La licencia es mixta y depende del componente (MIT para las contribuciones originales de LynnReal, Apache-2.0 para los pesos del upsampler latente, y MiniMax H3 Community License para el material derivado de H3).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer) base con refiner de reconstruccion y upsampler latente; pesos superpuestos sobre el Base DiT estandar |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (pesos de reconstruccion y upsampler); LoRA rank-16 en el adaptador de detalle |
| Idiomas soportados | no disponible |
| Licencia | component-specific-licenses: MIT (contribuciones originales LynnReal), Apache-2.0 (pesos del upsampler LBH-123-AI), MiniMax H3 Community License Agreement (material derivado de H3) |
| Formato de pesos | safetensors (BF16), con configuracion PEFT para el LoRA |

## Arquitectura y entrenamiento

El paquete se apoya en una arquitectura DiT (Diffusion Transformer) sobre la que se superponen pesos de reconstruccion entrenados por LynnReal: 300 tensores lineales de atención y feed-forward en BF16, capturados en el paso 6400 del entrenamiento. El refiner recibe un latente borrador elevado y predice un latente limpio en un único forward. A continuación, el Base estandar regenera el vídeo a partir de una versión ruidosa de ese latente, combinando la destilación de 8 pasos con adaptadores nativos de detalle a 1080p durante tres forwards Euler. La salida final se recorta del lienzo de 1920×1088 a 1920×1080.

El paquete incluye un LoRA de rango 16 entrenado por LynnReal para regeneración de detalle en text-to-video a 1080p, con su configuración PEFT. El componente `latent_upsampler/` es un upsampler latente congelado procedente del checkpoint BF16 de LBH-123-AI Minimax H3 Latent Upscaler v1, usado para el upsampling espacial del latente. En los modos de caja blanca, la apariencia original y los medios de control alineados condicionan solo el borrador; los tres forwards de regeneración usan condicionamiento T2V solo de texto. El modo de regeneración con referencia mixta sí usa los medios de referencia originales. No se especifican en la información disponible el número de tokens de entrenamiento ni la composición del dataset.

## Capacidades

- Generación de vídeo text-to-video (T2V) a resolución 1080p mediante el flujo de regeneración.
- Upscaling y regeneración de detalle de vídeo existente (pipeline `video-to-video`), partiendo de un latente borrador elevado.
- Reconstrucción de latentes mediante refiner en un único forward.
- Regeneración con destilación de 8 pasos y adaptadores de detalle nativos a 1080p.
- Modo de regeneración con referencia mixta usando medios de referencia originales.
- Condicionamiento por medios de control alineados en los modos de caja blanca (solo sobre el borrador).
- Soporte de tool calling / function calling: no disponible en la información.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información (el artículo menciona un Director LLM, pero no se detalla su uso en este paquete).
- Capacidades multilingües: no disponible.
- Capacidades especiales: integración con el ecosistema LynnReal (Base DiT, adaptador de destilación de 8 pasos, LoRA de detalle).

## Casos de uso

- Posproducción de vídeo generado: el paquete recibe un borrador latente de baja resolución y lo eleva a 1080p con regeneración de detalle, adecuado para flujos de trabajo cinematográfico donde se necesita recorte final a 1920×1080.
- Upscaling de material de archivo o generado previamente: el pipeline `video-to-video` permite reescalar clips existentes aplicando el LoRA de detalle para recuperar nitidez en texturas.
- Integración en pipelines de generación T2V: combinado con `LynnReal-Omni-2-base` y el adaptador de 8 pasos, sirve como etapa final de refinado en un flujo de producción de vídeo sintético.
- Regeneración con referencia mixta: útil cuando se dispone de medios de referencia originales y se quiere mantener la apariencia mientras se reescala el resultado.
- Prototipado de efectos visuales: el modo de caja blanca con medios de control alineados permite condicionar el borrador y regenerar la escena con detalle a 1080p.
- Investigación en modelos de difusión de vídeo: el paquete expone pesos de reconstrucción en el paso 6400 y un LoRA de rango 16, útiles para estudiar el efecto del refinado latente en la calidad final.
- Evaluación comparativa de upscalers: al incorporar el upsampler latente de LBH-123-AI de forma congelada, permite comparar el resultado del pipeline completo frente al upsampler aislado con la opción `--upscale-comparison`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 39,3 GB y los pesos de reconstrucción y upsampler están en BF16, lo que implica requisitos de memoria elevados.
- GPU recomendadas: no disponible en la información; por el tamaño del paquete y el uso de BF16, se requiere hardware de gama alta con memoria suficiente para cargar los pesos completos.
- ¿Cabe en GPU de consumo? No disponible; el tamaño del repositorio (39,3 GB) y el formato BF16 sugieren que no cabe en GPUs de consumo convencionales sin cuantización adicional, que no se documenta.
- Opciones de despliegue: repositorio de inferencia LynnReal (`LynnReal-AI/LynnReal`), con scripts de ejemplo como `script/sample/standard/bf16/t2v.sh`. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (upscaling y regeneración de vídeo a 1080p) con parámetros, contexto, rendimiento o licencia que permitan una comparación rigurosa.

## Limitaciones y advertencias

- El paquete no es autónomo: requiere los directorios hermanos `LynnReal-Omni-2-base` y `Lynnreal-Omni-2-8-step-distil-lora` y el repositorio de inferencia de LynnReal para funcionar.
- La licencia es mixta y dependiente del componente: las contribuciones de LynnReal son MIT, los pesos del upsampler son Apache-2.0 y el material derivado de MiniMax H3 está sujeto a la MiniMax H3 Community License Agreement, lo que puede restringir el uso comercial.
- No se documentan idiomas soportados ni capacidades multilingües.
- No se publican benchmarks, por lo que no hay evidencia cuantitativa de calidad frente a alternativas.
- El repositorio tiene 41 descargas y 0 likes, lo que indica una adopción muy limitada y escasa validación por parte de la comunidad.
- El tamaño de 39,3 GB y el uso de BF16 limitan el despliegue a hardware de gama alta; no se documentan opciones de cuantización.
- El condicionamiento en los tres forwards de regeneración es solo de texto en los modos de caja blanca, lo que puede limitar el control fino sobre la apariencia original en esos modos.
- Riesgo de sesgos y alucinación visual: no disponible en la información proporcionada.
- La fecha de creación del repositorio (2026-12-08) y la referencia al artículo arXiv:2612.11071 no permiten verificar la madurez del modelo con la información disponible.

## Enlaces

- [Hugging Face: stdstu123/Lynnreal-Omni-2-upscale-Regenerate](https://huggingface.co/stdstu123/Lynnreal-Omni-2-upscale-Regenerate)
- [Artículo: LynnReal-Omni 2.0 (arXiv:2612.11071)](https://huggingface.co/papers/2612.11071)
- [Repositorio de inferencia LynnReal](https://github.com/LynnReal-AI/LynnReal)
- [Release de pesos del upsampler LBH-123-AI Minimax H3 Latent Upscaler (pinned)](https://huggingface.co/LBH-123-AI/Minimax_h3_latent_Upscaler/tree/3f941d5d182014dd5c0a5e16330420ee2d4aa0c6)
- [Licencia del código LBH-123-AI](https://github.com/LBH-123-AI/Comfyui_Minimax_h3_latent_Upscaler/blob/main/LICENSE)
