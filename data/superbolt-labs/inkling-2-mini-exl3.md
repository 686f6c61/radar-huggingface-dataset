# superbolt-labs/Inkling-2-Mini-EXL3

## Resumen

Inkling-2-Mini-EXL3 es una familia de cuantizaciones EXL3-SC del modelo multimodal thinkingmachines/Inkling-2-Mini, publicada por SuperBolt Labs con licencia Apache 2.0. El pipeline declarado es image-text-to-text, por lo que el modelo base admite entrada conjunta de imagen y texto, y la cuantizacion conserva esa modalidad. La familia cubre cinco presupuestos de bits (4,00 bpw hasta 2,00 bpw) con pesos entre 6,55 y 12,39 GiB, lo que permite desplegar el modelo en GPU de 8, 12 y 16 GiB.

La relevancia de esta publicacion esta en el metodo de cuantizacion: no es una cuantizacion uniforme generica, sino una optimizacion con sensibilidad KL por tensor y forma LDLQ, verificada frente a la referencia BF16 mediante KLD en dominio y en WikiText-2. La variante principal (main, 4,0 bpw_sc) presenta un KLD en dominio de 0,00701 frente a un suelo de ruido de 0,00195, con 12,39 GiB de VRAM en pesos y unos 121,7 tok/s de decodificacion en RTX 5090 a 4K de contexto.

El modelo base, desarrollado por Thinking Machines Lab, no dispone de ficha de parametros ni de longitud de contexto en la informacion disponible. Los datos aportados por SuperBolt Labs permiten estimar el consumo de VRAM y el rendimiento, pero no el tamano de contexto oficial ni los idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base multimodal image-text-to-text; cuantizacion EXL3 de ExLlamaV3) |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no se indica que el modelo base sea MoE) |
| Longitud de contexto | No disponible (los benchmarks de velocidad se reportan a 4K y 32K) |
| Tipos de cuantizacion | EXL3-SC con presupuestos de 4,00, 3,50, 3,00, 2,50 y 2,00 bpw; optimizacion LDLQ con sensibilidad KL por tensor |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | EXL3 (libreria exllamav3); el repositorio declara un tamano de 0,0 GB |
| Modelo base | thinkingmachines/Inkling-2-Mini |
| KLD en dominio (main, 4,0 bpw) | 0,00701 (suelo de ruido 0,00195) |
| KLD WikiText-2 (main, 4,0 bpw) | 0,00827 |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo base (transformer, MoE, hibrido o SSM), ni el volumen de tokens de entrenamiento, ni si se aplicaron etapas de RLHF o DPO. Lo unico documentado es el pipeline image-text-to-text, que indica soporte de entrada de imagen y texto, y la relacion de cuantizacion respecto a thinkingmachines/Inkling-2-Mini.

La innovacion tecnica documentada corresponde a la cuantizacion: SuperBolt Labs aplica un trazado de sensibilidad KL por tensor con forma LDLQ (sc_trace, sc_measure --shaped y sc_optimize --alpha 2.0) para asignar el presupuesto de bits de forma no uniforme. El resultado se verifica mediante divergencia KL frente a la referencia BF16, que ocupa 47,64 GiB de VRAM y presenta PPL en dominio de 1,7457 y PPL en WikiText-2 de 6,3201. La calidad se degrada de forma monotona al bajar bpw: 0,00701 de KLD en dominio a 4,0 bpw, 0,01060 a 3,5 bpw, 0,01754 a 3,0 bpw, 0,03504 a 2,5 bpw y 0,07610 a 2,0 bpw.

## Capacidades

