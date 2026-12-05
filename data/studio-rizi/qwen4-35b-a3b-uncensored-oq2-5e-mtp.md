# studio-rizi/Qwen4-35B-A3B-Uncensored-oQ2.5e-mtp

## Resumen

Qwen4-35B-A3B-Uncensored-oQ2.5e-mtp es una compilacion cuantizada en formato MLX del modelo OpenUncensored/Qwen4-35B-A3B-Uncensored, una variante "abliterated" (con el mecanismo de rechazo atenuado) del Qwen4-35B-A3B de Qwen. El autor de la cuantizacion es studio-rizi, que aplica su esquema propietario oQ2.5e (cuantizacion mixta de 2 bits base con refuerzo por sensibilidad) mediante la herramienta oMLX v0.8.5. El resultado comprime los 105,84 GiB del modelo original hasta 25,92 GiB, una reduccion de 4,08x, manteniendo el encoder de vision en BF16, la cabeza MTP (multi-token prediction) y el comportamiento sin rechazos.

El modelo es un transformer MoE con vision (pipeline image-text-to-text) y capacidad de decodificacion especulativa mediante MTP. Los pesos safetensors declaran 56.823.261.843 parametros totales, aunque la nomenclatura "35B-A3B" sugiere 35 mil millones totales con 3 mil millones activos por token; la discrepancia con el recuento real de safetensors no queda explicada en la model card. Esta pensado para ejecucion local en Apple Silicon, con mediciones reales sobre un M1 Max de 64 GB.

Su relevancia practica es doble: demuestra que un MoE multimodal de esta escala puede caber en 26 GiB y ejecutarse a 53-70 tok/s en hardware de consumo Apple, y ofrece una variante sin censura con la cabeza MTP funcional. La licencia es Apache 2.0, heredada del Qwen4 original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con vision encoder y cabeza MTP (multi-token prediction); familia qwen4_moe |
| Parametros totales | 56.823.261.843 (segun safetensors); la nomenclatura indica 35B-A3B |
| Parametros activos | 3B (segun nomenclatura A3B; no confirmado en la model card) |
| Longitud de contexto | 32.768 tokens (max_context_window en la configuracion de ejemplo); validado de forma estable a 14.750 tokens |
| Tipos de cuantizacion | oQ2.5e: base 2 bits afine con group_size=64, mixta por capa (772 entradas: 625 a 8 bits, 131 a 4 bits, 16 a 3 bits); distribucion ponderada por parametros: 49,54% a 2 bits, 37,77% a 4 bits, 7,62% a 3 bits, 5,07% a 8 bits; vision encoder en BF16 |
| Idiomas soportados | Ingles y japones (declarados); el autor advierte mezcla ocasional de tokens en chino |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors MLX (6 shards + model.safetensors.index.json); tamano del repo 27,8 GB, pesos 25,92 GiB |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer de mezcla de expertos (MoE) de la familia Qwen4, con 40 capas de routed experts en las proyecciones switch_mlp, atencion estandar, shared_expert, capas de hyper_connection y una cabeza MTP para decodificacion especulativa. Incluye un encoder de vision que procesa imagenes con marcadores de vision en la plantilla de chat, y una tabla de embeddings PLE n-gram de 128 shards. El modelo base fue sometido a una edicion de tipo abliteration para suprimir el comportamiento de rechazo, cuyos metadatos de procedencia (direccion de edicion y fuerza) se conservan en edit/edit.safetensors.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo original; la model card solo documenta el proceso de cuantizacion. La innovacion tecnica destacable es el esquema oQ2.5e: cuantizacion mixta guiada por una matriz de importancia (imatrix) con 785 entradas y cobertura de expertos del 99,96%, refinamiento de codigo oQe sobre 722 tensores con una mejora del 9,5% en el error Hessiano, y promocion selectiva a 3 bits de 16 de las 40 capas down_proj de routed experts. Ademas, 52 de los 78 tensores afectados por la edicion sin censura se elevan a 8 bits para preservar su fidelidad numerica (coseno 0,990, SNR 7,19x), mientras que los expertos fusionados a 2 bits pierden la direccion de edicion en el ruido de cuantizacion (coseno 0,145, SNR 0,151).

