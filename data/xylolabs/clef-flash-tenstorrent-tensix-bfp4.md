# Xylolabs/clef-flash-Tenstorrent-Tensix-BFP4

## Resumen

Clef-flash-Tenstorrent-Tensix-BFP4 es una versión cuantizada del modelo Cloudflare/clef-flash, publicada por Xylolabs para su ejecución sobre aceleradores Tenstorrent Tensix (arquitecturas Wormhole y Blackhole). No se trata de un modelo generativo de propósito general, sino de un modelo de decisión y clasificación: recibe un estado estructurado (por ejemplo, los datos de una factura) junto con un conjunto de preguntas y devuelve, en una sola pasada forward, la distribución de probabilidad sobre las opciones permitidas de cada pregunta. El modelo base tiene 9.409.813.744 parámetros totales y el repositorio ocupa 19,1 GB.

La contribución principal de esta ficha es la cuantización en formato block floating point de 4 bits (bfloat4_b) aplicada a las proyecciones de atención, DeltaNet y MLP, manteniendo el resto de los pesos en bf16. El resultado empaquetado ocupa 9,12 GB y presenta una divergencia media de KL de 0,0084616933 frente al modelo en BF16, medida sobre 44 registros, 55 preguntas y 40 preguntas etiquetadas, con longitudes de contexto que van de 152 a 16.384 tokens.

Es relevante para quienes despliegan modelos de clasificación y decisión sobre hardware Tenstorrent, ya que permite ejecutar el backbone cuantizado directamente en TT-NN con el layout de matriz [in, out] y verificar la fidelidad de la cuantización mediante un round-trip a PyTorch. La licencia es Apache 2.0, igual que el modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con capas de atención y DeltaNet (según nombres de módulos del repo); modelo de decisión con cabecera de clasificación por pregunta |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | hasta 16.384 tokens en la evaluación publicada; máximo no especificado |
| Tipos de cuantizacion | bfloat4_b (BFP4) en atención, DeltaNet y MLP; bf16 en el resto; empaquetado alternativo en BFP8 |
| Idiomas soportados | inglés (en) y coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, con ficheros de configuración `quant4.json` y `model.safetensors.index.json`; scripts `pack_tensix.py` y `verify_grid.py` para empaquetado en hardware Tensix |

## Arquitectura y entrenamiento

El modelo base Cloudflare/clef-flash es un transformer con capas de atención estándar y capas DeltaNet, según se deduce de los nombres de módulos cuantizados (`layers.N.mlp.down_proj`, atención, DeltaNet). La variante publicada por Xylolabs no reentrena el modelo: aplica una cuantización post-entrenamiento de tipo block floating point a 4 bits sobre las proyecciones del backbone (atención, DeltaNet y MLP), dejando el resto de tensores en bf16. El proceso se documenta en el repositorio tensix-bfp-gptq v0.1.0, que incluye las herramientas de empaquetado y verificación.

La innovación técnica principal es el formato bfloat4_b con layout de matriz [in, out] compatible con TT-NN, lo que permite cargar directamente los pesos cuantizados en memoria DRAM del dispositivo Tensix con `ttnn.as_tensor` y verificar la fidelidad mediante un round-trip a PyTorch. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Clasificación y decisión sobre opciones discretas: evalúa todas las opciones permitidas de cada pregunta en una sola pasada forward y devuelve logits por pregunta.
- Soporte de preguntas de tipo elección múltiple (`choice`) y de tipo booleano/sí-no (`noul` en el ejemplo de la model card).
- Procesamiento de registros estructurados con estado anidado (por ejemplo, facturas con campos vendor, total, currency, status).
- Manejo de contextos de hasta 16.384 tokens en la evaluación publicada.
- Multilingüe limitado a inglés y coreano.
- No se documentan capacidades de generación de texto libre, tool calling, agentes, visión ni audio en la información disponible.

## Casos de uso

