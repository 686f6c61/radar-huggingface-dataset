# ostris/ostris_tokenizer_di16_v1

## Resumen
`ostris_tokenizer_di16_v1` es un tokenizador de imágenes discreto desarrollado por ostris (autor conocido en el ecosistema de difusión open source) que convierte una imagen en una rejilla de códigos enteros y viceversa, a razón de un token por cada bloque de 16×16 píxeles. Su propósito es permitir que un modelo autorregresivo o de masked-token genere imágenes del mismo modo que un modelo de lenguaje genera texto, manteniendo la longitud de secuencia corta (una imagen de 512 px ocupa 32×32 tokens) mientras cada posición transporta más información: 8 códigos por token, cada uno con un vocabulario de 64.000 entradas, lo que equivale a 127,7 bits por token.

Técnicamente no opera sobre píxeles, sino sobre el latente de `taef2`, el autoencoder convolucional de 2,7 M de parámetros destilado del VAE de FLUX.2 (compresión espacial 8x, 32 canales), que permanece congelado y cuyos pesos van embebidos en el propio archivo de pesos. Un transformer pequeño (12,7 M de parámetros) codifica el latente en códigos mediante Finite Scalar Quantization (FSQ) y un transformer mayor (115 M) reconstruye el latente a partir de los códigos. En total, 129 M de parámetros y un archivo fp16 de 258 MB.

Es relevante porque propone una alternativa práctica al tokenizador continuo clásico de los modelos de difusión: un espacio discreto de gran capacidad compatible con modelado autorregresivo, con la posibilidad de predecir los 48 dígitos subyacentes en lugar de un head de 64.000 clases, y con un diseño que reutiliza el espacio latente de FLUX.2 sin resamplear nada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Tokenizador discreto de imágenes: taef2 congelado + transformer encoder (4 bloques) + FSQ + transformer decoder (16 bloques) |
| Parámetros totales | 129 M (encoder 14 M, decoder 115 M; taef2 2,7 M congelado) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (tokenizador); rejilla de 32×32 tokens para 512 px y 64×64 para 1024 px |
| Tipos de cuantización | FSQ con niveles 8, 8, 8, 5, 5, 5 por código; 8 códigos por token; codebook de 64.000 por código |
| Idiomas soportados | no disponibles (modelo de imagen) |
| Licencia | apache-2.0 |
| Formato de pesos | archivo fp16 de 258 MB (checkpoint de entrenamiento en fp32), librería `diffusers` con `custom_code` |

## Arquitectura y entrenamiento
El pipeline es completamente determinista y sin resampling: la imagen `[B, 3, H, W]` pasa por el encoder de `taef2` (congelado) hasta un latente `[B, 32, H/8, W/8]`; ese latente se pliega 2×2 para obtener tokens de 128 valores por cada 16×16 px; un token encoder (capa lineal 128→512, 4 bloques transformer de anchura 512 con 8 cabezas, norm y proyección a 48 valores) produce la representación; finalmente FSQ aplica tanh y redondea cada valor a su rejilla de niveles, generando 8 índices por token con valores en 0..63999. La decodificación invierte el proceso: 48 lookups de embedding sumados a 768 dimensiones, 16 bloques transformer, unfold 2×2 y decoder de `taef2`. El encoder es deliberadamente pequeño porque el decoder concentra la capacidad (115 M frente a 14 M).

El autor no publica en la model card datos sobre el corpus de entrenamiento, número de tokens vistos ni si hubo etapas de RLHF o DPO, por lo que esos extremos quedan como no disponibles. Sí documenta una propiedad técnica relevante: cada token son 48 dígitos en rejillas de 8, 8, 8, 5, 5 y 5 niveles, lo que permite a un modelo situado encima predecir esos dígitos en lugar de un head de 64.000 clases, reduciendo drásticamente el coste de la capa de salida. La precisión afecta a los índices (99,6 % de coincidencias en fp32, 95 % en fp16 y 85 % en bf16 frente al modelo fp32 de referencia) pero no a la calidad de reconstrucción, que se mantiene idéntica en fp16, bf16 y fp32.

## Capacidades
- Codificación y decodificación de imágenes a tokens discretos con compresión espacial de 16x y 127,7 bits por token.
- Modo latente sin píxeles: `encode_latent` y `decode_latent` operan directamente sobre el latente de `taef2`, con `tae.encode` y `tae.decode` como pasos opcionales.
- Vocabulario reducido opcional mediante `indices_to_codes` y `codes_to_indices`, que exponen los 48 dígitos subyacentes en rejillas de niveles.
- Compatibilidad con modelado autorregresivo y masked-token para generación de imágenes.
- Integración con `diffusers` mediante `AutoModel.from_pretrained` con `trust_remote_code`.
- No es un modelo generativo por sí mismo: no produce texto, código, visión ni tool calling; es un componente de tokenización.

