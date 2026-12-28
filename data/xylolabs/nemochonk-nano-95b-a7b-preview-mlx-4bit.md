# Xylolabs/NemoChonk-Nano-95B-A7B-Preview-MLX-4bit

## Resumen
NemoChonk-Nano-95B-A7B-Preview-MLX-4bit es una cuantizacion en 4 bits (formato MXFP4) para Apple Silicon del modelo Mistral 5 Nano, publicado por Xylolabs. El modelo base, desarrollado por Mistral AI en colaboracion con NVIDIA a traves de la Nemotron Coalition, es un transformer de tipo mixtura de expertos (MoE) con 95,2 miles de millones de parametros totales y solo 6,7 miles de millones activos por token, lo que reduce el coste de inferencia en cargas de alto volumen.

Su relevancia radica en combinar una ventana de contexto de 1 millon de tokens, entrada multimodal (texto e imagen) y un esfuerzo de razonamiento ajustable por peticion (low, high, max) en un paquete que el autor original disena para caber en una sola GPU H100 o H200. Esta variante concreta traslada esos pesos a MLX 4-bit para equipos con chips Apple, con una fidelidad reportada frente a la referencia nativa MXFP4 + BF16 de 0,0018 de divergencia KL media y un 98,4 % de acuerdo top-1.

Es una publicacion reciente (creada el 17 de diciembre de 2026, actualizada el 28 de diciembre de 2026) con 561 descargas y sin likes, orientada a desarrolladores que quieren ejecutar un modelo de la familia Mistral 5 de forma local en Mac. No es un modelo nuevo: es una redistribucion cuantizada del checkpoint oficial de Mistral.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de tipo mixtura de expertos (MoE), familia Mistral Large 5 |
| Parametros totales | 95,2 mil millones |
| Parametros activos | 6,7 mil millones |
| Longitud de contexto | 1 millon de tokens |
| Tipos de cuantizacion | 4-bit MXFP4 (variante MLX); el repositorio del autor publica tambien versiones de 2 y 3 bits |
| Idiomas soportados | Aproximadamente 50 segun la model card del modelo base; el listado detallado no esta disponible |
| Licencia | Mistral 5 Ecosystem Open-Weight License (con atribucion segun NOTICE) |
| Formato de pesos | Safetensors en formato MLX (`library_name: mlx`), tokenizador `tekken.json` (n4-v6, vocabulario de ~262k) |
| Pipeline | image-text-to-text (entrada de texto e imagen, salida de texto) |
| Precision de referencia | MXFP4 en el modelo base; BF16 como referencia de comparacion |
| Hardware objetivo | Apple Silicon (esta variante); una H100 o H200 en FP8 para el modelo base |
| Tamano del repositorio | 56,7 GB (pesos de 4 bits: 56,618 GB segun la tabla del autor) |
| Esfuerzo de razonamiento | Low / High / Max (por defecto, High) |

## Arquitectura y entrenamiento
El modelo base es un transformer de tipo mixtura de expertos de 95,2B parametros totales con 6,7B activos, disenado para servir en una sola GPU de alta gama. Utiliza una ventana de contexto de 1 millon de tokens y un tokenizador n4-v6 con un vocabulario de aproximadamente 262.000 entradas. La model card del modelo base indica que Mistral 5 Nano Preview es el primer modelo preentrenado conjuntamente con NVIDIA a traves de la Nemotron Coalition. El detalle de composicion del dataset, numero de tokens de entrenamiento y si hubo fases de RLHF o DPO no esta disponible en la informacion proporcionada.

Esta variante de Xylolabs aplica una cuantizacion MLX de 4 bits con pesos en formato MXFP4 para ejecucion en Apple Silicon. La informacion de entrenamiento posterior, la receta de destilacion o las innovaciones tecnicas del modelo base (por ejemplo, decodificacion especulativa o atencion eficiente) no se detallan en la documentacion disponible. El esfuerzo de razonamiento es configurable por peticion tambien en MLX, ya que el ejemplo de uso del autor pasa `reasoning_effort="low"` a la peticion de chat.

## Capacidades
- Generacion de texto en aproximadamente 50 idiomas segun la model card del modelo base.
- Entrada multimodal: procesa imagenes y texto y produce texto.
- Razonamiento configurable por peticion con tres niveles de esfuerzo (low, high, max).
- Ventana de contexto de 1 millon de tokens, adecuada para documentos largos y sesiones agenticas extensas.
- Generacion de codigo y tareas de programacion, segun el uso previsto declarado por Mistral.
- Razonamiento multi-paso y tareas complejas, con el nivel de esfuerzo max como configuracion para workloads mas exigentes.
- Cuantizacion XOR e implementacion MLX: ejecucion local en Apple Silicon, ademas de las opciones de despliegue del modelo base en GPU.
- Tool calling y function calling: no hay datos explicitos en la informacion proporcionada sobre su soporte formal, aunque el uso previsto menciona copilotos y flujos agenticos.

