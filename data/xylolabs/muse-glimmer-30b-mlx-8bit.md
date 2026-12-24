# Xylolabs/Muse-Glimmer-30B-MLX-8bit

## Resumen

Muse-Glimmer-30B-MLX-8bit es una cuantizacion de 8 bits en formato MLX del modelo multimodal meta-models/Muse-Glimmer-30B, publicada por Xylolabs el 4 de diciembre de 2026 y actualizada el 23 de diciembre del mismo ano. El modelo base es de tipo image-text-to-text, por lo que acepta imagenes y texto como entrada y genera texto como salida. La cuantizacion esta disenada para ejecutarse en Apple Silicon mediante la libreria MLX y su ecosistema mlx-lm.

La ficha tecnica del repositorio indica 586 descargas y 1 like en el momento de la consulta, con un tamano de repositorio de 29,6 GB. La cuantizacion emplea 8-bit affine con grupo de 64 y normas, escalas y sesgos en BF16, lo que mantiene una divergencia KL media de 0,001147 frente a la referencia BF16 en WikiText-2 y una tasa de coincidencia top-1 del 98,63 %. Existe una variante complementaria de 4 bits (OBS) publicada por el mismo autor.

Su relevancia actual radica en que permite ejecutar un modelo de 30.000 millones de parametros en memoria unificada de Macs con 48 GB o mas, manteniendo una fidelidad numerica muy cercana al modelo de referencia. La licencia Apache 2.0 facilita el uso comercial, aunque la ausencia de documentacion sobre idiomas, arquitectura detallada y benchmarks de tareas limita la evaluacion completa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) para la familia muse_glimmer; detalles internos no disponibles |
| Parametros totales | 30.000 millones (segun denominacion del modelo); recuento no verificado |
| Parametros activos | no disponible |
| Longitud de contexto | 32K (segun la tabla de hardware de la model card) |
| Tipos de cuantizacion | 8-bit affin con grupo 64 (esta variante); variante de 4-bit OBS disponible; pesos BF16 en la referencia |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (formato MLX); libreria mlx |

## Arquitectura y entrenamiento

El modelo base, meta-models/Muse-Glimmer-30B (referencia `1297fd7d`), sigue un diseno de transformer para tareas image-text-to-text y proporciona una ventana de contexto de 32K tokens. La model card no detalla el numero de capas, cabezas de atencion, dimension de embeddings ni si incorpora mecanismos adicionales como mezcla de expertos o atencion lineal; estos datos figuran como no disponibles.

La cuantizacion de Xylolabs aplica cuantizacion affin de 8 bits con grupo de 64, manteniendo normas, escalas y sesgos en BF16. Segun la model card, la fidelidad frente al modelo BF16 es alta: la divergencia KL media es 0,001147 en WikiText-2 y 0,001155 en prosa de retencion, con coincidencia top-1 del 98,63 % y 98,68 % respectivamente. Para comparar, la variante de 4 bits (OBS) del mismo autor obtiene una KL de 0,01938 en WikiText-2 con coincidencia top-1 del 94,56 %. No se dispone de informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto a partir de imagenes y texto (pipeline image-text-to-text).
- Conversacion multi-turno (tag conversational).
- Procesamiento de contexto de hasta 32K tokens en configuraciones de hardware documentadas.
- Cuantizacion de 8 bits que preserva la fidelidad numerica del modelo BF16 (98,63 % de coincidencia top-1 en WikiText-2).
- Ejecucion en Apple Silicon mediante MLX y mlx-lm.
- No hay informacion disponible sobre tool calling, agentes, razonamiento multi-paso, codigo, matematicas, thinking mode, audio u otras capacidades especiales.

## Casos de uso