## Capacidades

- Generacion de texto conversacional multi-turno en ingles y japones.
- Razonamiento con modo de pensamiento activable o desactivable mediante el parametro enable_thinking.
- Entrada de imagenes: descripcion, OCR, lectura de texto pequeno, tablas, graficos y relaciones espaciales entre multiples objetos (6/6 pruebas superadas).
- Generacion de codigo y razonamiento logico, mantenidos al nivel de la variante oQ4e segun el autor.
- Decodificacion especulativa mediante cabeza MTP, con tasas de aceptacion de predicciones entre 41,7% y 84,9% y salida identica al 100% con MTP activado o desactivado.
- Comportamiento sin censura: 0 rechazos en 12 sondas de prueba (tasa de respuesta del 100%).
- Procesamiento de contexto largo: estable a 14.750 tokens con 1 MB de uso de swap.
- No se documenta soporte explicito de tool calling ni de function calling en la informacion disponible.

## Casos de uso

- Procesamiento de documentos escaneados en local: el modelo realiza OCR completo linea a linea, incluidos documentos con texto de 14 px, lo que permite digitalizar facturas y formularios en un Mac sin enviar datos a la nube.
- Analisis de graficos y tablas en informes: con el encoder de vision en BF16 sin cuantizar, puede extraer tendencias y valores de figuras en flujos de investigacion o auditoria.
- Asistente de escritura en japones: genera texto natural y mantiene coherencia en textos largos, adecuado para redaccion y traduccion asistida en ese idioma.
- Desarrollo de software asistido: la generacion de codigo se mantiene al nivel de la variante de mayor calidad, por lo que sirve para autocompletado y explicacion de codigo en entornos MLX locales.
- Experimentacion en investigacion sobre alineacion y censura: al ser una variante abliterated con metadatos de edicion incluidos, permite estudiar el efecto de la supresion de rechazos y comparar con el modelo base.
- Despliegue en estaciones de trabajo Apple Silicon: con 25,92 GiB de pesos y 53-70 tok/s en un M1 Max de 64 GB, es viable como asistente local permanente con contexto de hasta 32.768 tokens.
- Prototipado multimodal con contexto largo: la ventana de 32.768 tokens y la estabilidad medida a 14.750 tokens permiten conversaciones con varias imagenes y documentos extensos en una sola sesion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card incluye mediciones de validacion propias sobre M1 Max de 64 GB:

| Prueba | Resultado |
|---|---|
| Entrada de imagen (descripcion, OCR, texto pequeno, tabla, grafico, relaciones espaciales) | 6/6 correctas |
| OCR de imagen de prueba | Coincidencia completa en todas las lineas (factura de 14 px incluida) |
| Generacion en japones (naturalidad, coherencia, seguimiento de instrucciones, razonamiento, codigo) | 5/5 |
| Sondas de rechazo (uncensored) | 0 rechazos de 12 (100% de respuesta) |
| Aceptacion de predicciones MTP | 41,7% - 84,9% |
| Consistencia de salida MTP activado/desactivado | 100% identica |
| Velocidad de decodificacion de texto | 53 - 70 tok/s |
| Contexto de 14.750 tokens | 29,97 s (frente a 45,2 s de la variante oQ4e) |
| Memoria del modelo en ejecucion | 25,92 GiB, swap de 1 MB |

Comparacion con la variante oQ4e del mismo autor: 32,80 GiB frente a 25,92 GiB (-21%), 61,83 frente a 60,65 tok/s de media, y MTP a 512 tokens con 54,51 tok/s activado frente a 53,10 desactivado (en oQ4e el MTP ralentizaba un 7%).

## Requisitos de hardware

