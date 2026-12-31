# Xylolabs/LFM2.5-2.6B-NPU40

## Resumen

LFM2.5-2.6B-NPU40 es una version compilada y cuantizada del decodificador de texto de LiquidAI/LFM2.5-2.6B, empaquetada por Xylolabs Inc. en formato `.n40pack` para tarjetas NPU con interfaz PCIe. El modelo base pertenece a la familia LFM2.5 de Liquid AI, disenada para despliegue en dispositivo, y combina bloques de convolucion corta con doble puerta (short convolution, 22 bloques) y capas de atencion GQA (8 capas) en una arquitectura hibrida de 30 capas.

La relevancia de esta variante concreta es que traslada un modelo de 2,69B parametros a un formato propietario ejecutable en hardware NPU, con una unica precision disponible: W8A16 (Global8), que ocupa 3,28 GB. El repo pesa 3,3 GB y solo contiene ese artefacto.

Conviene senalar dos caveats importantes: los archivos usan el layout de contenedor anterior, por lo que `npu40-rt` solo puede cargarlos despues de que copias convertidas reemplacen las actuales en el repositorio, y la licencia de los archivos compilados es Xylolabs Proprietary License 1.0, no la licencia abierta del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: 30 capas (22 bloques double-gated short convolution + 8 capas GQA), vocabulario de 128.000 tokens |
| Parametros totales | 2,69B (modelo base); no disponible el recuento tras cuantizacion |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | W8A16 (Global8); unico artefacto publicado |
| Idiomas soportados | en, ar, zh, fr, de, ja, ko, es (segun tags del repo); el modelo base declara ademas it, pt, vi, th, id, hi, ru, pl |
| Licencia | Xylolabs Proprietary License 1.0 para los archivos compilados; el modelo base LiquidAI/LFM2.5-2.6B permanece bajo LFM Open License v1.0 |
| Formato de pesos | `.n40pack` (`lfm25_2p6b_w8a16o16_global8.n40pack`, 3,28 GB) |
| Tamano del repo | 3,3 GB |
| Pipeline | text-generation |
| Emisor del paquete | Xylolabs Inc. (compilacion y cuantizacion por Jiyong Youn / hletrd) |
| Compilador | xylo-npu-compiler |
| Runtime | npu40-rt (requiere conversion previa de los archivos) |

## Arquitectura y entrenamiento

El modelo base LFM2.5-2.6B es un transformer hibrido de 30 capas en el que 22 capas son bloques de convolucion corta con doble puerta (double-gated short convolution) y 8 son capas de atencion con query grouping (GQA). El vocabulario es de 128.000 tokens y la ventana de contexto alcanza 131.072 tokens. El presupuesto de entrenamiento declarado por Liquid AI es de 34 billones de tokens, seguido de un post-entrenamiento orientado a cargas agente (agentic post-training y RL dentro de harnesses de agentes populares), segun la model card original.

La innovacion tecnica de esta ficha concreta no esta en el entrenamiento, sino en el proceso de despliegue: Xylolabs parte del checkpoint BF16 en la revision `3048f2902ed66200b45e63a9610e026785fc3607`, lo cuantiza a W8A16/O16 y lo empaqueta en `.n40pack` mediante `xylo-npu-compiler` para ejecutarse en una tarjeta NPU PCIe. No se han publicado datos sobre calibracion, dataset de cuantizacion ni perdida de calidad asociada al proceso.

## Capacidades

- Generacion de texto solo-texto (el repositorio contiene unicamente el decodificador de texto; no hay vision ni audio).
- Razonamiento multi-paso y tareas agente: el post-entrenamiento del modelo base esta especificamente orientado a tool use, seguimiento de instrucciones y flujos agente.
- Soporte de tool calling / function calling, segun declara la model card del modelo base.
- Capacidad multilingue: 8 idiomas listados en los metadatos del repo (en, ar, zh, fr, de, ja, ko, es) y hasta 16 en la model card del modelo base.
- Ventana de contexto larga (131.072 tokens) apta para resumenes de documentos extensos y sesiones multi-turno.
- Compatibilidad con harnesses de agentes populares gracias al entrenamiento con RL en dichos entornos.
- Inferencia eficiente: el modelo base reporta 220 tok/s en un Apple M5 Max y 113 tok/s en una CPU AMD Ryzen con menos de 2,5 GB de memoria; esas cifras corresponden al checkpoint original, no al paquete NPU40.

## Casos de uso

- Agentes de atencion al cliente: conversaciones multi-turno con historial largo aprovechando la ventana de 131.072 tokens, con llamadas a funciones para consultar estado de pedidos o tickets; la capacidad de tool calling del post-entrenamiento reduce la necesidad de prompts de enrutado ad hoc.
- Automatizacion de tareas de escritorio y web en entorno local: el modelo se presta a ejecutarse en NPU junto a un harness agente para controlar aplicaciones, rellenar formularios o resumir capturas de pantalla descritas en texto.
- Asistente de codigo en editor local: generacion y explicacion de fragmentos de codigo en el portatil del desarrollador, sin salida a la nube, aprovechando el despliegue en NPU PCIe y la baja huella de memoria del modelo.
- Resumen y extraccion estructurada sobre documentos largos: informes tecnicos, contratos o articulos de hasta decenas de miles de tokens que se procesan en una sola pasada gracias al contexto de 128K.
- Clasificacion y analisis de reseñas en varios idiomas: el soporte de 8-16 idiomas permite una sola implementacion para corpus en espanol, ingles, arabe, chino, frances, aleman, japones o coreano.
- Investigacion web asistida en navegador: existe una demo WebGPU del modelo base (Research Agent) que busca y resume respuestas; la variante NPU40 podria cubrir el mismo patron en estaciones de trabajo con tarjeta NPU, siempre que el runtime soporte la aplicacion.
- Procesado batch en servidor perimetral: al ser un modelo de 2,69B y 3,28 GB en disco, cabe en sistemas embebidos o servidores de borde para generacion de prompts, reescritura y normalizacion de texto en pipelines internos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card original afirma que el modelo base es competitivo con modelos cuatro veces mas grandes en uso de herramientas, seguimiento de instrucciones y tareas agente, pero no aporta cifras verificables de MMLU, HumanEval, GSM8K u otros. Tampoco hay datos medidos de rendimiento del paquete NPU40.

