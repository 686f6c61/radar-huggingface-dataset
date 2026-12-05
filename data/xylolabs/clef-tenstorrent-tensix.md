# Xylolabs/clef-Tenstorrent-Tensix

## Resumen

Clef para Tenstorrent Tensix es una versión cuantizada del modelo Cloudflare/clef, un modelo de decisión y clasificación de texto desarrollado originalmente por Cloudflare. Xylolabs ha adaptado los pesos para ejecutarse sobre las NPU Tensix de Tenstorrent (arquitecturas Wormhole y Blackhole) mediante cuantización en bloque de coma flotante (block floating point, BFP), empleando bfloat4_b para las proyecciones MLP y bfloat8_b para atención y DeltaNet, manteniendo el resto en bf16.

El modelo no es un generador de texto generalista, sino un clasificador estructurado: recibe un estado (por ejemplo, los datos de una factura) junto con un conjunto de preguntas tipadas (elección múltiple, sí/no) y devuelve distribuciones de probabilidad sobre las opciones permitidas para cada pregunta. Esta orientación a la decisión lo hace adecuado para tareas de validación, enrutamiento y extracción de etiquetas sobre registros estructurados, con soporte de contextos que van desde 152 hasta 16.384 tokens.

La relevancia actual del modelo reside en su empaquetado específico para hardware Tenstorrent: los pesos se distribuyen en formato BFP4 con un tamaño empaquetado de 23,59 GB y una divergencia KL media de 0,0094 frente a BF16 sobre el mismo conjunto de evaluación, lo que permite desplegar el modelo en aceleradores Tensix con una pérdida de fidelidad muy contenida. La licencia Apache 2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atención y capas DeltaNet (según nombres de pesos del modelo base) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | hasta 16.384 tokens en la evaluación publicada; máximo no especificado |
| Tipos de cuantizacion | BFP4 (bfloat4_b en MLP, bfloat8_b en atención y DeltaNet, resto bf16); opción de empaquetado BFP8 |
| Idiomas soportados | inglés (en), coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con diseño TT-NN (layout [in, out]), más ficheros quant4.json, index y scripts de empaquetado |
| Tamano del repositorio | 55,0 GB (pesos empaquetados BFP4: 23,59 GB) |
| Pipeline | text-classification |
| Modelo base | Cloudflare/clef |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base Cloudflare/clef más allá de la estructura de pesos que revela el script de ejemplo: capas con proyecciones MLP (`mlp.down_proj`), mecanismos de atención y capas DeltaNet (un tipo de atención lineal recurrente). El modelo se presenta como un "decision model" con esquema conjunto (joint schema): procesa un estado y un conjunto de preguntas tipadas, y emite logits por pregunta sobre las opciones permitidas.

No se han publicado en la información disponible datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO. La contribución de Xylolabs se centra en la cuantización: aplica block floating point con granularidad de bloque (bfloat4_b para MLP, bfloat8_b para atención y DeltaNet) y empaqueta los pesos en el layout [in, out] que espera TT-NN, con utilidades `pack_tensix.py` y `verify_grid.py` para empaquetar y verificar el round-trip sobre dispositivo. La fidelidad se mide como divergencia KL media frente a BF16 sobre 44 registros, 55 preguntas y 40 preguntas etiquetadas.

## Capacidades

- Clasificación de texto estructurada: devuelve distribuciones de probabilidad sobre opciones predefinidas para cada pregunta del esquema.
- Preguntas de elección múltiple (`choice`) con criterios explícitos por opción.
- Preguntas booleanas o de sí/no (`noul`) sobre el estado proporcionado.
- Procesamiento de registros estructurados (por ejemplo, objetos JSON con datos de facturas, estados y metadatos).
- Manejo de contextos variables, desde 152 hasta 16.384 tokens en la evaluación publicada.
- Soporte multilingüe limitado a inglés y coreano.
- Ejecución sobre NPU Tenstorrent Tensix (Wormhole, Blackhole) mediante TT-NN, además de inferencia en CUDA con Transformers 5.23.0 y PyTorch.
- No se documentan capacidades de generación libre de texto, tool calling, agentes, visión ni audio.

## Casos de uso

