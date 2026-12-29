# Sky-LM/FLUX-3-Klein-Encoder-360M-Distilled-v1.0

## Resumen
FLUX-3-Klein-Encoder-360M-Distilled-v1.0 es un codificador de texto (text encoder) compacto destilado de forma independiente por Sky-LM para la etapa de condicionamiento de prompts de FLUX.3 Klein. No es un producto oficial de Black Forest Labs ni está respaldado por ellos, y sustituye únicamente la parte de condicionamiento por prompt, no el transformer de imágenes ni el VAE.

El modelo se construye sobre el backbone SmolLM-360M (Apache-2.0) de Hugging Face TB, con un LoRA de rango 16 y una proyección aprendida que emite una matriz de condicionamiento en float32 con 20.480 canales, compatible con la forma de cross-attention de Klein. Su propósito es reducir drásticamente el coste de la etapa de texto (frente al encoder original de 4B en Q2_K) a cambio de una menor adherencia al prompt.

Es relevante ahora porque el repo ocupa solo 0,1 GB y permite ejecutar la generación de imágenes de FLUX.3 Klein con un encoder de clase 360M en hardware modesto, aunque requiere integración personalizada: no es un checkpoint drop-in de text encoder estándar, sino tensores LoRA, proyección y estadísticas de normalización con un cargador propio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (backbone SmolLM-360M) con LoRA rango 16 y proyección aprendida a 20.480 canales |
| Parametros totales | ~360M clase de backbone (excluyendo adaptador y proyección) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los pesos se distribuyen en safetensors; el backbone descargado se usa con el release Q2_K del profesor solo en entrenamiento) |
| Idiomas soportados | No disponibles |
| Licencia | FLUX Kommunity License (no comercial, derivado de investigación) |
| Formato de pesos | Safetensors (tensores LoRA, proyección y estadísticas de normalización) |
| Salida | Matriz NumPy float32 con padding a múltiplos de 80 |
| Dependencias | Python 3.10+, PyTorch, transformers 5.5.3, safetensors, tokenizers, numpy, accelerate, huggingface_hub |

## Arquitectura y entrenamiento
El backbone es SmolLM-360M (Hugging Face TB, Apache-2.0), un transformer decoder compacto. Sobre él se aplica un LoRA de rango 16 y una proyección aprendida que transforma las representaciones del encoder en una matriz de condicionamiento de 20.480 canales, con normalización propia. El cargador descarga el backbone preentrenado y el tokenizador de alineación desde sus repositorios públicos; esos activos no se incluyen en el repo.

El entrenamiento es de destilación: el profesor es Qwen3-VL-4B-Instruct (en su release Q2_K GGUF de bartowski) y el objetivo incluye la pérdida a través de la proyección de entrada original de Klein. La etapa final usó 7.200 prompts de entrenamiento y 800 de validación. El repo no contiene pesos originales del transformer de FLUX. Créditos: Qwen team, Hugging Face TB, Black Forest Labs, bartowski y Sky-LM.

## Capacidades
- Codificación de prompts de texto para la etapa de cross-attention de FLUX.3 Klein.
- Emisión de una matriz de condicionamiento float32 con padding a múltiplos de 80, alineada con la forma de cross-attention de Klein.
- Integración con el pipeline FLUX.3 Klein DGL de stable-diffusion.cpp mediante un cargador de condicionamiento personalizado (`crossattn=tensor::load("embedding.npy")`).
- Cargador independiente (`encode.py`) con descarga automática del backbone y tokenizador desde Hugging Face.
- Adherencia al prompt medida internamente: 76,00% en la evaluación del autor.
- No dispone de tool calling, agentes, visión ni modo de razonamiento propios: es exclusivamente un codificador de texto.
- Capacidades multilingües: no disponibles (no documentadas).

## Casos de uso
- Generación de imágenes en hardware limitado: usar el encoder de 360M en lugar del original de 4B reduce consumo de VRAM y tiempo de carga de la etapa de texto en una RTX 3060 o superior, aceptando una adherencia del 76% frente al 97,07% del original.
- Prototipado de pipelines FLUX.3 Klein en soluciones personalizadas: en stable-diffusion.cpp, cargar `embedding.npy` como condición de cross-attention con `{crossattn=tensor::load("embedding.npy")}` y conectar con el transformer predictor original.
- Evaluación comparativa de encoders destilados: la familia v1.0 (135M, 360M y 800M) permite medir el compromiso entre tamaño del backbone y adherencia con idéntico prompt, seed y ajustes de renderizado.
- Investigación sobre destilación de encoders multimodales: el montaje (backbone SmolLM-360M, LoRA rango 16, proyección a 20.480 canales, profesor Qwen3-VL-4B-Instruct) es reproducible y documentado en la model card.
- Integración en servidores de inferencia personalizada: precomputar los embeddings de prompts frecuentes a `embedding.npy` y servirlos sin ejecutar el encoder en cada petición.
- Docencia y experimentación con FLUX: permite estudiar la etapa de condicionamiento por prompt de Klein con un modelo de 0,1 GB y código legible en memoria.

