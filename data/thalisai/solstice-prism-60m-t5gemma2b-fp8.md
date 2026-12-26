# ThalisAI/solstice-prism-60m-t5gemma2b-fp8

## Resumen

Solstice Prism 60M fp8 es la version cuantizada a 8 bits (weight-only, formato float8_e4m3fn) del codificador de texto Solstice Prism 60M, un modelo de 60 millones de parametros desarrollado por ThalisAI como sustituto destilado del codificador T5Gemma-2b. Su funcion es convertir prompts textuales en embeddings que alimentan al generador de pixel art Solstice 62M, un modelo de difusion de imagenes. No es un modelo generativo de texto: su pipeline en Hugging Face es `feature-extraction`.

La relevancia de esta version radica en el ahorro de recursos: el archivo `model_fp8.safetensors` ocupa 74 MB frente a los 290 MB del modelo en fp32, y el codificador consume 0,07 GB de VRAM frente a 0,27 GB, manteniendo un 96,8 % de solapamiento de silueta en las imagenes generadas respecto al codificador de referencia en fp32. La cuantizacion es solo de pesos: las activaciones se calculan en bf16 (GPU) o fp32 (CPU), por lo que no hay ganancia de velocidad, solo menor huella de memoria y descarga mas ligera.

La version actual (revision de diciembre de 2026) se cuantiza a partir de la version 3 del modelo base, que amplia el vocabulario a 85.895 filas (antes 57.785), mejora el manejo de mayusculas y erratas e incorpora 32 tokens de activacion reservados `<unusedN>`. El modelo se distribuye bajo los terminos de uso de Gemma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer codificador (derivado destilado de T5Gemma-2b), codigo propio `solstice_prism` con `custom_code` |
| Parametros totales | 60 millones (aproximado, segun nomenclatura del modelo) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp8 weight-only: capas lineales y de embedding en `float8_e4m3fn` con una escala bf16 por fila de salida (`weight x weight_scale`); resto de tensores en su dtype original |
| Idiomas soportados | no disponible (el tokenizador es el de Gemma, sin modificar) |
| Licencia | Gemma Terms of Use (derivado de modelo Gemma), con Gemma Prohibited Use Policy |
| Formato de pesos | safetensors (`model_fp8.safetensors`, 74 MB); metadatos de formato `solstice-fp8-rows`; requiere PyTorch 2.1 o superior y una version de safetensors con soporte de `F8_E4M3` |

## Arquitectura y entrenamiento

El modelo es un codificador de texto de 60 millones de parametros obtenido por destilacion a partir del codificador T5Gemma-2b, con arquitectura de transformer tipo encoder y pipeline de extraccion de caracteristicas. El repositorio incluye codigo de modelo propio (`configuration_solstice_prism.py`, `modeling_solstice_prism.py`) junto con el tokenizador de Gemma sin modificar. La cuantizacion fp8 almacena cada peso lineal y de embedding como `float8_e4m3fn` acompanado de una escala bf16 por fila de salida, de modo que el peso efectivo es la multiplicacion de ambos; las normas, sesgos y la tabla de remapeo de tokens conservan su precision original.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el proceso de destilacion ni el uso de tecnicas como RLHF o DPO. En cuanto a la version 3 del modelo base, la model card indica un vocabulario ampliado a 85.895 filas, mejor tratamiento de mayusculas y erratas, y 32 tokens de activacion reservados `<unusedN>`. Las activaciones se calculan en bf16 o fp32 segun el dispositivo, sin decodificacion especulativa ni atencion lineal documentadas.

## Capacidades

- Extraccion de caracteristicas y embeddings de texto para condicionar modelos generativos de imagen (en concreto, el generador de pixel art Solstice 62M).
- Codificacion de prompts en lenguaje natural para generacion de sprites de pixel art: la model card muestra 16 leyendas de ejemplo evaluadas con el modelo Regular.
- Manejo mejorado de mayusculas y erratas en la version 3 del modelo base.
- Vocabulario de 85.895 entradas basado en el tokenizador de Gemma, con 32 tokens de activacion reservados `<unusedN>`.
- Ejecucion en CUDA (computo en bf16) y en CPU (computo en fp32).
- Integracion directa en el script `generate.py` de Solstice 62M mediante el alias `prism-60m-fp8`, sin paso de conversion.
- Integracion en ComfyUI mediante el nodo Pixel Art Nodes (`Solstice Prism 60M fp8` en el Pixel Art Text Encoder Loader, con opcion `allow_download`).
- Soporte de tool calling, agentes, razonamiento multi-paso, vision, audio y modo thinking: no disponible (el modelo es exclusivamente un codificador de texto).

## Casos de uso

- Generacion de sprites de pixel art desde prompts: usar el codificador como entrada textual de Solstice 62M para producir sprites consistentes con la descripcion; el ahorro de 0,20 GB de VRAM frente a la version fp32 facilita ejecutar ambos modelos en la misma GPU.
- Despliegue en GPU de gama consumer con VRAM limitada: al consumir solo 0,07 GB de memoria para el codificador, queda mas margen para el modelo de difusion y para el codificador de imagen en tarjetas de 8-12 GB.
- Integracion en ComfyUI: el nodo Pixel Art Text Encoder Loader expone el modelo como `Solstice Prism 60M fp8` y permite descarga automatica en el primer uso, lo que simplifica flujos de trabajo de artistas y disenadores.
- Distribucion de packs de modelos: el archivo de 74 MB frente a 290 MB reduce el peso de descarga de un pack completo de Solstice 62M, relevante en entornos con ancho de banda limitado.
- Prototipado rapido en CPU: el modelo puede cargarse y ejecutarse en CPU en fp32 para pruebas de codificacion de prompts sin requerir GPU.
- Evaluacion comparativa de cuantizaciones: util como referencia para medir el impacto de fp8 en pipelines de difusion condicionada por texto (96,8 % de solapamiento de silueta y diferencia de color de 8,4 sobre 255 respecto a fp32).
- Produccion con requisitos de fidelidad maxima: no es el caso de uso recomendado para este archivo; la model card indica usar el codificador fp32 o bf16 cuando se necesite maxima proximidad a las condiciones de entrenamiento.

