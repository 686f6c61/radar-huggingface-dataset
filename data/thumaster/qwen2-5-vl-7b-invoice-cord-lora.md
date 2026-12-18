# ThuMaster/qwen2.5-vl-7b-invoice-cord-lora

## Resumen

`ThuMaster/qwen2.5-vl-7b-invoice-cord-lora` es un adaptador LoRA (Low-Rank Adaptation) publicado por el usuario ThuMaster sobre el modelo base Qwen2.5-VL-7B, orientado a la extracción de información estructurada de facturas, con especial enfasis en el dataset CORD (receipt understanding). El repositorio contiene unicamente los pesos del adaptador en formato safetensors, con un tamano aproximado de 0,2 GB, lo que confirma que no se trata de un modelo completo sino de una capa de ajuste fino.

El modelo resuelve el problema de convertir imagenes de recibos y facturas en datos estructurados (JSON con campos como comercio, fecha, lineas de producto, impuestos y total) sin necesidad de reentrenar el modelo base de 7 mil millones de parametros. Es relevante para desarrolladores que necesitan automatizar procesos contables o de digitalizacion documental con un coste de entrenamiento bajo, aprovechando que el modelo base Qwen2.5-VL-7B ya incorpora capacidades de vision y comprension de documentos.

La ficha se basa exclusivamente en la informacion disponible en el repositorio de Hugging Face, que es muy escasa: la model card no incluye detalles de entrenamiento, hiperparametros, datos de evaluacion ni instrucciones de uso. Todos los datos no confirmados se marcan como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre Qwen2.5-VL-7B (transformer multimodal con vision encoder) |
| Parametros totales | No disponible (adaptador LoRA de 0,2 GB; el modelo base tiene 7B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA) |

## Arquitectura y entrenamiento

El repositorio contiene un adaptador LoRA entrenado sobre Qwen2.5-VL-7B, un modelo multimodal de la familia Qwen2.5 que combina un transformer de lenguaje con un encoder de vision. El tag `unsloth` indica que el ajuste fino se realizo probablemente con la libreria Unsloth, orientada a entrenamiento eficiente en memoria de modelos grandes mediante tecnicas como QLoRA.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset (aunque el nombre sugiere uso del dataset CORD de recibos), hiperparametros del LoRA (rango, alpha, modulos objetivo), ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas especificas del adaptador.

## Capacidades

- Extraccion de informacion estructurada de imagenes de facturas y recibos, presumiblemente en formato JSON.
- Comprension visual de documentos (OCR implicito mediante el encoder de vision del modelo base).
- Generacion de texto y razonamiento multimodal heredados del modelo base Qwen2.5-VL-7B.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking, vision o audio: vision si (heredado del base); thinking y audio no disponible.

## Casos de uso

- Digitalizacion de recibos de gastos: el adaptador puede procesar imagenes de tickets y devolver campos estructurados (comercio, fecha, importe, impuestos) para integrarlos en sistemas de contabilidad o ERP, aprovechando que el modelo base ya comprende documentos visuales.
- Automatizacion de cuentas por pagar: extraccion de lineas de factura (descripcion, cantidad, precio unitario, subtotal) para conciliacion automatica en pipelines financieros.
- Procesamiento masivo de facturas en backend: al ser un adaptador de 0,2 GB sobre un modelo de 7B, puede desplegarse en servidores con GPU consumer o profesional y procesar lotes de documentos sin reentrenar.
- Validacion de gastos en aplicaciones moviles o web: integracion del adaptador en servicios que reciben fotos de recibos de usuarios y devuelven JSON validado para reembolsos.
- Generacion de datasets etiquetados: uso del adaptador para preanotar recibos y acelerar la creacion de conjuntos de datos de entrenamiento para modelos contables propios.
- Investigacion en extraccion de informacion documental: punto de partida reproducible (licencia Apache 2.0) para experimentar con LoRA sobre Qwen2.5-VL en tareas de receipt understanding.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en el repositorio. Como referencia, el modelo base Qwen2.5-VL-7B requiere aproximadamente 16-18 GB en precision bf16 y alrededor de 6-8 GB con cuantizacion de 4 bits, pero estos datos no estan confirmados en la model card.
- GPU recomendadas: no disponible en la informacion proporcionada. Por el tamano del modelo base, serian adecuadas GPUs con 16 GB o mas de VRAM (RTX 4090, A100, H100), pero no hay confirmacion del autor.
- Cabe en GPU consumer: probablemente si con cuantizacion (por ejemplo, RTX 3090/4090 con 24 GB), aunque no esta documentado.
- Opciones de despliegue: al ser un adaptador LoRA en safetensors, requiere cargarse junto al modelo base Qwen2.5-VL-7B mediante librerias compatibles con PEFT (transformers + peft). No se documentan opciones como vLLM, llama.cpp, Ollama o TGI para este adaptador.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni referencias a modelos comparables. Como referencia estructural, el adaptador se apoya en Qwen2.5-VL-7B, pero no se dispone de metricas para comparar con alternativas como Donut, LayoutLMv3 o Florence-2 en tareas CORD.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos, pero al derivar de Qwen2.5-VL-7B hereda los sesgos del modelo base y de los datos de entrenamiento del adaptador (posiblemente CORD, centrado en recibos en ingles).
- Riesgo de alucinacion: no evaluado; en tareas de extraccion de campos, el modelo puede inventar valores si la imagen es de baja calidad o el formato es atipico.
- Limitaciones de contexto o idioma: no disponibles; el dataset CORD es predominantemente en ingles, por lo que el rendimiento en facturas en castellano no esta garantizado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se debe verificar que el modelo base Qwen2.5-VL-7B tenga una licencia compatible (Qwen2.5-VL se distribuye bajo Apache 2.0 en la mayoria de variantes, aunque conviene confirmarlo en el repositorio oficial).
- Caveats para produccion: el repositorio tiene 0 descargas y 0 likes, sin pipeline declarado ni instrucciones de uso; se recomienda validar el adaptador en un conjunto propio antes de desplegarlo. No se especifica la version exacta del modelo base ni la configuracion de carga del LoRA.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ThuMaster/qwen2.5-vl-7b-invoice-cord-lora
- Modelo base Qwen2.5-VL-7B (referencia): https://huggingface.co/Qwen/Qwen2.5-VL-7B-Instruct
- Libreria Unsloth (tag del repositorio): https://github.com/unslothai/unsloth
- Dataset CORD (sugerido por el nombre del repositorio): https://huggingface.co/datasets/naver-clova-ix/cord-v2
