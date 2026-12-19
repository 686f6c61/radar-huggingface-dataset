# verycoololiver/Nanbeige4.3-3B-Opus-4.7-Reasoning-Distill-GGUF

## Resumen

Nanbeige4.3-3B-Opus-4.7-Reasoning-Distill-GGUF es una destilación de razonamiento de un modelo base de 3B parámetros (Nanbeige/Nanbeige4.3-3B) realizada por el autor verycoololiver. El objetivo es transferir las cadenas de razonamiento (etiquetas think) de Claude Opus 4.6 y 4.7 a un modelo pequeño de código abierto, de modo que un Transformer de 3B con arquitectura "looped" (num_loops=2) pueda producir trazas de razonamiento más limpias y cerradas. Se distribuye exclusivamente en formato GGUF cuantizado para su uso con llama.cpp, Ollama y LM Studio.

El modelo es relevante porque demuestra que la destilación de trazas de razonamiento de un modelo propietario grande sobre un modelo base pequeño y con licencia Apache-2.0 puede mejorar métricas concretas (exactitud en GSM8K, tasa de cierre de la etiqueta think y pérdida de evaluación) sin necesidad de entrenar desde cero. El autor reporta mejoras medibles antes/después sobre un subconjunto retenido de GSM8K (de 70,0% a 80,0%) y una reducción de la pérdida de evaluación de razonamiento de 2,0170 a 1,4887.