- Asistente conversacional local en macOS: la cuantizacion de 8 bits en MLX permite ejecutar el modelo en Macs con 48 GB de memoria unificada, con hasta 32K tokens de contexto, sin depender de la nube y con fidelidad close al BF16.
- Analisis de documentos con imagenes en equipos de desarrollo: el pipeline image-text-to-text admite preguntas sobre capturas, diagramas o paginas escaneadas junto a texto de contexto largo.
- Prototipado de aplicaciones multimodales con exigencia de privacidad: al ejecutarse localmente en Apple Silicon, los datos no salen del dispositivo, lo que encaja en entornos sanitarios, legales o financieros con requisitos estrictos.
- Evaluacion comparativa de cuantizaciones: para investigadores que desean medir el impacto de 8-bit affine frente a 4-bit OBS y BF16, el repositorio ofrece metricas KL y top-1 frente a la referencia.
- Pipelines de investigacion con licencia permisiva: la licencia Apache 2.0 facilita la integracion en experimentos academicos y productos comerciales, siempre que se respete la atribucion.
- Despliegue en Mac Studio con 128 o 256 GB: permite mantener el modelo en memoria con contexto completo de 32K para tareas de analisis documental o generacion extensa en flujos por lotes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (tipo MMLU, HumanEval o GSM8K). La unica metrica reportada es la fidelidad de la cuantizacion frente a la referencia BF16:

| Variante | Tamano | WikiText-2 KL | WikiText-2 top-1 | Retencion KL | Retencion top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit (afinn g=64) | 29,60 GB | 0,001147 | 98,63 % | 0,001155 | 98,68 % |
| Xylolabs MLX 4-bit (OBS) | 16,07 GB | 0,01938 | 94,56 % | 0,01977 | 94,45 % |

## Requisitos de hardware

- VRAM o memoria unificada estimada: 29,60 GB para el modelo cuantizado; la model card recomienda un minimo de 48 GB de memoria unificada.
- Equipos documentados por el autor: MacBook Pro y Mac mini con 48 GB; MacBook Pro y Mac Studio con 64 GB; Mac Studio con 128 GB; Mac Studio Ultra con 256 GB. Todos con contexto de hasta 32K segun la tabla.
- La cuantizacion es para Apple Silicon (MLX); no se documenta soporte en GPUs NVIDIA ni en consumer GPUs x86.
- Opciones de despliegue: libreria MLX y mlx-lm (`mlx_lm.generate --model Xylolabs/Muse-Glimmer-30B-MLX-8bit --prompt ...`).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

Dentro de la informacion disponible solo se puede comparar con la propia referencia y la variante de 4 bits del mismo autor:

| Modelo | Parametros | Contexto | Tasa top-1 (WikiText-2) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs MLX 8-bit | 30B (no verificado) | 32K | 98,63 % | Apache 2.0 | HF (29,6 GB) |
| Xylolabs MLX 4-bit (OBS) | 30B (no verificado) | 32K | 94,56 % | Apache 2.0 | HF (16,07 GB) |
| meta-models/Muse-Glimmer-30B (BF16) | 30B | 32K | Referencia | No disponible en la informacion | HF |

No se dispone de datos de otros modelos comparables de la misma categoria (mismo tamano o misma tarea) en la informacion proporcionada.

## Limitaciones y advertencias

- El recuento de parametros no esta verificado; no conviene inferir el tamano de los pesos ni la VRAM a partir de la denominacion del modelo.
- La cuantizacion en MLX esta orientada a Apple Silicon; no se documenta funcionamiento en CUDA ni en otros backends.
- La model card no detalla arquitectura interna, datos de entrenamiento, idiomas ni sesgos conocidos; cualquier despliegue en produccion deberia validar esos extremos con pruebas propias.
- No hay benchmarks de tareas (razonamiento, codigo, matematicas) que permitan estimar el rendimiento real frente a modelos similares.
- Al ser una cuantizacion, puede introducir degradacion en tareas sensibles a precision numerica aunque la KL sea baja.
- La licencia Apache 2.0 permite uso comercial con atribucion, pero se recomienda verificar que el modelo base comparte dichos terminos.
- La existencia de una variante de 4 bits del mismo autor sugiere que las preferencias de calidad/memoria conviene evaluarlas segun el dispositivo target.

## Enlaces

- Repositorio del modelo en Hugging Face: https://huggingface.co/Xylolabs/Muse-Glimmer-30B-MLX-8bit
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-30B
- Variante de 4 bits: https://huggingface.co/Xylolabs/Muse-Glimmer-30B-MLX-4bit
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/muse-glimmer-30b-mlx-8bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio tensix-bfp-gptq (assets): https://github.com/XylolabsInc/tensix-bfp-gptq
