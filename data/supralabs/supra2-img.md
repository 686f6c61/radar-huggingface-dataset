# SupraLabs/Supra2-IMG

## Resumen

Supra2-IMG es un modelo de generación de imágenes a partir de texto (text-to-image) desarrollado por SupraLabs. Se trata de un diffusion transformer (DiT) de apenas 104,1 millones de parámetros, entrenado desde cero ("from scratch") sobre datos sintéticos de alta calidad. Su propuesta principal es ofrecer una calidad de imagen competitiva con un coste computacional y un tamaño de pesos muy reducidos, lo que lo hace atractivo para entornos con recursos limitados.

El modelo combina un codificador de texto congelado (Flan-T5-Base) con un VAE también congelado (SD-VAE-FT-MSE) y un backbone DiT propio denominado SupraDiT. Genera imágenes a resolución de 256x256 píxeles en un espacio latente de 32x32, con un tamaño de parche de 2. La ventana de contexto del codificador de texto es de 128 tokens, suficiente para prompts descriptivos de longitud corta o media.

La relevancia de este modelo radica en su eficiencia: entrena en una única GPU H100 en aproximadamente 9 horas (incluyendo preparación de datos) y produce pesos de apenas 0,4 GB en el repositorio. Está publicado bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales, y se distribuye con la librería transformers y código personalizado (custom_code).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Diffusion Transformer (DiT), denominada SupraDiT |
| Parámetros totales | 104,1 M |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 128 tokens (codificador Flan-T5-Base) |
| Tipos de cuantización | no disponible (los pesos se distribuyen en formato .pt; no se documentan variantes GGUF, FP8 ni INT8) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (.pt), archivo `model_final_ema.pt` |

Otros datos técnicos relevantes:

| Parámetro | Valor |
|---|---|
| Resolución de imagen | 256x256 |
| Tamaño latente | 32x32 |
| Tamaño de parche | 2 |
| D_MODEL | 576 |
| Profundidad (DEPTH) | 14 |
| Cabezas de atención (N_HEADS) | 9 |
| Dimensión por cabeza (HEAD_DIM) | 64 |
| Ratio MLP (MLP_RATIO) | 4,0 |
| D_CTX | 768 |
| VAE_SCALE | 0,18215 |
| Codificador de texto | Flan-T5-Base congelado |
| VAE | SD-VAE-FT-MSE congelado |
| Tamaño del repositorio | 0,4 GB |
| Descargas | 143 |
| Likes | 191 |

## Arquitectura y entrenamiento

Supra2-IMG es un diffusion transformer (DiT) de aproximadamente 104,1 M de parámetros. La arquitectura sigue el paradigma de difusión en espacio latente: un VAE congelado (SD-VAE-FT-MSE) comprime las imágenes de 256x256 a un latente de 32x32, y el backbone SupraDiT opera sobre parches de tamaño 2 en ese espacio latente. La configuración interna incluye un D_MODEL de 576, 14 bloques de profundidad, 9 cabezas de atención de 64 dimensiones cada una y un ratio MLP de 4,0. La condicionalidad textual se inyecta mediante embeddings de un codificador Flan-T5-Base congelado con una ventana de contexto de 128 tokens y una dimensión de contexto (D_CTX) de 768. El muestreo se realiza con un solver Euler de flujo (Euler flow) y classifier-free guidance (CFG) con embeddings incondicionales almacenados.

El entrenamiento se realizó desde cero sobre el dataset LucasFang/FLUX-Reason-6M, con un total de 5,6 millones de imágenes y 10 épocas. La preparación de datos seleccionó el prompt de cada muestra siguiendo una cadena de prioridad con fallback: `caption_composition` → `caption_entity` → `caption_text` → `caption_style` → `caption_imaginative`, garantizando así el uso de las descripciones de mayor calidad para el preentrenamiento. Todo el proceso, incluyendo la preparación de datos, se ejecutó en una única GPU Nvidia H100 SXM de 80 GB en un pod de Runpod durante 9 horas, con un disco de 2,5 TB. No se documenta el uso de RLHF, DPO ni técnicas de alineación adicionales; el modelo se distribuye con pesos EMA (`model_final_ema.pt`).

## Capacidades

- Generación de imágenes a partir de descripciones textuales en inglés, con resolución fija de 256x256 píxeles.
- Comprensión de prompts descriptivos de hasta 128 tokens, incluyendo composición de escena, entidades, texto, estilo e imaginación creativa (categorías presentes en el dataset de entrenamiento).
- Generación determinista mediante semilla configurable (`--seed`) y control de la fidelidad al prompt mediante classifier-free guidance (`--cfg`, valor recomendado 3,0).
- Control del número de pasos de denoising (`--steps`, valor recomendado 50) y del número de imágenes por prompt (`--n`).
- Uso de embeddings incondicionales prealmacenados para CFG, lo que reduce el coste de cómputo en cada generación.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión de entrada, audio ni modo de pensamiento. Es exclusivamente un modelo de generación de imágenes texto-a-imagen.
- Capacidad multilingüe limitada al inglés, dado que el codificador Flan-T5-Base se usa con prompts en inglés y el modelo se entrenó sobre un dataset en ese idioma.

## Casos de uso

