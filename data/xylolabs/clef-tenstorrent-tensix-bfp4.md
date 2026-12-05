# Xylolabs/clef-Tenstorrent-Tensix-BFP4

## Resumen

Clef-Tenstorrent-Tensix-BFP4 es una versión cuantizada del modelo Cloudflare/clef, un modelo de decisión y clasificación de texto desarrollado originalmente por Cloudflare. Xylolabs ha adaptado los pesos para su ejecución en NPUs Tenstorrent Tensix (arquitecturas Wormhole y Blackhole) mediante cuantización de bloque en punto flotante (BFP4/BFP8), usando el formato nativo de TT-NN. El modelo base cuenta con 27.356.728.560 parámetros totales y está orientado a tareas de clasificación y decisión estructurada sobre registros con estado y preguntas.

La relevancia de esta release es doble: por un lado, permite ejecutar un modelo de gran tamaño en hardware Tenstorrent en lugar de GPUs convencionales; por otro, introduce una cuantización mixta (MLP en bfloat4_b, atención y DeltaNet en bfloat8_b, resto en bf16) que reduce el peso empaquetado a 23,59 GB con una divergencia media de KL de 0,0094 respecto a BF16 sobre 44 registros de evaluación. El modelo soporta inglés y coreano, y se distribuye con licencia Apache 2.0.

La ficha se basa exclusivamente en la información publicada en la model card y los metadatos de Hugging Face; los datos no disponibles se indican explícitamente.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con atención y capas DeltaNet (según referencias de la model card), adaptada a NPU Tensix |
| Parámetros totales | 27.356.728.560 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | hasta 16.384 tokens en los registros de evaluación (no se declara máximo oficial) |
| Tipos de cuantización | BFP4 (bfloat4_b) en MLP; BFP8 (bfloat8_b) en atención y DeltaNet; bf16 en el resto; opción de empaquetado BFP8 |
| Idiomas soportados | inglés (en), coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (empaquetados para TT-NN); código auxiliar Python (`pack_tensix.py`, `verify_grid.py`) |

## Arquitectura y entrenamiento

El modelo base Cloudflare/clef es un modelo de decisión y clasificación de texto que opera sobre registros estructurados con un campo `state` y un conjunto de `questions` tipadas (`choice`, `noul`, etc.). La arquitectura combina capas de atención con capas DeltaNet, según se deduce de la descripción de la cuantización (atención y DeltaNet en bfloat8_b). El modelo produce logits por pregunta y por opción, lo que permite calcular distribuciones de probabilidad sobre las opciones permitidas.

La versión de Xylolabs no reentrena el modelo: aplica cuantización de bloque en punto flotante (block floating point) sobre las proyecciones del backbone, usando el layout [in, out] de TT-NN. La cuantización es mixta: las capas MLP se almacenan en bfloat4_b y las de atención y DeltaNet en bfloat8_b, mientras que el resto de pesos permanece en bf16. Los scripts `pack_tensix.py` y `verify_grid.py` permiten empaquetar y verificar la ida y vuelta de los valores empaquetados, incluyendo la opción `--device` para round-trip en hardware. No se dispone de información sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF/DPO en el modelo base.

## Capacidades

- Clasificación de texto y decisión estructurada: genera distribuciones de probabilidad sobre opciones predefinidas para preguntas tipadas (`choice`, `noul`).
- Razonamiento sobre registros con estado: procesa un `state` estructurado (por ejemplo, datos de factura) y responde preguntas condicionadas a ese estado.
- Soporte de contexto largo: los registros de evaluación cubren de 152 a 16.384 tokens.
- Multilingüe limitado: inglés y coreano.
- Salida probabilística por pregunta y opción, apta para umbrales y decisiones automáticas.
- Ejecución en NPU Tenstorrent Tensix (Wormhole, Blackhole) mediante TT-NN, además de inferencia en CUDA con Transformers 5.23.0 y PyTorch.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Clasificación de documentos financieros: el modelo recibe un registro con datos de factura (proveedor, importe, moneda, estado) y responde preguntas de elección sobre el estado o la categoría, devolviendo probabilidades calibradas para umbrales de decisión.
- Validación automática de formularios: con preguntas tipo `noul` (sí/no), se puede comprobar si un campo cumple una condición (por ejemplo, importe superior a un umbral) dentro de un pipeline de validación.
- Enrutamiento de tickets de soporte: clasificación de conversaciones o registros en categorías predefinidas usando la distribución sobre opciones, con contexto de hasta 16.384 tokens para hilos largos.
- Moderación y etiquetado de contenido en inglés y coreano: asignación de etiquetas discretas con probabilidades por opción, útil para revisión humana asistida.
- Extracción de decisiones en sistemas de back-office: integración en flujos donde el estado estructurado ya existe y solo se requiere decidir entre alternativas acotadas, evitando generación libre.
- Despliegue en infraestructura Tenstorrent: ejecución en NPUs Wormhole o Blackhole para entornos que ya operan hardware Tensix y quieren evitar GPUs NVIDIA, usando el empaquetado BFP4 de 23,59 GB.
- Evaluación comparativa de cuantización: uso de los scripts de verificación para medir la divergencia KL frente a BF16 en pipelines de investigación sobre cuantización de bloque.

