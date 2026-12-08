# synthetic-minds/Hy-4_Astral_NVFP4

## Resumen

Hy-4_Astral_NVFP4 es una compilación cuantizada en precisión mixta del modelo multimodal `tencent/Hy4-flash`, publicada por el laboratorio Synthetic Minds. No se trata de un modelo entrenado desde cero, sino de una conversión de pesos orientada a inferencia eficiente sobre hardware NVIDIA Blackwell. El modelo subyacente es un transformer autorregresivo de tipo Mixture-of-Experts (MoE) con capacidades de entrada de texto e imagen y salida de texto, desarrollado por el equipo Hy de Tencent.

La relevancia de esta ficha radica en la reducción de huella de memoria: el checkpoint BF16 original ocupa aproximadamente 440 GB y la versión FP8 de Tencent unos 287 GB, mientras que esta build NVFP4 se queda en 164,7 GB (153,4 GiB). Esa compresión permite desplegar un modelo de aproximadamente 220 000 millones de parámetros totales con unos 12 000 millones activos por token en sistemas con menos memoria agregada, a costa de requerir GPUs Blackwell y el contenedor de servicio específico.

La cuantización aplica NVFP4 a las capas MLP (expertos enrutados, experto compartido y MLP denso de la capa 0), FP8 E4M3 a las tablas de embedding Engram y mantiene el resto de componentes en BF16, incluyendo atención, indexador disperso, router, proyecciones latentes, torre de visión y el drafter DFly2. La licencia es la Tencent Hy License, no una licencia open source estándar, lo que condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autorregresivo Mixture-of-Experts (MoE) multimodal, con componentes Engram, vision y DFly2 |
| Parametros totales | ~220B (incluyendo Engram, vision y DFly2); 144.761.604.413 parametros reportados en safetensors |
| Parametros activos | ~12B por token (texto y vision) |
| Longitud de contexto | Hasta 1M tokens (1.048.576) segun la especificacion del modelo original |
| Tipos de cuantizacion | NVFP4 (MLPs, W4A4) + FP8 E4M3 (tablas Engram) + BF16 (resto); tambien existen variantes FP8 y BF16 del modelo base |
| Idiomas soportados | Ingles (en) segun la model card; no se detallan mas idiomas |
| Licencia | Tencent Hy License (license: other) |
| Formato de pesos | safetensors (transformers); checkpoint de 164,7 GB (153,4 GiB) |

## Arquitectura y entrenamiento

El modelo subyacente, `tencent/Hy4-flash`, es un transformer autorregresivo multimodal de tipo MoE. Segun la model card, cuenta con 512 expertos enrutados por capa con 16 activos por token, ademas de un experto compartido y un MLP denso en la capa 0. Incorpora tablas de embedding Engram en las capas 2, 12, 22 y 32 (165 millones de filas por 96 dimensiones), que funcionan como tablas de búsqueda por hash en lugar de multiplicaciones matriciales. También incluye una torre de visión para entradas de imagen y un drafter DFly2, presumiblemente para decodificación especulativa.

Esta build concreta no aporta información sobre el entrenamiento original: no se detallan el número de tokens, la composición del dataset ni si hubo RLHF o DPO. La model card se centra exclusivamente en el proceso de cuantización, realizado con NVIDIA ModelOpt 0.48.0 usando la configuración NVFP4 por defecto con reglas BF16. Los MLPs usan pesos y activaciones E2M1 (W4A4), con una escala de bloque FP8 E4M3 cada 16 elementos, una escala FP32 por tensor y escalas de entrada estáticas obtenidas por calibración. Los expertos enrutados se exportan como tensores separados con el layout esperado por los loaders NVFP4 MoE de ModelOpt, con nomenclatura `experts.N.gate_proj`, `experts.N.up_proj` y `experts.N.down_proj`, y entradas `weight`, `weight_scale`, `weight_scale_2` e `input_scale`.

## Capacidades

- Generación de texto y razonamiento multimodal: acepta entradas de texto e imagen y produce salida de texto.
- Procesamiento de imágenes mediante torre de visión integrada (pipeline `image-text-to-text`).
- Razonamiento multi-paso y conversación multi-turno, dado el pipeline conversacional declarado.
- Ventana de contexto de hasta 1M tokens en la especificación del modelo original, adecuada para documentos largos o historiales extensos.
- Inferencia eficiente con ~12B parámetros activos por token gracias al enrutamiento MoE.
- Decodificación especulativa mediante el componente DFly2 incluido en el checkpoint.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente: no disponible en la información proporcionada.
- Capacidades multilingües: la model card solo declara inglés; no se detallan otras lenguas.
- Modo thinking explícito y soporte de audio: no disponible en la información proporcionada.

## Casos de uso

