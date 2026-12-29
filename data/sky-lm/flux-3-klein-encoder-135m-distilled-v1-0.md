# Sky-LM/FLUX-3-Klein-Encoder-135M-Distilled-v1.0

## Resumen

FLUX 3 Klein Encoder 135M Distilled v1.0 es un codificador de texto independiente y destilado para el modelo de generacion de imagenes FLUX.3 Klein, publicado por Sky-LM. No es un producto oficial de Black Forest Labs ni cuenta con su respaldo, y sustituye unicamente la etapa de condicionamiento del prompt, no el transformer de imagenes ni el VAE. La etiqueta de tamano (135M) hace referencia a la clase aproximada de parametros del backbone, excluyendo el adaptador y la proyeccion.

El modelo parte del backbone SmolLM-135M de Hugging Face y se entrena con LoRA de rango 16 y una proyeccion aprendida de 20.480 canales, destilando desde Qwen3-VL-4B-Instruct (GGUF Q2_K de bartowski). Emite una matriz de condicionamiento NumPy en float32 rellenada a multiplos de 80 para encajar con la forma de cross-attention de Klein. Su relevancia radica en reducir drasticamente los requisitos computacionales de la etapa de codificacion de prompts en pipelines de generacion de imagenes, a costa de una caida notable en adherencia al prompt (59,09 % frente al 97,07 % del codificador 4B Q2_K de referencia).

Es una liberacion de investigacion no comercial, distribuida bajo la FLUX Kommunity License, y requiere integracion personalizada: no es un checkpoint de text encoder intercambiable directamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (backbone SmolLM-135M) con LoRA rango 16 y proyeccion aprendida de 20.480 canales |
| Parametros totales | No disponible (el autor indica clase aproximada de backbone de 135M, excluyendo adaptador y proyeccion) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (la salida se emite en float32 NumPy) |
| Idiomas soportados | No disponible |
| Licencia | FLUX Kommunity License (other, no comercial para la derivada) |
| Formato de pesos | safetensors (tensores LoRA, proyeccion y estadisticas de normalizacion; el backbone y el tokenizer se descargan por separado) |

## Arquitectura y entrenamiento

El modelo se construye sobre el backbone HuggingFaceTB/SmolLM-135M (Apache-2.0), al que se le aplica un LoRA de rango 16 junto con una proyeccion aprendida hacia una matriz de condicionamiento de 20.480 canales, alineada con la forma de cross-attention probada de Klein. La salida se rellena a multiplos de 80 y se emite como matriz NumPy float32. El objetivo de entrenamiento incluye la perdida a traves de la proyeccion de entrada original de Klein, de modo que el codificador aprende a producir condicionamientos compatibles con el transformer de imagenes.

La destilacion se realiza desde el profesor Qwen/Qwen3-VL-4B-Instruct en su version GGUF Q2_K distribuida por bartowski. La etapa final de entrenamiento empleo 7.200 prompts de entrenamiento y 800 de validacion. El repositorio solo contiene los tensores aprendidos y el loader (`encode.py`); no incluye pesos del transformer de FLUX original. Las dependencias declaradas son Python 3.10+, PyTorch (CUDA recomendado), transformers 5.5.3, safetensors, tokenizers, numpy, accelerate y huggingface_hub.

## Capacidades

- Codificacion de prompts de texto a matrices de condicionamiento cross-attention para FLUX.3 Klein.
- Generacion de embeddings NumPy en float32 con relleno a multiplos de 80.
- Integracion con pipelines personalizados de condicionamiento (por ejemplo, `{crossattn=tensor::load("embedding.npy")}` en stable-diffusion.cpp).
- Familia escalable con variantes de 135M, 360M y 800M parametros aproximados de backbone.
- No se documentan capacidades de generacion de texto libre, tool calling, agentes, vision ni audio: es exclusivamente un componente de condicionamiento.

## Casos de uso