## Casos de uso
- Generación de imágenes autorregresiva: usar el tokenizador como capa de entrada y salida de un transformer de lenguaje adaptado a tokens visuales, siguiendo el esquema de modelos tipo Cosmos DI16x16, con secuencias de 1.024 tokens para 512 px.
- Modelos de masked-token para inpainting y edición: predecir los índices de las regiones enmascaradas de una imagen y decodificar el resultado, aprovechando que cada posición lleva 8 códigos y el decoder necesita todos.
- Entrenamiento con vocabulario reducido: predecir los 48 dígitos FSQ en lugar de un head de 64.000 clases, lo que reduce parámetros y memoria en la capa de salida y facilita el entrenamiento en GPUs de gama media.
- Investigación en espacio latente de FLUX.2: usar `encode_latent` y `decode_latent` para trabajar directamente en el latente de `taef2` sin pasar por píxeles, útil para experimentos de compresión y cuantización.
- Construcción de datasets de tokens visuales: codificar un corpus de imágenes en una única precisión (recomendado fp32 o fp16) para garantizar coherencia de índices, con 8.192 índices por imagen de 512 px.
- Prototipado rápido en una sola GPU: el modelo completo ocupa 258 MB en fp16 y el encoder de `taef2` va embebido, por lo que no requiere descargas adicionales ni infraestructura de difusión.
- Evaluación de reconstrucción: comparar PSNR entre precisiones o entre variantes de tokenizador usando el par encode/decode como referencia reproducible.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta métricas internas de fidelidad de índices y reconstrucción:

| Ejecución | Índices que coinciden con fp32 | PSNR medio (64 imágenes) |
|---|---|---|
| fp32 | 99,6 % | referencia |
| fp16 | 95 % | igual al fp32 (±0,01 dB) |
| bf16 | 85 % | igual al fp32 |

El peor caso individual se mueve 0,02 dB en fp32 y 0,17 dB en fp16 respecto a la referencia.

## Requisitos de hardware
- VRAM estimada: inferior a 1 GB en fp16 para el modelo completo (258 MB de pesos más activaciones); el latente de `taef2` para 1024 px es de `[B, 32, 128, 128]`, lo que domina el consumo en lotes grandes.
- GPU recomendadas: cualquier GPU con soporte fp16; el autor señala que fp16 es 2 a 3,5 veces más rápido que fp32 a 1024 px o en lotes, con la mitad de memoria.
- Cabe holgadamente en GPU de consumo (RTX 3060, RTX 4090, etc.); en CPU conviene dejar el `torch_dtype` por defecto (fp32), ya que fp16 es mucho más lento.
- Opciones de despliegue: `diffusers` con `AutoModel.from_pretrained(..., trust_remote_code=True)`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: no disponibles de forma numérica; solo la comparación relativa fp16 frente a fp32 mencionada arriba.

## Comparativa con modelos similares

| Modelo | Tipo | Compresión espacial | Tokens por bloque | Vocabulario | Licencia |
|---|---|---|---|---|---|
| ostris_tokenizer_di16_v1 | Tokenizador discreto FSQ sobre latente taef2 | 16x | 8 códigos | 64.000 por código (48 dígitos FSQ) | Apache 2.0 |
| Cosmos DI16x16 | Tokenizador discreto de imagen | 16x | no disponible | no disponible | no disponible |
| Tokenizador continuo de FLUX.2 VAE | VAE continuo | 8x | latente continuo de 32 canales | no aplica | no disponible |

La comparación con Cosmos DI16x16 se limita a la rejilla de tokens, que el autor cita como referencia (32×32 tokens para 512 px). No se dispone de datos de rendimiento ni de licencia de los alternativos en la información proporcionada.

## Limitaciones y advertencias
- Los lados de la imagen deben ser múltiplos de 16; no hay manejo documentado de otras resoluciones.
- Los 8 códigos de un token no están ordenados de grueso a fino: son 8 slots de un mismo vector y el decoder necesita todos, lo que impide truncar o reordenar códigos sin degradar la reconstrucción.
- La codificación termina en un redondeo FSQ, por lo que distintas precisiones producen índices distintos (85 % de coincidencia en bf16); mezclar índices de distintas precisiones en un mismo dataset introduce ruido, y el autor recomienda codificar cada dataset en una sola precisión.
- El latente reconstruido solo se ha decodificado con `taef2`; no hay garantía documentada de compatibilidad con el VAE completo de FLUX.2.
- `taef2` es un autoencoder destilado, por lo que la fidelidad de reconstrucción está acotada por ese componente y no por el tokenizador.
- No se documentan sesgos, composición del dataset de entrenamiento ni evaluaciones de seguridad; al ser un componente de tokenización, los sesgos del sistema final dependerán del modelo generativo que se sitúe encima.
- La licencia Apache 2.0 permite uso comercial, pero el modelo requiere `trust_remote_code=True`, lo que implica ejecutar código del repositorio y conviene auditar antes de desplegar en producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta y fue creado en diciembre de 2026; es un artefacto reciente sin validación comunitaria.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/ostris/ostris_tokenizer_di16_v1
- taef2 (autoencoder congelado): https://huggingface.co/madebyollin/taef2
- Repositorio taesd: https://github.com/madebyollin/taesd
