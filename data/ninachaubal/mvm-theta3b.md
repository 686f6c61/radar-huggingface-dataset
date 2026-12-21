# ninachaubal/mvm-theta3b

## Resumen

`mvm-theta3b` es el checkpoint unificado de la versión 0.8.0 de Model Vending Machine (mvm), un prototipo de investigación experimental desarrollado por ninachaubal que explora la síntesis de pesos a partir de especificaciones y el crecimiento de modelos preservando su función. Se construye sobre dos modelos base congelados: el autoencoder de espacio de pesos `weightspacelabs/theta-3B` y el codificador de especificaciones de contexto largo `google/embeddinggemma-2` (8.192 tokens en una pasada nativa).

El sistema combina un `LapeFlowTransformer` guiado por evaluación en 9 ejes con una `LatentEvalHead`, y opera en un pipeline híbrido de espacio de pesos más autodestilación local. A partir de un prompt de una línea o de una especificación Markdown de hasta 8.192 tokens, sintetiza directorios estándar de Hugging Face `transformers` o `peft` (con `trust_remote_code=False`) listos para cargar sin necesidad de tener mvm instalado.

Su relevancia radica en que demuestra la viabilidad de generar modelos de 1B a 4B parámetros, clasificadores de visión, texto y audio, y LoRAs de hasta 26,4B–35B en una única GPU de escritorio, sin datos de entrenamiento externos ni destilación de profesor. Es explícitamente un prototipo de investigación, no un modelo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `LapeFlowTransformer` (flow matching / rectified flow en espacio de pesos) + `LatentEvalHead` de 9 ejes; genera modelos causales estándar (Llama-3.2-1B, Gemma-3-1B, Qwen3-0.6B, OLMo-2-1B) |
| Parametros totales | No disponible para el checkpoint mvm; los modelos sintetizados van de 0,60B a 4B (1B–4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens para el codificador de especificaciones (`google/embeddinggemma-2`); contexto de los modelos sintetizados: no disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | Pesos PyTorch; salida en formato `transformers` (`AutoModelForCausalLM`, `AutoModelFor*Classification`) y `peft` (LoRA) |

## Arquitectura y entrenamiento

El componente central es un `LapeFlowTransformer` con `LatentEvalHead` de 9 ejes que opera sobre el espacio latente congelado de `weightspacelabs/theta-3B`. El entrenamiento se realizó sobre 80 fine-tunes salvajes de clase 1B perfilados en 9 ejes de evaluación: MC, MBPP, HumanEval, GSM8K, BBH, BFCL (function calling activo e irrelevante), `google/IFEval` y concisión. Los trunks cubiertos son Llama-3.2-1B (1,24B), Gemma-3-1B (1,00B), Qwen3-0.6B (0,60B) y OLMo-2-1B (1,48B).

El pipeline es híbrido: el flujo latente de Theta-3B gestiona el enrutado de trunk `--arch auto` en menos de 50 ms, la dirección de capacidades `--optimize-for` mediante EDO guiada por gradiente y la siembra de subespacios especialistas. Para modelos de 1B o más, donde Theta-3B congelado no puede reconstruir pesos densos completos sin pérdida de fluidez, se ejecutan entre 24 y 90 pasos locales de destilación de contexto con AdamW sobre K=5 rollouts autoverificados (maj@5, `ast.parse`, JSON RFC-8259) con anclaje KL. El outpainting conjunto de anchura y profundidad (1B → 2B/3B/4B, 2× de profundidad) monta tangentes especialistas de Theta-3B sobre rodajas ortogonales disjuntas respecto a RMSNorm (deriva de logits de 0,0000 en el paso 0) y compensa la varianza post-sublayer de RMSNorm en forma cerrada. Incluye también RePaint OT para inpainting de bloques y empalme híbrido RoPE de bloques 26+6k en Gemma-3.

## Capacidades

- Síntesis de modelos causales de 1B a 4B parámetros a partir de especificaciones de hasta 8.192 tokens.
- Outpainting conjunto de anchura y profundidad (1B → 2B/3B/4B, 2× profundidad) sin datos externos ni destilación de profesor.
- Absorción recursiva de documentación (`--docs`) mediante autodidáctica atómica y anclaje KL.
- Clasificadores de visión (ViT-Base 224×224, 85,8M), texto (ModernBERT-Base de 8.192 de contexto, 149,6M) y audio (Whisper-Small 16 kHz, 88,4M) con listas de clases arbitrarias.
- Generación universal de LoRA (`--lora`) de rango r hasta 26,4B–35B en una GPU de menos de 36 GiB.
- Arnés de evaluación en bucle cerrado (`--eval`, `--candidates N`, `--json`) que clasifica candidatos sobre `val` y audita una vez sobre `test` bloqueado.
- Soporte de tool calling y function calling en los modelos sintetizados (eje BFCL activo e irrelevante).
- Capacidades multilingües: no disponibles.
- Modo thinking: no disponible.

## Casos de uso

- **Investigación en síntesis de pesos**: usar mvm para generar modelos causales de 1B–4B a partir de especificaciones Markdown y estudiar cómo se comportan las capacidades emergentes sin datos de entrenamiento externos.
- **Crecimiento de modelos preservando función**: ampliar un modelo de 1B a 3B o 4B en anchura y profundidad manteniendo la precisión de MC (57,43%–57,75% frente al 57,01% del modelo original) para experimentar con escalado post-hoc en una sola GPU.
- **Generación de clasificadores sin roster de entrenamiento**: sintetizar clasificadores ViT-Base, ModernBERT-Base o Whisper-Small para listas de clases arbitrarias con precisión binaria del 57,5%–65,0% en dominios no vistos, útil para prototipos rápidos de clasificación.
- **Compilación de LoRAs de gran tamaño**: generar LoRAs de rango r para LLMs de 26,4B–35B en una GPU de menos de 36 GiB, evitando el coste de fine-tuning completo.
- **Absorción de documentación en pesos**: usar `--docs` para compilar manuales y hechos en los pesos del modelo mediante autodidáctica atómica, útil para asistentes de dominio cerrado.
- **Evaluación comparativa de candidatos**: emplear el arnés `--eval` con `--candidates N` para clasificar N candidatos sobre validación y auditar sobre test bloqueado, como banco de pruebas de metodologías de evaluación.
- **Prototipado de function calling**: los modelos sintetizados se evalúan en BFCL activo e irrelevante, por lo que sirven para experimentar con agentes que invocan herramientas.

## Benchmarks y rendimiento

| Modelo / rung | MC Avg | BBH | MBPP | GSM8K |
|---|---|---|---|---|
| Gemma-3-1B-IT stock (1,00B) | 57,01% | 52,00% | no disponible | no disponible |
| Embiggened-Gemma ~3B (3,02B, 38L, d=1856, 4Q/1KV) | 57,43%–57,75% (rango de rungs expandidos) | 54,50% | 40,67% | 24,00% |

Datos adicionales citados en la model card: precisión binaria del 57,5%–65,0% en clasificadores sintetizados sobre dominios no vistos, con degradación hacia el azar en K=4 clases. El resto de resultados de benchmarks no están disponibles en la información proporcionada.

## Requisitos de hardware

- VRAM pico para modelos causales de clase 1B: aproximadamente 8,5 GB.
- LoRAs de hasta 26,4B–35B: GPU única de menos de 36 GiB.
- Enrutado de trunk `--arch auto`: menos de 50 ms.
- GPU recomendadas: no disponibles de forma explícita; el proyecto se describe como exploración en una única GPU de escritorio.
- Cabe en GPU de consumo: sí para modelos de 1B (8,5 GB pico), lo que incluye tarjetas de 12 GB o superiores; para LoRAs grandes se requiere una GPU de menos de 36 GiB (por ejemplo, A6000 o similar).
- Opciones de despliegue: los modelos sintetizados se cargan con `transformers` (`AutoModelForCausalLM`, `AutoModelFor*Classification`) o `peft` con `trust_remote_code=False` y `USE_HUB_KERNELS=0`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles salvo el enrutado de trunk (< 50 ms).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mvm-theta3b | No disponible (genera 0,60B–4B) | 8.192 (codificador) | Síntesis de pesos y crecimiento de modelos | MIT | Hugging Face |
| weightspacelabs/theta-3B | 3B | No disponible | Autoencoder de espacio de pesos congelado | No disponible | Hugging Face |
| google/embeddinggemma-2 | No disponible | 8.192 | Codificador de especificaciones | No disponible | Hugging Face |

No se dispone de comparativas con modelos de la misma categoría (síntesis de pesos) en la información proporcionada.

## Limitaciones y advertencias

- Prototipo de investigación experimental: la model card advierte explícitamente de que no está pensado para despliegue en producción y de que presenta asperezas y resultados negativos honestos.
- En modelos de 1B o más, Theta-3B congelado no puede reconstruir pesos densos completos sin pérdida de fluidez, por lo que se requiere el pipeline híbrido de autodestilación local.
- Los clasificadores sintetizados degradan hacia el azar en K=4 clases y su precisión binaria en dominios no vistos es del 57,5%–65,0%.
- Idiomas soportados: no disponibles.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinación: no disponible de forma específica; aplica el de los modelos causales sintetizados.
- Restricciones de licencia: MIT, sin restricciones comerciales conocidas en la información proporcionada.
- Dependencia de `trust_remote_code=False` y `USE_HUB_KERNELS=0` para cargar los modelos sintetizados sin mvm instalado.
- El checkpoint tiene 188 descargas y 0 likes en el momento de la consulta, lo que indica una adopción muy limitada.

## Enlaces

- Hugging Face: https://huggingface.co/ninachaubal/mvm-theta3b
- Repositorio de código y CLI: https://github.com/ninachaubal/mvm
- Colección de checkpoints v0.8: https://huggingface.co/collections/ninachaubal/mvm-v08-demo-checkpoints-6b27363efa481a4771190fd1
- Embiggened-Gemma: https://huggingface.co/ninachaubal/embiggened-gemma
- Llama-3.2-Slama: https://huggingface.co/ninachaubal/Llama-3.2-Slama
- solmo: https://huggingface.co/ninachaubal/solmo
- mvm-autolora: https://huggingface.co/ninachaubal/mvm-autolora
- Modelo base de espacio de pesos: https://huggingface.co/weightspacelabs/theta-3B
- Codificador de especificaciones: https://huggingface.co/google/embeddinggemma-2
- Benchmarks: https://github.com/ninachaubal/mvm/blob/main/BENCHMARKS.md
- Recetas: https://github.com/ninachaubal/mvm/blob/main/RECIPES.md
- Changelog: https://github.com/ninachaubal/mvm/blob/main/CHANGELOG.md
