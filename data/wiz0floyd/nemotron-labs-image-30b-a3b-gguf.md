# wiz0floyd/Nemotron-Labs-Image-30B-A3B-GGUF

## Resumen

Nemotron-Labs-Image-30B-A3B es un modelo generativo de imagen por vía autoregresiva desarrollado por NVIDIA Labs. A diferencia de los modelos de difusión convencionales, este modelo es un LLM de arquitectura MoE (Mixture of Experts) de tipo `nemotron_h` que genera imágenes escribiendo tokens visuales discretos como si fueran tokens de texto. Con 32.634.904.896 parámetros totales (aproximadamente 30B) y unos 3B activos por token, emplea una ventana de contexto amplia que permite secuencias de más de 4.000 tokens para una imagen de 1024×1024.

La ficha que nos ocupa no documenta el modelo original de NVIDIA, sino la conversión no oficial a formato GGUF publicada por el usuario `wiz0floyd`, que permite ejecutar el generador en `llama.cpp` con cualquier backend, incluido Vulkan sobre GPU AMD sin CUDA. Esta conversión es relevante porque democratiza la inferencia de un modelo de generación de imágenes de 30B en hardware de consumo, aunque con la limitación de requerir un decodificador ViT externo (`Nemotron-Labs-Image-Tokenizer`) ejecutado en CPU con PyTorch para convertir los tokens visuales en píxeles.

La licencia es la NVIDIA License, que restringe el uso a fines no comerciales (investigación o evaluación). El repositorio ocupa 195,5 GB e incluye múltiples cuantizaciones GGUF, una importance matrix (imatrix) y un script de generación. La conversión se distribuye como no afiliada ni respaldada por NVIDIA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (`nemotron_h`), generación autoregresiva de imágenes por tokens visuales discretos |
| Parametros totales | 32.634.904.896 (~30B) |
| Parametros activos | ~3B (según model card) |
| Longitud de contexto | Hasta 6.144 tokens configurados en llama-server para generación de imágenes de ~4.176 tokens (1024×1024) |
| Tipos de cuantizacion | Q8_0, Q5_K_M, Q4_K_M, Q4_0, IQ4_NL (no se publica Q2_0 por producir resultados defectuosos; no hay Q6_K porque igualaba el tamaño de Q8_0) |
| Idiomas soportados | No disponible (modelo de generación de imágenes; los prompts se procesan como texto) |
| Licencia | NVIDIA License (nvidia-license), uso no comercial únicamente (investigación o evaluación) |
| Formato de pesos | GGUF (llama.cpp); el modelo original en safetensors no se incluye en este repo |

## Arquitectura y entrenamiento

El modelo subyacente es un LLM MoE de tipo `nemotron_h` con 30B parámetros totales y aproximadamente 3B activos por token. En lugar de generar píxeles directamente, el modelo produce tokens visuales discretos (ids 131075–327634) que posteriormente son decodificados a imagen por un ViT externo (`Nemotron-Labs-Image-Tokenizer`). La generación sigue una receta de muestreo específica: temperatura 0.9, top_p 1, sin top_k, sin CFG, plantilla de chat con modo thinking desactivado y un system prompt propio del modelo original.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en la información proporcionada. La conversión GGUF incluye una importance matrix (imatrix) generada a partir de 32 imágenes de calibración producidas con Q8_0; el autor indica que en una comparación ciega pequeña no observó diferencias significativas entre IQ4_NL con y sin imatrix. Las cuantizaciones K-quant presentan particularidades: muchos tensores tienen anchos de 2688 o 1856, no divisibles por 256, por lo que caen a q5_0/q8_0, lo que explica que Q4_K_M sea notablemente más grande de lo habitual.

## Capacidades

- Generación de imágenes a partir de descripciones textuales en resolución 1024×1024 y otras resoluciones de la clase 1024 (por ejemplo, 1344×768 o 768×1344), con anchos y altos múltiplos de 16.
- Generación autoregresiva de tokens visuales discretos, lo que permite control fino mediante muestreo (temperatura, top_p, semilla).
- Ejecución en `llama.cpp` con backend Vulkan, CPU u otros, sin requerir CUDA.
- Compatible con `llama-server` y endpoints compatibles.
- Soporte de plantilla de chat y system prompt del modelo original.
- No se documentan capacidades de tool calling, function calling, agentes, visión de entrada, audio ni modo thinking activo (de hecho, la receta indica thinking desactivado).
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Investigación en generación de imágenes autoregresiva: el modelo permite estudiar cómo un LLM MoE produce tokens visuales discretos, comparando el paradigma con modelos de difusión en entornos de investigación con licencia no comercial.
- Evaluación de cuantizaciones GGUF en hardware de consumo: útil para medir el impacto de Q8_0, Q5_K_M, Q4_K_M, Q4_0 e IQ4_NL en calidad y velocidad sobre GPU AMD con Vulkan, como hizo el autor con una RX 7800 XT de 16 GB.
- Prototipado de pipelines text-to-image en local: integrable en scripts Python (`tools/generate.py`) que envían prompts a `llama-server`, reciben tokens y decodifican PNG con el ViT en CPU.
- Docencia y formación técnica: permite ilustrar en un aula o laboratorio el funcionamiento interno de un generador de imágenes basado en LLM, incluyendo tokenización visual y decodificación.
- Pruebas de compatibilidad de `llama.cpp`: el repositorio sirve para validar backends (Vulkan, CPU) y parámetros como `-ub 16 -b 16`, `--n-cpu-moe` y offloading de expertos.
- Generación de imágenes de referencia para investigación cualitativa: con prompts de estilo fotográfico, ilustración, pixel art o vectorial, útil para estudios comparativos de calidad entre cuantizaciones.
- Benchmarking de latencia y throughput en hardware modesto: el autor reporta ~19 tok/s en Q8_0 y ~30 tok/s en Q4_0/IQ4_NL con una RX 7800 XT, datos reutilizables para planificar despliegues.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

