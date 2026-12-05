# Xylolabs/clef-flash-Tenstorrent-Tensix-BFP4

## Resumen

Clef-Flash para Tenstorrent Tensix es una versión cuantizada del modelo base Cloudflare/clef-flash, publicada por Xylolabs. No se trata de un modelo generativo de texto al uso, sino de un modelo de decisión (decision-model) orientado a clasificación y evaluación de opciones: recibe un estado estructurado y un conjunto de preguntas con opciones permitidas, y devuelve logits sobre cada opción en una única pasada forward, sin generar texto libre. El pipeline declarado es text-classification.

La relevancia de esta ficha reside en el proceso de cuantización: los pesos se han redondeado a los formatos de coma flotante por bloques (block floating point) de TT-NN, concretamente `ttnn.bfloat4_b` (BFP4), para ejecutarse sobre NPUs de Tenstorrent de las familias Wormhole y Blackhole. El repositorio incluye tanto los pesos cuantizados como utilidades de empaquetado y verificación de rejilla, además de un camino de ejecución en PyTorch/CUDA para validación.

El modelo cuenta con 9.409.813.744 parámetros según los safetensors del repositorio (19,1 GB en total), con licencia Apache 2.0 heredada del modelo original, y declara soporte de inglés y coreano. La carpeta cuantizada `bfp4/` ocupa 9,12 GB empaquetada y presenta una divergencia media de KL de 0,0084616933 respecto al backbone BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atención y capas DeltaNet (según nomenclatura de la model card); backbone cuantizado en proyecciones lineales |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no se declara como MoE) |
| Longitud de contexto | no disponible; los registros de evaluación cubren de 152 a 16.384 tokens |
| Tipos de cuantizacion | BFP4 (`ttnn.bfloat4_b`), BFP8 (`ttnn.bfloat8_b`) para atención, DeltaNet y MLP; resto en BF16 |
| Idiomas soportados | en, ko |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (con índice `model.safetensors.index.json`), más `quant4.json` con metadatos de formato por capa |

## Arquitectura y entrenamiento

El modelo base Cloudflare/clef-flash es un modelo de decisión que evalúa todas las opciones permitidas de una pregunta en una sola pasada forward, en lugar de generar una respuesta textual. La model card menciona capas de atención, capas DeltaNet y bloques MLP como componentes cuyos pesos lineales se cuantizan. No se detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO.

La innovación técnica de esta release es el pipeline de cuantización a formatos de coma flotante por bloques de TT-NN. Las proyecciones lineales del backbone se redondean a BFP4 (o BFP8 mediante `--as bfp8`), mientras que el resto de pesos permanece en BF16. El repositorio proporciona `pack_tensix.py` y `verify_grid.py` (procedentes de tensix-bfp-gptq v0.1.0) para empaquetar los pesos en el layout `[in, out]` que espera TT-NN y verificar el round-trip de los valores empaquetados. La model card reporta una divergencia media de KL frente a BF16 de 0,0084616933 para BFP4 y de 0,0061601562 para un backbone Q4_K_M de llama.cpp con el mismo modelo base, calculada sobre 44 registros, 55 preguntas y 40 preguntas etiquetadas.

## Capacidades

- Clasificación y decisión sobre opciones: evalúa cada opción permitida de una pregunta y devuelve una distribución de probabilidad por opción en una única pasada forward.
- Soporte de preguntas de tipo elección (`choice`) y de tipo booleano/no-único (`noul`, según el ejemplo de la model card).
- Procesamiento de estado estructurado (por ejemplo, objetos JSON con campos de factura) junto con preguntas asociadas.
- Manejo de registros de hasta 16.384 tokens en la evaluación reportada.
- Capacidades multilingües limitadas a inglés y coreano según los metadatos.
- No genera respuestas textuales: la model card indica explícitamente que no produce una respuesta en texto.
- Los pesos de visión se conservan en el repositorio (según la información de búsqueda), aunque no se detalla su uso en esta release.
- Ejecución tanto en PyTorch/CUDA (Transformers 5.23.0) como en NPU Tensix mediante TT-NN.

## Casos de uso

- Clasificación de documentos financieros: dado un estado estructurado (por ejemplo, datos de factura con proveedor, importe y estado) y un conjunto de preguntas con criterios, el modelo devuelve la probabilidad de cada opción, lo que permite automatizar la validación de campos en pipelines de contabilidad.
- Enrutamiento de tickets de soporte: con preguntas de elección sobre la categoría o prioridad de un caso, el modelo evalúa todas las opciones en una sola pasada, lo que reduce la latencia frente a enfoques generativos que requieren decodificación secuencial.
- Extracción de decisiones sobre texto largo: los registros de hasta 16.384 tokens evaluados permiten procesar contratos o informes extensos y responder preguntas booleanas o de elección sobre su contenido.
- Validación de formularios y reglas de negocio: las preguntas de tipo `noul` (sí/no) permiten comprobar condiciones como "¿el importe supera los 1000 USD?" sin generar texto, lo que simplifica la integración en sistemas deterministas.
- Despliegue en hardware Tenstorrent: al estar cuantizado a BFP4 para Wormhole y Blackhole, es adecuado para inferencia en NPUs de borde o en servidores con aceleradores Tensix, con un peso empaquetado de 9,12 GB.
- Evaluación comparativa de cuantizaciones: el repositorio incluye métricas de KL frente a BF16 y frente a Q4_K_M, lo que permite usar el modelo como referencia para validar pipelines de cuantización propios.
- Moderación o filtrado por opciones: al devolver distribuciones sobre opciones predefinidas, encaja en sistemas donde la salida debe restringirse a un conjunto cerrado de etiquetas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente reporta métricas de divergencia respecto al modelo BF16:

