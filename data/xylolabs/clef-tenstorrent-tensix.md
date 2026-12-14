# Xylolabs/clef-Tenstorrent-Tensix

## Resumen

Clef para Tenstorrent Tensix es una versión cuantizada del modelo Cloudflare/clef, un modelo de decisión (decision model) orientado a clasificación de texto y a la resolución de preguntas estructuradas sobre registros de estado. La desarrolla Xylolabs, que aplica su pipeline de cuantización de punto flotante por bloques (block-floating-point, BFP) para adaptar los pesos al hardware de NPU de Tenstorrent, concretamente a las arquitecturas Tensix Wormhole y Blackhole mediante el stack tt-metal y TT-NN.

El modelo base, Cloudflare/clef, no es un generador de texto al uso: recibe un registro de estado (por ejemplo, una factura con campos) junto con un conjunto de preguntas tipadas (elección entre opciones o preguntas de tipo noul) y devuelve distribuciones de probabilidad sobre las opciones permitidas para cada pregunta. Es, por tanto, un clasificador estructurado y determinista, no un modelo conversacional.

La relevancia de esta ficha radica en que demuestra un flujo de cuantización específico para aceleradores no-GPU: el backbone del modelo se cuantiza a bfloat4_b en las proyecciones MLP y a bfloat8_b en atención y DeltaNet, manteniendo el resto en bf16, con una divergencia media de KL de 0,0093908380 frente a BF16 sobre un conjunto de evaluación de 44 registros y 55 preguntas. El repositorio ocupa 55 GB y la carpeta empaquetada bfp4 pesa 23,59 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atención y capas DeltaNet (según el modelo base Cloudflare/clef); cuantización block-floating-point para Tensix |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (los registros de evaluación llegan hasta 16.384 tokens) |
| Tipos de cuantizacion | bfloat4_b (MLP), bfloat8_b (atención y DeltaNet), bf16 (resto); empaquetado BFP4 y opción BFP8 |
| Idiomas soportados | en, ko |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (con índice de pesos y metadatos de cuantización en quant4.json) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo Cloudflare/clef, que combina mecanismos de atención con capas DeltaNet, según se deduce de la descripción de la cuantización (atención y DeltaNet en bfloat8_b). No se dispone de información sobre el número total de parámetros, el volumen de tokens de entrenamiento ni la composición del dataset en la información proporcionada.

La aportación técnica de esta versión es el pipeline de cuantización de Xylolabs (tensix-bfp-gptq v0.1.0): las proyecciones del backbone se almacenan en formato block-floating-point con metadatos por capa en quant4.json, y se empaquetan para TT-NN con layout de matriz [in, out] y TILE_LAYOUT en DRAM. El proceso incluye scripts de empaquetado (pack_tensix.py) y verificación de round-trip (verify_grid.py), y permite elegir BFP4 o BFP8 en el empaquetado. La evaluación de fidelidad se realiza comparando las distribuciones sobre opciones permitidas frente a BF16, con una KL media de 0,0093908380 sobre 44 registros, 55 preguntas y 40 preguntas etiquetadas, con longitudes de 152 a 16.384 tokens. No se documenta en la información disponible si hubo RLHF, DPO ni detalles del preentrenamiento.

## Capacidades

