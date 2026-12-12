# sfumato-ai/MAGI-2-preview-safetensors

## Resumen

MAGI-2-preview-safetensors es un repositorio de conversión de pesos publicado por Sfumato que empaqueta en formato `.safetensors` los dos componentes VAE del modelo de generación de vídeo MAGI-2 Preview de SandAI. No se trata de un modelo generativo completo, sino de una distribución limpia (sin pickles) de los checkpoints `turbo_vae/checkpoint.ckpt` y `Wan2.2_VAE.pth` que el repositorio original `sand-ai/MAGI-2-preview` servía en formato PyTorch legacy. El objetivo es permitir la inferencia nativa en C++/CUDA mediante el motor `tela`, también desarrollado por Sfumato.

El repositorio contiene únicamente dos ficheros de pesos: el decodificador TurboVAED (80 tensores en BF16, 205 MB) extraído del `ema_state_dict` del checkpoint de entrenamiento, y el VAE de vídeo de Wan2.2 (196 tensores en F32, 2,7 GB) convertido de forma lossless desde el `.pth` original. Ambos componentes están liberados upstream bajo licencia Apache 2.0, uno por SandAI y otro por Alibaba Wan-AI, y este repositorio los redistribuye manteniendo esa misma licencia.

La relevancia es práctica: el ecosistema de generación de vídeo con modelos tipo Wan 2.2 depende de VAEs que en muchos repositorios se distribuyen como checkpoints de entrenamiento con estado de optimizador y discriminador, lo que infla el tamaño y complica la carga segura. Esta conversión elimina ese lastre y verifica la equivalencia numérica (diferencia máxima absoluta de 0.0 frente al EMA en BF16), lo que la hace útil para pipelines de producción que requieren pesos deterministas y auditables.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VAE convolucional (decodificador TurboVAED y VAE de vídeo Wan2.2); no es un transformer generativo |
| Parametros totales | no disponible (no se indica recuento de parámetros; se detalla número de tensores: 80 y 196) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión/vídeo, sin contexto textual) |
| Tipos de cuantizacion | BF16 para TurboVAED; F32 para Wan2.2 VAE; soporte de cuantización INT8 group-64 vía `tela quantize` para otros componentes del pipeline |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16 y F32); configuración JSON auxiliar |
| Tamano del repo | 3,0 GB |
| Tensores TurboVAED | 80 (BF16, 205 MB) |
| Tensores Wan2.2 VAE | 196 (F32, 2,7 GB) |
| Modelos base | sand-ai/MAGI-2-preview, Wan-AI/Wan2.2-TI2V-5B |
| Pipeline | image-text-to-video |

## Arquitectura y entrenamiento

Los dos componentes distribuidos son VAEs, no modelos de difusión completos. El primero, TurboVAED, es un decodificador VAE entrenado por SandAI cuyo estado se extrae del `ema_state_dict` del checkpoint de entrenamiento original (`1,87 GB`), que incluía estado del optimizador y del discriminador. La conversión elimina el prefijo `module.`, serializa los 80 tensores del decodificador en BF16 y conserva la configuración `TurboV3-Wan22-TinyShallow_7_7.json` sin modificar. La verificación reportada es una diferencia máxima absoluta de `0.0` frente a `ema_state_dict[k].to(torch.bfloat16)` en los 80 tensores, lo que garantiza equivalencia numérica con el original.

El segundo componente es el VAE de vídeo de Wan2.2 (Wan-AI), convertido de forma lossless desde `Wan2.2_VAE.pth` (`2,7 GB`) a F32 safetensors con los 196 tensores intactos. No se documentan en la información disponible los datos de entrenamiento (número de tokens, composición del dataset, uso de RLHF/DPO) de ninguno de los dos VAEs, ni innovaciones técnicas más allá de la propia conversión de formato y la cuantización INT8 group-64 que ofrece la herramienta `tela` para los componentes de difusión del pipeline (Preview, Refiner y el text encoder Qwen3.5-27B). El modelo base Wan2.2-TI2V-5B sugiere un pipeline text/image-to-video de 5B parámetros, pero los detalles arquitectónicos de ese modelo no se detallan en la información proporcionada.

## Capacidades

- Decodificación de latentes a vídeo: el VAE de Wan2.2 reconstruye fotogramas a partir de representaciones latentes en un pipeline image-text-to-video.
- Decodificación turboalimentada: TurboVAED actúa como decodificador rápido dentro del pipeline MAGI-2 Preview, reduciendo pasos de decodificación frente a un VAE estándar.
- Integración con audio: el pipeline completo de MAGI-2 Preview incluye un VAE de audio (`stable-audio-open-1.0`), aunque ese componente no se redistribuye en este repositorio.
- Inferencia nativa en C++/CUDA mediante el motor `tela`, sin dependencia de PyTorch en tiempo de ejecución.
- Cuantización INT8 group-64 de los componentes de difusión del pipeline (Preview, Refiner, text encoder Qwen3.5-27B) a través de `tela quantize`.
- Renderizado a 1080p con refinador y VAE de audio según el ejemplo de uso documentado (`--size 1088x1344 --frames 73 --steps 25`).
- No soporta tool calling, function calling, agentes ni razonamiento multi-step: no es un modelo de lenguaje.
- Capacidades multilingües: no disponibles (el prompt textual se procesa mediante el text encoder Qwen3.5-27B del pipeline, no por estos VAEs).

