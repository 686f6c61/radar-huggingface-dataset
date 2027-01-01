# Xylolabs/Qwen4-35B-A3B-Uncensored-Aggressive-NVFP4

## Resumen

Xylolabs/Qwen4-35B-A3B-Uncensored-Aggressive-NVFP4 es una cuantizacion NVFP4 (FP4 de 4 bits) del modelo Qwen4-35B-A3B de Qwen, publicada por Xylolabs. Segun el nombre y los metadatos, se trata de una variante MoE (expertos mezclados) de 35.000 millones de parametros totales con aproximadamente 3.000 millones activos, sometida a un proceso de abliteracion/uncensoring ("Uncensored-Aggressive") para eliminar los mecanismos de rechazo del modelo base.

El modelo esta etiquetado como image-text-to-text, lo que indica soporte de entrada multimodal (imagen y texto), y su cuantizacion NVFP4 con ModelOpt apunta a despliegue en hardware NVIDIA compatible con FP4 (Blackwell y posteriores). El repositorio ocupa 46,9 GB y el acceso es restringido: requiere aceptar condiciones en Hugging Face antes de descargar los pesos.

Su relevancia actual radica en combinar un modelo MoE de la generacion Qwen4 con cuantizacion de 4 bits nativa de NVIDIA, lo que reduce el coste de inferencia y memoria frente a los pesos en precision completa, a cambio de perder las salvaguardas de contenido del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (qwen4_moe), segun metadatos; detalles de capas no disponibles |
| Parametros totales | 35B (segun nombre del modelo; recuento sin verificar) |
| Parametros activos | ~3B (segun nombre del modelo: A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 / FP4 (4 bits, ModelOpt); metadatos tambien indican 8-bit |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Los metadatos identifican la arquitectura como qwen4_moe, un transformer de mezcla de expertos con 35B de parametros totales y unos 3B activos por token. El modelo base es Qwen/Qwen4-35B-A3B, derivado del que esta cuantizacion toma los pesos. La capa de cuantizacion emplea NVFP4 (formato FP4 de NVIDIA) mediante ModelOpt, lo que implica pesos de 4 bits y, presumiblemente, escalas por bloque para preservar precision; los detalles exactos del esquema de cuantizacion no estan disponibles en la informacion proporcionada.

No hay informacion disponible sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni innovaciones tecnicas especificas del modelo base. La variante "Uncensored-Aggressive" aplica tecnicas de abliteracion (modificacion de direcciones de activacion o pesos para suprimir el comportamiento de rechazo), aunque el metodo concreto no se detalla en los metadatos.

## Capacidades

- Generacion de texto y razonamiento en el modelo base Qwen4-35B-A3B.
- Entrada multimodal imagen-texto (pipeline image-text-to-text), con soporte de vision para describir o razonar sobre imagenes.
- Comportamiento sin filtros de rechazo ("uncensored"), orientado a respuestas directas en dominios sensibles o creativos.
- Soporte de tool calling / function calling: no confirmado explicitamente en los metadatos, aunque es habitual en la familia Qwen; no disponible como dato verificado.
- Capacidades de agente y razonamiento multi-paso: no disponibles como dato verificado.
- Capacidades multilingues: no disponibles; no se listan idiomas.
- Modo de razonamiento o etiquetas think: no disponible.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar el efecto de la abliteracion comparando sus respuestas con las del Qwen4-35B-A3B original, util para evaluar hasta que punto se suprimen los rechazos y que riesgos introduce.
- Analisis de criticas y redaccion editorial sin filtros: redaccion de contenido creativo o satirico donde los modelos alineados suelen rechazar peticiones, con la ventaja de un MoE de solo 3B activos por token.
- Procesamiento de imagenes con razonamiento textual: descripcion tecnica de imagenes, extraccion de informacion de capturas o diagramas y generacion de informes, aprovechando la entrada image-text-to-text.
- Despliegue en entornos con GPU Blackwell para alta eficiencia: la cuantizacion NVFP4 reduce el ancho de banda de memoria y permite servir el MoE con menor huella de VRAM que en BF16.
- Evaluacion de pipelines de cuantizacion FP4: como referencia para medir degradacion de calidad de ModelOpt NVFP4 frente a pesos completos en tareas de texto y vision.
- Prototipado local de asistentes de nicho: en escenarios donde el filtrado excesivo del modelo base es un problema (ficcion, roleplay, analisis de contenido controvertido), siempre bajo evaluacion legal y etica previa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: con ~35B parametros en NVFP4 (4 bits), los pesos ocupan del orden de 17-20 GB, mas escalas y overhead de runtime; el repositorio de 46,9 GB incluye probablemente multiples ficheros o versiones, no solo una cuantizacion.
- Hardware recomendado: GPU NVIDIA Blackwell (B200, B100, RTX 50xx) o posterior con soporte nativo FP4/NVFP4; en arquitecturas previas (Hopper, Ada) la ejecucion NVFP4 requiere emulacion o no esta soportada, segun el runtime.
- GPU consumer: cabe previsiblemente en RTX 5090 (32 GB) con margen si el runtime soporta NVFP4; en RTX 4090 seria necesaria de-cuantizacion o ejecucion parcial en CPU, no recomendada.
- Opciones de despliegue: vLLM y TensorRT-LLM (soporte FP4/NVFP4 en Blackwell), TensorRT Model Optimizer para conversiones; llama.cpp/Ollama no tienen soporte confirmado de NVFP4 en la informacion disponible.
- Latencia y throughput: no disponibles; como MoE con ~3B activos, se espera throughput alto por token generado, pero sin datos medidos no se puede cuantificar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Cuantizacion | Acceso |
|---|---|---|---|---|---|
| Xylolabs/Qwen4-35B-A3B-Uncensored-Aggressive-NVFP4 | 35B MoE (~3B activos) | no disponible | apache-2.0 | NVFP4 | Restringido (gated) |
| Qwen/Qwen4-35B-A3B (base) | 35B MoE (~3B activos) | no disponible | apache-2.0 (segun modelo derivado) | BF16/FP16 (previsiblemente) | Publico en HF |
| Otras variantes uncensored de la familia Qwen | no disponible | no disponible | variable | GGUF/AWQ/GPTQ | variable |

La comparativa directa con modelos de la misma categoria no esta disponible en la informacion proporcionada; el unico punto de referencia seguro es el modelo base Qwen/Qwen4-35B-A3B, del que esta ficha deriva y frente al cual pierde el alineamiento de seguridad y adopta cuantizacion FP4.

## Limitaciones y advertencias

- Alucinaciones: como todo LLM de la familia Qwen, puede generar afirmaciones incorrectas; la cuantizacion a 4 bits puede incrementar ligeramente los errores frente a BF16.
- Sesgos y seguridad: la variante "Uncensored-Aggressive" ha sido abliterada, por lo que puede producir contenido sensible, ofensivo o ilegal; no es apta para aplicaciones orientadas al publico sin filtros adicionales.
- Licencia: apache-2.0 permite uso comercial, pero el cumplimiento de las leyes locales sobre contenido generado recae en el desplegador; el acceso esta restringido (gated) en Hugging Face.
- Idiomas y contexto: no hay informacion sobre idiomas cubiertos ni longitud de contexto; verificar antes de usar en produccion.
- Hardware: NVFP4 exige GPUs NVIDIA Blackwell o posterior y runtimes compatibles; no es portable a hardware AMD ni a GPUs antiguas sin conversion.
- La cifra de 35B parametros proviene del nombre del modelo y no esta verificada; no se debe inferir VRAM exacta a partir de ella sin comprobar los ficheros de pesos.
- El proceso de abliteracion puede degradar tareas de razonamiento o seguir instrucciones en areas no relacionadas con la seguridad; evaluar calidad antes de producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen4-35B-A3B-Uncensored-Aggressive-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- TensorRT Model Optimizer (NVFP4): no se proporciono enlace en la informacion disponible
- Paper, blog o demo: no disponibles en la informacion proporcionada
