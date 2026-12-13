# suraj-ranganath/sys1-extract-9b-v2

## Resumen

sys1-extract-9b-v2 es un modelo de extraccion de informacion estructurada desarrollado por el usuario suraj-ranganath, construido como un fine-tune del modelo base Qwen/Qwen3.5-9B. Su proposito es convertir documentos e imagenes en salidas JSON guiadas por esquema, una tarea habitual en pipelines de automatizacion documental donde la salida debe ser parseable y validable de forma programatica.

El modelo emplea una mezcla de precisiones: las proyecciones de texto usan FP8 con bloques de 128x128 y activaciones dinamicas, mientras que el resto de pesos permanece en BF16. Los pesos del modelo de lenguaje se actualizaron mediante LoRA sobre documentos y transcripciones sinteticas, lo que sugiere un ajuste orientado a dominios documentales mas que a un entrenamiento generalista.

Con 9.409.813.744 parametros y un tamano de repositorio de 11,9 GB, se posiciona en la gama de modelos de ~9B que pueden desplegarse en hardware de consumo con cuantizacion agresiva. La licencia Apache 2.0 facilita su uso comercial, aunque el autor advierte que la ventana de contexto nativa completa no ha sido validada y recomienda verificar calculos monetarios y entradas largas de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-9B), mezcla de precisiones FP8/BF16 |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible (ventana nativa completa no validada) |
| Tipos de cuantizacion | FP8 (bloques 128x128 en proyecciones de texto con activaciones dinamicas), BF16 en el resto; no se detallan otras cuantizaciones |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B y aplica un ajuste fino con LoRA sobre los pesos del modelo de lenguaje. La peculiaridad tecnica mas destacable es la mezcla de precisiones: las proyecciones de texto se almacenan en FP8 con cuantizacion por bloques de 128x128 y activaciones dinamicas, mientras que el resto de componentes se mantienen en BF16. Este esquema reduce el espacio de almacenamiento y acelera la inferencia en GPUs con soporte FP8 sin degradar tanto como una cuantizacion uniforme.

El entrenamiento se realizo sobre documentos y transcripciones sinteticas, lo que implica que el modelo esta especializado en tareas de extraccion guiada por esquema mas que en generacion abierta. La plantilla de chat usa por defecto generacion sin modo thinking, pero respeta la configuracion explicita de thinking. No se especifican el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo fases de RLHF o DPO.

## Capacidades

- Extraccion de informacion estructurada: genera JSON guiado por un esquema proporcionado en el prompt.
- Procesamiento image-text-to-text: acepta imagenes junto con texto, segun el pipeline declarado.
- Generacion conversacional multi-turno con plantilla de chat propia.
- Modo thinking opcional, desactivado por defecto.
- Salida compatible con generacion restringida por esquema (schema-constrained generation) cuando el runtime lo soporta.
- Compatible con endpoints de inferencia (tag endpoints_compatible).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Extraccion de datos de facturas y recibos: el modelo recibe la imagen o el texto del documento junto con un esquema JSON de campos (importe, fecha, emisor) y devuelve la estructura rellenada; el autor recomienda verificar los calculos monetarios de forma independiente.
- Procesamiento de transcripciones de reuniones: a partir de una transcripcion sintetica o real se extraen acuerdos, responsables y fechas en un JSON validable, aprovechando el ajuste sobre transcripciones.
- Digitalizacion de formularios y documentos escaneados: al ser image-text-to-text, puede procesar capturas o escaneos y mapear los campos al esquema de destino.
- Pipelines de ingestion de datos con validacion por esquema: la salida JSON permite validacion automatica con JSON Schema antes de insertar en una base de datos o cola de mensajes.
- Automatizacion de back office: extraccion de entidades de contratos o correspondencia con salida estructurada que alimenta sistemas de gestion documental.
- Enriquecimiento de datasets: uso del modelo para etiquetar documentos sinteticos o reales con campos estructurados de forma masiva, con temperatura cero para maximizar la consistencia.
- Integracion en flujos con generacion restringida: cuando el runtime soporta schema-constrained generation, el modelo puede forzar salidas validas sin post-procesado, reduciendo errores de parseo en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con pesos en BF16, aproximadamente 18,8 GB solo para los pesos (9,41B parametros x 2 bytes); el repositorio de 11,9 GB sugiere que la mezcla FP8 reduce parte de ese peso. Con cuantizacion a 8 bits, en torno a 9-10 GB; a 4 bits, en torno a 5-6 GB mas overhead de contexto y activaciones.
- GPU recomendadas para BF16: A100 40/80 GB, H100, L40S; para FP8 nativo, H100 y GPUs con soporte FP8.
- GPU de consumo: cabe en RTX 4090 (24 GB) en BF16 ajustado o en cuantizaciones de 8 y 4 bits; en RTX 3090 (24 GB) de forma similar; en GPUs de 12-16 GB solo con cuantizacion a 4 bits.
- Opciones de despliegue: transformers (libreria declarada), vLLM y TGI para servidores con FP8, llama.cpp/Ollama si se generan pesos GGUF (no confirmado en la informacion).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| sys1-extract-9b-v2 | 9,41B | no disponible | Apache 2.0 | Fine-tune especializado en extraccion JSON, mezcla FP8/BF16 |
| Qwen/Qwen3.5-9B (base) | ~9B | no disponible | no disponible en la informacion | Modelo generalista del que deriva; sin ajuste a extraccion |
| Alternativas de extraccion estructurada de ~7-9B | no disponible | no disponible | no disponible | No se dispone de datos verificables en la informacion proporcionada |

La comparativa con modelos de la misma categoria no puede completarse con datos verificables a partir de la informacion disponible; el unico punto de referencia solido es el modelo base Qwen3.5-9B, del que este fine-tune hereda arquitectura y tamano pero al que anade la especializacion en salida JSON y el esquema de precision mixta.

## Limitaciones y advertencias

- La ventana de contexto nativa completa no ha sido validada; el autor recomienda comprobar entradas largas de forma independiente.
- Los calculos monetarios pueden contener errores; deben verificarse con logica externa.
- Entrenado sobre datos sinteticos, lo que puede introducir sesgos de distribucion respecto a documentos reales.
- Sin datos publicados de benchmarks, idiomas soportados ni evaluaciones de sesgo; el riesgo de alucinacion en campos no presentes en el documento no esta cuantificado.
- El modo thinking esta desactivado por defecto; su comportamiento con thinking explicito no esta documentado en detalle.
- Aunque la licencia Apache 2.0 permite uso comercial, conviene revisar las condiciones del modelo base Qwen3.5-9B antes de desplegar en produccion.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validacion comunitaria ni evidencia de uso en produccion.
- Para produccion se recomienda usar generacion restringida por esquema y temperatura cero, tal como indica el autor.

## Enlaces

- Hugging Face: https://huggingface.co/suraj-ranganath/sys1-extract-9b-v2
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B/tree/c202236235762e1c871ad0ccb60c8ee5ba337b9a