- Clasificación de texto estructurada: responde preguntas de tipo elección (choice) devolviendo probabilidades sobre opciones predefinidas.
- Preguntas de tipo noul: soporta preguntas booleanas o de verificación sobre el estado del registro.
- Procesamiento de registros de estado anidados: el ejemplo de la model card muestra un registro con estructura JSON (factura con proveedor, total, moneda y estado).
- Manejo de contextos largos en la evaluación: registros de hasta 16.384 tokens.
- Ejecución en NPU Tenstorrent: soporte nativo para Wormhole y Blackhole mediante TT-NN.
- Ejecución en GPU con Transformers 5.23.0 y PyTorch con CUDA.
- Multilingüe limitado: inglés (en) y coreano (ko).
- No se documentan tool calling, function calling, capacidades de agente, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Validación de facturas y documentos financieros: el modelo recibe el estado de una factura y responde preguntas como el estado de pago o si el total supera un umbral, devolviendo probabilidades calibradas sobre opciones cerradas, lo que facilita umbrales de decisión auditables.
- Enrutamiento de tickets de soporte: clasificar cada ticket en categorías predefinidas mediante preguntas de elección, con la ventaja de que la salida es una distribución sobre opciones y no texto libre.
- Extracción de decisiones en pipelines de datos: dado un registro JSON con campos heterogéneos, responder preguntas booleanas (tipo noul) para filtrar o etiquetar registros de forma determinista.
- Despliegue en infraestructura Tenstorrent: ejecutar la clasificación en NPUs Wormhole o Blackhole en lugar de GPUs, reduciendo el coste energético y aprovechando el formato BFP4 empaquetado.
- Moderación y clasificación de contenido en inglés y coreano: usar el modelo como clasificador de categorías cerradas sobre textos de hasta miles de tokens.
- Verificación de reglas de negocio: comprobar condiciones sobre el estado de un pedido, cuenta o contrato respondiendo preguntas de sí/no con probabilidad asociada.
- Evaluación de fidelidad de cuantización: servir como referencia para comparar la divergencia KL de distintas configuraciones BFP frente a BF16 en un pipeline de producción.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Divergencia KL media frente a BF16 | 0,0093908380 |
| Registros de evaluacion | 44 |
| Preguntas evaluadas | 55 |
| Preguntas etiquetadas | 40 |
| Rango de longitud de registros | 152 a 16.384 tokens |
| Tamano empaquetado BFP4 | 23,59 GB |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La única métrica de rendimiento es la divergencia KL frente a BF16 sobre el conjunto de evaluación descrito.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; la carpeta bfp4 empaquetada ocupa 23,59 GB, por lo que se requiere al menos esa cantidad de memoria para cargar los pesos cuantizados, más overhead de activaciones y contexto.
- GPU recomendadas: no se especifican; la model card indica ejecución con Transformers 5.23.0 y PyTorch con CUDA, lo que sugiere GPUs NVIDIA con suficiente memoria (A100, H100 o similares).
- ¿Cabe en GPU de consumo? No disponible; con 23,59 GB de pesos empaquetados, una RTX 4090 de 24 GB queda al límite y probablemente no sea suficiente para el modelo completo con contexto largo.
- Aceleradores objetivo: NPUs Tenstorrent Tensix (Wormhole y Blackhole) mediante TT-NN, con layout TILE_LAYOUT y memoria DRAM.
- Opciones de despliegue: Transformers 5.23.0 con CUDA; TT-NN para Tensix; scripts pack_tensix.py y verify_grid.py del repositorio. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/clef-Tenstorrent-Tensix | no disponible | no disponible (evaluado hasta 16.384 tokens) | safetensors BFP4/BFP8 | apache-2.0 | Hugging Face |
| Cloudflare/clef (base) | no disponible | no disponible | safetensors BF16 | apache-2.0 | Hugging Face |
| Otras variantes cuantizadas de clef | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables de la misma categoría (clasificadores estructurados para NPU) en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo: solo responde preguntas tipadas sobre opciones predefinidas; no produce texto libre ni mantiene conversaciones.
- Idiomas limitados a inglés y coreano; el rendimiento en castellano no está documentado y probablemente sea deficiente.
- La cuantización BFP4 introduce una divergencia media de KL de 0,0093908380 frente a BF16; en dominios sensibles puede ser necesario usar BFP8 o BF16.
- No se documentan sesgos conocidos, tasas de alucinación ni evaluaciones de robustez en la información disponible.
- El repositorio ocupa 55 GB y la carpeta bfp4 23,59 GB, lo que exige almacenamiento y memoria considerables.
- La licencia apache-2.0 permite uso comercial, pero se debe conservar el aviso NOTICE con los cambios y respetar las licencias del código de Cloudflare y de las herramientas de Xylolabs.
- Dependencia de versiones concretas: Transformers 5.23.0 y PyTorch con CUDA; el código personalizado (custom-code) requiere cargar módulos específicos (joint_schema_model).
- El soporte en Tensix requiere el stack tt-metal y TT-NN, con conversión manual de tensores y layout; no es un despliegue plug-and-play.
- No se han publicado benchmarks estándar, por lo que la comparación con alternativas es limitada.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/clef-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Cloudflare/clef
- Repositorio de herramientas: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0/tools
- BENCHMARKS.md: https://huggingface.co/Xylolabs/clef-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
- Assets de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/main/assets