| Comparacion | Divergencia media de KL |
|---|---|
| BFP4 (`bfp4/`) frente a BF16 | 0,0084616933 |
| Backbone Q4_K_M de llama.cpp frente a BF16 | 0,0061601562 |

Las métricas se calculan sobre las distribuciones de opciones permitidas en 44 registros, 55 preguntas y 40 preguntas etiquetadas, con registros de 152 a 16.384 tokens.

## Requisitos de hardware

- VRAM estimada: el repositorio completo ocupa 19,1 GB; la carpeta cuantizada `bfp4/` ocupa 9,12 GB empaquetada. Para ejecución en PyTorch/CUDA se requiere al menos la huella de los pesos BF16 del backbone y la cabeza, no cuantificados.
- GPU recomendadas para el camino CUDA: la model card indica PyTorch con CUDA sin especificar modelos; por el tamaño de pesos, se necesita una GPU con al menos 24 GB de VRAM para el backbone BF16, y más si se carga el repositorio completo.
- NPUs Tensix: soporte para Wormhole y Blackhole mediante TT-NN, con formatos `ttnn.bfloat4_b` y `ttnn.bfloat8_b` y layout `[in, out]`.
- Cabe en GPU de consumo: no confirmado en la información disponible; el tamaño de pesos sugiere que una RTX 4090 (24 GB) podría alojar el backbone BF16, pero no se aporta confirmación.
- Opciones de despliegue: Transformers 5.23.0 con PyTorch/CUDA para validación; TT-NN con `ttnn.open_device` para ejecución en Tensix; scripts `pack_tensix.py` y `verify_grid.py` para empaquetado y verificación.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/clef-flash-Tenstorrent-Tensix-BFP4 | 9.409.813.744 | no disponible (registros evaluados hasta 16.384 tokens) | safetensors BFP4/BFP8/BF16 | apache-2.0 | Hugging Face, 144 descargas |
| Cloudflare/clef-flash (modelo base) | no disponible | no disponible | BF16 | apache-2.0 | Hugging Face |
| Xylolabs/Sophon-Realtime-4B-Flash-Tenstorrent-Tensix | ~4B (según nombre) | no disponible | safetensors bfloat8_b | no disponible | Hugging Face |

La comparativa con alternativas de la misma categoría (modelos de decisión cuantizados para Tensix) es limitada: la colección "Clef for Tenstorrent Tensix" de Xylolabs incluye otras releases, pero no se dispone de sus especificaciones detalladas en la información proporcionada.

## Limitaciones y advertencias

- El modelo no genera texto: solo evalúa opciones permitidas, por lo que no sirve para tareas de generación libre, resumen o diálogo abierto.
- Idiomas limitados a inglés y coreano según los metadatos; el rendimiento en otros idiomas no está documentado.
- La cuantización BFP4 introduce una divergencia media de KL de 0,0084616933 frente a BF16, superior a la del backbone Q4_K_M de llama.cpp (0,0061601562); puede afectar a la calibración de probabilidades en producción.
- No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K), lo que impide comparar su calidad con otros modelos de forma objetiva.
- La model card no detalla sesgos conocidos ni tasas de alucinación; al tratarse de un modelo de clasificación sobre opciones cerradas, el riesgo de alucinación textual es bajo, pero puede haber errores de calibración entre opciones.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar el archivo `NOTICE` y `CODE_LICENSE` por los cambios documentados respecto al modelo original.
- Requiere Transformers 5.23.0 y PyTorch con CUDA para el camino de validación, lo que puede limitar la compatibilidad con entornos más antiguos.
- El soporte de NPU Tensix depende de TT-NN y de las familias Wormhole y Blackhole; no se documenta compatibilidad con otras generaciones de hardware Tenstorrent.
- Los pesos de visión se conservan pero no se detalla su funcionalidad en esta release.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/clef-flash-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/Cloudflare/clef-flash
- Repositorio de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/main
- Herramientas v0.1.0: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0/tools
- Colección Clef para Tenstorrent Tensix: https://huggingface.co/collections/Xylolabs/clef-for-tenstorrent-tensix
- Documentación de Tenstorrent: https://docs.tenstorrent.com
- Endpoint de inferencia en FriendliAI: https://friendli.ai/models/Xylolabs/clef-flash-Tenstorrent-Tensix-BFP4
- Modelo relacionado Sophon-Realtime-4B-Flash-Tenstorrent-Tensix: https://huggingface.co/Xylolabs/Sophon-Realtime-4B-Flash-Tenstorrent-Tensix