- Document analysis a gran escala: la ventana de hasta 1M tokens permite ingerir informes, contratos o bases de código completas en una sola pasada, con salida de texto resumida o estructurada.
- Asistentes multimodales sobre imagen: al aceptar entradas de imagen y texto, puede emplearse en tareas de descripción, extracción de información de capturas o documentos escaneados y respuesta conversacional.
- Despliegue en infraestructura Blackwell de gama alta: pensado para servirse con el contenedor `vllm/vllm-openai:hy4-flash` en B200, B300, GB200 o GB300, donde la compresión NVFP4 reduce el número de GPUs necesarias frente al checkpoint BF16.
- Inferencia en estaciones RTX PRO y RTX 50 Series: la reducción a 164,7 GB abre la posibilidad de ejecutar el modelo en configuraciones de varias GPUs consumer/profesionales, aunque el tamaño sigue exigiendo agregación de memoria.
- Experimentación e investigación en cuantización: útil para estudiar el impacto de NVFP4 W4A4 y FP8 en un MoE multimodal grande, comparando con las variantes FP8 y BF16 del mismo modelo base.
- Pipelines conversacionales multi-turno: el pipeline declarado es conversacional, por lo que encaja en prototipos de atención al cliente o asistentes internos con contexto largo, siempre que se cumpla la licencia Tencent Hy.
- Evaluación comparativa de precisión: al mantener BF16 en atención, router y torre de visión, sirve para medir la degradación introducida únicamente en los MLPs cuantizados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el checkpoint completo ocupa 164,7 GB (153,4 GiB); la inferencia requiere al menos esa memoria agregada más overhead de runtime y KV cache, por lo que en la práctica se necesitan varios dispositivos o GPUs de memoria unificada muy grande.
- GPUs objetivo declaradas: NVIDIA RTX PRO, RTX 50 Series, B200, B300, GB10, GB200 y GB300. La build está diseñada específicamente para hardware Blackwell.
- Cabe en consumer GPU: no en una sola; el tamaño de 164,7 GB excede la VRAM de cualquier GPU consumer individual, aunque podría repartirse entre varias RTX 50 Series de gama alta.
- Opciones de despliegue: runtime recomendado `vllm/vllm-openai:hy4-flash` (vLLM); la librería declarada es transformers. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hy-4_Astral_NVFP4 (esta build) | ~220B totales, ~12B activos | 1M tokens | NVFP4 + FP8 + BF16 | Tencent Hy License | Hugging Face, 50 descargas |
| tencent/Hy4-flash (BF16) | ~220B totales, ~12B activos | 1M tokens | BF16 | Tencent Hy License | Hugging Face |
| tencent/Hy4-flash (FP8 de Tencent) | ~220B totales, ~12B activos | 1M tokens | FP8 | Tencent Hy License | Hugging Face |

No se dispone de datos de benchmarks ni de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Licencia restrictiva: la Tencent Hy License no es una licencia open source estándar; es imprescindible revisar sus términos antes de cualquier uso comercial.
- Dependencia de hardware: requiere GPUs NVIDIA Blackwell; no funcionará en arquitecturas anteriores como Ampere o Hopper sin conversión adicional.
- Dependencia de runtime: el despliegue recomendado usa un contenedor vLLM específico (`vllm/vllm-openai:hy4-flash`); otros runtimes pueden no soportar el layout NVFP4/FP8 de este checkpoint.
- Posible degradación por cuantización: los MLPs en NVFP4 W4A4 pueden perder precisión frente a BF16 o FP8; no se han publicado benchmarks que cuantifiquen esa pérdida.
- Idiomas: la model card solo declara inglés; el rendimiento en castellano u otras lenguas no está documentado.
- Riesgo de alucinación: no evaluado en la información disponible; aplicable el riesgo habitual de los modelos generativos.
- Sesgos: no documentados en la información proporcionada.
- Adopción muy baja: 50 descargas y 0 likes en el momento de la consulta, lo que implica escasa validación comunitaria.
- Modelo derivado: cualquier problema del modelo base `tencent/Hy4-flash` se hereda; esta build no documenta evaluación propia más allá de la cuantización.

## Enlaces

- Hugging Face (esta build): https://huggingface.co/synthetic-minds/Hy-4_Astral_NVFP4
- Modelo base: https://huggingface.co/tencent/Hy4-flash
- Licencia Tencent Hy: https://huggingface.co/tencent/Hy4-flash/blob/main/LICENSE
- Implementación de Tencent: https://github.com/Tencent-Hunyuan/Hy4-flash
- Web de Synthetic Minds: https://www.syntheticmindslab.com
- GitHub de Synthetic Minds: https://github.com/syntheticminds-lab
- X (empresa): https://x.com/syntheticminds2
- X (Tudor): https://x.com/tudoriustin_
- LinkedIn: https://www.linkedin.com/company/synthetic-minds-lab/
- Hugging Face (organización): https://huggingface.co/synthetic-minds
- Buy Me a Coffee: https://buymeacoffee.com/syntheticminds_lab
