# Sky-LM/FLUX-3-Klein-Encoder-800M-Distilled-v1.0

## Resumen

FLUX 3 Klein Encoder 800M Distilled v1.0 es un text encoder destilado de forma independiente por Sky-LM para la familia FLUX 3 Klein de Black Forest Labs. No es un producto oficial de BFL ni cuenta con su aval, y sustituye únicamente la etapa de condicionamiento de prompt, no el transformer de imagen ni el VAE. El backbone parte de Qwen/Qwen3.5-0.8B-Base (Apache-2.0) y se entrena con una LoRA de rango 16 más una proyección aprendida de 20.480 canales, usando como profesor Qwen/Qwen3-VL-4B-Instruct en su versión Q2_K GGUF publicada por bartowski.

La propuesta es reducir el coste de la etapa de text encoding en pipelines de generación de imágenes: aproximadamente 800 millones de parámetros de backbone frente a los 4.000 millones del encoder Q2_K de referencia, con una adherencia al prompt del 88,61 % frente al 97,07 % del original. El release contiene solo los tensores LoRA aprendidos, la proyección, estadísticas de normalización y un loader autónomo: los backbones y el tokenizador se descargan por separado al ejecutar el loader.

Su relevancia actual es acotada pero clara: es una alternativa ligera para entornos donde el text encoder original penaliza memoria o latencia, integrable solo mediante un cargador de condicionamiento personalizado, no como un checkpoint de text encoder estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone transformer Qwen/Qwen3.5-0.8B-Base con LoRA de rango 16 y proyeccion aprendida de 20.480 canales |
| Parametros totales | Clase de backbone de 800M, excluyendo adaptador y proyeccion (tamano exacto no disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el artefacto publica tensores en safetensors; el teacher usado para la destilacion fue Q2_K GGUF) |
| Idiomas soportados | No disponibles |
| Licencia | flux-kommunity-license (uso no comercial como derivado de investigacion; los backbones descargados por separado conservan sus licencias originales) |
| Formato de pesos | safetensors (tensores LoRA y proyeccion; salida en NumPy float32, matriz de condicionamiento con padding a multiplos de 80) |

## Arquitectura y entrenamiento

El modelo es un encoder de condicionamiento: emite una matriz float32 de NumPy, con padding a multiplos de 80, que encaja con la forma de cross-attention de FLUX.3 Klein. El backbone es Qwen3.5-0.8B-Base, sobre el que se aplica una LoRA de rango 16 y una proyeccion aprendida de 20.480 canales, junto con estadisticas de normalizacion. No incorpora pesos del transformer FLUX original ni el VAE: ambos son descargas separadas.

La destilacion usa como profesor Qwen3-VL-4B-Instruct (release Q2_K GGUF de bartowski) y una funcion de perdida que atraviesa la proyeccion de entrada original de Klein. La ultima etapa de entrenamiento emplea 7.200 prompts de entrenamiento y 800 de validacion. El repo ocupa 0,1 GB, coherente con que solo se distribuyen los tensores aprendidos y el loader.

## Capacidades

- Generacion de matrices de condicionamiento de prompt para FLUX.3 Klein a partir de texto.
- Emision de salida float32 en NumPy con padding a multiplos de 80, compatible con la forma de cross-attention de Klein.
- Integracion mediante un cargador de condicionamiento personalizado; no es un checkpoint de text encoder valido como drop-in.
- Carga del backbone preentrenado y del tokenizador de alineacion desde sus repositorios publicos mediante el loader incluido (no se empaquetan).
- Compatibilidad con el pipeline FLUX.3 Klein DGL de stable-diffusion.cpp mediante la construccion de una condicion tipo crossattn a partir del archivo .npy.
- Tool calling, soporte de agentes, capacidades multilingues y razonamiento multi-paso: no disponible / no documentadas para este artefacto.

## Casos de uso

- Reduccion de coste en generacion de imagenes con FLUX.3 Klein: sustituir el encoder de 4B Q2_K por esta version de 800M para ahorrar memoria y tiempo de condicionamiento, aceptando una caida de adherencia de 97,07 % a 88,61 % en la evaluacion interna del autor.
- Despliegue en entornos con VRAM limitada: al condicionar el pipeline con una matriz NumPy de 0,1 GB de repo, se libera espacio para el transformer de imagen y el VAE en configuraciones de GPU de gama media.
- Pipelines de generacion por lotes en stable-diffusion.cpp: cargar la condicion con crossattn=tensor::load("embedding.npy") y reutilizarla con el predictor de transformer original, manteniendo el mismo seed y ajustes de renderizado.
- Experimentacion en investigacion sobre destilacion de encoders de condicionamiento: el repo expone los tensores LoRA, la proyeccion y las estadisticas de normalizacion, lo que permite reproducir la comparativa frente a las variantes de 360M y 135M.
- Evaluacion comparativa de adherencia al prompt: usar los ejemplos visuales incluidos (comparison-01.jpg, comparison-14.jpg, comparison-23.jpg) como referencia de quejas de complejidad simple, media y compleja.
- Preprocesado de prompts en notebooks y entornos de prototipado: el script encode.py permite generar embedding.npy desde Python 3.10+ con PyTorch, transformers 5.5.3, safetensors, tokenizers, numpy, accelerate y huggingface_hub.