## Requisitos de hardware

- VRAM/DRAM estimada para inferencia con el unico artefacto disponible: 3,28 GB por el tamanio del archivo W8A16 (Global8); el modelo base en BF16 ocuparia alrededor de 5,4 GB de pesos.
- Hardware objetivo: tarjeta NPU PCIe compatible con el formato `n40pack` y el runtime `npu40-rt`. No se especifica en la ficha el modelo concreto de NPU ni los requisitos del host.
- GPU convencional: no procede; el formato empaquetado no es convertible trivialmente a safetensors, GGUF u ONNX. Para GPU/CPU habria que usar el modelo base original o sus variantes publicadas (GGUF, ONNX, MLX).
- Opciones de despliegue: `npu40-rt` para NPU, previa conversion de los archivos porque el layout de contenedor actual es antiguo. Para el modelo original estan disponibles Transformers, vLLM y SGLang (checkpoint nativo), llama.cpp (GGUF), ONNX Runtime y MLX.
- Latencia y throughput: no disponibles para el paquete NPU40. Como referencia del modelo base, Liquid AI declara 220 tok/s en Apple M5 Max y 113 tok/s en CPU AMD Ryzen con menos de 2,5 GB de memoria.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Formato y disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/LFM2.5-2.6B-NPU40 (esta ficha) | 2,69B (base) | 131.072 tokens | No disponible | Xylolabs Proprietary 1.0 (compilados) + LFM Open License v1.0 (base) | `.n40pack` W8A16, 3,28 GB; requiere npu40-rt y conversion |
| LiquidAI/LFM2.5-2.6B | 2,69B | 131.072 tokens | 220 tok/s M5 Max, 113 tok/s Ryzen | LFM Open License v1.0 | safetensors BF16; Transformers, vLLM, SGLang |
| LiquidAI/LFM2.5-2.6B-GGUF | 2,69B | 131.072 tokens | No disponible en la ficha | LFM Open License v1.0 | GGUF para llama.cpp |
| LiquidAI/LFM2.5-2.6B-ONNX | 2,69B | 131.072 tokens | No disponible en la ficha | LFM Open License v1.0 | ONNX Runtime |
| LiquidAI/LFM2.5-2.6B-Base | 2,69B | 131.072 tokens | No disponible en la ficha | LFM Open License v1.0 | safetensors para fine-tuning |

La comparativa se limita a las variantes de la misma familia: no se han aportado datos de otras familias de modelos de ~2-3B (Llama, Qwen, Gemma, etc.) que permitan una comparacion numerica fiable.

## Limitaciones y advertencias

- Restriccion de uso comercial: la licencia de los archivos compilados es Xylolabs Proprietary License 1.0. Ademas, segun la ficha, las entidades con 10 millones de dolares o mas de ingresos anuales que usen el modelo original necesitan una licencia separada de Liquid AI, Inc.
- Compatibilidad pendiente: los archivos usan el layout de contenedor anterior, y `npu40-rt` solo podra cargarlos despues de que copias convertidas reemplacen a las actuales en el repositorio. No es un paquete listo para produccion hoy.
- Cero traccion comunitaria: 0 descargas y 0 likes en el momento de la ficha, creado el 21 de diciembre de 2026. No hay validacion independiente de la calidad del modelo tras cuantizar a W8A16.
- Sin metricas de calidad: no se ha publicado evaluacion del impacto de la cuantizacion W8A16 (Global8) sobre el rendimiento frente al BF16 original.
- Riesgo de alucinacion: como en todo modelo de 2,69B sin datos de evaluacion publicos, el riesgo es no cuantificado; conviene validar en tareas criticas.
- Solo texto: no hay soporte multimodal; el repo contiene unicamente el decodificador de texto.
- Lenguas adicionales: los tags del repositorio listan 8 idiomas, mientras que la model card del modelo base declara 16; las lenguas extra (italiano, portugues, vietnamita, tailandes, indonesio, hindi, ruso, polaco) no estan declaradas en esta variante concreta.
- Hardware propietario: el modelo exige una tarjeta NPU PCIe y el compiler/runtime de Xylolabs; no hay portabilidad documentada a GPU o CPU.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/LFM2.5-2.6B-NPU40
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-2.6B/tree/3048f2902ed66200b45e63a9610e026785fc3607
- Modelo base (variante base): https://huggingface.co/LiquidAI/LFM2.5-2.6B-Base
- Variante GGUF: https://huggingface.co/LiquidAI/LFM2.5-2.6B-GGUF
- Variante ONNX: https://huggingface.co/LiquidAI/LFM2.5-2.6B-ONNX
- Compilador NPU: https://github.com/XylolabsInc/xylo-npu-compiler
- Blog de Liquid AI: https://www.liquid.ai/blog/lfm2-5-2-6b
- Playground: https://playground.liquid.ai/
- Documentacion: https://docs.liquid.ai/lfm/getting-started/welcome
- Discord: https://discord.com/invite/liquid-ai
- Demo WebGPU: https://huggingface.co/spaces/LiquidAI/LFM2.5-2.6B-WebGPU
- Paper referenciado en tags: arXiv:2511.23404 (https://arxiv.org/abs/2511.23404)