## Casos de uso

- Producción de vídeo generativo con pesos auditables: el formato safetensors elimina el riesgo de ejecución de código arbitrario asociado a pickles en checkpoints `.ckpt`/`.pth`, lo que facilita su adopción en entornos con políticas de seguridad estrictas.
- Despliegue en el motor `tela`: equipos que quieran ejecutar MAGI-2 Preview con inferencia nativa C++/CUDA pueden descargar estos VAEs y evitar la conversión manual desde PyTorch.
- Pipelines de generación image-to-video con audio: combinando estos VAEs con los componentes de difusión de `sand-ai/MAGI-2-preview` se obtiene un flujo completo de vídeo con audio sincronizado a partir de una imagen de referencia.
- Reducción de huella en disco y memoria: el TurboVAED en BF16 ocupa 205 MB frente a los 1,87 GB del checkpoint original, lo que abarata el almacenamiento y la carga en memoria durante la decodificación.
- Cuantización para hardware limitado: la herramienta `tela quantize` permite generar checkpoints INT8 group-64 de los componentes de difusión, reduciendo requisitos de VRAM para servir el pipeline en GPUs de gama alta consumer.
- Reproducibilidad de investigación: al verificar diferencia numérica cero frente al EMA original, estos pesos sirven para replicar resultados de papers o benchmarks que usen MAGI-2 Preview sin depender del checkpoint de entrenamiento.
- Integración en herramientas de terceros compatibles con safetensors: cualquier framework que cargue VAEs en este formato (no solo `tela`) puede consumir estos ficheros, siempre que respete la configuración JSON de TurboVAED.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para los VAEs: el Wan2.2 VAE en F32 ocupa 2,7 GB en disco y requiere al menos esa cantidad en VRAM para carga completa; el TurboVAED en BF16 ocupa 205 MB. El pipeline completo (Preview + Refiner + text encoder Qwen3.5-27B + VAEs) excede ampliamente estos valores, aunque no se detalla la VRAM total necesaria en la información disponible.
- GPUs recomendadas: no disponible de forma explícita; el ejemplo de render a 1088x1344 con 73 fotogramas y 25 pasos sugiere GPUs de datacenter (A100, H100) o consumer de gama alta (RTX 4090) para el pipeline completo.
- Cabe en GPU consumer: los VAEs por separado sí caben en cualquier GPU con 4 GB o más; el pipeline completo requiere cuantización INT8 group-64 para reducir huella.
- Opciones de despliegue: motor `tela` (C++/CUDA) es el soportado de forma nativa; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI (no aplican a un VAE de vídeo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano pesos | Formato | Licencia | Uso |
|---|---|---|---|---|---|
| sfumato-ai/MAGI-2-preview-safetensors | VAEs (TurboVAED + Wan2.2 VAE) | 3,0 GB repo (205 MB + 2,7 GB) | safetensors BF16/F32 | Apache 2.0 | Inferencia nativa en `tela` |
| sand-ai/MAGI-2-preview | Pipeline completo MAGI-2 Preview | no disponible | `.ckpt`/`.pth` + safetensors | Apache 2.0 | Pipeline original con checkpoints legacy |
| Wan-AI/Wan2.2-TI2V-5B | Modelo image-text-to-video (5B) | no disponible | no disponible | Apache 2.0 | Generación de vídeo base |

La comparativa se limita a los tres repositorios citados en la información disponible; no se han identificado alternativas de conversión equivalentes de estos VAEs.

## Limitaciones y advertencias

- No es un modelo generativo autónomo: sin los componentes de difusión (Preview, Refiner) y el text encoder, estos VAEs no producen vídeo por sí solos.
- El repositorio no redistribuye el VAE de audio (`stable-audio-open-1.0/model.safetensors`), que queda sujeto a su licencia upstream y debe descargarse por separado.
- La licencia Apache 2.0 se aplica a los dos VAEs redistribuidos; otros componentes del pipeline MAGI-2 Preview pueden tener condiciones distintas.
- La verificación de equivalencia se limita al EMA en BF16 del TurboVAED; no se documenta verificación equivalente para el Wan2.2 VAE más allá de la conversión lossless F32.
- Riesgo de alucinación: no aplica en el sentido de un LLM, pero la calidad del vídeo generado depende del pipeline completo y de los prompts, no de estos VAEs.
- Sesgos conocidos: no disponibles; los sesgos del sistema completo vendrían del dataset de entrenamiento de los modelos de difusión, no documentado aquí.
- Dependencia de la herramienta `tela`: el flujo de uso documentado está acoplado a este motor; otros frameworks pueden requerir adaptaciones para cargar la configuración JSON de TurboVAED.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema muy incipiente, sin validación comunitaria amplia.
- Fechas de creación y actualización (2026-12-11) posteriores a la fecha habitual de consulta: verificar disponibilidad y vigencia antes de integrar en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/sfumato-ai/MAGI-2-preview-safetensors
- Modelo base SandAI: https://huggingface.co/sand-ai/MAGI-2-preview
- Modelo base Wan-AI: https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B
- Motor de inferencia `tela`: https://github.com/sfumato-ai/tela
- Perfil del autor Sfumato: https://huggingface.co/sfumato-ai
