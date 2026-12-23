# xv0y5ncu/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-GLQ-trellis-3inst-3bpw

## Resumen

NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-GLQ-trellis-3inst-3bpw es una cuantizacion a 3 bits por peso del modelo multimodal NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-BF16, publicada por el usuario xv0y5ncu. El checkpoint emplea GLQ (trellis-coded quantization QTIP TCQ variante 3inst, combinada con transformada de Hadamard aleatorizada y LDLQ) para comprimir los pesos del modelo de lenguaje, que se mantienen comprimidos en memoria y se decodifican al vuelo mediante un kernel CUDA fusionado. El modelo base pertenece a la familia Nemotron 3.5 de NVIDIA y sigue una arquitectura híbrida `nemotron_h_omni` con 120B parametros totales y 12B activos, lo que indica un diseno tipo mixture-of-experts.

La relevancia de este checkpoint radica en que reduce el espacio de pesos a aproximadamente 55 GB en el repositorio, frente al tamano de un BF16 de 120B, permitiendo servir un modelo de esa escala en hardware mas modesto. La cuantizacion se aplica unicamente al modelo de lenguaje; la torre de vision y el proyector permanecen en bf16. Aunque la pipeline declarada es image-text-to-text, el autor advierte de que solo se ha validado la generacion de texto de extremo a extremo y que la entrada de imagen y video no ha sido probada en este build.

El modelo esta pensado para despliegue con vLLM y requiere versiones concretas de software (glq >= 0.8.33 y transformers >= 5.18, con 5.19.0 como version probada) debido a cambios de nombres de campos en la configuracion del modelo base. La licencia es OpenMDW 1.1 y los idiomas declarados son ingles, espanol, frances, aleman, italiano y japones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | nemotron_h_omni (hibrida, con modelo de lenguaje cuantizado y torre de vision en bf16) |
| Parametros totales | 120B en el modelo base; 27.507.708.424 parametros de pesos completos segun metadatos del Hub |
| Parametros activos | 12B (segun el nombre del modelo, sugerente de MoE; no confirmado en la informacion disponible) |
| Longitud de contexto | 131072 tokens (valor usado en el ejemplo de vLLM; no se indica el maximo oficial) |
| Tipos de cuantizacion | GLQ 3.0 bits/peso (trellis-coded, variante 3inst, RHT + LDLQ); pesos del LM cuantizados, vision tower y proyector en bf16 |
| Idiomas soportados | en, es, fr, de, it, ja |
| Licencia | OpenMDW 1.1 (`other`, license_name openmdw-1.1) |
| Formato de pesos | safetensors (repo de 55.0 GB; libreria vllm) |

## Arquitectura y entrenamiento

El modelo base es NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-BF16, de la familia Nemotron 3.5 de NVIDIA, con arquitectura `nemotron_h_omni` que combina un modelo de lenguaje de gran escala con capacidad multimodal (torre de vision y proyector). El nombre indica 120B parametros totales y 12B activos, patron tipico de mixture-of-experts, aunque la informacion disponible no detalla el numero de expertos ni la configuracion de enrutamiento. Los datasets de referencia son `nvidia/nemotron-pre-training-datasets` y `nvidia/nemotron-post-training-v3`, lo que sugiere un pipeline de preentrenamiento seguido de postentrenamiento, sin que se especifiquen tokens totales, composicion del dataset ni si se empleo RLHF o DPO.

La innovacion principal de este checkpoint es el metodo de cuantizacion GLQ: cuantizacion con libro de codigos trellis (QTIP TCQ, variante 3inst) a 3.0 bits/peso uniforme, con una sola pasada de decodificacion y sin apilamiento de residuales. Se aplica una transformada de Hadamard aleatorizada (RHT) y LDLQ sobre los pesos, y la decodificacion se realiza al vuelo mediante un kernel CUDA fusionado. El autor reporta un SQNR medio de pesos de 15.39 dB sobre 41232 capas cuantizadas, con calibracion de 128 muestras x 2048 tokens de WikiText-2. El modelo base incluye etiquetas think en su plantilla de chat, con razonamiento activado por defecto; NVIDIA recomienda muestreo con temperatura 1.0 y top_p 0.95.

## Capacidades

- Generacion de texto conversacional en seis idiomas (en, es, fr, de, it, ja).
- Razonamiento con modo think activado por defecto en la plantilla de chat (etiquetas think).
- Capacidad multimodal declarada por la pipeline image-text-to-text, aunque la entrada de imagen y video no ha sido validada en este build cuantizado.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades matematicas y de codigo: no disponibles en la informacion proporcionada.
- Capacidades de audio: no disponibles en la informacion proporcionada.
- Contexto de hasta 131072 tokens en el ejemplo de despliegue con vLLM.

## Casos de uso