El repositorio ocupa 15,9 GB e incluye múltiples cuantizaciones (IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0), además de un adaptador LoRA PEFT separado y un archivo eval_results.json con la auditoría de evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer "looped" (num_loops=2, 22 capas iteradas dos veces) |
| Parametros totales | 4.169.800.704 (según metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0 (GGUF) |
| Idiomas soportados | Inglés (en) y chino (zh) según la model card; el Hub lista solo en |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (cuantizado con llama.cpp); adaptador LoRA PEFT disponible por separado |

## Arquitectura y entrenamiento

El modelo base es Nanbeige/Nanbeige4.3-3B, un Transformer de 3B parámetros con una innovación estructural: sus 22 capas se ejecutan dos veces (num_loops=2), lo que implica 44 "slots" de KV por token y un soporte nativo de la plantilla de razonamiento con etiquetas think. Sobre este base se aplicó un ajuste fino con LoRA de rango 16 y alpha 32, tasa de aprendizaje 2e-5, una época, durante 173,6 minutos en una Tesla T4. El adaptador se fusionó en FP16 y después se cuantizó con llama.cpp (commit 1f48d0c2dfbd).

Los datos de entrenamiento consisten en 1.350 trazas de razonamiento completas y no truncadas (≤2048 tokens) extraídas de Claude Opus 4.6 y 4.7 Max, procedentes de tres datasets del Hub: lordx64/reasoning-distill-claude-opus-4-7-max, angrygiraffe/claude-opus-4.6-4.7-reasoning-8.7k y nohurry/Opus-4.6-Reasoning-3000x-filtered. Las trazas se mapearon byte a byte a la plantilla nativa de pensamiento de Nanbeige4.3. No se menciona el uso de RLHF ni DPO en la información disponible.

## Capacidades

- Generación de texto y razonamiento paso a paso mediante cadenas de pensamiento (etiquetas think).
- Razonamiento matemático de nivel escolar (aritmética, conversión de unidades, problemas de varios pasos), con mejora medida en GSM8K.
- Producción de trazas de razonamiento más concisas y con mayor tasa de cierre limpio de la etiqueta think que el modelo base.
- Soporte multilingüe limitado a inglés y chino según la model card (el Hub solo declara inglés).
- Compatible con endpoints y flujos conversacionales (pipeline text-generation, tag conversational).
- No se documentan capacidades de tool calling, function calling, agentes multi-paso, visión, audio ni modo thinking adicional distinto del nativo del modelo base.

## Casos de uso

- Resolución de problemas matemáticos de varios pasos en local: el modelo puede usarse para generar soluciones razonadas de aritmética y conversión de unidades, aprovechando la mejora medida en GSM8K (80,0% frente al 70,0% del base) en un subconjunto retenido de 20 problemas.
- Inferencia en dispositivos con poca memoria: las cuantizaciones IQ4_XS (2,24 GiB) y Q4_K_M (2,40 GiB) permiten ejecutar el modelo en portátiles, móviles con PocketPal o equipos con 4-8 GB de RAM/VRAM.
- Despliegue con Ollama o LM Studio: el repositorio está pensado para carga directa en estas herramientas, lo que facilita prototipado rápido de asistentes conversacionales con razonamiento visible.
- Integración en pipelines de llama.cpp: el formato GGUF y los benchmarks de llama-bench permiten incorporar el modelo a aplicaciones de escritorio o servidores ligeros con control fino de cuantización y caché KV.
- Evaluación comparativa de técnicas de destilación: el archivo eval_results.json y el adaptador LoRA separado permiten reproducir y auditar el efecto de la destilación de trazas de Opus sobre un modelo base pequeño.
- Aplicaciones educativas de razonamiento guiado: la producción de trazas think concisas y con cierre limpio puede servir para mostrar a estudiantes cómo descomponer un problema, aunque requiere supervisión por el riesgo de alucinación.
- Experimentación con ajuste fino adicional: al existir un adaptador LoRA PEFT (r=16, alpha=32) y un base Apache-2.0, se puede continuar el ajuste sobre el modelo para dominios concretos.

## Benchmarks y rendimiento

Evaluación antes/después reportada por el autor:

| Metrica | Base (Nanbeige4.3-3B) | Opus-4.7 Distill | Delta |
|---|---:|---:|---:|
| Exactitud GSM8K (subconjunto retenido de 20 problemas) | 70,0% (14/20) | 80,0% (16/20) | +10,0% |
| Tasa de cierre limpio de la etiqueta think (max_new_tokens=1024) | 65,0% | 70,0% | +5,0% |
| Pérdida de evaluación de razonamiento Opus 4.6/4.7 (81 filas) | 2,0170 | 1,4887 | -0,5283 |

Rendimiento en hardware (1× NVIDIA Tesla T4, 16 GB VRAM, llama-bench con llama.cpp b13467, CUDA 12.8, -ngl 99 -fa 1 -r 3):

| Cuantizacion | Tamano | Prefill pp512 | Decode tg128 |
|---|---:|---:|---:|
| IQ4_XS | 2,24 GiB | 1.286,5 ± 7,7 tok/s | 40,64 ± 0,88 tok/s |
| Q4_K_M | 2,40 GiB | 1.158,2 ± 5,7 tok/s | 28,85 ± 1,03 tok/s |
| Q8_0 | 4,13 GiB | 1.180,6 ± 0,9 tok/s | 21,51 ± 0,96 tok/s |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 2,24 GiB (IQ4_XS) y 4,13 GiB (Q8_0) solo para los pesos; hay que añadir la caché KV, que con num_loops=2 ocupa el doble de slots por token.
- GPU recomendadas: el autor midió en una Tesla T4 de 16 GB; el modelo cabe holgadamente en RTX 3060, RTX 4060, RTX 4090, A100 y H100.
- Cabe en GPU de consumo: sí, en cualquier GPU con 4-8 GB de VRAM usando IQ4_XS o Q4_K_M; el autor recomienda -fa on -ctk q8_0 -ctv q8_0 para reducir a la mitad la caché KV en GPUs de 4-8 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, PocketPal y endpoints compatibles; también se puede cargar el adaptador LoRA GGUF de minicx (46 MiB) sobre un GGUF base existente.
- Latencia y throughput estimados: en Tesla T4, decodificación de 40,64 tok/s con IQ4_XS, 28,85 tok/s con Q4_K_M y 21,51 tok/s con Q8_0; prefill de 1.158-1.286 tok/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nanbeige4.3-3B-Opus-4.7-Reasoning-Distill (este) | ~4,17B (base 3B, looped) | No disponible | GSM8K 80,0% (20 problemas); cierre think 70,0% | Apache-2.0 | GGUF en Hugging Face; LoRA separado |
| Nanbeige/Nanbeige4.3-3B (base) | ~4,17B (base 3B, looped) | No disponible | GSM8K 70,0% (20 problemas); cierre think 65,0% | Apache-2.0 | Pesos base en Hugging Face |
| verycoololiver/Nanbeige4.3-3B-Opus-4.7-Reasoning-Distill-LoRA | Adaptador LoRA (r=16, alpha=32) | No disponible | Mismo efecto que el GGUF fusionado | Apache-2.0 | Adaptador PEFT en Hugging Face |
| minicx/Nanbeige4.3-3B-Opus-4.7-Reasoning-Distill-lora-GGUF | Adaptador LoRA en GGUF (46 MiB) | No disponible | Verificado bit a bit frente al LoRA original | No disponible | GGUF LoRA en Hugging Face |

No se dispone de comparativas con otros modelos de 3B de la misma categoría (por ejemplo, Qwen, Llama o Phi de tamaño similar) en la información proporcionada.

## Limitaciones y advertencias

- Las métricas reportadas se basan en un subconjunto retenido muy pequeño de GSM8K (20 problemas), por lo que la mejora de +10 puntos porcentuales tiene alta incertidumbre estadística.
- La tasa de cierre limpio de la etiqueta think es solo del 70,0% con max_new_tokens=1024, lo que implica que en un 30% de los casos la traza de razonamiento puede quedar truncada o mal cerrada.
- Riesgo de alucinación propio de un modelo de 3B parámetros: no se han publicado evaluaciones de fidelidad factual ni de seguridad.
- El soporte de idiomas es limitado (inglés y chino según la model card; el Hub solo declara inglés); no hay datos sobre rendimiento en castellano.
- La arquitectura looped (num_loops=2) duplica los slots de KV por token, lo que incrementa el consumo de memoria de la caché KV si no se aplican opciones de cuantización (-ctk q8_0 -ctv q8_0) o flash attention.
- Aunque la licencia es Apache-2.0, las trazas de entrenamiento provienen de Claude Opus 4.6/4.7 (modelo propietario); el uso comercial de un modelo destilado a partir de salidas de un modelo propietario puede estar sujeto a las condiciones de uso de Anthropic, no evaluadas en la información disponible.
- No se documentan capacidades de tool calling, agentes ni visión, por lo que no es adecuado para flujos que requieran esas funciones sin desarrollo adicional.
- El repositorio ocupa 15,9 GB por incluir múltiples cuantizaciones; conviene descargar solo el archivo GGUF necesario.

## Enlaces

- Repositorio GGUF: https://huggingface.co/verycoololiver/Nanbeige4.3-3B-Opus-4.7-Reasoning-Distill-GGUF
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Adaptador LoRA PEFT: https://huggingface.co/verycoololiver/Nanbeige4.3-3B-Opus-4.7-Reasoning-Distill-LoRA
- Adaptador LoRA en GGUF (minicx): https://huggingface.co/minicx/Nanbeige4.3-3B-Opus-4.7-Reasoning-Distill-lora-GGUF
- Dataset lordx64/reasoning-distill-claude-opus-4-7-max: https://huggingface.co/datasets/lordx64/reasoning-distill-claude-opus-4-7-max
- Dataset angrygiraffe/claude-opus-4.6-4.7-reasoning-8.7k: https://huggingface.co/datasets/angrygiraffe/claude-opus-4.6-4.7-reasoning-8.7k
- Dataset nohurry/Opus-4.6-Reasoning-3000x-filtered: https://huggingface.co/datasets/nohurry/Opus-4.6-Reasoning-3000x-filtered
- Sitio del autor: https://obstudio.org