## Benchmarks y rendimiento

La model card reporta una única métrica de fidelidad de cuantización: la divergencia KL media respecto a BF16 sobre 44 registros, 55 preguntas y 40 preguntas etiquetadas, con longitudes de 152 a 16.384 tokens.

| Formato | Tamaño empaquetado (GB) | KL media vs BF16 |
|---|---|---|
| Xylolabs BFP4 (MLP bfloat4_b; atención y DeltaNet bfloat8_b; resto bf16) | 23,59 | 0,0093908380 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo completo ocupa 55,0 GB; el conjunto empaquetado BFP4 ocupa 23,59 GB, por lo que la inferencia en CUDA requiere al menos ~24 GB de VRAM para los pesos empaquetados, más overhead de activaciones y contexto.
- GPU recomendadas: no especificadas por el autor; por tamaño, encajan A100 (40/80 GB), H100 y GPUs consumer de 24 GB o más (RTX 3090, RTX 4090) para el formato empaquetado.
- Hardware objetivo principal: NPUs Tenstorrent Tensix (Wormhole, Blackhole) mediante TT-NN.
- Opciones de despliegue: Transformers 5.23.0 con PyTorch y CUDA; TT-NN para Tensix; scripts `pack_tensix.py` y `verify_grid.py` para empaquetado y verificación. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Clef-Tenstorrent-Tensix-BFP4 (Xylolabs) | 27,36 B | hasta 16.384 tokens en evaluación | BFP4/BFP8 mixta | Apache 2.0 | Tensix (Wormhole, Blackhole) y CUDA |
| Cloudflare/clef (base) | 27,36 B | no disponible | bf16 (original) | Apache 2.0 | GPU convencional |
| Clef-Tenstorrent-Tensix (BFP8) | 27,36 B | hasta 16.384 tokens en evaluación | BFP8 | Apache 2.0 | Tensix y CUDA |

No se dispone de datos de benchmarks de tareas para comparar el rendimiento frente a alternativas de la misma categoría.

## Limitaciones y advertencias

- Modelo de clasificación y decisión, no de generación libre: no debe usarse como chatbot ni para generación abierta de texto.
- Idiomas limitados a inglés y coreano; no se garantiza comportamiento en castellano ni en otros idiomas.
- La cuantización BFP4 introduce una divergencia media de KL de 0,0094 frente a BF16; en dominios sensibles conviene validar umbrales de decisión.
- No se documentan sesgos conocidos, pero al no publicarse detalles del dataset de entrenamiento del modelo base no es posible evaluarlos.
- Riesgo de alucinación inherente a modelos neuronales: las probabilidades por opción deben calibrarse y, en producción, combinarse con reglas o revisión humana.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar `NOTICE` y `CODE_LICENSE` para las modificaciones de Xylolabs.
- Requiere Transformers 5.23.0 y código personalizado (`joint_schema_model`), lo que añade dependencia de una versión concreta.
- El soporte Tensix depende de TT-NN y del layout [in, out]; cambios en la librería pueden romper la compatibilidad.
- No se declara longitud máxima de contexto oficial; los 16.384 tokens corresponden al máximo de los registros de evaluación.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/clef-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/Cloudflare/clef
- Repositorio de código: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0
- Herramientas de empaquetado: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0/tools
- Documentación de Tenstorrent: https://docs.tenstorrent.com
- Benchmarks: https://huggingface.co/Xylolabs/clef-Tenstorrent-Tensix-BFP4/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/Xylolabs/clef-Tenstorrent-Tensix/blob/main/LICENSE