- Validación de facturas y documentos financieros: el modelo recibe el estado de una factura (proveedor, importe, moneda, estado) y responde preguntas tipadas como "¿cuál es el estado?" o "¿el total supera 1000 USD?", devolviendo probabilidades calibradas por opción.
- Enrutamiento de tickets de soporte: dado un registro con metadatos del ticket, clasificar la categoría o prioridad entre un conjunto cerrado de opciones, aprovechando la ventana de contexto para incluir historial.
- Extracción de etiquetas en pipelines de datos: usar el modelo como clasificador por campo sobre registros estructurados, sustituyendo reglas heurísticas por decisiones probabilísticas auditables.
- Control de calidad en procesos de negocio: preguntas de sí/no sobre estados de pedidos, pagos o envíos para disparar alertas cuando la probabilidad de una opción supera un umbral.
- Despliegue en edge con aceleradores Tenstorrent: ejecutar la versión BFP4 en NPU Wormhole o Blackhole para clasificación de baja latencia en entornos con restricciones energéticas, gracias al empaquetado específico TT-NN.
- Evaluación de modelos de decisión en investigación: servir como referencia cuantizada para estudiar la degradación de fidelidad (KL 0,0094 frente a BF16) en hardware no GPU.
- Moderación o filtrado por categorías: clasificar contenido en inglés o coreano entre opciones predefinidas con umbrales de confianza derivados de las probabilidades emitidas.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Divergencia KL media frente a BF16 (BFP4) | 0,0093908380 |
| Registros evaluados | 44 |
| Preguntas evaluadas | 55 |
| Preguntas etiquetadas | 40 |
| Rango de longitud de contexto evaluado | 152 a 16.384 tokens |
| Tamano empaquetado BFP4 | 23,59 GB |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. La comparación completa con variantes rivales se remite a BENCHMARKS.md del repositorio, no incluido en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio pesa 55,0 GB y los pesos empaquetados BFP4 ocupan 23,59 GB, por lo que se requiere al menos esa capacidad en memoria del dispositivo o del host.
- GPU recomendadas: no especificadas; el ejemplo de ejecución usa CUDA con Transformers 5.23.0 y PyTorch, sin indicar modelos concretos (A100, H100, RTX 4090).
- NPU objetivo: Tenstorrent Wormhole y Blackhole (Tensix), con TT-NN y tt-metal.
- ¿Cabe en GPU de consumo? No disponible; dado el tamaño de los pesos BFP4 (23,59 GB), no cabría en GPUs de consumo con menos de 24 GB de VRAM sin cuantización adicional.
- Opciones de despliegue: TT-NN sobre dispositivo Tensix; PyTorch/CUDA con Transformers 5.23.0; scripts `pack_tensix.py` y `verify_grid.py` para empaquetado y verificación.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Hardware objetivo | Notas |
|---|---|---|---|---|---|
| Xylolabs/clef-Tenstorrent-Tensix | no disponible | hasta 16.384 en evaluación | Apache 2.0 | Tenstorrent Tensix, CUDA | Cuantización BFP4/BFP8, KL 0,0094 frente a BF16 |
| Cloudflare/clef | no disponible | no disponible | Apache 2.0 | GPU (referencia) | Modelo base sin cuantizar |
| Otros clasificadores BERT-like cuantizados | variable | variable | variable | GPU/CPU | No se dispone de datos comparables en la información proporcionada |

No se dispone de información suficiente para comparar con alternativas concretas de la misma categoría en parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- Modelo de clasificación y decisión, no de generación libre: no debe usarse para tareas generativas fuera de su esquema de preguntas y opciones.
- Idiomas limitados a inglés y coreano; el rendimiento en otros idiomas no está documentado.
- La evaluación de fidelidad se basa en 44 registros y 55 preguntas, una muestra reducida que puede no representar dominios distintos al evaluado.
- La cuantización BFP4 introduce una divergencia KL de 0,0094 frente a BF16; en aplicaciones sensibles a la calibración de probabilidades conviene validar umbrales sobre datos propios.
- Riesgo de alucinación no aplicable en el sentido generativo, pero sí de clasificaciones erróneas cuando el estado de entrada es ambiguo o el esquema de opciones no cubre el caso real.
- Dependencia de hardware específico para la ruta TT-NN (Wormhole, Blackhole); el despliegue en otras plataformas requiere la ruta PyTorch/CUDA.
- Requiere Transformers 5.23.0 y código personalizado (`joint_schema_model`), lo que añade complejidad de integración.
- Licencia Apache 2.0 permite uso comercial, pero se debe conservar el aviso de cambios en NOTICE y respetar las licencias del modelo base y del código de Cloudflare.
- No se documentan sesgos conocidos en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/clef-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Cloudflare/clef
- Repositorio de código tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0
- Herramientas de empaquetado: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0/tools
- Documentación de Tenstorrent: https://docs.tenstorrent.com
- Licencia: https://huggingface.co/Xylolabs/clef-Tenstorrent-Tensix/blob/main/LICENSE
- Benchmarks completos: https://huggingface.co/Xylolabs/clef-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