Los únicos datos de rendimiento aportados son mediciones de velocidad del autor en una AMD RX 7800 XT (16 GB) con Vulkan y expertos offloaded a CPU (`--n-cpu-moe 40`):

| Cuantizacion | Tamano | Velocidad aproximada |
|---|---|---|
| Q8_0 | 34,7 GB | ~19 tok/s |
| Q5_K_M | 27,0 GB | ~21 tok/s |
| Q4_K_M | 25,4 GB | ~21 tok/s |
| Q4_0 | 18,9 GB | ~30 tok/s |
| IQ4_NL | 18,8 GB | ~30 tok/s |

Una imagen de 1024×1024 equivale a unos 4.176 tokens, lo que supone aproximadamente 2,5 minutos a 30 tok/s. En el ejemplo del zorro con Q8_0 se generaron 4.176 tokens en 227 s (19 tok/s) y la decodificación en CPU tardó 12 s.

## Requisitos de hardware

- VRAM estimada para inferencia: depende de la cuantización y del offloading. Q8_0 (34,7 GB) no cabe en 16 GB y requiere offload de expertos a CPU; Q4_0 e IQ4_NL (18,8–18,9 GB) también superan 16 GB en su totalidad, por lo que el autor usa `--n-cpu-moe 40` para descargar expertos a CPU.
- GPU recomendadas: el autor valida AMD RX 7800 XT (16 GB) con Vulkan. No se documentan pruebas con A100, H100 ni RTX 4090 en la información disponible.
- ¿Cabe en GPU de consumo? Parcialmente: con 16 GB es necesario offloading de expertos a CPU; no se confirma que quepa íntegramente en ninguna GPU de consumo.
- Opciones de despliegue: `llama.cpp` (`llama-server`, probado con build b12424), backend Vulkan y CPU. No se documentan vLLM, TGI, Ollama ni otras opciones.
- Parámetros obligatorios: `-ub 16 -b 16` (con lotes mayores el servidor se caía silenciosamente con prompts largos en Vulkan y CPU); `-c 6144`, `-np 1`, `-ngl 99`, `--n-cpu-moe 40`.
- Latencia y throughput: ~19–30 tok/s según cuantización en RX 7800 XT; ~2,5 min por imagen de 1024×1024 a 30 tok/s; decodificación ViT en CPU de ~12 s.
- Requiere además el tokenizer y decodificador ViT del modelo original (`nvidia/Nemotron-Labs-Image-30B-A3B`, excluyendo los safetensors de 130 GB) y dependencias `torch`, `transformers>=5`, `einops`, `pillow`.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de benchmarks ni especificaciones de modelos alternativos de generación autoregresiva de imágenes con los que comparar de forma rigurosa.

## Limitaciones y advertencias

- Licencia NVIDIA License: uso exclusivamente no comercial (investigación o evaluación). No apta para producción comercial sin licencia adicional de NVIDIA.
- Conversión no oficial: no está afiliada ni respaldada por NVIDIA; el autor la describe como educativa y realizada por alguien nuevo en cuantización.
- El modelo original no se incluye: este repo solo contiene los GGUF del generador; es necesario descargar el tokenizer y decodificador ViT por separado.
- Resolución: las peticiones de 512×512 a menudo se ignoran incluso en Q8_0; el modelo puede escribir su propio tamaño y dibujar un número de filas distinto al anunciado. Se recomienda ceñirse a tamaños de la clase 1024.
- Calidad a 4 bits: el autor advierte de "encanto de DALL·E temprano": textos inventados en carteles y caras distorsionadas en escenas concurridas.
- Q2_0 no se publica porque producía resultados defectuosos.
- No hay Q6_K porque su tamaño coincidía con Q8_0.
- Inestabilidad con lotes grandes: `-ub 16 -b 16` es obligatorio; con lotes mayores el servidor se cae silenciosamente con prompts largos.
- Riesgo de alucinación visual: el modelo puede generar contenido no solicitado o incoherente, especialmente en cuantizaciones bajas.
- Sesgos: no documentados en la información disponible, pero heredables del dataset de entrenamiento original de NVIDIA.
- Idiomas soportados: no disponibles; el comportamiento multilingüe de los prompts no está verificado.
- La imatrix no mostró diferencias significativas en una comparación ciega pequeña, según el propio autor.

## Enlaces

- Repositorio GGUF: https://huggingface.co/wiz0floyd/Nemotron-Labs-Image-30B-A3B-GGUF
- Modelo base original: https://huggingface.co/nvidia/Nemotron-Labs-Image-30B-A3B
- Tokenizer/decodificador ViT: `nvidia/Nemotron-Labs-Image-Tokenizer` (referenciado en la model card)
- Licencia: archivo `LICENSE` y `NOTICE` en el repositorio
- Script de generación: `tools/generate.py` en el repositorio
- `llama.cpp`: https://github.com/ggml-org/llama.cpp (proyecto de inferencia, no enlazado explícitamente en la información pero referenciado como dependencia)
