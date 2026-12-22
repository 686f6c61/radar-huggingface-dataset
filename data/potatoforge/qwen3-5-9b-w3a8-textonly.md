# PotatoForge/qwen3.5-9b-w3a8-textonly

## Resumen

`PotatoForge/qwen3.5-9b-w3a8-textonly` es una cuantización GPTQ en formato W3A8 (pesos de 3 bits, activaciones de 8 bits) del codificador de texto Qwen3.5-9B que utiliza el pipeline de generación de imágenes MOSS-Image. Lo publica el usuario PotatoForge como derivado del fichero INT8 de Comfy-Org (`Comfy-Org/MOSS-Image`) y está pensado para entornos ComfyUI con VRAM muy ajustada: el fichero de pesos ocupa 3,78 GiB, frente a los 4,59 GiB de la variante W4A8 y los 9,08 GiB del INT8 original.

El modelo es exclusivamente un text encoder: se han eliminado la torre de visión, la cabeza `lm_head` y la cabeza MTP, de modo que no puede procesar imágenes ni generar texto de forma autónoma. Su función es convertir prompts de texto en embeddings que alimentan el modelo de difusión MOSS-Image. La cuantización afecta a 200 capas lineales mediante GPTQ con ConvRot, mientras que el token embedding permanece en INT8 sin cambios respecto al original.

Es relevante porque demuestra que es posible comprimir un codificador de 9B hasta menos de 4 GiB manteniendo una fidelidad razonable frente al INT8 de referencia (coseno medio por token de 0,979 y L2 relativa de 0,203 en 64 prompts de validación), lo que permite ejecutar el pipeline completo en GPUs de consumo de 6 GB como la GTX 1660 Super.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5-9B), cuantizado GPTQ en 200 capas lineales con ConvRot |
| Parametros totales | 9B (modelo base Qwen3.5-9B); fichero de pesos de 3,78 GiB |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | W3A8 (pesos 3 bits, activaciones 8 bits) en capas lineales; token embedding en INT8 |
| Idiomas soportados | No disponibles (la model card menciona pruebas con texto en inglés y chino) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (GPTQ) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-9B, un transformer denso de 9.000 millones de parámetros, y se obtiene por cuantización GPTQ del fichero INT8 distribuido por Comfy-Org para MOSS-Image. La cuantización W3A8 con ConvRot se aplica a 200 capas lineales; el token embedding se mantiene en INT8 sin modificar. Se han eliminado del checkpoint la torre de visión (`visual...`), la cabeza de lenguaje (`model.lm_head`) y la cabeza MTP, por lo que el fichero resultante es únicamente un codificador de texto.

El proceso de calibración de GPTQ utilizó 512 prompts, la mitad de ellos regulares y la otra mitad de contenido adulto. No se ha realizado ningún entrenamiento adicional ni ajuste fino: se trata exclusivamente de una compresión post-entrenamiento del codificador INT8 de referencia. La model card no detalla el dataset de preentrenamiento original de Qwen3.5-9B ni el número de tokens empleados.

## Capacidades

- Codificación de prompts de texto en embeddings para el pipeline MOSS-Image dentro de ComfyUI.
- Soporte de prompts en inglés y chino (según las pruebas de la model card con texto renderizado en imágenes).
- Integración directa con ComfyUI mediante `CLIPLoader` con tipo `moss_image`, sin nodos personalizados.
- Compatibilidad con la versión 0.49.0 de ComfyUI, que incorpora soporte `w3a8_int8`.
- No soporta entrada de imágenes (torre de visión eliminada).
- No soporta generación de texto (cabeza `lm_head` eliminada).
- No dispone de tool calling, razonamiento multi-paso ni modo thinking, al ser un encoder sin cabeza generativa.

## Casos de uso

- Generación de imágenes en GPUs de 6 GB: el fichero de 3,78 GiB permite cargar el text encoder de MOSS-Image en tarjetas como la GTX 1660 Super, donde el INT8 de 9,08 GiB no cabría junto al modelo de difusión. Es el escenario principal para el que se publicó.
- Pipelines de ComfyUI en producción con VRAM limitada: sustituye al encoder INT8 en flujos existentes cambiando únicamente el fichero en `ComfyUI/models/text_encoders` y seleccionando el tipo `moss_image` en `CLIPLoader`, sin modificar grafos ni instalar nodos adicionales.
- Renderizado de texto en imágenes (carteles, pizarras, rótulos): en las pruebas del autor, con 24 imágenes generadas a partir de seis prompts con texto en inglés o chino, la variante W3A8 GPTQ no produjo errores en el texto solicitado, igual que W4A8.
- Prototipado e iteración rápida en equipos de desarrollo modestos: al reducir el peso del encoder a menos de 4 GiB, es viable mantener el pipeline cargado en memoria mientras se prueban prompts y semillas, aunque el tiempo por prompt (unos 2,4 s en GTX 1660 Super) no mejora respecto a W4A8.
- Evaluación comparativa de cuantizaciones: sirve como referencia para medir el impacto de bajar de W4A8 a W3A8 en calidad de imagen generada, con métricas publicadas de L2 relativa (0,203 frente a 0,131) y coseno medio por token (0,979 frente a 0,991).
- Despliegue en entornos con almacenamiento restringido: el ahorro de 0,81 GiB respecto a W4A8 y de 5,3 GiB respecto a INT8 facilita distribuir el pipeline en contenedores o imágenes de disco pequeñas.