- Generacion de texto a partir de entradas de imagen y texto (pipeline image-text-to-text).
- Procesamiento multimodal: descripcion de imagenes, respuesta a preguntas sobre contenido visual y tareas que combinan contexto textual e imagen.
- Decodificacion de hasta 32K de contexto verificada en los benchmarks de velocidad (4K y 32K), aunque la longitud maxima oficial no se documenta.
- Ejecucion en ExLlamaV3 y TabbyAPI, con recetas de despliegue en vLLM (mediante yeasah/vllm-exl3-plugin, NVIDIA sm_80+) y SGLang (mediante sybil-solutions/trellis-serve, sglang-exl3).
- Soporte de cache KV en fp8 y fp8_e4m3 en los lanzadores de vLLM y SGLang, lo que reduce el consumo de memoria en contexto largo.
- No se documenta soporte de tool calling, function calling, agentes, modo de razonamiento ni audio.

## Casos de uso

- Analisis de documentos escaneados: el modelo recibe imagenes de paginas y texto de la consulta y devuelve extracciones o resumenes; la variante de 12 GiB permite ejecutarlo en una GPU de 16 GiB sin recurrir a servicios externos.
- Atencion al cliente con adjuntos visuales: el pipeline image-text-to-text permite interpretar capturas, fotos de producto o tickets junto con el historial textual, manteniendo el proceso en infraestructura propia.
- Clasificacion y moderacion de imagenes con contexto: combinando la imagen con instrucciones textuales se pueden etiquetar contenidos y generar justificaciones; la variante de 2,50 bpw (7,97 GiB) cubre despliegues en GPU de 12 GiB.
- Extraccion de datos de formularios y facturas: se envia la imagen del documento junto con un esquema textual y se obtienen campos estructurados; el KLD de 0,00701 a 4,0 bpw limita la deriva respecto al modelo base.
- Asistencia sobre capturas de pantalla en herramientas de desarrollo: el modelo interpreta la captura y responde preguntas sobre errores o interfaz, con 121,7 tok/s en RTX 5090 para interaccion casi interactiva.
- Despliegue en estaciones de trabajo con GPU de consumo: la variante de 2,00 bpw (6,55 GiB) cabe en GPU de 8 GiB y mantiene 132,6 tok/s en RTX 5090 a 4K, adecuada para prototipos y pruebas locales.
- Servido por lotes en infraestructura NVIDIA sm_80+: mediante el plugin exl3 de vLLM o el servidor SGLang con KV en fp8 se puede escalar el modelo en clústeres existentes sin reentrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los unicos datos cuantitativos aportados son de fidelidad de cuantizacion (KLD) y de velocidad de decodificacion en RTX 5090.

| Rama | VRAM de pesos | KLD en dominio | KLD WikiText-2 | Decodificacion RTX 5090 (4K / 32K) | VRAM KV disponible en 5090 | GPU minima |
|---|---:|---:|---:|---:|---:|---|
| main (4,0bpw_sc) | 12,39 GiB | 0,00701 | 0,00827 | 121,7 / 120,6 tok/s | 18,1 GiB | 16 GiB |
| 3,50bpw | 10,89 GiB | 0,01060 | 0,01308 | 117,7 / 126,0 tok/s | 19,6 GiB | 16 GiB |
| 3,00bpw | 9,47 GiB | 0,01754 | 0,02127 | 105,9 / 118,2 tok/s | 21,0 GiB | 12 GiB |
| 2,50bpw | 7,97 GiB | 0,03504 | 0,04173 | 122,2 / 131,6 tok/s | 22,5 GiB | 12 GiB |
| 2,00bpw | 6,55 GiB | 0,07610 | 0,09425 | 132,6 / 122,2 tok/s | 24,0 GiB | 8 GiB |

Referencia BF16: 47,64 GiB de VRAM, PPL en dominio 1,7457, PPL en WikiText-2 6,3201, suelo de ruido KLD 0,00195.

## Requisitos de hardware