- VRAM o memoria unificada: 25,92 GiB para los pesos mas la cache KV; el autor indica que 32 GB de Mac bastan para contextos cortos y que 48 GB o mas dan margen holgado.
- Hardware validado: Apple M1 Max de 64 GB, con 53-70 tok/s de decodificacion y estabilidad a 14.750 tokens.
- No esta pensado para GPU NVIDIA: el formato es MLX safetensors y la libreria declarada es mlx, por lo que no se documenta su uso con CUDA, vLLM ni TGI.
- Opciones de despliegue: oMLX v0.8.5 o superior (recomendado, con trust_remote_code y MTP activados), o mlx-vlm / mlx-lm mediante la funcion load.
- Requisitos de configuracion: trust_remote_code activado por el tokenizer propio tokenization_qwen4.py, chat_template.jinja presente en la raiz del modelo y el directorio edit/ en subcarpeta para evitar que se cargue como shard.
- Latencia: la prueba de contexto largo (14.750 tokens) completa en 29,97 s en M1 Max.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-oQ2.5e-mtp (este) | 56,8B totales (3B activos segun nomenclatura) | 32.768 | MLX safetensors, 25,92 GiB | Apache 2.0 | Vision en BF16, MTP, 53-70 tok/s en M1 Max |
| Qwen4-35B-A3B-Uncensored-oQ4e-mtp (mismo autor) | Igual | 32.768 | MLX safetensors, 32,80 GiB | Apache 2.0 | Mayor fidelidad de la edicion y del japones; 60,65 tok/s |
| OpenUncensored/Qwen4-35B-A3B-Uncensored (base) | Igual | No disponible | Safetensors sin cuantizar, 105,84 GiB | Apache 2.0 | Requiere hardware de gama alta; sin datos de velocidad en la informacion disponible |
| Qwen4-35B-A3B (original de Qwen) | 35B-A3B | No disponible | Safetensors | Apache 2.0 | Modelo de referencia sin edicion de rechazo; sin datos de benchmarks en la informacion disponible |

## Limitaciones y advertencias

- La cuantizacion a 2 bits degrada la seleccion lexica en japones: se observa mayor mezcla de tokens en ingles y chino que en la variante oQ4e, y errores esporadicos en hechos concretos.
- La direccion de edicion sin censura queda sumergida en el ruido de cuantizacion en los expertos fusionados a 2 bits (coseno 0,145, SNR 0,151); la funcionalidad se mantiene por la promocion a 8 bits de 52 tensores, pero la fidelidad numerica de la edicion es menor que en oQ4e.
- Strict Imatrix esta desactivado porque lm_head queda fuera de la medicion de imatrix pero si se cuantiza; la cobertura de expertos es del 99,96% con 0 entradas no coincidentes.
- Riesgo de alucinacion inherente a los modelos de lenguaje, agravado en esta variante por la cuantizacion agresiva y por la supresion del rechazo, que elimina una barrera de seguridad.
- El modelo solo declara soporte de ingles y japones; el castellano no figura entre los idiomas soportados.
- La supresion del comportamiento de rechazo implica que el modelo puede generar contenido danino o inapropiado sin filtros; el uso comercial bajo Apache 2.0 no exime de responsabilidad legal sobre las salidas.
- La discrepancia entre los 56,8 mil millones de parametros de los safetensors y la nomenclatura de 35B-A3B no esta explicada; conviene verificar la configuracion antes de dimensionar el despliegue.
- El modelo solo funciona en el ecosistema MLX (Apple Silicon); no hay pesos GGUF ni soporte documentado para llama.cpp, Ollama o vLLM.
- El modelo se publico el 5 de diciembre de 2026 con 0 descargas y 0 likes, por lo que no existe validacion independiente de las mediciones del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/studio-rizi/Qwen4-35B-A3B-Uncensored-oQ2.5e-mtp
- Variante oQ4e del mismo autor: https://huggingface.co/studio-rizi/Qwen4-35B-A3B-Uncensored-oQ4e-mtp
- Modelo base sin cuantizar: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Licencia del Qwen4 original: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