- Generacion de imagenes en entornos con VRAM limitada: el codificador de 135M permite sustituir el encoder 4B de referencia en el pipeline de FLUX.3 Klein, reduciendo el coste de la etapa de condicionamiento a cambio de menor adherencia al prompt (59,09 % frente a 97,07 %).
- Iteracion masiva de prompts en investigacion: al ser ligero, facilita pruebas de cientos de prompts en GPU de gama media para estudiar sensibilidad al texto.
- Prototipado de pipelines de difusion personalizados: el loader y la salida NumPy documentada simplifican la integracion en scripts de experimentacion con stable-diffusion.cpp.
- Evaluacion comparativa de encoders destilados: junto con las variantes 360M y 800M permite trazar la curva de compromiso entre tamano y adherencia.
- Despliegue en entornos aislados sin acceso a API: el repositorio declara no incluir claves API ni datos de usuario, lo que simplifica su uso en entornos controlados.
- Educacion y analisis de tecnicas de destilacion: el modelo sirve como caso de estudio de destilacion de un encoder multimodal grande a un backbone compacto con LoRA.

## Benchmarks y rendimiento

Datos de adherencia al prompt de la evaluacion interna del autor (30 prompts retenidos, 120 imagenes, 732 juicios de criterio, 183 por brazo; comparacion ciega para estudiantes, no ciega para la referencia):

| Modelo | Adherencia global al prompt |
|---|---:|
| Codificador 4B Q2_K original (referencia) | 97,07 % |
| 800M Distilled | 88,61 % |
| 360M Distilled | 76,00 % |
| 135M Distilled (este modelo) | 59,09 % |

No se trata de un benchmark externo estandarizado, sino de adherencia media por criterio y prompt en la evaluacion interna. No se han publicado resultados de benchmarks como MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja, coherente con un backbone de 135M y salida float32 de 20.480 canales; no se proporciona cifra concreta.
- GPU recomendadas: no se detallan modelos especificos; el autor recomienda PyTorch con CUDA.
- Cabida en GPU de consumo: previsiblemente si en GPU de consumo actuales, aunque no se aportan medidas.
- Opciones de despliegue: loader propio (`encode.py`) con transformers 5.5.3 y safetensors; integracion con stable-diffusion.cpp mediante condicionamiento personalizado. No se documenta soporte directo en vLLM, llama.cpp u Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Backbone aprox. | Adherencia | Licencia | Disponibilidad |
|---|---:|---:|---|---|
| FLUX-3-Klein-Encoder-135M-Distilled-v1.0 | 135M | 59,09 % | FLUX Kommunity License | Hugging Face (Sky-LM) |
| FLUX-3-Klein-Encoder-360M-Distilled-v1.0 | 360M | 76,00 % | FLUX Kommunity License | Hugging Face (Sky-LM) |
| FLUX-3-Klein-Encoder-800M-Distilled-v1.0 | 800M | 88,61 % | FLUX Kommunity License | Hugging Face (Sky-LM) |
| Codificador 4B Q2_K original | 4B | 97,07 % | No disponible en la informacion | Referencia del pipeline FLUX.3 Klein |

## Limitaciones y advertencias

- Caida significativa de adherencia al prompt: 59,09 % frente al 97,07 % del codificador de referencia, la peor de la familia destilada.
- No es un checkpoint estandar de text encoder: requiere un loader de condicionamiento personalizado y no funciona como sustituto directo en runtimes que esperen un text encoder convencional.
- El backbone SmolLM-135M y el tokenizer alineado deben descargarse por separado; no estan incluidos en el repositorio (tamano del repo: 0,1 GB).
- Licencia: derivada no comercial bajo FLUX Kommunity License; los derechos de uso del modelo FLUX y su derivada los concede Black Forest Labs bajo dicha licencia. El uso comercial puede estar restringido.
- No es un producto oficial de Black Forest Labs ni cuenta con su respaldo.
- La evaluacion de adherencia es interna, con 30 prompts y sin cegado para la referencia, por lo que no equivale a una validacion independiente.
- No se documentan sesgos, cobertura de idiomas ni comportamiento ante prompts adversariales; riesgo de alucinacion no evaluado en la informacion disponible.
- El modelo solo condiciona; la calidad final de imagen depende del transformer de FLUX.3 Klein y del VAE, descargados aparte.

## Enlaces

- Hugging Face: https://huggingface.co/Sky-LM/FLUX-3-Klein-Encoder-135M-Distilled-v1.0
- Variante 800M: https://huggingface.co/Sky-LM/FLUX-3-Klein-Encoder-800M-Distilled-v1.0
- Variante 360M: https://huggingface.co/Sky-LM/FLUX-3-Klein-Encoder-360M-Distilled-v1.0
- Backbone: https://huggingface.co/HuggingFaceTB/SmolLM-135M
- Profesor: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