## Benchmarks y rendimiento

La model card incluye una medicion de fidelidad del codificador en un RTX A6000 con el modelo Regular (30 pasos Heun, guidance 4), comparando 16 leyendas en dos bloques de semillas frente al codificador fp32:

| Codificador | Memoria GPU | Tiempo de carga | Solapamiento de silueta | Diferencia de color (sobre 255) |
|---|---|---|---|---|
| Solstice Prism 60M fp32 | 0,27 GB | 2,1 s | referencia | referencia |
| Solstice Prism 60M fp8 (este archivo) | 0,07 GB | 2,0 s | 96,8 % | 8,4 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible; el modelo es un codificador de texto y no un modelo de generacion.

## Requisitos de hardware

- VRAM para el codificador: 0,07 GB en fp8 frente a 0,27 GB en fp32 (datos del autor en RTX A6000).
- GPU recomendadas: RTX A6000 (medicion oficial); cualquier GPU con soporte CUDA y PyTorch 2.1 o superior puede ejecutarlo con computo en bf16.
- GPU consumer: cabe en cualquier GPU consumer con soporte bf16; el coste de memoria del codificador es negligible comparado con el generador de imagen Solstice 62M.
- CPU: soportado, con computo en fp32.
- Opciones de despliegue: libreria `transformers` con `custom_code`; script `generate.py` de Solstice 62M (alias `prism-60m-fp8` o ruta local con `--text-encoder-dtype fp8`); ComfyUI mediante Pixel Art Nodes. No se documentan opciones para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la cuantizacion no reduce el tiempo de computo segun la model card (solo memoria y tamano de descarga).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Memoria GPU (codificador) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Solstice Prism 60M fp8 (este) | 60 M | no disponible | 0,07 GB | Gemma Terms of Use | Hugging Face, 131 descargas |
| Solstice Prism 60M fp32 | 60 M | no disponible | 0,27 GB | Gemma Terms of Use | Hugging Face |
| T5Gemma-2b (referencia upstream) | 2.000 M | no disponible | no disponible | Gemma Terms of Use | Hugging Face / Google |
| Otros codificadores de texto pequenos | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa con modelos externos de la misma categoria no esta documentada en la informacion disponible. Frente a su referencia upstream T5Gemma-2b, el modelo es aproximadamente 33 veces menor en parametros y esta destilado para la tarea especifica de condicionar el generador de pixel art.

## Limitaciones y advertencias

- La cuantizacion fp8 modifica algunos pixeles: se conservan el sujeto y la composicion de los sprites, pero difieren un pequeno porcentaje de pixeles de silueta y algunos tonos (solapamiento de 96,8 %, diferencia de color de 8,4 sobre 255).
- Sin ganancia de velocidad: solo los pesos estan en fp8; las activaciones se computan en bf16 o fp32, asi que el ahorro es exclusivamente de memoria y de tamano de descarga.
- Para maxima fidelidad a las condiciones de entrenamiento se recomienda el codificador fp32 o bf16.
- El modelo no es un generador de texto: solo produce embeddings, por lo que no sirve para tareas de chat, razonamiento o codigo.
- Requiere PyTorch 2.1 o superior y una version de safetensors con soporte de `F8_E4M3`; versiones anteriores no cargaran el archivo.
- Uso sujeto a los Gemma Terms of Use y a la Gemma Prohibited Use Policy; es un derivado de modelo Gemma y las restricciones de uso comercial de esos terminos aplican.
- Cambios de revision: la version actual corresponde a la version 3 del modelo base (vocabulario de 85.895 filas); para fijar la version 2 hay que anclar la revision `4fc3b148ac87de76a8ff31fbcd26ca1b25cf7dfd`.
- Idiomas soportados y sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no aplica directamente al ser un codificador, pero prompts ambiguos o fuera de distribucion pueden degradar la fidelidad de los sprites generados.

## Enlaces

- [Hugging Face: ThalisAI/solstice-prism-60m-t5gemma2b-fp8](https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b-fp8)
- [Modelo base: ThalisAI/solstice-prism-60m-t5gemma2b](https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b)
- [Modelo de imagen: ThalisAI/solstice-62m-pixel-art](https://huggingface.co/ThalisAI/solstice-62m-pixel-art)
- [Solstice LoRA Atlas](https://thalismind.github.io/solstice-lora-atlas/)
- [Solstice Embedding Atlas](https://thalismind.github.io/solstice-embedding-atlas/)
- [Solstice Prompt Library](https://thalismind.github.io/solstice-prompt-library/)
- [ComfyUI Pixel Art Nodes](https://github.com/thalismind/comfyui-pixel-art-nodes)
- [Gemma Terms of Use](https://ai.google.dev/gemma/terms)
- [Gemma Prohibited Use Policy](https://ai.google.dev/gemma/prohibited_use_policy)
