# Xylolabs/Pine-1-Tenstorrent-Tensix

## Resumen

Pine-1-Tenstorrent-Tensix es la distribucion empaquetada para hardware Tenstorrent del modelo multimodal Pine-1, desarrollado por Xylolabs. No se trata de un modelo nuevo, sino de una conversion de pesos del checkpoint original Pine-1 a los formatos de bloque flotante que consumen las unidades Tensix de Tenstorrent (tt-metal y TT-NN). El paquete cubre las 40 capas del modelo de lenguaje, la tabla n-gram PLE de la capa 2, el codificador de vision y la cabeza nativa de prediccion multi-token (MTP), con los tensores cuantizados almacenados directamente como tiles de 32x32.

El modelo subyacente, Pine-1, es un Mixture-of-Experts multimodal de 35.000 millones de parametros totales con 3.000 millones activos por token, mas una tabla de embeddings n-gram de 20.000 millones. Emplea una arquitectura hibrida que combina Gated DeltaNet y atencion dispersa (sparse attention), con un codificador de vision y una ventana de contexto de hasta 1.048.576 tokens. Esta afinado a partir de Qwen4-35B-A3B para razonamiento, codigo y uso de herramientas en coreano e ingles.

La relevancia de este repositorio es de infraestructura: ofrece dos carpetas empaquetadas (`bfp8-packed` de 80,891 GB y `bfp4-packed` de 64,383 GB) calibradas con OBS de Hessiano completo, busqueda de exponentes y descenso por coordenadas, con cero errores de ida y vuelta en la rejilla de cuantizacion. Permite ejecutar el modelo en aceleradores Tenstorrent sin recompilar los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida (Gated DeltaNet + sparse attention) + codificador de vision + MTP nativo |
| Parametros totales | 35B (+ 20B de embedding n-gram) |
| Parametros activos | 3B por token |
| Longitud de contexto | 1.048.576 tokens (max position embeddings) |
| Tipos de cuantizacion | bfloat8_b, bfloat4_b (block-floating-point Tensix) |
| Idiomas soportados | Coreano e ingles (segun el modelo base) |
| Licencia | Apache-2.0 |
| Formato de pesos | Tiles TT-NN empaquetados (`tensix-bfp-tiles` v1); unpack bit-exacto a safetensors BF16 |

## Arquitectura y entrenamiento

Pine-1 se construye sobre Qwen4-35B-A3B con 40 capas organizadas como `10 x (3 x Gated DeltaNet + 1 x Sparse Attention)`, dimension oculta de 2.048, 32 cabezas V / 16 QK en Gated DeltaNet (dim 128) y 16 Q / 2 KV en la atencion dispersa (dim 256). El MoE tiene 256 expertos enrutados con 8 activos mas 1 compartido (dim 512), vocabulario de 248.320 tokens con LM head no atada, y una cabeza MTP de 31 tensores con K=1..3 para decodificacion especulativa. El post-entrenamiento incluye SFT en coreano e ingles y RL verificable.

Este repositorio concreto no entrena, solo cuantiza: aplica calibracion Full-Hessian OBS, busqueda de exponentes y descenso por coordenadas para mapear las matrices a tiles de 32x32 en `bfloat8_b` y `bfloat4_b`. En `bfp4-packed` los expertos MoE enrutados, la tabla PLE y los expertos MTP van en bfloat4_b, mientras que las proyecciones densas, `lm_head` y las lineales densas MTP se mantienen en bfloat8_b; los tensores de control y `model.visual.*` quedan en bf16.

## Capacidades

- Generacion de texto y razonamiento en coreano e ingles.
- Generacion de codigo y matematicas (afinado para coding y reasoning).
- Procesamiento de imagen y texto (pipeline `image-text-to-text` con codificador de vision).
- Uso de herramientas y function calling (tool use entrenado en el modelo base).
- Decodificacion especulativa mediante la cabeza MTP nativa (K=1..3).
- Contexto ultralargo de hasta 1.048.576 tokens.
- Modo de razonamiento con etiquetas think (heredado del modelo base Qwen4).

