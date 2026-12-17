# wertz6969/MOSSFET

## Resumen

MOSSFET es un VAE (autoencoder variacional) para modelos de difusion de imagen, publicado por el usuario wertz6969 en Hugging Face como reemplazo directo ("drop-in replacement") del VAE original del modelo OpenMOSS-Team/MOSS-Image-Base. El repositorio, de 0,9 GB, se etiqueta con las claves `vae`, `flux2` y `moss-image`, lo que indica que sigue la arquitectura de decodificador de FLUX.2 utilizada en la familia MOSS-Image.

El componente clave es que el decodificador es mas profundo que el decodificador estandar de FLUX.2, mientras que el codificador y el espacio latente permanecen sin cambios. Esto permite sustituir el VAE del pipeline de MOSS-Image sin reentrenar ni recalcular los latentes, pero obliga a cargarlo mediante la funcion `load_mossfet_vae` incluida en el repositorio en lugar de `AutoencoderKLFlux2.from_pretrained`.

Es relevante para desarrolladores que trabajan con pipelines de difusion basados en FLUX.2 y MOSS-Image y necesitan un decodificador alternativo con mayor profundidad, manteniendo compatibilidad binaria con el espacio latente existente. El modelo se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VAE (autoencoder variacional) para difusion de imagen, decodificador basado en FLUX.2 con mayor profundidad |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de imagen, no de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repositorio de 0,9 GB, libreria diffusers) |

## Arquitectura y entrenamiento

MOSSFET es un VAE destinado a la etapa de decodificacion de latentes en pipelines de difusion de imagen. Su diseno parte del VAE de FLUX.2 empleado en MOSS-Image, pero incrementa la profundidad del decodificador. El codificador y el espacio latente se mantienen identicos a los del modelo base OpenMOSS-Team/MOSS-Image-Base, lo que garantiza que los latentes generados por el modelo de difusion original puedan decodificarse directamente con MOSSFET.

No se dispone de informacion sobre el conjunto de datos de entrenamiento, el numero de pasos, la funcion de perdida ni si se aplicaron tecnicas de ajuste fino especificas. La model card solo indica que se trata de un reemplazo directo del VAE de OpenMOSS y que debe cargarse con `load_mossfet_vae` porque el decodificador no es compatible con la carga estandar de `AutoencoderKLFlux2.from_pretrained`.

## Capacidades

- Decodificacion de latentes a imagenes en pipelines de difusion basados en FLUX.2 y MOSS-Image.
- Reemplazo directo del VAE original de MOSS-Image sin cambios en el codificador ni en el espacio latente.
- Compatibilidad con el pipeline `pipeline_moss_image` de diffusers mediante `trust_remote_code=True`.
- Carga en precision mixta: el ejemplo de la model card usa `bfloat16` para el pipeline y `float32` para el VAE.
- No es un modelo de lenguaje: no genera texto, no soporta tool calling, agentes ni razonamiento multi-paso.
- No se documentan capacidades multilingues ni modos especiales (thinking, vision, audio).

## Casos de uso

- Sustitucion del VAE en inferencia de MOSS-Image: cargar MOSSFET con `load_mossfet_vae` en lugar del VAE por defecto para obtener decodificaciones con un decodificador mas profundo sin modificar el pipeline de difusion.
- Experimentacion con calidad de decodificacion: comparar imagenes generadas con el VAE original y con MOSSFET manteniendo fijos los latentes, para aislar el efecto del decodificador.
- Integracion en pipelines de diffusers personalizados: usar el repositorio como dependencia en flujos que ya emplean `pipeline_moss_image` y `trust_remote_code=True`.
- Prototipado de investigacion en VAEs de difusion: servir como punto de partida para estudiar el impacto de aumentar la profundidad del decodificador en la fidelidad de reconstruccion.
- Despliegue en entornos con GPU de consumo: el repositorio de 0,9 GB es manejable en tarjetas con poca VRAM si se carga en `bfloat16`/`float32` segun el ejemplo.
- Evaluacion comparativa de VAEs: incluir MOSSFET como variante en estudios de ablacion sobre decodificadores de FLUX.2.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repositorio pesa 0,9 GB y la model card sugiere cargar el VAE en `float32` y el resto del pipeline en `bfloat16`.
- GPU recomendadas: no disponibles; el ejemplo usa `pipe.to("cuda")` sin especificar modelo de GPU.
- Cabe en GPU de consumo: previsiblemente si, dado el tamano del repositorio (0,9 GB), aunque no se confirma en la documentacion.
- Opciones de despliegue: diffusers con `DiffusionPipeline.from_pretrained`, `custom_pipeline="pipeline_moss_image"` y `trust_remote_code=True`; carga del VAE mediante `load_mossfet_vae(snapshot_download("wertz6969/MOSSFET"))`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MOSSFET (wertz6969) | VAE para FLUX.2 / MOSS-Image | no disponible | no aplica | Apache 2.0 | Hugging Face, 0 descargas, 0 likes |
| VAE original de OpenMOSS-Team/MOSS-Image-Base | VAE para MOSS-Image | no disponible | no aplica | no disponible | Hugging Face (modelo base) |
| VAE estandar de FLUX.2 | VAE para FLUX.2 | no disponible | no aplica | no disponible | Hugging Face |

La comparativa se limita a la relacion con el modelo base y el VAE estandar de FLUX.2, ya que no se dispone de datos de parametros ni de rendimiento de las alternativas.

## Limitaciones y advertencias

- El decodificador es mas profundo que el de FLUX.2 estandar, por lo que no puede cargarse con `AutoencoderKLFlux2.from_pretrained`; es obligatorio usar `load_mossfet_vae`.
- El repositorio tiene 0 descargas y 0 likes, lo que indica que no ha sido validado por la comunidad.
- No se documentan datos de entrenamiento, evaluaciones ni comparativas de calidad frente al VAE original.
- No se especifican sesgos, riesgos de alucinacion ni limitaciones de idioma porque el modelo no es de texto.
- La licencia Apache 2.0 permite uso comercial, pero el modelo depende de `trust_remote_code=True` y de un pipeline personalizado (`pipeline_moss_image`), lo que implica revisar el codigo remoto antes de usarlo en produccion.
- La fecha de creacion del repositorio (2026-12-16) y la ausencia de documentacion adicional sugieren un proyecto experimental; conviene validar su comportamiento antes de integrarlo en flujos criticos.
- No se dispone de informacion sobre cuantizacion ni sobre requisitos de VRAM verificados.

## Enlaces

- Hugging Face: https://huggingface.co/wertz6969/MOSSFET
- Modelo base: https://huggingface.co/OpenMOSS-Team/MOSS-Image-Base