## Benchmarks y rendimiento
Evaluación interna del autor: 30 prompts reservados, 120 imágenes, 732 juicios de criterio individuales entre las cuatro variantes (183 por variante), con prompt, seed y ajustes de renderizado idénticos. Las comparaciones entre estudiantes fueron a ciegas; la referencia no. La métrica es adherencia media por prompt, no un benchmark externo estandarizado.

| Encoder | Adherencia al prompt (media por prompt) |
|---|---:|
| Original 4B Q2_K | 97,07% |
| FLUX 3 Klein Encoder 800M Distilled | 88,61% |
| FLUX 3 Klein Encoder 360M Distilled | 76,00% |
| FLUX 3 Klein Encoder 135M Distilled | 59,09% |

No se han publicado resultados de benchmarks en la informacion disponible (MMLU, HumanEval, GSM8K u otros estándar).

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explícita; el repo ocupa 0,1 GB en disco, y el backbone SmolLM-360M descargado aparte es de clase 360M, lo que sitúa el encoder en el rango de pocos GB de VRAM en inferencia.
- GPU recomendadas: no disponibles (el autor recomienda PyTorch con CUDA).
- Cabe en GPU de consumo: sí, con probabilidad, dado el tamaño del encoder; los modelos concretos no están documentados.
- Opciones de despliegue: pipeline FLUX.3 Klein DGL en stable-diffusion.cpp con cargador de condicionamiento personalizado; otros runtimes requieren integración equivalente, no admiten un checkpoint estándar de text encoder.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Adherencia al prompt | Licencia | Integración |
|---|---|---|---|---|---|
| FLUX-3-Klein-Encoder-800M-Distilled | ~800M | No disponible | 88,61% | FLUX Kommunity License | Cargador personalizado |
| FLUX-3-Klein-Encoder-360M-Distilled | ~360M | No disponible | 76,00% | FLUX Kommunity License | Cargador personalizado |
| FLUX-3-Klein-Encoder-135M-Distilled | ~135M | No disponible | 59,09% | FLUX Kommunity License | Cargador personalizado |
| Encoder original FLUX.3 Klein 4B (Q2_K) | 4B | No disponible | 97,07% | FLUX Kommunity License | Oficial |

## Limitaciones y advertencias
- No es un producto oficial de Black Forest Labs y no está respaldado por ellos.
- No es un checkpoint drop-in de text encoder: solo incluye tensores LoRA, proyección y estadísticas de normalización; requiere el backbone SmolLM-360M y el tokenizador de alineación (descargados aparte) y un cargador de condicionamiento personalizado.
- No sustituye al transformer de imágenes ni al VAE, que se descargan por separado.
- Pérdida de adherencia al prompt: 76,00% frente a 97,07% del encoder original 4B Q2_K (evaluación interna del autor, no externa).
- Licencia FLUX Kommunity License: distribución como derivado de investigación no comercial; los backbones descargados conservan sus licencias originales (SmolLM-360M Apache-2.0). Ver LICENSE.md y NOTICE para el uso comercial del derivado y del modelo FLUX.
- Evaluación con 30 prompts y comparación de referencia no ciega; generalización a otros dominios no verificada.
- Idiomas soportados y comportamiento multilingüe no documentados.
- Repositorio sin descargas ni likes (0), creado y actualizado el mismo día; madurez y soporte comunitario no verificables.
- Riesgo de alucinación o de condicionamiento erróneo: no disponible (no se documenta evaluación de sesgo alucinatorio).

## Enlaces
- [Hugging Face: Sky-LM/FLUX-3-Klein-Encoder-360M-Distilled-v1.0](https://huggingface.co/Sky-LM/FLUX-3-Klein-Encoder-360M-Distilled-v1.0)
- [FLUX-3-Klein-Encoder-800M-Distilled-v1.0](https://huggingface.co/Sky-LM/FLUX-3-Klein-Encoder-800M-Distilled-v1.0)
- [FLUX-3-Klein-Encoder-135M-Distilled-v1.0](https://huggingface.co/Sky-LM/FLUX-3-Klein-Encoder-135M-Distilled-v1.0)
- [SmolLM-360M (backbone base)](https://huggingface.co/HuggingFaceTB/SmolLM-360M)
- [Qwen3-VL-4B-Instruct (profesor)](https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct)
- [Pesos GGUF Q2_K en bartowski](https://huggingface.co/bartowski)
- [Black Forest Labs (licencia FLUX)](https://huggingface.co/black-forest-labs)