- Servicio de chat multilingue con contexto largo: el modelo puede atender conversaciones multi-turno en seis idiomas aprovechando una ventana de hasta 131072 tokens, adecuado para asistencia documental o analisis de conversaciones extensas.
- Despliegue de un modelo de 120B en infraestructura limitada: la cuantizacion a 3 bpw reduce el espacio de pesos a unos 55 GB, permitiendo servir el modelo en una o dos GPU de 80 GB en lugar de requerir el tamaño completo en BF16.
- Generacion de texto en produccion con vLLM: el checkpoint esta preparado para el motor vLLM con cuantizacion `glq`, con ejemplos de codigo listos para servir como API de generacion.
- Razonamiento asistido con modo think: para tareas que requieren cadenas de razonamiento, la plantilla abre un bloque think por defecto, util en analisis de problemas complejos.
- Evaluacion de tecnicas de cuantizacion extrema: investigadores pueden comparar el rendimiento de GLQ a 3 bpw frente al modelo base BF16 en tareas de texto, usando el SQNR reportado (15.39 dB) como referencia de calidad de reconstruccion de pesos.
- Prototipado de aplicaciones multimodales: aunque la entrada de imagen no esta validada en este build, el modelo conserva la torre de vision en bf16, por lo que puede servir como base para experimentos futuros una vez validada la ruta multimodal.
- Integracion en pipelines de generacion de codigo o agentes: no disponible en la informacion proporcionada; no hay evidencia de soporte de tool calling en este checkpoint.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de calidad reportado es el SQNR medio de pesos de 15.39 dB sobre 41232 capas cuantizadas, con calibracion de 128 muestras x 2048 tokens de WikiText-2. No hay resultados de MMLU, HumanEval, GSM8K ni comparativas de rendimiento frente al modelo base BF16.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 55.0 GB, por lo que se necesita al menos esa cantidad de memoria para los pesos, mas overhead de KV cache y activaciones; con contexto de 131072 tokens el requisito de VRAM crece de forma significativa.
- GPU recomendadas: no se especifican en la informacion disponible; por el tamano del checkpoint, encaja en GPU de 80 GB (A100, H100) o en configuraciones multi-GPU.
- Cabe en consumer GPU: no disponible; 55 GB de pesos excede la VRAM de cualquier GPU de consumo individual (maximo 24 GB en RTX 4090), por lo que no cabe en una sola consumer GPU.
- Opciones de despliegue: vLLM con cuantizacion `glq` (recomendado por el autor), glq >= 0.8.33 y transformers >= 5.18 (5.19.0 probado). No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- Notas de despliegue: usar dtype bfloat16 (no fp16, que rompe el razonamiento en el build Nemotron 3.5 Lightning); no usar `--trust-remote-code`; desactivar entrada multimodal con `limit_mm_per_prompt={"image": 0, "video": 0, "audio": 0}` para servir solo texto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-GLQ-trellis-3inst-3bpw | 120B totales / 12B activos (segun nombre) | 131072 (ejemplo vLLM) | GLQ 3.0 bpw | OpenMDW 1.1 | Hugging Face (xv0y5ncu) |
| NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-BF16 (base) | 120B totales / 12B activos | no disponible | BF16 | no disponible | Hugging Face (nvidia) |
| SmolLM3-3B-trellis-3inst-4bpw-kernel (mismo autor) | 3B | no disponible | GLQ 4 bpw | no disponible | Hugging Face (xv0y5ncu) |

La comparativa con alternativas de la misma categoria (modelos de 120B multimodales cuantizados a 3 bpw) no esta disponible en la informacion proporcionada. El unico punto de comparacion directo es el modelo base BF16 de NVIDIA, del que no se detallan benchmarks ni licencia en esta ficha.

## Limitaciones y advertencias

- Solo se ha validado la generacion de texto de extremo a extremo en el build de 3 bpw; la entrada de imagen y video no ha sido probada, pese a que la pipeline declarada es image-text-to-text.
- La cuantizacion a 3 bpw introduce perdida de precision (SQNR medio de 15.39 dB), con impacto potencial en tareas sensibles a la calidad numerica.
- Requiere versiones especificas de software: glq >= 0.8.33 y transformers >= 5.18 (5.19.0 probado); versiones anteriores fallan al cargar el modelo.
- No usar fp16: en el build Nemotron 3.5 Lightning el razonamiento se rompe en fp16 (cierra el bloque think de inmediato sin error ni NaN); usar bfloat16.
- No usar `--trust-remote-code`: el repositorio no incluye codigo de modelado, por lo que el flag falla.
- El modo think esta activado por defecto en la plantilla de chat, lo que puede aumentar la longitud de las respuestas y el coste de inferencia.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no disponible en la informacion proporcionada; es un riesgo generico de los modelos de lenguaje.
- Restricciones de licencia: OpenMDW 1.1; no se detallan en la informacion disponible las condiciones para uso comercial.
- El contexto de 131072 tokens es el valor usado en el ejemplo de vLLM, no necesariamente el maximo oficial del modelo.
- El checkpoint tiene 186 descargas y 0 likes en el momento de la consulta, lo que indica una adopcion muy limitada y poca validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/xv0y5ncu/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-GLQ-trellis-3inst-3bpw
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-BF16
- Repositorio GLQ en GitHub: https://github.com/cnygaard/glq
- Script de instalacion GLQ: https://raw.githubusercontent.com/cnygaard/glq/main/install.sh
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- Checkpoint relacionado del mismo autor: https://huggingface.co/xv0y5ncu/SmolLM3-3B-trellis-3inst-4bpw-kernel
- Paper referenciado en tags (arxiv:2406.11235): https://arxiv.org/abs/2406.11235