- Clasificación documental estructurada: dado un estado tipo factura (proveedor, importe, moneda, estado), el modelo responde preguntas de elección múltiple sobre el estado del documento en una sola pasada, adecuado para pipelines de validación contable.
- Extracción de decisiones booleanas sobre registros: preguntas del tipo "¿el total supera los 1000 USD?" se resuelven con la distribución de probabilidad sobre opciones, útil en sistemas de alertas y umbrales.
- Enrutamiento de tickets de soporte: clasificar tickets en categorías predefinidas evaluando todas las opciones a la vez, con contexto suficiente para hilos largos de hasta 16.384 tokens.
- Moderación y etiquetado de contenido en inglés y coreano: asignar etiquetas discretas a textos con una sola inferencia, sin generación autoregresiva.
- Despliegue en hardware Tenstorrent: ejecutar el backbone cuantizado en NPUs Wormhole o Blackhole para inferencia de clasificación en entornos con requisitos de eficiencia energética.
- Validación de pipelines de cuantización: usar el modelo como referencia para verificar la fidelidad de BFP4 frente a BF16 mediante la métrica de KL media publicada (0,0084616933) y los scripts de round-trip.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Divergencia KL media a BF16 (BFP4) | 0,0084616933 |
| Registros evaluados | 44 |
| Preguntas evaluadas | 55 |
| Preguntas etiquetadas | 40 |
| Rango de longitud de contexto | 152 a 16.384 tokens |
| Tamano empaquetado BFP4 | 9,12 GB |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el repo completo ocupa 19,1 GB; la carpeta empaquetada BFP4 ocupa 9,12 GB, por lo que la inferencia en GPU requiere al menos ~10-12 GB de VRAM en función del overhead de activaciones y del contexto.
- GPU recomendadas: no se especifican en la información disponible; el ejemplo de la model card usa CUDA genérica. Para contextos de 16.384 tokens conviene una GPU con 24 GB o más (RTX 3090/4090, A100, H100).
- Cabe en GPU de consumo: sí, en GPUs con 12 GB o más para contextos cortos; para contextos largos se recomienda 24 GB o más.
- Despliegue: Transformers 5.23.0 con PyTorch y CUDA; en hardware Tensix mediante TT-NN (`ttnn.as_tensor`, `ttnn.bfloat4_b`, `ttnn.TILE_LAYOUT`, `ttnn.DRAM_MEMORY_CONFIG`). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Xylolabs/clef-flash-Tenstorrent-Tensix-BFP4 | 9,41 B | hasta 16.384 tokens (evaluado) | BFP4 + bf16 | Apache 2.0 | GPU CUDA y Tenstorrent Tensix |
| Cloudflare/clef-flash (base) | no disponible | no disponible | bf16 | Apache 2.0 | GPU genérica |
| Alternativas de clasificación de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos con otros modelos de clasificación en la información proporcionada.

## Limitaciones y advertencias

- Modelo de clasificación y decisión, no generativo: no debe esperarse generación de texto libre ni razonamiento multi-paso.
- Idiomas limitados a inglés y coreano; el rendimiento en castellano no está evaluado.
- La cuantización BFP4 introduce una divergencia media de KL de 0,0084616933 frente a BF16; en dominios sensibles conviene validar con datos propios.
- El máximo de contexto no está especificado; la evaluación cubre hasta 16.384 tokens, pero no se garantiza comportamiento más allá.
- Riesgo de sesgos y alucinación heredado del modelo base Cloudflare/clef-flash, no documentado en esta ficha.
- Requiere Transformers 5.23.0 y código personalizado (`joint_schema_model`), lo que añade complejidad de integración.
- La licencia Apache 2.0 permite uso comercial, pero debe citarse la release original de Cloudflare/clef-flash y respetarse el NOTICE de cambios de Xylolabs.
- El soporte en hardware Tensix requiere el stack TT-Metal/TT-NN y scripts de empaquetado propios; no es un despliegue plug-and-play.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/clef-flash-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/Cloudflare/clef-flash
- Repositorio de código: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0
- Herramientas de empaquetado: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0/tools
- Documentación Tenstorrent: https://docs.tenstorrent.com
- Benchmarks completos: https://huggingface.co/Xylolabs/clef-flash-Tenstorrent-Tensix-BFP4/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/Xylolabs/clef-flash-Tenstorrent-Tensix/blob/main/LICENSE