## Casos de uso
- Asistentes de documentacion extensa: con 1M tokens de contexto, el modelo puede recibir manuales tecnicos completos, especificaciones o expedientes completos y responder preguntas sin troceado agresivo.
- Copilotos y chat de alto volumen: con solo 6,7B parametros activos, el coste de inferencia por peticion es bajo para despliegue SaaS con muchas sesiones concurrentes.
- Generacion de codigo en produccion: el modelo base esta orientado a chat, copilotos y codigo; puede integrarse en pipelines de revision y propuestas de parche, con el nivel de esfuerzo ajustado segun latencia deseada.
- Flujos agenticos largos: la ventana de 1M tokens permite mantener historiales de herramienta, resultados intermedios y contexto de tarea sin truncar; el esfuerzo max se reserva para pasos complejos.
- Analisis de documentos con imagenes: la entrada image-text-to-text permite clasificar o extraer informacion de capturas, diagramas y facturas junto con texto asociado.
- Despliegue local en equipos Mac: esta variante MLX 4-bit permite ejecutar un modelo de 95B parametros totales en Apple Silicon sin depender de GPU NVIDIA.
- Traduccion y resumenes multilingues: para traducir o resumir contenido en un conjunto amplio de idiomas (aproximadamente 50 segun el modelo base).
- Prototipado de investigacion: los investigadores pueden ejecutar y, segun la licencia, afinar un modelo de esta familia localmente antes de escalar a infraestructura.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card solo incluye metricas de fidelidad de la cuantizacion frente a la referencia nativa MXFP4 + BF16:

| Cuantizacion | Tamano (GB) | Mean KL | WikiText-2 KL | Chat KL | Held-out KL | Mean Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 2-bit | 32,478 | 0,2322 | 0,2327 | 0,1762 | 0,2875 | 81,5 % |
| Xylolabs MLX 3-bit | 48,163 | 0,0374 | 0,0352 | 0,0253 | 0,0518 | 92,7 % |
| Xylolabs MLX 4-bit | 56,618 | 0,0018 | 0,0017 | 0,0013 | 0,0025 | 98,4 % |

La evaluacion se hizo sobre WikiText-2, Mistral v15 chat y prosa retenida, comparando contra MXFP4 nativo + BF16.

## Requisitos de hardware
- VRAM estimada: el repositorio de pesos ocupa 56,7 GB, lo que exige al menos esa cantidad de memoria unificada en Apple Silicon. No se dispone de medidos de VRAM adicionales para KV cache con 1M de contexto.
- El modelo base se disena para ejecutarse en una sola GPU H100 o H200 en precision FP8.
- GPU recomendadas para el modelo base: una H100 o H200. Para esta variante, equipos Apple Silicon con memoria unificada suficiente (entre 64 y 128 GB segun la configuracion de la maquina).
- En consumer GPU: el modelo base de 95,2B parametros totales no cabe en tarjetas consumer tipicas; la variante MLX 4-bit esta orientada a Apple Silicon, no a RTX 4090 o similares.
- Opciones de despliegue: MLX (`pip install mlx`, `mlx` con el cargador propio `mlx_mistral_large5.py` incluido en el repo), `mistral-common` para tokenizacion y `huggingface-hub` para descarga; el modelo base admite despliegue en infraestructura NVIDIA.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-MLX-4bit | 95,2B / 6,7B | 1M tokens | Mistral 5 Ecosystem Open-Weight License | Hugging Face, formato MLX |
| Mistralai/NemoChonk-Nano-95B-A7B-Preview (base) | 95,2B / 6,7B | 1M tokens | Mistral 5 Ecosystem Open-Weight License | Hugging Face, MXFP4 nativo |
| Xylolabs MLX 3-bit | 95,2B / 6,7B | 1M tokens | Mistral 5 Ecosystem Open-Weight License | Hugging Face, MLX 3-bit, 48,2 GB |
| Xylolabs MLX 2-bit | 95,2B / 6,7B | 1M tokens | Mistral 5 Ecosystem Open-Weight License | Hugging Face, MLX 2-bit, 32,5 GB |

No se dispone de datos comparativos de rendimiento de tareas (solo fidelidad de la cuantizacion) ni de otras familias de modelos en la informacion proporcionada.

## Limitaciones y advertencias
- No esta disenado para diagnostico medico, asesoramiento legal ni decisiones de alto impacto sin revision humana, segun la model card del modelo base.
- Riesgo de alucinacion: propio de los modelos de lenguaje; no hay estimaciones especificas en la informacion disponible.
- Sesgos conocidos: no se documentan sesgos concretos en la informacion proporcionada.
- Restricciones de licencia: la licencia es Mistral 5 Ecosystem Open-Weight License, con obligaciones de atribucion segun el archivo NOTICE; conviene revisar los terminos antes de uso comercial.
- Idiomas: se declaran aproximadamente 50 idiomas, pero no se detalla el nivel de calidad por idioma.
- La cuantizacion a 4 bits introduce una divergencia no nula frente a la referencia (KL media 0,0018, top-1 98,4 %); tareas sensibles deberian validarse antes de produccion.
- La variante MLX esta limitada a Apple Silicon; en plataformas NVIDIA o x86 conviene usar el modelo base.
- El contexto de 1M tokens tiene implicaciones de memoria (KV cache) que no se cuantifican en la model card.
- Este repositorio es una redistribucion cuantizada no oficial de Xylolabs; conviene contrastar con la publicacion oficial de Mistral AI.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-MLX-4bit
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Variante MLX 2-bit: https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-MLX-2bit
- Variante MLX 3-bit: https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-MLX-3bit
- Guia del Model Zoo: https://modelzoo.xylolabs.com/m/nemochonk-nano-95b-a7b-preview-mlx-4bit/
- Repositorio MLX: https://github.com/ml-explore/mlx
- Repositorio del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
- Pagina de Mistral AI en Hugging Face: https://huggingface.co/mistralai
- Metodologia de benchmarks: https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-MLX-4bit/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-MLX-4bit/blob/main/LICENSE.md