## Benchmarks y rendimiento

| Metrica | W4A8 GPTQ | W3A8 GPTQ |
|---|---:|---:|
| L2 relativa frente a INT8 (64 prompts, menor es mejor) | 0,131 | 0,203 |
| Coseno medio por token frente a INT8 | 0,991 | 0,979 |
| Imagenes con error en el texto solicitado (24 imagenes) | 0 de 24 | 0 de 24 |

Datos adicionales de la model card:

| Metrica | Valor |
|---|---|
| Tamano del fichero | 3,78 GiB (4,06 GB) |
| Tiempo por prompt en GTX 1660 Super 6 GB | ~2,4 s (igual que W4A8) |
| Comparativa W3A8 sin GPTQ (texto en imagenes) | 1 de 24 imagenes con error |

Las comparaciones se realizaron siempre contra el encoder INT8 de Comfy-Org, no contra los pesos BF16 originales. Las imágenes se evaluaron visualmente con un número reducido de prompts, un único checkpoint de MOSS-Image y dos LoRA de pocos pasos.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero de pesos ocupa 3,78 GiB; en la prueba del autor con una GTX 1660 Super de 6 GB, ComfyUI consumió casi toda la VRAM disponible tanto con W3A8 como con W4A8, por lo que no cabe esperar una gran reducción de VRAM en tarjetas de ese tamaño.
- GPU recomendadas: cualquier GPU con al menos 6 GB de VRAM para el pipeline completo; el autor solo verificó en GTX 1660 Super 6 GB.
- Cabe en GPU de consumo: sí, al menos en GTX 1660 Super 6 GB; no se han publicado pruebas en otras tarjetas.
- Opciones de despliegue: ComfyUI 0.49.0 o superior con soporte `w3a8_int8`, cargando el fichero en `ComfyUI/models/text_encoders` mediante `CLIPLoader` con tipo `moss_image`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, y no serían aplicables al ser un encoder sin cabeza generativa.
- Latencia y throughput: aproximadamente 2,4 segundos por prompt en GTX 1660 Super con 20 prompts largos tras la carga; el tiempo de carga no se ha medido.

## Comparativa con modelos similares

| Modelo | Tamano | Cuantizacion | Calidad frente a INT8 (L2 relativa) | Licencia |
|---|---:|---|---:|---|
| `qwen3.5_9b_int8_convrot` (Comfy-Org) | 9,08 GiB | INT8 | referencia | Apache-2.0 |
| `qwen3.5-9b-w4a8-textonly` (PotatoForge) | 4,59 GiB | W4A8 GPTQ | 0,131 | Apache-2.0 |
| **`qwen3.5-9b-w3a8-textonly` (PotatoForge)** | **3,78 GiB** | **W3A8 GPTQ** | **0,203** | **Apache-2.0** |

La variante W4A8 es la alternativa recomendada por el propio autor cuando hay espacio suficiente, ya que su salida se mantiene más cerca del encoder INT8. La variante W3A8 sin GPTQ también se evaluó en la model card (1 de 24 imágenes con error en texto, frente a 0 de 24 de la versión GPTQ), pero no se distribuye como fichero independiente en la información disponible.

## Limitaciones y advertencias

- Solo codifica texto: no acepta imágenes ni genera texto; ComfyUI mostrará avisos de pesos ausentes para `visual...` y `model.lm_head`, que son esperados.
- Todas las comparaciones de calidad se hicieron contra el encoder INT8, no contra los pesos BF16 originales de Qwen3.5-9B.
- La evaluación visual se realizó a ojo, con pocos prompts, un único checkpoint de MOSS-Image y dos LoRA de pocos pasos, por lo que los resultados no son concluyentes.
- La semilla puede alterar la imagen más que el cambio de encoder; si una imagen falla, conviene probar otra semilla antes de atribuirlo a la cuantización.
- En las pruebas aparecieron diferencias en detalles no especificados por el prompt (fondo, ropa, pose) y algún objeto extra no solicitado (una figura adicional en un prompt que pedía exactamente tres personas, en una de las semillas).
- El texto pequeño de cuerpo de periódico salió ilegible con las tres variantes y no se contabilizó en las métricas.
- La calibración de GPTQ incluyó un 50 % de prompts de contenido adulto, lo que puede influir en el comportamiento del encoder con ese tipo de entradas.
- El tiempo de carga no se midió y las pruebas de memoria y velocidad se limitaron a una única GPU (GTX 1660 Super 6 GB).
- Licencia Apache-2.0: permite uso comercial, pero se heredan las condiciones del modelo base Qwen3.5-9B y del fichero INT8 de Comfy-Org.
- No se dispone de información sobre sesgos, idiomas soportados ni longitud de contexto del modelo base en la documentación proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PotatoForge/qwen3.5-9b-w3a8-textonly
- Variante W4A8: https://huggingface.co/PotatoForge/qwen3.5-9b-w4a8-textonly
- Modelo base (encoder INT8 de Comfy-Org): https://huggingface.co/Comfy-Org/MOSS-Image
- Modelo original Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