## Casos de uso

- Despliegue en aceleradores Tenstorrent: cargar `bfp4-packed/` o `bfp8-packed/` directamente con `tensix-runner` para servir Pine-1 en hardware Tensix sin conversion adicional de pesos.
- Atencion al cliente multilingue coreano-ingles: conversaciones multi-turno con contexto largo gracias a la ventana de 1M tokens.
- Procesamiento de documentos con imagen y texto: usar el codificador de vision para extraer y razonar sobre capturas, diagramas o formularios combinados con texto.
- Generacion de codigo asistida: integrar el modelo en pipelines de desarrollo aprovechando su entrenamiento en coding y tool calling.
- Agentes multi-paso: la cabeza MTP y el soporte de tool use permiten bucles de razonamiento y llamadas a funciones encadenadas.
- Investigacion en cuantizacion: comparar las metricas KL de `bfp8-packed` frente a `bfp4-packed` para estudiar el impacto de la cuantizacion block-floating-point en un MoE multimodal.
- Reproduccion bit-exacta en `transformers`: desempaquetar a BF16 safetensors con `tensix_bfp.packed` para validar resultados fuera de hardware Tenstorrent.

## Benchmarks y rendimiento

Metricas de fidelidad de la cuantizacion publicadas en la model card (divergencia KL frente al checkpoint original y acuerdo top-1):

| Carpeta | Tamano empaquetado (GB) | WikiText-2 KL | top-1 | Chat KL | Held-out KL | top-1 | Answer check |
|---|---|---:|---:|---:|---:|---:|---:|
| `bfp8-packed/` | 80,891 | 0,018434 | 94,13% | 0,020351 | 0,017130 | 94,43% | 7/7 |
| `bfp4-packed/` | 64,383 | 0,052709 | 90,01% | 0,059267 | 0,061261 | 90,63% | 7/7 |

No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: aceleradores Tenstorrent con unidades Tensix (tt-metal / TT-NN), no GPU convencionales.
- VRAM/espacio: `bfp4-packed` ocupa 64,383 GB y `bfp8-packed` 80,891 GB; el repo completo son 145,2 GB.
- No esta pensado para GPU de consumo; requiere el stack `tensix-runner` para carga directa.
- Despliegue alternativo: desempaquetar a BF16 safetensors y usar `transformers` (requiere memoria para un modelo de 35B en BF16, muy por encima de GPU de consumo).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Pine-1-Tenstorrent-Tensix (este) | 35B totales / 3B activos | 1.048.576 | Apache-2.0 | Pesos Tenstorrent empaquetados |
| Xylolabs/Pine-1 (base) | 35B totales / 3B activos | 1.048.576 | Apache-2.0 | Safetensors BF16 |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos | no disponible | no disponible | Safetensors |

Los tres comparten la misma arquitectura base; la diferencia principal es el formato de pesos y el hardware objetivo. No hay datos de rendimiento comparativo de capacidades en la informacion disponible.

## Limitaciones y advertencias

- Solo incluye pesos empaquetados para Tensix; no es cargable directamente en `transformers` sin desempaquetar.
- Idiomas limitados a coreano e ingles segun el modelo base; el rendimiento en castellano no esta documentado.
- Riesgo de alucinacion inherente al modelo base; no se han publicado evaluaciones de sesgo en esta informacion.
- La cuantizacion bfloat4_b degrada la fidelidad (KL de 0,0527 frente a 0,0184 en bfloat8_b); elegir el formato segun tolerancia a la perdida.
- Requiere el ecosistema Tenstorrent (tt-metal, TT-NN) y herramientas propias (`tensix-runner`, `tensix-bfp-gptq`).
- Licencia Apache-2.0 permite uso comercial, pero conviene revisar el archivo NOTICE del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Pine-1-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Xylolabs/Pine-1
- Modelo original Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- GitHub de Xylolabs: https://github.com/XylolabsInc
- Web de Xylolabs: https://xylolabs.com/en/
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
