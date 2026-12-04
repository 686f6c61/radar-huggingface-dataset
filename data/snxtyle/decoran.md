# snxtyle/decoran

## Resumen

Decoran es un adaptador LoRA publicado por el usuario snxtyle sobre el modelo multimodal krutrim-ai-labs/Chitrapathak-2, orientado a tareas de OCR de documentos y reconstruccion de tablas en HTML para el ambito indic. No se trata de un modelo completo, sino de un adaptador de bajo rango en formato PEFT que debe cargarse junto al modelo base para funcionar. Su identidad interna de experimento es `chitrapathak_v3_failure_focused_4k_20261117`, lo que sugiere un ajuste centrado en corregir casos de fallo detectados en una version previa, con un conjunto de aproximadamente 4.000 ejemplos.

El proposito declarado es servir como adaptador de produccion para el pipeline image-text-to-text del modelo base, especializandose en la conversion de paginas de documentos a HTML, incluyendo tablas. La model card menciona su uso dentro de una interfaz denominada Indic DocRecon UI, con un preprocesado tipico de `max_side=1280` sobre imagenes sin procesar.

La relevancia de esta ficha es limitada pero concreta: se trata de un adaptador muy reciente (publicado el 1 de diciembre de 2026), con solo 21 descargas y sin likes, lo que indica un uso experimental o interno mas que una adopcion comunitaria amplia. La informacion publicada es escasa y no incluye detalles sobre datos de entrenamiento, hiperparametros del LoRA ni evaluaciones cuantitativas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre un modelo base multimodal image-text-to-text; la arquitectura del modelo base no se detalla en la informacion disponible |
| Parametros totales | No disponible (el repositorio ocupa 0,2 GB y contiene solo el adaptador) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (la carga de ejemplo usa `torch_dtype="bfloat16"`) |
| Idiomas soportados | No disponible; las etiquetas indican enfoque en documentos indic |
| Licencia | other (derivada de Chitrapathak-2; obliga a respetar la licencia del modelo base y de los datos de entrenamiento) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA, no fusionado) |

## Arquitectura y entrenamiento

Decoran no define una arquitectura propia: es un adaptador LoRA de tipo PEFT que se inyecta en el modelo base krutrim-ai-labs/Chitrapathak-2, un modelo multimodal de tipo image-text-to-text. El adaptador se distribuye sin fusionar con el modelo base, de modo que la inferencia requiere cargar primero Chitrapathak-2 en precision bfloat16 y despues aplicar el adaptador mediante `PeftModel.from_pretrained`.

La informacion disponible no detalla el rango del LoRA, los modulos objetivo, la tasa de aprendizaje ni el numero exacto de pasos. El identificador interno `chitrapathak_v3_failure_focused_4k_20261117` apunta a un entrenamiento de tipo failure-focused sobre aproximadamente 4.000 ejemplos, orientado a reforzar los casos en los que el modelo base fallaba en la conversion de documentos a HTML. No se documenta si hubo RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Reconocimiento optico de caracteres (OCR) sobre imagenes de documentos, con salida en texto y en HTML.
- Reconstruccion de tablas en HTML a partir de imagenes de paginas de documentos.
- Procesamiento image-text-to-text heredado del modelo base multimodal.
- Enfoque especifico en documentos del ambito indic (etiqueta `indic`).
- Integracion prevista en una interfaz de reconstruccion documental (Indic DocRecon UI).
- No se documentan capacidades de tool calling, function calling, razonamiento multi-paso ni modo thinking en la informacion disponible.

## Casos de uso

- Digitalizacion de tablas en documentos indic: el adaptador convierte imagenes de tablas en HTML estructurado, lo que permite posteriormente parsear filas y columnas a CSV o bases de datos. Es adecuado porque el ajuste se ha orientado especificamente a la generacion de HTML de tablas.
- Extraccion de contenido de paginas escaneadas: con el preprocesado indicado (`max_side=1280`, imagen sin recortes), el modelo genera el HTML de la pagina completa, util para pipelines de archivado documental.
- Alimentacion de un visor de documentos: la Indic DocRecon UI mencionada en la model card sugiere su uso para renderizar la reconstruccion de la pagina junto al original, facilitando la revision humana.
- Correccion de fallos de OCR en produccion: al ser un adaptador failure-focused, encaja en flujos donde el modelo base cometia errores recurrentes y se necesita una capa de mejora sin reentrenar el modelo completo.
- Prototipado rapido de pipelines de documentos indic: al ocupar solo 0,2 GB y cargarse con PEFT, permite experimentar con bajo coste de almacenamiento sobre el modelo base ya desplegado.
- Preprocesado para sistemas de recuperacion de informacion: el HTML generado puede trocearse y indexarse para busqueda sobre corpus de documentos escaneados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador en si ocupa 0,2 GB, pero la inferencia requiere cargar el modelo base Chitrapathak-2 completo en memoria; los requisitos de VRAM dependen de dicho modelo base, cuyos parametros no se detallan en la informacion disponible.
- La carga de ejemplo emplea bfloat16, lo que implica que se necesita una GPU con soporte para ese tipo de dato (Ampere o posterior, como A100, H100 o RTX 3090/4090).
- No se dispone de datos sobre si el modelo base cabe en GPU de consumo; debe consultarse la ficha de krutrim-ai-labs/Chitrapathak-2.
- Opciones de despliegue: la ruta documentada es transformers con PEFT (`AutoModelForImageTextToText` + `PeftModel`). No se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Decoran | Adaptador LoRA sobre Chitrapathak-2 | No disponible | No disponible | other | Especifico para OCR y tablas HTML en documentos indic |
| Chitrapathak-2 (modelo base) | Multimodal image-text-to-text | No disponible | No disponible | No disponible | Modelo completo de krutrim-ai-labs sobre el que se aplica el adaptador |
| Alternativas OCR indic | No disponible | No disponible | No disponible | No disponible | No se dispone de informacion sobre modelos comparables en la documentacion proporcionada |

## Limitaciones y advertencias

- La informacion publicada es muy escasa: no hay datos de entrenamiento, evaluaciones ni hiperparametros, lo que dificulta validar su calidad frente al modelo base.
- Es un adaptador, no un modelo autonomo: sin Chitrapathak-2 no funciona, y hereda todas las limitaciones y sesgos del modelo base.
- La licencia es "other" y derivada del modelo base; es obligatorio revisar la licencia de Chitrapathak-2 y de los datos de entrenamiento antes de cualquier uso comercial.
- La model card advierte explicitamente de que el HTML generado debe sanearse antes de renderizarse en un navegador, eliminando scripts y manejadores de eventos, por riesgo de inyeccion.
- Riesgo de alucinacion en la transcripcion de texto y tablas: como todo modelo generativo de OCR, puede inventar contenido no presente en la imagen.
- No se documentan los idiomas soportados mas alla de la etiqueta indic.
- El preprocesado esta fijado a `max_side=1280`; imagenes de mayor resolucion pueden degradar la calidad si no se sigue ese flujo.
- Proyecto con muy poca traccion (21 descargas, 0 likes) y sin garantias de mantenimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/snxtyle/decoran
- Modelo base: https://huggingface.co/krutrim-ai-labs/Chitrapathak-2