- VRAM de pesos segun variante: 12,39 GiB (4,0 bpw), 10,89 GiB (3,5 bpw), 9,47 GiB (3,0 bpw), 7,97 GiB (2,5 bpw) y 6,55 GiB (2,0 bpw). La referencia BF16 del modelo base requiere 47,64 GiB.
- GPU minima declarada: 16 GiB para 4,0 y 3,5 bpw; 12 GiB para 3,0 y 2,5 bpw; 8 GiB para 2,0 bpw.
- Cabe en GPU de consumo: las variantes de 2,00 y 2,50 bpw encajan en RTX 4080/4090 (16-24 GiB) y en GPUs de 12 GiB; la de 4,00 bpw cabe en RTX 4090 y en RTX 5090 (32 GiB), donde quedan 18,1 GiB libres para cache KV.
- Opciones de despliegue: ExLlamaV3 y TabbyAPI (libreria nativa exllamav3), vLLM con yeasah/vllm-exl3-plugin para NVIDIA sm_80+ y SGLang con sybil-solutions/trellis-serve y cuantizacion exl3.
- Rendimiento medido en RTX 5090: entre 105,9 y 132,6 tok/s de decodificacion a 4K de contexto, y entre 118,2 y 131,6 tok/s a 32K, segun variante; la variante de 2,00 bpw es la mas rapida a 4K y la de 2,50 bpw la mas rapida a 32K.
- Cache KV: se recomienda fp8 o fp8_e4m3 en los lanzadores de vLLM y SGLang para ampliar la ventana efectiva.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. La unica referencia directa es el propio modelo base sin cuantizar, con el que se compara a continuacion.

| Modelo | Formato | VRAM de pesos | KLD en dominio | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Inkling-2-Mini-EXL3 main (4,0 bpw) | EXL3 | 12,39 GiB | 0,00701 | Apache 2.0 | Hugging Face, ramas 4,0 a 2,0 bpw |
| Inkling-2-Mini-EXL3 (2,0 bpw) | EXL3 | 6,55 GiB | 0,07610 | Apache 2.0 | Hugging Face, rama 2,00bpw |
| thinkingmachines/Inkling-2-Mini (BF16) | BF16 | 47,64 GiB | referencia (suelo 0,00195) | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- La model card no documenta la arquitectura, el numero de parametros ni la longitud de contexto oficial del modelo base; cualquier planificacion de produccion debe verificarse en la ficha de thinkingmachines/Inkling-2-Mini.
- La cuantizacion introduce deriva respecto a BF16: el KLD en dominio pasa de 0,00701 a 4,0 bpw a 0,07610 a 2,0 bpw, casi 40 veces mayor. En tareas sensibles a la precision conviene usar 4,0 o 3,5 bpw.
- No se documentan idiomas soportados; no hay garantia de calidad multilingue fuera del ingles.
- No se documenta soporte de tool calling ni de razonamiento en varios pasos, por lo que no debe asumirse en pipelines de agentes.
- No hay datos de sesgos ni de tasas de alucinacion; el riesgo de alucinacion es el propio del modelo base y no se cuantifica en esta publicacion.
- La licencia Apache 2.0 permite uso comercial, pero las dependencias de servido (plugins de vLLM, SGLang y ExLlamaV3) tienen sus propias condiciones que deben revisarse.
- El repositorio declara un tamano de 0,0 GB y 0 descargas en el momento de la consulta; el despliegue requiere descargar explicitamente la revision deseada (main, 3.50bpw, 3.00bpw, 2.50bpw o 2.00bpw).
- La afinidad con NVIDIA sm_80+ es un requisito del plugin de vLLM; en hardware anterior o en aceleradores no NVIDIA el soporte no esta documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/superbolt-labs/Inkling-2-Mini-EXL3
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Coleccion de SuperBolt Labs: https://huggingface.co/collections/superbolt-labs/inkling-2-mini-6b2fcc2d2164d6df3f06cf88
- Recetas de despliegue: https://github.com/superbolt-labs/recipes/tree/main/models/thinkingmachines/inkling-2-mini
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