## Benchmarks y rendimiento

Datos de adherencia al prompt de la familia v1.0, evaluacion interna del autor: 30 prompts retenidos, 120 imagenes, 732 juicios de criterio individuales en cuatro brazos (183 por brazo), mismo prompt, seed y ajustes de renderizado. Las comparaciones entre estudiantes fueron ciegas a la identidad del modelo; la referencia no fue ciega. La metrica es adherencia media por prompt a los criterios, no un benchmark externo estandarizado.

| Modelo | Adherencia al prompt (overall) | Notas |
|---|---:|---|
| FLUX 3 Klein Encoder 800M Distilled | 88,61 % | Este modelo |
| FLUX 3 Klein Encoder 360M Distilled | 76,00 % | Variante menor de la misma familia |
| FLUX 3 Klein Encoder 135M Distilled | 59,09 % | Variante menor de la misma familia |
| Encoder original 4B Q2_K | 97,07 % | Referencia, sin cegamiento |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada. Como referencia de orden de magnitud, un backbone de 800M en precision de entrenamiento ocupa del orden de 1,6 GB en fp16, mas la proyeccion y estadisticas; el loader descarga el backbone Qwen3.5-0.8B-Base aparte, por lo que el consumo real depende de la precision elegida.
- GPU recomendadas: no disponibles. El material indica PyTorch con CUDA recomendado; no especifica modelos de GPU.
- Cabe en GPU de consumo: no disponible de forma explicita, pero el tamano del backbone (clase 800M) y el repo de 0,1 GB son compatibles con GPU de consumo si se dispone de VRAM suficiente para backbone, transformer de imagen y VAE en conjunto.
- Opciones de despliegue: script encode.py (Python 3.10+, PyTorch, transformers 5.5.3, safetensors, tokenizers, numpy, accelerate, huggingface_hub); integracion con el pipeline FLUX.3 Klein DGL de stable-diffusion.cpp mediante crossattn=tensor::load("embedding.npy"). Otros runtimes requieren integracion personalizada equivalente. Compatibilidad con vLLM, llama.cpp, Ollama o TGI: no disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros (clase) | Adherencia al prompt | Licencia | Disponibilidad |
|---|---:|---:|---|---|
| FLUX 3 Klein Encoder 800M Distilled (este) | 800M (backbone) | 88,61 % | flux-kommunity-license | Hugging Face, repo de 0,1 GB con LoRA y loader |
| FLUX 3 Klein Encoder 360M Distilled | 360M (backbone) | 76,00 % | flux-kommunity-license | Hugging Face, misma familia |
| FLUX 3 Klein Encoder 135M Distilled | 135M (backbone) | 59,09 % | flux-kommunity-license | Hugging Face, misma familia |
| Encoder original 4B Q2_K | 4B | 97,07 % | no disponible | Referencia del autor en la evaluacion |

Comparativas con encoders de otras familias (T5, CLIP, etc.): no disponibles en la informacion proporcionada. Los parametros indicados son clase aproximada de backbone, excluyendo adaptador y proyeccion.

## Limitaciones y advertencias

- No es un producto oficial de Black Forest Labs ni esta avalado por ellos; el nombre FLUX 3 Klein se usa solo para designar compatibilidad.
- No es un checkpoint drop-in de text encoder estandar: requiere un cargador de condicionamiento personalizado o la integracion especifica con stable-diffusion.cpp.
- El loader descarga el backbone Qwen3.5-0.8B-Base y el tokenizador de alineacion desde repositorios externos; no estan empaquetados, por lo que la reproducibilidad depende de la disponibilidad de esos repositorios.
- La evaluacion de adherencia es interna, con 30 prompts y 120 imagenes, sin cegamiento para la referencia; no es un benchmark externo estandarizado y no permite comparaciones directas con terceros.
- Caida de adherencia del 8,46 % frente al encoder original 4B Q2_K (88,61 % frente a 97,07 %).
- Licencia flux-kommunity-license: derivado no comercial de investigacion; los derechos sobre el modelo FLUX y sus derivados se conceden directamente por Black Forest Labs bajo esa licencia. Los backbones descargados por separado conservan sus licencias originales (Qwen3.5-0.8B-Base es Apache-2.0).
- No se documentan idiomas soportados ni longitudes de contexto, sesgos conocidos, riesgo de alucinacion aplicable al condicionamiento de imagen, ni requisitos de hardware concretos.
- El repo no incluye pesos originales del transformer FLUX; la imagen y el VAE son descargas separadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sky-LM/FLUX-3-Klein-Encoder-800M-Distilled-v1.0
- Variante 360M: https://huggingface.co/Sky-LM/FLUX-3-Klein-Encoder-360M-Distilled-v1.0
- Variante 135M: https://huggingface.co/Sky-LM/FLUX-3-Klein-Encoder-135M-Distilled-v1.0
- Backbone: https://huggingface.co/Qwen/Qwen3.5-0.8B-Base
- Teacher: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- Repositorio de bartowski (Q2_K GGUF del teacher): no disponible
- Licencia: LICENSE.md dentro del repo del modelo
- Ficha de FLUX 3 Klein original: no disponible en la informacion proporcionada