- Generación de bocetos y conceptos rápidos: con 104,1 M de parámetros y 50 pasos de Euler flow, el modelo permite iterar rápidamente sobre ideas visuales en una GPU de consumo, ideal para fases tempranas de diseño.
- Creación de ilustraciones para prototipos de aplicaciones móviles o web: la resolución de 256x256 es suficiente para placeholders y maquetas, y la licencia Apache 2.0 permite integrarlo en productos comerciales sin restricciones.
- Generación de imágenes de entrenamiento sintético: al estar entrenado sobre datos sintéticos de FLUX-Reason-6M, puede emplearse para aumentar datasets de visión por computador en tareas de clasificación o detección a baja resolución.
- Pruebas de concepto en investigación sobre difusión: su tamaño reducido y su código de inferencia simple (`inference.py`) lo convierten en un banco de pruebas accesible para experimentar con schedulers, CFG y arquitecturas DiT.
- Despliegue en entornos con recursos limitados: al ocupar 0,4 GB de pesos, puede ejecutarse en GPUs de gama media o incluso en CPU para generación por lotes no interactiva, siempre que se acepte la latencia adicional.
- Generación de contenido para redes sociales o blogs a baja resolución: con prompts en inglés y estilos controlados mediante las categorías de caption del dataset, se pueden producir imágenes ilustrativas de forma automatizada.
- Educación y demos: su reducido coste de inferencia y su licencia permisiva facilitan su uso en talleres, cursos y demostraciones públicas de modelos generativos.

## Benchmarks y rendimiento

Los únicos datos publicados en la model card son las métricas de calidad de imagen del propio modelo:

| Métrica | Valor |
|---|---|
| FID (menor es mejor) | 27,9 |
| CLIP (mayor es mejor) | 29,4 |

No se han publicado resultados comparativos con otros modelos en la información disponible, ni métricas adicionales como MMLU, HumanEval o GSM8K (no aplicables a un modelo text-to-image). Tampoco se documentan latencias ni throughput medidos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 104,1 M de parámetros en el DiT y los codificadores congelados (Flan-T5-Base y SD-VAE-FT-MSE), el modelo es muy ligero; los pesos totales del repositorio ocupan 0,4 GB, por lo que la inferencia cabe holgadamente en GPUs con 4-8 GB de VRAM.
- GPU recomendadas: cualquier GPU moderna con al menos 4 GB de VRAM. El entrenamiento se realizó en una Nvidia H100 SXM de 80 GB, pero la inferencia no requiere ese hardware.
- Cabe en GPU de consumo: sí, previsiblemente en tarjetas como RTX 3060, RTX 4060, RTX 4070 o superiores, e incluso en GPUs integradas con suficiente memoria compartida.
- Opciones de despliegue: el modelo se distribuye con un script de inferencia propio (`inference.py`) basado en PyTorch y la librería transformers. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que están orientados a modelos de lenguaje y no a difusión.
- Latencia y throughput: no disponibles. La model card menciona que la carga de pesos tarda aproximadamente 0,7 s y que el denoising se completa en un tiempo no especificado con 50 pasos.

## Comparativa con modelos similares

No se dispone de datos comparativos publicados en la información proporcionada. Como referencia cualitativa, se pueden considerar alternativas de la misma categoría (text-to-image de pequeño tamaño), pero sin cifras verificadas de rendimiento frente a Supra2-IMG:

| Modelo | Parámetros | Contexto texto | Resolución | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Supra2-IMG | 104,1 M | 128 tokens | 256x256 | Apache 2.0 | Hugging Face |
| SD-Turbo / SDXL-Turbo (Stability AI) | no disponible en la información | no disponible | no disponible | no disponible | no disponible |
| HobbyLM-Image (inspiración declarada) | no disponible | no disponible | no disponible | no disponible | Hugging Face |

No se han publicado comparativas oficiales con otros modelos en la información disponible.

## Limitaciones y advertencias

- Resolución limitada: genera únicamente imágenes de 256x256 píxeles, insuficiente para muchos casos de producción que requieren alta resolución.
- Idioma: solo soporta prompts en inglés; el rendimiento con otros idiomas no está garantizado ni documentado.
- Contexto corto: la ventana de 128 tokens del codificador Flan-T5 limita la complejidad de los prompts; descripciones muy largas o detalladas pueden truncarse o perder información.
- Sesgos: al entrenarse sobre el dataset FLUX-Reason-6M, el modelo puede heredar sesgos de composición, estilo y representación presentes en esos datos sintéticos. No se documentan análisis de sesgo.
- Alucinación visual: como todo modelo generativo, puede producir imágenes que no se correspondan fielmente con el prompt, especialmente en escenas con múltiples entidades o texto dentro de la imagen.
- Licencia: Apache 2.0 permite uso comercial, modificación y redistribución, pero se recomienda revisar las licencias de los componentes congelados (Flan-T5-Base y SD-VAE-FT-MSE) para confirmar su compatibilidad en productos derivados.
- Formato de pesos: se distribuye en PyTorch (.pt) con código personalizado (`custom_code`), lo que puede requerir ajustes para integrarse en pipelines estándar de difusión.
- Madurez: el modelo tiene pocas descargas (143) y se presenta como un trabajo en evolución; el autor menciona una futura versión Supra2.5-IMG, por lo que la API y el rendimiento pueden cambiar.
- Sin soporte de herramientas: no es adecuado para tareas de agentes, razonamiento multi-paso ni integración con function calling.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SupraLabs/Supra2-IMG
- Dataset de entrenamiento: https://huggingface.co/datasets/LucasFang/FLUX-Reason-6M
- Codificador de texto Flan-T5-Base: https://huggingface.co/google/flan-t5-base
- VAE SD-VAE-FT-MSE: https://huggingface.co/stabilityai/sd-vae-ft-mse
- Modelo de inspiración HobbyLM-Image: https://huggingface.co/rootxhacker/HobbyLM-Image
- Script de inferencia: https://huggingface.co/SupraLabs/Supra2-IMG/resolve/main/inference.py
