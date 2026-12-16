# Titanfrm/Qwen-Image-Edit-Diffusers-BU

## Resumen

Qwen-Image-Edit-Diffusers-BU es un repositorio de conversión y empaquetado en formato Diffusers de los modelos Qwen-Image-Edit-Rapid-AIO, desarrollados originalmente por Phr00t. Se trata de conversiones *transformer-only* del modelo de edición de imágenes Qwen-Image-Edit, con pesos en safetensors troceados en ficheros de unos 5 GB con su índice correspondiente, listos para cargarse con `from_pretrained(..., subfolder=...)` desde la librería Diffusers.

El repositorio agrupa múltiples versiones (V.1 a V.23 y sucesivas), cada una en su propia carpeta, construidas sobre dos modelos base distintos: Qwen-Image-Edit-2509 (versiones V.1 a V.14.x) y Qwen-Image-Edit-2511 (V.15 en adelante). No incluye el text encoder, tokenizer, processor ni VAE, que deben cargarse desde el modelo base correspondiente. Su relevancia radica en facilitar el uso directo en pipelines de Diffusers sin necesidad de re-cuantizar ni convertir manualmente los pesos originales.

El tamaño total del repositorio es de 796,8 GB, y la licencia declarada es Apache-2.0. La mayoría de versiones están etiquetadas como NSFW (solo para adultos), salvo V.15 y las carpetas con sufijo `-SFW`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion (QwenImageTransformer2DModel) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos copiados sin re-cuantizar, en bfloat16 segun el ejemplo de uso) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (trozos de ~5 GB con fichero de indice) |

## Arquitectura y entrenamiento

El modelo es un transformer de difusion para edicion de imagenes (pipeline `image-to-image`), compatible con `QwenImageEditPlusPipeline` y `QwenImageTransformer2DModel` de Diffusers. Cada version del repositorio contiene unicamente el transformer y su `config.json`, con los tensores copiados tal cual desde los ficheros originales de Phr00t, sin re-cuantizacion, y verificados para que los nombres de tensor coincidan exactamente con los esperados por Diffusers.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo tecnicas como RLHF o DPO. Los modelos base subyacentes son Qwen-Image-Edit-2509 y Qwen-Image-Edit-2511, ambos bajo licencia Apache-2.0. El repositorio es un reempaquetado y no esta afiliado ni a Phr00t ni al equipo de Qwen.

## Capacidades

- Edicion de imagenes a partir de una imagen de entrada y una instruccion en texto (pipeline image-to-image).
- Carga selectiva de versiones mediante `subfolder` en `from_pretrained`.
- Compatibilidad directa con la libreria Diffusers y con el pipeline `QwenImageEditPlusPipeline`.
- Variantes con distintos numeros de pasos de inferencia (por ejemplo `V.1-8step`, `V.9-Lite`), orientadas a acelerar la generacion.
- Versiones separadas por contenido: SFW (`V.15` y carpetas `-SFW`) y NSFW (resto de versiones).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni soporte multilingue explicito.

## Casos de uso

- Edicion fotografica asistida: el modelo recibe una imagen y una instruccion de texto para aplicar cambios localizados (retocado, sustitucion de objetos, ajuste de estilo) mediante el pipeline image-to-image de Diffusers.
- Prototipado rapido en investigacion: las variantes con pocos pasos (`V.1-8step`, `V.9-Lite`) permiten iterar sobre pipelines de edicion de imagen con menor coste de inferencia.
- Integracion en flujos de trabajo con Diffusers: al estar empaquetado como `QwenImageTransformer2DModel`, se puede insertar en scripts y pipelines existentes sin conversiones adicionales.
- Generacion de variaciones controladas: a partir de una imagen base, producir ediciones consistentes combinando el transformer de una version concreta con el VAE y el text encoder del modelo base.
- Evaluacion comparativa de versiones: el repositorio permite cargar distintas versiones (V.1 a V.23) y comparar resultados sobre el mismo conjunto de imagenes e instrucciones.
- Contenido creativo para adultos (solo versiones NSFW): edicion de imagenes con contenido para mayores de edad, bajo responsabilidad del usuario.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; depende del modelo base y del numero de pasos.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: Diffusers (pipeline `QwenImageEditPlusPipeline` con `QwenImageTransformer2DModel`), cargando el transformer desde el `subfolder` de la version deseada y el resto de componentes desde el modelo base.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen-Image-Edit-Diffusers-BU | no disponible | no disponible | no disponible | apache-2.0 | Hugging Face (repo de 796,8 GB) |
| Qwen/Qwen-Image-Edit-2509 (base) | no disponible | no disponible | no disponible | apache-2.0 | Hugging Face |
| Qwen/Qwen-Image-Edit-2511 (base) | no disponible | no disponible | no disponible | apache-2.0 | Hugging Face |
| Phr00t/Qwen-Image-Edit-Rapid-AIO (original) | no disponible | no disponible | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias

- La mayoria de versiones estan etiquetadas como NSFW (solo para adultos); solo `V.15` y las carpetas `-SFW` son SFW.
- El repositorio no incluye text encoder, tokenizer, processor ni VAE: es obligatorio cargarlos desde el modelo base correspondiente (2509 o 2511).
- El tamano del repositorio (796,8 GB) implica requisitos de almacenamiento muy elevados si se descargan todas las versiones.
- Riesgo de alucinacion y sesgos: no disponible en la informacion proporcionada.
- Restricciones de licencia: Apache-2.0, aunque el uso de versiones NSFW queda bajo responsabilidad del usuario.
- El repositorio es un reempaquetado no oficial y no esta afiliado a Phr00t ni al equipo de Qwen.
- No se documentan idiomas soportados ni limitaciones de contexto.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Titanfrm/Qwen-Image-Edit-Diffusers-BU
- Modelo original de Phr00t: https://huggingface.co/Phr00t/Qwen-Image-Edit-Rapid-AIO
- Modelo base Qwen-Image-Edit-2509: https://huggingface.co/Qwen/Qwen-Image-Edit-2509
- Modelo base Qwen-Image-Edit-2511: https://huggingface.co/Qwen/Qwen-Image-Edit-2511
